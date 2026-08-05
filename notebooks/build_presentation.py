"""Build 07_presentation.ipynb from saved figures and report findings.

Structure — every horizontal slide is a section; detail lives vertically beneath it:

    h=0  Title
    h=1  Executive Summary               (flat)
    h=2  Most Relevant Findings          (flat)
    h=3  All Bankruptcies                (+ verticals)
    h=4  Business Bankruptcies           (+ verticals)
    h=5  Consumer Bankruptcies           (+ verticals)
    h=6  Chapter 7 — Liquidations        (+ verticals)
    h=7  Appendix                        (+ verticals)

Conventions kept deliberately:
  * Every markdown slide carries a section label via `head()`, so the section is
    visible on every slide including those whose main content is a figure.
  * Text and tables come FIRST, the figure follows as a fragment on the same slide.
  * Written for a reader with no prior exposure to this project — terms are defined
    on first use.
  * Code input is hidden at export time (--no-input), so `show(...)` calls never
    appear on a slide.

Horizontal indices are tracked as slides are appended and injected into the nav JS,
so reordering sections does not break the buttons.
"""

import re
import nbformat as nbf

nb = nbf.v4.new_notebook()

nb.metadata.update({
    "celltoolbar": "Slideshow",
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.9.0"},
    "rise": {"theme": "white", "transition": "slide", "scroll": True, "slideNumber": True},
})

_h_index = -1


def _cell(source, cell_type, slide_type):
    meta = {"slideshow": {"slide_type": slide_type}}
    c = (nbf.v4.new_markdown_cell(source) if cell_type == "markdown"
         else nbf.v4.new_code_cell(source))
    c.metadata.update(meta)
    return c


def head(label):
    """Running section label — appears on every slide."""
    return (f'<span style="font-size:0.72em; color:#999; letter-spacing:0.06em">'
            f'{label.upper()}</span>\n\n')


def slide(source, cell_type="markdown"):
    global _h_index
    _h_index += 1
    nb.cells.append(_cell(source, cell_type, "slide"))
    return _h_index


def subslide(source, cell_type="markdown"):
    nb.cells.append(_cell(source, cell_type, "subslide"))


def fragment(source, cell_type="markdown"):
    nb.cells.append(_cell(source, cell_type, "fragment"))


def skip(source, cell_type="code"):
    nb.cells.append(_cell(source, cell_type, "skip"))


def fig(name, figsize=(13, 6)):
    """Figure as a fragment, so it lands on the slide *after* the text."""
    fragment(f"show({name!r}, figsize={figsize})", cell_type="code")


skip("""\
import warnings; warnings.filterwarnings('ignore')
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
%matplotlib inline
plt.rcParams['figure.dpi'] = 110

def show(name, figsize=(13, 6)):
    img = mpimg.imread(f'figs/{name}')
    fig, ax = plt.subplots(figsize=figsize)
    ax.imshow(img)
    ax.axis('off')
    plt.tight_layout(pad=0)
    plt.show()
""", cell_type="code")


# ══════════════════════════════════════════════════════════════════ TITLE
slide("""\
<br><br>

# US Bankruptcy Filings
## What the Numbers Say About Household and Business Stress
### An Analysis for Credit and Risk Professionals

<br>

**Data through:** 30 June 2026 (Q2) &nbsp;·&nbsp; **Source:** US Courts + Federal Reserve (FRED)
&nbsp;·&nbsp; **History:** 78 quarters, 2007–2026

<br>

Manager: Fernando Pereira &nbsp;·&nbsp; Analyst: Claude Code

<br>

<span style="font-size:0.7em; color:#777">
<b>→</b> moves between sections &nbsp;·&nbsp; <b>↓</b> opens detail within a section<br>
<b>E</b> jumps to the Executive Summary &nbsp;·&nbsp; <b>T</b> returns to the top of a section
</span>
""")


# ══════════════════════════════════════════════════ SECTION 1 — SUMMARY (flat)
SECTION_SUMMARY = slide(head("Executive Summary") + """\
## Executive Summary — Q2 2026

**US bankruptcy filings collapsed during the pandemic and have been climbing ever since.
They remain well below pre-pandemic levels — but only because the recovery is being held
down by the consumer side. Business bankruptcies have already passed their pre-pandemic
level and are accelerating.**

| | Q2 2026 | vs pre-pandemic (2016–19) |
|:---|---:|---:|
| **Total filings** (12-month rolling) | **608,511** | **−22.9%** |
| Consumer (personal) filings — 95.6% of total | 581,570 | −24.0% |
| **Business filings** — 4.4% of total | **26,941** | **+15.9%** |

<br>

> Filings are up **+12.2%** year over year and have grown double-digits for six
> straight quarters. But the aggregate is 95.6% consumer, so it tells you about
> households, not companies.

<span style="font-size:0.72em; color:#888">
All figures are 12-month rolling totals. "Pre-pandemic" means the 2016–2019 average.
</span>
""")

