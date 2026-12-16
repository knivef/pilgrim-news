#!/usr/bin/env python3
"""pilgrim-compose: turn drafted posts (bundle.json) into a checked post bundle per channel and edition.

It never posts, schedules or renders on its own. It writes files a person reads and pastes.

  compose_bundle.py detect                                    which helpers are here (beatpack, Prismcast, PS1 fact sheet)
  compose_bundle.py build --bundle bundle.json --out DIR      post files, cards/content.json, render.sh, report.md (exit 1 on errors)
  compose_bundle.py count --format P1 --edition TE --card card.json    count one card the way the caps count it

The counting is E4 8.1 (words split on spaces; "·", "–" and [QR] not counted; code points without spaces) and
E6 (captions counted as typed, line breaks included), the same as Prismcast's check_pilgrim.py and beatpack's lint.
"""
import argparse, json, os, re, shutil, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import miniyaml  # noqa: E402
DATA = json.load(open(os.path.join(HERE, "data", "channels.json"), encoding="utf-8"))
SKILL = os.path.dirname(HERE)

EDITIONS = ("EN", "HI", "HR", "TE")
REACTION_FORMATS = ("P1", "N1")
ROLE_EMOJI = ("🙏", "👍", "❤️", "😢")

# Card caps: (words, code points, source-line chars). E4 8.3 / D12 / D14; P1 from E7 4.7.
CARD_CAPS = {
    "P1": {"EN": (52, 285, 80), "HI": (52, 275, 75), "HR": (52, 325, 80), "TE": (43, 310, 75)},
    "std": {"EN": (40, 190, 80), "HI": (40, 175, 75), "HR": (40, 190, 80), "TE": (33, 200, 75)},
}
# Caption caps, as typed with line breaks: (body, reaction, whole). E4 8.3, E5 4.1 / D19, E7 4.7.
CAPTION_CAPS = {
    "P1": {"EN": (480, 160, 640), "HI": (480, 160, 640), "HR": (510, 170, 680), "TE": (550, 160, 710)},
    "N1": {"EN": (480, 160, 640), "HI": (480, 160, 640), "HR": (510, 170, 680), "TE": (550, 160, 710)},
    "F1": {"EN": (400, 0, 400), "HI": (400, 0, 400), "HR": (420, 0, 420), "TE": (450, 0, 450)},
    "F3": {"EN": (400, 0, 400), "HI": (400, 0, 400), "HR": (420, 0, 420), "TE": (450, 0, 450)},
    "FC": {"EN": (480, 0, 480), "HI": (480, 0, 480), "HR": (500, 0, 500), "TE": (500, 0, 500)},
}
LINE1_TARGET = {"EN": 40, "HR": 42, "HI": 52, "TE": 45}  # E4 8.4: one line at 360 dp; warn only
SEP = {"·", "–", "—", "[QR]"}
RELATIVE_DAY = {
    "EN": r"\b(today|tomorrow|tonight|yesterday)\b",
    "HI": r"(आज|कल)(?=[\s,।:]|$)",
    "HR": r"\b(aaj|kal)\b",
    "TE": r"(ఈ ?రోజు|నేడు|రేపు|నిన్న)",
}
OUTCOME_CLAIMS = ["दूर होगा", "दूर होगी", "कृपा मिलेगी", "कृपा बनी रहेगी", "मनोकामना पूरी", "दोष दूर", "దోషం పోతుంది",
                  "door hoga", "door hogi", "kripa milegi", "manokamna poori", "will remove dosh", "wishes come true"]
CALL_WORDS = ["देखें", "जानें", "dekhein", "janein", "see", "check", "చూడండి", "తెలుసుకోండి"]
SHORTENERS = ("bit.ly", "tinyurl.com", "t.co", "goo.gl", "rb.gy", "cutt.ly", "is.gd", "ow.ly", "shorturl.at", "news18hindi.in")
NEVER_LINK = ("shrigangasabha.org",)


def clean(s):
    return re.sub(r"\(\(|\)\)|\[\[|\]\]", "", s or "")


def words(s):
    return [t for t in clean(s).split() if t not in SEP]


