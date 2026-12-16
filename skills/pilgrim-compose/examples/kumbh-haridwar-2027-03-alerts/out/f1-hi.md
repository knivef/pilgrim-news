# F1 · HI · f1-hi

**SAMPLE — NOT FOR PUBLICATION · needs native check**

Channel: `कुंभ 2027–28 · हिंदी` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2027-AMRIT-01.yaml`

## Card
```
हर हर गंगे
हरिद्वार अर्धकुंभ 2027: 3 अमृत स्नान नोट कर लें
6, 8 मार्च · 14 अप्रैल
[दिन] [महीना] [वर्ष] तक की जानकारी · स्रोत: मेला प्रशासन, PTI के अनुसार
जो स्नान को जा रहे हैं, उन तक पहुँचाएँ
[QR]
```
Count: **38 words**, 151 code points. Cap 40 / 175. ✓

## Caption, as typed (paste this)
```
🗓️ *हरिद्वार अमृत स्नान: 6 और 8 मार्च, 14 अप्रैल*
- 6 मार्च 2027, शनिवार: महाशिवरात्रि
- 8 मार्च 2027, सोमवार: फाल्गुन अमावस्या
- 14 अप्रैल 2027, बुधवार: मेष संक्रांति
> [तारीख] तक की जानकारी · स्रोत: मेला प्रशासन की घोषणा, PTI के अनुसार
आधिकारिक साइट: https://haridwarkumbh.uk.gov.in
जो स्नान को जा रहे हैं, उन तक पहुँचाएँ
```
323 characters as typed, line breaks counted: body 323 / 400, whole 323 / 400. Line 1: 44.

## Voice note
Script (posted first (D9); about 30 words):

> हर हर गंगे। हरिद्वार अर्धकुंभ दो हज़ार सत्ताईस: तीन अमृत स्नान नोट कर लें। छह और आठ मार्च, और चौदह अप्रैल। जो स्नान को जा रहे हैं, उन तक पहुँचाएँ।

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only f1-hi
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- WARN warn `licensed_photo`: needs: a licensed photo (never AI); renders without one
- 35 checks pass

## Notes
- Text: bulletins/examples.csv#f1-hi + card-data/f1-hi.json (E4/E5 with E6 fixes), unchanged unless a note says so.
- HOLD: press-only (mela administration as reported by PTI); the official snan page is unread (E4 Escalation 2). as_of is a [date] slot.
- Photo: card-data used Prismcast's photo/har-ki-pauri-1600.jpg (Whispyhistory, CC BY-SA 4.0); set card.background/image_credit to it before rendering. Never AI on F1/F3.
