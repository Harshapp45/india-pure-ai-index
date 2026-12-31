# Bharat AI Index (BAIX): Index Methodology

**Version 1.6 · 31 December 2026**
Author: Harsha Patyal · Repository: github.com/Harshapp45/india-pure-ai-index · Live index: harshapp45.github.io/india-pure-ai-index

> For research and educational purposes only. Not investment advice. The index is not affiliated with NSE, BSE or any index provider.

---

## 1. Objective

The **Bharat AI Index (BAIX)** tracks Indian listed companies that **earn revenue from artificial intelligence**: AI compute, AI systems, AI software and AI services.

It deliberately **excludes** companies that benefit from AI only indirectly, such as power equipment, cables, metals, telecom towers, data-centre real estate and non-AI semiconductors. Those "picks and shovels" sectors are already covered by broader AI-ecosystem benchmarks such as the Nifty AI Catalysts Index, which applies no AI-revenue test.

## 2. Index family

| Index | Code | Description |
|---|---|---|
| Bharat AI Index | **BAIX** | Headline index (price return) |
| Bharat AI Total Return Index | **BAIX TR** | BAIX with dividends reinvested |

*v1.0 proposed two separate indices (BAIX and BAIX-E). Research showed the eligible universe was too small to support two indices, so v1.1 merged them into one index with two tiers (Section 7).*

## 3. Base date, calculation and history

- **Base date and value:** **13 November 2026 = 1,000** (closing level).
- **First live trading day:** **16 November 2026**.
- **Why this date:** under SEBI LODR Regulation 33, listed companies must publish quarterly results within 45 days of quarter end. The deadline for July–September (H1 FY27) results was **14 November 2026** (a Saturday), so 13 November was the last trading day before it: the earliest date on which every eligible company's half-year results were guaranteed to be public.
- **Base-date freeze:** the constituents, AI scores, free float and share counts were saved on 13 November 2026 (`data/frozen/2026-11-13/`). The base-date weights, index shares and divisor were then calculated from the 13 November closing prices and saved in the same folder. The calculation refuses to overwrite a freeze, so published history cannot be rewritten.
- **Base date vs public launch:** calculation runs from the base date. The public launch follows once documentation is complete. No rule was changed after performance became visible.
- **End-of-day index:** BAIX is calculated once per trading day from closing prices. It is not a real-time index. Real-time calculation would need a licensed data feed and matters only once products track the index (Nifty AI Catalysts is also end-of-day).
- **Why no history before the base date:** screening showed that before late 2025 almost no Indian listed company reported AI revenue. Point-in-time, only 1–2 companies met the pure-tier rules at each review from June 2024 to December 2025 (3 in June 2026), and Fractal Analytics was not listed until February 2026. Any 2024–2026 "backtest" with today's constituents would carry hindsight bias. That period is published instead as a **research finding** (the qualifying universe grew from 2 companies, 1 of them pure-tier, in June 2024 to 8 at the base date; see the Universe growth sheet in the AI scores worksheet).
- **Comparisons shown on the website** (all rebased to 1,000 on the base date): Nifty 50, Nifty IT, Nifty Smallcap 250, gold (Nippon India Gold ETF on NSE), the Global X Artificial Intelligence & Technology ETF (AIQ) and the Nasdaq-100. The two US series are converted to rupees and lag by one trading day, because US markets close after Indian ones.

## 4. Eligible universe (screening funnel)

At each review:

1. **Listing:** equity shares (EQ series) on the **NSE mainboard**. SME-platform stocks, ETFs, REITs and InvITs are excluded.
2. **Size and liquidity:**
   - **average** free-float market capitalisation over the 6 months to the cut-off ≥ **₹1,000 crore** (an average, so a short price dip cannot decide membership)
   - average daily traded value over the 6 months to the cut-off ≥ **₹5 crore**
   - Both are calculated directly (`src/liquidity.py`) and checked every trading day against the next cut-off. Membership of the Nifty Total Market Index is used only as the first screening stage.