def cp_count(s):
    return len(re.sub(r"\s", "", " ".join(words(s))))


def card_lines(fmt, card):
    if fmt == "P1":
        rows = [f"{l}: {v}" for l, v in card.get("table", [])]
        return [card.get("greeting", ""), card.get("headline", ""), card.get("occasion", "")] + rows + \
               [card.get("source", ""), card.get("share", "")]
    return [card.get("greeting", ""), card.get("headline", ""), card.get("fact", ""), card.get("source", ""),
            card.get("share", "")]


def count_card(fmt, card):
    ls = card_lines(fmt, card)
    return sum(len(words(l)) for l in ls), sum(cp_count(l) for l in ls), [len(words(l)) for l in ls]


def assemble_caption(cap):
    """Caption as typed: line 1, body, source, link, share; blank line; reaction block."""
    out = [f"{cap['marker']} *{cap['line1']}*"]
    out += cap.get("body", [])
    if cap.get("source"):
        out.append("> " + cap["source"])
    if cap.get("link"):
        out.append(f"{cap['link']['label']} {cap['link']['url']}")
    out.append(cap["share"])
    body = "\n".join(out)
    react = ""
    r = cap.get("reaction")
    if r:
        rl = [f"*{r['question']}* {r['prompt']}"] + [f"{e} {t}" for e, t in r["lines"]]
        react = "\n".join(rl)
    whole = body + ("\n\n" + react if react else "")
    return body, react, whole


def numbers(s):
    return sorted(set(int(x) for x in re.findall(r"\d+", s or "")))


def has_latin_diacritics(s):
    return any(ch.isalpha() and ord(ch) > 0x7F and unicodedata.name(ch, "").startswith("LATIN") for ch in s)


def load_reaction_sets():
    """Parse references/reaction-block.md (E7 8.2-8.3, E8): the only source of reaction lines."""
    path = os.path.join(SKILL, "references", "reaction-block.md")
    sets, cant, group = {}, {}, None
    cols = {"EN": 1, "HI": 2, "HR": 3, "TE": 4}
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^### ([a-z-]+)[: ]", line)
        if m and m.group(1) in DATA["groups"]:
            group = m.group(1)
            continue
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        if cells[0].startswith("P1") or cells[0].startswith("N1"):
            cant[cells[0][:2]] = {e: cells[i] for e, i in cols.items()}
        elif group and cells[0] in ROLE_EMOJI:
            sets.setdefault(group, []).append((cells[0], {e: cells[i] for e, i in cols.items()}))
    return sets, cant


def line_matches(template, text):
    pat = "".join(".+?" if part.startswith("[") else re.escape(part) for part in re.split(r"(\[[^\]]+\])", template))
    return re.fullmatch(pat, text) is not None


class Checks:
    def __init__(self):
        self.rows = []

    def add(self, level, ok, rule, msg=""):
        self.rows.append((("PASS" if ok else ("FAIL" if level == "error" else "WARN")), level, rule, msg))

    @property
    def errors(self):
        return [r for r in self.rows if r[0] == "FAIL"]

    @property
    def warns(self):
        return [r for r in self.rows if r[0] == "WARN"]


def load_sheet(p, bdir):
    """The post's fact sheet (dict) or None when it is missing or unreadable."""
    path = p.get("fact_sheet")
    if not path or bdir is None:
        return None
    path = os.path.normpath(os.path.join(bdir, path))
    try:
        return miniyaml.load(open(path, encoding="utf-8").read())
    except Exception:
        return None


def masa_phrase(m, ed):
    """'<month> <paksha>' in the edition's form and system (E7 4.x: TE amanta, others purnimanta), or None."""
    sysname = DATA["masa_system"][ed]
    entry = (m or {}).get(sysname) or {}
    name, paksha = entry.get("name"), (m or {}).get("paksha")
    if not name or not paksha or name not in DATA["masa"] or paksha not in DATA["paksha"]:
        return None
    pre = DATA["adhika"][ed] + " " if entry.get("adhika") else ""
    return pre + DATA["masa"][name][ed] + " " + DATA["paksha"][paksha][ed]


