# US Bankruptcy Filings: Trends, Drivers, and Geographic Concentration
### A Data-Driven Analysis for Risk Professionals

**Data through:** June 30, 2026 (2026 Q2)  
**Source:** US Courts Quarterly Bankruptcy Filing Statistics (Tables F, F-2, F-2.1, F-2.3, F-5A) + FRED macroeconomic series  
**Coverage:** 78 rolling 12-month periods, 2007 Q1 – 2026 Q2; 5,042 county-level records; 51 state jurisdictions
**Companion notebooks:** 08 (business), 09 (consumer), 10 (Chapter 7); see [CHAPTER11_PRIMER.md](CHAPTER11_PRIMER.md) for chapter definitions

---

## Executive Summary

**Households are healing. Businesses are restructuring.**

US bankruptcy filings collapsed during the pandemic and have climbed steadily since. As of Q2 2026 the 12-month rolling total reached **608,511 filings** — up **59.9% from the June 2022 trough** (380,634) and growing ~12% year over year for six straight quarters.

But the aggregate remains **23% below pre-pandemic levels** (~789,000 across 2016–2019) and **62% below the 2010 peak** of 1,596,355. Adjusted for population growth the shortfall is wider still: **−27%** against the pre-pandemic filing rate.

The reason the headline stays depressed is that **95.6% of filings are personal**. The aggregate is a measure of household distress, and by that measure households are in better shape than at any point before 2020.

The business side tells the opposite story. Business filings are **+15.9% above their pre-pandemic average** while consumer filings sit 24% below — the two segments are on opposite sides of their baseline. Business filings grew **+16.3%** year over year, and business Chapter 11 grew **+23.6%**.

For risk professionals, three things follow:

1. **The headline filing count is the wrong series for commercial credit risk.** It is a consumer series and moves on consumer drivers. Track business filings separately.
2. **Expect lower recoveries on consumer defaults.** Chapter 7 liquidations are growing roughly twice as fast as Chapter 13 repayment plans, and the Chapter 7 share has risen from 59.0% (2024) to 62.8%.
3. **Bankruptcy filings are the early indicator, not the thing to be predicted.** US Courts publish filings ~30 days after quarter end; mortgage and credit card delinquency take 138 days. Consumer filings move almost one-for-one with mortgage delinquency (+0.78 on year-over-year changes) and arrive **108 days sooner** — making them a real-time read on household credit deterioration rather than something to forecast from it (Section 3.3).

---

## 1. The Recovery Trajectory

### 1.1 Aggregate Trend

With the full 2007–2026 history loaded, the national 12-month rolling series resolves into five distinct phases:

| Phase | Period | Total Filings (range) | Driver |
|---|---|---|---|
| Pre-GFC / GFC run-up | 2007–2010 | 695,575 → 1,596,355 | Credit crisis, housing collapse |
| GFC unwind | 2011–2015 | 1,571,183 → 844,495 | Deleveraging, post-BAPCPA normalization |
| Pre-pandemic baseline | 2016–2019 | 772,646–833,515 | Normal credit cycle |
| Stimulus suppression | 2020–2022 | 764,282 → 380,634 | Federal stimulus, eviction moratoriums, PPP loans |
| Normalization | 2023–present | 403,273 → 608,511 | Stimulus exhaustion, rising debt service costs |

The all-time peak of **1,596,355** filings (September 2010) and the trough of **380,634** (June 2022) bracket a 4.2x range. The 2022 trough represents an economy where fiscal support had temporarily overwhelmed the underlying financial distress signal. As those programs wound down and interest rates rose through 2022–2023, filings resumed their structural path upward.

Critically, the current level of 608,511 remains well below the pre-pandemic baseline. The recovery has retraced roughly **56% of the gap** between the 2022 trough and the 2016–2019 average — substantial progress, but not yet a return to normal.

### 1.2 Current Growth Rate

The last six completed fiscal quarters show persistent double-digit growth:

| Period End | 12-Month Total | YoY Change |
|---|---|---|
| Q1 2025 | 529,080 | +13.1% |
| Q2 2025 | 542,529 | +11.5% |
| Q3 2025 | 557,376 | +10.6% |
| Q4 2025 | 574,314 | +11.0% |
| Q1 2026 | 591,850 | +11.9% |
| **Q2 2026** | **608,511** | **+12.2%** |