3. **Listing history:** at least **6 months** at the cut-off date.
4. **Industry:** NSE industry classification of **Information Technology** or **Telecommunication**.
   - *Known limitation:* companies in other sectors are not screened. They are covered by the watchlist (Appendix B) and the rule is reviewed annually.
5. **AI revenue evidence:** the company must have AI revenue evidence under Section 5.

Funnel counts are published at every review. The launch screen ran **2,620** NSE equities → **2,351** EQ series → **755** Nifty Total Market → **52** IT and Telecom → **12** with AI revenue evidence → **8** constituents.

## 5. AI exposure score

### 5.1 AI share buckets

| AI share of revenue | AI score |
|---|---|
| ≥ 50% | **1.00** |
| 20% to < 50% | **0.50** |
| 5% to < 20% | **0.25** |
| < 5% | **0** (not eligible) |

### 5.2 Evidence hierarchy

1. **Reported:** the company discloses an AI segment or an AI share of revenue.
2. **Derived:** the company discloses AI revenue as an amount (actual or annualised run-rate), which is divided by total revenue for the matching period.
3. **Estimated:** no disclosure. The share is estimated under Section 5.6.

### 5.3 What counts as AI revenue

**Test:** is the customer paying *for* AI?

- **Counts:** revenue the company itself labels as AI: selling AI services, AI platforms, AI systems or AI compute.
- **Does not count:**
  - revenue from products that are merely **powered by** AI (for example AI-targeted advertising or AI-featured loyalty software)
  - **AI spending** by the company (GPUs bought, AI tools used internally): spending shows a company uses AI, not that customers pay for it
  - **deal wins, order book, pipeline or TCV** shares (future contracts, not revenue)
  - **workforce metrics** (for example "% of employees AI-certified")
  - **AI patents**, partnerships, awards or qualitative statements
  - **company names, branding and self-descriptions** (for example "an enterprise AI company", or a company renamed to include "AI")
- **Bundled labels** that combine AI with non-AI work (for example "AI-led engineering, data and cloud services") are treated as **Estimated**, not Reported.

### 5.4 Conservative rule (protection against "AI-washing")

Where the AI share is **Estimated**, the company is placed **one bucket lower** than the estimate suggests.

### 5.5 Point-in-time rule

At each review, only information **published on or before the cut-off date** is used. The **disclosure date** matters as well as the number: a figure first published after the cut-off cannot be used, even for an earlier period. The latest disclosure published before the cut-off is used, even if it is from an earlier period.

### 5.6 How estimates are made

An estimate must rest on one of two things, in this order:

1. **The nature of what is sold.** Where the product itself is AI by nature (for example GPU cloud capacity used to train and run AI models), the share may be estimated from the company's described business mix.
2. **Disclosed peers.** Otherwise the estimate is anchored to the closest peer that does disclose. Example: Fractal Analytics does not split AI revenue; its closest peer, LatentView Analytics, reports 28% of revenue from AI projects; Fractal is therefore estimated at 20–50% and, after the conservative rule, scored 0.25 (decided 13 November 2026).

Every score is recorded with its evidence level, source, publish date and notes in the AI scores worksheet (`research/BAIX_AI_scores_worksheet.xlsx`).

## 6. Constituent selection

- **New entrant:** AI score ≥ **0.25** (AI share ≥ 5% after the conservative rule) and passes Section 4.
- **Existing constituent stays if** (buffer rule):
  - **Pure tier:** reported or derived AI share ≥ **15%**, and average free-float market cap ≥ **₹750 crore**.
  - **Broad tier:** reported or derived AI share ≥ **4%**, and average free-float market cap ≥ **₹750 crore**.
- **Minimum constituents:** the index targets at least **5** constituents. If fewer qualify, the index is still calculated, the single-stock cap is relaxed to 100% ÷ N, and the shortfall is disclosed in the review announcement.

## 7. Weighting: two tiers with fixed budgets

### 7.1 Tiers

