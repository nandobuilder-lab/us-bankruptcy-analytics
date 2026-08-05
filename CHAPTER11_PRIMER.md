# Chapter 11 & Subchapter V — Reference Primer

*Reference note for interpreting the bankruptcy filing data in this project.*
*Written August 2026, against data through 2026 Q2.*

---

## The core correction: Chapter 11 **is** distress

It is tempting to read Chapter 11 as "reorganization, therefore not really in trouble," and
Chapter 7 as "the real failures." That is wrong.

Filing Chapter 11 requires being unable to pay debts as they come due. It is expensive,
public, and destroys credit. **Nobody files casually.** The difference between the chapters
is not *whether* the company is in trouble — it is **what is supposed to happen next**:

| | Chapter 7 | Chapter 11 |
|---|---|---|
| Control | Trustee takes over | Management stays in control ("debtor in possession") |
| Intent | Sell everything, distribute proceeds | Fix the balance sheet and continue |
| Outcome | Business ends | Business *may* survive |

Two qualifications matter when reading the numbers:

**1. Many Chapter 11 cases end in liquidation anyway.** Cases convert to Chapter 7 or confirm
a "liquidating plan." Historically, small-business Chapter 11 success rates were poor — a
large share never confirmed a plan at all. A Chapter 11 filing is an *attempt* to survive,
not evidence of survival. Our data counts filings, not outcomes.

**2. A minority of filers are operationally healthy.** A company with strong cash flow but
too much leverage, or one facing mass-tort liability it cannot quantify, is financially
distressed without being operationally failing. These are the exception, not the rule.

---

## What companies actually do inside Chapter 11

| Type | What it does | Typical filer |
|---|---|---|
| **Balance-sheet restructuring** | Debt-for-equity swap; lenders take ownership | Over-levered but viable business (LBO gone wrong) |
| **Operational restructuring** | Reject leases and executory contracts, close locations | Retail, restaurants — lease rejection is often the *entire* reason to file |
| **§363 sale** | Sell assets free and clear of liens, faster than a plan | Distressed M&A; buyer gets clean title, old entity winds down |
| **Prepackaged / prenegotiated** | Deal agreed with creditors *before* filing; in and out in weeks | Large corporates minimizing disruption |
| **Free-fall** | File with no deal, negotiate inside bankruptcy | Sudden liquidity crisis; highest failure rate |
| **Liquidating Chapter 11** | Wind down under Ch.11 rather than Ch.7 | Management wants control of the sale process |
| **Liability channeling (§524(g))** | Route mass-tort claims into a trust | Asbestos and similar mass-tort defendants |

The two most valuable tools are the **automatic stay** (freezes all collection, buying time)
and the power to **reject executory contracts and leases**.

---

## Subchapter V (SBRA, effective 19 February 2020)

### The problem it solved

Before 2020, small-business Chapter 11 was effectively unusable, for two reasons:

**Cost.** Creditors' committees, disclosure statements, and US Trustee quarterly fees meant
six-figure professional bills — irrational against a $2M debt load.

**The absolute priority rule.** Equity holders could not retain ownership unless creditors
were paid in full. The owner of a struggling family business would go through an expensive
process and *still lose the company*. Rationally, they filed Chapter 7 or simply closed.

### What Subchapter V changed

- **No absolute priority rule** — the owner keeps equity while paying creditors less than in
  full, provided they commit projected disposable income for 3–5 years. **This is the change
  that matters most.**
- **No creditors' committee** and **no disclosure statement** by default
- **Only the debtor may propose a plan** — no competing plans, no loss of control
- **No US Trustee quarterly fees**; a standing trustee acts as facilitator rather than
  displacing management
- **90-day deadline** to file a plan
- Confirmation possible **without any impaired class voting yes**

Net effect: a small business can cut its debt and **keep the company**. That option barely
existed before.

### ⚠️ The eligibility debt ceiling is a moving target

Subchapter V is only available below a debt cap, and that cap has changed repeatedly:

- Started near **$2.7M** at enactment
- Raised to **$7.5M** by the CARES Act (2020)
- That expansion **lapsed in mid-2024**, reverting to an inflation-adjusted figure near **$3M**
- There have been repeated legislative efforts to restore the higher cap

**Verify the current figure before relying on it.** It determines who can use Subchapter V at
all, and therefore how much of the Chapter 11 rise the mechanism can plausibly explain.

---

## How this maps onto our data

A Subchapter V case **is** a Chapter 11 case — the election is made on the petition — so it
flows straight into our `total_ch11` and `biz_ch11` counts. That is the mechanical link
between the 2020 law change and the rise in our series.

### The substitution test

If Subchapter V were purely *reclassifying* existing distress, business Chapter 7 filings
would fall as Chapter 11 rose. They did not:

| 2019 Q2 → 2026 Q2 | Change |
|---|---|
| Business filings, total | 22,483 → 26,941 (**+20%**) |
| Business Chapter 7 | 13,788 → 15,298 (**+11%**) |
| Business Chapter 11 | 6,186 → 9,766 (**+58%**) |

**Both chapters grew.** Chapter 11 grew roughly five times faster, shifting the mix from
27.5% to 36.2% of business filings — but Chapter 7 rising 11% means the pool of failing
businesses is genuinely larger, not merely relabelled.

### Decomposition (2019 Q2 → 2026 Q2, +3,580 business Ch.11 filings)

| Effect | Contribution | Reading |
|---|---|---|
| **Mix** — more failures choosing Ch.11 | +2,353 (**66%**) | The Subchapter V effect |
| **Volume** — more business failures overall | +1,227 (**34%**) | Genuine distress increase |

### The pre-existing trend

Chapter 11's share of business filings was **already climbing before SBRA**:

| Year | Ch.11 share of business filings |
|---|---|
| 2007 | 20.8% |
| 2016 | 25.9% |
| 2019 | 27.2% |
| **2020** | **31.8%**  ← SBRA takes effect |
| 2023 | 35.7% |
| 2026 | 36.2% |

There is a visible step change in 2020 (+4.6pp in one year against a ~+0.8pp/yr trend), but
SBRA **accelerated a trend that predates it** rather than creating one.

### ⚠️ We cannot measure Subchapter V directly

The public US Courts tables **do not break out Subchapter V cases**. Every statement
attributing the Chapter 11 rise to Subchapter V is inference from timing and composition, not
a count. State it as inference in any published analysis.

---

## Reading rules for this project

1. **"Ch.11 is up 58%" overstates the distress signal** — roughly two-thirds is chapter
   substitution.
2. **"It's just Subchapter V" understates it** — business filings overall are up 20%, and
   Chapter 7 business filings rose too.
3. **Filing counts are not outcomes.** We count case initiations. Survival rates are not in
   this data.
4. **Venue ≠ distress.** Large Chapter 11 cases concentrate in Delaware, Houston, and Dallas
   for forum reasons. District-level Ch.11 counts measure *where cases are filed*, not where
   businesses are failing. Strip the major venues before reading geography — see
   [REPORT.md](REPORT.md) §4.4 and notebook 08.
5. **Chapter 11 is ~1.7% of all filings.** It matters far more for credit risk than its
   share of volume suggests, but it does not drive the headline number.

---

## Related files

- [REPORT.md](REPORT.md) — the written analysis; §2.2 and §4.4 cover Chapter 11
- [notebooks/05_chapter11.ipynb](notebooks/05_chapter11.ipynb) — Chapter 11 deep dive
- [notebooks/08_business_filings.ipynb](notebooks/08_business_filings.ipynb) — business filings as the unit of analysis
- [HANDOFF.md](HANDOFF.md) — pipeline state and data licensing constraints
