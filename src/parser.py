"""
Parsers for US Courts bankruptcy filing XLSX tables.

Table types handled:
  bf_f_MMDD.YYYY.xlsx    → Table F  (Filed/Terminated/Pending, 12-month, by district)
  bf_f2_MMDD.YYYY.xlsx   → Table F-2 (Filings by chapter, 12-month, by district)
  bf_f2.1_MMDD.YYYY.xlsx → Table F-2.1 (same, 1-month)
  bf_f2.3_MMDD.YYYY.xlsx → Table F-2.3 (same, 3-month)
  bf_f5a_MMDD.YYYY.xlsx  → Table F-5A (Filings by chapter, district, and county)

All parsers return a pandas DataFrame ready for loading into DuckDB.
"""

from __future__ import annotations

import re
from datetime import date, datetime
from pathlib import Path
from typing import List, Optional, Tuple

import openpyxl
import pandas as pd
import xlrd


# ---------------------------------------------------------------------------
# Cell value normalisation
# ---------------------------------------------------------------------------

_FOOTNOTE_RE = re.compile(r"[¹²³⁴⁵⁶⁷⁸⁹\*]")


def _int(val) -> Optional[int]:
    """Coerce a cell value to int, returning None for suppressed/missing cells."""
    if val is None:
        return None
    if isinstance(val, (int, float)):
        return None if pd.isna(val) else int(val)
    s = _FOOTNOTE_RE.sub("", str(val)).strip().replace(",", "")
    if s in ("", "-", "N/A", "n/a"):
        return None
    try:
        return int(float(s))
    except ValueError:
        return None


def _row_type(raw_label: str) -> str:
    """Classify a district-column value as national / circuit / district."""
    stripped = raw_label.strip()
    if stripped.upper() == "TOTAL":
        return "national"
    if raw_label != raw_label.lstrip():   # leading whitespace → circuit header
        return "circuit"
    return "district"


# ---------------------------------------------------------------------------
# Workbook loading (xlsx and xls)
# ---------------------------------------------------------------------------

def _load_workbook(path: Path):
    """
    Return (sheetnames, get_rows) for both .xlsx and .xls files.

    get_rows(sheet_name_or_index) returns a list of row-tuples with None for
    empty cells, matching openpyxl's values_only=True behaviour.
    """
    if path.suffix.lower() == ".xls":
        wb = xlrd.open_workbook(str(path))

        def get_rows(sheet=0):
            ws = wb.sheet_by_index(sheet) if isinstance(sheet, int) else wb.sheet_by_name(sheet)
            return [
                tuple(None if v == "" else v for v in ws.row_values(i))
                for i in range(ws.nrows)
            ]

        return wb.sheet_names(), get_rows
    else:
        wb = openpyxl.load_workbook(path, data_only=True)

        def get_rows(sheet=0):
            ws = wb.worksheets[sheet] if isinstance(sheet, int) else wb[sheet]
            return list(ws.iter_rows(values_only=True))

        return wb.sheetnames, get_rows


# ---------------------------------------------------------------------------
# Filename metadata
# ---------------------------------------------------------------------------

# Modern: bf_f2.3_0930.2016.xlsx or .xls
_FILENAME_RE_MODERN = re.compile(r"bf_(f[\w.]*?)_(\d{2})(\d{2})\.(\d{4})\.(xlsx|xls)$")

# Legacy: MMYY_f2q.xls, MMYY_f21_0.xls, etc.
_FILENAME_RE_LEGACY = re.compile(r"^(\d{2})(\d{2})_(f[a-z0-9.]*)(?:_\d+)?\.xls$", re.IGNORECASE)

_LEGACY_MONTH_END = {"03": (3, 31), "06": (6, 30), "09": (9, 30), "12": (12, 31)}
_LEGACY_TABLE_MAP = {
    "f": "f", "f2": "f2", "f21": "f2.1", "f23": "f2.3", "f2q": "f2.3", "f5a": "f5a",
}


