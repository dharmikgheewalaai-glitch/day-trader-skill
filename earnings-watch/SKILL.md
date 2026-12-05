---
name: earnings-watch
description: Analyze upcoming or recent earnings using free Yahoo Finance data and SEC filings. Use when the user asks about earnings dates, expected moves, past reactions, or whether to trade around an earnings event. Writes to trader/earnings/.
---

# Earnings Watch

## Instructions

1. Determine the next (or most recent) earnings date for the symbol via Yahoo Finance pages or search.
2. Pull recent quarterly results and guidance language from SEC 10-Q / 8-K or Yahoo summary pages.
3. For past earnings, fetch daily or intraday chart data around the release and note the gap and subsequent drift.
4. Summarize: date/time (BMO/AMC), consensus if available from public pages, last print reaction, key metrics to watch.
5. Risk note: earnings are binary events; size down or avoid if the user is not prepared for gap risk.
6. Write to trader/earnings/earnings_<symbol>_latest.json and give the user a clear go/no-go framing for a day trade around the event.

Never invent consensus numbers; only report what public pages show or state that the figure was not found.
