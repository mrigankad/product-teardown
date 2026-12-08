<p align="center"><img src="assets/logo.png" width="88" alt="product-teardown logo"></p>
<h1 align="center">product-teardown</h1>
<p align="center">Turns a competitor list into sourced research boards: landscape, features, pricing, positioning and gaps.</p>
<p align="center"><a href="https://github.com/mrigankad/product-teardown/releases"><img src="https://img.shields.io/github/v/release/mrigankad/product-teardown?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="product-teardown"></p>
## What it does
Turns a competitor list into sourced research boards in Paper: landscape map, feature grid, pricing table, positioning, gaps and where we win. Every claim carries a source URL and the date it was checked. A checker flags empty grid cells and unsourced claims. Use when asked for a competitor teardown, competitive analysis, feature comparison, pricing comparison, market map or "where do we win" research. Trigger phrases: "teardown these competitors", "competitor research boards", "feature grid vs", "pricing comparison", "where we win".

## How it works
1. Confirm the inputs: the competitor list (name plus homepage URL at minimum), the market name, your own product facts with their own source (a docs page or a release note), and the collection date. Ask once if any is missing.
2. Collect sources for each competitor using the order in `references/research-method.md`: pricing, docs index, changelog, homepage. Save each URL with the date you read it.
3. Fill the research file as JSON using the schema under "Output spec". One object per competitor, one row per feature, one item per claim and per gap.
4. Write the landscape axes, feature grid rows, pricing rows, positioning quotes and gaps. Use the templates in `references/fill-in-templates.md`.
5. Check and fix. Run `python scripts/check_teardown.py teardown.json` (or the `.md` form). Fix every FLAG by collecting the missing source, the missing date or the missing value. Do not delete a flagged row to clear the check. Re-run until the score is 100, or every remaining FLAG is written up as a "not found" note with its reason.
6. Build the boards in Paper following `references/board-plan.md`. Load the guide, check fonts, write one artboard per board, then screenshot each board with `get_screenshot`.
7. Screenshot review. Walk the checklist in `references/board-plan.md` for every board. Fix what fails, screenshot again. Do not export until every board passes.
8. Call `finish_working_on_nodes`, then `export` the set. Save the JSON next to the export so the numbers can be re-checked later.
9. Return the result in the shape given under "What to return".

## Install
```sh
git clone https://github.com/mrigankad/product-teardown ~/.claude/skills/product-teardown
```
Restart Claude Code, then ask for it by name or run `/product-teardown`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_teardown.py scripts/examples/teardown_sample.json
```

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/board-plan.md` | board plan |
| `references/fill-in-templates.md` | fill in templates |
| `references/research-method.md` | research method |
| `scripts/check_teardown.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
