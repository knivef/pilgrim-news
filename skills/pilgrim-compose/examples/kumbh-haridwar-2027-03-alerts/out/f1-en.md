# F1 · EN · f1-en

**SAMPLE — NOT FOR PUBLICATION**

Channel: `Kumbh 2027–28 · English` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2027-AMRIT-01.yaml`

## Card
```
Har Har Gange
Haridwar Ardh Kumbh 2027: note the 3 Amrit Snan days
6, 8 Mar · 14 Apr
As of [d] [Mon] [yyyy] · Source: mela administration, as reported by PTI
Send this to anyone going for the holy dip.
[QR]
```
Count: **39 words**, 159 code points. Cap 40 / 190. ✓

## Caption, as typed (paste this)
```
🗓️ *Haridwar Amrit Snan: 6 & 8 Mar, 14 Apr*
- Sat 6 Mar 2027: Mahashivratri
- Mon 8 Mar 2027: Phalgun Amavasya
- Wed 14 Apr 2027: Mesh Sankranti
These are the main bathing days of the Ardh Kumbh at Haridwar, Uttarakhand.
> As of [date] · Source: Haridwar mela administration, as reported by PTI
Official site: https://haridwarkumbh.uk.gov.in
Send this to anyone going for the holy dip.
```
385 characters as typed, line breaks counted: body 385 / 400, whole 385 / 400. Line 1: 38.

## Voice note
Script (posted first (D9); about 34 words):

> Har Har Gange. Haridwar Ardh Kumbh twenty twenty-seven: note the three Amrit Snan days. The sixth and eighth of March, and the fourteenth of April. Send this to anyone going for the holy dip.

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only f1-en
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- WARN warn `licensed_photo`: needs: a licensed photo (never AI); renders without one
- 34 checks pass

## Notes
- Text: bulletins/examples.csv#f1-en + card-data/f1-en.json (E4/E5 with E6 fixes), unchanged unless a note says so.
- HOLD: press-only (mela administration as reported by PTI); the official snan page is unread (E4 Escalation 2). as_of is a [date] slot.
- Photo: card-data used Prismcast's photo/har-ki-pauri-1600.jpg (Whispyhistory, CC BY-SA 4.0); set card.background/image_credit to it before rendering. Never AI on F1/F3.
