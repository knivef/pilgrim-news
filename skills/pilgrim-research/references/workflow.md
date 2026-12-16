# pilgrim-research workflow, step by step

Two ways in. **Person-led**: someone names a channel and date ("tomorrow's Kumbh Panchang and news"). **Feed-led**:
the morning watch turns up candidates. Both end in the same day folder.

## 1. Pin the run
- `group`: one of kumbh, kashi-ayodhya-prayagraj, braj-khatu-shyam, mahakal-jyotirlingas, shirdi-nashik.
  Unclear? Ask one button MCQ (the five channels as options).
- `date`: default tomorrow in IST (the P1 posts by 7 am site time, D41-PIL b; build it the evening before).
- `out`: default `pilgrim-out/` in the working folder.

## 2. Panchang (P1), every day, every channel
```
python3 scripts/panchang_day.py --group <group> --date <YYYY-MM-DD> --out <out>
```
Then open the Drik URL printed in `almanac.cross_check.url`, copy sunrise, sunset, tithi end, nakshatra end,
Rahukaal and Abhijit (24-hour) into a JSON like `examples/kumbh-haridwar/inputs/published-drik-*.json`, and re-run
with `--published <file>`. `result: fail` = stop and find out why (wrong city, wrong day, a list typo).
Read `almanac.clashes`: each one is printed with the temple date and goes in front of the person.

## 3. Watch the sources
```
python3 scripts/watch_list.py --group <group>                                  # the list, tier 1 first
python3 scripts/watch_list.py --group <group> --fetch --hours 36 --out <out>/<group>/<date>/watch
```
Then, by hand: the tier-1 X handles and page watches in the list (no feed), and the temple's own daily posts
(Khatu Shyam shringar RSS, Shirdi programme). See `references/sources.md`.

## 4. Pick and verify
For each candidate, in this order:
1. Is it something a pilgrim plans by or acts on (date, time, place, count, closure, booking window)? No = skip.
2. Find the **owner's own** notice: temple trust, mela authority, district, police, railway zone, IMD, CM office.
   Read it. Copy numbers and dates exactly as printed (keep the original-language line in `notes`).
3. Owner's page not found or not readable: press may stand in only as `press-reporting-official` with
   `attribution.via` + `via_date`, and the post is held. Rumour, blog or one outlet alone = skip.
4. What does the notice leave out that a pilgrim will ask? Put it in `brief.not_known` (N1 prints it).
5. Format: within 48 h and urgent = F1 alert; planning news = N1; a list of steps = F3; a wrong post = FC.
6. Write the sheet from `references/templates/news-sheet.yaml` into `<out>/<group>/<date>/<ID>/fact-sheet.yaml`.
Dropped candidates go in a `skipped.json` with one line why (feeds `day.yaml`).

Daily load (E7): one P1 in the morning, at most one N1 at midday when nothing urgent is due, F1 any time.

## 5. Day index and lint
```
python3 scripts/build_day.py <out>/<group>/<date> --skipped skipped.json --why <ID>="reason"
python3 scripts/fact_sheet_lint.py <out>/<group>/<date>
```
0 errors before hand-off. Warnings for `as_of null` are expected until a person reads the sources. With beatpack:
`python3 ~/Claude/beatpack/skills/post-composer/scripts/compose.py check-sheet --home <home> --channel pilgrim-whatsapp --sheet <sheet>`.

## 6. Hand off
Report to the person: the day folder, each item and why, the clashes, the holes and the person checks from
`day.yaml`. They read the tier-1 pages and set `read_on`, `as_of` and (when satisfied) `check.status: checked`.
Then pilgrim-compose builds the posts; pilgrim-check gates them.
