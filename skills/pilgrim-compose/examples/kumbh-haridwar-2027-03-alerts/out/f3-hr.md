# F3 · HR · f3-hr

**SAMPLE — NOT FOR PUBLICATION · needs native check**

Channel: `Kumbh 2027–28 · Hindi (Roman)` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2027-AMRIT-01-EVE.yaml`

## Card
```
Har Har Gange
Haridwar, 6 March: 3 batein jaan lein
Snan: [ghat naam] · Rasta: [marg naam] · Parking: [sthal naam]
5 March, shaam [6] baje tak ki jankari · Srot: [mela prashasan], [police]
Jo snan ko ja rahe hain, un tak pahunchayein
[QR]
```
Count: **40 words**, 188 code points. Cap 40 / 190. ✓

## Caption, as typed (paste this)
```
🗓️ *Haridwar, 6 March Amrit Snan: 3 batein*
1. Snan: [ghat], [subah] [samay] baje se
2. Rasta: [kaun-sa marg band ya badla]
3. Parking: [parking sthal], vahan se [n] km paidal
> 5 March 2027, [shaam samay] baje tak ki jankari · Srot: [mela prashasan], [Haridwar police]
Aadhikarik site: https://haridwarkumbh.uk.gov.in
Jo snan ko ja rahe hain, un tak pahunchayein
```
363 characters as typed, line breaks counted: body 363 / 420, whole 363 / 420. Line 1: 38.

## Voice note
The HI recording, unchanged (E4 §9).

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only f3-hr
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- WARN warn `licensed_photo`: needs: a licensed photo (never AI); renders without one
- 33 checks pass

## Notes
- Text: bulletins/examples.csv#f3-hr + card-data/f3-hr.json (E4/E5 with E6 fixes), unchanged unless a note says so.
- HOLD: every [slot] (ghat, route, lot, hour) is filled on 5 Mar by a person from the mela administration and Haridwar police notices; '2 things' if only 2 are confirmed, never pad (formats.md 1).
- Photo: card-data used Prismcast's photo/har-ki-pauri-1600.jpg (Whispyhistory, CC BY-SA 4.0); set card.background/image_credit to it before rendering. Never AI on F1/F3.