def _meta_from_filename(filename: str) -> Tuple[Optional[str], Optional[date]]:
    """
    Parse table type and period-end date from a filename.
    Returns (None, None) for unrecognised patterns — caller must supply explicit values.
    """
    m = _FILENAME_RE_MODERN.search(filename)
    if m:
        table_type = m.group(1)
        mm, dd, yyyy = int(m.group(2)), int(m.group(3)), int(m.group(4))
        return table_type, date(yyyy, mm, dd)

    m = _FILENAME_RE_LEGACY.search(filename)
    if m:
        mm_str, yy_str, tbl_raw = m.group(1), m.group(2), m.group(3).lower()
        if mm_str in _LEGACY_MONTH_END:
            mo, day = _LEGACY_MONTH_END[mm_str]
            table_type = _LEGACY_TABLE_MAP.get(tbl_raw, tbl_raw)
            return table_type, date(2000 + int(yy_str), mo, day)

    return None, None


def period_months_from_table(table_type: str) -> int:
    return {"f2.1": 1, "f2.3": 3}.get(table_type, 12)


# ---------------------------------------------------------------------------
# Table F parser
# ---------------------------------------------------------------------------

def parse_f(path: Path, release_id: str, period_end: Optional[date] = None) -> pd.DataFrame:
    """
    Parse Table F (Filed / Terminated / Pending) into a flat DataFrame.

    Columns:
        release_id, period_end, row_type, label,
        prior_year, current_year,
        filed_prior, filed_current,
        terminated_prior, terminated_current,
        pending_prior, pending_current
    """
    if period_end is None:
        _, period_end = _meta_from_filename(path.name)
    if period_end is None:
        raise ValueError(f"Cannot determine period_end from filename: {path.name!r}")
    _, get_rows = _load_workbook(path)
    rows = get_rows(0)

    # Detect shifted format: label in col1, data in cols 2+ (col0 always None).
    # Seen in some 2008-2010 era files.
    shifted = any(
        r[0] is None and r[1] is not None and str(r[1]).strip() == "TOTAL"
        for r in rows[5:25]
    )
    label_col = 1 if shifted else 0

    # Year labels row: scan rows 2–6 for first row with col label_col empty and
    # col label_col+1 looking like a calendar year.
    year_row_idx = 3
    for i, r in enumerate(rows[2:7], start=2):
        if len(r) <= label_col + 1:
            continue
        y = _int(r[label_col + 1]) if r[label_col + 1] is not None else None
        if r[label_col] is None and y is not None and 2000 <= y <= 2040:
            year_row_idx = i
            break
    year_row = rows[year_row_idx]
    prior_year   = _int(year_row[label_col + 1]) if len(year_row) > label_col + 1 else None
    current_year = _int(year_row[label_col + 2]) if len(year_row) > label_col + 2 else None

    # Column offsets relative to label_col
    # Layout: label, filed_prior, filed_current, pct, term_prior, term_current, pct, pend_prior, pend_current, pct
    c = label_col  # label at c, data at c+1 … c+9
    has_pending = len(rows[0]) > c + 8  # some old files only have filed+terminated

    records = []
    for row in rows[year_row_idx + 1:]:
        if row[label_col] is None:
            continue
        raw = str(row[label_col])
        label = raw.strip()
        if not label or label.upper().startswith("NOTE") or label[0] in "¹²³⁴⁵⁶⁷⁸⁹":
            break
        # Skip header text rows that have no numeric data
        if _int(row[c + 1]) is None and row[c + 1] is not None:
            continue

        records.append({
            "release_id":          release_id,
            "period_end":          period_end,
            "row_type":            _row_type(raw),
            "label":               label,
            "prior_year":          prior_year,
            "current_year":        current_year,
            "filed_prior":         _int(row[c + 1]) if len(row) > c + 1 else None,
            "filed_current":       _int(row[c + 2]) if len(row) > c + 2 else None,
            "terminated_prior":    _int(row[c + 4]) if len(row) > c + 4 else None,
            "terminated_current":  _int(row[c + 5]) if len(row) > c + 5 else None,
            "pending_prior":       _int(row[c + 7]) if has_pending and len(row) > c + 7 else None,
            "pending_current":     _int(row[c + 8]) if has_pending and len(row) > c + 8 else None,
        })

    return pd.DataFrame(records)


