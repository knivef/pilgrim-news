#!/usr/bin/env python3
"""Build the daily Panchang (P1) fact sheet for one channel and one date (D46-PIL hybrid, D53-PIL, D59-PIL).

    python3 panchang_day.py --group kumbh --date 2026-12-21 --out OUT [--published drik.json] [--as-of ISO]

Rules
  - Anchor city: looked up in references/anchor-cities.yaml for the channel and date (D59-PIL). Never in code.
  - Vrat/festival line: from the temple lists the channel uses (data/channels.json -> data/lists/). The first
    non-signal list that names the date sets the line. signal_only lists (bihariji.org, D53 Q4) are logged only.
  - No list names the date: the weekday + deity line (E7 4.5, D53 Q2). observance = null, weekday_line set.
  - Hindu month (masa) at sunrise, both systems: amanta (new moon to new moon; TE edition) and purnimanta
    (purnima to purnima; EN/HI/HR). Amanta name = the Sun's sidereal rashi at the opening new moon + 1; adhika when
    two new moons fall in one rashi. In krishna paksha the purnimanta name is the next amanta month (E7 4.x:
    6 Mar 2027 = Purnimanta Phalguna, Amanta Magha).
  - Times: computed for the anchor city. Swiss Ephemeris (pyswisseph, Lahiri, Moshier, same conventions as the
    vedic-skills gochar.py) for tithi, nakshatra and sunrise/sunset; the built-in NOAA solar formula always runs
    too, as a second calculator for sunrise/sunset/Rahukaal (and the only one when pyswisseph is missing; then
    tithi and nakshatra are left as placeholders). Rahukaal = the weekday's eighth of the day; Abhijit = the 8th of
    15 day muhurtas (none on Wednesday); Nishita = the 8th of 15 night muhurtas (Shivratri days).
  - gochar.py (if found) cross-checks the tithi at sunrise (it is Delhi-only, so only the moment is compared).
  - Clash: the list's date vs the computed tithi rule (data/channels.json tithi_rules). Temple date wins; the
    clash is logged on the sheet (D53 Q3).
  - --published FILE: a published panchang's times for the same city and day ({"sunrise": "HH:MM", ...});
    the sheet records each difference and pass/fail within 2 minutes (E7 4.2).

Writes <OUT>/<group>/<date>/<ID>/fact-sheet.yaml (beatpack fact-sheet/1, schema_version 1.1) and prints its path.
The sheet is always check.status unchecked, sample true, as_of null unless --as-of: a person checks it.
"""
import argparse
import csv
import datetime as dt
import glob
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import miniyaml  # noqa: E402

SKILL = os.path.dirname(HERE)
DATA = os.path.join(SKILL, "data")
REFS = os.path.join(SKILL, "references")

try:
    import swisseph as swe
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    HAVE_SWE = True
except Exception:  # pragma: no cover - depends on the machine
    swe = None
    HAVE_SWE = False

WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
RAHU_SEGMENT = {"monday": 2, "tuesday": 7, "wednesday": 5, "thursday": 6, "friday": 4, "saturday": 3, "sunday": 8}
TITHI = ["pratipada", "dwitiya", "tritiya", "chaturthi", "panchami", "shashthi", "saptami", "ashtami", "navami",
         "dashami", "ekadashi", "dwadashi", "trayodashi", "chaturdashi"]
NAKSHATRA = ["ashwini", "bharani", "krittika", "rohini", "mrigashira", "ardra", "punarvasu", "pushya", "ashlesha",
             "magha", "purva_phalguni", "uttara_phalguni", "hasta", "chitra", "swati", "vishakha", "anuradha",
             "jyeshtha", "mula", "purva_ashadha", "uttara_ashadha", "shravana", "dhanishtha", "shatabhisha",
             "purva_bhadrapada", "uttara_bhadrapada", "revati"]
# Hindu lunar months, glossary ids, Chaitra first. Amanta month = the Sun's sidereal rashi at the new moon that
# opens it, plus one (Sun in Meena -> Chaitra, Mesha -> Vaishakha, ... Kumbha -> Phalguna).
MASA = ["chaitra", "vaishakha", "jyeshtha", "ashadha", "shravana", "bhadrapada", "ashwin", "kartika",
        "margashirsha", "pausha", "magha", "phalguna"]
