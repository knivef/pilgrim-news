# Pilgrim channels: source lists

Built 14 Dec 2026 from five research passes plus a teammate's list, de-duplicated.

## Numbers
- HQ research (R3a-e + R4): 426 rows → 401 unique (25 duplicates merged).
- Teammate: 93 rows → 61 duplicates of HQ rows, 11 overlapping Google News queries (HQ query kept), 21 new rows added.
- Master: **422 unique sources**: 72 on both lists, 329 HQ only, 21 teammate only.
- Per group: Kumbh 104 · Kashi–Ayodhya–Prayagraj 69 · Braj and Khatu Shyam 75 · Mahakal 79 · Shirdi–Nashik 81 · Shared 96 (a source serving two groups appears in both tabs).

## Labels
- **Tier:** 1 Official (the truth) · 2 Regional press (speed) · 3 Signal (early warning).
- **Category:** Temple trust or committee · Mela authority · District administration · Police · Development or civic body · Government press office · Tourism · Railways · State transport · Weather and alerts · Newspaper · Google News search · Live darshan or YouTube.
- **Access method:** RSS/Atom feed · Google News RSS · Page watch (no feed) · X handle · YouTube · Reference / manual.
- **Status:** verified · stale (newest item > 90 days) · unverified · url to confirm · dead.
- **Found by:** HQ · Teammate · Both.

## What the comparison found
Teammate right, HQ missed:
1. **Dainik Jagran and Naidunia do publish city RSS** (`rss.jagran.com/local/...`, `rss.jagran.com/naidunia/...`). R3e said they don't. PM re-fetched all of them on 14 Dec: Haridwar, Varanasi (`varanasi-city`, not `varanasi`, which is stale), Ayodhya, Prayagraj (`allahabad-city` is stale since 2023), Mathura, Ujjain, Khandwa, Indore all current. Added.
2. **Times of India city feeds** (English): Varanasi `3947071`, Allahabad `3947060` verified. Nashik, Dehradun, Agra and Indore IDs not on TOI's RSS page: `url to confirm`.
3. **Religion/spiritual section feeds**: Bhaskar religion and Naidunia spiritual verified; Hindustan spiritual URL not given.
4. Handles HQ didn't have: @mathurapolice, @SikarPolice, @varanasipolice (all unverified, need an official-site link).

HQ found, teammate missed:
1. **Trimbakeshwar temple closed to devotees 5 Dec 2026 – 31 Jan 2027** (Collector's order, 2 Dec, cited on the Trust site).
2. **Official Nashik Simhastha dates**: 31 Oct 2026 – 24 Jul 2028; Amrut Snan 2 Aug, 31 Aug, 11 Sep 2027 (Nashik), 12 Sep 2027 (Trimbakeshwar).
3. **Shri Shyam Mandir site is verified**: utsav.gov.in (Govt of India) lists it. The teammate marked it unconfirmed.
4. **Weather that works from inside India**: IMD city JSON (13 stations), district nowcast/warnings, NDMA Sachet; PIB regional feeds for all six states.
5. **Live darshan YouTube Atom feeds** (Ram Mandir, Kashi Vishwanath, Mahakal, Omkareshwar, Somnath, Khatu Shyam, Banke Bihari).
6. **A do-not-use list**: about 30 fake or look-alike domains (Mahakal, Shirdi, Banke Bihari, Khatu Shyam, Simhastha). See `do-not-use.md`.

Disagreements to settle:
- **Banke Bihari**: both lists have `bihariji.org`, the Goswami sevayat side. The court-appointed committee that runs the temple has no site or handle found. Kept as unverified.
- **Unreachable sites**: the teammate's server is outside India and can't reach many government sites; HQ reached Mahakaleshwar, Haridwar Kumbh and others. A small fetcher inside India fixes most "not reachable" rows.
- **Auto-posting**: the teammate's pipeline has the AI pick and write posts. The launch guide's rules 1 and 5 say a person checks every date and presses publish.

## Still to do
Scout re-check of every URL; confirm X handles by an official-site link; TOI IDs; Magh Mela 2027 and Simhastha 2028 official sources; Banke Bihari committee.