def check_masa(c, p, sheet, body):
    """P1: the caption prints the Hindu month + paksha where E7 7.1 does (sentence 1 of the body; HI/HR/TE must,
    EN may), in the right system, and never the other system's month when the two differ (krishna paksha)."""
    ed = p["edition"]
    m = (((sheet or {}).get("almanac") or {}).get("fields") or {}).get("masa")
    want = masa_phrase(m, ed)
    if not want:
        c.add("warn", False, "p1_month_paksha", "fact sheet has no masa (pilgrim-research PS4+): month not checked")
        return
    first = (p["caption"].get("body") or [""])[0]
    if ed == "EN":
        c.add("warn", True, "p1_month_paksha", f"EN may print '{want}' (E7 7.1 leaves it out)")
    else:
        c.add("error", want in first, "p1_month_paksha", f"want '{want}' in the first body line ({DATA['masa_system'][ed]}, E7 4.x)")
    other = "amanta" if DATA["masa_system"][ed] == "purnimanta" else "purnimanta"
    o = (m or {}).get(other) or {}
    if o.get("name") and o.get("name") != (m.get(DATA["masa_system"][ed]) or {}).get("name"):
        wrong = DATA["masa"][o["name"]][ed] + " " + DATA["paksha"][m["paksha"]][ed]
        c.add("error", wrong not in body, "p1_month_system", f"'{wrong}' is the {other} month; {ed} prints {DATA['masa_system'][ed]}")


