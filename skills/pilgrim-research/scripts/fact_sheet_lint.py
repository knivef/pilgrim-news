#!/usr/bin/env python3
"""Lint pilgrim fact sheets (references/fact-sheet.md 7). No dependencies.

    python3 fact_sheet_lint.py <sheet.yaml | day folder> [--strict]

A day folder is <out>/<group>/<date>/ (it lints every */fact-sheet.yaml and day.yaml's holes).
Exit 1 on any ERROR. --strict also fails on WARNINGs.
"""
import datetime as dt
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import miniyaml  # noqa: E402

SKILL = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(SKILL))
REQUIRED = ["schema", "schema_version", "id", "topic", "group", "entities", "kind", "brief", "facts", "sources",
            "check", "origin"]
GROUPS = {"kumbh", "kashi-ayodhya-prayagraj", "braj-khatu-shyam", "mahakal-jyotirlingas", "shirdi-nashik"}
FORMATS = {"panchang", "news", "alert-card", "checklist", "correction", None}
FACT_TYPES = {"date", "date-range", "time", "datetime", "number", "duration", "place", "text", "status"}
EVIDENCE = {"read-at-source", "press-reporting-official", "press-only", "signal-only", "computed"}
STATUS = {"candidate", "unchecked", "checked", "withdrawn"}
ORIGIN = {"person", "composer-interview", "signal-intake", "template"}
WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
DOMAIN = re.compile(r"`([a-z0-9][a-z0-9.-]+\.[a-z]{2,})`")
YEAR = re.compile(r"\b20\d\d\b")


def never_link_domains():
    path = os.path.join(REPO, "sources", "do-not-use.md")
    if not os.path.exists(path):
        return set()
    return set(DOMAIN.findall(open(path, encoding="utf-8").read()))


def host(url):
    m = re.match(r"https?://([^/:?#]+)", url or "")
    h = m.group(1).lower() if m else ""
    return h[4:] if h.startswith("www.") else h


def lint_sheet(path, banned):
    errs, warns = [], []
    s = miniyaml.load(open(path, encoding="utf-8").read())
    e = errs.append
    w = warns.append
    for k in REQUIRED:
        if k not in s:
            e(f"missing {k}")
    if errs:
        return s, errs, warns
    if s["schema"] != "fact-sheet/1":
        e("schema must be fact-sheet/1")
    if not re.match(r"^1\.[0-9]+$", str(s["schema_version"])):
        e("schema_version must be 1.x (a string)")
    if not re.match(r"^[A-Z0-9][A-Z0-9-]{3,60}$", s["id"]):
        e(f"id {s['id']!r} must be an upper-case slug")
    if os.path.basename(os.path.dirname(path)) != s["id"]:
        w("folder name differs from id")
    if s["topic"] != "pilgrim":
        e("topic must be pilgrim")
    if s["group"] not in GROUPS:
        e(f"group {s['group']!r} unknown")
    if s.get("format") not in FORMATS:
        e(f"format {s.get('format')!r} unknown")
    if not s["entities"]:
        e("entities empty")
    if not (s["brief"] or {}).get("action"):
        e("brief.action missing")
    elif len(s["brief"]["action"]) > 200:
        e("brief.action over 200 chars")
    src_ids = {x.get("id") for x in s["sources"]}
    if not 1 <= len(s["facts"]) <= 5:
        e("facts must be 1-5")
    for f in s["facts"]:
        if f.get("type") not in FACT_TYPES:
            e(f"fact {f.get('id')}: type {f.get('type')!r}")
        if f.get("source") and f["source"] not in src_ids:
            e(f"fact {f.get('id')}: source {f['source']!r} not in sources")
        if f.get("value") is None and not f.get("slot_hint") and s["kind"] != "panchang":
            e(f"fact {f.get('id')}: null value needs slot_hint (placeholder rule)")
        if f.get("type") == "date" and f.get("value"):
            try:
                d = dt.date.fromisoformat(str(f["value"]))
                if f.get("weekday") and f["weekday"] != WEEKDAYS[d.weekday()].capitalize():
                    e(f"fact {f['id']}: weekday {f['weekday']} != {WEEKDAYS[d.weekday()].capitalize()} "
                      "(omit it: the engine computes it)")
            except ValueError:
                e(f"fact {f.get('id')}: date {f['value']!r} not ISO")
    publishable = False
    for x in s["sources"]:
        for k in ("id", "owner", "tier", "evidence"):
            if x.get(k) in (None, ""):
                e(f"source {x.get('id')}: missing {k}")
        if x.get("evidence") not in EVIDENCE:
            e(f"source {x.get('id')}: evidence {x.get('evidence')!r}")
        if x.get("url") and host(x["url"]) in banned:
            e(f"source {x['id']}: never-link domain {host(x['url'])}")
        doc = x.get("document") or ""
        if x.get("evidence") != "computed":
            if not x.get("url") and "PLACEHOLDER" not in doc:
                e(f"source {x['id']}: no url and no PLACEHOLDER document")
            if "PLACEHOLDER" not in doc and not YEAR.search(doc):
                w(f"source {x['id']}: document should carry the publication date")
        if x.get("tier") == 1 and x.get("evidence") == "read-at-source" and x.get("read_on"):
            publishable = True
        if x.get("evidence") == "press-reporting-official" and (s.get("attribution") or {}).get("via") \
                and (s.get("attribution") or {}).get("via_date") and x.get("read_on"):
            publishable = True
    link = s.get("link") or {}
    if link.get("url") and host(link["url"]) in banned:
        e(f"link: never-link domain {host(link['url'])}")
    if link and link.get("kind") not in ("fact-page", "home-page"):
        e("link.kind must be fact-page or home-page")
    chk = s["check"]
    if chk.get("status") not in STATUS:
        e(f"check.status {chk.get('status')!r}")
    if chk.get("status") == "checked" and not (chk.get("checked_by_role") and chk.get("checked_at")):
        e("check.status checked needs checked_by_role and checked_at (a person sets it, never the skill)")
    if chk.get("status") == "checked" and not publishable:
        e("checked but no tier-1 read-at-source (or dated press attribution) with read_on")
    if s["origin"] not in ORIGIN:
        e(f"origin {s['origin']!r}")
    if s["origin"] == "signal-intake" and chk.get("status") != "candidate":
        e("signal-intake sheets stay candidate")
    if s.get("as_of") is None:
        w("as_of null: prints [date], blocks publishing")
    if not s.get("sample"):
        w("sample is not true: outputs will not be watermarked")
    if s.get("correction_of") and not (s.get("wrong") and s.get("right")):
        e("correction_of needs wrong and right")
    if s["kind"] == "panchang":
        a = s.get("almanac") or {}
        for k in ("date", "group", "place", "fields", "weekday_line"):
            if k not in a:
                e(f"almanac.{k} missing")
        if a.get("observance") is None and not a.get("weekday_line"):
            e("no observance and no weekday_line")
        cc = (a.get("cross_check") or {}).get("result")
        if cc == "fail":
            e("almanac.cross_check failed (>2 min from the published panchang)")
        elif cc != "pass":
            w("almanac.cross_check not run: compare with one published panchang")
    return s, errs, warns


