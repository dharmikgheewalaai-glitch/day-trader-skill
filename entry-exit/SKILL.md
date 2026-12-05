---
name: entry-exit
description: Plan day-trade entry timing, stop placement, and exit targets from free chart data and prior scan/news outputs. Use when the user wants entry levels, stop loss, profit targets, R-multiples, or an entry/exit plan for a symbol. Writes structured plans to trader/plans/.
---

# Entry / Exit Planner

Turn chart context and optional news into a concrete, risk-defined plan. Always paper mode.

## Instructions

1. Load the latest relevant scan or news file from trader/ if available; otherwise fetch fresh chart data with yahoo_chart.py.
2. Determine bias (long / short / neutral) from price vs VWAP, ORB, trend, and news impact.
3. Propose:
   - Entry zone (limit or stop-entry level) with a short rationale (e.g. pullback to VWAP, break of OR high on volume).
   - Initial stop (structure-based: below OR low, recent swing, or ATR multiple).
   - At least two targets (partial and runner) expressed both as price and R-multiple.
   - Invalidation condition and time stop (e.g. flat by 11:30 or after 90 minutes).
4. Compute planned R for each target using the risk-formulas reference.
5. Write the plan JSON to trader/plans/plan_<symbol>_latest.json.
6. Present a clear card to the user: bias, entry, stop, targets with R, position-size reminder (call risk-manager next), and key risks.

## Output shape (minimal)

```json
{
  "mode": "paper",
  "symbol": "AAPL",
  "bias": "long",
  "entry_zone": [190.20, 190.60],
  "stop": 188.40,
  "targets": [{"price": 193.50, "r": 1.4}, {"price": 196.00, "r": 2.5}],
  "invalidation": "Close back inside opening range",
  "time_stop": "Exit by 15:30 ET if not working",
  "rationale": "...",
  "source_chart": "...",
  "source_news": null
}
```

Never present a plan without a stop. If the user refuses a stop, refuse to size or ticket the trade.