def check_post(p, bundle_sample, bdir=None):
    fmt, ed, grp = p["format"], p["edition"], p["group"]
    g = DATA["groups"][grp]
    card, cap = p["card"], p["caption"]
    c = Checks()
    c.add("error", fmt in CAPTION_CAPS, "format_known", fmt)
    c.add("error", ed in EDITIONS, "edition_known", ed)
    # sample state: corrections are SAMPLE only (D52-BP hold); everything is SAMPLE until pilgrim-check approves.
    c.add("error", bundle_sample or fmt != "FC", "fc_sample_only", "corrections compose as SAMPLE only (D52-BP)")
    # card
    w, cp, per_line = count_card(fmt, card)
    wcap, cpcap, srccap = CARD_CAPS["P1" if fmt == "P1" else "std"][ed]
    c.add("error", w <= wcap, "card_words", f"{w} of {wcap} ({' · '.join(map(str, per_line))})")
    c.add("error", cp <= cpcap, "card_codepoints", f"{cp} of {cpcap}")
    srcn = len(clean(card.get("source", "")))
    c.add("warn", srcn <= srccap, "card_source_chars", f"{srcn} of {srccap}" + (" (N1 may wrap, E7 5.6)" if fmt == "N1" else ""))
    c.add("error", bool(card.get("channel")), "channel_mark", card.get("channel", "missing"))
    c.add("error", card.get("channel") == g["channel"][ed], "channel_mark_matches_group", card.get("channel", ""))
    if fmt == "FC":
        c.add("error", card.get("greeting") == DATA["fc_band"][ed], "fc_band_in_greeting_slot", card.get("greeting", ""))
        c.add("error", card.get("share") == DATA["fc_share"][ed], "fc_share_line", card.get("share", ""))
    else:
        greets = [x[ed] for x in g["greetings"]]
        c.add("error", card.get("greeting") in greets, "greeting_of_group", card.get("greeting", ""))
        c.add("error", card.get("share") == g["share"][ed], "share_line_fixed", "card share line must match the group's line byte for byte")
    accents = re.findall(r"\[\[(.+?)\]\]", card.get("headline", "") + " " + card.get("occasion", ""))
    c.add("error", len(re.findall(r"\[\[", card.get("headline", ""))) <= 2, "accent_runs_max_2", f"{len(accents)} runs")
    c.add("error", not any(cw.lower() in a.lower().split() for a in accents for cw in CALL_WORDS), "accent_not_on_call_words", ", ".join(accents))
    card_text = "\n".join(card_lines(fmt, card))
    rel = re.search(RELATIVE_DAY[ed], clean(card_text), re.I)
    c.add("error", not rel, "no_relative_day_on_card", rel.group(0) if rel else "")
    if fmt == "P1":
        rows = card.get("table", [])
        c.add("error", len(rows) <= 5, "p1_table_rows", f"{len(rows)} of 5")
        c.add("error", all(len(words(f"{l}: {v}")) <= 6 for l, v in rows), "p1_row_words", "each row ≤ 6 words")
        c.add("error", bool(card.get("occasion")), "p1_occasion_line", card.get("occasion", ""))
        c.add("warn", not card.get("art") or card.get("art_note") == DATA["ai_label"][ed], "p1_ai_label", "AI art needs the on-card AI label")
    if fmt in ("N1", "F1", "F3"):
        c.add("warn", bool(card.get("background")), "licensed_photo", "needs: a licensed photo (never AI); renders without one")
        c.add("error", not card.get("art"), "no_ai_art_on_news", "")
    # caption
    body, react, whole = assemble_caption(cap)
    bcap, rcap, wcap2 = CAPTION_CAPS[fmt][ed]
    c.add("warn", len(body) <= bcap, "caption_body_chars", f"{len(body)} of {bcap}")
    if fmt == "P1":
        check_masa(c, p, load_sheet(p, bdir), body)
    if fmt in REACTION_FORMATS:
        c.add("error", bool(react), "reaction_block_required", "P1/N1 carry the reaction block (E7 3.3)")
        c.add("warn", len(react) <= rcap, "reaction_chars", f"{len(react)} of {rcap}")
    else:
        c.add("error", not cap.get("reaction"), "reaction_block_only_on_p1_n1", "never on F1, F3 or FC (E7 6.1)")
    c.add("warn", len(whole) <= wcap2, "caption_chars", f"{len(whole)} of {wcap2}")
    l1 = cap["line1"]
    c.add("warn", len(l1) + 3 <= LINE1_TARGET[ed] + 15, "line1_length", f"{len(l1)} (target ≈{LINE1_TARGET[ed]}; place and date lead if it wraps)")
    place = p.get("place")
    c.add("error", bool(place) and place in l1, "line1_has_place", place or "set post.place")
    c.add("error", bool(re.search(r"\d", l1)), "line1_has_date", l1)
    want_marker = DATA["markers"]["correction"] if fmt == "FC" else None
    c.add("error", (cap["marker"] == want_marker) if want_marker else cap["marker"] in DATA["markers"].values(), "line1_marker", cap["marker"])
    c.add("error", bool(cap.get("source")), "caption_source_line", "the > source line, long form (E6 R2)")
    c.add("error", cap.get("share") == (DATA["fc_share"][ed] if fmt == "FC" else g["share"][ed]), "caption_share_fixed", "")
    link = cap.get("link")
    if link:
        u = link["url"]
        c.add("error", u.startswith("https://") or u.startswith("http://"), "link_full_url", u)
        c.add("error", not any(s in u for s in SHORTENERS), "no_shortener", u)
        c.add("error", not any(s in u for s in NEVER_LINK), "never_link_domain", u)
        c.add("error", link["label"] in [v[ed] for v in DATA["link_label"].values()], "link_label", link["label"])
    else:
        c.add("warn", fmt == "P1", "link_present", "only P1 may go without a read-more link (E7 4.10: no hook, no link)")
    # emoji outside the reaction block: marker + at most one more; banned emoji never
    outside = body
    emo = re.findall(r"[\U0001F300-\U0001FAFF☀-➿↩]", outside)
    c.add("error", len(emo) <= 2, "emoji_budget", f"{len(emo)} outside the reaction block")
    banned = [e for e in DATA["banned_emoji"] if e in outside]
    c.add("error", not banned, "banned_emoji", " ".join(banned))
    if react:
        r = cap["reaction"]
        emojis = [e for e, _ in r["lines"]]
        c.add("error", all(e in ROLE_EMOJI for e in emojis), "reaction_roles", " ".join(emojis))
        c.add("error", len(set(emojis)) == len(emojis), "reaction_one_line_per_role", "")
        c.add("error", len(emojis) == 4 or (len(emojis) == 3 and "❤️" not in emojis), "reaction_4_lines", f"{len(emojis)} lines (3 only when no honest giving act)")
        c.add("error", r["prompt"] == DATA["reaction_prompt"][ed], "reaction_prompt", r["prompt"])
        q = re.search(RELATIVE_DAY[ed], r["question"], re.I)
        c.add("error", not q, "reaction_question_no_today", q.group(0) if q else "")
        c.add("error", not any(x in react for x in ("😂", "😮")), "reaction_no_laugh_or_surprise", "")
        sets, cant = load_reaction_sets()
        bad = []
        for e, t in r["lines"]:
            if e == "😢":
                want = cant.get(fmt, {}).get(ed)
                if want and t != want:
                    bad.append(f"😢 '{t}' (want '{want}', E8 8.3)")
            elif not any(se == e and line_matches(tx[ed], t) for se, tx in sets.get(grp, [])):
                bad.append(f"{e} '{t}'")
        c.add("error", not bad, "reaction_line_from_set", "; ".join(bad) or "E7 8.2-8.3 only")
    # wording rules
    alltext = card_text + "\n" + whole + "\n" + (p.get("voice") or "")
    claims = [x for x in OUTCOME_CLAIMS if x.lower() in alltext.lower()]
    c.add("error", not claims, "no_outcome_claims", ", ".join(claims))
    if fmt == "FC":
        rd = re.search(RELATIVE_DAY[ed], whole, re.I)
        c.add("error", not rd, "fc_no_today_in_correction", rd.group(0) if rd else "E6 R1")
    if ed == "TE":
        c.add("error", "ప్రయాగ్రాజ్" not in alltext, "te_prayagraj_zwnj", "write ప్రయాగ్‌రాజ్ with U+200C")
        c.add("error", not re.search(r"[౦-౯]", alltext), "te_western_digits", "")
        c.add("error", not re.search(r"[ऀ-ॿ]", alltext), "te_no_devanagari", "")
    if ed == "HR":
        c.add("error", not re.search(r"[ऀ-ॿ]", card_text + whole), "hr_no_devanagari", "")
        c.add("error", not has_latin_diacritics(card_text + whole), "hr_no_diacritics", "")
        c.add("warn", not re.search(r"\b(AM|PM|am|pm|IST)\b", card_text + whole), "hr_no_am_pm_ist", "E4 4.2")
    if ed == "HI":
        stray = re.findall(r"\b[A-Za-z]{2,}\b", re.sub(r"https?://\S+", "", card_text + "\n" + body))
        stray = [s for s in stray if s not in ("PTI", "ANI", "AI", "QR", "IST")]
        c.add("warn", not stray, "hi_latin_words", ", ".join(sorted(set(stray))))
    if ed == "EN":
        if re.search(r"\d(:\d\d)?\s?(am|pm)", body):
            c.add("warn", "IST" in whole, "en_ist_label", "times a reader acts on are labelled IST (E4 6)")
    # voice (D9 default voice first; D53-PIL: P1 voice only on festival/snan days; FC card first)
    v = p.get("voice")
    if fmt == "P1":
        if p.get("festival_or_snan_day"):
            c.add("warn", bool(v) or ed == "HR", "p1_voice_on_festival_day", "D53-PIL: festival/snan day gets a voice note")
        else:
            c.add("error", not v, "p1_no_voice_on_plain_day", "D53-PIL: no voice note on weekday-line days")
    elif ed != "HR":
        c.add("warn", bool(v), "voice_present", "D9: voice first (FC: card first, voice after)")
    if v:
        c.add("warn", not re.search(r"\d", v), "voice_numbers_in_words", "numbers spoken in full (transcripts, W13)")
        c.add("warn", len(v.split()) <= 75, "voice_30s", f"{len(v.split())} words")
        src_words = ("PTI", "स्रोत", "Source", "Srot", "మూలం", "http")
        c.add("warn", not any(s in v for s in src_words), "voice_no_source_line", "D9c")
    return c, (w, cp, body, react, whole)