slide(head("Executive Summary") + """\
## Most Relevant Findings

**1 · The headline recovery is a consumer story, and consumers are still far below normal**
Filings have risen ~60% from their 2022 low, yet sit **23% below pre-pandemic levels** and
**62% below the 2010 peak**. Adjusted for population growth the gap is wider still (−27%).
Because 95.6% of filings are personal, the aggregate number is a measure of household
distress — and by that measure households are in better shape than at any point before 2020.

**2 · Business bankruptcies have already recovered and are accelerating**
Business filings are **+15.9% above pre-pandemic** while consumer filings are 24% below —
the two segments sit on opposite sides of their baseline. Business filings grew **+16.3%**
year over year. The likely drivers are higher financing costs, the withdrawal of
pandemic-era support, and rising business loan delinquency, which is the macro series most
closely tied to business filings in this data.

**3 · What to change in risk management**
- **Stop using the headline filing count for commercial credit risk.** It is a consumer
  series. Track business filings separately.
- **Expect lower recoveries on consumer defaults.** Chapter 7 liquidations are growing
  twice as fast as Chapter 13 repayment plans, and Chapter 7 pays creditors from a one-time
  liquidation rather than five years of plan payments.
- **Use filings as the early indicator, not the thing you predict.** Bankruptcy data is
  published ~30 days after quarter end; mortgage and credit card delinquency take 138 days.
  Consumer filings move almost one-for-one with mortgage delinquency and **arrive 108 days
  sooner** — they are a real-time read on household credit deterioration.
""")


# ══════════════════════════════════════════════════ SECTION 2 — ALL
SECTION_ALL = slide(head("Section 2 · All Bankruptcies") + """\
# All Bankruptcies

### The aggregate picture — and why it conceals two different cycles

A bankruptcy filing is a legal petition for relief from debt. US Courts publish counts
quarterly, split by **chapter** (the type of relief sought) and by **nature of debt**
(business vs personal).

| Measure | Q2 2026 | vs pre-pandemic |
|:---|---:|---:|
| Total filings | **608,511** | −22.9% |
| Consumer (personal) | 581,570 | −24.0% |
| Business | 26,941 | **+15.9%** |
| Chapter 7 — liquidation | 382,161 | −21.5% |
| Chapter 13 — personal repayment plan | 215,490 | −26.7% |
| Chapter 11 — reorganization | 10,320 | +42% |

<br>

**↓ Below:** trend · growth · quarterly momentum · chapter mix · history · geography
""")

subslide(head("Section 2 · All Bankruptcies") + """\
### Filings by Segment

Business filings are only ~4% of the total, so on a shared axis they are invisible. The
lower panel indexes all three series to their pre-pandemic level (2019 Q4 = 100), which
makes the divergence obvious.

> Indexed to 2019 Q4: **business = 119**, consumer = **78**.
> The two segments sit on opposite sides of their pre-pandemic baseline.
""")
fig("01_segment_levels.png", figsize=(11, 7.5))

subslide(head("Section 2 · All Bankruptcies") + """\
### Growth by Segment

Year-over-year growth separates the cycles more cleanly than levels do.

Consumer growth is a **recovery from an artificially low base** — pandemic support
programmes suppressed filings to the lowest levels in modern record. Business growth is a
**genuine departure from trend**.
""")
fig("01_segment_growth.png", figsize=(12, 5.5))

subslide(head("Section 2 · All Bankruptcies") + """\
### Quarterly Momentum

Each quarter compared with the *same quarter a year earlier*, which removes seasonality.
(Q2 is structurally the largest quarter — it has exceeded Q1 every year since 2007.)

| Quarter | Total | Business | Consumer | Ch.7 | Business Ch.11 | Business Ch.7 |
|:---|---:|---:|---:|---:|---:|---:|
| Q1 2025 | +9.6% | +3.3% | +9.9% | +13.8% | −5.5% | +13.1% |
| Q2 2025 | +10.1% | −4.6% | +10.9% | +15.8% | −18.9% | +10.3% |
| Q3 2025 | +11.0% | +18.3% | +10.7% | +14.1% | +26.5% | +15.7% |
| Q4 2025 | +13.1% | +12.1% | +13.1% | +15.2% | +13.2% | +13.4% |
| Q1 2026 | +13.6% | +22.2% | +13.2% | +16.3% | +38.2% | +14.5% |
| **Q2 2026** | **+11.4%** | **+16.3%** | **+11.2%** | **+13.4%** | **+19.3%** | **+16.8%** |

<br>

> **Business Chapter 7 is growing too (+16.8%).** Both routes out of business —
> liquidation and reorganization — are busier, so the business increase is not simply
> companies switching between chapters.
""")

