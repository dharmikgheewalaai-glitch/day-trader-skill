# Risk & Position Sizing Formulas

All calculations assume paper trading unless the user explicitly overrides and accepts the risk language.

## Core variables

- `A` = account equity (user-supplied or from prior risk file)
- `R_pct` = maximum risk per trade as fraction of equity (default 0.005–0.01 for day trading)
- `R$` = dollar risk = `A * R_pct`
- `E` = planned entry price
- `S` = planned stop price
- `risk_per_share` = `|E - S|` (for long or short)
- `shares` = floor(`R$ / risk_per_share`)
- `position_value` = `shares * E`
- `R_multiple` for a target `T` = `(T - E) / (E - S)` (sign-adjusted for short)

## Position size (shares)

```
shares = floor( (account_equity * risk_pct) / abs(entry - stop) )
```

Clamp to whole shares (or lot size for the market). For Indian stocks respect exchange lot sizes when known; otherwise whole shares.

## Max position value (optional hard cap)

Some traders also cap position value at a % of equity (e.g. 10–20 %). Apply the more restrictive of risk-based size and value-based size.

## Expected R and win-rate framing

- Present every plan with the planned R-multiple to the first target and to the runner.
- Never imply a guaranteed win rate. If the user asks for expectancy, require them to supply historical win rate and average win/loss R; otherwise refuse to invent numbers.

## Daily loss limit

Recommend a hard daily loss limit (e.g. 2–3R or 1–2 % of equity). Once hit in the paper journal, the skill should refuse new tickets for that session unless the user explicitly resets.

## Output schema (risk/)

```json
{
  "symbol": "AAPL",
  "mode": "paper",
  "account_equity": 50000,
  "risk_pct": 0.01,
  "risk_dollars": 500,
  "entry": 190.50,
  "stop": 188.20,
  "risk_per_share": 2.30,
  "shares": 217,
  "position_value": 41338.50,
  "targets": [
    {"price": 194.00, "r_multiple": 1.52},
    {"price": 198.00, "r_multiple": 3.26}
  ],
  "notes": "...",
  "source_plan": "plans/xxx_latest.json",
  "timestamp": "..."
}
```
