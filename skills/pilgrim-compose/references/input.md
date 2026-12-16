# Input: the fact sheet (and the day index)

The contract is PS1's `skills/pilgrim-research/references/fact-sheet.md` (v1, frozen 16 Dec 2026):
**beatpack `fact-sheet/1`, schema_version "1.1"**, plus pilgrim conventions. If that file and this
summary differ, PS1's file wins.

## What compose reads

| Field | Compose uses it for |
|---|---|
| `group` | the channel: `kumbh`, `kashi-ayodhya-prayagraj`, `braj-khatu-shyam`, `mahakal-jyotirlingas`, `shirdi-nashik` → channel mark, greeting, share line, phrase set (`scripts/data/channels.json`) |
| `format` | `panchang` = P1, `news` = N1, `alert-card` = F1, `checklist` = F3, `correction` = FC. Null → choose (`formats.md` §1) |
| `kind` | the caption marker (🪔 🚆 🛕 🚌 🚧 👥 🌧️ 🕐 🎫 🗓️; ↩ for FC) and N1/F1 routing |
| `greeting_id` | which greeting, on groups with two (Ayodhya vs Kashi/Prayagraj; Braj vs Khatu) |
| `brief.action` | what the post must make the reader able to do (never printed) |
| `brief.context` | the one context line for EN/TE far readers |
| `brief.not_known` | N1/F1: the "not announced yet" line (`… अभी घोषित नहीं` / `… not out yet` / `… abhi ghoshit nahin` / `… ఇంకా ప్రకటించలేదు`) |
| `facts[]` | every number, date and time printed. Weekdays are computed from the date, never typed |
| `sources[]`, `attribution` | the source line: owners in order; `via` + `via_date` while press-reporting-official ("as reported by Amar Ujala (4 Dec 2026)") |
| `link` | the read-more line: `fact-page` → "Read more:" / `home-page` → "Official site:". Never a press link, never a shortener |
| `as_of` | the as-of stamp; `null` → `[date]` placeholder (one bracket per printed word on cards: `[d] [Mon] [yyyy]`) and the post can't publish |
| `check.status` | copied through. Anything but `checked` (set by a person) → SAMPLE, held |
| `sample` | `true` → SAMPLE watermark everywhere |
| `almanac` (P1) | date, anchor city, `observance` (temple-list festival; null → weekday line), `weekday_line`, `fields` (tithi, nakshatra, sunrise, sunset, rahukaal, muhurat; 24-hour IST), `cross_check`, `clashes` |
| `reaction` | optional preset of the block (stem + action ids); compose fills it from `reaction-block.md` if absent |
| `correction_of`, `wrong`, `right` | FC only |
| `disputes` | stated in the caption with both names; never hidden |

## P1 specifics

- `almanac.observance` present → occasion line `<festival> · <deity>`, source line names the list
  (`व्रत: महाकालेश्वर पंचांग · समय: गणना (हरिद्वार)`), voice note **yes** (D53-PIL).
- `observance: null` → weekday line (`सोमवार · भगवान शिव का दिन`), source line computed half only,
  voice note **no** (D53-PIL), unless the day is a snan day on the mela authority's list (then
  `पर्व: मेला प्रशासन`, voice yes).
- `cross_check.result` not `pass` → the post stays held; say so in the bundle notes.
- `clashes` → print the temple date (D53-PIL); add a bundle note for the monthly expert review.
- Times: 24-hour in the sheet; cards and captions print 12-hour with the edition's day word
  (`सुबह 6:38`, `6:38 am`, `ఉదయం 6:38`), EN labels IST in the caption.
- TE months: amanta (`మాఘ బహుళ త్రయోదశి` where HI says `फाल्गुन कृष्ण त्रयोदशी`). Check the sheet's
  month field or the cross-check page for both names.

## Day index (`day.yaml`, `pilgrim-day/1`)

Compose every `items[]` entry in order (P1 morning, N1 midday, F1 any time, F3 evening). Copy
`holes` and `person_checks` into the bundle report's notes. `skipped` items are not composed.

## Before PS1 sheets exist

Use beatpack's `shared/schemas/fact-sheet.schema.yaml` (same shape) or a sheet from
`~/Claude/beatpack/tools/fixtures/pilgrim/posts/`. The worked example's sheets are copies of those.