subslide(head("Section 2 · All Bankruptcies") + """\
### Chapter Composition

| Chapter | Filings | Share | What it means |
|:---|---:|---:|:---|
| **Chapter 7** | 382,161 | 62.8% | Liquidation — assets sold, debt discharged in 3–6 months |
| **Chapter 13** | 215,490 | 35.4% | Personal repayment plan over 3–5 years |
| **Chapter 11** | 10,320 | 1.7% | Reorganization — business continues while restructuring |
| Other (Ch.12, 15) | 540 | 0.1% | Farmers and cross-border cases |
""")
fig("01_chapter_mix.png")

subslide(head("Section 2 · All Bankruptcies") + """\
### Five Phases of the Cycle

| Phase | Period | Filings | Driver |
|:---|:---|---:|:---|
| Financial-crisis run-up | 2007–2010 | 1,596,355 (peak) | Global Financial Crisis (GFC), housing collapse |
| Post-crisis unwind | 2011–2015 | 1.57M → 844,495 | Households repaying debt |
| Pre-pandemic baseline | 2016–2019 | ~789,000 | Normal credit cycle |
| Pandemic suppression | 2020–2022 | 380,634 (low) | Stimulus payments, moratoriums, PPP loans |
| **Normalization** | **2023–present** | **608,511** | **Support withdrawn, debt costs rising** |

<br>

The recovery has retraced about **56%** of the distance from the 2022 low back to the
pre-pandemic baseline.

> Note the crisis peak came in **2010 — two years after the crash**. Bankruptcy is a
> lagging indicator: distress takes years to convert into filings.
""")

subslide(head("Section 2 · All Bankruptcies") + """\
### Geography — Where Filings Are Growing

**49 of 51 jurisdictions** (50 states plus the District of Columbia) posted year-over-year
increases. Only Delaware declined materially, at −20.9%, and that is an artefact of large
corporate cases choosing a different court — not of Delaware's economy. Wisconsin was flat.

> Breadth of this kind indicates systemic pressure rather than regional shocks.
""")
fig("06_state_yoy.png", figsize=(12, 5.5))


# ══════════════════════════════════════════════════ SECTION 3 — BUSINESS
SECTION_BIZ = slide(head("Section 3 · Business Bankruptcies") + """\
# Business Bankruptcies

### 4.4% of filings — and the only segment above its pre-pandemic level

A filing is classified as **business** when the debt was incurred mainly for business
purposes. These are mostly small companies: the median case is far closer to a failed
restaurant than to a household-name corporate.

| Measure | Q2 2026 | |
|:---|---:|:---|
| Business filings | **26,941** | +15.9% vs pre-pandemic |
| Business Chapter 7 (liquidation) | 15,298 | +11.0% since 2019 |
| Business Chapter 11 (reorganization) | **9,766** | **+57.9% since 2019** |
| Ch.11 share of business filings | **36.2%** | was 27.5% in 2019 |

<br>

**↓ Below:** trend · the shift to reorganization · what is really driving it ·
adjusted growth · macro drivers · why geography misleads
""")

subslide(head("Section 3 · Business Bankruptcies") + """\
### Business Filings — Level and Share

Business filings have grown from **2.95%** of all filings pre-pandemic to **4.43%** today —
a 50% increase in share. They are rising while consumer filings remain depressed.
""")
fig("08_biz_trend.png", figsize=(11, 6.5))

subslide(head("Section 3 · Business Bankruptcies") + """\
### More Failing Businesses Are Choosing to Reorganize

Of the businesses that fail, a steadily larger share files Chapter 11 (reorganize and
continue) rather than Chapter 7 (liquidate and close).

| Year | Ch.11 share of business filings |
|:---|---:|
| 2007 | 20.8% |
| 2019 | 27.2% |
| 2020 | 31.8% |
| **2026** | **36.2%** |

A 2020 change in bankruptcy law made reorganization dramatically cheaper and more
attractive for small businesses, which explains the step change. But the share was
**already rising ~0.5pp per year beforehand** — the law accelerated an existing trend
rather than creating one.
""")
fig("08_biz_chapter_mix.png", figsize=(12, 5))

