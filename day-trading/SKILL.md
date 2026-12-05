---
name: day-trading
description: Day-trading skill pack for scanning stocks, monitoring news, planning entries/exits, sizing risk, replaying trades, and paper-trading with free public data only (Yahoo Finance, NSE/BSE via Yahoo, SEC EDGAR, House/Senate disclosures). Use when the user wants to scan charts, check news catalysts, plan a trade, manage risk, size a position, set alerts, review earnings, track Congress trades, or practice with a time-machine replay. Paper trading is the default. Outputs land in a shared trader/ folder for chaining steps. Follows the Public-Data → Market-Research → Trade-Planning → Trade-Safety → Trader workflow.
---

# Day Trading Skill Pack

Orchestrator that implements the workflow shown in the pack diagram.

```
Public Data Sources
        │
        ├── provides market data ──► Chart Scanner [scan.py]
        ├── provides headlines  ──► News Monitor  [news.py]
        ├── provides disclosures ─► Disclosure Tracker [ptr.py]
        └── provides SEC filings ─► Earnings Analyst [facts.py]
                │
        Market Research
                │ feeds workflow
        Trade Planning
          Entry Timer [entry.py] → Exit Planner [exit.py] → Trade Replay [timemachine.py]
                │ writes plan / sets alerts
        Trade Monitoring
          Price Alerts [alerts.py]
                │ signals / informs sizing
              Trader
                │
        Trade Safety
          Position Sizer [size.py] → Risk Manager [check.py] → Order Ticket [ticket.py]
                │ (paper only)
           (Broker Connector – not used; paper default)
```

## Indian symbol rule (mandatory)

When the user gives a plain company name or ticker that may be Indian:

1. Try `SYMBOL.NS` first (NSE).
2. If that returns no usable chart data, try `SYMBOL.BO` (BSE).
3. Only then fall back to the raw symbol (US / other).

Examples:
- RELIANCE → RELIANCE.NS (found) → stop
- NSDL → NSDL.NS (not found) → NSDL.BO (found)

The helper `scripts/yahoo_chart.py` and `scripts/scan.py` already implement this. All other skills must call the helper (or pass the already-resolved symbol) so the rule is applied consistently.

## Core principles

- **Free data only**: Yahoo chart endpoint, SEC EDGAR (User-Agent required), official House/Senate disclosure pages. No keys, no sign-ups.
- **Paper first**: Every order is simulated. The order-ticket skill always asks for explicit confirmation and only records a paper ticket + journal entry. There is no live Broker Connector in this pack.
- **Shared state**: Everything writes under `trader/` (auto-created). Subfolders match the diagram stages: `scans/`, `news/`, `plans/`, `replays/`, `alerts/`, `risk/`, `tickets/`, `congress/`, `earnings/`, `journal/`.
- **Chainable**: Prefer reading `*_latest.json` from the previous stage before re-fetching.

## Skill mapping (diagram name → pack skill)

| Diagram box              | Script alias     | Pack skill          |
|--------------------------|------------------|---------------------|
| Chart Scanner            | scan.py          | chart-scanner       |
| News Monitor             | news.py          | news-monitor        |
| Entry Timer              | entry.py         | entry-exit          |
| Exit Planner             | exit.py          | entry-exit          |
| Trade Replay             | timemachine.py   | trade-replay        |
| Price Alerts             | alerts.py        | price-alerts        |
| Position Sizer           | size.py          | risk-manager        |
| Risk Manager             | check.py         | risk-manager        |
| Order Ticket             | ticket.py        | order-ticket        |
| Disclosure Tracker       | ptr.py           | congress-tracker    |
| Earnings Analyst         | facts.py         | earnings-watch      |

## Recommended workflow (matches diagram)

1. **Market Research**  
   - chart-scanner / `scan.py` on the watchlist → `trader/scans/`  
   - news-monitor on the shortlist → `trader/news/`

2. **Trade Planning**  
   - entry-exit for entry zone + stop + targets → `trader/plans/`  
   - optional trade-replay to walk the same setup on prior days → `trader/replays/`

3. **Trade Monitoring**  
   - price-alerts for the levels just planned → `trader/alerts/`

4. **Trade Safety** (always before any ticket)  
   - risk-manager (size + risk check) → `trader/risk/`  
   - order-ticket → explicit user YES → `trader/tickets/` + journal entry

5. **Scheduled Research** (any time)  
   - congress-tracker / earnings-watch as catalysts.

## Shared helpers

```bash
python3 scripts/trader_paths.py          # create trader/ tree
python3 scripts/yahoo_chart.py RELIANCE 5m 1d   # auto .NS / .BO
python3 scripts/scan.py RELIANCE TCS INFY       # quick multi-symbol scan
```

## Safety notes

- SEC EDGAR requires a descriptive User-Agent (≤10 req/s).
- Congressional disclosures have statutory use restrictions; personal research / news-style use only.
- Yahoo endpoints are unofficial; keep fetch logic in `yahoo_chart.py`.
- Always label output as paper / simulated.

## References

- `references/data-sources.md`
- `references/risk-formulas.md`
- `references/journal-schema.md`