| Tier | Rule | Target budget |
|---|---|---|
| **Pure tier** | AI score ≥ 0.50 (AI share ≥ 20%) | **75%** of the index |
| **Broad tier** | AI score = 0.25 (AI share 5–20%) | **25%** of the index |

The tier budget stops very large, partly-AI companies (for example large IT services firms) from dominating companies whose business is mainly AI.

### 7.2 Weights within each tier

Within each tier, raw weight = free-float market cap × AI score, using closing prices on the effective date. Weights are then scaled to the tier's budget.

### 7.3 Caps and budget adjustment

- **Single-stock cap:** **20%** of the index.
- **Pure-tier cap exception ("rule A"):** if the pure tier has **fewer than 4** stocks, the cap for pure-tier stocks rises to **75% ÷ number of pure stocks**, so the 75% budget is always met. It switches off automatically once a 4th pure stock qualifies. *At the base date the pure tier had 3 stocks, so the pure-tier cap was 25%.*
- **Budget adjustment:** if a tier still cannot hold its budget under its cap, its budget shrinks to its capacity and the difference moves to the other tier.
- **If a tier is empty,** the other tier receives 100%.
- **If total capacity is below 100%** (fewer than 5 stocks in total), the cap is raised to 100% ÷ N.
- Excess weight above a cap is redistributed within the same tier, in proportion to weight. This is repeated until no constituent exceeds the cap.

### 7.4 Free float

- **Free float = 100% − promoter and promoter group holding**, taken from the company's quarterly **shareholding pattern** filed with the exchange.
- Shares held by non-promoter strategic investors, pre-IPO investors, governments and locked-in shareholders count as free float (a simplification; see Section 12).
- Free float is refreshed at every review from the latest pattern. SEBI LODR Regulation 31 requires patterns within 21 days of quarter end, so the latest one is always public before each cut-off.
- Free data sources are used only as a cross-check. A gap above **10 percentage points** is investigated. At the October 2026 check, Yahoo Finance was wrong by more than 10 points for 5 of 12 candidates.

### 7.5 Share counts

- Shares outstanding come from Yahoo Finance, **overridden by official figures** (company filings) where they differ.
- Share counts are checked at every review against market capitalisation ÷ price. A gap above **1%** is investigated. At the November 2026 check, Fractal's count was 0.95% stale (ESOP allotments since June) and was overridden with the September 2026 filing (`data/raw/shares_official.csv`).

## 8. Review schedule

- **Frequency:** semi-annual. Reconstitution and rebalancing happen at the same review.
- **Effective date:** after the close of the **last trading day of June and December**.
- **Cut-off date:** anchored to SEBI results-disclosure deadlines, not to the calendar month:
  - **June review:** **30 May**, the deadline for annual audited results (60 days after the financial year end)
  - **December review:** **14 November**, the deadline for July–September results (45 days after quarter end)
  - If the deadline is not a trading day, the previous trading day is used.
- **First regular review:** **June 2027** (cut-off 30 May 2027). The December 2026 review is not held, because the base-date composition already used the same information set.
- **Announcement:** at least **two weeks** before the effective date.
- **Weight drift:** between reviews, weights move with prices and may exceed the caps or budgets. This is an accepted trade-off for lower turnover. Current (drifted) weights are published daily.

## 9. Index calculation

```
Index level(t) = Σ [ Price(i,t) × Index shares(i) ] / Divisor
```