subslide(head("Section 3 · Business Bankruptcies") + """\
### What Is Actually Driving the Chapter 11 Increase

Splitting the **+3,580** rise in business Chapter 11 filings since 2019 into two causes:

| Cause | Contribution | |
|:---|---:|:---|
| **Mix** — failures choosing Ch.11 over Ch.7 | **+2,353 (66%)** | Effect of the 2020 law change |
| **Volume** — more business failures overall | **+1,227 (34%)** | Genuine increase in distress |

Business Chapter 7 filings rose **11%** over the same period, so this is not simply
relabelling — the pool of failing businesses is genuinely larger.

> **"Business Chapter 11 is up 58%" overstates the distress.**
> **"It's just a law change" understates it.** Both effects are real.
""")
fig("08_substitution.png", figsize=(9, 5))

subslide(head("Section 3 · Business Bankruptcies") + """\
### Adjusted Growth — Stripping Out the Law Change

Holding the chapter mix fixed at its 2019 level and asking what Chapter 11 would have been
given the actual number of business failures each quarter:

| | Q2 2026 |
|:---|---:|
| Actual business Chapter 11 | 9,766 |
| Adjusted for the mix shift | **7,413** |
| **Headline growth (YoY)** | **+23.6%** |
| **Adjusted growth (YoY)** | **+16.9%** ← the distress signal |

Roughly a quarter of the current Chapter 11 level reflects the change in chapter choice
rather than additional business failure.

> ⚠️ This credits *all* of the mix shift to the law change, so +16.9% is a conservative
> floor — the true distress growth sits between the two numbers.
""")
fig("08_substitution_adjusted.png", figsize=(11, 7.5))

subslide(head("Section 3 · Business Bankruptcies") + """\
### What Business Filings Respond To

**Business loan delinquency** is the closest macro match — +0.82 correlation with business
filings versus +0.65 with consumer filings. Business filings are also *more* sensitive to
the economy than consumer filings across almost every variable tested.

Bank lending standards, which one would expect to matter, are effectively uncorrelated
(−0.03) — a useful negative result.
""")
fig("08_biz_macro_corr.png", figsize=(11, 6.5))

subslide(head("Section 3 · Business Bankruptcies") + """\
### Why Geography Misleads Here

Large Chapter 11 cases are filed where the *company is incorporated*, or where its advisers
prefer to litigate — not where it operates. Delaware, Houston and Dallas host cases from
across the country.

Delaware fell **1,093 → 331** while Houston rose **557 → 1,569** — near mirror images.
Texas's *other two* districts stayed flat throughout. If this were Texas economic distress,
they would have moved too.
""")
fig("08_venue_migration.png", figsize=(12, 5))

subslide(head("Section 3 · Business Bankruptcies") + """\
### The Acceleration Survives the Adjustment

Removing the six major large-case courts entirely, business Chapter 11 **still grew +20.2%
year over year** and +24.4% over two years — faster than the venue courts themselves.

> The increase is real and nationwide. But use the venue-adjusted series, not the raw
> district table, when reading geography.
""")
fig("08_venue_adjusted.png", figsize=(12, 5))


# ══════════════════════════════════════════════════ SECTION 4 — CONSUMER
SECTION_CONSUMER = slide(head("Section 4 · Consumer Bankruptcies") + """\
# Consumer (Personal) Bankruptcies

### Two decades of structural decline, a sharp pandemic collapse, and a partial rebound

Personal bankruptcies are filed by households whose debts are mainly consumer debts — credit
cards, medical bills, car loans, mortgages.

| Filings per 100,000 people | |
|:---|---:|
| 2007 (before the financial crisis) | 248 |
| 2010 (peak) | 489 |
| 2019 (pre-pandemic) | 228 |
| 2022 (low) | 112 |
| **Q2 2026** | **170** |

**Long run:** filings per capita are **66% below the 2010 peak** and **24% below even 2007**,
before the financial crisis. This is a structural decline, not just a pandemic effect.

**Short run:** up **+12.0%** year over year, but the rebound has recovered less than half the
ground lost since 2019.

**↓ Below:** what changed and why · what is driving it · why filings may tell you about the
economy before official data does · where filings concentrate
""")

subslide(head("Section 4 · Consumer Bankruptcies") + """\
### The Long Decline, and the Rebound

Two distinct downshifts, then a partial recovery:

- **2010 → 2019:** a long post-crisis unwind as households repaid debt. Filings per capita
  more than halved, from 489 to 228.
- **2020 → 2022:** an abrupt collapse to 112 as stimulus payments, eviction moratoriums and
  student-loan forbearance removed the immediate triggers for filing.
- **2022 → now:** a rebound to 170, roughly **half** the distance back to the 2019 level.

> Because population grew ~13% over this period, the raw counts overstate the recovery.
> Per capita, households remain further from normal than the headline suggests.
""")
fig("09_nonbiz_trend.png", figsize=(11, 6.5))

