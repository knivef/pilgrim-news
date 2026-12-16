#!/usr/bin/env python3
"""The day's watch list for one channel, from sources/by-channel/*.csv, and (optionally) fresh feed items.

    python3 watch_list.py --group kumbh                       # what to watch, tier 1 first
    python3 watch_list.py --group kumbh --fetch --hours 36 --out DIR
        # also pulls every verified RSS/Atom and Google News feed of the group (stdlib only), keeps items
        # newer than --hours, and writes DIR/candidates.json (raw downloads in DIR/raw/, untrusted data).

Candidates are SIGNALS, never facts: each one needs its tier-1 notice found and read before it becomes a sheet
(references/workflow.md step 3). When beatpack is installed, prefer its source-scout for registry health:
    python3 ~/Claude/beatpack/skills/source-scout/scripts/scout.py --help
"""
import argparse
import csv
import datetime as dt
import email.utils
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
FILES = {
    "kumbh": "channel-1-kumbh.csv",
    "kashi-ayodhya-prayagraj": "channel-2-kashi-ayodhya-prayagraj.csv",
    "braj-khatu-shyam": "channel-3-braj-khatu-shyam.csv",
    "mahakal-jyotirlingas": "channel-4-mahakal-jyotirlingas.csv",
    "shirdi-nashik": "channel-5-shirdi-nashik.csv",
}
FEEDS = ("RSS/Atom feed", "Google News RSS")


def rows(group, include_shared=True):
    base = os.path.join(REPO, "sources", "by-channel")
    out = list(csv.DictReader(open(os.path.join(base, FILES[group]), encoding="utf-8")))
    if include_shared:
        out += list(csv.DictReader(open(os.path.join(base, "shared.csv"), encoding="utf-8")))
    return [r for r in out if r.get("Status") not in ("dead",)]


def tier(r):
    m = re.match(r"(\d)", r.get("Tier") or "")
    return int(m.group(1)) if m else 9


def parse_date(s):
    if not s:
        return None
    try:
        return email.utils.parsedate_to_datetime(s)
    except Exception:
        pass
    try:
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except Exception:
        return None


def fetch_feed(url, raw_dir, rid):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (pilgrim-research watch list)"})
    data = urllib.request.urlopen(req, timeout=20).read()
    open(os.path.join(raw_dir, f"{rid}.xml"), "wb").write(data)
    root = ET.fromstring(data)
    items = []
    for it in root.iter():
        tag = it.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        get = {c.tag.split("}")[-1]: c for c in it}
        title = (get.get("title").text or "").strip() if get.get("title") is not None else ""
        link = ""
        if get.get("link") is not None:
            link = get["link"].text or get["link"].attrib.get("href", "")
        when = None
        for k in ("pubDate", "published", "updated", "date"):
            if get.get(k) is not None:
                when = parse_date(get[k].text)
                break
        items.append({"title": title, "url": link.strip(), "published": when.isoformat() if when else None,
                      "_when": when})
    return items


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--group", required=True, choices=sorted(FILES))
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--hours", type=float, default=36)
    ap.add_argument("--out")
    ap.add_argument("--no-shared", action="store_true")
    a = ap.parse_args()
    rs = sorted(rows(a.group, not a.no_shared), key=lambda r: (tier(r), r.get("Access method", ""), r["ID"]))
    print(f"# Watch list: {a.group} ({len(rs)} sources; tier 1 = publish, 2 = speed, 3 = signal)")
    for r in rs:
        where = r.get("Feed URL") or r.get("Website / page") or (f"x.com/{r['X handle']}" if r.get("X handle") else "")
        print(f"T{tier(r)} {r['ID']:7} {r.get('Access method', ''):22} {r['Source'][:48]:48} {where}")
    if not a.fetch:
        return
    if not a.out:
        raise SystemExit("--fetch needs --out")
    raw = os.path.join(a.out, "raw")
    os.makedirs(raw, exist_ok=True)
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=a.hours)
    cands, failures = [], []
    for r in rs:
        if r.get("Access method") not in FEEDS or not r.get("Feed URL") or r.get("Status") != "verified":
            continue
        try:
            for it in fetch_feed(r["Feed URL"], raw, r["ID"]):
                w = it.pop("_when")
                if w and w.tzinfo and w >= cutoff:
                    cands.append({"source_id": r["ID"], "source": r["Source"], "tier": tier(r), **it})
        except Exception as e:
            failures.append({"source_id": r["ID"], "url": r["Feed URL"], "error": str(e)[:160]})
    cands.sort(key=lambda c: (c["tier"], c["published"] or ""), reverse=False)
    out = {"group": a.group, "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"),
           "hours": a.hours, "candidates": cands, "failures": failures,
           "note": "Signals only. Find and read the tier-1 notice before writing a sheet."}
    path = os.path.join(a.out, "candidates.json")
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\n{len(cands)} candidate(s), {len(failures)} feed failure(s) -> {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