The growth rate has been remarkably stable — not decelerating, but not accelerating into crisis territory either. This is consistent with a structural normalization rather than an acute shock event.

### 1.3 Quarterly Momentum: Same-Quarter Prior-Year Growth (3-Month Snapshots)

The 12-month rolling series smooths over seasonal fluctuations, but the quarterly (3-month) snapshots reveal how momentum has evolved within the recovery. The clearest way to read this series without seasonal noise is to compare each quarter against the same quarter one year prior — a same-quarter prior-year (SQPY) rate.

| Quarter | 3-Month Filings | QoQ | SQPY | Ch.11 | Ch.11 QoQ | Ch.11 SQPY |
|---|---:|---:|---:|---:|---:|---:|
| Q3 2022 | 101,715 | +3.2% | +3.2% | 1,331 | +3.1% | +33.4% |
| Q4 2022 | 95,416 | −6.2% | +4.3% | 1,227 | −7.8% | +14.8% |
| Q1 2023 | 107,541 | +12.7% | +16.9% | 1,518 | +23.7% | +42.8% |
| Q2 2023 | 113,942 | +6.0% | +15.6% | 1,906 | +25.6% | +47.6% |
| Q3 2023 | 116,666 | +2.4% | +14.7% | 1,818 | −4.6% | +36.6% |
| Q4 2023 | 114,767 | −1.6% | +20.3% | 2,210 | +21.6% | +80.1% |
| Q1 2024 | 122,345 | +6.6% | +13.8% | 2,100 | −5.0% | +38.3% |
| Q2 2024 | 132,710 | +8.5% | +16.5% | 2,576 | +22.7% | +35.2% |
| Q3 2024 | 134,037 | +1.0% | +14.9% | 2,105 | −18.3% | +15.8% |
| Q4 2024 | 127,921 | −4.6% | +11.5% | 2,085 | −1.0% | −5.7% |
| Q1 2025 | 134,063 | +4.8% | +9.6% | 2,039 | −2.2% | −2.9% |
| Q2 2025 | 146,162 | +9.0% | +10.1% | 2,138 | +4.9% | −17.0% |
| Q3 2025 | 148,821 | +1.8% | +11.0% | 2,659 | +24.4% | +26.3% |
| Q4 2025 | 144,620 | −2.8% | +13.1% | 2,355 | −11.4% | +12.9% |
| Q1 2026 | 152,262 | +5.3% | +13.6% | 2,784 | +18.2% | +36.5% |
| **Q2 2026** | **162,772** | **+6.9%** | **+11.4%** | **2,516** | **−9.6%** | **+17.7%** |

*QoQ = sequential quarter-over-quarter change. SQPY = same quarter prior year, which removes seasonal effects.*

**Three patterns stand out:**

**The recovery decelerated, then re-accelerated, and is now steady.** SQPY growth for total filings peaked at +20.3% in Q4 2023 — a base-effect surge as the trough quarter from 2022 dropped out of the comparison. Growth then moderated to +10–11% in mid-2025, ticked back up to +13.6% in Q1 2026, and settled at +11.4% in Q2 2026. The series has held a remarkably tight +9% to +14% band for eight consecutive quarters.

**Ch.11 is a leading and volatile indicator.** The +80.1% SQPY reading for Ch.11 in Q4 2023 reflected the explosive post-SBRA growth in small business reorganizations compounding against a near-zero base. By Q2 2025 the comparison base had caught up, turning the Ch.11 SQPY negative (−17.0%). The subsequent recovery to +36.5% in Q1 2026 and +17.7% in Q2 2026 confirms that business reorganization activity is reaccelerating independent of the base effect. The −9.6% sequential drop in Q2 2026 is within the normal quarter-to-quarter noise band for this series.

**Q2 is seasonally the largest quarter, not Q1.** Across the full 2007–2026 history, Q2 averages 224,500 filings, ahead of Q3 (220,025), Q1 (212,873), and Q4 (206,189). Q2 has exceeded Q1 in **every year of the dataset**. The Q2 2026 reading of 162,772 against Q1's 152,262 (+6.9%) is therefore the expected seasonal pattern rather than an acceleration signal — which is precisely why the SQPY comparison is the more reliable momentum gauge.

