# Bharat AI Index (BAIX)

**A rules-based index of Indian listed companies that earn revenue from AI.**

📈 **Live index:** [harshapp45.github.io/india-pure-ai-index](https://harshapp45.github.io/india-pure-ai-index)

📘 **Methodology:** [research/methodology.md](research/methodology.md)

Base date **13 November 2026 = 1,000** · end-of-day · updated automatically every trading day

---

## Why BAIX exists

Most "AI" baskets in India are full of indirect plays: power equipment, cables, data-centre real estate and telecom. They may benefit from AI spending, but they don't sell AI.

BAIX takes the opposite approach. A company qualifies only if it has **evidence of AI revenue** in its own filings. AI spending, "AI-powered" marketing, deal wins and company names don't count as evidence.

## How it works (in one minute)

| Step | Rule |
|---|---|
| **Universe** | NSE mainboard equities, screened point-in-time: 2,620 → 2,351 → 755 → 52 → 12 → **8** at the base date |
| **AI evidence** | Each company's AI share of revenue is classed as *Reported*, *Derived* or *Estimated*. Estimated figures drop one bucket (conservative rule), and only data published before the review cut-off is used |
| **Two tiers** | **Pure tier** (AI is core to the business) gets 75% of the index, and the **broad tier** (large companies with a smaller AI share) gets 25% |
| **Weighting** | Free-float market cap × AI score, with a 20% single-stock cap (rule A applies when the pure tier has fewer than 4 stocks) |
| **Reviews** | Twice a year, timed to the SEBI results deadlines: June and December reviews (cut-offs 30 May and 14 November). First regular review: June 2027 |
| **Versions** | **BAIX** (price return) and **BAIX TR** (dividends reinvested) |

Full rules, exclusions, limitations and the version history are in the [methodology](research/methodology.md).

## Base-date constituents (13 Nov 2026)

| Company | Tier | Weight |
|---|---|---|
| E2E Networks | Pure | 25.00% |
| Netweb Technologies | Pure | 25.00% |
| LatentView Analytics | Pure | 25.00% |
| Infosys | Broad | 11.83% |
| TCS | Broad | 7.31% |
| HCL Technologies | Broad | 4.34% |
| LTIMindtree | Broad | 1.16% |
| Fractal Analytics | Broad | 0.36% |

Weights drift with prices between reviews. Today's weights are on the live site.

## Built to be trusted

- **Frozen base date:** base weights, index shares and the divisor are saved in [`data/frozen/2026-11-13/`](data/frozen/2026-11-13/) and are never overwritten.
- **Daily integrity check:** every run confirms the base date still equals 1,000. If price history is changed backwards (for example, by a split adjustment), the run stops.
- **Corporate-action alarms:** splits, bonuses, large special dividends, suspensions and unusual moves are flagged automatically, so a person reviews them.
- **Official data first:** free float comes from exchange shareholding patterns, and official share counts override vendor data.
- **No backfilled history:** the index starts on its base date. The 2024–2026 period is published as a research finding (the qualifying universe grew from 2 companies to 8), not as a backtest that would carry hindsight bias.

## Repository layout

```
src/                 Python code (prices, weights, index level, corporate actions, website data)
data/raw/            Inputs: prices, free float, share counts
data/frozen/         Base-date freeze (never edited)
data/processed/      Daily index levels and current weights
research/            Methodology, AI scores worksheet, screening workbook
docs/                Website (GitHub Pages)
.github/workflows/   Daily update robot (GitHub Actions)
```

## Daily process

After the Indian market closes, a GitHub Actions workflow:
downloads closing prices → checks liquidity → calculates BAIX and BAIX TR from the frozen index shares → checks corporate actions → updates the website → saves everything to this repository.

To run it yourself:

```bash
pip install -r requirements.txt
python src/prices.py
python src/index_level.py 2026-11-13 live
python src/site_data.py
```

## Data sources

Prices: Yahoo Finance (via `yfinance`). Free float: shareholding patterns filed with NSE/BSE. AI revenue: company annual reports, results and investor presentations (each source and date is in the [AI scores worksheet](research/BAIX_AI_scores_worksheet.xlsx)).

## Author

**Harsha Patyal**, Quantitative Research, Mumbai.

> For research and educational purposes only. Not investment advice. BAIX is not affiliated with NSE, BSE or any index provider.

## Licence

© 2026 Harsha Patyal. Licensed under [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/).
You may share and adapt this work with credit, for non-commercial purposes. For commercial use (including licensing the index or building financial products on it), please contact the author.
