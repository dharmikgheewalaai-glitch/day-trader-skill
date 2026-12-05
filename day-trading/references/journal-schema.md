# Paper Trading Journal Schema

Every confirmed paper ticket and its later close should produce a journal entry under `trader/journal/`.

```json
{
  "id": "paper-20261205-001",
  "mode": "paper",
  "symbol": "AAPL",
  "side": "long",
  "entry_price": 190.50,
  "entry_time": "2026-12-05T14:35:00Z",
  "stop": 188.20,
  "targets": [194.00, 198.00],
  "shares": 217,
  "risk_dollars": 500,
  "planned_r": 1.52,
  "status": "open" | "closed" | "stopped" | "target1" | "cancelled",
  "exit_price": null,
  "exit_time": null,
  "realized_r": null,
  "realized_pnl": null,
  "notes": "Breakout above prior day high on relative volume",
  "source_ticket": "tickets/xxx_latest.json",
  "tags": ["orb", "momentum"]
}
```

When the user later says “close the AAPL paper trade at 193.80”, update the entry, compute realized R and PnL, and append a short markdown summary to a daily journal file `journal/YYYY-MM-DD.md`.
