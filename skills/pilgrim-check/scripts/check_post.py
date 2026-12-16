#!/usr/bin/env python3
"""pilgrim-check: the gate before a person publishes a pilgrim post.

  python3 check_post.py <bundle-dir-or-bundle.json> [more bundles] [--out DIR] [--repo PILGRIM_NEWS_ROOT] [--quiet]

Reads one post bundle (references/post-bundle.md): the fact sheet plus the card, caption and voice script of each
edition (EN, HI, HR, TE). Checks caps, source line, dates against the tier-1 fact sheet, never-link domains,
reaction block, channel mark, SAMPLE mark and native-reader approval. Writes into <bundle>/check/ (or --out):

  report.md, report.json          every check per edition, verdict READY / HOLD / FAIL
  native-reader-hindi.md          the Hindi reader's checklist (HI and HR in one pass, D12f), when HI/HR are in it
  native-reader-telugu.md         the Telugu reader's checklist, when TE is in it
  paste-and-post.md               what a person pastes, edition by edition, in posting order

Exit 0 when no edition FAILs (READY or HOLD), 1 when any FAILs, 2 on a bad bundle. It never posts anything.
Standard library only (Python 3.9+); YAML through the vendored miniyaml.py.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import miniyaml  # noqa: E402
import pilgrim_rules as R  # noqa: E402

ORDER = {"PASS": 0, "WARN": 1, "HOLD": 2, "FAIL": 3}
EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿↩↪↔-↙]")
PLACEHOLDER_RE = re.compile(r"(?<!\[)\[(?!\[)(?!QR\])([^\[\]\n]{1,40})\](?!\])")
URL_RE = re.compile(r"https?://[^\s)>\]]+")


class BundleError(Exception):
    pass


# ---------------------------------------------------------------- loading

def load_any(path):
    text = open(path, encoding="utf-8").read()
    if path.endswith(".json"):
        return json.loads(text)
    return miniyaml.load(text)


def load_bundle(arg):
    if os.path.isdir(arg):
        for name in ("bundle.json", "bundle.yaml", "bundle.yml"):
            if os.path.exists(os.path.join(arg, name)):
                path = os.path.join(arg, name)
                break
        else:
            raise BundleError(f"{arg}: no bundle.json or bundle.yaml")
    else:
        path = arg
    b = load_any(path)
    if isinstance(b, dict) and isinstance(b.get("posts"), list):
        return from_compose_out(b, path)
    return [normalize(b, path)]


def from_compose_out(src, path):
    """pilgrim-compose's output folder (its references/bundle.md): bundle.json with posts[], paste/<id>.caption.txt,
    paste/<id>.voice.txt, cards/content.json, cards/out/<id>.png. -> one check bundle per (format, group)."""
    odir = os.path.dirname(os.path.abspath(path))
    slides = {}
    cj = os.path.join(odir, "cards", "content.json")
    shared = {}
    if os.path.exists(cj):
        content = load_any(cj)
        shared = content.get("shared") or {}
        for i, sl in enumerate(content.get("slides") or []):
            sid = sl.get("id") or (src["posts"][i]["id"] if i < len(src["posts"]) else str(i))
            slides[sid] = sl
    groups = {}
    for post in src["posts"]:
        fmt = R.FORMAT_ALIASES.get(post.get("format"), post.get("format"))
        key = (fmt, post.get("group"), post.get("fact_sheet"))
        g = groups.setdefault(key, {"schema": "pilgrim-post-bundle/1", "format": fmt, "channel": post.get("group"),
                                    "status": "sample" if src.get("sample", True) else src.get("status", "draft"),
                                    "approval": src.get("approval"), "editions": {}, "known_gaps": src.get("known_gaps") or []})
        def find(ref):
            # paths in a compose bundle are relative to its bundle.json, i.e. the out/ folder's parent
            if isinstance(ref, str) and not os.path.isabs(ref):
                for base in (odir, os.path.dirname(odir)):
                    if os.path.exists(os.path.join(base, ref)):
                        return os.path.join(base, ref)
            return ref
        g["fact_sheet"] = find(post.get("fact_sheet"))
        if post.get("correction_of_sheet"):
            g["correction_of_sheet"] = find(post["correction_of_sheet"])
        pid, code = post["id"], post.get("edition", "").lower()

        def txt(name):
            p_ = os.path.join(odir, "paste", name)
            return open(p_, encoding="utf-8").read() if os.path.exists(p_) else None
        card = dict(slides.get(pid) or post.get("card") or {})
        if shared.get("watermark") and "watermark" not in card:
            card["watermark"] = shared["watermark"]
        png = os.path.join(odir, "cards", "out", pid + ".png")
        g["editions"][code] = {"card": card, "caption": txt(pid + ".caption.txt") or "",
                               "voice": txt(pid + ".voice.txt") or (post.get("voice") or ""),
                               "card_image": png if os.path.exists(png) else None,
                               "native_reader": post.get("native_reader"), "compose_id": pid}
    out = []
    for (fmt, grp, _), g in groups.items():
        g["id"] = f"{fmt}-{grp}"
        nb = normalize(g, path)
        nb["_checkdir"] = os.path.join(odir, "check", f"{fmt.lower()}-{grp}")
        out.append(nb)
    return out


def normalize(b, path):
    if not isinstance(b, dict) or b.get("schema") != "pilgrim-post-bundle/1":
        raise BundleError(f"{path}: schema must be pilgrim-post-bundle/1 (or a pilgrim-compose output bundle.json)")
    bdir = os.path.dirname(os.path.abspath(path))
    b["_dir"], b["_path"] = bdir, path

    def sheet(ref):
        if ref is None:
            return None
        if isinstance(ref, dict):
            return ref
        p = ref if os.path.isabs(ref) else os.path.join(bdir, ref)
        if not os.path.exists(p):
            raise BundleError(f"fact sheet not found: {p}")
        return load_any(p)

    b["_fs"] = sheet(b.get("fact_sheet"))
    if not b["_fs"]:
        raise BundleError(f"{path}: fact_sheet is required (the post must rest on a fact sheet)")
    b["_fs_orig"] = sheet(b.get("correction_of_sheet"))
    fmt = b.get("format") or R.FORMAT_ALIASES.get(b["_fs"].get("format") or "", None)
    fmt = R.FORMAT_ALIASES.get(fmt, fmt)
    if fmt not in R.FORMATS:
        raise BundleError(f"{path}: format must be one of {', '.join(R.FORMATS)} (got {fmt!r})")
    b["_format"] = fmt
    ch = b.get("channel") or R.GROUPS.get(b["_fs"].get("group"))
    if isinstance(ch, str):
        ch = int(ch) if ch.isdigit() else R.GROUPS.get(ch, ch)
    if ch not in R.CHANNEL_NAMES:
        raise BundleError(f"{path}: channel must be 1-5 or a group id ({', '.join(R.GROUPS)})")
    b["_channel"] = ch
    st = b.get("status") or ("sample" if b["_fs"].get("sample", True) else "draft")
    if st not in ("sample", "draft", "approved"):
        raise BundleError(f"{path}: status must be sample, draft or approved")
    b["_status"] = st
    eds = b.get("editions") or {}
    if not eds or any(k not in R.LANGS for k in eds):
        raise BundleError(f"{path}: editions must be a map with keys among {R.LANGS}")
    for code, ed in eds.items():
        if ed.get("card_data") and not ed.get("card"):
            ed["card"] = load_any(resolve(b, ed["card_data"]))
    return b


def resolve(b, rel):
    if not rel:
        return None
    if os.path.isabs(rel):
        return rel
    p = os.path.join(b["_dir"], rel)
    if os.path.exists(p) or not b.get("_repo"):
        return p
    q = os.path.join(b["_repo"], rel)
    return q if os.path.exists(q) else p


# ---------------------------------------------------------------- card text

def strip_markup(s):
    return re.sub(r"\[\[|\]\]|\(\(|\)\)", "", s or "")


def card_lines(fmt, ed):
    """-> (channel_mark or None, [counted card lines], {'greeting','headline','fact','source','share'} when known)."""
    card = ed.get("card")
    mark = ed.get("channel_mark")
    parts = {}
    if isinstance(card, dict):
        if card.get("channel") and card.get("channel_mark", True) is not False:
            mark = card["channel"]
        if fmt == "P1" and card.get("table"):
            rows = [f"{l}: {v}" for l, v in card["table"]]
            lines = [card.get("greeting", ""), card.get("headline", ""), card.get("occasion", "")] + rows + \
                    [card.get("source", ""), card.get("share", "")]
        else:
            lines = [card.get(k, "") for k in ("greeting", "headline", "fact", "source", "share")]
        parts = {k: strip_markup(card.get(k, "")) for k in ("greeting", "headline", "fact", "source", "share")}
        parts["occasion"] = strip_markup(card.get("occasion", ""))
    else:
        text = card if isinstance(card, str) else ed.get("card_text", "")
        lines = [ln for ln in text.split("\n") if ln.strip()]
        lines = [re.sub(r"\s*\[QR\]\s*$", "", ln).rstrip() for ln in lines]
        if lines and mark is None and lines[0].strip() in R.CHANNEL_NAMES_FLAT:
            mark = lines.pop(0).strip()
        elif lines and mark and lines[0].strip() == mark.strip():
            lines.pop(0)
        if len(lines) >= 5:
            parts = {"greeting": lines[0], "headline": lines[1], "fact": lines[2], "source": lines[-2],
                     "share": lines[-1]}
            if fmt == "P1":
                parts["occasion"] = lines[2]
    lines = [strip_markup(ln) for ln in lines if ln is not None and ln.strip()]
    return mark, lines, parts


def count_words(lines):
    return [len([t for t in ln.split() if t not in R.SEP_TOKENS]) for ln in lines]


def count_codepoints(lines):
    return sum(len("".join(t for t in ln.split() if t not in R.SEP_TOKENS)) for ln in lines)


# ---------------------------------------------------------------- dates

def _alt(words):
    return "|".join(re.escape(w) for w in sorted(words, key=len, reverse=True))


MONTH_OF = {w.lower(): m for m, ws in R.MONTHS.items() for w in ws}
MONTH_ALT = _alt([w for ws in R.MONTHS.values() for w in ws])
END = r"(?![A-Za-zऀ-ॿఀ-౿])"      # no letter (any of our scripts) right after
DAYLIST = r"\d{1,2}(?!\d)(?:\s*(?:,|&|–|-|and|और|aur|మరియు)\s*\d{1,2}(?!\d))*"
DAY_FIRST = re.compile(r"(?<![\d:.\[])(" + DAYLIST + r")\s+(" + MONTH_ALT + r")" + END + r"(?:,?\s+(\d{4}))?")
MONTH_FIRST = re.compile(r"(?<![A-Za-zऀ-ॿఀ-౿])(" + MONTH_ALT + r")\s+(" + DAYLIST +
                         r")(?:,\s*(\d{4}))?(?!\d|:\d)")
WEEKDAY_OF = {w.lower(): d for d, ws in R.WEEKDAYS.items() for w in ws}
WEEKDAY_RE = re.compile(r"(?<![A-Za-z\u0900-\u097F\u0C00-\u0C7F])(" + _alt([w for ws in R.WEEKDAYS.values() for w in ws]) + r")" + END)


def extract_dates(line):
    """-> [(day, month, year or None)] for every date written in one line, any of the four scripts."""
    out = []
    for rx, di, mi, yi in ((DAY_FIRST, 1, 2, 3), (MONTH_FIRST, 2, 1, 3)):
        for m in rx.finditer(line):
            mo = MONTH_OF.get(m.group(mi).lower())    # the alternation is case-sensitive: "may" never matches
            if not mo:
                continue
            days = [int(x) for x in re.findall(r"\d{1,2}", m.group(di))]
            yr = int(m.group(yi)) if m.group(yi) else None
            for i, d in enumerate(days):
                if 1 <= d <= 31:
                    out.append((d, mo, yr if i == len(days) - 1 else None))
    return out


def iso_dates(value):
    out = []
    for m in re.finditer(r"(\d{4})-(\d{2})-(\d{2})", str(value or "")):
        try:
            out.append(dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3))))
        except ValueError:
            pass
    return out


def fact_sheet_dates(fs, fmt, orig=None):
    """-> {date: (kind, source dict or None)}. kind: fact, as_of, valid_until, wrong, right, source_date, calendar."""
    srcs = {s.get("id"): s for s in (fs.get("sources") or [])}
    known = {}

    def add(d, kind, src=None):
        if d not in known or (known[d][0] != "fact" and kind == "fact"):
            known[d] = (kind, src)

    for sheet, tag in ((fs, ""), (orig, "orig")):
        if not sheet:
            continue
        ss = {s.get("id"): s for s in (sheet.get("sources") or [])}
        for f in sheet.get("facts") or []:
            if f.get("type") in ("date", "date-range", "datetime"):
                for d in iso_dates(f.get("value")) + iso_dates(f.get("value_to")):
                    src = ss.get(f.get("source"))
                    add(d, "fact" if src or sheet.get("kind") != "panchang" else "calendar", src)
        if sheet is fs:
            for d in iso_dates(sheet.get("as_of")):
                add(d, "as_of")
            for d in iso_dates(sheet.get("valid_until")):
                add(d, "valid_until")
        for s in sheet.get("sources") or []:
            for d in parse_text_dates(s.get("document")):
                add(d, "source_date", s)
        for d in iso_dates((sheet.get("attribution") or {}).get("via_date")):
            add(d, "source_date")
    for d in iso_dates(fs.get("right")):
        add(d, "right", srcs.get("s1"))
    for d in iso_dates(fs.get("wrong")):
        known[d] = ("wrong", None)
    alm = fs.get("almanac") or {}
    for d in iso_dates(alm.get("date")):
        add(d, "calendar", (srcs.get("observance") or srcs.get("computed")))
        add(d + dt.timedelta(days=1), "calendar-night")      # "night of 6-7 Mar" (E7 7.1)
    return known


def parse_text_dates(text):
    out = []
    for d, m, y in extract_dates(str(text or "")):
        if y:
            try:
                out.append(dt.date(y, m, d))
            except ValueError:
                pass
    return out


# ---------------------------------------------------------------- domains

def domains_in(text):
    found = set()
    for u in URL_RE.findall(text or ""):
        host = re.sub(r"^https?://", "", u).split("/")[0].lower()
        path = re.sub(r"^https?://[^/]+", "", u)
        found.add(host)
        if path.strip("/"):
            found.add(host + "/" + path.strip("/").split("/")[0])
    for m in R.DOMAIN_RE.finditer((text or "")):
        found.add(m.group(1).lower())
    return {re.sub(r"^www\.", "", d) for d in found}


def match_domain(d, table):
    for bad, why in table.items():
        if "/" in bad:
            if d.lower().startswith(bad.lower()):
                return bad, why
            continue
        host = d.split("/")[0]
        if host == bad or host.endswith("." + bad):
            return bad, why
    return None


# ---------------------------------------------------------------- the checks

class Edition:
    def __init__(self, code):
        self.code = code
        self.results = []

    def add(self, check, level, msg):
        self.results.append({"check": check, "level": level, "msg": msg})

    @property
    def verdict(self):
        worst = max((ORDER[r["level"]] for r in self.results), default=0)
        return {0: "READY", 1: "READY", 2: "HOLD", 3: "FAIL"}[worst]


def check_edition(b, code, banned, warnlist):
    fmt, fs, ch = b["_format"], b["_fs"], b["_channel"]
    ed = b["editions"][code]
    E = Edition(code)
    mark, lines, parts = card_lines(fmt, ed)
    caption = (ed.get("caption") or "").replace("\r\n", "\n")
    voice = ed.get("voice") or ""
    capline = caption.split("\n")

    # --- caps (card) ---
    caps = R.CARD_CAPS["P1" if fmt == "P1" else "std"][code]
    wc = count_words(lines)
    words, cps = sum(wc), count_codepoints(lines)
    lvl = "FAIL" if words > caps[0] else "PASS"
    E.add("caps", lvl, f"card {words}/{caps[0]} words ({' · '.join(map(str, wc))})")
    E.add("caps", "FAIL" if cps > caps[1] else "PASS", f"card {cps}/{caps[1]} code points, no spaces")
    src_line = parts.get("source") or next((ln for ln in lines if any(lb in ln for lb in R.SOURCE_LABELS[code])), "")
    if src_line:
        n = len(src_line)
        E.add("caps", "WARN" if n > caps[2] else "PASS",
              f"card source line {n}/{caps[2]} characters" + (" (may wrap, never trimmed: E5/E6)" if n > caps[2] else ""))
    if fmt == "P1":
        if len(lines) > R.P1_MAX_LINES:
            E.add("caps", "FAIL", f"P1 card has {len(lines)} text lines (max {R.P1_MAX_LINES}, E7 4.7)")
        rows = [ln for ln in lines[3:-2]]
        if len(rows) > R.P1_MAX_ROWS:
            E.add("caps", "FAIL", f"P1 table has {len(rows)} rows (max {R.P1_MAX_ROWS})")
        for r_ in rows:
            n = count_words([r_])[0]
            if n > R.P1_ROW_WORDS:
                E.add("caps", "WARN", f"P1 row over {R.P1_ROW_WORDS} words ({n}): {r_}")
    if fmt == "F3" and parts.get("fact"):
        for item in parts["fact"].split("·"):
            if ":" in item:
                val = item.split(":", 1)[1]
                n = len([t for t in val.split()])
                if n > R.F3_ITEM_WORDS:
                    E.add("caps", "FAIL", f"F3 item value over {R.F3_ITEM_WORDS} words: {item.strip()}")

    # --- no "today" on the card (E7 4.4, E6) ---
    low = "\n".join(lines).lower()
    hit = [w for w in R.TODAY_WORDS[code] if re.search(r"(?<![\wऀ-ॿఀ-౿])" + re.escape(w.lower()), low)]
    E.add("no-today", "FAIL" if hit else "PASS", "card says " + ", ".join(hit) if hit else "no today/आज on the card")

    # --- caption parts and caps ---
    p_idx = next((i for i, ln in enumerate(capline) if "👇" in ln), None)
    body_lines = capline if p_idx is None else capline[:p_idx]
    while body_lines and not body_lines[-1].strip():
        body_lines = body_lines[:-1]
    body = "\n".join(body_lines)
    block = "" if p_idx is None else "\n".join(capline[p_idx:]).rstrip("\n")
    if not caption.strip():
        E.add("caption", "FAIL", "no caption")
    elif fmt in R.REACTION_FORMATS:
        for name, val, cap in (("caption body", len(body), R.P1N1_BODY[code]),
                               ("reaction block", len(block), R.P1N1_BLOCK[code]),
                               ("whole caption", len(caption.rstrip("\n")), R.P1N1_WHOLE[code])):
            E.add("caps", "FAIL" if val > cap else "PASS", f"{name} {val}/{cap} characters as typed")
    else:
        cap = R.CAPTION_CAPS[fmt][code]
        n = len(caption.rstrip("\n"))
        E.add("caps", "FAIL" if n > cap else "PASS", f"caption {n}/{cap} characters as typed")
    if caption.strip():
        l1 = capline[0]
        bold = re.search(r"\*[^*]+\*", l1)
        E.add("caption", "PASS" if bold else "FAIL", "line 1 bold" if bold else "caption line 1 must be bold (*...*): W5")
        core = re.sub(r"^\W*\s*", "", l1).replace("*", "")
        if len(core) > R.LINE1_TARGET[code] + 8:
            E.add("caption", "WARN", f"line 1 is {len(core)} characters (target about {R.LINE1_TARGET[code]}); "
                                     "place and date must lead if it wraps")
        if not extract_dates(l1):
            E.add("caption", "WARN", "line 1 carries no date (W5/W6: place + date + key fact)")

    # --- source line (card and caption) ---
    labels = R.SOURCE_LABELS[code]
    has_card_src = any(any(lb in ln for lb in labels) for ln in lines)
    E.add("source-line", "PASS" if has_card_src else "FAIL",
          "card source line present" if has_card_src else f"card has no source line ({' / '.join(labels)})")
    cap_src = [ln for ln in body_lines if ln.startswith(">") and any(lb in ln for lb in labels)]
    E.add("source-line", "PASS" if cap_src else "FAIL",
          "caption source line present ('> ...', E6 R2)" if cap_src else "caption has no '> ' source line (E6 R2)")
    srcs = fs.get("sources") or []
    press = [s for s in srcs if s.get("evidence") == "press-reporting-official"]
    if press:
        mk = R.PRESS_MARKERS[code]
        ok_card = any(m in src_line for m in mk)
        ok_cap = any(any(m in ln for m in mk) for ln in cap_src)
        E.add("source-line", "PASS" if ok_card and ok_cap else "FAIL",
              "press marker on card and caption (date rests on press reporting an official)" if ok_card and ok_cap
              else f"date rests on press: '{mk[0]}' must be on the card source line and the caption source line (E4 8.3)")
    if any(s.get("evidence") in ("press-only", "signal-only") for s in srcs):
        E.add("source-line", "HOLD", "a source is press-only or signal-only: draft at most until tier 1 confirms (E7 5.4)")
    link = (fs.get("link") or {}).get("url")
    link_lines = [ln for ln in body_lines if any(ln.startswith(lb) for lb in R.LINK_LABELS[code])]
    alm = fs.get("almanac") or {}
    no_hook = fmt == "P1" and not alm.get("observance")   # weekday-line day: no temple-list hook (E7 4.5, 4.10)
    if link and no_hook and not link_lines:
        E.add("link", "PASS", "P1 weekday-line day, no hook: no link line (E7 4.10)")
    elif link:
        if not link_lines:
            E.add("link", "FAIL", f"no link line ({R.LINK_LABELS[code][0]} {link}) in the caption")
        else:
            urls = URL_RE.findall(link_lines[0])
            if not urls:
                E.add("link", "FAIL", "link line has no full https:// link")
            else:
                want = re.sub(r"^www\.", "", re.sub(r"^https?://", "", link).split("/")[0].lower())
                got = re.sub(r"^www\.", "", re.sub(r"^https?://", "", urls[0]).split("/")[0].lower())
                E.add("link", "PASS" if want == got else "WARN",
                      f"link {urls[0]}" + ("" if want == got else f" differs from the fact sheet's link ({link})"))
                rest = link_lines[0]
                for lb in R.LINK_LABELS[code]:
                    rest = rest.replace(lb, "")
                if rest.replace(urls[0], "").strip():
                    E.add("link", "WARN", "link line should hold the label and the link only (W10)")
    for d in domains_in(caption + "\n" + "\n".join(lines)):
        if match_domain(d, {s: "" for s in R.SHORTENERS}):
            E.add("link", "FAIL", f"link shortener {d}: full domain only (W10)")

    # --- dates vs the tier-1 fact sheet ---
    known = fact_sheet_dates(fs, fmt, b.get("_fs_orig"))
    gate_open = (fs.get("check") or {}).get("status") != "checked"
    seen, unread = set(), set()
    where = [("card", ln) for ln in lines] + [("caption", ln) for ln in capline]
    for place, ln in where:
        for d, m, y in extract_dates(ln):
            cands = [k for k in known if k.day == d and k.month == m and (y is None or k.year == y)]
            label = f"{d} {dt.date(2000, m, 1).strftime('%b')}" + (f" {y}" if y else "")
            if not cands:
                E.add("dates", "FAIL", f"{place}: date {label} is not in the fact sheet (never invent a date): {ln.strip()[:80]}")
                continue
            k = cands[0]
            kind, src = known[k]
            if kind == "wrong":
                ok = fmt == "FC" and (place == "caption" or any(n in ln for n in R.NEGATIONS[code]))
                if fmt == "FC" and parts.get("fact") and ln.strip() == parts["fact"].strip():
                    ok = False
                E.add("dates", "PASS" if ok else "FAIL",
                      f"{place}: wrong date {label} " + ("named as the error" if ok else
                                                         "printed as a fact (only the right fact goes large, E5 2.1)"))
                continue
            if (k, kind) in seen:
                continue
            seen.add((k, kind))
            if kind in ("fact", "right", "calendar") and src is not None:
                tier = src.get("tier")
                if tier != 1:
                    E.add("dates", "FAIL", f"{label} rests on a tier-{tier} source ({src.get('owner')}); "
                                           "a date posts only when tier 1 confirms it")
                else:
                    E.add("dates", "PASS", f"{label} = {k.isoformat()} ({kind}, tier 1: {src.get('owner')}, "
                                           f"{src.get('evidence')})")
                    if not src.get("read_on") and src.get("evidence") != "computed" and src.get("id") not in unread:
                        unread.add(src.get("id"))
                        E.add("fact-gate", "HOLD", f"{label}: nobody has read the tier-1 source yet "
                                                   f"({src.get('url') or src.get('document') or src.get('owner')})")
            else:
                E.add("dates", "PASS", f"{label} = {k.isoformat()} ({kind})")
        # weekday next to a dated line
        ds = extract_dates(ln)
        wds = WEEKDAY_RE.findall(ln)
        if len(ds) == 1 and len(wds) == 1:
            d, m, y = ds[0]
            cands = [k for k in known if k.day == d and k.month == m and (y is None or k.year == y)]
            if cands:
                want = cands[0].weekday()
                got = WEEKDAY_OF[wds[0].lower()]
                E.add("dates", "PASS" if want == got else "FAIL",
                      f"weekday {wds[0]} " + ("matches" if want == got else
                                              f"is wrong for {cands[0].isoformat()} ({R.WEEKDAYS[want][0]})"))
    if gate_open:
        E.add("fact-gate", "HOLD", f"fact sheet check.status is {(fs.get('check') or {}).get('status')!r}: "
                                   "a person reads every tier-1 source and sets it to checked")
    if fmt == "FC":
        right, wrong = iso_dates(fs.get("right")), iso_dates(fs.get("wrong"))
        fact_ds = extract_dates(parts.get("fact", ""))
        if right and not any((d, m) == (right[0].day, right[0].month) for d, m, _ in fact_ds):
            E.add("dates", "FAIL", f"correction card's large fact line must be the right date ({right[0].isoformat()})")
        if wrong and any((d, m) == (wrong[0].day, wrong[0].month) for d, m, _ in fact_ds):
            E.add("dates", "FAIL", "correction card's large fact line shows the wrong date")

    # --- placeholders ---
    ph = sorted(set(PLACEHOLDER_RE.findall("\n".join(lines) + "\n" + caption + "\n" + voice)))
    if ph:
        E.add("placeholders", "HOLD", f"{len(ph)} placeholder(s) to fill from tier 1: " +
              ", ".join(f"[{p}]" for p in ph[:8]) + (" ..." if len(ph) > 8 else ""))
    if fs.get("as_of") in (None, ""):
        E.add("placeholders", "HOLD", "fact sheet as_of is null: the as-of date prints as a placeholder")

    # --- never-link domains ---
    texts = {"card": "\n".join(lines), "caption": caption, "voice": voice}
    fs_urls = [s.get("url") for s in srcs if s.get("url")] + ([link] if link else [])
    if b.get("_fs_orig"):
        fs_urls += [s.get("url") for s in b["_fs_orig"].get("sources") or [] if s.get("url")]
    texts["fact sheet"] = "\n".join(fs_urls)
    bad_hits = 0
    for where_, t in texts.items():
        for d in sorted(domains_in(t)):
            hit = match_domain(d, banned)
            if hit:
                bad_hits += 1
                E.add("never-link", "FAIL", f"{where_}: {d} is a never-link domain ({hit[1]})")
                continue
            hit = match_domain(d, warnlist)
            if hit:
                E.add("never-link", "WARN", f"{where_}: {d}: {hit[1]}")
    if not bad_hits:
        E.add("never-link", "PASS", f"no never-link domain ({len(banned)} listed, incl. shrigangasabha.org)")

    # --- reaction block ---
    if fmt in R.REACTION_FORMATS:
        check_reaction_block(E, code, capline, p_idx, parts)
    else:
        role_lines = [ln for ln in capline if any(ln.startswith(e) for e in R.ROLE_EMOJI)]
        if p_idx is not None or len(role_lines) >= 2:
            E.add("reaction-block", "FAIL", f"no reaction block on {fmt} (E7 6.1, D41a)")
        else:
            E.add("reaction-block", "PASS", f"no reaction block ({fmt})")
        if fmt == "FC" and "🙏" in caption:
            E.add("reaction-block", "FAIL", "no 🙏 on a correction (E5 3.8)")
    outside = [c for c in EMOJI_RE.findall(body)]
    if len(outside) > R.MAX_EMOJI_OUTSIDE_BLOCK:
        E.add("emoji", "FAIL", f"{len(outside)} emoji outside the reaction block (max {R.MAX_EMOJI_OUTSIDE_BLOCK}): "
                               + " ".join(outside))
    for e in R.BLOCK_ONLY_EMOJI:
        if e in body:
            E.add("emoji", "FAIL", f"{e} only in the reaction prompt (E7 3.4)")
    for e in R.BANNED_EMOJI + R.BANNED_REACTION_EMOJI:
        if e in caption:
            E.add("emoji", "FAIL", f"{e} is banned (E7 3.2/3.4)")

    # --- channel mark ---
    want = R.CHANNEL_NAMES[ch][code]
    if not mark:
        E.add("channel-mark", "FAIL", f"no channel mark on the card; it must read '{want}' (E7 4.4, D53-PIL)")
    elif mark.strip() != want:
        E.add("channel-mark", "FAIL", f"channel mark '{mark}' should be '{want}' (E4 section 3)")
    else:
        E.add("channel-mark", "PASS", f"channel mark '{want}'")

    # --- SAMPLE mark ---
    card = ed.get("card") if isinstance(ed.get("card"), dict) else {}
    wm = card.get("watermark") or ed.get("watermark") or b.get("watermark") or ""
    if b["_status"] != "approved":
        E.add("sample-mark", "PASS" if "SAMPLE" in wm else "FAIL",
              f"card watermark '{wm}'" if "SAMPLE" in wm else
              f"not approved ({b['_status']}): the card must carry the watermark '{R.SAMPLE_WATERMARK}' (D15)")
        E.add("sample-mark", "HOLD", f"status {b['_status']}: SAMPLE, not for publication until the channel is approved")
    else:
        appr = b.get("approval") or {}
        if not (appr.get("by") and appr.get("at")):
            E.add("sample-mark", "FAIL", "status approved but approval.by / approval.at are empty")
        if fs.get("sample"):
            E.add("sample-mark", "FAIL", "status approved but the fact sheet still says sample: true")
        if "SAMPLE" in wm:
            E.add("sample-mark", "FAIL", "approved post still carries the SAMPLE watermark: re-render without it")
        if gate_open:
            E.add("sample-mark", "FAIL", "approved post on an unchecked fact sheet")

    # --- operator approval (EN, HI) and native reader (HR, TE): D10, D23, D12f ---
    if code in R.OPERATOR_LANGS:
        op = ed.get("operator_approval") or {}
        if op.get("name") and op.get("at"):
            E.add("operator-approval", "PASS", f"approved by the operator {op['name']} on {op['at']}")
        else:
            E.add("operator-approval", "HOLD", f"{R.LANG_NAME[code]}: the operator reads and approves this edition "
                                               "(operator_approval); no native reader needed (D23)")
        nr = ed.get("native_reader") or {}
        if nr.get("decision") == "rejected":
            E.add("native-reader", "FAIL", f"rejected by the Hindi reader {nr.get('name')}: {nr.get('note', '')}")
        elif nr.get("decision") in ("approved", "approved-with-changes"):
            E.add("native-reader", "PASS", f"also read by {nr.get('name')} ({nr['decision']}, optional for {code.upper()})")
    if code in R.NATIVE_READER_LANGS:
        nr = ed.get("native_reader") or {}
        dec = nr.get("decision")
        if dec in ("approved", "approved-with-changes") and nr.get("name") and nr.get("at"):
            E.add("native-reader", "PASS", f"{dec} by {nr['name']} on {nr['at']}")
        elif dec == "rejected":
            E.add("native-reader", "FAIL", f"rejected by {nr.get('name')}: {nr.get('note', '')}")
        else:
            E.add("native-reader", "HOLD", f"{R.LANG_NAME[code]}: needs the native reader's approval before posting "
                                           f"(native-reader-{R.READER_GROUP[code]}.md)")

    # --- card image ---
    img = resolve(b, ed.get("card_image"))
    if not img:
        E.add("card-image", "HOLD", "card not rendered yet (Prismcast whatsapp-pilgrim style)")
    elif not os.path.exists(img):
        E.add("card-image", "HOLD", f"card image not found: {ed.get('card_image')}")
    else:
        E.add("card-image", "PASS", f"card image {ed.get('card_image')}")

    if not voice.strip() and not (fmt == "P1" and not (fs.get("almanac") or {}).get("observance")):
        E.add("voice", "WARN", "no voice script (D9: voice note posted with the card)")

    apply_known_gaps(b, E)
    return E


def check_reaction_block(E, code, capline, p_idx, parts):
    if p_idx is None:
        E.add("reaction-block", "FAIL", "P1/N1 need the reaction block as the last caption lines (E7 3)")
        return
    prompt = capline[p_idx].strip()
    if not re.match(r"^\*[^*]+\*", prompt):
        E.add("reaction-block", "FAIL", "the question must be bold: *<question>* <prompt> 👇")
    if not prompt.endswith("👇"):
        E.add("reaction-block", "FAIL", "the prompt line must end with 👇")
    if any(w.lower() in prompt.lower() for w in R.TODAY_WORDS[code]):
        E.add("reaction-block", "FAIL", "the question never says today/आज (forwards live on)")
    if p_idx < 2 or capline[p_idx - 1].strip():
        E.add("reaction-block", "FAIL", "one blank line must sit between the share line and the block")
    else:
        above = capline[p_idx - 2].strip()
        share = (parts.get("share") or "").strip()
        if share and above != share:
            E.add("reaction-block", "FAIL", f"the line above the block must be the share line ('{share}'), got '{above}'")
    roles, extra = [], []
    for ln in capline[p_idx + 1:]:
        s = ln.rstrip()
        if not s:
            continue
        r_ = next((e for e in R.ROLE_EMOJI if s.startswith(e)), None)
        if not r_:
            extra.append(s)
            continue
        roles.append(r_)
        rest = s[len(r_):]
        if not rest.startswith(" ") or rest.startswith("  "):
            E.add("reaction-block", "FAIL", f"'{s}': emoji, one space, the act")
        if re.match(r"\s*[-–—\d]", rest):
            E.add("reaction-block", "FAIL", f"'{s}': no dash or numbering")
        if EMOJI_RE.search(rest.strip()[-1:] or ""):
            E.add("reaction-block", "FAIL", f"'{s}': no emoji at the end")
        lowr = rest.lower()
        for w in R.PRESSURE_WORDS + R.PROMISE_WORDS:
            if re.search(r"(?<![a-z])" + re.escape(w.lower()) + r"(?![a-z])", lowr):
                E.add("reaction-block", "FAIL", f"'{s}': no pressure or promised result ('{w}', E7 3.3)")
    if extra:
        E.add("reaction-block", "FAIL", "the block must be the last lines of the caption; found after it: " +
              " | ".join(extra[:3]))
    dup = {r for r in roles if roles.count(r) > 1}
    if dup:
        E.add("reaction-block", "FAIL", f"each role once: {' '.join(dup)} repeated")
    miss = R.REQUIRED_ROLES - set(roles)
    if miss:
        E.add("reaction-block", "FAIL", f"missing role(s) {' '.join(sorted(miss))} (🙏 act, 👍 step, 😢 can't)")
    if not (dup or miss or extra):
        E.add("reaction-block", "PASS", f"reaction block: {len(roles)} role lines, last in the caption")


def apply_known_gaps(b, E):
    """A sample may list known gaps (check id + why). They turn that check's FAIL into HOLD. Never on approved."""
    if b["_status"] == "approved":
        return
    for g in b.get("known_gaps") or []:
        eds = g.get("editions")
        if eds and E.code not in eds:
            continue
        for r_ in E.results:
            if r_["check"] == g.get("check") and r_["level"] == "FAIL":
                r_["level"] = "HOLD"
                r_["msg"] += f"  [known gap: {g.get('why')}]"


