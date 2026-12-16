# R6: Does each temple publish its own panchang? (D41-PIL source check)

Checked 2026-12-16 by hh-researcher. Full per-site data: [R6-temple-panchang.csv](/Users/kvn/.t3/projects/hedgehog/hq/research/R6-temple-panchang.csv). Saved evidence: `hq/research/R6-evidence/`.

## Bottom line

1. **No temple publishes a daily panchang.** None of the 16 sites gives a day-by-day page with tithi, nakshatra, sunrise/sunset, Rahukaal and muhurat. Sunrise, Rahukaal and nakshatra appear on no temple source at all. The part of D41-PIL that says "the source must be the temple's own panchang" cannot be met for those fields.
2. **Four sites publish a tithi-based calendar** that can feed the "vrat / festival of the day" line:
   - Ujjain (JSON, Samvat 2083)
   - Vrindavan, Banke Bihari (dated festival table to Mar 2027)
   - Khatu Shyam (yearly Ekadashi / Dwadashi / Amavasya table, an image)
   - Omkareshwar (tithi-based "Parva Panchang", undated)

   Nashik/Trimbakeshwar add mela event dates (Amrut Snan 2027) via the Kumbh authority NTKMA, with no tithis.
3. **Channel coverage: 0 of 5 can run a full daily Panchang from a temple source.** 2 of 5 (channel 3 Braj + Khatu Shyam, channel 4 Mahakal + jyotirlingas) can source the vrat/festival line from temple publications. Channel 1 has mela event dates only. Channels 2 and 5 have nothing usable.
4. **Even where a temple list exists it covers few days.** Rough estimate (inference): the Khatu and Bihariji lists name a vrat or festival on about one day in five. The other four days need a computed line.
5. **Dead and hijacked sources.** `shrigangasabha.org` (Haridwar) is hijacked with casino spam, and `shrikalaramsansthannashik.org` (Nashik) returns 404. Four more sites (Govardhan, Barsana, Prayagraj/Bade Hanuman, Kalaram) have no verifiable official site.

## Summary table

"Calendar" means a festival or vrat list with tithis, not a daily panchang. Fields: T = tithi, N = nakshatra, S = sunrise/sunset, R = Rahukaal, M = muhurat, F = festivals.

| Site (ch.) | Panchang? | Format / frequency | Language | Newest seen | T N S R M F | Machine-readable | Companion (aarti / darshan) |
|---|---|---|---|---|---|---|---|
| Haridwar (1) | no | Kumbh snan-dates page (JS app) | en | listed 16 Dec 2026, content unread | – – – – ~ F | no | no timetable; sunrise/sunset aarti; Ganga Sabha YouTube |
| Nashik (1;5) | NTKMA calendar only; Kalaram no | page, yearly | en/hi/mr | to 12 Sep 2027 | – – – – M F | partial | none (Kalaram site 404) |
| Ujjain (1;4) | **calendar only** | JSON API, yearly | hi | to 5 Apr 2027 (created 15 May 2026) | T – – – – F | **yes** | site timing page (JS); YouTube |
| Varanasi (2) | no | none | en/hi | n/a | – – – – – – | n/a | live darshan page; an "Aarti App" is linked (not opened) |
| Ayodhya (2) | no | none (RSS news only) | en/hi | n/a | – – – – – – | RSS (news) | not confirmed |
| Prayagraj (2) | no | stale (Maha Kumbh 2025) | en/hi | stale | – – – – – – | no | none |
| Mathura (3) | descriptions only | page, static | en/hi | Latest Updates: 10 Mar 2025 | – – – – – ~ | no | **aarti and mandir timing pages** (labels read 2024-25) |
| Vrindavan (3) | **calendar only, dated** | table, yearly | en | to 22 Mar 2027 | T – – – – F | **yes** | homepage darshan timings; YouTube live |
| Govardhan (3) | no site | – | – | – | – | – | none |
| Barsana (3) | no site | – | – | – | – | – | none |
| Khatu Shyam (3) | **calendar only** | image, yearly; daily RSS post | hi | table May 2026; post 16 Dec 2026 | T – – – – F | table no (image), posts yes | **daily shringar darshan post** |
| Omkareshwar (4) | **calendar only, undated** | table, permanent | en | no stamp | T – – – – F | yes (needs tithi-to-date) | **daily darshan and ritual timetable** on the same page |
| Somnath (4) | past events list | page | en | 21 Jun 2026 | – – – – – F | partial | darshan page JS-gated |
| Shirdi (5) | no (festival page empty) | – | en/hi/mr | – | – – – – – – | n/a | **daily programme page**; RSS |
| Trimbakeshwar (1;5) | descriptions only | page, static | en/mr/hi | no stamp | – – – – – ~ | no | **daily programme page** (one typo) |
| Shani Shingnapur (5) | descriptions only | page, static | en/mr | no stamp | – – – – – ~ | no | kakada aarti time in prose only |

