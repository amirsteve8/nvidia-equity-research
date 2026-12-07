# NVIDIA Equity Research with a Two-AI Cross-Review

An equity research poster on NVIDIA (NVDA): five years of ratio analysis from 10-K data, a peer comparison with AMD and Broadcom, industry drivers, and bull/base/bear scenario valuation. The research was run as an AI workflow: two independent AI analyst agents worked from one shared data pack, then reviewed each other's reports for 5 rounds, with every key number checked against primary sources.

Built for FINA 311 at Howard University (Fall 2026). Analysis cutoff: November 17, 2026.

![Revenue growth](charts/c1_growth.png)

## Result

- Revenue grew from $26.9B (FY2022) to $215.9B (FY2026), a 68.3% annual rate.
- Rating: **BUY**, 12-month target **$200** (probability-weighted value $200.51 vs. $155.46 at the cutoff).
- Full poster: [poster.pdf](poster.pdf)

## How the AI workflow ran

| Step | What happened |
|---|---|
| Shared input | [`data_pack.md`](data_pack.md): 10-K figures FY2022 to FY2026, ratios, peer data, prices |
| Instructions | [`agent_brief.md`](agent_brief.md): same brief for both agents, sources required for every key number |
| Round 1 | AI-1 (Claude Opus) and AI-2 (Claude Sonnet) each wrote an independent report |
| Rounds 2 to 5 | Each agent reviewed the other's report and revised its own |
| Log | [`audit/interaction_log.md`](audit/interaction_log.md) plus every round's report in [`audit/`](audit/) |

Errors the cross-review caught: a wrong revenue growth rate (72.4% corrected to 68.3%), infeasible FY2027 forecasts, a stale dividend yield, a non-GAAP peer margin, and a double-counted risk haircut. Round 4 also surfaced a material event (the CEO's resignation on Nov 11, 2026), which was confirmed in the 8-K before it went into the valuation.

## Charts

`make_charts.py` builds the six poster charts with matplotlib:

```bash
pip install matplotlib numpy
python make_charts.py   # writes charts/*.png
```

| | |
|---|---|
| ![Margins](charts/c2_margins.png) | ![Liquidity](charts/c3_liquidity.png) |
| ![Returns](charts/c4_returns.png) | ![Peers](charts/c6_peers.png) |

## Files

- `poster.html`: the poster layout, printed to `poster.pdf`
- `make_charts.py`: chart generation
- `data_pack.md`, `agent_brief.md`: agent inputs
- `audit/`: all 10 agent reports and the interaction log

*Student project for educational purposes. Not investment advice.*
