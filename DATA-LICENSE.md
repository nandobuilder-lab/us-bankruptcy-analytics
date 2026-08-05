# Data Licensing

The MIT licence in [LICENSE](LICENSE) covers the **code** in this repository. Data terms are
separate, and they differ by source.

## Bankruptcy data — public domain ✅

Bankruptcy filing statistics are produced by the Administrative Office of the US Courts, a work of
the US federal government, and are not subject to copyright. Use them freely.

Source: <https://www.uscourts.gov/data-news/reports/statistical-reports/bankruptcy-filings-statistics>

A cleaned, analysis-ready extract is published separately on Kaggle.

## Macroeconomic data — not distributed here ⚠️

No FRED data is committed to this repository. `src/fred.py` fetches series into *your* local
database using *your* API key.

This matters because **FRED hosts third-party data under licence, and some of it prohibits
redistribution.** It is easy to assume everything on FRED is public domain. It is not.

Two series were removed from this project during development for exactly this reason:

| Series | Provider | Terms |
|---|---|---|
| `BAMLH0A0HYM2` | ICE Data Indices | *"Reproduction of this data in any form is prohibited except with the prior written permission of ICE Data Indices."* Provided for internal use only. |
| `BAA10YM` | Moody's | *"MAY NOT BE COPIED OR OTHERWISE REPRODUCED, REPACKAGED, FURTHER TRANSMITTED, TRANSFERRED, DISSEMINATED, REDISTRIBUTED OR RESOLD … WITHOUT MOODY'S PRIOR WRITTEN CONSENT."* |

Both were replaced with public-domain equivalents:

- Credit spread → `HQMCB10YR` − `DGS10` (US Treasury High Quality Market corporate rate less the
  10-year Treasury)
- Credit conditions → `NFCICREDIT` (Chicago Fed)

### Attribution required

University of Michigan consumer sentiment (`UMCSENT`) may be used, but must be cited:

> Surveys of Consumers, University of Michigan, University of Michigan: Consumer Sentiment
> © [UMCSENT], retrieved from FRED, Federal Reserve Bank of St. Louis.

### Before you add a series

Check the FRED API metadata for rights language:

    https://api.stlouisfed.org/fred/series?series_id=YOUR_SERIES&api_key=KEY&file_type=json

Read the `notes` field. Note that `src/fred.py` truncates stored notes to 500 characters, so a
**local copy can look clean when the source is not** — query the API directly, not your database.

### Before you publish anything derived from this

Use `src/publish_evidence_db.py` or `src/export_kaggle.py`. Both exclude macro data by
construction. Do not hand-assemble an export.

Note also that dropping a table in DuckDB does not reclaim its pages — the data remains recoverable
from the file. `publish_evidence_db.py` rebuilds the database from scratch rather than deleting
from a copy.