---

## 2. Chapter Composition

### 2.1 The Three Major Chapters

As of Q2 2026, the 608,511 annual filings break down as follows:

| Chapter | Filings | Share | Nature |
|---|---|---|---|
| **Chapter 7** | 382,161 | 62.8% | Liquidation — immediate discharge of unsecured debt |
| **Chapter 13** | 215,490 | 35.4% | Individual reorganization — structured repayment plan (3–5 years) |
| **Chapter 11** | 10,320 | 1.7% | Business/individual reorganization — complex restructuring |
| Other (Ch.12, Ch.15) | 540 | 0.1% | Agricultural and cross-border cases |

Chapter 7 dominates by volume, as it has historically. The ratio of Ch.7 to Ch.13 carries important geographic and demographic information (see Section 4).

By nature of debt, **581,570 (95.6%)** of filings are non-business and **26,941 (4.4%)** are business.

### 2.2 Chapter 11: The Corporate Stress Indicator

Chapter 11 filings warrant particular attention for credit and portfolio risk professionals. At **10,320 annual filings** (Q2 2026), this is the highest reading since 2012 — though still well below the GFC-era peak of 15,251 (March 2010). Of these:

- **9,766 (94.6%)** are business filings
- **554 (5.4%)** are non-business (high-net-worth individual) filings
- Business Ch.11 represents approximately **36.2% of all business-filed bankruptcies**

The elevated share of Ch.11 within business filings is a structural shift driven by the **Small Business Reorganization Act (SBRA)** of February 2020, which created Subchapter V — a streamlined, lower-cost reorganization track for smaller businesses. Subchapter V dramatically reduced the cost and complexity barrier to Ch.11 reorganization, structurally elevating Ch.11 volumes above the baseline that the raw counts alone would suggest.

Year-over-year, business Ch.11 grew **+23.6% in Q2 2026** — a sharp acceleration from +12.2% in Q1 2026 and +2.4% in Q4 2025, and the strongest growth rate among all chapters. This is the single most notable movement in the current release.

---

## 3. Macroeconomic Drivers

### 3.1 What Actually Predicts Bankruptcy Filings

Correlating the FRED macroeconomic series against the national 12-month filing total yields results that **depend heavily on the sample window** — a caution in its own right:

| Series | Description | r (2007–2026) | r (2016–2026) |
|---|---|---:|---:|
| DRSFRMACBS | Mortgage Delinquency Rate | **+0.95** | +0.78 |
| DSPIC96 | Real Disposable Personal Income | −0.81 | −0.73 |
| GDP | Gross Domestic Product | −0.78 | −0.70 |
| **UNRATE** | **Unemployment Rate** | **+0.78** | **+0.08** |
| CPIAUCSL | Consumer Price Index | −0.75 | −0.72 |
| TDSP | Household Debt Service Ratio | +0.61 | +0.73 |
| DRCCLACBS | Credit Card Delinquency Rate | +0.57 | +0.10 |
| FEDFUNDS | Federal Funds Rate | −0.56 | −0.39 |
| HQMCB10YR − DGS10 | Corporate Credit Spread | +0.50 | +0.12 |
| DGS10 | 10-Year Treasury Yield | −0.10 | −0.36 |
| NFCICREDIT | Credit Conditions Index | +0.09 | −0.05 |
| UMCSENT | Consumer Sentiment | +0.02 | +0.80 |

**Unemployment is regime-dependent.** Across the full 2007–2026 history it correlates strongly (+0.78) — the GFC drove both series together. Within the post-2016 window it is effectively uncorrelated (+0.08). Models calibrated on either window alone will misbehave in the other.

Consumer sentiment (+0.02 full history, +0.80 post-2016) is the clearest spurious case: sentiment collapsed in 2022 and recovered alongside rising filings, producing a strong relationship with no causal reading.

**⚠️ Every figure above is a levels correlation on trending series, and therefore inflated.** Two series that both drift over twenty years will correlate regardless of any relationship. Section 3.3 repeats the analysis on year-over-year changes, which is the version to use for anything forward-looking.

### 3.2 Business and Consumer Filings Have Different Drivers

Splitting the target series shows that the aggregate hides two different sensitivities. On year-over-year changes:

| Series | Consumer | Business |
|---|---:|---:|
| Mortgage delinquency | +0.78 | +0.84 |
| Business loan delinquency | +0.56 | **+0.81** |
| Credit card delinquency | +0.40 | +0.66 |
| Unemployment rate | +0.40 | +0.56 |
| Household debt service ratio | +0.12 | +0.11 |

**Business filings are more macro-sensitive than consumer filings on nearly every variable.** Business loan delinquency is the standout at +0.81.

The consumer result is a genuine negative finding worth stating plainly: **consumer bankruptcy is hard to forecast from macro data.** Household debt service — the most intuitive candidate — is essentially uncorrelated (+0.12) once trend is removed, despite scoring +0.91 in levels. Consumer bankruptcy is a slow individual decision after years of accumulated debt, and it does not track the business cycle closely.

### 3.3 Leading Indicators, Adjusted for Publication Lag

A concurrent correlation cannot support a recommendation to *monitor* an indicator: by the time the macro value is observed, the filings it "predicts" have already occurred. Two lags must be netted out — how far ahead the indicator moves, and how long after the period it is actually published:

```
usable warning = statistical lead + 30 days (US Courts publication lag) − macro publication lag
```

Measured against year-over-year changes, with publication lags taken from the FRED API:

| Indicator | Lead | r (on changes) | Published after | Usable warning |
|---|---:|---:|---:|---:|
| **Credit card delinquency** | 4 quarters | **+0.72** | 138 days | **~2.8 quarters** |
| Business loan delinquency | 3 quarters | +0.70 | 138 days | ~1.8 quarters |
| Corporate credit spread | 6 quarters | +0.49 | 36 days | ~5.9 quarters |
| Credit conditions index (NFCI) | 6 quarters | +0.49 | 5 days | ~6.3 quarters |
| **Mortgage delinquency** | 1 quarter | **+0.78** | **138 days** | **−17 days** |

**Mortgage delinquency is simultaneously the strongest predictor and the least usable.** Its 138-day publication lag means it arrives 17 days *after* the bankruptcy data it was meant to anticipate. An earlier draft of this report recommended monitoring it; that recommendation was wrong on operational grounds even though the statistical relationship is real.

**Credit card delinquency is the practical replacement** — a slightly weaker relationship, four quarters of lead, and roughly 2.8 quarters of genuinely usable warning.

⚠️ 18 series × 6 lead lengths were tested against 73 observations, so multiple comparisons are a real concern. Credit card delinquency shows a smooth rise-and-fall across lead lengths (+0.42 concurrent → +0.73 at four quarters → +0.68 at six), which argues the relationship is genuine rather than a lucky draw; individually weaker results deserve more scepticism.

### 3.4 Filings as a Leading Indicator *for* Macro Data

Section 3.3 asked which macro series anticipate filings. Publication timing inverts the question. US Courts publish quarterly filings roughly **30 days** after quarter end — faster than most of the macro series they are compared against:

| Series | Published after period end |
|---|---:|
| **US Courts bankruptcy filings** | **~30 days** |
| Mortgage delinquency (DRSFRMACBS) | 138 days |
| Credit card delinquency (DRCCLACBS) | 138 days |
| Household debt service (TDSP) | 172 days |
| Corporate profits (CP) | 210 days |

Correlating each macro series against *contemporaneous and lagged filings* (year-over-year changes) gives:

| Macro series | Filings lead | r | Available sooner by |
|---|---:|---:|---:|
| Mortgage delinquency | concurrent | **+0.78** | **108 days** |
| Business loan delinquency | concurrent | +0.56 | 108 days |
| Credit card delinquency | concurrent | +0.40 | 108 days |

**For the delinquency family, bankruptcy filings tell you first.** They are two measurements of the same underlying household stress arriving on different schedules — and the bankruptcy measurement arrives three to four months earlier.

This does not imply causation, and the relationship would break if filing behaviour changed for legal rather than economic reasons — as it did for businesses in 2020. But as a practical matter, a risk team waiting on the delinquency print is waiting for confirmation of something the filing data has already shown.

### 3.5 The Stimulus Distortion