def resolve_post(p, bundle_dir):
    """Fill fixed lines from data when the draft left them out (channel mark, share lines, prompt, labels)."""
    g = DATA["groups"][p["group"]]
    ed, fmt = p["edition"], p["format"]
    card = p.setdefault("card", {})
    card.setdefault("channel", g["channel"][ed])
    card.setdefault("share", DATA["fc_share"][ed] if fmt == "FC" else g["share"][ed])
    if fmt == "FC":
        card.setdefault("greeting", DATA["fc_band"][ed])
    elif len(g["greetings"]) == 1:
        card.setdefault("greeting", g["greetings"][0][ed])
    cap = p.setdefault("caption", {})
    cap.setdefault("share", card["share"])
    if cap.get("reaction"):
        cap["reaction"].setdefault("prompt", DATA["reaction_prompt"][ed])
    if cap.get("link") and "label" not in cap["link"]:
        cap["link"]["label"] = DATA["link_label"][cap["link"].get("kind", "home-page")][ed]
    if fmt == "P1" and card.get("art"):
        card.setdefault("art_note", DATA["ai_label"][ed])
    return p


def prismcast_dir():
    for d in (os.environ.get("PRISMCAST_DIR"), os.path.expanduser("~/.t3/projects/hedgehog/skills/prismcast"),
              os.path.expanduser("~/Claude/hedgehog/skills/prismcast")):
        if d and os.path.exists(os.path.join(d, "styles", "whatsapp-pilgrim", "make_samples.py")):
            return d
    return None


