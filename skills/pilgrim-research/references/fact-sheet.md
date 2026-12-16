# Fact sheet: the hand-off from pilgrim-research to pilgrim-compose and pilgrim-check

Status: **v1, frozen for PS2/PS3** (16 Dec 2026). Changes after this are additive only.

A fact sheet is **one checked fact (or one short set) for one post**, in no language. Every edition
(EN, HI Devanagari, HI Roman, TE) is built from the same sheet, so the facts cannot drift between
languages. pilgrim-research writes it; pilgrim-compose reads it; pilgrim-check re-checks it.

**Shape = beatpack `fact-sheet/1`, schema_version `"1.1"`**, byte-compatible with
`~/Claude/beatpack/shared/schemas/fact-sheet.schema.yaml`, so beatpack's `compose.py check-sheet`,
`almanac.py` and post-composer accept it unchanged. This file adds only the **pilgrim conventions**
on top (ids, tiers, placeholders, the Panchang block) and one small **day index** that lists the
day's sheets. Working example: `examples/kumbh-haridwar/` (run.sh rebuilds `out/`).

## 1. Where the files go

```
<out>/<group>/<YYYY-MM-DD>/
  day.yaml                       # day index (section 6): what was picked, skipped, clashes, holes
  <SHEET-ID>/fact-sheet.yaml     # one per post, beatpack fact-sheet/1
```

