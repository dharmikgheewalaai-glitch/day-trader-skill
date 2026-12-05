# Free Public Data Sources (No Keys)

## Yahoo Finance Chart (primary price source)

- Endpoint: `https://query1.finance.yahoo.com/v8/finance/chart/{SYMBOL}`
- Query params: `interval` (1m,2m,5m,15m,30m,60m,1d,1wk,1mo), `range` (1d,5d,1mo,3mo,6mo,1y,2y,5y,max) or period1/period2 Unix timestamps.
- No authentication. Send a normal browser-like User-Agent.
- Symbols: US tickers as-is; Indian NSE `SYMBOL.NS`, BSE `SYMBOL.BO`.
- Returns JSON with `timestamp[]` and parallel OHLCV arrays under `indicators.quote[0]`.
- Rate behavior: undocumented; be polite (1–2 req/s, cache).

Script: `scripts/yahoo_chart.py`

## SEC EDGAR (filings & insider activity)

- Base: `https://data.sec.gov/`
- Submissions: `https://data.sec.gov/submissions/CIK##########.json` (10-digit zero-padded CIK)
- Company facts / XBRL: `https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json`
- Full-text search: `https://efts.sec.gov/LATEST/search-index`
- **Required**: `User-Agent: YourAppName contact@email.com`
- Rate limit: 10 requests per second (fair access).
- Public domain US government data.

## NSE / BSE

- Prefer Yahoo suffixes (`.NS` / `.BO`) for simplicity and consistency.
- Official NSE site endpoints exist but require careful cookie/session headers and can break; use only if Yahoo is insufficient and document the headers used.
- No official free keyless REST API with SLA.

## US House financial disclosures (STOCK Act PTRs)

- Public site: https://disclosures-clerk.house.gov/FinancialDisclosure
- Search / download by year; individual PTR PDFs and index files.
- Statutory use restrictions apply (no commercial solicitation, etc.).
- For automation: download year index ZIPs or use browser tools; parse carefully.

## US Senate financial disclosures

- Search portal: https://efdsearch.senate.gov/search/home/
- Requires acknowledgment of use restrictions before search.
- Electronic PTRs and annual reports; some scanned paper.
- Community mirrors (e.g. GitHub senate-stock-watcher-data) exist for research but prefer official when possible.

## News (free)

- Yahoo Finance news is available via the site; for structured use, combine with RSS where available or the agent’s web/search tools.
- SEC 8-K filings are the authoritative catalyst source.
- No paid news APIs.

## General rules for all skills

1. Prefer the scripts in this pack over ad-hoc scraping.
2. Always write the source URL and fetch timestamp into the output JSON.
3. On failure (403, timeout, empty), surface the error and suggest a fallback (e.g. try daily bars if 1m fails).
4. Never store or transmit API keys — none are used.
