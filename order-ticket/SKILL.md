---
name: order-ticket
description: Build a paper order ticket from a plan and risk size, then always ask for explicit user confirmation before recording it. Use when the user is ready to “place” a trade. Never executes real orders. Writes confirmed tickets to trader/tickets/ and journal entries.
---

# Order Ticket (Paper Only)

Final step before a simulated fill.

## Instructions

1. Gather from prior files or user input: symbol, side, entry, stop, targets, shares (from risk-manager), time-in-force, notes.
2. Build a clear ticket summary:
   - Mode: PAPER
   - Symbol, side, quantity
   - Entry type and price/zone
   - Stop
   - Targets
   - Planned risk $ and R
3. **Always ask for confirmation** in plain language: “Confirm paper ticket for 217 shares of AAPL long at ~190.50, stop 188.40? Reply YES to record.”
4. Only on explicit affirmative (YES / CONFIRM / etc.) write:
   - trader/tickets/ticket_<symbol>_<id>_latest.json
   - A journal entry under trader/journal/ following the journal-schema.
5. After recording, remind the user how to later mark the trade closed or stopped so realized R can be calculated.
6. If the user says “live” or “real”, refuse: this pack has no broker connectivity and no API keys by design. Stay on paper.

Refuse to create a ticket that lacks a stop or a defined risk amount.
