#!/usr/bin/env python3
"""Write the day index (day.yaml, pilgrim-day/1) for <out>/<group>/<date>/ from the sheets in it.

    python3 build_day.py <out>/<group>/<date> [--why ID="reason" ...] [--skipped skipped.json]

Items are ordered by slot (morning P1, midday N1, then the rest). Holes are found in every sheet (null values,
unread sources, PLACEHOLDER documents, as_of null); clashes are copied from the P1 sheet.
skipped.json: [{"title": ..., "url": ..., "why": ...}] candidates looked at and dropped.
"""
import datetime as dt
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import miniyaml  # noqa: E402
from fact_sheet_lint import holes_in  # noqa: E402

SLOT_ORDER = {"morning": 0, "midday": 1, "evening": 2, None: 3}
FORMAT_CODE = {"panchang": "P1", "news": "N1", "alert-card": "F1", "checklist": "F3", "correction": "FC"}
PERSON_CHECKS = [
    "Open every tier-1 URL; confirm each date and value against the page; set read_on and as_of (+05:30).",
    "P1: open the temple list for the date and one published panchang for the anchor city; times within 2 min.",
    "Fill or drop every hole below. A sheet with a hole stays unchecked and can only make SAMPLE drafts.",
    "Only then set check.status checked, checked_by_role and checked_at (a person, never the skill).",
]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        raise SystemExit(__doc__)
    folder = args[0].rstrip("/")
    why = {}
    skipped = []
    it = iter(sys.argv[1:])
    for a in it:
        if a == "--why":
            k, _, v = next(it).partition("=")
            why[k] = v
        elif a == "--skipped":
            skipped = json.load(open(next(it), encoding="utf-8"))
    date = os.path.basename(folder)
    group = os.path.basename(os.path.dirname(folder))
    sheets = []
    for p in sorted(glob.glob(os.path.join(folder, "*", "fact-sheet.yaml"))):
        sheets.append((p, miniyaml.load(open(p, encoding="utf-8").read())))
    sheets.sort(key=lambda t: (SLOT_ORDER.get(t[1].get("slot"), 3), t[1]["id"]))
    items, holes, clashes, anchor = [], [], [], None
    for p, s in sheets:
        items.append({"id": s["id"], "format": s.get("format"), "code": FORMAT_CODE.get(s.get("format")),
                      "slot": s.get("slot"), "path": os.path.relpath(p, folder),
                      "status": s["check"]["status"],
                      "why": why.get(s["id"]) or ("Daily P1 (D41-PIL b)" if s.get("kind") == "panchang" else None)})
        for h in holes_in(s):
            holes.append({"sheet": s["id"], "field": h})
        if s.get("kind") == "panchang":
            a = s.get("almanac") or {}
            anchor = a.get("place")
            clashes += a.get("clashes") or []
            if (a.get("cross_check") or {}).get("result") != "pass":
                holes.append({"sheet": s["id"], "field": "almanac.cross_check"})
    day = {
        "schema": "pilgrim-day/1", "group": group, "date": date, "anchor_city": anchor,
        "built_at": dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).isoformat(timespec="minutes"),
        "items": items, "skipped": skipped, "clashes": clashes, "holes": holes, "person_checks": PERSON_CHECKS,
        "sample": True,
    }
    path = os.path.join(folder, "day.yaml")
    open(path, "w", encoding="utf-8").write("# pilgrim-research day index (references/fact-sheet.md 6)\n" +
                                            miniyaml.dump(day))
    print(path)


if __name__ == "__main__":
    main()