subslide(head("Section 4 · Consumer Bankruptcies") + """\
### What Is Driving the Rebound

The recovery is **liquidation-led**, which is the more concerning of the two paths:

| | YoY growth |
|:---|---:|
| Chapter 7 — liquidation, discharged in 3–6 months | **+14.6%** |
| Chapter 13 — repayment plan over 3–5 years | **+7.6%** |

Chapter 7 is growing roughly twice as fast. Households under real pressure cannot credibly
commit to a five-year plan, so they liquidate instead — which is why the Chapter 7 share rises
in every stress period (see Section 5).

The plausible drivers are the withdrawal of pandemic support, higher debt service costs, and
rising delinquency on consumer credit. Of the macro series tested, **mortgage delinquency
(+0.78) and credit card delinquency (+0.40)** move most closely with consumer filings once
trend is removed.
""")
fig("09_nonbiz_chapter_mix.png", figsize=(12, 5))

subslide(head("Section 4 · Consumer Bankruptcies") + """\
### Bankruptcy May Tell You Before the Economic Data Does

The usual question is which macro series predicts bankruptcy. **Publication timing inverts it.**

| Series | Published after period end |
|:---|---:|
| **US Courts bankruptcy filings** | **~30 days** |
| Mortgage delinquency | 138 days |
| Credit card delinquency | 138 days |
| Household debt service | 172 days |

Consumer filings move almost one-for-one with mortgage delinquency (**r = +0.78** on
year-over-year changes, same quarter) — and arrive **108 days sooner**.

> **For the delinquency family, bankruptcy filings tell you first.** They are a real-time
> proxy for household credit deterioration that official data confirms three to four months
> later.

The series that genuinely *lead* filings are the fast-published, forward-looking ones — credit
spreads and credit-conditions indices — not measures of distress that has already occurred.
""")
fig("09_filings_lead_macro.png", figsize=(11, 5.5))

subslide(head("Section 4 · Consumer Bankruptcies") + """\
### Where You Lend Still Matters Enormously

Chapter choice is set by **local legal custom** — the practices of the bankruptcy bar and
trustees in each district — not by borrower economics. Southern states run 50–70% Chapter 13;
West Coast and New England states run 15–30%.

> **Portfolio implication:** a defaulting borrower in Alabama most likely enters a 3–5 year
> repayment plan. The same borrower in California liquidates and is discharged within months.
> Identical credit event, entirely different servicing cost, recovery profile and timeline.
""")
fig("09_ch13_geography.png", figsize=(12, 5.5))

subslide(head("Section 4 · Consumer Bankruptcies") + """\
### Where Consumer Filings Concentrate

Volume follows population, but growth rates vary widely — and the fastest-growing states are
not the largest ones.

⚠️ One caveat on forecasting consumer filings from macro data: once the shared trend is removed,
**consumer filings are less connected to the economy than business filings are** on nearly every
variable tested. Household debt service, the most intuitive candidate, is essentially
uncorrelated (+0.12) despite scoring +0.91 in raw levels. Consumer bankruptcy is a slow
individual decision after years of accumulated debt, and it does not track the business cycle
closely.
""")
fig("09_state_nonbiz.png", figsize=(12, 5.5))


# ══════════════════════════════════════════════════ SECTION 5 — CHAPTER 7
SECTION_CH7 = slide(head("Section 5 · Chapter 7") + """\
# Chapter 7 — Liquidations

### The largest chapter, and the one that decides recoveries

In Chapter 7 a trustee sells the debtor's non-exempt assets, pays creditors from the
proceeds, and the remaining eligible debt is **discharged** — typically within 3–6 months.
For a business it means the business ends.

| Measure | Q2 2026 | |
|:---|---:|:---|
| Chapter 7 filings | **382,161** | **62.8%** of all filings |
| — consumer | 366,863 | |
| — business | 15,298 | 4.0% of Ch.7 — highest in the dataset |
| vs pre-pandemic | −21.5% | |
| **YoY growth** | **+14.7%** | vs **+7.6%** for Chapter 13 |

<br>

**The key insight:** Chapter 7's *share* is more informative than its level — and it is rising.

**↓ Below:** the countercyclical share · liquidation-led recovery · who files · geography
""")