def beatpack_lint(b):
    p = os.path.join(b["_dir"], "lint.md")
    if not os.path.exists(p):
        return None
    errs = [(m.group(1), int(m.group(2))) for m in re.finditer(r"^## (\S+): (\d+) errors", open(p, encoding="utf-8").read(), re.M)]
    return errs


# ---------------------------------------------------------------- outputs

def report_md(b, eds, bp):
    fs = b["_fs"]
    md = [f"# pilgrim-check: {b.get('id') or fs.get('id')} ({b['_format']} {R.FORMATS[b['_format']]}, "
          f"channel {b['_channel']})", ""]
    if b["_status"] != "approved":
        md += [f"**{R.SAMPLE_WATERMARK}** (status: {b['_status']})", ""]
    md += ["| Edition | Verdict | FAIL | HOLD | WARN |", "|---|---|---|---|---|"]
    for E in eds:
        c = {lv: sum(1 for r_ in E.results if r_["level"] == lv) for lv in ("FAIL", "HOLD", "WARN")}
        md.append(f"| {E.code.upper()} | **{E.verdict}** | {c['FAIL']} | {c['HOLD']} | {c['WARN']} |")
    md += ["", "READY = every check passed; a person still reads the source and presses publish. "
               "HOLD = known open items (sample, placeholders, fact gate, native reader). FAIL = a rule is broken: fix it.", ""]
    if bp is not None:
        md += ["## beatpack lint (lint.md in the bundle)", ""] + \
              [f"- {c}: {n} errors" for c, n in bp] + ["", "beatpack's publish-sheet.md sits beside it when composed there.", ""]
    for E in eds:
        md += [f"## {E.code.upper()} · {R.LANG_NAME[E.code]}: {E.verdict}", ""]
        for r_ in sorted(E.results, key=lambda r: -ORDER[r["level"]]):
            md.append(f"- {r_['level']} `{r_['check']}` {r_['msg']}")
        md.append("")
    return "\n".join(md) + "\n"


