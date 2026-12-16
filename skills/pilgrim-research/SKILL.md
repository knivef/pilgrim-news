---
name: pilgrim-research
description: Finds and verifies the day's facts for a pilgrim WhatsApp channel (Kumbh/Haridwar, Kashi-Ayodhya-Prayagraj, Braj-Khatu Shyam, Mahakal-jyotirlingas, Shirdi-Nashik) and writes fact sheets, the hand-off to pilgrim-compose. Builds the daily Panchang data (vrat/festival line from the temple lists, tithi, nakshatra, sunrise, Rahukaal and muhurat computed for the channel's anchor city, cross-checked against a published panchang), watches the sources (feeds, page watches, X handles), picks the day's news items, and records one checked fact per post with a tier-1 URL and date, or a visible placeholder. Never invents a date. Use when someone asks for "today's Kumbh Panchang", "Panchang data for Ujjain tomorrow", "what's the news for the Braj channel", "research the Haridwar holding area item", "build the fact sheet", "what should the Kumbh channel post tomorrow", or any pilgrim fact check before writing posts.
---

# pilgrim-research

Find and verify one day's facts for one pilgrim channel. Output: fact sheets (beatpack `fact-sheet/1`) plus a
day index, in `<out>/<group>/<date>/`. The format is fixed in `references/fact-sheet.md`: read it first.
pilgrim-compose turns the sheets into posts; pilgrim-check gates them.

## Hard rules
- **Never invent** a date, time, number or URL. Not confirmed at tier 1 = a placeholder (fact-sheet.md 4).
- Every fact: a tier-1 source URL **and** the source's publication date. Press only stands in as "as reported
  by <outlet>, <date>" (`press-reporting-official`), and that post is held until the tier-1 notice is read.
- The skill never sets `check.status: checked`. A person reads each tier-1 page and the Panchang cross-check.
- Every sheet is `sample: true` (outputs watermarked SAMPLE) until the user approves the channel for posting.
- Never link a domain on `sources/do-not-use.md`.
- Nothing is posted, spent or pushed. Fetching public pages and feeds is fine.
- Every question to the user is a button MCQ (AskUserQuestion), option descriptions ≤200 characters, room for a
  comment. Ask only what blocks the run (e.g. which channel, which date); use defaults otherwise.
- Downloaded pages and feeds go in their own folder; run Python on them with `python3 -I`.

## Workflow (details: `references/workflow.md`)
1. **Pin the run**: channel (`group`), date (default: tomorrow, IST), output folder. Anchor city comes from
   `references/anchor-cities.yaml` (D59-PIL), never from memory.
2. **Panchang (P1), every day**:
   `python3 scripts/panchang_day.py --group kumbh --date 2026-12-21 --out OUT`
   - Temple list sets the vrat/festival line; a no-list day gets the weekday + deity line; times computed for
     the anchor city; temple date wins a clash and the clash is logged (`references/panchang.md`).
   - Needs `pyswisseph` for tithi, nakshatra and the Hindu month (masa: purnimanta for EN/HI/HR, amanta for TE) (`pip install pyswisseph`); without it they stay placeholders.
   - Cross-check: open the Drik Panchang URL the sheet prints for the city and day, save its times as JSON
     (example in `examples/kumbh-haridwar/inputs/`) and re-run with `--published that.json`. Must be ≤2 min.
3. **Watch the sources**: `python3 scripts/watch_list.py --group kumbh [--fetch --hours 36 --out OUT/watch]`
   lists tier 1 first; `--fetch` pulls the feeds into candidates. Also check the channel's X handles and page
   watches by hand (`references/sources.md`). Candidates are signals, never facts.
4. **Pick and verify the day's items** (usually 0-2 N1, plus any F1 alert): for each candidate, find the
   owner's own notice (tier 1), read it, copy the exact numbers and dates, note what is not announced. Write
   one sheet per post from `references/templates/news-sheet.yaml`. Drop what fails, with one line why.
5. **Day index + lint**:
   `python3 scripts/build_day.py OUT/<group>/<date> --skipped skipped.json --why ID="reason"`
   `python3 scripts/fact_sheet_lint.py OUT/<group>/<date>` (0 errors before hand-off). With beatpack
   installed, also `compose.py check-sheet --channel pilgrim-whatsapp --sheet <sheet>` (fact-sheet.md 7).
6. **Hand off**: tell the person the day folder, the holes list and the person checks in `day.yaml`. Then
   pilgrim-compose.

## Files
- `references/fact-sheet.md`: the hand-off format (shared with pilgrim-compose and pilgrim-check).
- `references/anchor-cities.yaml`: anchor city per channel and season (D59-PIL).
- `references/panchang.md`: the hybrid Panchang rules (D46-PIL, D53-PIL) and how each field is computed.
- `references/sources.md`: tiers, where the sources live, what counts as tier 1 per channel.
- `references/workflow.md`: the steps in detail, with a person-led and a feed-led path.
- `references/templates/news-sheet.yaml`: blank N1/F1 sheet with placeholders.
- `data/channels.json`: which temple lists serve which channel, name and deity maps, tithi rules.
- `data/lists/`: the temple lists (Ujjain JSON, Khatu Shyam table, Bihariji table; R6).
- `scripts/`: `panchang_day.py`, `watch_list.py`, `build_day.py`, `fact_sheet_lint.py`, `selftest.py`.
- `examples/kumbh-haridwar/`: worked example (Kumbh channel, Haridwar): `run.sh` rebuilds `out/`.

## Self-test
`python3 scripts/selftest.py` (with pyswisseph: full; without: the solar-only checks).
