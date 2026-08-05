# US Bankruptcy Filings — Data Pipeline & Analysis

An end-to-end pipeline that turns twenty years of US Courts bankruptcy statistics into an
analysis-ready database, a set of research notebooks, a written report, and a live dashboard.

**[Live dashboard](https://bankruptcy-dashboard.vercel.app)** ·
**[Written report](https://bankruptcy-dashboard.vercel.app/report)** ·
**[Slide presentation](https://bankruptcy-dashboard.vercel.app/presentation.html)** ·
**[Dataset on Kaggle](https://www.kaggle.com/datasets/nandobuilder/us-courts-bankruptcy-filings-20072026)**

> This repository holds the **data pipeline and analysis**. The dashboard that renders it lives in
> a separate repository: [nandobuilder-lab/bankruptcy-dashboard](https://github.com/nandobuilder-lab/bankruptcy-dashboard).

---

## Why this exists

Every quarter the Administrative Office of the US Courts publishes bankruptcy filing statistics
as a set of Excel files. The data is excellent and the format is hostile:

- Five separate tables per release, each with its own layout
- Column layouts changed in 2018 (Chapter 12 was reported separately, then folded into "other")
- District labels appear three different ways depending on the era — `TX,S....`, `TX, S`, `TX,S`
- Counts are formatted as strings in 2007–2009 files and as numbers afterwards
- County-level tables publish about a quarter behind everything else

This repository handles all of that and gives you a clean warehouse covering **78 quarterly
releases, 2007 Q1 – 2026 Q2**.

## What it found

The headline finding, covered in full in the [report](REPORT.md):

> **Total US bankruptcy filings are 23% below pre-pandemic levels. Business filings are 16%
> above.** The aggregate number is 95.6% consumer, so what most people quote as a measure of
> "economic distress" is really a measure of *household* distress — and households are in better
> shape than at any point before 2020. The business side has already recovered and is accelerating.

Other results the data supports:

- **Chapter 7's share of filings is countercyclical**, peaking near 72% in both 2010 and 2021.
  Households under real pressure cannot commit to a five-year repayment plan, so they liquidate.
- **Business Chapter 11 growth is roughly two-thirds chapter substitution**, one-third genuine
  increase in failures — a 2020 change in small-business bankruptcy law made reorganization far
  cheaper. Business Chapter 7 rose too, which rules out pure relabelling.
- **District-level Chapter 11 counts measure venue, not distress.** Delaware fell 1,093 → 331 while
  Houston rose 557 → 1,569 as large cases moved court. Strip the six major venues and the national
  increase survives at +20% YoY.
- **Bankruptcy filings are published faster than the delinquency data they track.** Filings arrive
  ~30 days after quarter end; mortgage delinquency takes 138. Consumer filings move almost
  one-for-one with mortgage delinquency and arrive **108 days sooner**.

## Architecture

```
US Courts (XLSX)  ──scraper──▶  raw/  ──parser──▶  DuckDB  ──┬──▶  Jupyter notebooks
                                                              ├──▶  Evidence.dev dashboard
FRED API  ─────────fred.py──────────────────────▶            └──▶  written report
```

| Component | File | Does |
|---|---|---|
| Scraper | `src/scraper.py` | Discovers and downloads every release back to 2007 Q1 |
| Parser | `src/parser.py` | Handles the layout and formatting drift across eras |
| Database | `src/database.py` | DuckDB schema and idempotent upserts |
| ETL | `src/etl.py` | Orchestrates parse and load |
| Macro data | `src/fred.py` | Fetches FRED series (public-domain only — see Licensing) |
| Publishing | `src/publish_evidence_db.py`, `src/export_kaggle.py` | Builds the shareable artefacts |

**Tables:** `f2_filings` (32k rows — by chapter, business/consumer, three period lengths),
`f5a_county` (263k rows — county level with FIPS), `f_summary` (8k rows — filed/terminated/pending),
`releases`.

## Quickstart

```bash
pip install -r requirements.txt

# Optional: only needed for the macroeconomic notebooks
cp .env.example .env      # then add a free FRED API key

python3 src/scraper.py    # download all releases (~350 files, idempotent)
python3 src/etl.py        # parse and load into DuckDB
python3 src/fred.py       # optional: macro series

jupyter lab               # notebooks/ 01 through 10
```

The scraper and ETL are both idempotent — re-running never re-downloads or double-counts.

## Notebooks

| # | Notebook | Covers |
|---|---|---|
| 01 | `01_overview.ipynb` | National trends, chapter mix, business vs consumer |
| 02 | `02_correlations.ipynb` | Macro correlations, and leading indicators adjusted for publication lag |
| 03 | `03_districts.ipynb` | Circuit and district trends |
| 04 | `04_county_geo.ipynb` | County analysis, FIPS export for mapping |
| 05 | `05_chapter11.ipynb` | Chapter 11 deep dive |
| 06 | `06_states.ipynb` | State aggregation and growth |
| 08 | `08_business_filings.ipynb` | Business filings as the unit of analysis |
| 09 | `09_nonbusiness_filings.ipynb` | Consumer filings, per-capita rates, chapter choice |
| 10 | `10_chapter7.ipynb` | Liquidations and the countercyclical share |

`07` generates the slide deck via `notebooks/build_presentation.py`.

## Gotchas worth knowing

These cost real debugging time and are documented in [HANDOFF.md](HANDOFF.md):

- **`period_months` distinguishes three views** in `f2_filings` — 12-month rolling, quarterly and
  monthly. Mixing them silently double-counts.
- **District labels change format by era.** Any cross-era query matching labels literally will
  silently return zero for the early years. Normalise first.
- **Washington DC sits outside the eleven numbered circuits**, so circuit sums fall short of the
  national total by DC's count. That is correct source behaviour, not a parsing bug.
- **County data lags a quarter.** Re-run the scraper with `--force` on recent years to pick up
  files published late.

## Licensing

**Bankruptcy data — public domain.** Produced by the Administrative Office of the US Courts, a
work of the US federal government.

**Macroeconomic data — not redistributed.** FRED hosts third-party series under licence, and some
prohibit redistribution outright:

- ICE BofA index data — *"Reproduction of this data in any form is prohibited except with the prior
  written permission of ICE Data Indices."*
- Moody's — *"MAY NOT BE COPIED … REDISTRIBUTED … WITHOUT MOODY'S PRIOR WRITTEN CONSENT."*

Both were removed from this project and replaced with public-domain equivalents. **No FRED data is
committed to this repository**; `src/fred.py` fetches it into your own local database using your own
API key. If you publish anything derived from this pipeline, check the terms of each series first —
they are in the FRED API metadata, and the field is truncated in most local copies.

University of Michigan consumer sentiment is permitted with attribution:
*Surveys of Consumers, University of Michigan, University of Michigan: Consumer Sentiment © [UMCSENT],
retrieved from FRED, Federal Reserve Bank of St. Louis.*

**Code — MIT.** See [LICENSE](LICENSE). Full data terms in [DATA-LICENSE.md](DATA-LICENSE.md).

## Built with Claude Code

This project was built by directing [Claude Code](https://claude.com/claude-code) as the engineer,
with a human setting direction and making the judgment calls. [CLAUDE.md](CLAUDE.md) carries the
project context, so you can clone this repository, open Claude Code, and continue the analysis
without re-explaining anything.

Some things the human had to catch, which are a reasonable guide to where review effort belongs:

- A correlation of −0.91 between population and bankruptcy filings — statistically real, entirely
  meaningless, since both series simply trend over twenty years.
- A recommendation to monitor mortgage delinquency as an early-warning indicator, when it is
  published 17 days *after* the bankruptcy data it was supposed to anticipate.
- Two licence-restricted macro series sitting in a public repository.
- A CSS rule that hid every text slide in the presentation while leaving the charts visible.
