# F3 · EN · f3-en

**SAMPLE — NOT FOR PUBLICATION**

Channel: `Kumbh 2027–28 · English` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2027-AMRIT-01-EVE.yaml`

## Card
```
Har Har Gange
Haridwar, 6 Mar: 3 things to know
Bathing: [ghat name] · Roads: [route name] · Parking: [lot name]
As of 5 Mar, [6] pm IST · Sources: [mela administration], [police]
Send this to anyone going for the holy dip.
[QR]
```
Count: **39 words**, 179 code points. Cap 40 / 190. ✓

## Caption, as typed (paste this)
```
🗓️ *Haridwar Amrit Snan, Sat 6 Mar: 3 things*
1. Bathing: [ghat], from [time] IST
2. Roads: [route closed or diverted]
3. Parking: [lot], then [n] km on foot
> As of 5 Mar 2027, [time] IST · Sources: [Haridwar mela administration], [Haridwar police]
Official site: https://haridwarkumbh.uk.gov.in
Send this to anyone going for the holy dip.
```
340 characters as typed, line breaks counted: body 340 / 400, whole 340 / 400. Line 1: 40.

## Voice note
Script (posted first (D9); about 30 words):

> Har Har Gange. Haridwar, the sixth of March: three things to know. Bathing at [ghat]; [route] is closed; parking at [lot]. Send this to anyone going for the holy dip.

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only f3-en
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- WARN warn `licensed_photo`: needs: a licensed photo (never AI); renders without one
- 34 checks pass

## Notes
- Text: bulletins/examples.csv#f3-en + card-data/f3-en.json (E4/E5 with E6 fixes), unchanged unless a note says so.
- HOLD: every [slot] (ghat, route, lot, hour) is filled on 5 Mar by a person from the mela administration and Haridwar police notices; '2 things' if only 2 are confirmed, never pad (formats.md 1).
- Photo: card-data used Prismcast's photo/har-ki-pauri-1600.jpg (Whispyhistory, CC BY-SA 4.0); set card.background/image_credit to it before rendering. Never AI on F1/F3.
