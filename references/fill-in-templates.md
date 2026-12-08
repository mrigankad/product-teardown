# Fill-in templates

Each template says what to fill, what the finished version looks like, and what a weak version looks like. Every value is sourced (see `research-method.md`).

## 1. Landscape map

Pick two axes from evidence you already hold, not from the one that makes your product look best. Good axes come from the pricing page or the homepage: "self-serve to sales-led", "one workflow to whole operation", "per seat to per site".

Template:

```
x axis: <low end> to <high end>   (source: <URL>)
y axis: <low end> to <high end>   (source: <URL>)
placement: <player>: x <0-10>, y <0-10>, basis: <one sentence with the source>
```

Good axis: "Self-serve to sales-led". Placement basis: "Free tier and a card-entry trial on the pricing page (https://...), so x 2". Clear.

Weak axis: "Innovative to traditional". No source can place a player on it. Drop it.

## 2. Feature grid

Rows are features. Columns are players, including your product last. A cell holds one of: `yes`, `no`, `partial`, `claimed`, or a short value (a limit, a version). An empty cell is a bug.

| Feature | Alpha Tool | Beta Suite | Our product | Source row |
|---|---|---|---|---|
| SSO | yes | yes | yes | 1, 2 |
| Audit log | yes | partial (30 days) | yes | 1, 4 |
| On-prem install | no | claimed | yes | 3 |

Rules:
- Use the same feature names as the source pages. Do not rename a feature to make the row look better.
- Limit the grid to features a buyer would compare. Eight to fifteen rows is typical.
- A `partial` needs a note saying what is partial.

Weak row: `Security | yes | yes | yes`. It says nothing a buyer can check. Split it into the features it means.

## 3. Pricing table

| Competitor | Tier | Price | Unit | Limit that changes | Source | Date |
|---|---|---|---|---|---|---|
| Alpha Tool | Team | $12 | per seat per month | up to 50 seats | https://... | 2026-11-28 |

Rules:
- Show the price as published, with the currency. Convert only in a separate column with the rate and date.
- A tier with "contact sales" is written as `contact sales`, not blank.
- List the limit that separates the tiers, since that is what a buyer compares.

## 4. Positioning

One row per player: the quote from their own homepage, the audience it names, the source and date.

Good: `Alpha Tool | "Plan, track and ship in one place" | teams of 5 to 50 (from the pricing page) | https://... | 2026-11-28`

Bad: `Alpha Tool | Modern, AI-first project platform for all teams`. No quote, no source, and the words come from nowhere a reader can check.

## 5. Gaps and where we win

Each gap is one sentence that a buyer could test, plus the evidence. "Where we win" follows directly from a gap and names the proof we hold.

Template:

```
gap: <one testable sentence>
evidence: <URL, date>
where we win: <what our product does that closes it, with a link to our proof>
confidence: <high | medium | low, and why>
```

Good:
```
gap: No player in the set sells an on-prem install with a public API.
evidence: https://beta.example.com/pricing (2026-11-30), https://alpha.example.com/docs (2026-11-20)
where we win: We ship both in the same tier. Proof: install guide in our docs, dated 2026-11-15.
confidence: medium, because one competitor says "claimed" and the other has no docs page.
```

Bad:
```
gap: The market is crowded and customers want more.
where we win: We are faster and more secure.
```

The bad version has no test, no evidence and no proof. Remove it.

Limit: list at most five gaps. A longer list means the gaps are not specific enough yet.

## 6. Summary (board 01)

Five numbered lines. Each line states one finding and names its board.

1. Three players sell per seat. Only one shows an on-prem tier (board 04).
2. Feature parity on SSO and audit logs is common (board 03).
3. Positioning centres on team size, not on deployment (board 05).
4. The on-prem plus public API combination is unclaimed in the set (board 06).
5. Two claims are unverified and marked in board 07.