def beatpack_dir():
    for d in (os.environ.get("BEATPACK_DIR"), os.path.expanduser("~/Claude/beatpack")):
        if d and os.path.exists(os.path.join(d, "skills", "post-composer", "scripts", "compose.py")):
            return d
    return None


def ps1_fact_sheet():
    cands = [os.path.join(SKILL, "..", "pilgrim-research", "references", "fact-sheet.md"),
             os.path.expanduser("~/Claude/pilgrim-news-skill-research/skills/pilgrim-research/references/fact-sheet.md")]
    for c in cands:
        if os.path.exists(c):
            return os.path.abspath(c)
    return None


def cmd_detect(_a):
    bp, pc, fs = beatpack_dir(), prismcast_dir(), ps1_fact_sheet()
    prof = None
    if bp:
        for h in (os.environ.get("BEATPACK_HOME"), os.path.join(bp, "tools", "fixtures", "pilgrim", "home")):
            if h and os.path.exists(os.path.join(h, "packs", "channels", "pilgrim-whatsapp", "channel.yaml")):
                prof = h
                break
    print(json.dumps({"beatpack": bp, "beatpack_home_with_pilgrim_profile": prof, "prismcast": pc,
                      "ps1_fact_sheet_spec": fs,
                      "mode": "beatpack" if (bp and prof) else "guides"}, indent=1))


def post_md(p, c, counts, render_cmd, sample):
    fmt, ed = p["format"], p["edition"]
    w, cp, body, react, whole = counts
    wcap, cpcap, _ = CARD_CAPS["P1" if fmt == "P1" else "std"][ed]
    bcap, rcap, wcap2 = CAPTION_CAPS[fmt][ed]
    native = ed in ("HI", "HR", "TE")
    head = f"# {fmt} · {ed} · {p['id']}"
    tags = []
    if sample:
        tags.append("SAMPLE — NOT FOR PUBLICATION")
    if native:
        tags.append("needs native check")
    out = [head, "", "**" + " · ".join(tags) + "**" if tags else "", ""]
    out += [f"Channel: `{p['card']['channel']}` (channel mark, top label, not counted) · group `{p['group']}`",
            f"Fact sheet: `{p.get('fact_sheet', 'n/a')}`", ""]
    out += ["## Card", "```"] + [clean(l) for l in card_lines(fmt, p["card"]) if l] + ["[QR]", "```"]
    out += [f"Count: **{w} words**, {cp} code points. Cap {wcap} / {cpcap}. "
            + ("✓" if w <= wcap and cp <= cpcap else "✗"), ""]
    if p["card"].get("art_note"):
        out += [f"Art label on the card: `{p['card']['art_note']}`", ""]
    out += ["## Caption, as typed (paste this)", "```", whole, "```",
            f"{len(whole)} characters as typed, line breaks counted: body {len(body)} / {bcap}"
            + (f", reaction block {len(react)} / {rcap}" if react else "") + f", whole {len(whole)} / {wcap2}. "
            f"Line 1: {len(p['caption']['line1'])}.", ""]
    v = p.get("voice")
    out += ["## Voice note"]
    if v:
        order = "posted after the card (corrections: card first, D19)" if fmt == "FC" else "posted first (D9)"
        out += [f"Script ({order}; about {len(v.split())} words):", "", "> " + v, ""]
    elif ed == "HR":
        out += ["The HI recording, unchanged (E4 §9).", ""]
    elif fmt == "P1" and not p.get("festival_or_snan_day"):
        out += ["None: P1 gets a voice note only on festival and snan days (D53-PIL).", ""]
    else:
        out += ["Missing: write one before the bundle goes to pilgrim-check.", ""]
    out += ["## Render", "```bash", render_cmd, "```", ""]
    out += ["## Self-check (pilgrim-compose; pilgrim-check is the gate)", ""]
    out += [f"- {s} {lvl} `{rule}`" + (f": {msg}" if msg else "") for s, lvl, rule, msg in c.rows if s != "PASS"] or ["- all checks pass"]
    out += [f"- {sum(1 for r in c.rows if r[0] == 'PASS')} checks pass", ""]
    if p.get("notes"):
        out += ["## Notes"] + [f"- {n}" for n in p["notes"]] + [""]
    return "\n".join(x for x in out if x is not None)


