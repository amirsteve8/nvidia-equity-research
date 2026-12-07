# AI agent instructions and interactions log

Project: FINA 311 AI-Assisted Equity Research Poster, NVIDIA (NVDA). Student: Amir Stevenson. Analysis cutoff: November 17, 2026.

## Setup
- Orchestrator: Claude Opus 5.5 (claude-opus-5-5) in Claude Code. Built the shared data pack, launched both agents, passed reports between them each round, and independently verified key numbers.
- AI-1: Claude Opus agent (general-purpose agent type, model "opus"), tools: web search, web fetch, file read/write.
- AI-2: Claude Sonnet agent (general-purpose agent type, model "sonnet"), tools: web search, web fetch, file read/write.
- Shared inputs: `data_pack.md` (NVIDIA 10-K figures FY2022-FY2026 from the student's ratio workbook; AMD and Broadcom data and Nov 17, 2026 prices from StockAnalysis.com) and `agent_brief.md` (identical instructions for both agents).
- Exchange protocol: Round 1 independent (each agent barred from reading the other's file). Rounds 2-5: each agent reads the other's previous-round report, writes a review log challenging sources/calculations, trends and peers, macro, scenarios and conclusion, and saves a revised report.

## Round 1 prompts (sent in parallel)
AI-1: "You are AI-1 (Claude Opus) in a two-AI, five-round cross-review ... Read agent_brief.md and data_pack.md ... independently write your Round 1 report and save it as audit/AI-1_report_round_1.md ... Verify key facts with WebSearch/WebFetch ... Do not read any AI-2 files."
AI-2: identical, with AI-2 / Claude Sonnet / audit/AI-2_report_round_1.md and "Do not read any AI-1 files."

## Round 1 results (agent summaries)
- AI-1 (Opus): BUY, 12-month target $210 (probability-weighted $210.62). FY2028 EPS: bull $14.10 x 24 = $338; base $11.39 x 18 = $205; bear $6.27 x 15 = $94. Flagged: AMD gross margin basis (GAAP ~50% vs pack 52.5%), dividend raised to $0.25/quarter, investment gains inflating GAAP EPS, untraced $13B intangible purchase and goodwill jump.
- AI-2 (Sonnet): BUY, target $200 (weighted $205.5). FY2028 EPS: bull $13.11 x 25 = $328; base $10.56 x 20 = $211; bear $5.14 x 14 = $72. Verified FY2026 revenue $215.9B, Data Center $193.7B (89.7%), $4.5B H20 charge. Flagged Q3 FY2027 results released after cutoff and the $8.9B FY2026 investment gain.

Orchestrator note after Round 1: AI-1 made several claims AI-2 did not (FY2027 first-half revenue $177.8B, Q3 guide $108B, $0.25 quarterly dividend, board investigation/class action, Oct 6 high of $239.24). These were sent back for verification rather than accepted.

## Round 2 prompts
AI-1: "Round 2. Read the other analyst's Round 1 report at audit/AI-2_report_round_1.md. Critically review it ... revise your own report and save it as audit/AI-1_report_round_2.md, with section 7 Review log ... Also re-verify your own claims that are surprising or that AI-2 does not mention (e.g., the $0.25 quarterly dividend, the board investigation / securities class action, the Oct 6 high of $239.24); if you cannot find a primary or reputable source, remove or flag them."
AI-2: "Round 2. Read the other analyst's Round 1 report at audit/AI-1_report_round_1.md. Critically review it ... Pay special attention to any claim in it you did not find yourself (e.g., FY2027 first-half revenue and Q3 guidance, dividend changes, legal investigations, the stock's recent high) and verify or refute each ... save it as audit/AI-2_report_round_2.md ..."

## Round 2 results
- AI-2 (Sonnet): BUY, target cut to $190 (weighted $195.2; weights 20/50/30). Confirmed AI-1's Q1 FY27 revenue $81.6B, Q2 $96.2B, Q3 guide $108B +/-2%, dividend $0.25/quarter. Caught AI-1 errors: revenue CAGR (68.3%, not 72.4%), a Trefis citation that does not support the investigation claim, bear case only 2.5% below base, Damodaran benchmark includes NVIDIA. Corrected its own FY2027 revenue base ($378B -> $403.3B).
- Orchestrator check: recomputed 4-year revenue CAGR = (215,938 / 26,914)^(1/4) - 1 = 68.3%. AI-2 is correct; AI-1's 72.4% is wrong.
- AI-1 (Opus): BUY, target $210 (weighted $212.04). Added Q3 FY2027 results from the SEC 8-K (revenue $115.8B; Q4 guide $130B +/-3%). Showed AI-2's FY2027 base ($378B) and bear ($313B) were infeasible given nine-month actuals of $293.7B. Corrected AI-2's buyback/FCF share (49.7%), stale dividend yield and industry-median year. Confirmed its own dividend claim ($0.25/quarter from May 18, 2026, per 10-Q) and Oct 6 high ($239.24). Downgraded the board investigation and class action to "news-reported, not primary." Removed an unconfirmed Microsoft capex claim.
- Orchestrator check: confirmed the Q3 FY2027 SEC 8-K (q3fy27pr.htm): revenue $115.8B, gross margin 74.8%, net income $65.3B, diluted EPS $2.70.

## Orchestrator rulings sent before Round 3 (student intervention points)
1. Valuation price stays the Nov 17, 2026 close ($155.46). Q3 FY2027 results, released after the close that day, are treated as a disclosed subsequent event that may inform FY2027 forecasts and must be labeled that way.
2. AI-1 told to fix its revenue CAGR to 68.3% and keep reports to 1,800 words.

## Round 3 prompts
AI-1: ruling above + "read audit/AI-2_report_round_2.md, critically review it ..., revise your own report, and save it as audit/AI-1_report_round_3.md with an updated section 7 Review log."
AI-2: ruling above + "Verify the Q4 guidance yourself from that filing ... read audit/AI-1_report_round_2.md ... AI-1 says your FY27 cases were infeasible and your buyback/FCF and dividend yield figures were wrong, so check that and respond ... save it as audit/AI-2_report_round_3.md."

## Round 3 results
- AI-1 (Opus): BUY, target cut $210 -> $200 (weighted $199.83; weights 20/50/30). Applied rulings; CAGR fixed to 68.3%. Bull $13.90 x 24 = $333.65; base $11.55 x 18 = $207.91; bear $6.48 x 15 = $97.17. Challenged AI-2 for ignoring Q3, an internal inconsistency with its own downgrade trigger, double-counting governance risk, and three sourcing errors.
- AI-2 (Sonnet): BUY, target raised $190 -> $200 (weighted $213.5 less ~6% risk haircut). Verified the Q4 guide itself from the 8-K ($130B +/-3%, GM 71-72%, includes an extra week). Conceded buyback/FCF 49.7%, dividend yield 0.64%, industry median year. Bull $14.23 x 24; base $11.74 x 18; bear $6.39 x 14.
- Orchestrator check: AI-1 warned its file changed after its last edit; re-read AI-1_report_round_3.md and confirmed it shows target $200, weighted $199.83 and CAGR 68.3%. AI-2's note that AI-1 "still prints 72.4%" referred to AI-1's Round 2 file, which is the file it was given.

## Round 4 prompts
Both: "Round 4. Read the other analyst's Round 3 report, critically review it, revise your own, and save as audit/AI-X_report_round_4.md with an updated Review log. Focus on the open disagreements (base FY2028 net margin 52% vs 54%, bear exit P/E 14x vs 15x, risk haircut vs probability weights, Q4 margin step-down, cause of the Nov 9-17 decline) and state for each whether you now agree, partly agree, or still disagree, with evidence."
- Orchestrator correction (student decision): AMD FY2025 gross margin set to the GAAP 50% AMD reports in its Feb 3, 2026 earnings release (ir.amd.com), replacing the 52.5% derived from StockAnalysis's standardized data. Both AIs had flagged the mismatch.

## Round 4 results
- AI-2 (Sonnet): BUY $200 (weighted $202.8; weights 20/50/30). Adopted 15x bear P/E, dropped the 6% haircut (agreed it double-counted), agreed on 52.5% base FY2028 net margin and Amazon capex wording, corrected the Nov 9 date (read the complaint PDF itself).
- AI-1 (Opus): BUY $200 (weighted $200.52). Found a fact neither report had: NVIDIA's board accepted Jensen Huang's resignation as CEO on Nov 11, 2026 (8-K Item 5.02); CFO Colette Kress is interim CEO; Harvey Jones named board chair. Moved to 52.5% base margin and 14x bear P/E. Raised base Q4 to $134B and bear Q4 to $126B (accepted AI-2's point). Added the 53-week FY2027 note.
- Orchestrator check: independently confirmed the CEO resignation in NVIDIA's SEC 8-K (accession 0001045810-26-000082, nvda-20261111.htm) and press release "NVIDIA Announces CEO Transition" (nvidianews.nvidia.com). The company gives no reason; reasons in news reports are unconfirmed and will not be stated as fact on the poster.
- Note: the analysts crossed on the bear multiple (AI-2 moved 14x -> 15x while AI-1 moved 15x -> 14x).

## Round 5 prompt (final)
Both: "Round 5 (final). Read the other analyst's Round 4 report, review it, and save your final report as audit/AI-X_report_round_5.md (1,800 words max) with a final Review log listing every correction made across Rounds 2-5 and the disagreements that remain unresolved. Add a short 'Poster summary' at the end: rating, 12-month target, scenario table (FY2027 revenue, FY2028 revenue, net margin, FY2028 EPS, exit P/E, price, weight), the 3 strongest strengths, 3 weaknesses, and 3 key risks. The CEO resignation is confirmed by NVIDIA's 8-K; do not state any reason for it as fact."

## Round 5 (final) results
- AI-1 (Opus): BUY, $200 (weighted $202.48). Bull $14.03 x 24 = $336.76; base $11.74 x 18 = $211.39; bear $6.54 x 15 = $98.13 (weights 20/50/30). Settled bear multiple at 15x.
- AI-2 (Sonnet): BUY, $200 (weighted $200.9). Bull $14.23 x 24 = $341.6; base $11.74 x 18 = $211.4; bear $6.39 x 14 = $89.5 (20/50/30). Settled bear multiple at 14x. Incorporated the verified CEO resignation.
- The analysts converged on rating, target, base case, weights and the no-haircut method. They crossed a second time on the bear multiple (AI-1 15x, AI-2 14x).

## Student's final decisions for the poster (independent of both AIs)
1. Scenario table: bull from AI-1 ($14.03 x 24), base as agreed ($11.74 x 18), bear EPS from AI-1 ($6.54) at AI-2's 14x. Reason: the stock already trades near 16x normalized FY2027 earnings after the CEO exit, so a bear state should price below that. Weighted value = 0.2(336.72) + 0.5(211.39) + 0.3(91.56) = $200.51. Target $200, BUY.
2. Only figures verified in primary sources appear on the poster: 10-K FY2022-FY2026 statements (student workbook), NVIDIA Q4 FY2026 and Q3 FY2027 releases / 8-Ks, the Nov 11, 2026 CEO transition 8-K, AMD's FY2025 release, StockAnalysis prices. Left off as unverified: the $279B supply-commitment figure, the Megaspeed/DOJ matter, the reason for the CEO's resignation, the board probe details, the buyback authorization ($99B vs $227B reported inconsistently by AI-2 across rounds).
3. AMD gross margin shown on the GAAP basis (50%).