`~` = described in prose, no dates.

## Per-site findings (all primary, read by me on 2026-12-16 unless marked)

**Ujjain: the strongest machine-readable source** (verified).
- The Mahakaleshwar Prabandh Samiti site (`https://www.shrimahakaleshwar.mp.gov.in/`) is a React app. Its backend serves `https://prod-api.mahakal.brainabove.net/public/api/v1/panchang` with no login.
- The endpoint returned 68 records: date, vaar, month, paksha, tithi, festival, Samvat 2083. Dates run from 19 Mar 2026 to 5 Apr 2027. Pradosh Vrat appears 18 times, Masik Shivratri 7 times, plus sawari, Gudi Padwa and adhik maas start.
- Every record's `updated_at` is 2026-05-15, so it was loaded once and not edited since.
- Caveats:
  - The vendor-hosted API is undocumented, and the page bundle itself still embeds a 2025 table.
  - I did not confirm that the live site displays the 2026-27 data.
  - It lists only ritual days, not every tithi.
- Copy saved: `R6-evidence/ujjain-mahakal-panchang-api-2026-12-16.json`.

**Vrindavan: dated, parseable, English** (verified).
- `https://bihariji.org/public/festivals.aspx` lists 25 festivals from 19 Mar 2026 to 22 Mar 2027. Each row has the Hindu month, paksha and tithi.
- The portal is run by the sewa adhikari Goswamis, not by the court-appointed committee, which has no site (R3b).
- Dates agree with the Khatu table for 18 Mar 2027 (Ekadashi) and 21 Mar 2027 (Holi).

**Khatu Shyam: a yearly vrat table, published as an image** (verified).
- The Shri Shyam Mandir Committee homepage carries a signed Samvat 2083 table: Shukla Ekadashi, Shukla Dwadashi and Amavasya for each month from Chaitra 2026 to Chaitra 2027 (adhik Jyeshtha included), plus 10 special festival dates.
- The file is `https://www.shrishyammandir.com/wp-content/uploads/2026/05/IMG_0252.JPG.jpeg`, a JPEG uploaded in May 2026.
- It must be transcribed by hand or OCR. I read it by eye, so a human should check the transcription. A copy is saved in `R6-evidence/`.
- The site also posts "भव्य श्रृंगार दर्शन – <date>" every morning (newest 16 Dec 2026, 03:15 UTC). It is in the RSS feed `https://www.shrishyammandir.com/feed/`. This daily post is the best companion in the whole set.

**Omkareshwar: the trust's own "Parva Panchang"** (verified).
- `https://shriomkareshwar.org/ParvaPanchang.aspx` is a permanent festival calendar by month, paksha and tithi. It has about 16 entries and no dates. It is in English.
- Turning it into dates needs a tithi converter.
- The same page carries the daily darshan and ritual timetable (Mangal arti 04:30 to Shayan darshan 22:30).

**Nashik and Trimbakeshwar: the Kumbh authority, not the temples** (verified).
- NTKMA's `https://simhasthamahakumbh.maharashtra.gov.in/snan-calendar` gives the Simhastha dates:
  - Dhwajarohan 31 Oct 2026
  - mela period from 15 Jun 2027
  - Nagar Pradakshina 29 Jul 2027
  - Amrut Snan 2 Aug, 31 Aug and 11 Sep 2027 in Nashik
  - Amrut Snan 12 Sep 2027 in Trimbakeshwar
- Kalaram has no working site. Trimbakeshwar and Shani Shingnapur describe their festivals in prose with no dates.
- Trimbakeshwar's daily programme (`/daily_programme`) is useful, but its evening puja row repeats the morning hours (07:00 to 08:30 AM), which looks like a typo.

**Shirdi.**
- The festivals page (`https://sai.org.in/en/festivals`) is titled "Upcoming Festivals" but shows no rows.
- The daily programme page (`https://sai.org.in/en/daily-programme`) is solid: open 04:45, Kakad aarti 05:00, darshan 06:20, midday aarti 11:30.

**Mathura (Janmasthan).**
- Festival text is descriptive and Latest Updates stops at 10 Mar 2025.
- The aarti and mandir timing tables carry 2024-25 season labels, so they need a check before use.

