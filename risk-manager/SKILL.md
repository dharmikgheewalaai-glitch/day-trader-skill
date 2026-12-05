---
name: risk-manager
description: Calculate position size, dollar risk, and R-multiples for day trades using free data and user-supplied account equity. Use when the user asks how many shares to buy, what risk they are taking, or to check a budget. Defaults to 0.5–1% risk per trade and paper mode. Writes to trader/risk/.
---

# Risk Manager

Strict position sizing and risk checks. Paper by default.

## Instructions

1. Require (or ask for) account equity and desired risk percent per trade (default 1% for swing, 0.5% for aggressive day trading).
2. Accept entry and stop from the user or from the latest plan in trader/plans/.
3. Apply the formulas in day-trading/references/risk-formulas.md:
   - risk_dollars = equity * risk_pct
   - shares = floor(risk_dollars / abs(entry - stop))
   - position_value = shares * entry
4. Optionally enforce a max position value % of equity.
5. Check against any daily loss limit recorded in the journal; if already hit, warn and refuse new size unless user overrides.
6. Write result to trader/risk/risk_<symbol>_latest.json.
7. Present: shares, dollar risk, position value, % of equity, R to each target, and a clear “paper” label.

If entry or stop is missing, stop and ask. Never size a trade without a defined stop.
