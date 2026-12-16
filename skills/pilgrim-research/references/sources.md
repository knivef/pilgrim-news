# Sources: where they live and what counts

All in the repo's `sources/` (422 rows, 14 Dec 2026): `pilgrim-sources-master.csv`, one CSV per channel in
`sources/by-channel/` (+ `shared.csv`), feeds as OPML (`pilgrim-feeds.opml`), and **`do-not-use.md`** (never
link, never cite).

## Tiers (column `Tier`)
| Tier | What | Use |
|---|---|---|
| 1 Official | Temple trust or committee, mela authority, district administration, police, government press office, railway zone, state transport, IMD/NDMA, CM office | The only source a published fact rests on (`read-at-source`). |
| 2 Regional press | Dainik Jagran, Amar Ujala, Bhaskar, Naidunia, TOI city feeds, Google News queries | Speed. Points to tier 1; stands in only as dated `press-reporting-official` and the post is held. |
| 3 Signal | Aggregators, YouTube aarti channels, fan sites, bihariji.org's Panchang line | Early warning only. Never a source line. |

## Access methods
`RSS/Atom feed` and `Google News RSS` → `scripts/watch_list.py --fetch`. `Page watch (no feed)`, `X handle`,
`YouTube` → by hand (or beatpack source-scout). Status `verified` rows only for the fetch.

## Not in the registry yet
A tier-1 account found during research (e.g. the Uttarakhand CM Office, `@ukcmo`, used in the worked example)
goes on the sheet with `registry_id: null` and a note; add it with beatpack source-scout's one-row "add this
source" path, or a new row in the channel CSV, before it becomes routine.

## Known source facts that save time (R6, research files)
- Haridwar Kumbh site `haridwarkumbh.uk.gov.in` is a JS app: snan dates and traffic pages load by script, no
  feed. Read it in a browser. `shrigangasabha.org` is hijacked: never link.
- Haridwar district `haridwar.nic.in` news feed returns 500; newest mela-unrelated items Oct 2026.
- Ujjain temple panchang API: `prod-api.mahakal.brainabove.net/public/api/v1/panchang` (undocumented vendor
  API; copy in `data/lists/`).
- Khatu Shyam daily shringar post: `https://www.shrishyammandir.com/feed/`.
- Nashik Simhastha dates: `simhasthamahakumbh.maharashtra.gov.in/snan-calendar`.