The 2020–2022 period represents a once-in-a-generation distortion of the bankruptcy signal. Stimulus checks, enhanced unemployment benefits, the eviction moratorium, PPP loans, and student loan forbearance collectively created a floor under household and small-business balance sheets. The result was that standard macroeconomic models, if calibrated on pre-2020 data, would have predicted a sharp increase in filings during the COVID recession — but observed the opposite.

Risk professionals calibrating models or benchmarks with data from 2020–2022 should treat that period as structurally anomalous and exclude it from long-run parameter estimation. With the full 2007–2026 history now available, a defensible alternative is to calibrate on 2007–2019 and treat 2020–2022 as a censored regime.

---

## 4. Geographic Distribution

### 4.1 Top States by Filing Volume (Q2 2026)

The ten highest-filing states account for approximately **54% of all national filings**:

| State | Annual Filings | Ch.7 Share | Ch.13 Share | YoY | Notes |
|---|---|---|---|---|---|
| California | 58,111 | 81.7% | 16.8% | +14.7% | Largest absolute volume; Ch.7 dominant |
| Florida | 49,338 | 70.2% | 27.7% | +21.3% | Accelerating |
| Texas | 42,229 | 60.1% | 33.2% | +23.7% | Fastest-growing large state; major Ch.11 venue |
| Georgia | 33,570 | 46.2% | 52.6% | +13.8% | High Ch.13 share; Southern pattern |
| Illinois | 27,859 | 59.4% | 39.8% | +4.7% | Slowing |
| Ohio | 27,347 | 77.0% | 22.7% | +6.1% | Ch.7 dominant |
| New York | 23,668 | 65.9% | 29.6% | +6.0% | Major Ch.11 venue |
| Michigan | 23,655 | 68.3% | 31.3% | +12.0% | |
| Tennessee | 22,800 | 43.6% | 55.6% | +9.7% | High Ch.13 share |
| Alabama | 21,688 | 30.0% | 69.5% | +9.9% | Highest Ch.13 share nationally |

### 4.2 The North-South Chapter Split

One of the most pronounced structural patterns in the data is a geographic divide in chapter selection. Southern states — Alabama, Tennessee, Georgia, Mississippi, Arkansas — show Ch.13 filing rates of 50–70%, compared to 15–30% in West Coast and New England states.

This is not a new phenomenon. Southern bankruptcy bar culture has historically favored Ch.13 reorganization (structured repayment plans) over Ch.7 liquidation (immediate discharge), reflecting trustee practices, judicial culture, and socioeconomic factors including higher rates of home ownership defense — Ch.13 allows debtors to cure mortgage arrears and retain their homes in a way Ch.7 does not.

**Risk implication:** Mortgage portfolios with high Southern exposure should expect more extended workout timelines for borrowers who file, as Ch.13 plans run 3–5 years vs. the 3–6 month resolution typical of Ch.7.

### 4.3 Year-over-Year Growth: Broadening Breadth

**49 of 51 state jurisdictions** posted year-over-year filing growth in Q2 2026 vs. Q2 2025. Only Delaware (−20.9%) declined materially; Wisconsin was flat (10,149 vs. 10,153, −4 filings). The breadth of the increase is a meaningful risk signal. Localized stress can reflect regional economic shocks; national breadth reflects systemic financial pressure.

**Fastest-growing jurisdictions (Q2 2026 vs. Q2 2025):**

| Jurisdiction | YoY Growth | Volume | Key Context |
|---|---|---|---|
| Alaska | +57.7% | 306 | Very low base — volatile |
| District of Columbia | +48.8% | 698 | Very low base |
| North Dakota | +46.9% | 839 | Very low base |
| South Dakota | +24.3% | 746 | Very low base |
| Texas | +23.7% | 42,229 | Population growth + active restructuring venue |
| Montana | +22.0% | 943 | |
| Florida | +21.3% | 49,338 | Population growth + elevated consumer debt |
| North Carolina | +18.3% | 10,915 | Meaningful volume with high growth |

*The four fastest-growing jurisdictions all have annual volumes under 1,000 filings, where small absolute changes produce large percentages. Texas, Florida, and North Carolina are the growth signals that carry real volume.*

**Delaware's decline (−20.9%)** is the exception that proves the rule: the District of Delaware is the premier forum for large corporate Ch.11 restructurings, and those cases are inherently lumpy. Delaware's business Ch.11 count fell from 1,093 to 331 year-over-year — a single-year swing that drove nearly the entire state decline. Its low total volume (2,122 annual filings) amplifies this volatility.

