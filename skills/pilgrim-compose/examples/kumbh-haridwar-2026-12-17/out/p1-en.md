# P1 · EN · p1-en

**SAMPLE — NOT FOR PUBLICATION**

Channel: `Kumbh 2027–28 · English` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2026-P1-1217/fact-sheet.yaml`

## Card
```
Har Har Gange
Panchang · Haridwar · Thu 17 Dec 2026
Thursday · Lord Vishnu's day
Tithi: Shukla Ashtami till 11:26 pm
Nakshatra: Purva Bhadrapada
Sunrise · Sunset: 7:07 am · 5:20 pm
Rahu Kaal: 1:30–2:47 pm
Abhijit Muhurta: 11:53 am – 12:34 pm
Times: computed, Haridwar
Send this to anyone going for the holy dip.
[QR]
```
Count: **50 words**, 250 code points. Cap 52 / 285. ✓

Art label on the card: `AI image`

## Caption, as typed (paste this)
```
🪔 *Haridwar panchang, Thu 17 Dec: Shukla Ashtami*
Margashirsha Shukla Ashtami till 11:26 pm IST; Nakshatra Purva Bhadrapada till 3:31 pm. Rahu Kaal (no new auspicious work, by custom): 1:30–2:47 pm. Abhijit Muhurta, the day's auspicious window: 11:53 am–12:34 pm. Thursday is Lord Vishnu's day.
> Times: computed for Haridwar, IST
Send this to anyone going for the holy dip.

*Your plan for Thursday?* React 👇
🙏 Do puja at home
👍 Keep Rahu Kaal free of new work
❤️ Give daan (charity)
😢 Can't this time
```
502 characters as typed, line breaks counted: body 374 / 480, reaction block 126 / 160, whole 502 / 640. Line 1: 45.

## Voice note
None: P1 gets a voice note only on festival and snan days (D53-PIL).

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only p1-en
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- all checks pass
- 41 checks pass

## Notes
- observance null (no temple list names 17 Dec; Masik Durgashtami is only on Drik, skipped by PS1) -> weekday line Thursday · Vishnu, computed source half only, no voice note (D53-PIL).
- Trim order step 1 applied on every edition: nakshatra end time moved from the card to the caption (HI card would be 53/52 with it).
- No hook from a tier-1 source -> no read-more link line (E7 4.10). Hindu month from the sheet's masa (PS4): Margashirsha shukla in both systems on 17 Dec (amanta = purnimanta in shukla paksha), printed at the start of the body as E7 7.1 does; TE would print the amanta name.
- Times: computed (Swiss Ephemeris) and cross-checked against Drik Panchang Haridwar within 1 min (cross_check: pass). as_of null -> held until a person sets it.
