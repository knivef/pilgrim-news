#!/usr/bin/env python3
"""pilgrim-check selftest: the repo's 20 samples must come out HOLD (never FAIL), every broken rule must FAIL,
and a fully approved post must come out READY.

  python3 selftest.py            -> prints each case, exit 1 on any miss
"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import check_post as C  # noqa: E402
import miniyaml  # noqa: E402
import pilgrim_rules as R  # noqa: E402

FAILS = []


def ok(cond, name):
    print(("ok   " if cond else "MISS ") + name)
    if not cond:
        FAILS.append(name)


def run(bdir):
    (b, eds), = C.run(bdir, quiet=True)
    return {E.code: E for E in eds}


def levels(E, check):
    return {r["level"] for r in E.results if r["check"] == check}


def mutate(src, tmp, name, fn, fs_fn=None):
    d = os.path.join(tmp, name)
    shutil.copytree(src, d)
    shutil.rmtree(os.path.join(d, "check"), ignore_errors=True)
    b = json.load(open(os.path.join(d, "bundle.json"), encoding="utf-8"))
    # keep relative paths working from the new folder
    for key in ("fact_sheet", "correction_of_sheet"):
        if b.get(key):
            b[key] = os.path.normpath(os.path.join(src, b[key]))
    for ed in b["editions"].values():
        for key in ("card_data", "card_image"):
            if ed.get(key):
                ed[key] = os.path.normpath(os.path.join(src, ed[key]))
    if fs_fn:
        fs = miniyaml.load(open(b["fact_sheet"], encoding="utf-8").read())
        fs_fn(fs)
        p = os.path.join(d, "fact-sheet.json")
        json.dump(fs, open(p, "w", encoding="utf-8"), ensure_ascii=False)
        b["fact_sheet"] = p
    fn(b)
    json.dump(b, open(os.path.join(d, "bundle.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return run(d)


def main():
    subprocess.run([sys.executable, os.path.join(HERE, "examples_to_bundles.py")], check=True, capture_output=True)
    S = os.path.join(SKILL, "examples", "samples")
    F1, F3, FC, P1, N1 = (os.path.join(S, x) for x in ("kumbh-f1", "kumbh-f3", "kumbh-fc", "kumbh-p1", "kashi-n1"))

    # 1. the samples: 12 from examples.csv + 8 from E7 section 7, all HOLD, no FAIL
    n = 0
    for d in (F1, F3, FC, P1, N1):
        for code, E in run(d).items():
            n += 1
            ok(E.verdict == "HOLD", f"sample {os.path.basename(d)} {code.upper()} is HOLD (got {E.verdict})")
    ok(n == 20, f"20 sample editions checked (got {n})")
    E = run(F1)["hi"]
    ok("HOLD" in levels(E, "placeholders"), "F1 HI shows its known placeholders")
    ok(not levels(E, "native-reader"), "F1 HI does not wait for a native reader (D23)")
    ok("HOLD" in levels(E, "operator-approval"), "F1 HI waits for the operator's approval")
    ok("HOLD" in levels(run(F1)["hr"], "native-reader"), "F1 HR waits for the native reader")
    ok("HOLD" in levels(run(F1)["te"], "native-reader"), "F1 TE waits for the native reader")
    ok("PASS" not in levels(run(F1)["en"], "native-reader") and not levels(run(F1)["en"], "native-reader"),
       "EN needs no native reader")
    ok("HOLD" in levels(E, "channel-mark"), "F1 channel mark missing is a known gap (HOLD) on the sample")

    # 2. each rule bites
    tmp = tempfile.mkdtemp(prefix="pilgrim-check-")
    try:
        def card_fn(code, key, val):
            def f(b):
                cd = json.load(open(b["editions"][code]["card_data"], encoding="utf-8"))
                cd[key] = val
                b["editions"][code]["card"] = cd
                b["editions"][code].pop("card_data")
            return f

        def cap_fn(code, old, new):
            def f(b):
                c = b["editions"][code]["caption"]
                assert old in c, old
                b["editions"][code]["caption"] = c.replace(old, new)
            return f

        E = mutate(F1, tmp, "words", card_fn("en", "headline", "Haridwar Ardh Kumbh 2027: please do note the 3 Amrit Snan days now"))["en"]
        ok("FAIL" in levels(E, "caps"), "card over 40 words FAILs caps")
        E = mutate(F1, tmp, "capt", cap_fn("te", "హరిద్వార్ (ఉత్తరాఖండ్)", "హరిద్వార్ (ఉత్తరాఖండ్) " + "అ" * 60))["te"]
        ok("FAIL" in levels(E, "caps"), "Telugu caption over 450 FAILs caps")
        E = mutate(F1, tmp, "today", card_fn("hi", "headline", "आज हरिद्वार: 3 अमृत स्नान नोट कर लें"))["hi"]
        ok("FAIL" in levels(E, "no-today"), "आज on the card FAILs")
        E = mutate(F1, tmp, "nosrc", cap_fn("en", "> As of [date] · Source: Haridwar mela administration, as reported by PTI\n", ""))["en"]
        ok("FAIL" in levels(E, "source-line"), "caption without '> Source' line FAILs")
        E = mutate(F1, tmp, "press", card_fn("en", "source", "As of [d] [Mon] [yyyy] · Source: mela administration"))["en"]
        ok("FAIL" in levels(E, "source-line"), "press-based date without 'as reported by' on the card FAILs")
        E = mutate(F1, tmp, "date", cap_fn("en", "- Mon 8 Mar 2027", "- Tue 9 Mar 2027"))["en"]
        ok("FAIL" in levels(E, "dates"), "a date not in the fact sheet FAILs")
        E = mutate(F1, tmp, "wkday", cap_fn("en", "- Mon 8 Mar 2027", "- Tue 8 Mar 2027"))["en"]
        ok("FAIL" in levels(E, "dates"), "a wrong weekday FAILs")
        E = mutate(F1, tmp, "wkday-hi", cap_fn("hi", "8 मार्च 2027, सोमवार", "8 मार्च 2027, रविवार"))["hi"]
        ok("FAIL" in levels(E, "dates"), "a wrong Hindi weekday FAILs")
        E = mutate(F1, tmp, "tier", lambda b: None, lambda fs: fs["sources"][0].update(tier=2))["en"]
        ok("FAIL" in levels(E, "dates"), "a date resting on a tier-2 source FAILs")
        E = mutate(F1, tmp, "hijack", cap_fn("en", "https://haridwarkumbh.uk.gov.in", "https://shrigangasabha.org"))["en"]
        ok("FAIL" in levels(E, "never-link"), "shrigangasabha.org (R6 hijacked) FAILs never-link")
        E = mutate(F1, tmp, "dnu", cap_fn("hi", "जो स्नान को", "बुकिंग: maghmela2027.com\nजो स्नान को"))["hi"]
        ok("FAIL" in levels(E, "never-link"), "a do-not-use.md domain FAILs never-link")
        E = mutate(F1, tmp, "dnu-fs", lambda b: None, lambda fs: fs["link"].update(url="https://www.ujjainmahakumbh.in"))["en"]
        ok("FAIL" in levels(E, "never-link"), "a never-link domain in the fact sheet FAILs")
        E = mutate(F1, tmp, "short", cap_fn("en", "https://haridwarkumbh.uk.gov.in", "https://bit.ly/x1"))["en"]
        ok("FAIL" in levels(E, "link"), "a link shortener FAILs")
        E = mutate(F1, tmp, "rb-f1", lambda b: b["editions"]["en"].update(
            caption=b["editions"]["en"]["caption"] + "\n\n*Going?* React 👇\n🙏 Dip\n👍 Go\n😢 Can't"))["en"]
        ok("FAIL" in levels(E, "reaction-block"), "a reaction block on F1 FAILs")
        E = mutate(FC, tmp, "fc-pray", cap_fn("en", "*Correction", "🙏 *Correction"))["en"]
        ok("FAIL" in levels(E, "reaction-block"), "🙏 on a correction FAILs")
        E = mutate(FC, tmp, "fc-fact", card_fn("en", "fact", "14 Mar 2027"))["en"]
        ok("FAIL" in levels(E, "dates"), "the wrong date as the correction's big fact FAILs")

        def p1cap(fn):
            def f(b):
                b["editions"]["en"]["caption"] = fn(b["editions"]["en"]["caption"])
            return f
        E = mutate(P1, tmp, "p1-noblock", p1cap(lambda c: c.split("\n\n*What")[0]))["en"]
        ok("FAIL" in levels(E, "reaction-block"), "P1 without a reaction block FAILs")
        E = mutate(P1, tmp, "p1-order", p1cap(lambda c: c.replace("Send this to anyone going for the holy dip.\n\n", "")
                                               + "\nSend this to anyone going for the holy dip."))["en"]
        ok("FAIL" in levels(E, "reaction-block"), "P1 block not last / share line after it FAILs")
        E = mutate(P1, tmp, "p1-role", p1cap(lambda c: c.replace("\n😢 Can't this time", "")))["en"]
        ok("FAIL" in levels(E, "reaction-block"), "P1 block missing 😢 FAILs")
        E = mutate(P1, tmp, "p1-laugh", p1cap(lambda c: c.replace("😢 Can't this time", "😂 Can't this time")))["en"]
        ok("FAIL" in levels(E, "emoji") or "FAIL" in levels(E, "reaction-block"), "😂 in the block FAILs")
        E = mutate(P1, tmp, "p1-press", p1cap(lambda c: c.replace("👍 Leave early for the dip", "👍 Leave early, must share")))["en"]
        ok("FAIL" in levels(E, "reaction-block"), "pressure word in a reaction line FAILs")
        E = mutate(P1, tmp, "p1-mark", lambda b: b["editions"]["te"].update(channel_mark="Kumbh 2027–28 · Telugu"))["te"]
        ok("FAIL" in levels(E, "channel-mark"), "a Latin channel mark on the Telugu card FAILs (D12d)")
        E = mutate(P1, tmp, "p1-words", lambda b: b["editions"]["te"].update(
            card_text=b["editions"]["te"]["card_text"].replace("హర హర గంగే", "హర హర గంగే " + "ఓం " * 5)))["te"]
        ok("FAIL" in levels(E, "caps"), "Telugu P1 card over 43 words FAILs")
        E = mutate(F1, tmp, "nowm", card_fn("en", "watermark", ""))["en"]
        ok("FAIL" in levels(E, "sample-mark"), "a sample card without the SAMPLE watermark FAILs")
        E = mutate(F1, tmp, "appr", lambda b: b.update(status="approved"))["en"]
        ok("FAIL" in levels(E, "sample-mark") and "FAIL" in levels(E, "channel-mark"),
           "approved without approval/checked sheet FAILs, and known gaps stop applying")
        E = mutate(F1, tmp, "rej", lambda b: b["editions"]["te"].update(
            native_reader={"name": "T. Reader", "decision": "rejected", "at": "2026-12-17", "note": "register"}))["te"]
        ok("FAIL" in levels(E, "native-reader"), "a native reader's rejection FAILs")
        E = mutate(F1, tmp, "appr-nr", lambda b: b["editions"]["hr"].update(
            native_reader={"name": "H. Reader", "decision": "approved", "at": "2026-12-17"}))["hr"]
        ok(levels(E, "native-reader") == {"PASS"}, "a native reader's approval PASSes")
        E = mutate(F1, tmp, "op-hi", lambda b: b["editions"]["hi"].update(
            operator_approval={"name": "Desk", "at": "2026-12-17"}))["hi"]
        ok(levels(E, "operator-approval") == {"PASS"} and not levels(E, "native-reader"),
           "HI with the operator's approval needs nothing from a reader")
        E = mutate(F1, tmp, "rej-hi", lambda b: b["editions"]["hi"].update(
            native_reader={"name": "H. Reader", "decision": "rejected", "at": "2026-12-17", "note": "spelling"}))["hi"]
        ok("FAIL" in levels(E, "native-reader"), "a Hindi reader's rejection of HI still FAILs")

        # 3. a fully approved, checked post is READY
        def approve_fs(fs):
            fs["check"] = {"status": "checked", "checked_by_role": "desk", "checked_at": "2027-03-05T18:00+05:30"}
            fs["sample"] = False
            fs["as_of"] = "2027-03-05T18:00+05:30"
            for s in fs["sources"]:
                s["read_on"] = "2027-03-05"

        def approve(b):
            b["status"] = "approved"
            b["approval"] = {"by": "user", "at": "2027-03-01"}
            ed = b["editions"]["en"]
            ed["watermark"] = ""
            ed["operator_approval"] = {"name": "Desk", "at": "2027-03-05"}
            ed["card_image"] = os.path.join(R.find_repo_root(HERE), "bulletins", "cards", "f1-en.png")
            b["editions"] = {"en": ed}
        E = mutate(P1, tmp, "ready", approve, approve_fs)["en"]
        ok(E.verdict == "READY", f"approved, checked P1 EN is READY (got {E.verdict}: "
                                 + "; ".join(r['msg'] for r in E.results if r['level'] in ('FAIL', 'HOLD'))[:200] + ")")

        # 4. outputs written
        out = os.path.join(F1, "check")
        for f in ("report.md", "report.json", "native-reader-hindi.md", "native-reader-telugu.md", "paste-and-post.md"):
            ok(os.path.exists(os.path.join(out, f)), f"writes {f}")
        ps = open(os.path.join(out, "paste-and-post.md"), encoding="utf-8").read()
        ok(R.SAMPLE_WATERMARK in ps and "Do not post yet" in ps, "paste sheet of a sample says SAMPLE and do not post")
        ps = open(os.path.join(FC, "check", "paste-and-post.md"), encoding="utf-8").read()
        ok("Card and caption first, then the voice note (D19)" in ps, "correction posting order is card first (D19)")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # 4b. PS4: every pilgrim-compose worked example checks with no FAIL (P1, N1, F1, F3, FC)
    comp = os.path.join(SKILL, "..", "pilgrim-compose", "examples")
    seen = set()
    tmp = tempfile.mkdtemp()
    try:
        for ex in sorted(os.listdir(comp)):
            src = os.path.join(comp, ex, "out")
            if not os.path.exists(os.path.join(src, "bundle.json")):
                continue
            # work on a copy so the committed check/ outputs are not rewritten by the selftest
            d = os.path.join(tmp, ex)
            shutil.copytree(os.path.join(comp, ex), d)
            for b, eds in C.run(os.path.join(d, "out"), quiet=True):
                seen.add(b["_format"])
                bad = [f"{E.code}:{r['check']}" for E in eds for r in E.results if r["level"] == "FAIL"]
                ok(not bad, f"compose example {ex} {b['_format']}: no FAIL" + (f" {bad}" if bad else ""))
        ok({"P1", "N1", "F1", "F3", "FC"} <= seen, "compose examples cover P1, N1, F1, F3, FC")
        # weekday-line P1 (no hook): no link line is right (E7 4.10); a festival P1 without its link still FAILs
        (b, eds), = [x for x in C.run(os.path.join(tmp, "kumbh-haridwar-2026-12-17", "out"), quiet=True)
                     if x[0]["_format"] == "P1"]
        ok(all("FAIL" not in levels(E, "link") for E in eds), "weekday P1 without a link passes (E7 4.10)")
        d = os.path.join(tmp, "haridwar-2027-03-06", "out")
        for f in os.listdir(os.path.join(d, "paste")):
            if f.startswith("p1-") and f.endswith(".caption.txt"):
                pth = os.path.join(d, "paste", f)
                txt = open(pth, encoding="utf-8").read()
                open(pth, "w", encoding="utf-8").write(
                    "\n".join(ln for ln in txt.split("\n") if "haridwarkumbh.uk.gov.in" not in ln))
        (b, eds), = [x for x in C.run(d, quiet=True) if x[0]["_format"] == "P1"]
        ok(all("FAIL" in levels(E, "link") for E in eds), "festival P1 without its link still FAILs")
        ok("పూర్తి సమాచారం:" in R.LINK_LABELS["te"], "TE read-more label of pilgrim-compose accepted")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # 5. date reader and never-link list
    ok(C.extract_dates("మార్చి 6, 8, ఏప్రిల్ 14, 2027")[:2] == [(6, 3, None), (8, 3, None)], "Telugu month-first list")
    ok(C.extract_dates("మార్చి 6, 8, ఏప్రిల్ 14, 2027")[-1] == (14, 4, 2027), "Telugu date with year")
    ok(C.extract_dates("6, 8 मार्च · 14 अप्रैल") == [(6, 3, None), (8, 3, None), (14, 4, None)], "Hindi day-first list")
    ok(C.extract_dates("Rahu Kaal: 9:34–11:01 am") == [], "times are not dates")
    ok(C.extract_dates("night of 6-7 Mar") == [(6, 3, None), (7, 3, None)], "day range")
    ok(C.extract_dates("you may go") == [], "'may' is not a month")
    banned, warn, _ = R.load_never_link(R.find_repo_root(HERE))
    for d in ("shrigangasabha.org", "shribankebihariji.com", "khatushyamji.in", "saibababhaktaniwas.com",
              "ujjainmahakumbh.in", "maghmela2027.com", "trimbakeshwar.org"):
        ok(d in banned, f"never-link list has {d}")
    for d in ("somnath.org", "sai.org.in", "shanidev.com", "tribuneindia.com"):
        ok(d not in banned, f"official/evidence domain {d} is not banned")

    print(f"\n{'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} miss(es)")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