def cmd_build(a):
    bpath = os.path.abspath(a.bundle)
    bdir = os.path.dirname(bpath)
    bundle = json.load(open(bpath, encoding="utf-8"))
    out = os.path.abspath(a.out)
    os.makedirs(os.path.join(out, "paste"), exist_ok=True)
    os.makedirs(os.path.join(out, "cards"), exist_ok=True)
    sample = bundle.get("sample", True)
    if any(p["format"] == "FC" for p in bundle["posts"]):
        sample = True  # D52-BP: corrections are SAMPLE only until the pinned gaps close
    pc = prismcast_dir()
    slides, report, total_err = [], [], 0
    cards_json = os.path.join(out, "cards", "content.json")
    for p in bundle["posts"]:
        resolve_post(p, bdir)
        c, counts = check_post(p, sample, bdir)
        slide = dict(p["card"])
        slide.update({"id": p["id"], "format": p["format"], "lang": DATA["editions"][p["edition"]]["lang"]})
        if slide.get("background") and not os.path.isabs(slide["background"]):
            src = os.path.normpath(os.path.join(bdir, slide["background"]))
            slide["background"] = os.path.relpath(src, os.path.dirname(cards_json))
        slides.append(slide)
        render_cmd = (f"cd {os.path.relpath(out)} && python3 \"${{PRISMCAST_DIR:-{pc or 'path/to/skills/prismcast'}}}"
                      f"/styles/whatsapp-pilgrim/make_samples.py\" --content cards/content.json --out cards --only {p['id']}")
        open(os.path.join(out, f"{p['id']}.md"), "w", encoding="utf-8").write(post_md(p, c, counts, render_cmd, sample))
        open(os.path.join(out, "paste", f"{p['id']}.caption.txt"), "w", encoding="utf-8").write(counts[4] + "\n")
        if p.get("voice"):
            open(os.path.join(out, "paste", f"{p['id']}.voice.txt"), "w", encoding="utf-8").write(p["voice"] + "\n")
        total_err += len(c.errors)
        report.append((p, c, counts))
    shared = {"style": "whatsapp-pilgrim"}
    if sample:
        shared.update({"watermark": "SAMPLE — NOT FOR PUBLICATION", "qr_stamp": "SAMPLE"})
    json.dump({"shared": shared, "slides": slides}, open(cards_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sh = ["#!/bin/sh", "# Render every card of this bundle with Prismcast's whatsapp-pilgrim style (needs Chrome).",
          "# Cards stay SAMPLE (watermark + QR stamp) until pilgrim-check approves the bundle.", "set -e",
          f'PRISMCAST_DIR="${{PRISMCAST_DIR:-{pc or "path/to/skills/prismcast"}}}"',
          'HERE="$(cd "$(dirname "$0")" && pwd)"',
          'python3 "$PRISMCAST_DIR/styles/whatsapp-pilgrim/make_samples.py" --content "$HERE/cards/content.json" --out "$HERE/cards"']
    open(os.path.join(out, "render.sh"), "w").write("\n".join(sh) + "\n")
    os.chmod(os.path.join(out, "render.sh"), 0o755)
    rep = [f"# Post bundle {bundle.get('bundle_id', '')}", "",
           ("**SAMPLE — NOT FOR PUBLICATION.** " if sample else "") +
           "Composed by pilgrim-compose. Nothing was posted. Next: pilgrim-check (the gate), then a person posts by hand.", "",
           "| Post | Format | Ed | Card words | Card cp | Caption (body / react / whole) | Voice | Errors | Warnings |",
           "|---|---|---|---|---|---|---|---|---|"]
    for p, c, (w, cp, body, react, whole) in report:
        fmt, ed = p["format"], p["edition"]
        wcap, cpcap, _ = CARD_CAPS["P1" if fmt == "P1" else "std"][ed]
        bcap, rcap, wcap2 = CAPTION_CAPS[fmt][ed]
        voice = "yes" if p.get("voice") else ("HI audio" if ed == "HR" else "no")
        rep.append(f"| [{p['id']}]({p['id']}.md) | {fmt} | {ed} | {w}/{wcap} | {cp}/{cpcap} | {len(body)}/{bcap} · "
                   f"{len(react) if react else '–'}/{rcap or '–'} · {len(whole)}/{wcap2} | {voice} | {len(c.errors)} | {len(c.warns)} |")
    # cross-edition digits: every edition of one format should carry the same numbers in its caption body
    byfmt = {}
    for p, c, counts in report:
        byfmt.setdefault(p["format"], {})[p["edition"]] = set(numbers(counts[2])) - set(numbers(p["card"]["channel"]))
    rep += ["", "## Same numbers in every edition (caption body)", ""]
    for fmt, eds in byfmt.items():
        sets = list(eds.values())
        same = all(s == sets[0] for s in sets)
        rep.append(f"- {fmt}: " + ("same in " + ", ".join(eds) if same else
                   "DIFFERENT: " + "; ".join(f"{e} {sorted(s)}" for e, s in eds.items()) + " (check each difference is a gloss, not a fact)"))
    rep += ["", "## Errors", ""]
    errs = [f"- {p['id']}: `{r[2]}` {r[3]}" for p, c, _ in report for r in c.errors]
    rep += errs or ["- none"]
    rep += ["", "## Hand-off", "", "- Render: `sh render.sh` (or the per-post command in each post file).",
            "- Paste files: `paste/<id>.caption.txt`, `paste/<id>.voice.txt`.",
            "- HI, HR and TE need their native reader before posting (D10, D12). A person checks every date against tier 1.",
            "- Gate: run pilgrim-check on this folder."]
    open(os.path.join(out, "report.md"), "w", encoding="utf-8").write("\n".join(rep) + "\n")
    shutil.copy(bpath, os.path.join(out, "bundle.json"))
    print(f"{len(report)} posts -> {out}  ({total_err} errors)")
    for p, c, _ in report:
        for r in c.errors:
            print(f"  FAIL {p['id']} {r[2]}: {r[3]}")
    sys.exit(1 if total_err else 0)


def cmd_count(a):
    card = json.load(open(a.card, encoding="utf-8"))
    w, cp, per = count_card(a.format, card)
    wcap, cpcap, _ = CARD_CAPS["P1" if a.format == "P1" else "std"][a.edition]
    print(f"{w} words ({' · '.join(map(str, per))}) of {wcap}; {cp} code points of {cpcap}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("detect")
    b = sp.add_parser("build"); b.add_argument("--bundle", required=True); b.add_argument("--out", required=True)
    k = sp.add_parser("count"); k.add_argument("--format", required=True); k.add_argument("--edition", required=True); k.add_argument("--card", required=True)
    a = ap.parse_args()
    {"detect": cmd_detect, "build": cmd_build, "count": cmd_count}[a.cmd](a)


if __name__ == "__main__":
    main()