# ---------------------------------------------------------------------------
# Table F-2 / F-2.1 / F-2.3 parsers
# ---------------------------------------------------------------------------

_PERIOD_END_RE = re.compile(r"Ending\s+(\w+ \d+,\s*\d{4})", re.IGNORECASE)


def _period_end_from_title(title: str) -> Optional[date]:
    """Extract the period-end date from the XLSX title cell text."""
    m = _PERIOD_END_RE.search(title)
    if not m:
        return None
    try:
        return datetime.strptime(m.group(1).replace(",  ", ", "), "%B %d, %Y").date()
    except ValueError:
        return None


def _is_old_f2_format(path: Path) -> bool:
    """
    All .xls files use old column layout: col4=Ch12, col5=Ch13.
    All .xlsx files use modern layout: col4=Ch13, col5=Other.
    The format change coincides exactly with the .xls→.xlsx transition.
    """
    return path.suffix.lower() == ".xls"


def _row_type_f2(raw: str, old_format: bool) -> str:
    stripped = raw.strip()
    if "TOTAL" in stripped.upper()[:8]:
        return "national"
    leading = len(raw) - len(raw.lstrip())
    if old_format:
        return "circuit" if leading >= 3 else "district"
    return "circuit" if leading > 0 else "district"


def _f2_col_indices(rows):
    """Return (i_ch13, i_other, i_bch13, i_bother) by scanning header rows for Ch12/Ch13 labels.

    Three known layouts:
      Old/transitional (XLS + XLSX 2016 Q3–2018 Q1): col4=Ch12, col5=Ch13
      New XLSX (2018 Q2+): col4=Ch13, col5=Other (Ch12 dropped)
    """
    for row in rows[:15]:
        if row[4] is None:
            continue
        text = str(row[4])
        if '13' in text:
            return 4, 5, 9, 10    # New format: col4=Ch13, col5=Other
        if '12' in text:
            return 5, 4, 10, 9    # Old format: col4=Ch12, col5=Ch13
    return 5, 4, 10, 9            # Fallback: old format


def _parse_f2_sheet(rows: list, release_id: str, period_end: date, period_months: int, old_fmt: bool = False) -> List[dict]:
    """Parse one F-2 sheet (15 columns, as a list of row-tuples) into record dicts."""

    i_ch13, i_other, i_bch13, i_bother = _f2_col_indices(rows)

    records = []
    for row in rows[4:]:
        if row[0] is None or row[1] is None:   # skip blank/header rows
            continue
        # Skip footnote cross-reference rows. Two eras have different cell types:
        # - Numeric-format (2009+): real counts are floats; cross-ref codes like '023',
        #   '080', district names like 'MA       ' etc. are string cells.
        #   col1 being a number (int/float) identifies this era.
        # - Text-format (2007-2009): ALL counts are formatted strings like '   819,362'.
        #   Footnotes appear in col0 (caught by row[0]/row[1] None check above).
        if isinstance(row[1], (int, float)):
            if any(i < len(row) and isinstance(row[i], str) and row[i] != '0'
                   for i in range(2, 6)):
                continue
        else:
            if any(i < len(row) and row[i] is not None and isinstance(row[i], str)
                   and _int(row[i]) is None and row[i].strip() not in ('-', '')
                   for i in range(2, 6)):
                continue
        if len(row) > 5 and all(row[i] is None for i in range(2, 6)):
            continue
        raw = str(row[0])
        label = raw.strip()
        if not label or label.upper().startswith("NOTE") or label[0] in "¹²³⁴⁵⁶⁷⁸⁹":
            break
        records.append({
            "release_id":    release_id,
            "period_end":    period_end,
            "period_months": period_months,
            "row_type":      _row_type_f2(raw, old_fmt),
            "label":         label,
            "total_all":     _int(row[1]),
            "total_ch7":     _int(row[2]),
            "total_ch11":    _int(row[3]),
            "total_ch13":    _int(row[i_ch13]),
            "total_other":   _int(row[i_other]),
            "biz_all":       _int(row[6]),
            "biz_ch7":       _int(row[7]),
            "biz_ch11":      _int(row[8]),
            "biz_ch13":      _int(row[i_bch13]),
            "biz_other":     _int(row[i_bother]),
            "nonbiz_all":    _int(row[11]),
            "nonbiz_ch7":    _int(row[12]),
            "nonbiz_ch11":   _int(row[13]),
            "nonbiz_ch13":   _int(row[14]) if len(row) > 14 else None,
        })
    return records