def reader_md(b, group, codes):
    fs = b["_fs"]
    name = {"hindi": "Hindi (HR Roman required; HI Devanagari in the same pass, optional: D12f, D23)",
            "telugu": "Telugu"}[group]
    facts = []
    for d, (kind, src) in sorted(fact_sheet_dates(fs, b["_format"], b.get("_fs_orig")).items()):
        facts.append(f"| {d.isoformat()} | {R.WEEKDAYS[d.weekday()][0]} | {kind} |")
    md = [f"# Native reader checklist: {name}", "",
          f"Post: {b.get('id') or fs.get('id')} · {b['_format']} {R.FORMATS[b['_format']]} · channel {b['_channel']}", ""]
    if b["_status"] != "approved":
        md += [f"**{R.SAMPLE_WATERMARK}**: you are reading a sample; your fixes still count.", ""]
    md += ["Read every line as a pilgrim would on a phone. You approve the language; the dates are checked against",
           "the fact sheet below (the person posting re-checks them at the tier-1 source).", "",
           "| Date in the fact sheet | Weekday | What it is |", "|---|---|---|"] + facts + [""]
    for code in codes:
        ed = b["editions"][code]
        mark, lines, _ = card_lines(b["_format"], ed)
        md += [f"## {code.upper()} · {R.LANG_NAME[code]}" + ("" if code in R.NATIVE_READER_LANGS else
                                                         " (optional: the operator approves HI; it does not wait for you)"),
               "", "Card:", "```"] + ([f"[{mark}]"] if mark else []) + \
              lines + ["```", "", "Caption:", "```", (ed.get("caption") or "").rstrip(), "```", ""]
        if ed.get("voice"):
            md += ["Voice script:", "```", ed["voice"].rstrip(), "```", ""]
        md += ["- [ ] Spelling and matras/vowel signs right; nothing reads machine-made",
               "- [ ] Register: respectful and simple (E4 5.1); greeting is the guide's salutation, not translated",
               "- [ ] Names of deities, places, festivals as in the shared glossary (E4 7)",
               "- [ ] Every date and weekday reads the same as the table above; times read right (no AM/PM in HI/HR/TE)",
               "- [ ] Share line is care for someone: no blessing, no count, no 'must'"]
        if code == "hr":
            md.append("- [ ] Roman Hindi follows the one scheme (E4 4.1): no diacritics, and it is Hindi in Latin letters, not Hinglish")
        if code == "te":
            md += ["- [ ] Telugu font renders on the card (E4 5.5): no broken conjuncts",
                   "- [ ] P1: the caption uses the amanta month (E7 4.3); 'గణన' or 'లెక్కింపు' for computed (your pick)"]
        if b["_format"] in R.REACTION_FORMATS:
            md.append("- [ ] Reaction lines are acts in the first person plural future (करेंगे / చేస్తాం), no promised result")
        if b["_format"] == "FC":
            md.append("- [ ] The correction names the error plainly; no apology words or softeners (E5)")
        md += ["", "Decision (tick one, then write it into bundle.json → editions." + code + ".native_reader):",
               "- [ ] approved", "- [ ] approved-with-changes: write each before → after below",
               "- [ ] rejected: say why", "", "Changes:", "", "| Line | Before | After |", "|---|---|---|", "| | | |", "",
               "Reader name: ____________  Date: ____________", ""]
    return "\n".join(md) + "\n"


