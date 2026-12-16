# N1 · EN · n1-en

**SAMPLE — NOT FOR PUBLICATION**

Channel: `Kashi–Ayodhya–Prayagraj · English` (channel mark, top label, not counted) · group `kashi-ayodhya-prayagraj`
Fact sheet: `fact-sheet.N1.yaml`

## Card
```
Har Har Mahadev
Magh Mela: Prayagraj Express moves to Subedarganj from 13 Jan
13 Jan – 8 Mar
As of [d] [Mon] [yyyy] · Source: North Central Railway, as reported by Amar Ujala
Send this to family planning the trip.
[QR]
```
Count: **38 words**, 172 code points. Cap 40 / 190. ✓

## Caption, as typed (paste this)
```
🚆 *Magh Mela: Prayagraj Express at Subedarganj from 13 Jan*
- 12417 to New Delhi: leaves Subedarganj 10:15 pm IST, 14 Jan–8 Mar 2027
- 12418 from New Delhi: ends at Subedarganj 6:55 am IST, 13 Jan–7 Mar 2027
Subedarganj is in Prayagraj city. 72 mela specials will also run; numbers, times not out yet.
> As of [date] · Source: North Central Railway, as reported by Amar Ujala (4 Dec 2026)
Official site: https://ncr.indianrailways.gov.in
Send this to family planning the trip.

*Travelling for the Magh Mela?* React 👇
👍 Board at Subedarganj
🙏 Bathe at the Sangam
❤️ Take elders along
😢 Can't go this time
```
604 characters as typed, line breaks counted: body 476 / 480, reaction block 126 / 160, whole 604 / 640. Line 1: 55.

## Voice note
Script (posted first (D9); about 28 words):

> Har Har Mahadev. Magh Mela: the Prayagraj Express moves to Subedarganj, from the thirteenth of January to the eighth of March. Send this to family planning the trip.

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only n1-en
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- WARN warn `card_source_chars`: 81 of 80 (N1 may wrap, E7 5.6)
- WARN warn `licensed_photo`: needs: a licensed photo (never AI); renders without one
- WARN warn `line1_length`: 55 (target ≈40; place and date lead if it wraps)
- 41 checks pass

## Notes
- HOLD: press-only (Amar Ujala via HinduTone; 72 specials via Curly Tales). Posts only after a person reads the NCR notice (E7 5.4).
- Photo: needs a licensed photo from the I1 library (never AI); the example renders without one.
- E8: the card headline and caption line 1 carry the start date (13 Jan); text as in E7/E8 §7.2.
