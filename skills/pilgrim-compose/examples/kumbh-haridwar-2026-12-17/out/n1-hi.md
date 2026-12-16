# N1 · HI · n1-hi

**SAMPLE — NOT FOR PUBLICATION · needs native check**

Channel: `कुंभ 2027–28 · हिंदी` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2026-N1-1217-HOLDING-AREA/fact-sheet.yaml`

## Card
```
हर हर गंगे
हरिद्वार स्टेशन, 16 दिसंबर: होल्डिंग एरिया तैयार
10,000 यात्रियों की क्षमता
[दिन] [महीना] [वर्ष] तक की जानकारी · स्रोत: मुख्यमंत्री कार्यालय, उत्तराखंड
जो स्नान को जा रहे हैं, उन तक पहुँचाएँ
[QR]
```
Count: **33 words**, 167 code points. Cap 40 / 175. ✓

## Caption, as typed (paste this)
```
🚆 *हरिद्वार स्टेशन पर होल्डिंग एरिया तैयार, 16 दिसंबर*
- क्षमता: 10,000 यात्री
- जगह: हरिद्वार रेलवे स्टेशन
- घोषणा: मुख्यमंत्री कार्यालय, 16 दिसंबर 2026
स्टेशन पर एरिया कहाँ है, कब से खुलेगा और क्या सिर्फ़ स्नान के दिनों में चलेगा, यह अभी घोषित नहीं।
> [तारीख] तक की जानकारी · स्रोत: मुख्यमंत्री कार्यालय, उत्तराखंड (X पोस्ट, 16 दिसंबर 2026)
पूरी जानकारी: https://x.com/ukcmo/status/2133104344321102316
जो स्नान को जा रहे हैं, उन तक पहुँचाएँ

*कुंभ की यात्रा पर आप क्या करेंगे?* रिएक्ट करें 👇
👍 ट्रेन या बस से जाएँगे
🙏 गंगा में स्नान करेंगे
❤️ बुज़ुर्गों को साथ ले जाएँगे
😢 इस बार नहीं जा पाएँगे
```
596 characters as typed, line breaks counted: body 442 / 480, reaction block 152 / 160, whole 596 / 640. Line 1: 50.

## Voice note
Script (posted first (D9); about 27 words):

> हर हर गंगे। कुंभ दो हज़ार सत्ताईस: हरिद्वार स्टेशन पर होल्डिंग एरिया तैयार। दस हज़ार यात्रियों की क्षमता। जो स्नान को जा रहे हैं, उन तक पहुँचाएँ।

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only n1-hi
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- WARN warn `licensed_photo`: needs: a licensed photo (never AI); renders without one
- 43 checks pass

## Notes
- HOLD: the @ukcmo post was read through a mirror; a person opens it on x.com, confirms 10,000 and 16 Dec, then sets read_on/as_of.
- Opening date, location in the station and snan-day-only use are not announced: printed as the 'not announced yet' line, never guessed.
- New glossary rows (native check): holding area (होल्डिंग एरिया / holding area / హోల్డింగ్ ఏరియా), Uttarakhand CMO (मुख्यमंत्री कार्यालय, उत्तराखंड / Mukhyamantri karyalay, Uttarakhand / ఉత్తరాఖండ్ ముఖ్యమంత్రి కార్యాలయం).
- Photo: needs a licensed photo of Haridwar station (I1 library); renders without one.
- E8: headline carries the date (16 Dec, the CMO's announcement: the opening date is not announced). Reaction lines only from E7 §8.2 group 1 + §8.3, plus the train/bus 👍 row added by PM ruling D65-PIL (PS4), which fits a station item better than 'leave early for the dip'; HR and TE need native check. TE 'గంగాలో' is the slot filled literally; the reader may prefer 'గంగలో'.