def paste_md(b, eds):
    fmt, fs = b["_format"], b["_fs"]
    sample = b["_status"] != "approved"
    md = [f"# Paste-and-post sheet: {b.get('id') or fs.get('id')} ({fmt} {R.FORMATS[fmt]})", ""]
    if sample:
        md += [f"**{R.SAMPLE_WATERMARK}.** This sheet was made from a sample. Nothing here may be posted.", ""]
    md += ["A person posts each edition by hand in WhatsApp. Nothing here is posted by a tool.",
           "Post only the editions marked READY. Photo posts can't be edited: check once more before sending (W8).", ""]
    if fmt == "FC":
        order = "Card and caption first, then the voice note (D19). Then delete the wrong card and its voice note (E5)."
    elif fmt == "P1" and not (fs.get("almanac") or {}).get("observance"):
        order = "No voice note today (D53-PIL: P1 voice on festival and snan days only). Card with caption."
    else:
        order = "Voice note first, then the card with its caption (D9)."
    for E in eds:
        ed = b["editions"][E.code]
        md += [f"## {R.CHANNEL_NAMES[b['_channel']][E.code]}: {E.verdict}", ""]
        if E.verdict != "READY":
            why = [r_["msg"] for r_ in E.results if r_["level"] in ("FAIL", "HOLD")][:4]
            md += ["Do not post yet:"] + [f"- {w}" for w in why] + [""]
        md += [f"Order: {order}", ""]
        if ed.get("voice") and "voice note" in order.lower() and "no voice" not in order.lower():
            md += ["1. Voice note: record this script and post it:", "```", ed["voice"].rstrip(), "```"]
        md += [f"{'2' if ed.get('voice') else '1'}. Card image: `{ed.get('card_image') or '(not rendered yet)'}`, "
               "with this caption pasted under it:", "```"] + ([f"[{R.SAMPLE_WATERMARK}]"] if sample else []) + \
              [(ed.get("caption") or "").rstrip(), "```", ""]
        md += ["Tick before sending (E7 11):",
               "- [ ] The card stands alone when forwarded: channel mark, place, date, source line, share line + QR",
               "- [ ] You opened the tier-1 source and the date matches it",
               "- [ ] Source line and link sit above the reaction block (or there is none); link on its own line, no shortener"]
        md += {"P1": ["- [ ] Times computed for this channel's city, cross-checked with a published panchang within ±2 min",
                      "- [ ] Art carries the AI label; never Sai Baba or a temple murti", "- [ ] Posted by 7 am site time"],
               "N1": ["- [ ] Nothing in it needs action within 48 h (else it is an F1)", "- [ ] Photo licensed, credit on the card"],
               "F1": ["- [ ] Accent on the date and place only", "- [ ] Booking note on booking-window posts"],
               "F3": ["- [ ] Each item has its own tier-1 source", "- [ ] The share line is the last line"],
               "FC": ["- [ ] Accent only on the right fact", "- [ ] No 🙏, no poll today"]}[fmt]
        if E.code in R.NATIVE_READER_LANGS:
            md.append(f"- [ ] The {R.READER_GROUP[E.code]} reader approved this edition")
        else:
            md.append("- [ ] The operator read and approved this edition (D23)")
        md += ["- [ ] After posting: note the time and the post link for the log", ""]
    return "\n".join(md) + "\n"


