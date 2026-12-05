#!/usr/bin/env python3
"""Chart Scanner entrypoint (diagram: scan.py). Thin wrapper around yahoo_chart + simple filters."""
import json, sys, os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from yahoo_chart import fetch_chart, parse_ohlcv, resolve_symbol
from trader_paths import ensure_subdirs, save_json, timestamp

def simple_scan(symbol: str, interval="5m", range_="1d"):
    if not (symbol.upper().endswith((".NS", ".BO")) or "." in symbol):
        resolved, _ = resolve_symbol(symbol)
        symbol = resolved
    raw = fetch_chart(symbol, interval, range_, resolve=False)
    data = parse_ohlcv(raw)
    bars = data.get("bars") or []
    if not bars:
        return {"symbol": symbol, "error": "no bars"}
    last = bars[-1]["close"]
    prev_close = data.get("previous_close") or (bars[0]["open"] if bars else last)
    pct = ((last - prev_close) / prev_close * 100) if prev_close else 0
    # crude RVOL: last bar volume vs median of prior volumes
    vols = [b["volume"] for b in bars if b.get("volume")]
    rvol = None
    if len(vols) > 5:
        med = sorted(vols[:-1])[len(vols)//2]
        rvol = round(vols[-1] / med, 2) if med else None
    # opening range (first 3 bars ~15m on 5m)
    orb_high = max(b["high"] for b in bars[:3] if b.get("high"))
    orb_low = min(b["low"] for b in bars[:3] if b.get("low"))
    orb_status = "inside"
    if last > orb_high:
        orb_status = "broke_high"
    elif last < orb_low:
        orb_status = "broke_low"
    return {
        "symbol": data.get("symbol") or symbol,
        "exchange": data.get("exchange"),
        "last": last,
        "pct_change": round(pct, 2),
        "rvol_approx": rvol,
        "orb_high": orb_high,
        "orb_low": orb_low,
        "orb_status": orb_status,
        "bars_count": len(bars),
        "currency": data.get("currency"),
    }

def main():
    symbols = sys.argv[1:] or ["AAPL"]
    results = [simple_scan(s) for s in symbols]
    out = {
        "mode": "paper",
        "scanned_at": timestamp(),
        "candidates": [r for r in results if r.get("rvol_approx") and r["rvol_approx"] >= 1.5] or results,
        "all_results": results,
        "source": "yahoo_chart",
    }
    path = save_json("scans", "scan", out)
    print(json.dumps(out, indent=2))
    print(f"\n# wrote {path}", file=sys.stderr)

if __name__ == "__main__":
    main()
