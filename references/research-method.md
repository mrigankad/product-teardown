# Research method

## Source hierarchy

Use the strongest source that answers the question. Record which level each value came from.

| Level | Source | Good for | Weak for |
|---|---|---|---|
| 1 | The competitor's own pricing, docs, changelog, status and legal pages | features, tiers, prices, release dates, positioning in their words | intent, quality, real adoption |
| 2 | Public release notes, API reference, app store listings, package registries | version dates, supported platforms, limits | marketing claims |
| 3 | Third-party reviews with dates (review sites, analyst pages, forum threads) | customer-reported gaps, complaints, use cases | exact prices, exact features |
| 4 | Your own hands-on test with a dated screenshot or recording | confirming a feature works as described | anything beyond the test you ran |
| 5 | Memory or a general impression | nothing | everything; do not use |

A feature listed on a pricing page and nowhere in the docs is "claimed", not "shipped". Write it that way in the grid, for example `claimed` instead of `yes`.

## Record format for every value

Keep one record per fact, before it goes into any board:

```
competitor: <name>
claim: <the fact, in one sentence>
value: <yes | no | partial | claimed | a number or price>
source_url: <https URL>
source_date: <YYYY-MM-DD, date the page said, or the date you checked it>
checked_on: <YYYY-MM-DD, the day you read it>
level: <1-4 from the table above>
```

If `source_date` is not shown on the page, use `checked_on` and say so in notes.

## Collection steps

1. Start from the competitor list. For each one, find the pricing page, the docs index, the changelog and the homepage. Save the URLs.
2. Read the pricing page first. Record each tier with its price, unit (per seat, per month, per workspace) and the limit that changes at each tier.
3. Read the docs index. Record each feature that has its own page. A feature with a docs page is "yes". A feature mentioned only in marketing is "claimed".
4. Read the changelog for the last 12 months. Record dates for each feature that shipped. Dates here also tell you how active the competitor is.
5. Read the homepage. Quote the headline and the subhead word for word. Paraphrase nothing in positioning.
6. Look for complaints at level 3. Keep only dated items. Each one needs a URL. Count them only if you can say how many you read.
7. Run the product yourself only when a claim decides a gap. Note the date and the version tested.
8. Stop when each feature row has a value and a source for every competitor, or a written reason it cannot be found.

## Freshness rules

- Pricing and feature claims older than 180 days need a fresh check before they go on a board.
- Changelog items are dated by the entry, not by when you read them.
- Mark each board with the collection date in its footer.

## Things to avoid

- Scraped copy pasted without a URL.
- Feature counts such as "12 of 15" when the list was never written down.
- Prices converted from another currency without the rate and date.
- Logos of other companies on a board. Use their names as text, from the source.
- Competitor reviews quoted without the reviewer's platform and date.