subslide(head("Section 5 · Chapter 7") + """\
### The Share Is Countercyclical

The Chapter 7 share of all filings is not stable. It peaked near **72% in both 2010 and
2021** — the two most acute stress periods in the data — and falls back in calmer years.

The reason is intuitive: a household under severe pressure cannot credibly commit to a
five-year repayment plan, so it liquidates instead. **A rising Chapter 7 share is a
distress signal hiding inside a filing total that still looks historically low.**
""")
fig("10_ch7_trend.png", figsize=(11, 6.5))

subslide(head("Section 5 · Chapter 7") + """\
### The Recovery Is Liquidation-Led

Chapter 7 is growing roughly **twice as fast** as Chapter 13:

| | Level | vs pre-pandemic | YoY |
|:---|---:|---:|---:|
| Chapter 7 — liquidation | 382,161 | −21.5% | **+14.7%** |
| Chapter 13 — repayment plan | 215,490 | −26.7% | **+7.6%** |

The Chapter 7 share has climbed from **59.0% in 2024 to 62.8% now**.

> **This is the finding with the most direct effect on recoveries.** A larger share of
> defaulting borrowers is discharging debt outright rather than entering plans that repay
> creditors over three to five years. Expect lower and faster-resolved recoveries.
""")
fig("10_ch7_vs_ch13.png", figsize=(12, 5))

subslide(head("Section 5 · Chapter 7") + """\
### Who Files Chapter 7

Chapter 7 is overwhelmingly a consumer chapter — 96% of filings — but the business slice
has risen from **2.9% in 2019 to 4.0% now**, the highest in the dataset.

Small in absolute terms, but it corroborates the business story from the opposite
direction: more businesses are failing, and they are failing through *both* routes.
""")
fig("10_ch7_composition.png", figsize=(12, 5))

subslide(head("Section 5 · Chapter 7") + """\
### Geography — Where Debtors Liquidate

State Chapter 7 shares run from about **25% to 91%** — the mirror image of the Chapter 13
map in Section 4, and driven by the same local legal custom.

| Highest Ch.7 share | | Lowest Ch.7 share | |
|:---|---:|:---|---:|
| Idaho | 91.4% | Louisiana | 25.2% |
| New Mexico | 86.7% | Alabama | 30.0% |
| Connecticut | 83.9% | South Carolina | 34.8% |
| Oklahoma | 82.9% | North Carolina | 36.2% |
""")
fig("10_ch7_states.png", figsize=(12, 5.5))


# ══════════════════════════════════════════════════ APPENDIX
SECTION_APPENDIX = slide(head("Appendix") + """\
# Appendix

### Supporting analysis, method and limitations

**↓ Below:** leading indicators and publication lag · concurrent macro correlations ·
data and method · limitations

<br>

<span style="font-size:0.85em">
The material here supports the findings in Section 1 but is not needed in order to act
on them.
</span>
""")

subslide(head("Appendix") + """\
### Leading Indicators — and Why Most Are Unusable

A correlation measured in the *same* quarter cannot support "monitor this indicator": by the
time you see the macro number, the filings it predicts have already happened.

Two lags matter, and both must be netted out:
1. How far ahead the indicator moves — its statistical **lead**
2. How long after the period ends it is actually **published**

```
usable warning = lead + 30 days (filings publication lag) − macro publication lag
```

| Indicator | Lead | Correlation | Published after | Usable warning |
|:---|---:|---:|---:|---:|
| **Credit card delinquency** | 4 quarters | **+0.72** | 138 days | **~2.8 quarters** |
| Business loan delinquency | 3 quarters | +0.70 | 138 days | ~1.8 quarters |
| Corporate credit spread | 6 quarters | +0.49 | 36 days | ~5.9 quarters |
| **Mortgage delinquency** | 1 quarter | **+0.78** | **138 days** | **−17 days ❌** |

> **Mortgage delinquency is the strongest predictor and the least usable.** It arrives
> 17 days *after* the bankruptcy data it was meant to anticipate. Credit card delinquency
> is the practical replacement.

<span style="font-size:0.75em; color:#888">
Correlations are computed on year-over-year <i>changes</i>, not levels. On raw levels almost
every series scores above 0.8 simply because both trend over twenty years — population alone
scored −0.91 while carrying no information about bankruptcy.
</span>
""")
fig("02_leading_heatmap_changes.png", figsize=(11, 6.5))

subslide(head("Appendix") + """\
### Concurrent Macro Correlations

The same-quarter view. Useful for understanding structure, not for forecasting — see the
previous slide for the forecasting-relevant version.

> ⚠️ These are levels correlations on trending series, so magnitudes are inflated across
> the board. The informative quantity is the *difference between columns*, not the absolute
> value of any single cell.
""")
fig("02_correlation_heatmap.png", figsize=(11, 6.5))

