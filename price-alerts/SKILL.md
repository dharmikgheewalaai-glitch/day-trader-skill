---
name: price-alerts
description: Create and check simple price or technical alerts using free Yahoo chart data. Use when the user wants to be notified if a stock hits a level, crosses VWAP, or breaks a range. Stores alert definitions in trader/alerts/ and checks them on demand.
---

# Price Alerts

Lightweight, file-based alerts (no push infrastructure).

## Instructions

1. Accept alert definitions: symbol, condition (price above/below level, cross of VWAP, break of opening range, etc.), optional expiry.
2. Store under trader/alerts/alerts_latest.json (append or replace).
3. On “check alerts” or at the start of a session, fetch current chart data for each watched symbol and evaluate conditions.
4. Report which alerts have fired, with the triggering price and timestamp.
5. Fired alerts can be marked acknowledged; keep history.

Because this runs inside an interactive agent session, “notification” means a clear message in the conversation. For persistent monitoring the user would re-invoke the skill or schedule it.
