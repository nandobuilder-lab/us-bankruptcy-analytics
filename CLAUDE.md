# US Bankruptcy Analytics — Claude Code Project

Context for Claude Code. Clone the repo, open Claude Code here, and you can continue the analysis
without re-explaining the project.

## What this is

A pipeline that downloads US Courts quarterly bankruptcy statistics, parses them into DuckDB, joins
them with FRED macroeconomic series, and produces notebooks, a written report and a live dashboard.

Coverage: **78 quarterly releases, 2007 Q1 – 2026 Q2.**

## First run

```bash
pip install -r requirements.txt
cp .env.example .env          # add a free FRED key if you want the macro notebooks
python3 src/scraper.py        # ~350 files, idempotent, takes a few minutes
python3 src/etl.py            # parse and load
python3 src/fred.py           # optional
```

The database lands at `data/bankruptcy.duckdb`. It is not committed — everyone builds their own.

## Database

| Table | Rows | Contents |
|---|---:|---|
| `f2_filings` | 32,240 | By chapter and business/consumer; national, circuit, district |
| `f5a_county` | 262,960 | County level with FIPS codes |
| `f_summary` | 8,293 | Cases filed, terminated, pending |
| `releases` | 78 | One row per quarterly release |
| `fred_series` / `fred_observations` | 18 series | Macro data, local only, never published |

### The three things that will bite you

**1. `period_months` distinguishes three different views** in `f2_filings`:

- `12` — 12-month rolling total, one row per release
- `3` — the quarter alone
- `1` — a single month, three rows per release

Always filter on it. Mixing them silently double-counts. This is the single most common mistake.

**2. District labels change format across eras.** The same court appears as `TX,S....` (2007–08),
`TX, S` (2009–15) and `TX,S` (2016+). A cross-era query matching labels literally returns zero for
the early years *without erroring*. Normalise first:

```sql
UPPER(REPLACE(REPLACE(TRIM(label), '.', ''), ' ', ''))
```

**3. Washington DC is reported outside the eleven numbered circuits.** Circuit sums fall short of
the national total by DC's count. That is correct source behaviour — validate against
`circuits + DC`, not circuits alone.

## Analytical conventions established here

- **Growth is measured against the same quarter a year earlier**, not sequentially. Q2 is
  structurally the largest quarter — it has exceeded Q1 every year since 2007.
- **Correlations for anything forward-looking use year-over-year changes, not levels.** On levels
  nearly every series scores above 0.8 because both trend over twenty years; population alone scored
  −0.91 while carrying no information about bankruptcy.
- **A leading indicator must be netted against its publication lag.** Mortgage delinquency has the
  strongest statistical lead and is unusable, because it is published 138 days after the quarter —
  17 days *after* the bankruptcy data it would predict.
- **District-level Chapter 11 counts measure venue, not distress.** Large cases are filed where the
  company is incorporated or where advisers prefer to litigate. Strip the six major venues (`DE`,
  `TX,S`, `TX,N`, `NY,S`, `NY,E`, `NJ`) before reading geography.
- **Filing counts are case initiations, not outcomes.** There is no survival, recovery or dollar
  data here. Do not imply otherwise.

## ⚠️ Data licensing — read before publishing anything

Bankruptcy data is public domain. **Some FRED series are not.**

- **ICE BofA** — reproduction in any form prohibited without written permission
- **Moody's** — may not be copied or redistributed without written consent
- **University of Michigan (UMCSENT)** — permitted, requires attribution

Both restricted series were removed from this pipeline and replaced with public-domain equivalents
(`HQMCB10YR` − `DGS10` for the credit spread, `NFCICREDIT` for credit conditions).

**Rules:**

1. Only add public-domain series. Check the FRED API metadata for rights language before adding
   anything — note that `src/fred.py` truncates stored notes to 500 characters, so a local copy can
   look clean when the source is not.
2. Never commit `data/` or publish a database containing `fred_*` tables.
3. Use `src/publish_evidence_db.py` for the dashboard and `src/export_kaggle.py` for the dataset.
   Both exclude macro data by construction. Do not hand-assemble an export.

## Publishing

```bash
python3 src/publish_evidence_db.py   # dashboard DB, bankruptcy tables only
python3 src/publish_report_page.py   # REPORT.md -> dashboard page
python3 src/export_kaggle.py         # CSV + Parquet dataset
```

`publish_evidence_db.py` rebuilds the database from scratch rather than dropping tables — DuckDB's
`VACUUM` does not release pages, so a dropped table remains recoverable from the file.

## Documents

| File | Contents |
|---|---|
| `REPORT.md` | The written analysis — source of truth for the dashboard's report page |
| `CHAPTER11_PRIMER.md` | Chapter definitions, what Subchapter V changed, how it maps to the data |
| `HANDOFF.md` | Pipeline state, quarterly refresh runbook, known issues |
| `PROJECT_SCOPE.md` | Original scope |

## Quarterly refresh

US Courts publish roughly two weeks after quarter end. The full runbook is in `HANDOFF.md`; the
short version is scrape → ETL → FRED → re-execute notebooks → rebuild deck → publish.

Re-run the scraper with `--force` on recent years as well: county tables publish about a quarter
late, so a release that looked complete may have gained a file.

## Working style that suited this project

- **Verify before reporting.** Tables F, F-2 and F-5A are published separately and must reconcile to
  the same national total. When they do not, there is a parsing bug.
- **Check whether a finding survives a control.** The Chapter 11 acceleration looked like it was
  entirely Texas until the venue-adjusted series showed it was nationwide.
- **State negative results.** Consumer filings are less macro-sensitive than business filings, and
  bank lending standards are uncorrelated with filings. Both are useful findings.
- **Distinguish inference from measurement.** The Subchapter V attribution is inference from timing
  and composition — the public tables do not break out those cases.