subslide(head("Appendix") + """\
### Data & Method

**Bankruptcy data** — US Courts Quarterly Bankruptcy Filing Statistics
- Tables F, F-2 (12-month and 3-month), F-2.1 (monthly), F-5A (county level)
- 78 quarterly releases, 2007 Q1 – 2026 Q2 · 32,240 district-period rows · 5,042 counties
- Tables F, F-2 and F-5A independently reconcile to 608,511 for Q2 2026

**Macroeconomic data** — FRED, Federal Reserve Bank of St. Louis
- 18 series aggregated to quarter-end frequency, 2000–present
- **Public-domain series only.** ICE BofA and Moody's credit indices were excluded because
  their licences prohibit redistribution
- Consumer Sentiment © Surveys of Consumers, University of Michigan, reprinted with permission

**Processing** — DuckDB; all percentages use rolling 12-month denominators unless stated.
Growth is measured against the same quarter a year earlier to remove seasonality.

<br>

**Live dashboard:** [bankruptcy-dashboard.vercel.app](https://bankruptcy-dashboard.vercel.app)
""")

subslide(head("Appendix") + """\
### Limitations

- **Filing counts are case initiations, not outcomes.** Many Chapter 11 cases convert to
  Chapter 7 or end in liquidation. This data contains no information on survival, recovery
  amounts or dollar values.
- **The Chapter 11 law change cannot be measured directly.** Cases filed under the 2020
  small-business track are not broken out in the public tables, so its contribution is
  inferred from timing and composition rather than counted.
- **Correlations are levels-based unless explicitly differenced**, which inflates
  magnitudes. The leading-indicator analysis uses year-over-year changes.
- **Publication lags vary** between releases, and revisions are not modelled. Treat the
  usable-warning figures as orders of magnitude.
- **Multiple comparisons:** 18 series × 6 lead lengths were tested on 73 observations.
  Credit card delinquency shows a smooth rise-and-fall across leads, which argues the
  relationship is real, but individually weaker results should be treated with caution.
- **The credit spread used is investment-grade**, so it understates stress at the
  speculative-grade end where Chapter 11 candidates actually sit.
- **2018 Q2 and all pre-2007 data** are absent from the US Courts release index.
""")


# ── Write notebook ────────────────────────────────────────────────────────────
import subprocess, sys, os
from pathlib import Path

HERE = Path(__file__).parent
out = str(HERE / "07_presentation.ipynb")

with open(out, "w") as f:
    nbf.write(nb, f)

n_slides = sum(1 for c in nb.cells
               if c.metadata.get("slideshow", {}).get("slide_type") in ("slide", "subslide"))
print(f"Written: {out}  ({len(nb.cells)} cells, {n_slides} slides/subslides)")
print(f"Sections: summary=h{SECTION_SUMMARY} all=h{SECTION_ALL} business=h{SECTION_BIZ} "
      f"consumer=h{SECTION_CONSUMER} ch7=h{SECTION_CH7} appendix=h{SECTION_APPENDIX}")


# ── Convert to HTML slides (inputs hidden: no `show(...)` on screen) ──────────
result = subprocess.run([
    sys.executable, "-m", "nbconvert",
    "--to", "slides",
    "--execute",
    "--no-input",
    "--ExecutePreprocessor.timeout=180",
    "--SlidesExporter.reveal_theme=white",
    "--SlidesExporter.reveal_transition=slide",
    out,
], capture_output=True, text=True, cwd=str(HERE))

if result.returncode != 0:
    print("nbconvert error:", result.stderr)
    sys.exit(1)

print(result.stderr.strip())

# ── Post-process: CSS, navigation, keyboard shortcuts ─────────────────────────
html_path = out.replace(".ipynb", ".slides.html")
html = open(html_path).read()