SYNODIC = 29.530588
GOCHAR_CANDIDATES = ["~/Claude/vedic-skills/tools/gochar.py", "~/.claude/plugins/**/gochar.py"]


# ------------------------------------------------------------------ data
def load_channels():
    return json.load(open(os.path.join(DATA, "channels.json"), encoding="utf-8"))


def load_anchors():
    return miniyaml.load(open(os.path.join(REFS, "anchor-cities.yaml"), encoding="utf-8").read())


def anchor_city(anchors, group, date):
    """(city id, city dict, season row or None) for the channel on the date (D59-PIL, E7 4.11).
    Rows cover from..to inclusive; pending_official rows are skipped; the shorter row wins an overlap."""
    ch = anchors["channels"].get(group)
    if not ch:
        raise SystemExit(f"anchor-cities.yaml has no channel {group!r}")
    hits = []
    for s in ch.get("seasons") or []:
        lo, hi = s.get("from"), s.get("to", s.get("until"))
        if s.get("status") == "pending_official":
            continue
        if (lo is None or lo <= date) and (hi is None or date <= hi):
            span = (dt.date.fromisoformat(hi or "9999-12-31") - dt.date.fromisoformat(lo or "0001-01-01")).days
            hits.append((span, s))
    if hits:
        s = min(hits, key=lambda t: t[0])[1]
        return s["city"], anchors["cities"][s["city"]], s
    return ch["default"], anchors["cities"][ch["default"]], None


def list_rows(cfg, list_id):
    spec = cfg["lists"][list_id]
    path = os.path.join(DATA, spec["file"])
    rows = []
    if spec["format"] == "mahakal-json":
        for r in json.load(open(path, encoding="utf-8"))["data"]:
            if not r.get("is_active", True) or r.get("deleted_at"):
                continue
            raw = r["festival"]
            rows.append({"date": r["date"][:10], "raw": raw, "name": cfg["name_map"].get(raw, raw),
                         "paksha": r.get("paksha"), "tithi": r.get("tithi")})
    else:
        for r in csv.DictReader(open(path, encoding="utf-8")):
            rows.append({"date": r["date"], "raw": r["festival"], "name": r["festival"], "paksha": r.get("paksha"),
                         "tithi": r.get("tithi"), "weekday": r.get("weekday")})
    return rows


# ------------------------------------------------------------------ time helpers
def ist_to_jd(date, minutes_ist, tz):
    """Julian day (UT) for local clock minutes after midnight of `date`."""
    d = dt.date.fromisoformat(date)
    ut_hours = minutes_ist / 60.0 - tz
    return swe.julday(d.year, d.month, d.day, 0.0) + ut_hours / 24.0


def jd_to_local_minutes(jd, date, tz):
    d = dt.date.fromisoformat(date)
    return (jd - swe.julday(d.year, d.month, d.day, 0.0)) * 1440.0 + tz * 60.0


def hm(minutes):
    m = int(round(minutes))
    return f"{m // 60 % 24:02d}:{m % 60:02d}"


# ------------------------------------------------------------------ calculators
def noaa_solar(date, lat, lon, tz):
    """Apparent sunrise/sunset (zenith 90.833 deg), local minutes. Same formula as beatpack almanac.solar."""
    d = dt.date.fromisoformat(date)
    n = d.timetuple().tm_yday
    gamma = 2 * math.pi / 365 * (n - 1)
    eqt = 229.18 * (0.000075 + 0.001868 * math.cos(gamma) - 0.032077 * math.sin(gamma)
                    - 0.014615 * math.cos(2 * gamma) - 0.040849 * math.sin(2 * gamma))
    decl = (0.006918 - 0.399912 * math.cos(gamma) + 0.070257 * math.sin(gamma) - 0.006758 * math.cos(2 * gamma)
            + 0.000907 * math.sin(2 * gamma) - 0.002697 * math.cos(3 * gamma) + 0.00148 * math.sin(3 * gamma))
    cos_ha = (math.cos(math.radians(90.833)) / (math.cos(math.radians(lat)) * math.cos(decl))
              - math.tan(math.radians(lat)) * math.tan(decl))
    ha = math.degrees(math.acos(max(-1.0, min(1.0, cos_ha))))
    rise = 720 - 4 * (lon + ha) - eqt + tz * 60
    sett = 720 - 4 * (lon - ha) - eqt + tz * 60
    return rise, sett


