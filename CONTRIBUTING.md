# Contributing

## Adding a check
1. Open an issue that shows the bad research it would catch (strip real company names).
2. Add the check to `check_json` or `check_markdown` in `scripts/check_teardown.py`, using `rep.check(...)` so it counts toward the score.
3. Add a sample case to `scripts/examples/` that fails the new check on purpose.
4. Update the list at the top of the script and the matching rule in `SKILL.md`.

## Changing the source rules
Source levels and the 180-day freshness window are in `references/research-method.md` and `STALE_DAYS` in the script. Change both together.

## Testing the checker
```sh
python -I scripts/check_teardown.py scripts/examples/teardown_sample.json
python -I scripts/check_teardown.py scripts/examples/teardown_sample.md
```
The samples are seeded with gaps on purpose. Both should score well below 100.

## Style
Follow the skill's own rules in anything you write here: sources on every claim, no dash punctuation, and example companies must be invented (use the `example.com` domain).