- **Index shares** are fixed at each review so that each constituent's value matches its target weight on the effective date. They are stored in a frozen file and never recalculated afterwards.
- The **divisor** is set so that the index equals 1,000 at the base-date close (base date 13 November 2026: divisor 1,000,000 on a notional ₹100 crore index). It is adjusted at reviews and corporate actions so the level does not jump because of a change in composition.
- **Integrity check:** every day the calculation confirms that the frozen index shares still give exactly 1,000 at the base-date close. If they do not (almost always a split or bonus adjusted backwards by the price source), calculation stops and nothing is published until a human has checked it.
- **BAIX TR:** cash dividends are reinvested across the whole index on the ex-dividend date: TR(t) = TR(t−1) × [PR(t) + dividend points(t)] ÷ PR(t−1).
- **Missing data:** a day on which no constituent has a closing price yet is skipped, never carried forward as a flat day. It is filled in by the next run.
- **Provisional levels:** if some constituents have a closing price but others do not yet, the missing stocks use their previous close and the level is **provisional**. The gap is logged in `data/processed/data_warnings.csv` and raises an alarm. The level is restated automatically once the price arrives; the index runs each trading evening and again the next morning to catch late prices. Restatements are recorded in the version history.
- **Closing prices only:** a run that starts before 16:00 IST (NSE closes at 15:30) ignores that day's prices, so a live intraday price is never saved as a close. The day's close is recorded by the evening run.
- **Candlestick chart (display only):** the website can show daily candles. Open = the constituents' opening prices × index shares ÷ divisor (same formula as the close). High and low use the constituents' own daily highs and lows, so they are an approximate upper/lower bound: the stocks do not all reach their high or low at the same minute. Candles are never used to calculate, review or restate the index.

## 10. Corporate actions and identifiers

Corporate actions are detected automatically every trading day (`src/corporate_actions.py`). Splits, bonuses, special dividends (≥ 5% of price), suspensions and unusually large price moves raise an **alarm**: the daily run is marked failed and the maintainer is notified by email. Treatment is then applied by a human:

| Event | Treatment |
|---|---|
| Stock split or bonus issue | Index shares are adjusted. No divisor change. |
| Rights issue | Price adjustment, with a divisor change. |
| Merger, acquisition or delisting | The stock is removed and its weight is redistributed within its tier. |
| Suspension or move to a restricted series | The stock is removed at the last traded price. |
| Special dividend | Price adjustment in BAIX. Reinvested in BAIX TR. |
| Ordinary dividend | No change to BAIX. Reinvested in BAIX TR. |
| **Name or symbol change** | The index follows the **company**, not the ticker. Changes are logged in `data/raw/symbol_changes.csv` (for example LTIM → LTM, 17 March 2026). |

## 11. Data sources

- **Prices and volumes:** Yahoo Finance (NSE listings), downloaded every trading day by an automated job. A one-ticker failure never erases stored history.
- **Universe and industry:** NSE equity list (EQUITY_L.csv) and the Nifty Total Market constituent list.
- **Free float:** quarterly shareholding patterns (via company filings and Screener.in).
- **AI share of revenue:** company press releases, investor presentations, annual reports and earnings-call transcripts. **Primary sources are preferred.** AI-generated summaries are never recorded as sources.

## 12. Known limitations

- **Very small, concentrated universe.** Eight constituents at the base date; three pure-tier stocks hold 75%.
- **Concentration and liquidity.** Under rule A, LatentView Analytics (free-float market cap about ₹1,500 crore at the base date) carries 25% of the index. A fund tracking BAIX would find it hard to buy at that weight.
- **Inconsistent AI revenue definitions.** TCS reports an annualised run-rate of AI embedded across its services; HCLTech reports only "Advanced AI"; Infosys reports a percentage. Scores are not perfectly comparable.
- **Estimates require judgement.** E2E Networks (no split of GPU and other cloud revenue) and Fractal Analytics (no AI revenue split) are scored by estimate under Section 5.6.
- **Segment definitions change.** For example, Netweb's "AI systems and enterprise workstations" segment later became "AI Systems".
- **Free-float simplification.** Only promoter holdings are excluded. Locked-in shares (for example 20.88% of Fractal at September 2026) and strategic stakes (for example L&T in E2E) count as free float.
- **Free price data.** Prices come from Yahoo Finance, not a licensed exchange feed. Closing prices are not yet routinely reconciled with NSE bhavcopy.
- **Present-day screening list.** The launch screen used the current Nifty Total Market list rather than historical lists.
- **Single maintainer.** Reviews and judgement calls are made by one person and documented in the repository.

## 13. Version history

