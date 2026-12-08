# Board plan (Paper)

Each board is one artboard in one Paper file. The file is named `Teardown: <market name> <YYYY-MM>`. One board per question, so a reader can open any one of them cold.

## Board list

| # | Board | Answers | Main element |
|---|---|---|---|
| 01 | Summary | What did we find, in five lines | five numbered findings, each with a board number |
| 02 | Landscape map | Who sits where | two-axis scatter built from cards, axes named in the subtitle |
| 03 | Feature grid | Which features each player has | table, features as rows, players as columns |
| 04 | Pricing table | What each tier costs and what it limits | table, one row per tier |
| 05 | Positioning | What each player says it is | one row per player: quote, audience, source |
| 06 | Gaps and where we win | Where the room is | gap cards, each with evidence and a "where we win" line |
| 07 | Sources | Every URL and the date it was checked | table, one row per source |

Board 07 is required. Boards 01 to 06 each show a source number or URL in a footnote line.

## Paper workflow

Run these steps in order. Do not skip the review.

1. Load the guide once per session: `get_guide` with topic `paper-mcp-instructions`.
2. Call `get_basic_info` to see the file, its artboards and the fonts it already uses. Create the file with `create_file` only if the user has no file for this market.
3. Call `get_font_family_info` before the first typographic style. Use px for sizes and line heights, em for letter spacing.
4. Write the brief first: palette (no more than four colours), type scale (three sizes plus a label size), spacing unit (8 px), and direction (plain and dense).
5. Create one artboard per board with `create_artboard`. Board width 1440 px. Height fits the content: set `fit-content` with `update_styles` rather than guessing.
6. Build each board with `write_html`. One visual group per call. Use `duplicate_nodes` and `set_text_content` for repeated rows.
7. Screenshot every board with `get_screenshot` after it is built. Check the review list below. Fix, then screenshot again.
8. When all boards pass, call `finish_working_on_nodes`.
9. Export with `export`. Use PDF for the shared set and PNG only when the user asks for images. Name the export with the file title and date.

## Density rules

- Table rows 32 to 40 px tall. Do not stretch rows to fill a card.
- Fixed-width slots for icons and trailing actions (flex-shrink 0), so columns line up across rows.
- No filler images. A board with no data for a visual gets a short text note, not a stock graphic.
- Competitor names as text. No logos unless the user supplies them with permission.
- Dash punctuation is not used in board copy. Use a comma, a colon, or two short sentences.

## Screenshot review checklist

Check every board against this list before export. A board that fails any item gets fixed and re-shot.

- Title and subtitle fit on one line at the board width.
- No text is cut off. No table cell wraps into the next row.
- Every value cell has content or an explicit "not found" note with the reason.
- Every row in the grid is the same height unless it holds more text.
- Every number, price or quote has a source number that appears on board 07.
- Axis labels on the landscape map are readable and point the right way.
- Colour is used for meaning only (yes, no, partial, claimed). Not for decoration.
- Footer shows the collection date.
- Nothing overlaps. Nothing is clipped at the artboard edge.

## What to return for the boards

- The Paper file title, the list of board names, and the export path.
- Screenshot review result: boards passed, and any fixes made after the first screenshot.
- Any board left with a "not found" note, and why.