def parse_f2(
    path: Path,
    release_id: str,
    period_end: Optional[date] = None,
    table_type: Optional[str] = None,
) -> pd.DataFrame:
    """
    Parse Table F-2 (12-month) or F-2.3 (3-month) — single active sheet.

    period_months is inferred from table_type: f2 → 12, f2.3 → 3.

    Columns:
        release_id, period_end, period_months, row_type, label,
        total_{all,ch7,ch11,ch13,other},
        biz_{all,ch7,ch11,ch13,other},
        nonbiz_{all,ch7,ch11,ch13}
    """
    inferred_type, inferred_end = _meta_from_filename(path.name)
    if table_type is None:
        table_type = inferred_type or "f2"
    if period_end is None:
        period_end = inferred_end
    if period_end is None:
        raise ValueError(f"Cannot determine period_end from filename: {path.name!r}")
    period_months = period_months_from_table(table_type)

    _, get_rows = _load_workbook(path)
    rows = get_rows(0)
    records = _parse_f2_sheet(rows, release_id, period_end, period_months, old_fmt=_is_old_f2_format(path))
    return pd.DataFrame(records)


def parse_f2_monthly(path: Path, release_id: str) -> pd.DataFrame:
    """
    Parse Table F-2.1 (1-month) — one sheet per month within the quarter.

    Each quarterly file contains 6 sheets: 3 main sheets (15 cols, standard
    business/nonbusiness breakdown) and 3 rare-chapters sheets (6 cols,
    chapters 9/12/15 only). Only the main sheets are parsed here.

    The period-end date for each month is extracted from the sheet's title cell.

    Returns a single DataFrame with period_months=1, one row per district per month.
    """
    sheetnames, get_rows = _load_workbook(path)
    all_records: List[dict] = []

    for sname in sheetnames:
        if "(9, 12, 15)" in sname:
            continue                    # skip rare-chapters sheets
        rows = get_rows(sname)
        if not rows or len(rows[0]) < 10:   # safety: skip unexpectedly narrow sheets
            continue

        # Extract period_end from the title cell (row 2 in new format, row 1 in old format)
        title = str(rows[1][0]) if len(rows) > 1 and rows[1][0] else ""
        period_end = _period_end_from_title(title)
        if period_end is None:
            title = str(rows[0][0]) if rows[0][0] else ""
            period_end = _period_end_from_title(title)
        if period_end is None:
            continue                    # can't determine date → skip

        all_records.extend(_parse_f2_sheet(rows, release_id, period_end, 1, old_fmt=_is_old_f2_format(path)))

    return pd.DataFrame(all_records)


# ---------------------------------------------------------------------------
# Table F-5A parser
# ---------------------------------------------------------------------------

