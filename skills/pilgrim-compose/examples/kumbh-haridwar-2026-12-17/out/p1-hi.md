# P1 · HI · p1-hi

**SAMPLE — NOT FOR PUBLICATION · needs native check**

Channel: `कुंभ 2027–28 · हिंदी` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2026-P1-1217/fact-sheet.yaml`

## Card
```
हर हर गंगे
पंचांग · हरिद्वार · 17 दिसंबर 2026, गुरुवार
गुरुवार · भगवान विष्णु का दिन
तिथि: शुक्ल अष्टमी, रात 11:26 तक
नक्षत्र: पूर्व भाद्रपद
सूर्योदय · सूर्यास्त: सुबह 7:07 · शाम 5:20
राहुकाल: दोपहर 1:30–2:47
अभिजित मुहूर्त: सुबह 11:53 – दोपहर 12:34
समय: गणना (हरिद्वार)
जो स्नान को जा रहे हैं, उन तक पहुँचाएँ
[QR]
```
Count: **50 words**, 248 code points. Cap 52 / 275. ✓

Art label on the card: `AI चित्र`

## Caption, as typed (paste this)
```
🪔 *हरिद्वार पंचांग, 17 दिसंबर: शुक्ल अष्टमी*
मार्गशीर्ष शुक्ल अष्टमी रात 11:26 तक। नक्षत्र पूर्व भाद्रपद दोपहर 3:31 तक। राहुकाल दोपहर 1:30–2:47। अभिजित मुहूर्त सुबह 11:53 से दोपहर 12:34 तक।
> समय: हरिद्वार के लिए गणना
जो स्नान को जा रहे हैं, उन तक पहुँचाएँ

*गुरुवार को आप क्या करेंगे?* रिएक्ट करें 👇
🙏 घर पर पूजा करेंगे
👍 राहुकाल में नया शुभ काम शुरू नहीं करेंगे
❤️ दान करेंगे
😢 इस बार नहीं कर पाएँगे
```
401 characters as typed, line breaks counted: body 256 / 480, reaction block 143 / 160, whole 401 / 640. Line 1: 40.

## Voice note
None: P1 gets a voice note only on festival and snan days (D53-PIL).

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only p1-hi
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- all checks pass
- 41 checks pass

## Notes
- observance null (no temple list names 17 Dec; Masik Durgashtami is only on Drik, skipped by PS1) -> weekday line Thursday · Vishnu, computed source half only, no voice note (D53-PIL).
- Trim order step 1 applied on every edition: nakshatra end time moved from the card to the caption (HI card would be 53/52 with it).
- No hook from a tier-1 source -> no read-more link line (E7 4.10). Hindu month from the sheet's masa (PS4): Margashirsha shukla in both systems on 17 Dec (amanta = purnimanta in shukla paksha), printed at the start of the body as E7 7.1 does; TE would print the amanta name.
- Times: computed (Swiss Ephemeris) and cross-checked against Drik Panchang Haridwar within 1 min (cross_check: pass). as_of null -> held until a person sets it.
