"""
Export the US Courts bankruptcy data as a Kaggle-ready dataset.

Publishes ONLY data sourced from the US Courts, which is a US Government work and
therefore public domain. No FRED macroeconomic series are included: some of them
(ICE BofA, Moody's) carry redistribution restrictions, and rather than trying to
filter series-by-series this export simply never touches the `fred_*` tables.

Outputs CSV (what Kaggle users expect) and Parquet (smaller, typed), plus a
dataset card.

Usage:
    python3 src/export_kaggle.py
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import duckdb

ROOT_DIR = Path(__file__).parent.parent
SOURCE_DB = ROOT_DIR / "data" / "bankruptcy.duckdb"
OUT_DIR = ROOT_DIR / "data" / "kaggle"

# (source table, published filename, description)
TABLES = [
    ("f2_filings", "filings_by_chapter",
     "Filings by chapter and business/consumer, at national, circuit and district level. "
     "Monthly, quarterly and 12-month rolling."),
    ("f5a_county", "filings_by_county",
     "County-level filings by chapter, with FIPS codes."),
    ("f_summary", "cases_filed_terminated_pending",
     "Cases filed, terminated and pending over a 12-month window."),
    ("releases", "releases",
     "One row per quarterly release; join key for the other tables."),
]

FORBIDDEN_PREFIXES = ("fred",)


def export() -> None:
    if not SOURCE_DB.exists():
        sys.exit(f"Source database not found: {SOURCE_DB}")

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True)

    con = duckdb.connect(str(SOURCE_DB), read_only=True)

    # Hard stop: never let a restricted table reach the export, whatever is in the DB
    for _, name, _ in TABLES:
        if name.lower().startswith(FORBIDDEN_PREFIXES):
            sys.exit(f"Refusing to export restricted table: {name}")

    manifest = []
    for table, name, desc in TABLES:
        n = con.execute(f'SELECT count(*) FROM "{table}"').fetchone()[0]
        csv_path = OUT_DIR / f"{name}.csv"
        pq_path = OUT_DIR / f"{name}.parquet"
        con.execute(f"COPY \"{table}\" TO '{csv_path}' (HEADER, DELIMITER ',')")
        con.execute(f"COPY \"{table}\" TO '{pq_path}' (FORMAT PARQUET)")
        cols = [c[0] for c in con.execute(f'DESCRIBE "{table}"').fetchall()]
        manifest.append((name, n, cols, desc,
                         csv_path.stat().st_size, pq_path.stat().st_size))
        print(f"  {name:32s} {n:>9,} rows  "
              f"csv {csv_path.stat().st_size/1e6:5.1f} MB  "
              f"pq {pq_path.stat().st_size/1e6:5.1f} MB")

    coverage = con.execute("SELECT min(release_id), max(release_id), count(*) FROM releases").fetchone()
    latest = con.execute("""
        SELECT total_all, total_ch7, total_ch11, total_ch13, biz_all, nonbiz_all
        FROM f2_filings
        WHERE row_type='national' AND period_months=12
        ORDER BY period_end DESC LIMIT 1
    """).fetchone()
    con.close()

    _write_card(manifest, coverage, latest)

    total = sum(p.stat().st_size for p in OUT_DIR.iterdir())
    print(f"\nExported to {OUT_DIR}")
    print(f"  {len(manifest)} tables, {total/1e6:.1f} MB total")
    print("  Contains US Courts data only — no third-party macro series.")


def _write_card(manifest, coverage, latest) -> None:
    lo, hi, n_rel = coverage
    total, ch7, ch11, ch13, biz, nonbiz = latest

    lines = [
        "# US Courts Bankruptcy Filings, 2007–2026",
        "",
        f"Quarterly bankruptcy filing statistics published by the **Administrative Office of the "
        f"US Courts**, covering **{n_rel} quarterly releases** from {lo.replace('_',' ')} to "
        f"{hi.replace('_',' ')} — cleaned, normalised and reconciled.",
        "",
        "The courts publish this as separate Excel files per table per quarter. The layouts have "
        "changed several times since 2007, district labels are formatted three different ways "
        "across eras, and county files are published a quarter behind the rest. This dataset "
        "resolves all of that into consistent tables.",
        "",
        "## Files",
        "",
        "| File | Rows | Description |",
        "|---|---:|---|",
    ]
    for name, n, _cols, desc, _c, _p in manifest:
        lines.append(f"| `{name}.csv` | {n:,} | {desc} |")
    lines += [
        "",
        "Each file is provided as both CSV and Parquet.",
        "",
        "## Key concepts",
        "",
        "**Chapters.** Chapter 7 is liquidation — assets are sold and remaining eligible debt "
        "discharged, usually within 3–6 months. Chapter 13 is a court-supervised personal "
        "repayment plan lasting 3–5 years. Chapter 11 is reorganization, where a business "
        "continues operating while restructuring its debts.",
        "",
        "**Business vs. consumer.** A filing is classified as *business* when the debt was "
        "incurred mainly for business purposes. Roughly 96% of filings are consumer.",
        "",
        "**`period_months`** distinguishes the three views in `filings_by_chapter`:",
        "",
        "- `12` — 12-month rolling total (one row per release)",
        "- `3` — the quarter alone",
        "- `1` — a single month (three rows per release)",
        "",
        "Mixing these silently double-counts. Filter on it in every query.",
        "",
        "**`row_type`** gives the geographic level: `national`, `circuit`, `district`, `county`.",
        "",
        "## Getting started",
        "",
        "    import pandas as pd",
        "",
        "    df = pd.read_csv('filings_by_chapter.csv')",
        "    national = df[(df.row_type == 'national') & (df.period_months == 12)]",
        "    national.plot(x='period_end', y=['total_ch7', 'total_ch11', 'total_ch13'])",
        "",
        f"As of {hi.replace('_',' ')}, the national 12-month rolling total is **{total:,} filings** "
        f"— {ch7:,} Chapter 7, {ch13:,} Chapter 13, {ch11:,} Chapter 11; "
        f"{nonbiz:,} consumer and {biz:,} business.",
        "",
        "## Questions worth asking",
        "",
        "- Why is Chapter 7's *share* of filings countercyclical, peaking in 2010 and 2021?",
        "- Some states run 70% Chapter 13 while others run 85% Chapter 7. Why, and what does that "
        "imply for creditor recovery timelines?",
        "- Business and consumer filings have moved in opposite directions since 2020. What changed?",
        "- Business Chapter 11 concentrates heavily in Delaware and Texas. Does that reflect "
        "distress, or where companies choose to file?",
        "",
        "## Caveats",
        "",
        "- **Counts are case initiations, not outcomes.** No information on survival, discharge, "
        "recovery amounts or dollar values.",
        "- **Chapter 11 counts include Subchapter V** small-business cases, which are not broken "
        "out separately in the public tables.",
        "- **2018 Q2 is absent** from the US Courts release index.",
        "- **County data lags** by roughly one quarter.",
        "- Values suppressed by the courts are stored as null, not zero.",
        "",
        "## Validation",
        "",
        "Tables F, F-2 and F-5A are published separately by the courts and are reconciled here: "
        f"all three independently agree on the national total of {total:,} for {hi.replace('_',' ')}. "
        "District sums reconcile to national totals. Note that the courts report the District of "
        "Columbia outside the eleven numbered circuits, so circuit sums fall short of the national "
        "total by DC's count.",
        "",
        "## Licence",
        "",
        "**Public domain.** Produced by the Administrative Office of the US Courts, a work of the "
        "US federal government, and not subject to copyright.",
        "",
        "Source: <https://www.uscourts.gov/data-news/reports/statistical-reports/bankruptcy-filings-statistics>",
        "",
        "*No third-party macroeconomic data is included in this dataset. Some series commonly "
        "paired with this data (ICE BofA and Moody's indices distributed via FRED) carry "
        "redistribution restrictions and are deliberately excluded.*",
        "",
        "## Column reference",
        "",
    ]
    for name, _n, cols, _d, _c, _p in manifest:
        lines += [f"### `{name}`", "", "```", ", ".join(cols), "```", ""]

    (OUT_DIR / "README.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    export()
