#!/usr/bin/env python3
"""pilgrim-research self-test. python3 selftest.py  (full with pyswisseph; solar-only checks without it)."""
import copy
import csv
import datetime as dt
import glob
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fact_sheet_lint as L  # noqa: E402
import miniyaml  # noqa: E402
import panchang_day as P  # noqa: E402

SKILL = os.path.dirname(HERE)
FAILED = []
HINDI_DAYS = {"सोमवार": 0, "मंगलवार": 1, "बुधवार": 2, "गुरुवार": 3, "शुक्रवार": 4, "शनिवार": 5, "रविवार": 6}


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail and not ok else ""))
    if not ok:
        FAILED.append(name)


def mins(hm):
    h, m = hm.split(":")
    return int(h) * 60 + int(m)


def near(a, b, tol):
    return abs((mins(a) - mins(b) + 720) % 1440 - 720) <= tol


# 1. temple lists: weekday self-check of every transcribed row
for f in ("khatu-shyam-2083.csv", "bihariji-festivals-2083.csv"):
    bad = [r["date"] for r in csv.DictReader(open(os.path.join(SKILL, "data", "lists", f), encoding="utf-8"))
           if r["weekday"] != P.WEEKDAYS[dt.date.fromisoformat(r["date"]).weekday()]]
    check(f"list {f}: weekdays match dates", not bad, ",".join(bad))
uj = json.load(open(os.path.join(SKILL, "data", "lists", "ujjain-mahakal-2083.json"), encoding="utf-8"))["data"]
bad = [r["date"][:10] for r in uj if HINDI_DAYS.get(r["day"]) is not None
       and HINDI_DAYS[r["day"]] != dt.date.fromisoformat(r["date"][:10]).weekday()]
check("list ujjain json: weekdays match the date prefix (UTC midnight = IST date)", not bad, ",".join(bad))

# 2. anchor cities from the data file (D59-PIL)
A = P.load_anchors()
check("anchor kumbh 2027-04-20 = haridwar", P.anchor_city(A, "kumbh", "2027-04-20")[0] == "haridwar")
check("anchor kumbh 2027-04-21 = nashik", P.anchor_city(A, "kumbh", "2027-04-21")[0] == "nashik")
check("anchor braj default = vrindavan", P.anchor_city(A, "braj-khatu-shyam", "2026-12-21")[0] == "vrindavan")
check("anchor K3 pending_official skipped: kumbh 2028-03-28 = nashik (K2 holds)",
      P.anchor_city(A, "kumbh", "2028-03-28")[0] == "nashik")
check("anchor shorter row wins: braj 2027-03-18 = khatu (B3)", P.anchor_city(A, "braj-khatu-shyam", "2027-03-18")[2]["id"] == "B3")
check("anchor shirdi S1 2027-08-02 = nashik", P.anchor_city(A, "shirdi-nashik", "2027-08-02")[0] == "nashik")
check("anchor kashi A1 2027-01-20 = prayagraj", P.anchor_city(A, "kashi-ayodhya-prayagraj", "2027-01-20")[0] == "prayagraj")
check("7 tithi-derived rows carry the estimate flag",
      sum(1 for c in A["channels"].values() for r in c["seasons"] if r.get("estimate")) == 7)
check("no Somnath row (PM ruling)", "somnath" not in A["cities"])
cfg = P.load_channels()
check("every channel has an anchor entry", set(cfg["groups"]) <= set(A["channels"]))

# 3. solar calculator vs Drik (Haridwar 21 Dec 2026: 07:09 / 17:22, Rahukaal Mon 08:25-09:42)
c = A["cities"]["haridwar"]
r, s = P.noaa_solar("2026-12-21", c["lat"], c["lon"], c["tz"])
check("NOAA sunrise Haridwar 21 Dec within 1 min of Drik", near(P.hm(r), "07:09", 1), P.hm(r))
check("NOAA sunset Haridwar 21 Dec within 1 min of Drik", near(P.hm(s), "17:22", 1), P.hm(s))
rs, re_ = P.segments(r, s, 8)[P.RAHU_SEGMENT["monday"] - 1]
check("Rahukaal Monday = 2nd eighth, within 1 min of Drik", near(P.hm(rs), "08:25", 1) and near(P.hm(re_), "09:42", 1))

