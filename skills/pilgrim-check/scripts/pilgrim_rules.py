"""Pilgrim channel rules as data, for check_post.py.

Every number here comes from a guide or a decision in this repo; the comment names it. Change a rule here
(and in references/checks.md), never inside check_post.py.
"""
import os
import re

LANGS = ["en", "hi", "hr", "te"]            # posting order of editions (E4 section 2)
LANG_NAME = {"en": "English", "hi": "Hindi (Devanagari)", "hr": "Hindi (Roman script)", "te": "Telugu"}
NATIVE_READER_LANGS = {"hr", "te"}         # D10, D23: TE and Roman Hindi wait for their native reader
OPERATOR_LANGS = {"en", "hi"}              # D23: EN and Devanagari HI are not blocked on a reader; the operator approves
# D12(f): where a Hindi reader exists they approve HI and HR in one pass, but HI never waits for them.
READER_GROUP = {"hi": "hindi", "hr": "hindi", "te": "telugu"}

FORMATS = {"P1": "Daily Panchang", "N1": "Informative news", "F1": "Alert card", "F3": "Numbered checklist",
           "FC": "Correction"}
# beatpack / fact-sheet format ids -> E7 codes (pilgrim-research references/fact-sheet.md section 3)
FORMAT_ALIASES = {"panchang": "P1", "news": "N1", "alert-card": "F1", "alert": "F1", "checklist": "F3",
                  "correction": "FC"}

GROUPS = {"kumbh": 1, "kashi-ayodhya-prayagraj": 2, "braj-khatu-shyam": 3, "mahakal-jyotirlingas": 4,
          "shirdi-nashik": 5}

# Channel names, all 20 (E4 section 3, D12d). The channel mark on every card is this name (E7 4.4, D53-PIL).
CHANNEL_NAMES = {
    1: {"en": "Kumbh 2027–28 · English", "hi": "कुंभ 2027–28 · हिंदी", "hr": "Kumbh 2027–28 · Hindi (Roman)",
        "te": "కుంభమేళా 2027–28 · తెలుగు"},
    2: {"en": "Kashi–Ayodhya–Prayagraj · English", "hi": "काशी–अयोध्या–प्रयागराज · हिंदी",
        "hr": "Kashi–Ayodhya–Prayagraj · Hindi (Roman)", "te": "కాశీ–అయోధ్య–ప్రయాగ్‌రాజ్ · తెలుగు"},
    3: {"en": "Braj and Khatu Shyam · English", "hi": "ब्रज और खाटू श्याम · हिंदी",
        "hr": "Braj aur Khatu Shyam · Hindi (Roman)", "te": "బ్రజ్–ఖాటూ శ్యామ్ · తెలుగు"},
    4: {"en": "Mahakal and the Jyotirlingas · English", "hi": "महाकाल और ज्योतिर्लिंग · हिंदी",
        "hr": "Mahakal aur Jyotirling · Hindi (Roman)", "te": "మహాకాల్–జ్యోతిర్లింగాలు · తెలుగు"},
    5: {"en": "Shirdi–Nashik circuit · English", "hi": "शिरडी–नासिक सर्किट · हिंदी",
        "hr": "Shirdi–Nashik circuit · Hindi (Roman)", "te": "షిర్డీ–నాసిక్ · తెలుగు"},
}

# ---------------------------------------------------------------- caps
# Card: (words, code points without spaces, source line characters with spaces).
# F1/F3/FC/N1: E4 8.3, D12, D14 (40 or fewer; Telugu 33 / 200). P1: E7 4.7 (52; Telugu 43).
CARD_CAPS = {
    "std": {"en": (40, 190, 80), "hi": (40, 175, 75), "hr": (40, 190, 80), "te": (33, 200, 75)},
    "P1": {"en": (52, 285, 80), "hi": (52, 275, 75), "hr": (52, 325, 80), "te": (43, 310, 75)},
}
P1_MAX_LINES = 10          # E7 4.7: at most 10 text lines, 5 table rows of <= 6 words
P1_MAX_ROWS, P1_ROW_WORDS = 5, 6
F3_ITEM_WORDS = 2          # E4 8.3: each of the 3 item values <= 2 words

# Caption, as typed, line breaks counted (E6). F1/F3: E4 8.3. FC: D19 / E5. P1/N1: E7 4.7.
CAPTION_CAPS = {
    "F1": {"en": 400, "hr": 420, "hi": 400, "te": 450},
    "F3": {"en": 400, "hr": 420, "hi": 400, "te": 450},
    "FC": {"en": 480, "hr": 500, "hi": 480, "te": 500},
}
P1N1_BODY = {"en": 480, "hr": 510, "hi": 480, "te": 550}
P1N1_BLOCK = {"en": 160, "hr": 170, "hi": 160, "te": 160}
P1N1_WHOLE = {"en": 640, "hr": 680, "hi": 640, "te": 710}
LINE1_TARGET = {"en": 40, "hr": 42, "hi": 52, "te": 45}   # E4 8.4: target, warn only
MAX_EMOJI_OUTSIDE_BLOCK = 2                                # profile max_emoji_per_caption (E7 3.4)

