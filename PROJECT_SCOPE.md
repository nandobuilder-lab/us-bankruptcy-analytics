# US Bankruptcy Data Pipeline & Analysis System

## Project Goal

Build an automated pipeline that tracks, downloads, and stores US federal bankruptcy filing statistics from the US Courts website, then enables macroeconomic analysis by joining that data with FRED series.

## Data Sources

- **Primary**: US Courts Bankruptcy Filings Statistics. Two URL layers:
  - **Index** (release discovery): `https://www.uscourts.gov/data-news/reports/statistical-reports/bankruptcy-filings-statistics`
  - **Data table pages** (deterministic, one per table per quarter): `https://www.uscourts.gov/data-news/data-tables/[YYYY]/[MM]/[DD]/bankruptcy-filings/[table-slug]`
  - Each data table page offers both PDF and **XLSX** downloads. We use XLSX.
  - Released quarterly (March 31, June 30, September 30, December 31) back to 2007.
  - Key tables and URL slugs:
    - `f` — Cases Filed, Terminated, and Pending (12-month)
    - `f-2` — Business/Nonbusiness by Chapter (12-month)
    - `f-2-1` — Business/Nonbusiness by Chapter (1-month)
    - `f-2-3` — Business/Nonbusiness by Chapter (3-month / quarterly)
    - `f-5a` — Filings by Chapter, District, and County
- **Secondary**: FRED macroeconomic series (unemployment rate, GDP, credit spreads, interest rates, CPI) via `fredapi`. FRED API key stored in env var `FRED_API_KEY`.

## System Components

### 1. Scraper / Checker
Scrapes the index page to discover available quarters, then constructs deterministic data-table page URLs for each table type. Fetches each page to extract the XLSX download link, downloads new files into `raw/[year]/[quarter]/`, and maintains `manifest.json` for incremental runs.

### 2. ETL Pipeline
Parses each downloaded XLSX file into normalized relational tables using `openpyxl`/`pandas`. Must handle:
- Irregular Excel layouts (merged headers, footnotes, suppressed small counts → null)
- Schema drift across releases (column structure changes over time)
- Deduplication when reprocessing the same release

### 3. Database Schema (DuckDB)

```sql
releases(release_id, period_year, period_quarter, period_end_date, download_date, source_url)
filings(release_id, district_id, chapter, filing_type, period_months, count)
districts(district_id, name, state, circuit)
county_filings(release_id, county_fips, state, chapter, count)
fred_series(series_id, series_name, frequency, unit)
fred_observations(series_id, date, value)
```

### 4. FRED Integration
Fetch and store chosen macroeconomic series, aggregated to quarterly periods to match bankruptcy data cadence.

### 5. Scheduler
Quarterly cron job (or simple script) that runs the scraper, logs new releases found, and optionally sends an alert.

### 6. Analysis Layer
Jupyter notebooks for:
- Filing rate trends by chapter and district over time
- Correlation of bankruptcy filings with unemployment, interest rates, credit spreads
- Chapter composition shifts (Ch.7 vs Ch.11 vs Ch.13 ratio)
- County-level geographic analysis via F-5A

## Tech Stack

| Layer | Libraries |
|---|---|
| Scraping | `requests`, `beautifulsoup4` |
| Parsing | `openpyxl`, `pandas` |
| Storage | `duckdb` |
| FRED | `fredapi` |
| Scheduling | `cron` / `APScheduler` |
| Analysis | `jupyter`, `statsmodels`, `plotly` |

## Constraints

- Always store raw files before parsing — reprocessing must be possible without re-downloading
- FRED series are monthly; aggregate to quarterly for alignment with bankruptcy periods
- Scraper must handle 404 gracefully (some tables may not exist for early quarters)
- Suppressed small counts in XLSX tables (marked with footnotes or asterisks) should be stored as null, not zero
