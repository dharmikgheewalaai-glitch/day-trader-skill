---
name: chart-scanner
description: Scan stocks for day-trading setups using free Yahoo Finance chart data. Detect relative volume, opening-range breaks, VWAP location, simple momentum and volatility filters. Use when the user asks to scan a watchlist, find breakouts, check relative volume, or screen for day-trade candidates. Writes results to trader/scans/ for downstream skills.
---

# Chart Scanner

Scan one or more symbols for intraday day-trading characteristics using only the free Yahoo Finance chart endpoint. Paper-trading context; no real orders.

## Instructions

1. Ensure the shared trader folder exists (use day-trading’s trader_paths.py or create trader/scans/).
2. Accept a list of symbols (US, or Indian with .NS/.BO). Default interval 5m, range 1d (or 5d for context).
3. For each symbol call the chart helper:
   python3 /home/workdir/.grok/skills/day-trading/scripts/yahoo_chart.py SYMBOL 5m 1d
   (Adjust path as needed; copy the script if the skill is used standalone.)
4. Compute from the returned bars:
   - Current price vs prior close (% change)
   - Relative volume: today’s cumulative volume vs prior average when multi-day data is available. Flag RVOL > 1.5–2.0.
   - Opening range (first 5–15 min high/low) and whether price has broken it.
   - Simple VWAP approximation and distance from VWAP.
   - Recent range / ATR-style volatility (high-low of last N bars).
   - Basic trend: higher highs/lows or close vs short SMA of closes.
5. Rank or filter candidates (user can supply criteria; defaults: RVOL > 1.5 or ORB + above VWAP for longs).
6. Write a JSON summary to trader/scans/scan_<name>_latest.json and a timestamped copy. Include source timestamps and the raw bar count.
7. Present a concise table to the user: symbol, last, %chg, RVOL, vs VWAP, ORB status, notes. Offer to send top names to news-monitor or entry-exit.

## Output shape

```json
{
  "mode": "paper",
  "scanned_at": "...",
  "interval": "5m",
  "range": "1d",
  "candidates": [
    {
      "symbol": "AAPL",
      "last": 190.25,
      "pct_change": 1.2,
      "rvol": 2.1,
      "vwap_dist_pct": 0.4,
      "orb_status": "broke_high",
      "notes": "Strong relative volume, above VWAP"
    }
  ],
  "all_results": [],
  "source": "yahoo_chart"
}
```

## Indian symbols

Plain names are resolved by the shared helper: try `SYMBOL.NS` first, then `SYMBOL.BO`.
Example: RELIANCE → RELIANCE.NS; NSDL → NSDL.BO when .NS is missing.

Prefer calling:
```bash
python3 /home/workdir/.grok/skills/day-trading/scripts/scan.py RELIANCE TCS NSDL
```
or the lower-level `yahoo_chart.py`.

## Limitations

- Yahoo 1m/5m data can be delayed or incomplete pre/post market.
- Relative volume is approximate without a full multi-day average volume profile.
- No Level-2 or true tick data.

If the user asks for a broader screen (e.g. top relative volume US stocks), use the agent’s web_search or browse tools on free public scanners, then verify the shortlist with this skill’s chart data.
