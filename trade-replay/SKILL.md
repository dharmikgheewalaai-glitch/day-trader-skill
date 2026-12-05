---
name: trade-replay
description: Time-machine style replay of a past trading day or setup using free historical Yahoo chart data. Use when the user wants to practice entries/exits on prior data, review how a setup played out, or walk forward bar by bar. Saves replay sessions to trader/replays/.
---

# Trade Replay (Time Machine)

Replay historical intraday bars so the user can practice decision-making without hindsight bias.

## Instructions

1. Accept symbol, date (or range), and interval (default 5m).
2. Fetch historical bars with yahoo_chart.py using an appropriate range or period1/period2 if needed. For a specific past day, request enough range and filter client-side, or use daily + intraday as available.
3. Present bars sequentially or in small batches. At each step show:
   - Current bar OHLCV
   - Running VWAP / opening range so far
   - User’s hypothetical position (if any)
4. Let the user declare entry, stop, target as the bars arrive. Record decisions with timestamps.
5. At the end (or on user command) compute the hypothetical P&L and R-multiple.
6. Save the full session (bars summary + decisions + outcome) to trader/replays/replay_<symbol>_<date>_latest.json and a short markdown debrief.
7. Emphasize that this is practice; past performance does not predict future results.

## Practical notes

- Yahoo may not give full 1-minute history for all symbols; 5m is more reliable.
- For multi-day context, first fetch daily bars, then zoom into the day of interest.
- Keep the user focused on process (did they wait for confirmation? did they honor the stop?) rather than the P&L of any single replay.
