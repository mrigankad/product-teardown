#!/usr/bin/env python3
"""Validate a product teardown written by the product-teardown skill.

Usage:
    python check_teardown.py teardown.json
    python check_teardown.py teardown.md

JSON checks
    - each competitor has a positioning quote with a source URL, and at least one
      source with an http(s) URL and an ISO date
    - each feature grid row has a value in every feature column (no empty cells)
    - each pricing row has a known competitor, a price, a source URL and a date
    - each claim and each gap has at least one source with a URL and a date
    - sources dated more than 180 days before collected_on produce a WARN

Markdown checks
    - tables whose first header is "Feature": no empty cells in any row
    - tables with a "Tier" or "Price" column: each row has a URL and a YYYY-MM-DD date
    - tables with a "Competitor" or "Company" column: each row has a URL
    - each prose or bullet line with a digit, currency sign or percent sign carries a URL
      (lines under a heading containing "Source" are exempt)

Score: passed checks / total checks, as a percent. WARN lines do not change the score.
Exit code is always 0. This is a report, not a gate.
"""
import argparse
import datetime as dt
import json
import re
import sys

URL_RE = re.compile(r"https?://[^\s)>\]]+")
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
NUMERIC_RE = re.compile(r"\d|[$%]")
EMPTY_VALUES = {"", "tbd", "todo", "?", "-"}
STALE_DAYS = 180


class Report:
    def __init__(self):
        self.lines = []
        self.passed = 0
        self.total = 0

    def check(self, ok, label, detail=""):
        self.total += 1
        if ok:
            self.passed += 1
        else:
            self.lines.append(f"FLAG  {label}" + (f": {detail}" if detail else ""))

    def warn(self, label, detail):
        self.lines.append(f"WARN  {label}: {detail}")

    def score(self):
        return round(100 * self.passed / self.total) if self.total else 0


def is_http(value):
    return isinstance(value, str) and value.startswith(("http://", "https://")) and " " not in value


def parse_iso(value):
    try:
        return dt.date.fromisoformat(str(value))
    except ValueError:
        return None


def dated_sources_ok(sources, collected):
    good = []
    for src in sources or []:
        if isinstance(src, dict) and is_http(src.get("url")) and parse_iso(src.get("date")):
            good.append(src)
    return good


def freshness(rep, label, src, collected):
    when = parse_iso(src.get("date"))
    if when and collected and (collected - when).days > STALE_DAYS:
        rep.warn(label, f"source dated {src.get('date')} is older than {STALE_DAYS} days")


def check_json(data, rep):
    collected = parse_iso(data.get("collected_on"))
    rep.check(collected is not None, "collected_on", "missing or not an ISO date")

    competitors = data.get("competitors") or []
    rep.check(bool(competitors), "competitors", "list is empty")
    names = set()
    for comp in competitors:
        name = comp.get("name") or "(unnamed)"
        names.add(name)
        good = dated_sources_ok(comp.get("sources"), collected)
        rep.check(bool(good), f"competitor {name}: sources",
                  "needs at least one source with an http(s) URL and an ISO date")
        for src in good:
            freshness(rep, f"competitor {name}", src, collected)
        rep.check(bool(comp.get("positioning_quote")) and is_http(comp.get("positioning_source")),
                  f"competitor {name}: positioning",
                  "needs a quote from their own site and its source URL")

    grid = data.get("feature_grid") or {}
    features = grid.get("features") or []
    rep.check(bool(features), "feature grid", "no features listed")
    values_by_comp = grid.get("values") or {}
    for name in names:
        rep.check(name in values_by_comp, f"feature grid row {name}", "competitor has no grid row")
    for comp, values in values_by_comp.items():
        if comp not in names and comp != data.get("subject"):
            rep.warn("feature grid", f"row '{comp}' is not in competitors")
        empty = [features[i] for i in range(len(features))
                 if i >= len(values) or str(values[i]).strip().lower() in EMPTY_VALUES]
        rep.check(not empty, f"feature grid row {comp}",
                  "empty cells for: " + ", ".join(empty) if empty else "")

    for row in data.get("pricing") or []:
        label = f"pricing {row.get('competitor', '?')} / {row.get('tier', '?')}"
        ok = (row.get("competitor") in names and str(row.get("price") or "").strip()
              and is_http(row.get("source")) and parse_iso(row.get("date")))
        rep.check(bool(ok), label, "needs known competitor, price, source URL and ISO date")

    for kind, key in (("claim", "sources"), ("gap", "evidence")):
        for item in data.get(kind + "s") or []:
            text = str(item.get("text") or "")[:60]
            good = dated_sources_ok(item.get(key), collected)
            rep.check(bool(good), f"{kind}: {text}", "no source with URL and date")
            for src in good:
                freshness(rep, f"{kind}: {text}", src, collected)


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def check_markdown(text, rep):
    lines = text.splitlines()
    tables, table_rows = [], set()
    in_code = False
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("```"):
            in_code = not in_code
        elif not in_code and s.startswith("|") and i + 1 < len(lines) \
                and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            header = cells(lines[i])
            rows, j = [], i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append((j + 1, cells(lines[j])))
                table_rows.add(j)
                j += 1
            table_rows.update({i, i + 1})
            tables.append((header, rows))
            i = j
            continue
        i += 1
    rep.check(bool(tables), "tables", "no markdown tables found; the feature grid and pricing need tables")

    for header, rows in tables:
        heads = [h.lower() for h in header]
        if heads and "feature" in heads[0]:
            for lineno, cs in rows:
                empty = [header[k] for k in range(1, len(header))
                         if k >= len(cs) or cs[k].strip().lower() in EMPTY_VALUES]
                rep.check(not empty, f"line {lineno}: feature grid row",
                          "empty cells under: " + ", ".join(empty) if empty else "")
        elif any(h.startswith(("tier", "price")) for h in heads):
            for lineno, cs in rows:
                joined = " ".join(cs)
                rep.check(bool(URL_RE.search(joined)) and bool(DATE_RE.search(joined)),
                          f"line {lineno}: pricing row", "needs a source URL and a YYYY-MM-DD date")
        elif any(h.startswith(("competitor", "company")) for h in heads):
            for lineno, cs in rows:
                rep.check(bool(URL_RE.search(" ".join(cs))), f"line {lineno}: competitor row",
                          "needs a source URL")

    in_code = False
    in_sources = False
    for idx, raw in enumerate(lines):
        s = raw.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or idx in table_rows:
            continue
        if s.startswith("#"):
            in_sources = "source" in s.lower()
            continue
        if not s or in_sources:
            continue
        if NUMERIC_RE.search(s):
            rep.check(bool(URL_RE.search(s)), f"line {idx + 1}: claim",
                      "number, price or percent without a URL on the same line")


def main():
    parser = argparse.ArgumentParser(description="Validate a product teardown (.json or .md).")
    parser.add_argument("path", help="teardown file")
    args = parser.parse_args()

    rep = Report()
    try:
        with open(args.path, encoding="utf-8") as handle:
            text = handle.read()
    except OSError as exc:
        print(f"Cannot read {args.path}: {exc}")
        return

    if args.path.lower().endswith(".json"):
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            print(f"Invalid JSON: {exc}")
            return
        check_json(data, rep)
    else:
        check_markdown(text, rep)

    print(f"File: {args.path}")
    print(f"Checks: {rep.total}  passed: {rep.passed}  flagged: {rep.total - rep.passed}")
    print()
    for line in rep.lines:
        print(line)
    if not rep.lines:
        print("All checks pass.")
    print()
    print(f"Score: {rep.score()}/100")


if __name__ == "__main__":
    main()
