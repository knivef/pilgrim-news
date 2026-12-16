# F3 · HI · f3-hi

**SAMPLE — NOT FOR PUBLICATION · needs native check**

Channel: `कुंभ 2027–28 · हिंदी` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2027-AMRIT-01-EVE.yaml`

## Card
```
हर हर गंगे
हरिद्वार, 6 मार्च: 3 बातें जान लें
स्नान: [घाट नाम] · रास्ता: [मार्ग नाम] · पार्किंग: [स्थल नाम]
5 मार्च, शाम [6] बजे तक की जानकारी · स्रोत: [मेला प्रशासन], [पुलिस]
जो स्नान को जा रहे हैं, उन तक पहुँचाएँ
[QR]
```
Count: **40 words**, 169 code points. Cap 40 / 175. ✓

## Caption, as typed (paste this)
```
🗓️ *हरिद्वार, 6 मार्च अमृत स्नान: 3 बातें*
1. स्नान: [घाट], [सुबह] [समय] बजे से
2. रास्ता: [कौन-सा मार्ग बंद या बदला]
3. पार्किंग: [पार्किंग स्थल], वहाँ से [n] किमी पैदल
> 5 मार्च 2027, [शाम समय] बजे तक की जानकारी · स्रोत: [मेला प्रशासन], [हरिद्वार पुलिस]
आधिकारिक साइट: https://haridwarkumbh.uk.gov.in
जो स्नान को जा रहे हैं, उन तक पहुँचाएँ
```
341 characters as typed, line breaks counted: body 341 / 400, whole 341 / 400. Line 1: 37.

## Voice note
Script (posted first (D9); about 27 words):

> हर हर गंगे। हरिद्वार, छह मार्च: तीन बातें जान लें। स्नान [घाट] पर; [मार्ग] बंद; पार्किंग [स्थल] पर। जो स्नान को जा रहे हैं, उन तक पहुँचाएँ।

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only f3-hi
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- WARN warn `licensed_photo`: needs: a licensed photo (never AI); renders without one
- 35 checks pass

## Notes
- Text: bulletins/examples.csv#f3-hi + card-data/f3-hi.json (E4/E5 with E6 fixes), unchanged unless a note says so.
- HOLD: every [slot] (ghat, route, lot, hour) is filled on 5 Mar by a person from the mela administration and Haridwar police notices; '2 things' if only 2 are confirmed, never pad (formats.md 1).
- Photo: card-data used Prismcast's photo/har-ki-pauri-1600.jpg (Whispyhistory, CC BY-SA 4.0); set card.background/image_credit to it before rendering. Never AI on F1/F3.