SEP_TOKENS = {"·", "–", "-", "—", "[QR]", "|"}             # not counted (E4 8.1; Prismcast check_pilgrim)

# ---------------------------------------------------------------- reaction block (E7 section 3, D41a)
REACTION_FORMATS = {"P1", "N1"}
ROLE_EMOJI = ["🙏", "👍", "❤️", "😢"]
REQUIRED_ROLES = {"🙏", "👍", "😢"}       # ❤️ may drop only if no honest giving/care act exists (3.3 rule 5)
BANNED_REACTION_EMOJI = ["😂", "😮"]
BLOCK_ONLY_EMOJI = ["👇"]                 # banned everywhere outside the block (E3, E7 3.4)
BANNED_EMOJI = ["➡️", "➡"]                 # E7 3.4
PRESSURE_WORDS = ["ज़रूर", "जरूर", "zaroor", "jaroor", "सबको भेजें", "sabko bhejein", "must", "1 लाख", "lakh"]
PROMISE_WORDS = ["कृपा मिलेगी", "दोष दूर", "kripa milegi", "dosh door", "blessings will", "will be blessed"]

# ---------------------------------------------------------------- words that never go on a card
TODAY_WORDS = {"en": ["today", "tonight"], "hi": ["आज"], "hr": ["aaj"], "te": ["ఈరోజు", "నేడు", "ఈ రోజు"]}

# ---------------------------------------------------------------- source lines
# Card labels (E4 section 9 samples, E5, E7 4.6 D46). A card's source line is the line holding one of these.
SOURCE_LABELS = {
    "en": ["Source:", "Sources:", "Festival:", "Times:", "Event:"],
    "hi": ["स्रोत:", "व्रत:", "समय:", "पर्व:"],
    "hr": ["Srot:", "Vrat:", "Samay:", "Parv:"],
    "te": ["మూలం:", "వ్రతం:", "సమయాలు:", "పర్వం:"],
}
# Press marker: required on card and caption while the date rests on press reporting an official (E4 8.3).
PRESS_MARKERS = {"en": ["as reported by"], "hi": ["के अनुसार"], "hr": ["ke anusar"], "te": ["ప్రకారం"]}
LINK_LABELS = {
    "en": ["Official site:", "Read more:", "Full details:", "Official notice:"],
    "hi": ["आधिकारिक साइट:", "पूरी जानकारी:", "आधिकारिक सूचना:"],
    "hr": ["Aadhikarik site:", "Poori jankari:", "Aadhikarik soochna:"],
    "te": ["అధికారిక సైట్:", "పూర్తి వివరాలు:", "పూర్తి సమాచారం:", "అధికారిక ప్రకటన:"],   # పూర్తి సమాచారం: pilgrim-compose's read-more label (PS4)
}
SHORTENERS = ["bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd", "cutt.ly", "rb.gy", "shorturl.at",
              "tiny.cc", "buff.ly", "rebrand.ly"]

# ---------------------------------------------------------------- SAMPLE mark
SAMPLE_WATERMARK = "SAMPLE — NOT FOR PUBLICATION"   # D15, Prismcast shared.watermark