`<SHEET-ID>` is the folder name and the sheet `id` (same as beatpack's `posts/<ID>/` layout).
Pattern: `<GROUPCODE>-<YYYY>-<FORMAT>-<MMDD>[-<SLUG>]`, upper case, e.g. `KUMBH-2026-P1-1221`,
`KUMBH-2026-N1-1221-SNAN-DATES`.

## 2. Required fields (the schema's `required`)

| Field | Pilgrim value / rule |
|---|---|
| `schema` | `fact-sheet/1` |
| `schema_version` | `"1.1"` |
| `id` | as above |
| `topic` | `pilgrim` |
| `group` | channel id: `kumbh`, `kashi-ayodhya-prayagraj`, `braj-khatu-shyam`, `mahakal-jyotirlingas`, `shirdi-nashik` |
| `entities` | place ids, e.g. `[haridwar]` (beatpack topic glossary ids where they exist) |
| `kind` | fact kind: `panchang` for P1; news kinds `darshan-arrangement`, `travel-time`, `road-works`, `station-change`, `crowd-outlook`, `weather-outlook`, `snan-dates`; alert kinds as in the pack (`closure`, `timing-change`, …); `correction` |
| `brief.action` | plain-English working line (≤200 chars), never printed: what the reader should do or know |
| `facts[]` | 1-5 typed facts (`date`, `date-range`, `time`, `datetime`, `number`, `duration`, `place`, `text`, `status`). Leave `weekday` out (the engine computes it; if given it must be `Wednesday` form) |
| `sources[]` | ≥1; each `id`, `owner`, `tier`, `evidence` (+ `url`, `document`, `read_on`) |
| `check.status` | `candidate` or `unchecked` from this skill. **The skill never writes `checked`** (a person does) |
| `origin` | `person` (a person-led run), `signal-intake` (auto from feeds: status must stay `candidate`), `template` (P1 built from the almanac) |

Optional fields used by pilgrim: `network: pilgrim-whatsapp`, `format`, `slot`, `greeting_id`,
`attribution`, `link`, `as_of`, `valid_until`, `disputes`, `sample`, `notes`, `almanac`,
`reaction` (compose fills it if research leaves it out), `correction_of`/`wrong`/`right` (FC).

## 3. Pilgrim conventions

**Formats** (`format`, beatpack format id ↔ E7 code): `panchang` = P1, `news` = N1,
`alert-card` = F1, `checklist` = F3, `correction` = FC. Slots: P1 `morning`, N1 `midday`, F1 any.

**Tiers** (from `sources/pilgrim-sources-master.csv`, column `tier`): tier 1 = the owner's own
channel (temple trust, mela authority, district/state government, railway zone, IMD). Only tier 1
with `evidence: read-at-source` lets a sheet be published. Tier 2 press may stand in **only** as
`evidence: press-reporting-official` with `attribution.via` + `attribution.via_date` set (the
source line then says "as reported by …, <date>"). `press-only` or `signal-only` = draft at most.
`computed` = calculator output (P1 times); a person cross-checks it against one published panchang
for the same city within 2 minutes before the fact gate.

**Every fact carries a source and a date.** Each `facts[].source` names a `sources[].id`; every
source has a `url` **and** a `document` that includes the publication date ("press release,
14 Dec 2026"). `read_on` is the date a person actually opened the page (`null` until then).

**Never-link domains.** No `sources[].url` or `link.url` may be on `sources/do-not-use.md`
(e.g. shrigangasabha.org is hijacked). `scripts/fact_sheet_lint.py` checks this.

**`link`** is what the caption prints: the tier-1 fact page (`kind: fact-page`) or, when only the
home page is reliable, the owner's site (`kind: home-page`, printed as "Official site:"). Never a
press link.

**`as_of`**: ISO datetime with `+05:30` when the fact was last read at source. `null` prints as a
`[date]` placeholder and **blocks publishing**.

**`sample: true`** on every sheet until the user approves the channel for live posting. Compose and
check watermark every output SAMPLE - NOT FOR PUBLICATION.

## 4. Placeholders (never invent)

When a value, URL or date is not confirmed at tier 1, leave a visible hole; never guess.

| Hole | How to write it |
|---|---|
| Unknown fact value | `value: null`, `slot_hint: "<what goes here>"`, `confirmed: false` |
| Source page not found yet | `url: null`, `document: "PLACEHOLDER: <owner> notice for <what>"`, `evidence: signal-only` |
| Not read by a person | `read_on: null`, `as_of: null` |
| Known gap in the notice | `brief.not_known: "<what is not announced yet>"` (N1 prints a "not announced yet" line) |

Each hole is also listed in `day.yaml` → `holes` so the person sees them in one place.
A sheet with any hole stays `check.status: unchecked` (or `candidate`).

## 5. The Panchang sheet (P1)

Built by `scripts/panchang_day.py` (D46-PIL hybrid, D53-PIL). Same shape as beatpack's
`tools/fixtures/pilgrim/posts/KUMBH-2027-P1-0306/fact-sheet.yaml`, so beatpack's
`almanac.py` / composer reads it directly.

```yaml
kind: panchang
format: panchang
slot: morning
origin: template
facts: [{id: day, type: date, value: "2026-12-21"}]
sources:
  - {id: observance, owner: mahakaleshwar_calendar, tier: 1, evidence: read-at-source,
     url: "https://www.shrimahakaleshwar.mp.gov.in", document: "Shri Mahakaleshwar festival list, Samvat 2083", read_on: null}
  - {id: computed, owner: haridwar, tier: 1, evidence: computed, url: null,
     document: "computed for Haridwar 29.9457N 78.1642E, IST (pilgrim-research panchang_day.py)", read_on: null}
attribution: {owners: [mahakaleshwar_calendar]}
almanac:
  date: "2026-12-21"
  group: kumbh
  place: haridwar            # anchor city from references/anchor-cities.yaml (D59-PIL)
  place_glossary: haridwar
  season: null               # or the anchor-cities.yaml row {id, event, mark, status, estimate, source}; not confirmed = a hole
  observance:                # null on a day no temple list names -> weekday + deity line (D53 Q2)
    date: "2026-12-21"
    name: pradosh_vrat       # glossary id when the profile's name_map has it; else the raw string
    raw: "प्रदोष व्रत"
    deity: shiva
    list: mahakaleshwar
    owner: mahakaleshwar_calendar
    owner_short: mahakaleshwar_calendar
    link: "https://www.shrimahakaleshwar.mp.gov.in"
  weekday_line: {weekday: monday, deity: shiva}   # always present; compose uses it when observance is null
  fields:                    # 24-hour IST; end null = lasts past next sunrise
    tithi: {name: dwadashi, end: "HH:MM"}
    paksha: shukla           # shukla | krishna (tithi at sunrise)
    masa:                    # Hindu month at sunrise (PS4, additive). null names = placeholder (no pyswisseph)
      amanta: {name: margashirsha, adhika: false}       # TE edition
      purnimanta: {name: margashirsha, adhika: false}   # EN / HI / HR editions
      paksha: shukla
      editions: {amanta: [te], purnimanta: [en, hi, hr]}
    nakshatra: {name: ..., end: "HH:MM"}
    sunrise: "HH:MM"
    sunset: "HH:MM"
    rahukaal: {start: "HH:MM", end: "HH:MM"}
    muhurat: {name: abhijit, start: "HH:MM", end: "HH:MM"}
  computed_by: {tithi: swisseph, sunrise: solar, ...}   # which calculator gave each field
  cross_check:               # one published panchang for the same city and day
    source: "Drik Panchang, Haridwar"   # or PLACEHOLDER
    url: "https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1270351&date=21/12/2026"
    within_minutes: 2
    result: pass | fail | not-run
    diffs: {sunrise: 0, ...}
  clashes:                   # temple date vs computed observance; temple wins, logged (D53 Q3)
    - {list: mahakaleshwar, list_date: "...", computed_date: "...", name: ..., rule: "temple date printed (udaya tithi)"}
```

Names (`tithi.name`, `nakshatra.name`, `muhurat.name`, `deity`, `masa.*.name`) are lower-case glossary ids
(`pratipada` … `amavasya`, `purnima`; `ashwini` … `revati`; `chaitra`, `vaishakha`, `jyeshtha`, `ashadha`,
`shravana`, `bhadrapada`, `ashwin`, `kartika`, `margashirsha`, `pausha`, `magha`, `phalguna`). Compose prints
each edition's form: the **purnimanta** month for EN/HI/HR and the **amanta** month for TE (E7 §4.x). In krishna
paksha the two differ by one month (6 Mar 2027: Phalguna / Magha); in shukla paksha they are the same. An
`adhika: true` month prints with "Adhik" / "अधिक" / "అధిక" before the name.

## 6. The day index (`day.yaml`, pilgrim-research's own, `pilgrim-day/1`)

```yaml
schema: pilgrim-day/1
group: kumbh
date: "2026-12-21"
anchor_city: haridwar
built_at: "2026-12-16T21:30:00+05:30"
items:                       # in posting order; compose builds these
  - {id: KUMBH-2026-P1-1221, format: panchang, slot: morning, path: KUMBH-2026-P1-1221/fact-sheet.yaml,
     status: unchecked, why: "Daily P1 (D41-PIL b)"}
  - {id: KUMBH-2026-N1-1221-SNAN-DATES, format: news, slot: midday, path: ..., status: unchecked,
     why: "Tier-1 notice, planning news >48 h ahead"}
skipped:                     # candidates looked at and dropped, one line why
  - {title: "...", url: "...", why: "press-only, no tier-1 notice found"}
clashes: []                  # copied from the P1 sheet
holes:                       # every placeholder across the day's sheets
  - {sheet: KUMBH-2026-P1-1221, field: "sources.observance.read_on", note: "a person opens the Ujjain list"}
person_checks:               # the fact gate, for the person before compose output is posted
  - "Open each tier-1 URL; confirm the date and the value; set read_on and as_of."
  - "Cross-check P1 times against one published panchang for the city (±2 min)."
```

## 7. Validate

```
python3 skills/pilgrim-research/scripts/fact_sheet_lint.py <out>/<group>/<date>/
```

Checks: required fields and enums (the beatpack schema, in a no-dependency subset), facts→sources
links, tier-1 + read-at-source or press attribution for anything not `sample`, never-link domains,
weekday computed from the date, placeholders listed in `day.yaml`, `check.status` never `checked`
unless `checked_by_role` and `checked_at` are set. When beatpack is installed, also run
`python3 ~/Claude/beatpack/skills/post-composer/scripts/compose.py check-sheet <sheet>` (with the
pilgrim profile) for the glossary cross-checks.
