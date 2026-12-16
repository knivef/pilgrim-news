# FC · HI · fc-hi

**SAMPLE — NOT FOR PUBLICATION · needs native check**

Channel: `कुंभ 2027–28 · हिंदी` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2027-AMRIT-01-FIX.yaml`

## Card
```
सुधार
हरिद्वार: तीसरा अमृत स्नान 14 अप्रैल को, 14 मार्च को नहीं
14 अप्रैल 2027
1 मार्च, सुबह 6:40 बजे तक की जानकारी · स्रोत: मेला प्रशासन, PTI के अनुसार
जिन्हें पिछली पोस्ट भेजी थी, उन्हें यह भी भेजें
[QR]
```
Count: **38 words**, 161 code points. Cap 40 / 175. ✓

## Caption, as typed (paste this)
```
↩ *सुधार: हरिद्वार अमृत स्नान, 14 अप्रैल*
हमने सुबह 6 बजे की पोस्ट में लिखा था कि तीसरा अमृत स्नान 14 मार्च को है। यह गलत था।
सही है: 14 अप्रैल 2027, बुधवार (मेष संक्रांति)।
बाकी दो तारीखें, 6 और 8 मार्च, सही थीं।
हम पिछली पोस्ट हटा रहे हैं ताकि गलत तारीख आगे न जाए।
> 1 मार्च 2027, सुबह 6:40 बजे तक की जानकारी · स्रोत: मेला प्रशासन की घोषणा, PTI के अनुसार
आधिकारिक साइट: https://haridwarkumbh.uk.gov.in
जिन्हें पिछली पोस्ट भेजी थी, उन्हें यह भी भेजें
```
451 characters as typed, line breaks counted: body 451 / 480, whole 451 / 480. Line 1: 37.

## Voice note
Script (posted after the card (corrections: card first, D19); about 31 words):

> हर हर गंगे। सुधार: हरिद्वार में तीसरा अमृत स्नान चौदह अप्रैल को है, चौदह मार्च को नहीं। चौदह अप्रैल, दो हज़ार सत्ताईस। जिन्हें पिछली पोस्ट भेजी थी, उन्हें यह भी भेजें।

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only fc-hi
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- all checks pass
- 35 checks pass

## Notes
- Text: bulletins/examples.csv#fc-hi + card-data/fc-hi.json (E4/E5 with E6 fixes), unchanged unless a note says so.
- SAMPLE only (D52-BP hold): the 14 Mar error is invented for the sample. Operator order: post the correction card + caption, then the voice note, then delete the wrong card and its voice note; log it in corrections.jsonl. No reaction block, no 🙏, no poll that day.