def holes_in(s):
    out = []
    for f in s.get("facts", []):
        if f.get("value") is None and s.get("kind") != "panchang":
            out.append(f"facts.{f.get('id')}.value")
    for x in s.get("sources", []):
        if x.get("evidence") != "computed" and not x.get("read_on"):
            out.append(f"sources.{x.get('id')}.read_on")
        if "PLACEHOLDER" in (x.get("document") or ""):
            out.append(f"sources.{x.get('id')}.url")
    if s.get("as_of") is None:
        out.append("as_of")
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    strict = "--strict" in sys.argv
    if not args:
        raise SystemExit(__doc__)
    target = args[0]
    banned = never_link_domains()
    sheets = [target] if os.path.isfile(target) else sorted(glob.glob(os.path.join(target, "*", "fact-sheet.yaml")))
    n_err = n_warn = 0
    listed = None
    day_path = os.path.join(target, "day.yaml") if os.path.isdir(target) else None
    if day_path and os.path.exists(day_path):
        day = miniyaml.load(open(day_path, encoding="utf-8").read())
        listed = {(h.get("sheet"), h.get("field")) for h in day.get("holes") or []}
        ids = {i.get("id") for i in day.get("items") or []}
    elif day_path:
        print("WARNING day.yaml missing (run build_day.py)")
        n_warn += 1
    for p in sheets:
        s, errs, warns = lint_sheet(p, banned)
        if listed is not None:
            for h in holes_in(s):
                if (s.get("id"), h) not in listed:
                    warns.append(f"hole {h} not listed in day.yaml holes")
            if s.get("id") not in ids:
                warns.append("sheet not in day.yaml items")
        print(f"{p}: {len(errs)} error(s), {len(warns)} warning(s)")
        for x in errs:
            print(f"  ERROR {x}")
        for x in warns:
            print(f"  WARNING {x}")
        n_err += len(errs)
        n_warn += len(warns)
    print(f"TOTAL {len(sheets)} sheet(s): {n_err} error(s), {n_warn} warning(s)")
    sys.exit(1 if n_err or (strict and n_warn) else 0)


if __name__ == "__main__":
    main()
