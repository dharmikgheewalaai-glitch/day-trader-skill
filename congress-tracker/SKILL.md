---
name: congress-tracker
description: Track recent stock trades disclosed by members of Congress using official House and Senate public disclosure sites and free mirrors. Use when the user asks about congressional trading, politician stock buys/sells, or STOCK Act filings. Saves results to trader/congress/. Respects statutory use restrictions.
---

# Congress Trade Tracker

Surface recent Periodic Transaction Reports (PTRs) and related disclosures for personal research.

## Instructions

1. Prefer official sources:
   - House: https://disclosures-clerk.house.gov/FinancialDisclosure
   - Senate: https://efdsearch.senate.gov/search/home/ (requires acknowledgment of use restrictions)
2. Use the agent’s browser or search tools to locate recent PTR filings for a member, ticker, or date range. Community research datasets (e.g. public GitHub mirrors of Senate data) may be used as a secondary index but always link back to the official filing when possible.
3. Extract: filer name, chamber, transaction date, filing date, ticker or asset description, type (purchase/sale), amount range.
4. Note the reporting lag (up to 45 days) so the user understands the data is not real-time.
5. Write structured results to trader/congress/congress_<query>_latest.json.
6. Present a table and remind the user of the legal restrictions on commercial use of the reports.

## Important

- These filings are for transparency; they are not investment recommendations.
- Do not scrape in a way that violates the sites’ terms or rate limits; prefer manual search via tools or published bulk indexes.
- Always include the official source URL.