| Version | Date | Change |
|---|---|---|
| 1.0 (draft) | October 2026 | First version |
| 1.1 (draft) | October 2026 | Merged BAIX and BAIX-E into one tiered index (75% pure / 25% broad). Added the AI revenue definition rules (5.3), the disclosure-date rule, the broad-tier buffer and symbol-change handling. |
| 1.2 (draft) | October 2026 | Base date 13 November 2026. Review cut-offs anchored to SEBI LODR results deadlines (30 May / 14 November). December 2026 review not held. |
| **1.3** | **23 November 2026** | **Index live.** Base-date freeze and integrity check (3, 9). End-of-day statement (3). Size test uses the 6-month average and is calculated directly (4). AI spending and company names are not evidence (5.3). How estimates are made, with peer anchoring (5.6). Rule A pure-tier cap exception (7.3). Free-float and share-count procedures (7.4, 7.5). Automated corporate-action alarms (10). Data sources corrected to Yahoo Finance (11). Limitations expanded (12). Appendices A and B added. |
| 1.4 | 1 December 2026 | Universe-growth figures in Section 3 corrected to match the AI scores worksheet (LatentView FY26 AI share of 28% was reported on 16 May 2026, before the June 2026 cut-off). No rule changes. |
| 1.5 | 2 December 2026 | Provisional-level rule for missing closing prices, with alarm and next-morning re-run (9). **Restatement:** 30 Nov 2026 level restated from 975.10 to 986.21; E2E's closing price was missing when the level was first calculated. |
| 1.6 | 31 December 2026 | Closing-prices-only rule: runs before 16:00 IST skip that day (9). **Restatement:** on 29 and 30 Dec 2026 a delayed morning run saved mid-session prices (894.67 and 865.86); the evening runs restated them to the closes, 898.23 and 863.00. Candlestick chart added as display only (9). No rule changes to selection or weighting. |

---

## Appendix A: Base-date constituents (13 November 2026)

| Company | NSE symbol | Tier | AI share (evidence) | AI score | Weight at base date |
|---|---|---|---|---|---|
| E2E Networks | E2E | Pure | ≥ 50%, GPU cloud (Estimated, business model) | 0.50 | 25.00% |
| Netweb Technologies | NETWEB | Pure | 59.9% of H1 FY27 revenue (Reported) | 1.00 | 25.00% |
| LatentView Analytics | LATENTVIEW | Pure | 28% of FY26 revenue (Reported, 16 May 2026) | 0.50 | 25.00% |
| Infosys | INFY | Broad | 10.5% of revenue, Q2 FY27 (Reported) | 0.25 | 11.83% |
| Tata Consultancy Services | TCS | Broad | about 10%, $3.1bn annualised (Derived) | 0.25 | 7.31% |
| HCL Technologies | HCLTECH | Broad | 5.9%, Advanced AI $219m of $3,724m (Derived) | 0.25 | 4.34% |
| LTM (formerly LTIMindtree) | LTM | Broad | about 12% (CEO statement, July 2026) | 0.25 | 1.16% |
| Fractal Analytics | FRACTAL | Broad | 20–50% (Estimated, peer-anchored to LatentView) | 0.25 | 0.36% |

Source: `data/frozen/2026-11-13/index_shares.csv`. Weights are calculated at the 13 November 2026 close and drift with prices until the next review.

## Appendix B: Watchlist

Companies that do not qualify today but are checked at every review:

| Company | Why it is watched |
|---|---|
| Persistent Systems, Coforge, Intellect Design, Happiest Minds | Passed the evidence screen but score 0 (no disclosed AI revenue, or below 5%) |
| Mastek | About 45% of new order book from AI deals (bookings, not revenue) |
| Aurionpro Solutions | Owns Arya.ai; would qualify if its revenue were disclosed separately |
| Tata Communications | Launched the Vayu AI cloud; no AI revenue disclosed |
| Bharti Airtel (Nxtra) | Data centres; would need AI-specific revenue, not space rental |
| Tata Elxsi | AI used for its own productivity; no AI revenue disclosed |
| Kaynes Technology, CG Power, MosChip | Semiconductor packaging and design; would need revenue from AI chips |
