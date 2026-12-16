# F1 · HR · f1-hr

**SAMPLE — NOT FOR PUBLICATION · needs native check**

Channel: `Kumbh 2027–28 · Hindi (Roman)` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2027-AMRIT-01.yaml`

## Card
```
Har Har Gange
Haridwar Ardh Kumbh 2027: 3 Amrit Snan note kar lein
6, 8 March · 14 April
[din] [maheena] [varsh] tak ki jankari · Srot: mela prashasan, PTI ke anusar
Jo snan ko ja rahe hain, un tak pahunchayein
[QR]
```
Count: **39 words**, 168 code points. Cap 40 / 190. ✓

## Caption, as typed (paste this)
```
🗓️ *Haridwar Amrit Snan: 6 aur 8 March, 14 April*
- 6 March 2027, Shanivar: Mahashivratri
- 8 March 2027, Somvar: Phalgun Amavasya
- 14 April 2027, Budhvar: Mesh Sankranti
> [tareekh] tak ki jankari · Srot: mela prashasan ki ghoshna, PTI ke anusar
Aadhikarik site: https://haridwarkumbh.uk.gov.in
Jo snan ko ja rahe hain, un tak pahunchayein
```
341 characters as typed, line breaks counted: body 341 / 420, whole 341 / 420. Line 1: 44.

## Voice note
The HI recording, unchanged (E4 §9).

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only f1-hr
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- WARN warn `licensed_photo`: needs: a licensed photo (never AI); renders without one
- 33 checks pass

## Notes
- Text: bulletins/examples.csv#f1-hr + card-data/f1-hr.json (E4/E5 with E6 fixes), unchanged unless a note says so.
- HOLD: press-only (mela administration as reported by PTI); the official snan page is unread (E4 Escalation 2). as_of is a [date] slot.
- Photo: card-data used Prismcast's photo/har-ki-pauri-1600.jpg (Whispyhistory, CC BY-SA 4.0); set card.background/image_credit to it before rendering. Never AI on F1/F3.