# 4. full builds (need pyswisseph)
if P.HAVE_SWE:
    sh, _ = P.build("kumbh", "2026-12-21")
    a = sh["almanac"]
    check("21 Dec: temple line = pradosh_vrat from mahakaleshwar",
          a["observance"] and a["observance"]["name"] == "pradosh_vrat" and a["observance"]["list"] == "mahakaleshwar")
    check("21 Dec: no clash (trayodashi in Pradosh kaal, Drik: Soma Pradosh)", a["clashes"] == [], str(a["clashes"]))
    check("21 Dec: tithi dwadashi till 17:36 (Drik) +-2", a["fields"]["tithi"]["name"] == "dwadashi"
          and near(a["fields"]["tithi"]["end"], "17:36", 2))
    check("21 Dec: nakshatra bharani till 13:08 (Drik) +-2", a["fields"]["nakshatra"]["name"] == "bharani"
          and near(a["fields"]["nakshatra"]["end"], "13:08", 2))
    sh, _ = P.build("kumbh", "2026-12-17")
    a = sh["almanac"]
    check("17 Dec: no list -> observance null, weekday line thursday/vishnu",
          a["observance"] is None and a["weekday_line"] == {"weekday": "thursday", "deity": "vishnu"})
    sh, _ = P.build("kumbh", "2027-03-06")
    a = sh["almanac"]
    check("6 Mar 2027 (beatpack E7 golden): mahashivratri, tithi end 12:03 +-2, nishita 00:04-00:53 +-1",
          a["observance"]["name"] == "mahashivratri" and near(a["fields"]["tithi"]["end"], "12:03", 2)
          and a["fields"]["muhurat"]["name"] == "nishita" and near(a["fields"]["muhurat"]["start"], "00:04", 1)
          and near(a["fields"]["muhurat"]["end"], "00:53", 1))
    m = a["fields"]["masa"]
    check("6 Mar 2027 masa: Purnimanta Phalguna / Amanta Magha, krishna (Drik Haridwar, E7 4.x)",
          m["purnimanta"]["name"] == "phalguna" and m["amanta"]["name"] == "magha" and m["paksha"] == "krishna"
          and not m["amanta"]["adhika"], str(m))
    sh, _ = P.build("kumbh", "2026-12-17")
    m = sh["almanac"]["fields"]["masa"]
    check("17 Dec 2026 masa: Margashirsha shukla in both systems",
          m["amanta"]["name"] == m["purnimanta"]["name"] == "margashirsha" and m["paksha"] == "shukla", str(m))
    got = {d: P.build("kumbh", d)[0]["almanac"]["fields"]["masa"] for d in ("2026-05-10", "2026-06-05", "2026-07-05")}
    check("Adhik Jyeshtha 2026 (17 May-15 Jun): 10 May = Vaishakha/Jyeshtha, 5 Jun = adhika in both, 5 Jul = Jyeshtha/Ashadha",
          (got["2026-05-10"]["amanta"]["name"], got["2026-05-10"]["purnimanta"]["name"]) == ("vaishakha", "jyeshtha")
          and got["2026-06-05"]["amanta"]["adhika"] and got["2026-06-05"]["purnimanta"]["adhika"]
          and (got["2026-07-05"]["amanta"]["name"], got["2026-07-05"]["purnimanta"]["name"]) == ("jyeshtha", "ashadha")
          and not got["2026-07-05"]["amanta"]["adhika"], json.dumps(got))
    sh, _ = P.build("shirdi-nashik", "2026-12-24")
    check("Shirdi Thursday weekday line = sai_baba", sh["almanac"]["observance"] is not None
          or sh["almanac"]["weekday_line"]["deity"] == "sai_baba")
    # clash logging: pretend a list puts Pradosh one day early
    cache = {}
    comp = lambda d: cache.setdefault(d, P.compute_swe(d, c["lat"], c["lon"], c["tz"]))  # noqa: E731
    fake = {"list": "test", "name": "pradosh_vrat", "date": "2026-12-20"}
    cl = P.clash_check(cfg, fake, "2026-12-20", "haridwar", comp)
    check("clash logged when the list date misses the rule; computed date found",
          len(cl) == 1 and cl[0]["computed_date"] == "2026-12-21", str(cl))
else:
    print("SKIP full builds: pyswisseph not installed (pip install pyswisseph)")

# 5. lint: the worked example passes; a bad sheet fails
ex = os.path.join(SKILL, "examples", "kumbh-haridwar", "out", "kumbh")
banned = L.never_link_domains()
check("do-not-use.md domains parsed", "shribankebihariji.com" in banned, str(len(banned)))
errs = []
for p in glob.glob(os.path.join(ex, "*", "*", "fact-sheet.yaml")):
    errs += L.lint_sheet(p, banned)[1]
check("worked example sheets: 0 lint errors", not errs and glob.glob(os.path.join(ex, "*", "*")), str(errs))
src = glob.glob(os.path.join(ex, "2026-12-17", "KUMBH-2026-N1-*", "fact-sheet.yaml"))[0]
bad = miniyaml.load(open(src, encoding="utf-8").read())
bad = copy.deepcopy(bad)
bad["sources"][0]["url"] = "https://shribankebihariji.com/x"
bad["check"]["status"] = "checked"
bad["facts"][4].pop("slot_hint")
with tempfile.TemporaryDirectory() as t:
    d = os.path.join(t, bad["id"])
    os.makedirs(d)
    open(os.path.join(d, "fact-sheet.yaml"), "w", encoding="utf-8").write(miniyaml.dump(bad))
    e = L.lint_sheet(os.path.join(d, "fact-sheet.yaml"), banned)[1]
check("bad sheet: never-link domain, checked without role, hole without slot_hint all caught",
      any("never-link" in x for x in e) and any("checked_by_role" in x for x in e)
      and any("slot_hint" in x for x in e), str(e))

print(f"\n{'FAIL' if FAILED else 'PASS'}: {len(FAILED)} failed")
sys.exit(1 if FAILED else 0)