scroll_css = """
<style>
.reveal .slides section {
    overflow-y: auto !important;
    max-height: 88vh;
    box-sizing: border-box;
}
.reveal table { font-size: 0.80em; }
.reveal blockquote {
    font-size: 0.88em;
    width: 95%;
    box-shadow: none;
    border-left: 4px solid #ccc;
    padding-left: 1em;
}
/* NOTE: do NOT hide .jp-InputArea — JupyterLab renders markdown cell content
   inside it, so hiding it blanks every text slide. --no-input already omits
   code inputs from the export. */

#deck-nav {
    position: fixed; left: 14px; bottom: 12px; z-index: 40;
    display: flex; gap: 8px; font-family: inherit;
}
#deck-nav button {
    background: rgba(255,255,255,0.94);
    border: 1px solid #bbb; border-radius: 5px;
    padding: 5px 11px; font-size: 13px; cursor: pointer; color: #333;
    box-shadow: 0 1px 3px rgba(0,0,0,0.12);
    transition: background 0.15s, border-color 0.15s;
}
#deck-nav button:hover { background: #f0f0f0; border-color: #888; }
#deck-nav button:disabled { opacity: 0.35; cursor: default; }
#deck-nav .key {
    display: inline-block; margin-left: 6px; padding: 0 4px;
    border: 1px solid #ccc; border-radius: 3px;
    font-size: 10px; color: #888; background: #fafafa;
}

#deck-hint {
    position: fixed; bottom: 14px; left: 50%; transform: translateX(-50%);
    z-index: 40; font-size: 13px; color: #666;
    background: rgba(255,255,255,0.9); padding: 4px 12px; border-radius: 12px;
    opacity: 0; transition: opacity 0.3s; pointer-events: none;
}
#deck-hint.visible { opacity: 1; animation: nudge 2s ease-in-out infinite; }
@keyframes nudge {
    0%, 100% { transform: translateX(-50%) translateY(0); }
    50%      { transform: translateX(-50%) translateY(3px); }
}
</style>
"""

nav_html = """
<div id="deck-nav">
  <button id="nav-summary" title="Executive summary (E)">&#8962; Summary<span class="key">E</span></button>
  <button id="nav-sectop"  title="Top of this section (T)">&#8593; Section top<span class="key">T</span></button>
</div>
<div id="deck-hint">&#9660; more detail below</div>
"""

nav_js = """
<script>
(function () {
  function init() {
    if (!window.Reveal || !window.Reveal.getIndices) { return setTimeout(init, 200); }
    var SUMMARY_H = %d;
    var summaryBtn = document.getElementById('nav-summary');
    var secTopBtn  = document.getElementById('nav-sectop');
    var hint       = document.getElementById('deck-hint');

    function toSummary() { Reveal.slide(SUMMARY_H, 0); }
    function toSectionTop() { Reveal.slide(Reveal.getIndices().h, 0); }

    summaryBtn.addEventListener('click', toSummary);
    secTopBtn.addEventListener('click', toSectionTop);

    // Registered bindings also appear in reveal's "?" help overlay
    if (Reveal.addKeyBinding) {
      Reveal.addKeyBinding({keyCode: 69, key: 'E',
        description: 'Go to the Executive Summary'}, toSummary);
      Reveal.addKeyBinding({keyCode: 84, key: 'T',
        description: 'Go to the top of this section'}, toSectionTop);
    }

    function refresh() {
      var idx = Reveal.getIndices();
      secTopBtn.disabled = (idx.v || 0) === 0;
      summaryBtn.disabled = (idx.h === SUMMARY_H && (idx.v || 0) === 0);
      hint.className = Reveal.availableRoutes().down ? 'visible' : '';
    }
    Reveal.addEventListener('slidechanged', refresh);
    Reveal.addEventListener('ready', refresh);
    refresh();
  }
  init();
})();
</script>
""" % SECTION_SUMMARY

# nbconvert loads reveal.js inside a RequireJS callback, so `Reveal` is function-scoped.
# Expose it so the nav buttons and key bindings can reach it.
before = "function(Reveal, RevealNotes){"
after = "function(Reveal, RevealNotes){\n        window.Reveal = Reveal;"
if before not in html:
    print("WARNING: could not expose Reveal — navigation and shortcuts will not work")
else:
    html = html.replace(before, after, 1)

html = html.replace("</head>", scroll_css + "</head>", 1)
html = html.replace("</body>", nav_html + nav_js + "</body>", 1)
html = re.sub(r"height:\s*700", "height: 750", html)

open(html_path, "w").write(html)

# Sanity check: the deck must contain its prose, not just figures. A CSS rule that
# hides .jp-InputArea will blank every markdown slide while leaving images intact,
# which is easy to miss when only checking that the file built.
required = ["Executive Summary", "Most Relevant Findings", "Chapter 7 — Liquidations",
            "Consumer (Personal) Bankruptcies"]
missing = [t for t in required if t not in html]
n_md = html.count("jp-RenderedMarkdown")
if missing or n_md < 20:
    print(f"ERROR: slide text missing from export (markdown blocks={n_md}, absent={missing})")
    sys.exit(1)

size_kb = os.path.getsize(html_path) // 1024
print(f"Post-processed: {html_path}  ({size_kb} KB, {n_md} text blocks)")