# ---------------------------------------------------------------- dates
MONTHS = {
    1: ["January", "Jan", "जनवरी", "Janvari", "Janwari", "జనవరి"],
    2: ["February", "Feb", "फ़रवरी", "फरवरी", "Farvari", "Farwari", "ఫిబ్రవరి"],
    3: ["March", "Mar", "मार्च", "మార్చి"],
    4: ["April", "Apr", "अप्रैल", "Aprail", "ఏప్రిల్"],
    5: ["May", "मई", "Mai", "మే"],
    6: ["June", "Jun", "जून", "Joon", "జూన్"],
    7: ["July", "Jul", "जुलाई", "Julai", "జూలై", "జులై"],
    8: ["August", "Aug", "अगस्त", "Agast", "ఆగస్టు", "ఆగస్ట్"],
    9: ["September", "Sept", "Sep", "सितंबर", "सितम्बर", "Sitambar", "సెప్టెంబర్", "సెప్టెంబరు"],
    10: ["October", "Oct", "अक्टूबर", "अक्तूबर", "Aktubar", "Aktoobar", "అక్టోబర్", "అక్టోబరు"],
    11: ["November", "Nov", "नवंबर", "नवम्बर", "Navambar", "నవంబర్", "నవంబరు"],
    12: ["December", "Dec", "दिसंबर", "दिसम्बर", "Disambar", "డిసెంబర్", "డిసెంబరు"],
}
WEEKDAYS = {  # Monday = 0, as datetime.weekday()
    0: ["Monday", "Mon", "सोमवार", "Somvar", "సోమవారం"],
    1: ["Tuesday", "Tue", "मंगलवार", "Mangalvar", "మంగళవారం"],
    2: ["Wednesday", "Wed", "बुधवार", "Budhvar", "బుధవారం"],
    3: ["Thursday", "Thu", "गुरुवार", "बृहस्पतिवार", "Guruvar", "Brihaspativar", "గురువారం"],
    4: ["Friday", "Fri", "शुक्रवार", "Shukravar", "శుక్రవారం"],
    5: ["Saturday", "Sat", "शनिवार", "Shanivar", "శనివారం"],
    6: ["Sunday", "Sun", "रविवार", "Ravivar", "ఆదివారం"],
}
NEGATIONS = {"en": ["not"], "hi": ["नहीं"], "hr": ["nahin", "nahi"], "te": ["కాదు"]}

# ---------------------------------------------------------------- never-link domains
# do-not-use.md is parsed at run time; these are the domains it names that are NOT banned (real official
# sites, or press links given as evidence), and the ones to warn on rather than fail.
DNU_ALLOW = {
    "tribuneindia.com", "freepressjournal.in",            # press reports cited as evidence
    "somnath.org", "erp.somnath.org",                       # the trust's own sites
    "bihariji.org",                                         # temple site (D53: stays a signal, not banned)
    "sai.org.in", "shanidev.com", "dgipr.maharashtra.gov.in",
    "facebook.com",                                         # only one page path is flagged (below)
}
DNU_WARN = {
    "shribankebiharidarshan.org": "real MVDA portal, but books golf carts only: never call it a booking site",
    "live.sai.org.in": "unverified: the Trust's own pages never mention it",
    "somnathprasad.com": "not verified: confirm before any mention",
    "upsrtc.com": "old domain that redirects: link the gov site instead",
    "facebook.com/ujjainsimhasth": "unverified Facebook page",
}
# Not in do-not-use.md but barred by R6 (panchang/R6-temple-panchang.md) and E7 4.6.
EXTRA_BANNED = {
    "shrigangasabha.org": "hijacked with casino spam (R6, 16 Dec 2026): never cite or link",
    "shrikalaramsansthannashik.org": "returns 404 (R6)",
    "barsana.com": "placeholder site, not the temple (R6, D46-PIL)",
}
DOMAIN_RE = re.compile(r"(?<![\w@/.-])((?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+"
                       r"(?:com|in|org|net|info|dev|app|io|co|uk|gov)(?:/[A-Za-z0-9_-]+)?)(?![\w-])",
                       re.I)


def load_never_link(repo_root):
    """-> (banned {domain: why}, warn {domain: why}). Unknown domains in do-not-use.md default to banned."""
    banned, warn = dict(EXTRA_BANNED), dict(DNU_WARN)
    path = os.path.join(repo_root, "sources", "do-not-use.md") if repo_root else None
    if not path or not os.path.exists(path):
        return banned, warn, None
    text = open(path, encoding="utf-8").read()
    for line in text.splitlines():
        # skip the evidence URLs (press links) but keep their domains out of the banned list
        for m in DOMAIN_RE.finditer(line):
            d = m.group(1).lower().rstrip(".")
            if "/" in d and d not in DNU_WARN:
                d = d.split("/")[0]
            if d in DNU_ALLOW or d in warn or d.startswith("www."):
                continue
            if re.search(r"https?://(?:www\.)?" + re.escape(d), line):
                continue      # a link given as evidence, not a named bad domain
            banned.setdefault(d, "listed in sources/do-not-use.md")
    return banned, warn, path


def find_repo_root(start):
    """Walk up from start to the folder holding sources/do-not-use.md (the pilgrim-news repo)."""
    env = os.environ.get("PILGRIM_NEWS_ROOT") or os.environ.get("CLAUDE_PLUGIN_ROOT")
    cands = [env] if env else []
    p = os.path.abspath(start)
    while True:
        cands.append(p)
        np = os.path.dirname(p)
        if np == p:
            break
        p = np
    here = os.path.dirname(os.path.abspath(__file__))
    cands.append(os.path.normpath(os.path.join(here, "..", "..", "..")))
    for c in cands:
        if c and os.path.exists(os.path.join(c, "sources", "do-not-use.md")):
            return c
    return None
