# Daily Panchang (P1) data: the hybrid rules

Decisions: D41-PIL (b) daily morning Panchang on every channel, all 4 editions; D46-PIL hybrid source; D53-PIL
(Q1 anchor city, Q2 weekday line, Q3 clash, Q4 lists across sites, bihariji signal-only); D59-PIL anchor city
per season from a data file. Research: `panchang/R6-temple-panchang.md`. Format: E7 section 4
(`bulletins/formats-v2-panchang-news-reactions.md`).

## Two halves, two sources
| Half | Source | Printed as |
|---|---|---|
| Vrat / festival line | A temple's own list (R6): Ujjain Mahakaleshwar JSON, Khatu Shyam vrat table, (Bihariji = signal only) | "Festival: Shri <temple> temple calendar" |
| Times: tithi, nakshatra, sunrise, sunset, Rahukaal, muhurat | Computed for the channel's anchor city | "Times: computed for <city>, IST" |

No temple publishes a full daily panchang (R6), so the times are always computed.

## Which list serves which channel (`data/channels.json`)
| Channel | Lists, in order | Note |
|---|---|---|
| kumbh | mahakaleshwar | Pradosh and Masik Shivratri fall on the same tithi everywhere (D53 Q4) |
| kashi-ayodhya-prayagraj | khatu | Ekadashi/Dwadashi/Amavasya are the same across north India (R6) |
| braj-khatu-shyam | khatu, bihariji (signal) | bihariji.org is logged, never printed (D53 Q4) |
| mahakal-jyotirlingas | mahakaleshwar, khatu | |
| shirdi-nashik | khatu | Thursday = Sai Baba's day in the weekday line |

The first non-signal list that names the date sets the line. A second list naming the same day is logged in
`clashes` (with `printed_instead`), never printed. Lists cover to about Mar/Apr 2027 (Samvat 2083); reload
each year when the temples post the new Samvat table (R6 Gaps 3-4). The Khatu table was transcribed by eye from
the temple's image: a person checks it against the image once (`data/channels.json` → `lists.khatu.transcribed`).

## No-festival days (about 4 days in 5)
`almanac.observance: null`. Compose prints the weekday and its deity (E7 4.5): Sun Surya, Mon Shiva, Tue Hanuman,
Wed Ganesha, Thu Vishnu (Shirdi channel: Sai Baba), Fri Devi (Lakshmi), Sat Shani Dev. A vrat that only a
computation or a third-party panchang names (e.g. Drik's "Masik Durgashtami") does **not** fill the line (E7 4.5,
D53 Q2 default); list it under `skipped` in `day.yaml`.

## Anchor city
`references/anchor-cities.yaml`, looked up by channel and date (D59-PIL). Kumbh = Haridwar to 20 Apr 2027,
then Nashik. The city's lat/lon/tz and Drik Panchang geoname id are in the same file.

## How each field is computed (`scripts/panchang_day.py`)
- **Engine**: Swiss Ephemeris (`pyswisseph`, Moshier, no data files), Lahiri ayanamsa: the vedic-skills
  `gochar.py` conventions, but for any lat/lon (gochar.py is Delhi-only and has no sunrise or Rahukaal).
- **Sunrise / sunset**: `swe.rise_trans`, upper limb with refraction (as Drik prints). The NOAA solar formula
  (same as beatpack `almanac.solar`) runs too; the sheet records the difference (`second_calculator`).
- **Tithi**: the tithi at sunrise (udaya tithi) and its end time; `paksha` beside it. End after the next sunrise
  = `end: null`; after midnight = `end_day: "+1"`.
- **Nakshatra**: sidereal Moon at sunrise; end time as for tithi.
- **Masa (Hindu month) and paksha** (`fields.masa`, PS4): at sunrise, in both systems. **Amanta** (new moon to new
  moon) = the Sun's sidereal rashi at the opening new moon + 1 (Meena → Chaitra, Mesha → Vaishakha, … Kumbha →
  Phalguna); two new moons in one rashi = `adhika`. **Purnimanta** (purnima to purnima) = the same month in shukla
  paksha and one month ahead in krishna paksha; an adhika month runs new moon to new moon in both. EN/HI/HR print
  purnimanta, **TE prints amanta** (E7 §4.x: 6 Mar 2027 = "फाल्गुन कृष्ण" / "మాఘ బహుళ"). Kshaya months are not
  handled (none before 2123).
- **Rahukaal**: day (sunrise to sunset) / 8; the weekday's segment: Mon 2, Tue 7, Wed 5, Thu 6, Fri 4, Sat 3, Sun 8.
- **Muhurat**: Abhijit = the 8th of 15 day muhurtas (none on Wednesday); Shivratri days: Nishita = the 8th of 15
  night muhurtas.
- **gochar.py cross-check**: when found (`~/Claude/vedic-skills/tools/gochar.py`), its tithi at our sunrise
  must match ours (`second_calculator.gochar.result`).

## Clash check (D53 Q3)
For a list date, the computed rule in `data/channels.json` → `tithi_rules` must hold on that date in the anchor
city: Pradosh = trayodashi in Pradosh kaal (sunset to +144 min); Shivratri = Krishna chaturdashi at nishita;
Ekadashi/Dwadashi = at sunrise; Amavasya/Purnima = any time in daylight. If not, the script looks one day either
side, logs `{list_date, computed_date, rule}`, and **the temple date is printed**.

## Cross-check against a published panchang (E7 4.2)
Before the fact gate a person compares the computed times with one published panchang for the same city and day
(the sheet prints the Drik URL). Save them as JSON and re-run with `--published`; each difference is recorded and
the result must be `pass` (≤2 min). Verified on the worked example: Haridwar 17 and 21 Dec 2026, every time
within 1 minute of Drik (tithi and nakshatra end +1 min; sunrise, sunset, Rahukaal, Abhijit exact). Haridwar
6 Mar 2027 matches beatpack's E7 golden (tithi end 12:04 vs 12:03, Nishita 00:04-00:53 exact).