### 4.4 Business Ch.11 Concentration: The Forum-Shopping Map

Corporate Ch.11 filings are not evenly distributed — they concentrate in preferred restructuring venues due to judicial expertise, local professional infrastructure, and debtor-friendly precedents:

| Jurisdiction | Business Ch.11 | % of All District Filings | Significance |
|---|---|---|---|
| Texas Southern (TX,S) | 1,569 | 12.6% | Dominant large-case venue; Houston court |
| Texas Northern (TX,N) | 971 | 7.0% | Dallas court; strong local practice |
| New Jersey | 668 | 4.5% | Tri-state alternative to NY/DE |
| NY Eastern (NY,E) | 554 | 4.9% | Growing venue; Brooklyn court |
| Florida Middle (FL,M) | 507 | 1.7% | High volume, low concentration |
| California Central (CA,C) | 405 | 1.3% | Largest district by total filings |
| Delaware | 331 | 15.6% | Highest concentration; large public co. venue |
| NY Southern (NY,S) | 271 | 4.7% | Manhattan; traditional large-case venue |

Delaware's 15.6% Ch.11 concentration rate stands alone — roughly one in six bankruptcy filings in that district is a business reorganization, compared to the national average of **1.6%**. This reflects Delaware's dominance as the preferred legal home for large public companies, whose Ch.11s land in the state of incorporation regardless of operational footprint.

Texas has decisively overtaken New York as the highest-volume Ch.11 venue in absolute terms (combined TX,S + TX,N = **2,540** business Ch.11s vs. **825** for NY,S + NY,E), reflecting a deliberate post-2019 shift in forum preference among large-case debtors and their advisors. The gap has widened materially over the past year.

---

## 5. Monthly Cadence and Current Momentum

Monthly data (Table F-2.1) provides the most current read on filing activity. The most recent twelve months:

| Month | Total Filings | Ch.11 Filings |
|---|---|---|
| July 2025 | 50,372 | 1,038 |
| August 2025 | 48,604 | 747 |
| September 2025 | 49,845 | 874 |
| October 2025 | 53,745 | 757 |
| November 2025 | 44,268 | 915 |
| December 2025 | 46,607 | 683 |
| January 2026 | 46,500 | 1,068 |
| February 2026 | 46,607 | 948 |
| March 2026 | 59,155 | 768 |
| April 2026 | 57,214 | 779 |
| May 2026 | 52,485 | 796 |
| June 2026 | 53,073 | 941 |

Monthly seasonality is evident: March and October tend to be elevated (post-tax season and pre-holiday, respectively). March 2026 at 59,155 was the highest single month since March 2020 (64,163), the last month before pandemic stimulus suppressed filings. Ch.11 filings show high month-to-month volatility — individual large cases create noise — but the annual rolling series is a more reliable signal.

---

## 6. Implications for Risk Professionals

### Credit Portfolio Risk
Consumer bankruptcy filings growing at ~12% annually represent an increasing loss-given-default tail for unsecured consumer credit. The Ch.13-heavy Southern states create extended workout pipelines for mortgage portfolios. With the full 2007–2026 history now available, underwriters can calibrate PD assumptions against a complete credit cycle rather than the truncated post-2016 window — but should still exclude 2020–2022.

### Commercial Credit and Leveraged Finance
Business Ch.11 at **9,766 annual business reorganizations, up 23.6% year-over-year**, signals sharply elevated restructuring activity in small and mid-market companies. The SBRA/Subchapter V framework has lowered the threshold for formal reorganization, meaning distressed small-business credits are more likely to reorganize (vs. liquidate) than historical precedent suggests, which has implications for recovery rate modeling. The acceleration from +2.4% (Q4 2025) to +23.6% (Q2 2026) in a single half-year is the clearest warning signal in this release.

### Real Estate and Mortgage
Mortgage delinquency is the most robust *statistical* correlate of filings (+0.95 full history, +0.78 post-2016), but its 138-day publication lag makes it useless as an operational trigger — see Section 3.3. **Monitor credit card delinquency instead**, which offers roughly 2.8 quarters of usable warning. States with above-trend YoY filing growth (TX, FL, NC, MD) warrant closer watch on mortgage portfolio performance.

