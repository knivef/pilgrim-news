# F1 · TE · f1-te

**SAMPLE — NOT FOR PUBLICATION · needs native check**

Channel: `కుంభమేళా 2027–28 · తెలుగు` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2027-AMRIT-01.yaml`

## Card
```
హర హర గంగే
హరిద్వార్ అర్ధ కుంభమేళా 2027: అమృత స్నానం 3 తేదీలు నోట్ చేసుకోండి
మార్చి 6, 8 · ఏప్రిల్ 14
[నెల] [తేదీ], [సంవత్సరం] నాటికి · మూలం: మేళా యంత్రాంగం, PTI ప్రకారం
స్నానానికి వెళ్తున్న వారికి ఇది అందించండి
[QR]
```
Count: **32 words**, 176 code points. Cap 33 / 200. ✓

## Caption, as typed (paste this)
```
🗓️ *హరిద్వార్ అమృత స్నానం: మార్చి 6, 8, ఏప్రిల్ 14*
- మార్చి 6, 2027, శనివారం: మహాశివరాత్రి
- మార్చి 8, 2027, సోమవారం: మాఘ అమావాస్య
- ఏప్రిల్ 14, 2027, బుధవారం: మేష సంక్రాంతి
హరిద్వార్ (ఉత్తరాఖండ్) అర్ధ కుంభమేళాలో ఇవి ప్రధాన స్నాన దినాలు.
> [తేదీ] నాటికి సమాచారం · మూలం: మేళా యంత్రాంగం ప్రకటన, PTI ప్రకారం
అధికారిక సైట్: https://haridwarkumbh.uk.gov.in
స్నానానికి వెళ్తున్న వారికి ఇది అందించండి
```
394 characters as typed, line breaks counted: body 394 / 450, whole 394 / 450. Line 1: 46.

## Voice note
Script (posted first (D9); about 26 words):

> హర హర గంగే. హరిద్వార్ అర్ధ కుంభమేళా రెండు వేల ఇరవై ఏడు: అమృత స్నానం మూడు తేదీలు నోట్ చేసుకోండి. మార్చి ఆరు, ఎనిమిది; ఏప్రిల్ పద్నాలుగు. స్నానానికి వెళ్తున్న వారికి ఇది అందించండి.

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only f1-te
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- WARN warn `licensed_photo`: needs: a licensed photo (never AI); renders without one
- 37 checks pass

## Notes
- Text: bulletins/examples.csv#f1-te + card-data/f1-te.json (E4/E5 with E6 fixes), unchanged unless a note says so.
- HOLD: press-only (mela administration as reported by PTI); the official snan page is unread (E4 Escalation 2). as_of is a [date] slot.
- Photo: card-data used Prismcast's photo/har-ki-pauri-1600.jpg (Whispyhistory, CC BY-SA 4.0); set card.background/image_credit to it before rendering. Never AI on F1/F3.
- PS4 change from E4: 8 Mar 2027 is 'మాఘ అమావాస్య' in TE, not 'ఫాల్గుణ అమావాస్య': TE uses the amanta month (E7 4.x; Drik: Amanta Magha ends on this amavasya). Native reader and editor to confirm.
