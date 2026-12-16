# P1 · HR · p1-hr

**SAMPLE — NOT FOR PUBLICATION · needs native check**

Channel: `Kumbh 2027–28 · Hindi (Roman)` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2026-P1-1217/fact-sheet.yaml`

## Card
```
Har Har Gange
Panchang · Haridwar · 17 December 2026, Guruvar
Guruvar · Bhagwan Vishnu ka din
Tithi: Shukla Ashtami, raat 11:26 tak
Nakshatra: Purva Bhadrapada
Suryoday · Suryast: subah 7:07 · shaam 5:20
Rahukaal: dopahar 1:30–2:47
Abhijit muhurat: subah 11:53 – dopahar 12:34
Samay: ganana (Haridwar)
Jo snan ko ja rahe hain, un tak pahunchayein
[QR]
```
Count: **50 words**, 285 code points. Cap 52 / 325. ✓

Art label on the card: `AI chitra`

## Caption, as typed (paste this)
```
🪔 *Haridwar panchang, 17 December: Shukla Ashtami*
Margashirsh Shukla Ashtami raat 11:26 tak. Nakshatra Purva Bhadrapada dopahar 3:31 tak. Rahukaal dopahar 1:30–2:47. Abhijit muhurat subah 11:53 se dopahar 12:34 tak.
> Samay: Haridwar ke liye ganana
Jo snan ko ja rahe hain, un tak pahunchayein

*Guruvar ko aap kya karenge?* React karein 👇
🙏 Ghar par pooja karenge
👍 Rahukaal mein naya shubh kaam shuru nahin karenge
❤️ Daan karenge
😢 Is baar nahin kar payenge
```
461 characters as typed, line breaks counted: body 294 / 510, reaction block 165 / 170, whole 461 / 680. Line 1: 46.

## Voice note
The HI recording, unchanged (E4 §9).

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only p1-hr
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- all checks pass
- 43 checks pass

## Notes
- observance null (no temple list names 17 Dec; Masik Durgashtami is only on Drik, skipped by PS1) -> weekday line Thursday · Vishnu, computed source half only, no voice note (D53-PIL).
- Trim order step 1 applied on every edition: nakshatra end time moved from the card to the caption (HI card would be 53/52 with it).
- No hook from a tier-1 source -> no read-more link line (E7 4.10). Hindu month from the sheet's masa (PS4): Margashirsha shukla in both systems on 17 Dec (amanta = purnimanta in shukla paksha), printed at the start of the body as E7 7.1 does; TE would print the amanta name.
- Times: computed (Swiss Ephemeris) and cross-checked against Drik Panchang Haridwar within 1 min (cross_check: pass). as_of null -> held until a person sets it.
