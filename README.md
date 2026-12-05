# Day Trading Skill Pack for Claude

Implements the workflow in the accompanying diagram using **only free public data**.

```
Public Data Sources
        │
   Market Research          Chart Scanner [scan.py]  +  News Monitor [news.py]
        │
   Trade Planning           Entry Timer / Exit Planner [entry.py / exit.py]
                            Trade Replay [timemachine.py]
        │
   Trade Monitoring         Price Alerts [alerts.py]
        │
      Trader
        │
   Trade Safety             Position Sizer [size.py] → Risk Manager [check.py]
                            → Order Ticket [ticket.py]   (paper only)
        │
   Scheduled Research       Disclosure Tracker [ptr.py]  +  Earnings Analyst [facts.py]
```

## Indian symbols (required behaviour)

Plain name → try `SYMBOL.NS` first, then `SYMBOL.BO`.

- RELIANCE → RELIANCE.NS (found)
- NSDL → NSDL.NS (miss) → NSDL.BO (found)

Implemented in `day-trading/scripts/yahoo_chart.py` and `scan.py`.

## Skills

| Pack skill        | Diagram role              |
|-------------------|---------------------------|
| day-trading       | Orchestrator + helpers    |
| chart-scanner     | Chart Scanner             |
| news-monitor      | News Monitor              |
| entry-exit        | Entry Timer + Exit Planner|
| trade-replay      | Trade Replay              |
| price-alerts      | Price Alerts              |
| risk-manager      | Position Sizer + Risk Mgr |
| order-ticket      | Order Ticket (paper)      |
| congress-tracker  | Disclosure Tracker        |
| earnings-watch    | Earnings Analyst          |

## Install

Copy the folders into your Claude skills directory (or use the already-installed copy under `/home/workdir/.grok/skills/`).

## Shared folder

All output goes to `trader/` (auto-created):

```
trader/scans  news  plans  replays  alerts  risk  tickets  congress  earnings  journal
```

## Quick commands

```bash
python3 day-trading/scripts/trader_paths.py
python3 day-trading/scripts/yahoo_chart.py RELIANCE 5m 1d
python3 day-trading/scripts/scan.py RELIANCE TCS INFY NSDL
```

Paper trading is the permanent default. The order-ticket skill always requires an explicit YES before recording a ticket.

See `day-trading/references/` for data-source notes, risk formulas and journal schema.
