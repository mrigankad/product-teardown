---
name: product-teardown
description: |
  Turns a competitor list into sourced research boards in Paper: landscape map, feature grid, pricing table, positioning, gaps and where we win.
  Every claim carries a source URL and the date it was checked. A checker flags empty grid cells and unsourced claims.
  Use when asked for a competitor teardown, competitive analysis, feature comparison, pricing comparison, market map or "where do we win" research.
  Trigger phrases: "teardown these competitors", "competitor research boards", "feature grid vs", "pricing comparison", "where we win".
metadata:
  version: "1.0.0"
---

# Product teardown

## Why it exists
Competitor research usually fails in one of three ways. It copies marketing copy with no source, so nobody can check it. It leaves cells blank, so the grid looks complete when it is not. Or it ends in a list of opinions with no test behind them. A buyer or a founder who reads it cannot tell which claim to trust.

This skill produces a set of boards where every number, price, quote and gap points to a URL and a date. The boards live in Paper so the team can read and comment on them. The checker runs on the raw data before any board is drawn, so a gap in the research shows up as an error, not as a blank board.

## Working rules
- Sources come first. A value enters the research only with a `source_url` and a `source_date` (or a `checked_on` date when the page shows none). Levels of source strength are in `references/research-method.md`.
- Use the competitor's own pages (pricing, docs, changelog, homepage) before reviews or impressions.
- "Claimed" and "shipped" are different. A feature on a pricing page but not in the docs is `claimed`.
- Quote positioning word for word from the homepage. Paraphrase nothing there.
- Every grid cell has a value: `yes`, `no`, `partial`, `claimed`, or a short value. An empty cell is a bug. Write "not found" only with the reason in the notes.
- A gap is a testable sentence with evidence. "Where we win" must name proof the team holds, not a feeling.
- Limit gaps to five. More than five means the gaps are too vague.
- Do not use competitor logos on boards unless the user supplies them. Use names as text.
- Prices are shown as published. Currency conversion, if needed, is a separate column with the rate and date.
- Nothing is invented to fill a row. A short honest table beats a full table with guesses.

## How to work
1. Confirm the inputs: the competitor list (name plus homepage URL at minimum), the market name, your own product facts with their own source (a docs page or a release note), and the collection date. Ask once if any is missing.
2. Collect sources for each competitor using the order in `references/research-method.md`: pricing, docs index, changelog, homepage. Save each URL with the date you read it.
3. Fill the research file as JSON using the schema under "Output spec". One object per competitor, one row per feature, one item per claim and per gap.
4. Write the landscape axes, feature grid rows, pricing rows, positioning quotes and gaps. Use the templates in `references/fill-in-templates.md`.
5. Check and fix. Run `python scripts/check_teardown.py teardown.json` (or the `.md` form). Fix every FLAG by collecting the missing source, the missing date or the missing value. Do not delete a flagged row to clear the check. Re-run until the score is 100, or every remaining FLAG is written up as a "not found" note with its reason.
6. Build the boards in Paper following `references/board-plan.md`. Load the guide, check fonts, write one artboard per board, then screenshot each board with `get_screenshot`.
7. Screenshot review. Walk the checklist in `references/board-plan.md` for every board. Fix what fails, screenshot again. Do not export until every board passes.
8. Call `finish_working_on_nodes`, then `export` the set. Save the JSON next to the export so the numbers can be re-checked later.
9. Return the result in the shape given under "What to return".

## Output spec
The research file is `teardown.json`:

```json
{
  "subject": "<our product name>",
  "collected_on": "YYYY-MM-DD",
  "competitors": [
    {"name": "...", "sources": [{"url": "https://...", "date": "YYYY-MM-DD", "kind": "pricing"}],
     "positioning_quote": "...", "positioning_source": "https://..."}
  ],
  "feature_grid": {"features": ["..."], "values": {"<competitor>": ["yes", "no", "..."]}},
  "pricing": [{"competitor": "...", "tier": "...", "price": "...", "unit": "...", "source": "https://...", "date": "YYYY-MM-DD"}],
  "claims": [{"text": "...", "sources": [{"url": "https://...", "date": "YYYY-MM-DD"}]}],
  "gaps": [{"text": "...", "evidence": [{"url": "https://...", "date": "YYYY-MM-DD"}]}]
}
```

Your own product appears as one extra key in `feature_grid.values`, named the same as `subject`.

Boards in the Paper file, in this order: 01 summary, 02 landscape map, 03 feature grid, 04 pricing table, 05 positioning, 06 gaps and where we win, 07 sources.

## Rules

