#!/usr/bin/env python3
"""pilgrim-compose self-test (PS4). python3 selftest.py

1. Every worked example in examples/ builds with 0 errors (into a temp folder; the committed out/ is not touched).
2. Broken drafts fail the rule they break (one mutation each, on copies of the examples).
"""
import copy
import glob
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compose_bundle as C  # noqa: E402

SKILL = os.path.dirname(HERE)
FAILED = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail and not ok else ""))
    if not ok:
        FAILED.append(name)


def run(p, bdir, sample=True):
    p = C.resolve_post(copy.deepcopy(p), bdir)
    c, _ = C.check_post(p, sample, bdir)
    return {r[2] for r in c.errors}, c


# 1. examples build clean
examples = sorted(glob.glob(os.path.join(SKILL, "examples", "*", "bundle.json")))
check("at least 3 worked examples", len(examples) >= 3, str(len(examples)))
B = {}
for bpath in examples:
    bdir = os.path.dirname(bpath)
    b = json.load(open(bpath, encoding="utf-8"))
    B[os.path.basename(bdir)] = (b, bdir)
    errs = []
    for p in b["posts"]:
        e, _ = run(p, bdir, b.get("sample", True) or any(q["format"] == "FC" for q in b["posts"]))
        errs += [f"{p['id']}:{x}" for x in e]
    check(f"example {os.path.basename(bdir)}: {len(b['posts'])} posts, 0 errors", not errs, ", ".join(errs))
fmts = {p["format"] for b, _ in B.values() for p in b["posts"]}
check("examples cover P1, N1, F1, F3, FC", {"P1", "N1", "F1", "F3", "FC"} <= fmts, str(sorted(fmts)))


def post(example, pid):
    b, bdir = B[example]
    return copy.deepcopy(next(p for p in b["posts"] if p["id"] == pid)), bdir


def must_fail(name, example, pid, mutate, rule):
    p, bdir = post(example, pid)
    mutate(p)
    e, c = run(p, bdir)
    check(f"mutation fails {rule}: {name}", rule in e, f"errors={sorted(e)}")


# 2. mutations
E1, E2, E3 = "haridwar-2027-03-06", "kumbh-haridwar-2026-12-17", "kumbh-haridwar-2027-03-alerts"
must_fail("TE prints the purnimanta month (ఫాల్గుణ బహుళ)", E1, "p1-te",
          lambda p: p["caption"]["body"].__setitem__(0, p["caption"]["body"][0].replace("మాఘ బహుళ", "ఫాల్గుణ బహుళ")),
          "p1_month_paksha")
must_fail("HI prints the amanta month (माघ कृष्ण)", E1, "p1-hi",
          lambda p: p["caption"]["body"].__setitem__(0, p["caption"]["body"][0].replace("फाल्गुन कृष्ण", "माघ कृष्ण")),
          "p1_month_system")
must_fail("HR drops the month", E2, "p1-hr",
          lambda p: p["caption"]["body"].__setitem__(0, p["caption"]["body"][0].replace("Margashirsh ", "")),
          "p1_month_paksha")
must_fail("'आज' on a P1 card", E1, "p1-hi", lambda p: p["card"].__setitem__("occasion", "आज महाशिवरात्रि"),
          "no_relative_day_on_card")
must_fail("voice note on a weekday-line P1", E2, "p1-en", lambda p: p.__setitem__("voice", "Har Har Gange."),
          "p1_no_voice_on_plain_day")
must_fail("reaction line not in E7 8.2", E2, "n1-en",
          lambda p: p["caption"]["reaction"]["lines"].__setitem__(0, ["👍", "Book a hotel"]), "reaction_line_from_set")
must_fail("😂 in a reaction block", E2, "n1-hi",
          lambda p: p["caption"]["reaction"]["lines"].__setitem__(0, ["😂", "मज़ा आएगा"]), "reaction_roles")
must_fail("reaction block on F1", E3, "f1-en",
          lambda p: p["caption"].__setitem__("reaction", {"question": "Going?", "lines": [["🙏", "Take a dip in the Ganga"]]}),
          "reaction_block_only_on_p1_n1")
must_fail("bit.ly link", E3, "f1-en", lambda p: p["caption"]["link"].__setitem__("url", "https://bit.ly/x"), "no_shortener")
must_fail("FC without the correction share line", E3, "fc-en", lambda p: p["card"].__setitem__("share", "Send this on."),
          "fc_share_line")
must_fail("FC with 'today'", E3, "fc-en",
          lambda p: p["caption"]["body"].__setitem__(0, "Our post today said the third Amrit Snan is on 14 Mar."),
          "fc_no_today_in_correction")
must_fail("F3 card over the TE word cap", E3, "f3-te", lambda p: p["card"].__setitem__("fact", p["card"]["fact"] + " ఇంకా ఒక మాట"),
          "card_words")
p, bdir = post(E3, "fc-hi")
e, _ = run(p, bdir, sample=False)
check("FC composed with sample=false fails fc_sample_only (D52-BP)", "fc_sample_only" in e, str(e))

# 3. D65-PIL: the Kumbh train/bus 👍 line is in the set (4 editions), group 1 only, and the 17 Dec N1 uses it
sets, _ = C.load_reaction_sets()
want = {"EN": "Travel by train or bus", "HI": "ट्रेन या बस से जाएँगे", "HR": "Train ya bus se jayenge",
        "TE": "రైలు లేదా బస్సులో వెళ్తాం"}
check("D65-PIL train/bus 👍 row in the kumbh set, all 4 editions",
      any(e == "👍" and tx == want for e, tx in sets["kumbh"]))
check("train/bus row is group 1 only", not any(tx.get("EN") == want["EN"] for g, rows in sets.items() if g != "kumbh"
                                               for _e, tx in rows))
b, _ = B[E2]
check("17 Dec N1 uses the train/bus 👍 line in every edition",
      all(["👍", want[p["edition"]]] in p["caption"]["reaction"]["lines"] for p in b["posts"] if p["format"] == "N1"))

# 4. the masa phrase helper
m = {"amanta": {"name": "magha", "adhika": False}, "purnimanta": {"name": "phalguna", "adhika": False}, "paksha": "krishna"}
check("masa phrase: HI फाल्गुन कृष्ण, TE మాఘ బహుళ, HR Phalgun Krishna",
      (C.masa_phrase(m, "HI"), C.masa_phrase(m, "TE"), C.masa_phrase(m, "HR")) == ("फाल्गुन कृष्ण", "మాఘ బహుళ", "Phalgun Krishna"))
m2 = {"amanta": {"name": "jyeshtha", "adhika": True}, "purnimanta": {"name": "jyeshtha", "adhika": True}, "paksha": "shukla"}
check("masa phrase: adhika month prints अधिक / అధిక first",
      C.masa_phrase(m2, "HI") == "अधिक ज्येष्ठ शुक्ल" and C.masa_phrase(m2, "TE") == "అధిక జ్యేష్ఠ శుద్ధ")

print(f"\n{'FAIL' if FAILED else 'PASS'}: {len(FAILED)} failed")
sys.exit(1 if FAILED else 0)