**Somnath.**
- `https://somnath.org/festivals` lists events held, with 21 Jun 2026 as the latest. `/events/` says "There are no events" and shows Lorem ipsum filler.
- It is not an upcoming calendar. The darshan page needs JavaScript and I did not read it.

**No site found:** Govardhan (Mukharvind / Daan Ghati), Barsana (the Radha Rani committee), Prayagraj (Bade Hanuman; the Mela authority's `kumbh.gov.in` still shows Maha Kumbh 2025). `barsana.com` is a "Coming Soon" placeholder and not the temple.

**Blocked / not readable:** none were blocked outright. Four were JS apps that plain `curl` cannot read: Haridwar's Kumbh snan page, Ujjain's site pages, Somnath's darshan page and Kashi's aarti details. The Kumbh authority and Kashi's app may hold more than I could read.

## Shared candidates

| Source | Covers | Why shareable |
|---|---|---|
| Ujjain JSON (Pradosh, Masik Shivratri, festival tithis) | channel 4 Shiva sites; also Trimbakeshwar | Pradosh and Masik Shivratri fall on the same tithi everywhere |
| Khatu Shyam table (Ekadashi, Dwadashi, Amavasya) | channels 2, 3, 4, 5 vrat days | Vrat tithis are the same across north India |
| Bihariji festival table | channel 3 Braj (Mathura, Vrindavan, Govardhan, Barsana) | it names Braj festivals such as Janmashtami, Radha Ashtami and Annakoot |
| NTKMA snan calendar | Nashik + Trimbakeshwar | one authority covers both |
| Kashi Vishwanath, a UP-wide panchang, Somnath for Gujarat | **not found**: Kashi and Somnath publish no panchang. I did not find a UP, MP or Uttarakhand state panchang either. | |

Outside the temple rule: the government's **Rashtriya Panchang** (IMD Positional Astronomy Centre, `packolkata.imd.gov.in`) offers Hindi and regional PDFs for 2026-27. I saw it only in search results and did not open it. It is the one official body that could supply sunrise, tithi and nakshatra, but it is not a temple source.

## Cross-checks (inference from temple data)

- **Match:** 18 Mar 2027 Ekadashi (Khatu = Bihariji). 21 Mar 2027 Holi (Khatu = Bihariji). 21 Dec 2026 Dwadashi (Khatu) = Pradosh (Ujjain, Shukla Dwadashi).
- **Mismatch:** Annakoot is 10 Nov 2026 in the Khatu table and 9 Nov 2026 in the Bihariji list. A tithi that straddles two dates likely explains it, which is the usual udaya-tithi question. Pick one rule and apply it.

## Coverage: how many of the 5 channels

| Channel | Sites | Temple source for the vrat/festival line? | Daily fields from a temple? |
|---|---|---|---|
| 1 Kumbh | Haridwar, Nashik, Ujjain, Trimbakeshwar | event dates only (NTKMA, Haridwar Kumbh page); Ujjain JSON covers Ujjain | no |
| 2 Kashi, Ayodhya, Prayagraj | Varanasi, Ayodhya, Prayagraj | **none** | no |
| 3 Braj + Khatu Shyam | Mathura, Vrindavan, Govardhan, Barsana, Khatu | **yes** (Bihariji table, Khatu table); companion: Khatu daily shringar post | no |
| 4 Mahakal + jyotirlingas | Ujjain, Omkareshwar, Somnath | **yes** (Ujjain JSON, Omkareshwar list); Somnath none | no |
| 5 Shirdi + Nashik | Shirdi, Nashik, Trimbakeshwar, Shani | **none** (NTKMA events only) | no |

Result: **0 of 5** channels get a full daily Panchang from a temple source. **2 of 5** (3 and 4) can source the vrat/festival line from temples. **1 of 5** (channel 1) has mela dates only. **2 of 5** (2 and 5) have nothing.

## Aarti / darshan companions that work now

- **Machine-readable or daily:** Khatu Shyam's daily shringar post (RSS), Shirdi's daily programme page (plus its RSS), Omkareshwar's timetable and Trimbakeshwar's daily programme.
- **Static timetables:** Mathura Janmasthan (aarti and mandir timing, labels stale) and Banke Bihari (homepage, summer and winter).
- **YouTube live feeds** exist for Kashi, Ujjain, Somnath, Haridwar and others (R3a to R3d).
- Do not link Kashi's third-party booking partners, and do not mention the unofficial booking apps for Shani Shingnapur (shanidev.com says the Devasthan authorises none).

## Warnings (new this run; add to the R3 lists)

- `shrigangasabha.org`: hijacked with Czech and Slovak casino spam on the home page (16 Dec 2026). Real Ganga Sabha pages (Aarti Booking, News) sit behind it. Do not cite or link it.
- `shrikalaramsansthannashik.org`: a government tourism listing names it (per a search snippet) but it returns 404. Treat Kalaram as having no verified site.
- `barsana.com`: a "Coming Soon" placeholder, not the temple.
- `prod-api.mahakal.brainabove.net`: the real backend of the official Mahakal site, but vendor-hosted and undocumented.

## Gaps and open points

1. **Decision needed from the PM or user: what does D41-PIL mean for the astronomical fields?** No temple publishes sunrise, Rahukaal, nakshatra or muhurat. Options for the PM to put to the user:
   - **Hybrid (my suggestion):** the temple list sets the vrat/festival line and wins any date clash. Tithi, nakshatra, sunrise, Rahukaal and muhurat are computed per city with the Swiss Ephemeris tool in the vedic-skills plugin (`gochar.py`). Each post's source line says "tithi/vrat per <temple>; times computed".
   - **Rashtriya Panchang for the numbers:** a government source, but it is not a temple's own and covers no location-specific Rahukaal.
   - **Drop the fields** the temples do not publish.
2. **Udaya-tithi rule.** The Annakoot date shows the sources can differ by a day. Pick one rule (tithi at local sunrise) and one reviewer, such as the pandit/expert agent.
3. **Transcription.** The Khatu image needs a second check. Re-check each year when the new Samvat table is posted (the next one should appear around Chaitra 2027).
4. **Ujjain API risk.** Ask the temple whether the endpoint is meant for public use, or accept that it may break. Keep a saved copy (done).
5. **Unread pages.** The Haridwar Kumbh snan-and-events page, the Kashi aarti timings and the Somnath darshan page need a browser (JS). Magh Mela 2027 dates for Prayagraj are secondary only. Govardhan and Barsana need an on-ground contact (committee phone).
6. **Not searched:** whether the Banke Bihari court-appointed committee, Mukharvind or Daan Ghati have any WhatsApp or Facebook page with festival posts. I only checked websites.

## Sources (all checked 2026-12-16)

| Claim | URL | Mark |
|---|---|---|
| Ujjain panchang JSON, 68 records | https://prod-api.mahakal.brainabove.net/public/api/v1/panchang | verified (read) |
| Mahakal site is a React shell | https://www.shrimahakaleshwar.mp.gov.in/ | verified |
| Bihariji festival table | https://bihariji.org/public/festivals.aspx | verified |
| Khatu Shyam homepage, feed, table image | https://www.shrishyammandir.com/ ; https://www.shrishyammandir.com/feed/ ; https://www.shrishyammandir.com/wp-content/uploads/2026/05/IMG_0252.JPG.jpeg | verified |
| Omkareshwar Parva Panchang | https://shriomkareshwar.org/ParvaPanchang.aspx | verified |
| NTKMA snan calendar | https://simhasthamahakumbh.maharashtra.gov.in/snan-calendar | verified |
| Haridwar Kumbh sitemap | https://haridwarkumbh.uk.gov.in/sitemap.xml | verified (sitemap only) |
| Somnath festivals and events | https://somnath.org/festivals ; https://somnath.org/events/ | verified |
| Shirdi festivals (empty) and daily programme | https://sai.org.in/en/festivals ; https://sai.org.in/en/daily-programme | verified |
| Trimbakeshwar festivals and daily programme | https://trimbakeshwartrust.com/festivals ; https://trimbakeshwartrust.com/daily_programme | verified |
| Shani Shingnapur festivals | https://www.shanidev.com/festivals-occasions/ | verified |
| Mathura Janmasthan festivals, aarti, latest | https://www.shrikrishnajanmasthan.com/festivals-e.php ; /aartitiming-e.php ; /latest-e.php | verified |
| Kashi Vishwanath portal | https://shrikashivishwanath.org/ ; /notification ; /online/live_darshan | verified |
| Ayodhya trust site | https://srjbtkshetra.org/ ; /main-temple/ ; /featured-news/ | verified |
| Prayagraj stale bathing dates | https://kumbh.gov.in/en/bathingdates | verified |
| Ganga Sabha aarti at sunrise and sunset | https://utsav.gov.in/view-darshan/haridwar-ganga-aarti | verified (govt page) |
| Ganga Sabha domain hijacked | https://shrigangasabha.org/ | verified (read) |
| Kalaram site name | via web search snippet only | secondary; domain returns 404 |
| Magh Mela 2027 dates | search snippet of incredibleindia.gov.in | secondary, not opened |
| Rashtriya Panchang | https://packolkata.imd.gov.in/ | secondary (search results only) |
