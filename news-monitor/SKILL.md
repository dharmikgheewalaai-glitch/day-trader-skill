---
name: news-monitor
description: Monitor breaking news and catalysts for day-trading candidates using free public sources (Yahoo Finance pages, SEC 8-K filings, web search). Use when the user asks for news on a symbol, catalyst check, or why a stock is moving. Saves structured summaries to trader/news/ for the rest of the pack.
---

# News Monitor

Pull recent news and material events for one or more symbols without paid news APIs.

## Instructions

1. Ensure trader/news/ exists.
2. For each symbol:
   - Use the agent’s web_search or open_page tools on Yahoo Finance quote/news pages and recent headlines.
   - Check SEC EDGAR for recent 8-K / 6-K filings (data.sec.gov or efts.sec.gov full-text search). Always send a proper User-Agent.
   - For Indian names, also search recent exchange announcements or major business press.
3. Summarize in own words: headline, source, time, why it matters for a day trader (earnings, guidance, M&A, regulatory, product, short squeeze narrative, etc.).
4. Flag high-impact items (earnings today/tomorrow, FDA, major contract, unexpected 8-K).
5. Write JSON to trader/news/news_<symbol or batch>_latest.json with list of items, each having title, url, published, summary, impact (high/medium/low), source.
6. Surface the top 3–5 items to the user and suggest whether the news supports or contradicts a planned long/short from chart-scanner or entry-exit.

## Rules

- Never invent headlines. If search returns nothing useful, say so.
- Prefer primary sources (SEC filing, company PR, exchange notice) over secondary commentary.
- Keep summaries short; the goal is catalyst awareness, not a research report.