def swe_sun_event(date, lat, lon, tz, rising):
    jd0 = ist_to_jd(date, 0, tz)
    flag = swe.CALC_RISE if rising else swe.CALC_SET
    res, tret = swe.rise_trans(jd0, swe.SUN, flag, (lon, lat, 0.0), 1013.25, 15.0, swe.FLG_MOSEPH)
    if res != 0:
        raise RuntimeError("rise_trans failed")
    return jd_to_local_minutes(tret[0], date, tz)


def elongation(jd):
    m = swe.calc_ut(jd, swe.MOON, swe.FLG_MOSEPH)[0][0]
    s = swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH)[0][0]
    return (m - s) % 360.0


def moon_sidereal(jd):
    return swe.calc_ut(jd, swe.MOON, swe.FLG_MOSEPH | swe.FLG_SIDEREAL)[0][0] % 360.0


def sun_rashi(jd):
    return int((swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH | swe.FLG_SIDEREAL)[0][0] % 360.0) // 30)


def _new_moon_near(jd):
    """The new moon (Moon-Sun elongation 0) nearest jd, by Newton steps on the elongation (~1 s)."""
    for _ in range(30):
        e = elongation(jd)
        if e > 180:
            e -= 360
        step = e / 12.19
        jd -= step
        if abs(step) < 1e-6:
            break
    return jd


def prev_new_moon(jd):
    nm = _new_moon_near(jd - elongation(jd) / 360.0 * SYNODIC)
    return nm if nm <= jd else _new_moon_near(nm - SYNODIC)


def amanta_masa(jd):
    """(month index 0..11, adhika, jd of the opening new moon, jd of the closing new moon) for the amanta month
    that holds jd. Two new moons with the Sun in the same rashi -> the first month is adhika (no sankranti).
    Kshaya months (two sankrantis in one month; next one 2123) are not handled."""
    nm0 = prev_new_moon(jd)
    nm1 = _new_moon_near(nm0 + SYNODIC)
    r0, r1 = sun_rashi(nm0), sun_rashi(nm1)
    return (r0 + 1) % 12, r0 == r1, nm0, nm1


def masa_fields(jd, paksha):
    """Both month systems at the moment jd (udaya = sunrise). Shukla paksha: same name in both. Krishna paksha:
    purnimanta runs a month ahead (its month ends on purnima), so it takes the next amanta month's name."""
    a_idx, a_adhika, _nm0, nm1 = amanta_masa(jd)
    if a_adhika or paksha != "krishna":
        # An adhika month runs new moon to new moon in both systems (e.g. Adhik Jyeshtha 17 May-15 Jun 2026).
        p_idx, p_adhika = a_idx, a_adhika
    else:
        # Next amanta month's name; if that one is adhika, its nija twin has the same name.
        p_idx, p_adhika = amanta_masa(nm1 + 1.0)[0], False
    return {"amanta": {"name": MASA[a_idx], "adhika": a_adhika},
            "purnimanta": {"name": MASA[p_idx], "adhika": p_adhika},
            "paksha": paksha,
            "editions": {"amanta": ["te"], "purnimanta": ["en", "hi", "hr"]}}


