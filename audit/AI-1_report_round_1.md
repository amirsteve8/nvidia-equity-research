# AI-1 (Claude Opus) – NVIDIA (NVDA) Equity Research Report – Round 1

Analysis cutoff: November 17, 2026. Price: $155.46 (close, data pack). **Rating: BUY. 12-month price target: $210 (probability-weighted value $210.62, +35%).**

## 1. Data and sources

**Fiscal years differ.** NVIDIA's fiscal year ends on the last Sunday of January, so FY2026 ended Jan 25, 2026, and covers mostly calendar 2025. AMD's FY2025 ended Dec 27, 2025, and Broadcom's ended Nov 2, 2025. The latest peer years therefore end 1 to 3 months before NVIDIA's. Benchmarks for CY2021-CY2025 line up roughly with NVDA FY2022-FY2026.

**What I verified against primary sources:**

| Item | Data pack | Verified value | Source |
|---|---|---|---|
| FY2026 revenue | $215,938M | $215.9B, +65% | [NVIDIA Q4 FY26 release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026) |
| FY2026 net income / diluted EPS | $120,067M / $4.898 | $120,067M / $4.90 | same |
| FY2026 GAAP gross margin | 71.07% | 71.1% (FY25: 75.0%) | same |
| FY2026 Data Center revenue | not in pack | $193.7B (+68%), **89.7% of revenue** | same |
| Other FY26 segments | not in pack | Gaming $16.0B, ProViz $3.2B, Auto $2.3B | same |
| H20 China charge | not in pack | $4.5B in Q1 FY26 (license requirement imposed Apr 9, 2025); $180M release in Q2 FY26 | [Q1 FY26 release](https://investor.nvidia.com/news/press-release-details/2025/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2026/); Q4 FY26 release |
| FY2027 YTD (not a completed year) | not in pack | Q1 $81.6B, Q2 $96.2B (+106% y/y), DC $89.0B (92.5%); H1 GAAP EPS $4.85, non-GAAP $4.09; Q2 GM 75.0% | [Q2 FY27 release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027) |
| Q3 FY27 guidance | not in pack | $108.0B ±2%, GM 74.0% ±50bp, no China DC compute assumed | same |
| AMD FY2025 revenue / EPS | $34,639M / $2.65 | $34.6B / $2.65; DC segment $16.6B | [AMD FY25 release](https://ir.amd.com/news-events/press-releases/detail/1276/) |
| AVGO FY2025 revenue | $63,887M | $63.9B; AI revenue ~$20B | [ConvergeDigest](https://convergedigest.com/broadcom-posts-record-q4-as-ai-growth-accelerates-shares-slide-on-market-jitters/?amp=1) |

Recalculated checks: P/E 155.46 / 4.898 = 31.7; quick ratio (125,605 − 21,403) / 32,163 = 3.24; AMD P/E 503.41 / 2.65 = 190; AVGO P/E 341.60 / 4.77 = 71.6. All match the pack.

**Flags for the student:**
- **AMD gross margin definition.** The pack shows 52.5%. AMD reports a **GAAP gross margin of 50%** and a non-GAAP margin of 52% ([AMD release](https://ir.amd.com/news-events/press-releases/detail/1276/)). StockAnalysis appears to strip some amortization out of cost of goods sold. The poster should say which basis it uses.
- **Dividends.** The pack's FY2026 dividend per share of $0.04 is correct for that year. In FY2027, however, NVIDIA declared $0.25 per quarter and paid $6.0B in dividends in Q2 alone (Q2 FY27 release). Trailing dividend payout and yield ratios will badly understate the current policy.
- **FY2026 other income.** It includes an ~$8.9B investment gain (pack note), and H1 FY27 GAAP EPS of $4.85 vs non-GAAP $4.09 shows gains are still inflating GAAP profit. My scenarios use normalized net margins with no investment gains.
- **Not verified.** The $13.0B "purchase of intangible assets / licenses" and the goodwill jump from $5.2B to $20.8B in FY2026 are not in any filing I opened. The student should tie them to the 10-K notes. I also did not independently verify the FY-end stock prices or the ReadyRatios and Damodaran benchmarks.

## 2. Five-year ratio trends (FY2022 to FY2026)

| Category | Ratio | FY22 | FY23 | FY24 | FY25 | FY26 | Industry (latest) |
|---|---|---|---|---|---|---|---|
| Liquidity | Current | 6.65 | 3.52 | 4.17 | 4.44 | 3.91 | 3.10 |
| | Quick | 6.05 | 2.73 | 3.67 | 3.88 | 3.24 | 1.83 |
| Leverage | Debt/capital | 0.29 | 0.33 | 0.18 | 0.10 | 0.05 | 0.26 |
| | TIE (x) | 43 | 16 | 128 | 330 | 503 | 23 |
| Asset mgmt | DIO (days) | 101 | 162 | 116 | 113 | 125 | 136 |
| | DSO (days) | 63 | 52 | 60 | 65 | 65 | 62 |
| | Total asset turnover | 0.61 | 0.66 | 0.93 | 1.17 | 1.04 | 0.54 |
| Profitability | Gross margin | 64.9% | 56.9% | 72.7% | 75.0% | 71.1% | 59.0% |
| | Net margin | 36.2% | 16.2% | 48.9% | 55.9% | 55.6% | 30.5% |
| | ROE | 36.7% | 19.8% | 69.2% | 91.9% | 76.3% | 31.4% |
| Market value | P/E (FY-end) | 59.1 | 116.5 | 51.0 | 48.4 | 38.2 | 70.1 |
| | M/B | 21.4 | 22.7 | 34.9 | 43.9 | 28.9 | n/a |

**Liquidity.** Liquidity stays strong, but it is falling from a very high base. The FY2023 drop came from crypto- and gaming-related inventory and the use of securities for buybacks. FY2026 slipped to a 3.91 current ratio because accrued liabilities nearly doubled (supply and capacity commitments) and inventory rose to $21.4B for the Blackwell ramp. The cash ratio of 1.95 still covers every current liability twice over.

**Leverage.** NVIDIA is effectively debt-free. Total debt has stayed flat at about $8.5B while equity grew six-fold, so debt/capital fell from 0.33 to 0.05 and interest coverage exceeds 500x. NVIDIA returns capital through buybacks ($48.0B in FY26) rather than borrowing.

**Asset management.** Total asset turnover improved from 0.61 to 1.04, about twice the industry median, because revenue grew faster than the asset base. FY2026 fell back from 1.17 because of $22B in strategic investments and $15.6B of new goodwill. Days inventory outstanding rose to 125 (inventory doubled), which is still below the 136-day industry median. Supply is being built ahead of the Rubin ramp, so this is not yet a demand warning. DSO of about 65 days reflects a concentrated hyperscaler customer base.

**Profitability.** FY2023 was the low point: gaming inventory corrections plus the $1.35B Arm termination charge. FY2024-FY2025 then expanded margins sharply on H100 pricing power. FY2026 gross margin fell 3.9 points because of the $4.5B H20 write-down and the cost of ramping Blackwell systems (NVIDIA release). Without the H20 charge it would have been about 73%. In Q2 FY27 gross margin was back at 75.0%. ROE fell from 92% to 76% partly because equity doubled, not because profitability weakened. DuPont: 55.6% margin × 1.04 turnover × 1.31 multiplier.

**Market value.** The P/E has de-rated from 116x (trough earnings in FY23) to 38x at FY26 year-end and **31.7x trailing** today. The stock fell from a 52-week high of $239.24 on Oct 6, 2026, to $155.46, about −35%, while earnings kept rising ([Trefis, Nov 11, 2026](https://www.trefis.com/stock/nvda/articles/624393/what-just-happened-to-nvidia-stock/2026-11-11)). On my base FY2027 EPS of about $9.20 (405 × 0.55 / 24.2), NVDA trades at only **~16.9x forward earnings**.

## 3. Peer comparison (AMD, Broadcom)

**Why these peers.** AMD is NVIDIA's only merchant GPU competitor (Instinct MI-series), and its Data Center segment brought in $16.6B in FY25. Broadcom is the leading maker of custom AI accelerators (ASICs, such as Google TPU and Meta MTIA) and AI networking, with about $20B of AI revenue in FY25. Together they represent NVIDIA's two competitive threats: rival GPUs and in-house chips. All ratios use the same definitions, latest fiscal-year balances and the Nov 17, 2026 price.

| Ratio | NVDA FY26 | AMD FY25 | AVGO FY25 |
|---|---|---|---|
| Current / Quick | 3.91 / 3.24 | 2.85 / 2.01 | 1.71 / 1.58 |
| Debt/assets | 0.041 | 0.052 | 0.388 |
| Asset turnover | 1.04 | 0.45 | 0.37 |
| Gross margin | 71.1% | 52.5% (GAAP 50%) | 77.3% |
| Operating margin | 60.4% | 10.8% | 41.3% |
| Net margin | 55.6% | 12.5% | 36.2% |
| ROE | 76.3% | 6.9% | 28.4% |
| P/E (trailing) | 31.7 | 190.0 | 71.6 |
| Revenue CAGR FY21/22→FY25/26 | 72.4% (4 yrs) | 20.5% | 23.4% |

CAGR math: NVDA (215,938 / 26,914)^(1/4) − 1 = 72.4%; AMD (34,639 / 16,434)^(1/4) − 1 = 20.5%; AVGO (63,887 / 27,450)^(1/4) − 1 = 23.4%.

**Interpretation:**
- NVIDIA leads every profitability and efficiency measure except gross margin. Broadcom's 77% gross margin reflects its high-margin VMware software business.
- Broadcom's operating margin is lower because of VMware amortization, and its debt of $66.5B (debt/assets 0.39) comes from that acquisition.
- AMD's GAAP margins are weighed down by about $2B+ a year of Xilinx/ZT amortization, which is why its P/E of 190x overstates how expensive it is.
- On trailing P/E, NVIDIA is the **cheapest** of the three despite the highest growth and ROE.
- Comparability caveat: the peer years end 2-3 months earlier, and the peers' accounting differs (acquisition amortization, Broadcom's FY24 tax item).

## 4. Industry and macro drivers

1. **Hyperscaler AI capex, the demand driver.** Amazon, Microsoft, Alphabet and Meta are guiding to roughly **$700-725B of combined 2026 capex** ([Yahoo Finance](https://finance.yahoo.com/markets/article/magnificent-7-earnings-rush-reveals-ai-spending-surge-with-hyperscaler-capex-set-to-reach-725-billion-in-2026-224901707.html)).
   - Alphabet held its $195-205B range in October 2026 and said 2027 capex will rise "significantly." Microsoft reportedly trimmed its calendar-2026 figure slightly ([Trustnet](https://www.trustnet.com/news/13487548/tech-giants-earnings-round-up-markets-disappointed-as-ai-spend-starts-to-bite)).
   - Secondary sources disagree on individual company figures, so I treat the total as approximate.
   - **Effect:** with 92.5% of NVIDIA's revenue in Data Center, any pause in capex hits it directly. This is the swing factor between my bull and bear cases.
2. **Export controls and China.** The April 2025 H20 license requirement cost $4.5B in write-downs plus about $2.5B of Q1 FY26 sales that could not be shipped and about $8B of lost Q2 FY26 revenue ([Q1 FY26 release](https://investor.nvidia.com/news/press-release-details/2025/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2026/)). NVIDIA's guidance still assumes **zero China Data Center compute revenue** (Q2 FY27 release). **Effect:** China is now upside optionality rather than a base-case input, but geopolitics remains a tail risk. Reports that NVIDIA's board opened an investigation into whether CEO Jensen Huang was targeted by foreign intelligence are part of that risk ([Trefis](https://www.trefis.com/stock/nvda/articles/624393/what-just-happened-to-nvidia-stock/2026-11-11)).
3. **TSMC CoWoS packaging supply.** Morgan Stanley estimates TSMC CoWoS capacity at about 120-130k wafers/month by end-2026, with NVIDIA holding about 60% of 2026 capacity. KGI forecasts about 170k by end-2027 ([KGI via search summary](https://www.kgi.com.hk/en/-/media/files/kgishk/research-reports/tw-reports/tsmc_2330-tt_09032026e.pdf)). These are analyst estimates, not TSMC disclosures. **Effect:** capacity caps how fast NVIDIA can ship, but its majority allocation keeps rivals supply-limited too. Capacity growing about 30% in 2027 supports my base-case FY28 growth of 25%.
4. **Custom ASIC competition.** Broadcom's AI revenue grew 65% to about $20B, and Broadcom is the second-largest CoWoS customer. **Effect:** ASICs cap NVIDIA's pricing power over time, which is why my base case shows margins easing.
5. **Market sentiment and rates.** A hot October CPI print, a 9.3% one-day drop on Nov 5 and a securities class action filed Nov 9 pushed the stock down ([Trefis](https://www.trefis.com/stock/nvda/articles/624393/what-just-happened-to-nvidia-stock/2026-11-11)). **Effect:** these moved the valuation multiple, not reported earnings.

## 5. Scenarios (FY2028 = year ending Jan 2028)

**FY2027 build** (H1 actual $177.8B):
- Bull: Q3 $112B + Q4 $125B = $415B
- Base: Q3 $110B (NVIDIA has beaten its own guidance in recent quarters) + Q4 $117B = $405B
- Bear: Q3 $108B + Q4 $109B = $395B

Net margins are normalized (no investment gains). Base: 75% gross margin, opex about 10% of revenue and a 16-18% tax rate (Q2 FY27 guidance) imply about 55% for FY27 and 54% for FY28. The price is FY2028 EPS × exit P/E, which serves as the 12-month value (by Nov 2027 the market will be pricing FY2028 earnings).

| Assumption | Bull | Base | Bear |
|---|---|---|---|
| FY27 revenue (growth) | $415B (+92%) | $405B (+88%) | $395B (+83%) |
| FY28 revenue growth | +45% | +25% | −15% (capex digestion) |
| FY28 revenue | $601.8B | $506.2B | $335.8B |
| FY28 net margin | 56% (GM ~76%) | 54% (GM ~74%) | 45% (GM ~67%, pricing pressure) |
| FY28 net income | $337.0B | $273.4B | $151.1B |
| Diluted shares | 23.9B | 24.0B | 24.1B |
| **FY28 EPS** | **$14.10** | **$11.39** | **$6.27** |
| Exit P/E | 24x | 18x | 15x |
| **Implied price** | **$338** | **$205** | **$94** |
| Probability | 25% | 50% | 25% |

**Math (base):** 405 × 1.25 = 506.2; 506.2 × 0.54 = 273.4; 273.4 / 24.0 = $11.39; × 18 = $205. Shares: 24.0B vs 24.29B Q2 FY27 weighted diluted, reflecting $99B of remaining buyback authorization.

**Probability-weighted value:** 0.25(338.4) + 0.50(205.0) + 0.25(94.0) = **$210.62**.

**Key risks by scenario:**
- **Bull:** depends on Rubin launching on time, China reopening and hyperscalers' 2027 capex topping $1T.
- **Base:** the risks are ASIC share gains and gross margin easing toward 74%.
- **Bear:** a hyperscaler capex pause after 2026, a CoWoS or power bottleneck, wider export bans, or governance and litigation fallout (the Nov 2026 board investigation and class action).

The bear P/E of 15x matches the trough multiple of a cyclical semiconductor company.

## 6. Investment conclusion

**BUY, 12-month price target $210** (probability-weighted $210.62 vs $155.46, implying **+35%**). Even the 18x base multiple is below NVDA's five-year FY-end P/E range of 38-117x and below the semiconductor industry's 70x (Damodaran, from the data pack).

The thesis rests on four points:
- **Earnings momentum:** FY27 H1 revenue was up about 100% y/y, and Q3 is guided to $108B.
- **A strong balance sheet:** debt/capital is 0.05, with $62.6B of cash and securities.
- **Peer-leading returns:** 76% ROE, with the lowest P/E in its peer group.
- **A 35% de-rating since October** driven by sentiment and governance headlines rather than lower earnings.

What would change the call:
- The bear case gets 25% weight because nearly 90% of revenue depends on a few hyperscalers.
- Q3 FY27 results come out on Nov 17, 2026, after the analysis cutoff. A miss on the $108B guidance, or Q4 guidance at or below $110B, would push me to **Hold**.
- So would evidence that the board investigation involves financial reporting.