### Consumer Recoveries
Chapter 7 filings are growing roughly twice as fast as Chapter 13 (+14.7% vs +7.6% YoY), and the Chapter 7 share has risen from 59.0% in 2024 to 62.8%. A larger share of defaulting borrowers is now discharging debt outright rather than entering multi-year repayment plans. The Chapter 7 share is also countercyclical — it peaked near 72% in both 2010 and 2021 — so a rising share is itself a distress signal, even while the filing total looks historically low.

### Restructuring and Distressed Investing
Texas Southern and Delaware remain the dominant Ch.11 venues for large cases. The TX,S Houston court handles more business Ch.11s than any other single district by a wide margin, and the combined Texas districts now file roughly 3x the business Ch.11 volume of the two New York districts. Deal teams and distressed investors should maintain active relationships in both venues.

### Model Calibration
Avoid using 2020–2022 data for long-run bankruptcy model calibration. The stimulus distortion was unprecedented in scale and mechanism. A 2007–2019 baseline with forward-looking macro overlays is the most defensible approach now that the full history is available — and note that the choice of window materially changes which macro drivers appear significant (Section 3.1).

---

## 7. Data and Methodology Notes

**Source:** US Courts Quarterly Bankruptcy Filing Statistics, available at uscourts.gov. This analysis covers **78 quarterly releases (2007 Q1 through 2026 Q2)**, retrieved as XLS/XLSX via the per-table data-table pages.

**Tables used:**
- **Table F:** Filed, Terminated, and Pending cases by circuit and district (12-month)
- **Table F-2 / F-2.1 / F-2.3:** Filings by chapter and nature of debt (12-month, 1-month, 3-month)
- **Table F-5A:** Filings by chapter, district, and county (262,960 county-quarter records)

**FRED series:** 18 macroeconomic series (13 consumer/aggregate, 4 business-side, plus population as a per-capita denominator), quarterly frequency, sourced via FRED API (Federal Reserve Bank of St. Louis). All quarterly observations are quarter-end dated.

**Data licensing:** This analysis deliberately uses only public-domain macroeconomic series. Two commonly used credit indicators were excluded because their licences prohibit redistribution — ICE BofA's high-yield OAS (BAMLH0A0HYM2), which permits internal use only, and Moody's Baa spread (BAA10YM), which may not be redistributed without written consent. The corporate credit spread used here is reconstructed from public-domain inputs instead: the US Treasury's High Quality Market corporate bond spot rate (HQMCB10YR) less the 10-year Treasury (DGS10). The published database that backs the dashboard contains no third-party macroeconomic data at all.

Consumer sentiment is reproduced with permission and should be cited as: *Surveys of Consumers, University of Michigan, University of Michigan: Consumer Sentiment © [UMCSENT], retrieved from FRED, Federal Reserve Bank of St. Louis.*

**State aggregation:** Federal judicial districts are mapped to states by extracting the two-letter state code from the district label (e.g., `TX,S`, `TX,N`, `TX,E`, `TX,W` → `TX`). Territories (Puerto Rico, Guam, Virgin Islands, Northern Mariana Islands) are excluded from state-level comparisons; the District of Columbia is included, giving 51 jurisdictions.

**Reconciliation:** For 2026 Q2, Tables F, F-2, and F-5A independently agree on the national total of 608,511 filings. District sums reconcile exactly to national totals. Note that US Courts reports the DC district outside the eleven numbered circuits, so circuit-level sums fall short of the national total by DC's count (698 in Q2 2026).

**Limitations:**
- Filing counts represent case initiations, not unique debtors or dollar amounts owed
- Chapter 11 counts include Subchapter V small business cases (not separately broken out in public tables)
- Pre-2007 data (covering the 2005 BAPCPA reform spike) is not included
- Column layouts differ across eras (Ch.12 was reported separately before 2018 Q2 and folded into "other" afterward); the parser detects the layout per file from the header row
- The corporate credit spread is a high-grade (HQM) spread, not a high-yield spread; it understates distress at the speculative-grade end of the market, where Ch.11 candidates actually sit

---

*Analysis performed using DuckDB, Python (pandas, matplotlib, seaborn), and publicly available US Courts and FRED data. All figures are 12-month rolling totals unless otherwise noted.*