def parse_f5a(path: Path, release_id: str, period_end: Optional[date] = None) -> pd.DataFrame:
    """
    Parse Table F-5A (county-level) into a flat DataFrame.

    Rows are: national total → circuit totals → district totals → county rows.
    The parser is stateful: it tracks current circuit/district to annotate counties.

    FIPS codes ending with '*' indicate the filing was out-of-district
    (filed in this district but geographically in another).

    Columns:
        release_id, period_end, row_type, circuit, district, label,
        county_name, county_fips, is_out_of_district,
        total_{all,ch7,ch11,ch13,other},
        biz_{all,ch7,ch11,ch13,other},
        nonbiz_{all,ch7,ch11,ch13}
    """
    if period_end is None:
        _, period_end = _meta_from_filename(path.name)
    if period_end is None:
        raise ValueError(f"Cannot determine period_end from filename: {path.name!r}")
    _, get_rows = _load_workbook(path)
    rows = get_rows(0)

    current_circuit: Optional[str] = None
    current_district: Optional[str] = None
    records = []

    for row in rows[4:]:    # data at row 5 (old format) or row 6 (new); None rows skipped
        if row[0] is None:
            continue
        raw = str(row[0])
        label = raw.strip()
        if not label:
            continue                 # old-format files use whitespace-only filler rows
        if label.upper().startswith("NOTE") or label[0] in "¹²³⁴⁵⁶⁷⁸⁹":
            break

        county_raw = str(row[1]).strip() if row[1] is not None else None
        if county_raw in (None, "None", ""):
            county_raw = None

        if label == "Total":
            rt = "national"
            current_circuit = current_district = None
            county_name = county_fips = None
            is_ood = False
        elif raw != label:          # leading whitespace → circuit
            rt = "circuit"
            current_circuit = label
            current_district = None
            county_name = county_fips = None
            is_ood = False
        elif county_raw is None:    # no FIPS → district aggregate
            rt = "district"
            current_district = label
            county_name = county_fips = None
            is_ood = False
        else:                       # county row
            rt = "county"
            county_name = label
            is_ood = county_raw.endswith("*")
            county_fips = county_raw.rstrip("*")

        def c(i: int) -> int | None:
            return _int(row[i]) if len(row) > i else None

        records.append({
            "release_id":         release_id,
            "period_end":         period_end,
            "row_type":           rt,
            "circuit":            current_circuit,
            "district":           current_district,
            "label":              label,
            "county_name":        county_name,
            "county_fips":        county_fips,
            "is_out_of_district": is_ood,
            "total_all":          c(2),
            "total_ch7":          c(3),
            "total_ch11":         c(4),
            "total_ch13":         c(5),
            "total_other":        c(6),
            "biz_all":            c(7),
            "biz_ch7":            c(8),
            "biz_ch11":           c(9),
            "biz_ch13":           c(10),
            "biz_other":          c(11),
            "nonbiz_all":         c(12),
            "nonbiz_ch7":         c(13),
            "nonbiz_ch11":        c(14),
            "nonbiz_ch13":        c(15) if len(row) > 15 else None,
        })

    return pd.DataFrame(records)


# ---------------------------------------------------------------------------
# Dispatch
# ---------------------------------------------------------------------------

def _table_type_from_name(name: str) -> Optional[str]:
    """Best-effort table type from any known filename pattern."""
    n = name.lower()
    if "f5a" in n:
        return "f5a"
    if "f2.1" in n or "f21" in n or "one-month" in n or "1-month" in n or "_monthly" in n:
        return "f2.1"
    if "f2.3" in n or "f23" in n or "f2q" in n or "three-month" in n:
        return "f2.3"
    if re.search(r"f-?2", n):
        return "f2"
    if re.search(r"(^|_)f[_.]", n) or re.search(r"(^|_)f\d{4}", n):
        return "f"
    return None


def parse_file(
    path: Path,
    release_id: str,
    period_end: Optional[date] = None,
    table_type: Optional[str] = None,
) -> Tuple[str, pd.DataFrame]:
    """
    Parse a downloaded XLS or XLSX file and return (db_table_name, dataframe).

    period_end and table_type can be supplied explicitly (from the manifest) for
    legacy files whose names don't encode the metadata in the modern pattern.

    db_table_name is one of: 'f_summary', 'f2_filings', 'f5a_county'
    """
    name = path.name
    if table_type is None:
        inferred_type, inferred_end = _meta_from_filename(name)
        table_type = inferred_type or _table_type_from_name(name)
        if period_end is None:
            period_end = inferred_end

    if table_type == "f5a":
        return "f5a_county", parse_f5a(path, release_id, period_end=period_end)
    if table_type == "f2.1":
        return "f2_filings", parse_f2_monthly(path, release_id)
    if table_type in ("f2", "f2.3"):
        return "f2_filings", parse_f2(path, release_id, period_end=period_end, table_type=table_type)
    if table_type == "f":
        return "f_summary", parse_f(path, release_id, period_end=period_end)
    raise ValueError(f"Unknown table file: {name!r}")
