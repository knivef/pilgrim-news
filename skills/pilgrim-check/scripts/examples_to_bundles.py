#!/usr/bin/env python3
"""Turn the repo's finished samples into post bundles, so pilgrim-check can be tested on them.

  python3 examples_to_bundles.py [--repo PILGRIM_NEWS_ROOT] [--out DIR]

- The 12 samples in bulletins/examples.csv (F1, F3, FC x EN/HI/HR/TE), card text from bulletins/card-data/*.json,
  card images from bulletins/cards/*.png.
- The 8 E7 samples in bulletins/formats-v2-panchang-news-reactions.md section 7 (P1 and N1 x 4 editions).
Fact sheets: examples/fact-sheets/*.yaml (beatpack's frozen pilgrim fixtures, the same facts).

Known gap written into the F1/F3/FC bundles: their cards were rendered before D53-PIL added the channel mark,
so channel-mark is listed under known_gaps (a HOLD on a sample, a FAIL on anything approved).
Default --out: skills/pilgrim-check/examples/samples/.
"""
import argparse
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import pilgrim_rules as R  # noqa: E402

LANG_OF = {"English": "en", "Hindi (Devanagari)": "hi", "Hindi (Roman script)": "hr", "Telugu": "te"}
SHEETS = {"F1": "KUMBH-2027-AMRIT-01", "F3": "KUMBH-2027-AMRIT-01-EVE", "FC": "KUMBH-2027-AMRIT-01-FIX",
          "P1": "KUMBH-2027-P1-0306", "N1": "KASHI-2027-N1-SUBEDARGANJ"}
CHANNEL = {"F1": 1, "F3": 1, "FC": 1, "P1": 1, "N1": 2}
GAP = {"check": "channel-mark",
       "why": "card rendered 14-16 Dec, before D53-PIL added the channel mark; re-render with Prismcast whatsapp-pilgrim"}


def rel(path, start):
    return os.path.relpath(path, start)


def from_csv(repo, out):
    rows = list(csv.DictReader(open(os.path.join(repo, "bulletins", "examples.csv"), encoding="utf-8")))
    by_fmt = {}
    for r in rows:
        by_fmt.setdefault(r["format"], []).append(r)
    made = []
    for fmt, rs in by_fmt.items():
        bdir = os.path.join(out, f"kumbh-{fmt.lower()}")
        os.makedirs(bdir, exist_ok=True)
        eds = {}
        for r in rs:
            code = LANG_OF[r["language"]]
            cd = os.path.join(repo, "bulletins", "card-data", r["id"] + ".json")
            eds[code] = {
                "card_data": rel(cd, bdir),
                "card_image": rel(os.path.join(repo, "bulletins", r["card_image"]), bdir),
                "caption": r["caption"],
                "voice": r["voice_note"],
                "native_reader": None,
                "source_row": f"bulletins/examples.csv#{r['id']}",
            }
        b = {"schema": "pilgrim-post-bundle/1", "id": SHEETS[fmt], "format": fmt, "channel": CHANNEL[fmt],
             "status": "sample", "fact_sheet": rel(os.path.join(SKILL, "examples", "fact-sheets", SHEETS[fmt] + ".yaml"), bdir),
             "known_gaps": [GAP], "editions": {k: eds[k] for k in R.LANGS if k in eds}}
        if fmt == "FC":
            b["correction_of_sheet"] = rel(os.path.join(SKILL, "examples", "fact-sheets", SHEETS["F1"] + ".yaml"), bdir)
        json.dump(b, open(os.path.join(bdir, "bundle.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        made.append(bdir)
    return made


def from_e7(repo, out):
    text = open(os.path.join(repo, "bulletins", "formats-v2-panchang-news-reactions.md"), encoding="utf-8").read()
    secs = re.split(r"^#### ", text, flags=re.M)[1:]
    by_fmt = {}
    for s in secs:
        m = re.match(r"(P1|N1) · (EN|HI|HR|TE) · SAMPLE", s)
        if not m:
            continue
        fmt, code = m.group(1), m.group(2).lower()
        blocks = re.findall(r"```\n(.*?)\n```", s, re.S)
        if len(blocks) < 2:
            continue
        voice = re.search(r"^Voice[^`\n]*`([^`]+)`", s, re.M)
        by_fmt.setdefault(fmt, {})[code] = {
            "card_text": blocks[0],
            "channel_mark": R.CHANNEL_NAMES[CHANNEL[fmt]][code],   # P1/N1 templates carry the mark from the start (E7 6.2)
            "watermark": R.SAMPLE_WATERMARK,
            "caption": blocks[1],
            "voice": voice.group(1) if voice else "",
            "native_reader": None,
            "source_row": f"bulletins/formats-v2-panchang-news-reactions.md 7 ({fmt} {code.upper()})",
        }
    made = []
    for fmt, eds in by_fmt.items():
        bdir = os.path.join(out, f"{'kumbh' if fmt == 'P1' else 'kashi'}-{fmt.lower()}")
        os.makedirs(bdir, exist_ok=True)
        b = {"schema": "pilgrim-post-bundle/1", "id": SHEETS[fmt], "format": fmt, "channel": CHANNEL[fmt],
             "status": "sample", "fact_sheet": rel(os.path.join(SKILL, "examples", "fact-sheets", SHEETS[fmt] + ".yaml"), bdir),
             "known_gaps": [], "editions": {k: eds[k] for k in R.LANGS if k in eds}}
        json.dump(b, open(os.path.join(bdir, "bundle.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        made.append(bdir)
    return made


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo")
    ap.add_argument("--out", default=os.path.join(SKILL, "examples", "samples"))
    a = ap.parse_args()
    repo = a.repo or R.find_repo_root(HERE)
    if not repo:
        sys.exit("pilgrim-news repo not found (pass --repo)")
    made = from_csv(repo, a.out) + from_e7(repo, a.out)
    for d in made:
        print(d)


if __name__ == "__main__":
    main()