### Sourcing
#### 1. A source is a URL plus a date
Before: "Alpha Tool is cheaper than most, and it has SSO."
After: `{"text": "Alpha Tool lists SSO on its Team tier", "sources": [{"url": "https://alpha.example.com/pricing", "date": "2026-11-28"}]}`

#### 2. Pages beat posts
A competitor's own pricing page outranks a blog summary of that page. Use the summary only to point you to the page.

#### 3. Stale is a flag
A source older than 180 days is re-checked before it goes on a board. The checker warns on these.

### Grid and pricing
#### 4. No empty cells
Before: `Audit log | yes | | yes`
After: `Audit log | yes | partial (30 days of history) | yes`

#### 5. Claimed is not shipped
Before: `On-prem install | yes` (from a marketing line only)
After: `On-prem install | claimed` with the marketing URL in the source row.

#### 6. Show the limit that splits the tiers
Before: `Team | $12 | Growth | $40`
After: `Team | $12 per seat per month, up to 50 seats | Growth | $40 per workspace per month, up to 500 seats`

### Positioning and gaps
#### 7. Quote, do not summarise
Before: `Alpha Tool: a modern platform for all teams.`
After: `Alpha Tool: "Plan, track and ship in one place" (homepage, 2026-11-28).`

#### 8. Every gap is testable
Before: "The market wants better security."
After: "No player in the set lists an on-prem install with a public API on any pricing or docs page dated 2026-11."

#### 9. Where we win names proof
Before: "We are faster and more secure."
After: "We ship on-prem and public API in one tier. Proof: install guide dated 2026-11-15."

#### 10. Confidence is stated
Each gap gets high, medium or low, with one reason. A gap backed by one competitor saying "claimed" is medium at best.

### Boards and visuals
#### 11. One question per board
A board answers one question and shows the source number in its footer. Do not put the pricing table and the positioning on the same board.

#### 12. No filler graphics
If a board has no data for a visual, write one line saying so. A decorative icon or stock image is not data.

#### 13. Screenshot before export
Every board is screenshot-reviewed with the checklist in `references/board-plan.md`. Text cut off, overlapping cells or a missing footer date each block the export.

#### 14. Dense, not stretched
Table rows are 32 to 40 px. Do not stretch a row to match a tall neighbour. Shorten the neighbour or split the content.

#### 15. Dates on every board
Each board footer shows the collection date and the number of sources it uses.

## Worked example
Inputs: three competitors with homepage URLs, the market "project tracking for mid-size teams", and our own product with its docs page. Collection date 2026-12-01.

Step 1, pricing page for the first competitor, read on 2026-11-28. The Team tier is $12 per seat per month, up to 50 seats. The record is:

`{"competitor": "Alpha Tool", "tier": "Team", "price": "$12", "unit": "per seat per month", "source": "https://alpha.example.com/pricing", "date": "2026-11-28"}`

Step 2, docs index. The SSO page exists, so the grid cell is `yes`, and the source row cites the docs URL.

Step 3, changelog. An entry dated 2026-11-02 says SSO shipped in 3.2. That becomes a claim with its own URL and date.

Step 4, the checker. On the sample file it scores 81: an empty grid cell, a pricing row with no date, a positioning line with no source, and a claim with no source. Each FLAG maps to one missing fact. Find the fact on the source page, add it with its URL and date, and run the checker again.

## Gotchas
- A pricing page that says "starting at" gives a floor, not a price. Record the word "from" in the price field.
- Regional pricing pages show a currency. Record the currency as shown, and do not convert unless a separate column carries the rate and date.
- Documentation URLs move. Save the URL and the read date together, so the evidence survives a later 404.
- A feature shown only in a demo video is `claimed` until a docs page or a dated test confirms it.
- Review sites are level 3 sources. Use them for complaints and use cases, never for prices or feature lists.

## When not to act
- The user wants a competitor's private data, internal documents or logins. Refuse and say what public sources exist instead.
- The user asks for a teardown of a person rather than a product. This skill does not cover people.
- The competitor list is one name with no URL and no way to find one. Ask for the URL.
- The user wants a verdict with no evidence ("which one is better?"). Give the evidence table and say what it does not show.
- The research is needed for a legal or regulatory filing. Flag that a lawyer or analyst must review it; do not present it as final.

## What to return
- The `teardown.json` path and the checker score, with the FLAG lines still open (if any) and why.
- The Paper file title, the board list, and the export path.
- The screenshot review result: boards passed on first try, and what was fixed.
- The top three gaps, each with its confidence level and source numbers.
- A short note on anything marked "not found" and the reason.