def run(arg, out=None, repo=None, quiet=False):
    """-> [(bundle, [Edition])]; one item per check bundle (a pilgrim-compose folder may hold several)."""
    bundles = load_bundle(arg)
    return [run_one(b, os.path.join(out, b["id"]) if out and len(bundles) > 1 else out, repo, quiet) for b in bundles]


def run_one(b, out=None, repo=None, quiet=False):
    b["_repo"] = repo or R.find_repo_root(b["_dir"])
    banned, warnlist, dnu = R.load_never_link(b["_repo"])
    eds = [check_edition(b, code, banned, warnlist) for code in R.LANGS if code in b["editions"]]
    bp = beatpack_lint(b)
    if bp:
        for E in eds:
            n = dict(bp).get(E.code.upper())
            if n:
                E.add("beatpack-lint", "FAIL", f"beatpack lint.md reports {n} errors for {E.code.upper()}")
    od = out or b.get("_checkdir") or os.path.join(b["_dir"], "check")
    os.makedirs(od, exist_ok=True)
    open(os.path.join(od, "report.md"), "w", encoding="utf-8").write(report_md(b, eds, bp))
    json.dump({"bundle": b.get("id") or b["_fs"].get("id"), "format": b["_format"], "channel": b["_channel"],
               "status": b["_status"], "never_link_list": dnu,
               "editions": {E.code: {"verdict": E.verdict, "results": E.results} for E in eds}},
              open(os.path.join(od, "report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for group in ("hindi", "telugu"):
        codes = [E.code for E in eds if R.READER_GROUP.get(E.code) == group]
        if codes:
            open(os.path.join(od, f"native-reader-{group}.md"), "w", encoding="utf-8").write(reader_md(b, group, codes))
    open(os.path.join(od, "paste-and-post.md"), "w", encoding="utf-8").write(paste_md(b, eds))
    if not quiet:
        print(f"{b.get('id') or b['_fs'].get('id')} ({b['_format']}, {b['_status']}): " +
              ", ".join(f"{E.code.upper()} {E.verdict}" for E in eds) + f"  -> {od}")
        for E in eds:
            for r_ in E.results:
                if r_["level"] == "FAIL":
                    print(f"  FAIL {E.code.upper()} {r_['check']}: {r_['msg']}")
    return b, eds


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bundles", nargs="+")
    ap.add_argument("--out", help="output folder (one bundle only); default <bundle>/check/")
    ap.add_argument("--repo", help="pilgrim-news root (for sources/do-not-use.md); found by walking up by default")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)
    worst = 0
    for arg in a.bundles:
        try:
            results = run(arg, a.out if len(a.bundles) == 1 else None, a.repo, a.quiet)
        except (BundleError, miniyaml.YamlError, json.JSONDecodeError, OSError) as e:
            print(f"bad bundle: {e}", file=sys.stderr)
            return 2
        if any(E.verdict == "FAIL" for _, eds in results for E in eds):
            worst = 1
    return worst


R.CHANNEL_NAMES_FLAT = {n for d in R.CHANNEL_NAMES.values() for n in d.values()}

if __name__ == "__main__":
    sys.exit(main())