def tithi_index(jd):
    """1..30 (1-15 shukla, 16-30 krishna; 15 purnima, 30 amavasya)."""
    return int(elongation(jd) // 12) + 1


def tithi_name(idx):
    if idx == 15:
        return "purnima", "shukla"
    if idx == 30:
        return "amavasya", "krishna"
    return TITHI[(idx - 1) % 15], ("shukla" if idx <= 15 else "krishna")


def _crossing(f, jd_from, step=1 / 24.0, limit=3.0):
    """First jd after jd_from where the integer f(jd) changes; bisect to ~1 s."""
    v0 = f(jd_from)
    lo, hi = jd_from, jd_from + step
    while f(hi) == v0:
        lo, hi = hi, hi + step
        if hi - jd_from > limit:
            return None
    for _ in range(40):
        mid = (lo + hi) / 2
        if f(mid) == v0:
            lo = mid
        else:
            hi = mid
    return hi


def compute_swe(date, lat, lon, tz):
    rise = swe_sun_event(date, lat, lon, tz, True)
    sett = swe_sun_event(date, lat, lon, tz, False)
    next_day = (dt.date.fromisoformat(date) + dt.timedelta(days=1)).isoformat()
    next_rise = swe_sun_event(next_day, lat, lon, tz, True) + 1440
    jd_rise = ist_to_jd(date, rise, tz)
    jd_next_rise = ist_to_jd(date, next_rise, tz)

    t_idx = tithi_index(jd_rise)
    t_end = _crossing(tithi_index, jd_rise)
    n_idx = int(moon_sidereal(jd_rise) // (360 / 27))
    n_end = _crossing(lambda j: int(moon_sidereal(j) // (360 / 27)), jd_rise)

    def end_field(jd_end):
        if jd_end is None or jd_end > jd_next_rise:
            return None, None
        mins = jd_to_local_minutes(jd_end, date, tz)
        return hm(mins), ("+1" if mins >= 1440 else None)

    tname, paksha = tithi_name(t_idx)
    te, te_day = end_field(t_end)
    ne, ne_day = end_field(n_end)
    tithi = {"name": tname, "end": te}
    if te_day:
        tithi["end_day"] = te_day
    nak = {"name": NAKSHATRA[n_idx], "end": ne}
    if ne_day:
        nak["end_day"] = ne_day
    # tithi at a few moments, for the clash check
    night = next_rise - sett
    jd_set = ist_to_jd(date, sett, tz)
    moments = {"sunrise": jd_rise, "sunset": jd_set, "nishita": ist_to_jd(date, sett + night / 2, tz)}
    at = {k: tithi_index(v) for k, v in moments.items()}
    windows = {"daytime": tithis_between(jd_rise, jd_set),
               # Pradosh kaal: sunset to sunset + 6 ghatikas (144 min)
               "pradosh": tithis_between(jd_set, ist_to_jd(date, sett + 144, tz))}
    day_tithis = windows["daytime"]
    return {"sunrise": rise, "sunset": sett, "next_sunrise": next_rise, "tithi": tithi, "paksha": paksha,
            "tithi_index": t_idx, "nakshatra": nak, "masa": masa_fields(jd_rise, paksha), "tithi_at": at, "windows": windows, "day_tithis": day_tithis,
            "jd_rise": jd_rise}


def tithis_between(jd_a, jd_b):
    """Every tithi (1..30) that holds at some moment in [jd_a, jd_b]."""
    out = [tithi_index(jd_a)]
    j = jd_a
    while True:
        j = _crossing(tithi_index, j)
        if j is None or j > jd_b:
            return out
        out.append(tithi_index(j + 1e-6))


def segments(rise, sett, n):
    seg = (sett - rise) / n
    return [(rise + i * seg, rise + (i + 1) * seg) for i in range(n)]


# ------------------------------------------------------------------ gochar.py cross-check
def find_gochar():
    for pat in GOCHAR_CANDIDATES:
        for p in glob.glob(os.path.expanduser(pat), recursive=True):
            if os.path.isfile(p):
                return p
    return None


def gochar_tithi(path, date, time_hm):
    try:
        out = subprocess.run([sys.executable, path, "tithi", "--date", date, "--time", time_hm, "--json"],
                             capture_output=True, text=True, timeout=30)
        if out.returncode != 0:
            return None, (out.stderr.strip().splitlines() or ["error"])[-1][:160]
        return json.loads(out.stdout), None
    except Exception as e:  # pragma: no cover
        return None, str(e)[:160]


# ------------------------------------------------------------------ observance + clash
def day_observance(cfg, group, date):
    """(observance dict or None, signal rows [(list id, row)])."""
    chosen, signals = None, []
    for lid in cfg["groups"][group]["lists"]:
        spec = cfg["lists"][lid]
        hits = [r for r in list_rows(cfg, lid) if r["date"] == date]
        for r in hits:
            if spec.get("signal_only"):
                signals.append((lid, r))
            elif chosen is None:
                name = r["name"]
                chosen = {"date": date, "name": name, "raw": r["raw"], "deity": cfg["deity_map"].get(name),
                          "list": lid, "owner": spec["owner"], "owner_short": spec["owner"], "link": spec["link"],
                          "list_paksha": r.get("paksha"), "list_tithi": r.get("tithi")}
            else:
                signals.append((lid, r))   # a second list naming the day: logged, not printed
    return chosen, signals


def rule_holds(rule, comp):
    tithis = set(rule["tithi"])
    if rule["at"] in comp["windows"]:
        return bool(tithis & set(comp["windows"][rule["at"]]))
    return comp["tithi_at"][rule["at"]] in tithis


def clash_check(cfg, obs, date, city, comp_for):
    """Compare the list's date with the computed tithi rule; look one day either side for the computed date."""
    if not obs or not HAVE_SWE:
        return []
    rule = cfg["tithi_rules"].get(obs["name"])
    if not rule:
        return []
    if rule_holds(rule, comp_for(date)):
        return []
    d = dt.date.fromisoformat(date)
    alt = None
    for off in (-1, 1):
        other = (d + dt.timedelta(days=off)).isoformat()
        if rule_holds(rule, comp_for(other)):
            alt = other
            break
    return [{"list": obs["list"], "list_date": date, "computed_date": alt, "name": obs["name"],
             "computed_city": city,
             "rule": f"tithi {rule['tithi']} at {rule['at']} not met on the list date; temple date printed (D53 Q3, udaya tithi)"}]


# ------------------------------------------------------------------ build
def build(group, date, published=None, as_of=None):
    cfg = load_channels()
    anchors = load_anchors()
    if group not in cfg["groups"]:
        raise SystemExit(f"unknown group {group!r}; one of {sorted(cfg['groups'])}")
    g = cfg["groups"][group]
    city_id, city, season = anchor_city(anchors, group, date)
    lat, lon, tz = city["lat"], city["lon"], city.get("tz", 5.5)
    weekday = WEEKDAYS[dt.date.fromisoformat(date).weekday()]

    fields, computed_by, notes, holes = {}, {}, [], []
    n_rise, n_set = noaa_solar(date, lat, lon, tz)
    cache = {}

    def comp_for(d):
        if d not in cache:
            cache[d] = compute_swe(d, lat, lon, tz)
        return cache[d]

    if HAVE_SWE:
        c = comp_for(date)
        rise, sett = c["sunrise"], c["sunset"]
        fields["tithi"] = c["tithi"]
        fields["paksha"] = c["paksha"]
        fields["masa"] = c["masa"]
        fields["nakshatra"] = c["nakshatra"]
        for k in ("tithi", "paksha", "masa", "nakshatra", "sunrise", "sunset"):
            computed_by[k] = "swisseph"
        solar_diff = {"sunrise": round(rise - n_rise, 1), "sunset": round(sett - n_set, 1)}
    else:
        rise, sett = n_rise, n_set
        fields["tithi"] = {"name": None, "end": None}
        fields["nakshatra"] = {"name": None, "end": None}
        fields["masa"] = {"amanta": {"name": None, "adhika": None}, "purnimanta": {"name": None, "adhika": None},
                          "paksha": None, "editions": {"amanta": ["te"], "purnimanta": ["en", "hi", "hr"]}}
        computed_by.update({"sunrise": "solar", "sunset": "solar"})
        holes += ["almanac.fields.tithi", "almanac.fields.nakshatra", "almanac.fields.masa"]
        notes.append("pyswisseph not installed: tithi, nakshatra and masa left as placeholders (pip install pyswisseph).")
        solar_diff = None
        c = None
    fields["sunrise"], fields["sunset"] = hm(rise), hm(sett)

    eighths = segments(rise, sett, 8)
    rs, re_ = eighths[RAHU_SEGMENT[weekday] - 1]
    fields["rahukaal"] = {"start": hm(rs), "end": hm(re_)}
    computed_by["rahukaal"] = computed_by["sunrise"]

    obs, signals = day_observance(cfg, group, date)
    if obs and obs["name"] in ("mahashivratri", "masik_shivratri", "pradosh_vrat_masik_shivratri") and c:
        night = (c["next_sunrise"] - sett) / 15
        ns, ne = sett + 7 * night, sett + 8 * night
        fields["muhurat"] = {"name": "nishita", "start": hm(ns), "end": hm(ne)}
    elif weekday != "wednesday":
        a_s, a_e = segments(rise, sett, 15)[7]
        fields["muhurat"] = {"name": "abhijit", "start": hm(a_s), "end": hm(a_e)}
    else:
        fields["muhurat"] = None
        notes.append("Wednesday: no Abhijit muhurat (as published panchangs print it).")
    computed_by["muhurat"] = computed_by["sunrise"]

    # gochar.py cross-check of the tithi at sunrise (location-free moment)
    gochar = find_gochar()
    gcheck = {"tool": gochar, "result": "not-run"}
    if gochar and HAVE_SWE:
        gj, err = gochar_tithi(gochar, date, hm(rise + 1))
        if gj:
            gname = json.dumps(gj, ensure_ascii=False).lower()
            gcheck["result"] = "pass" if fields["tithi"]["name"].replace("_", "") in gname.replace("_", "") else "check"
            gcheck["gochar_says"] = gj.get("tithi") if isinstance(gj, dict) else str(gj)[:120]
        else:
            gcheck["result"] = "not-run"
            gcheck["why"] = err
    elif gochar:
        gcheck["why"] = "pyswisseph missing, gochar.py cannot run either"

    clashes = clash_check(cfg, obs, date, city_id, comp_for)
    for lid, r in signals:
        entry = {"list": lid, "list_date": date, "name": r["name"], "signal_only": True,
                 "rule": "signal list or second list: logged, never printed (D53 Q4)"}
        if obs and r["name"] != obs["name"]:
            entry["printed_instead"] = obs["name"]
        clashes.append(entry)

    # published cross-check (E7 4.2: within 2 minutes)
    cross = {"source": "PLACEHOLDER: one published panchang for the same city and day",
             "url": (f"https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id={city['drik_geoname_id']}"
                     f"&date={date[8:10]}/{date[5:7]}/{date[:4]}") if city.get("drik_geoname_id") else None,
             "within_minutes": 2, "result": "not-run", "diffs": {}}
    if published:
        pub = json.load(open(published, encoding="utf-8"))
        cross["source"] = pub.get("_source", cross["source"])
        cross["url"] = pub.get("_url", cross["url"])
        worst = 0

        def mins(s):
            h, m = s.split(":")
            return int(h) * 60 + int(m)
        for key, val in pub.items():
            if key.startswith("_"):
                continue
            mine = fields.get(key)
            pairs = []
            if isinstance(val, str) and isinstance(mine, str):
                pairs = [(key, val, mine)]
            elif isinstance(val, dict) and isinstance(mine, dict):
                for sub in ("start", "end"):
                    if val.get(sub) and mine.get(sub):
                        pairs.append((f"{key}.{sub}", val[sub], mine[sub]))
                if val.get("name") and mine.get("name") and val["name"] != mine["name"]:
                    cross["diffs"][f"{key}.name"] = f"published {val['name']} vs computed {mine['name']}"
                    worst = 999
            for k, pv, mv in pairs:
                diff = (mins(mv) - mins(pv) + 720) % 1440 - 720
                cross["diffs"][k] = diff
                worst = max(worst, abs(diff))
        cross["result"] = "pass" if worst <= cross["within_minutes"] else "fail"
    else:
        holes.append("almanac.cross_check")

    if season and season.get("status") != "confirmed":
        holes.append("almanac.season.status")
        notes.append(f"Anchor city {city_id} from season row {season.get('id')} ({season.get('status')}"
                     f"{', ' + season['estimate'] if season.get('estimate') else ''}): the desk confirms the "
                     "switch 14 days ahead against the event's owner (E7 4.11).")
    code = g["code"]
    sid = f"{code}-{date[:4]}-P1-{date[5:7]}{date[8:10]}"
    sources = []
    if obs:
        spec = cfg["lists"][obs["list"]]
        sources.append({"id": "observance", "owner": obs["owner"], "tier": spec["tier"], "url": spec["link"],
                        "document": spec["document"], "evidence": "read-at-source", "read_on": None})
        holes.append("sources.observance.read_on")
    sources.append({"id": "computed", "owner": city["glossary_id"], "tier": 1, "url": None,
                    "document": (f"computed for {city_id} {lat}N {lon}E, IST, by pilgrim-research panchang_day.py "
                                 f"({'Swiss Ephemeris, Lahiri' if HAVE_SWE else 'NOAA solar only'})"),
                    "evidence": "computed", "read_on": None})
    almanac = {
        "date": date, "group": group, "place": city_id, "place_glossary": city["glossary_id"],
        "season": ({k: season.get(k) for k in ("id", "event", "mark", "status", "estimate", "source") if season.get(k)}
                   if season else None),
        "observance": ({k: obs[k] for k in ("date", "name", "raw", "deity", "list", "owner", "owner_short", "link")}
                       if obs else None),
        "weekday_line": {"weekday": weekday,
                         "deity": (g.get("weekday_deity_override") or {}).get(weekday, cfg["weekday_deity"][weekday])},
        "fields": fields,
        "computed_by": computed_by,
        "second_calculator": {"solar_minus_swisseph_minutes": ({k: -v for k, v in solar_diff.items()}
                                                               if solar_diff else None),
                              "gochar": gcheck},
        "cross_check": cross,
        "clashes": [x for x in clashes],
    }
    if obs and obs["name"] == obs["raw"] and not obs["name"].isascii():
        notes.append(f"Glossary: no id for {obs['raw']!r}; add it to data/channels.json name_map and the topic glossary.")
    sheet = {
        "schema": "fact-sheet/1", "schema_version": "1.1", "id": sid, "topic": "pilgrim",
        "network": "pilgrim-whatsapp", "group": group, "entities": [city["glossary_id"]], "kind": "panchang",
        "format": "panchang", "slot": "morning", "greeting_id": g.get("greeting_id"),
        "brief": {"action": "calendar day"},
        "facts": [{"id": "day", "type": "date", "value": date}],
        "sources": sources,
        "attribution": {"owners": [obs["owner"]] if obs else []},
        "as_of": as_of,
        "check": {"status": "unchecked", "checked_by_role": None, "checked_at": None,
                  "note": "A person opens the temple list and one published panchang (±2 min) before the fact gate."},
        "origin": "template", "sample": True,
        "notes": " ".join(notes) or None,
        "almanac": almanac,
    }
    if g.get("home_link"):
        sheet["link"] = {"url": g["home_link"]["url"], "kind": "home-page",
                         "registry_id": g["home_link"].get("registry_id")}
    return sheet, holes


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--group", required=True)
    ap.add_argument("--date", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--published", help="JSON of a published panchang's times for the same city and day")
    ap.add_argument("--as-of", help="ISO datetime +05:30 when a person read the sources")
    ap.add_argument("--print", action="store_true", help="print the sheet as JSON too")
    a = ap.parse_args()
    dt.date.fromisoformat(a.date)
    sheet, holes = build(a.group, a.date, a.published, a.as_of)
    folder = os.path.join(a.out, a.group, a.date, sheet["id"])
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "fact-sheet.yaml")
    header = ("# P1 Daily Panchang, built by pilgrim-research scripts/panchang_day.py. SAMPLE - NOT FOR PUBLICATION\n"
              "# until a person checks the temple list and one published panchang (references/fact-sheet.md 5).\n")
    open(path, "w", encoding="utf-8").write(header + miniyaml.dump(sheet))
    json.dump({"sheet": sheet["id"], "holes": holes}, open(os.path.join(folder, "holes.json"), "w"), indent=1)
    if a.print:
        print(json.dumps(sheet, ensure_ascii=False, indent=1))
    print(path)


if __name__ == "__main__":
    main()
