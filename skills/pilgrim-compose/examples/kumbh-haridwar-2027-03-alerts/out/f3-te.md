# F3 · TE · f3-te

**SAMPLE — NOT FOR PUBLICATION · needs native check**

Channel: `కుంభమేళా 2027–28 · తెలుగు` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2027-AMRIT-01-EVE.yaml`

## Card
```
హర హర గంగే
హరిద్వార్, మార్చి 6: 3 విషయాలు తెలుసుకోండి
స్నానం: [ఘాట్ పేరు] · దారి: [మార్గం పేరు] · పార్కింగ్: [స్థలం పేరు]
మార్చి 5, సాయంత్రం [6] గంటల నాటికి · మూలం: [మేళా యంత్రాంగం], [పోలీసులు]
స్నానానికి వెళ్తున్న వారికి ఇది అందించండి
[QR]
```
Count: **33 words**, 197 code points. Cap 33 / 200. ✓

## Caption, as typed (paste this)
```
🗓️ *హరిద్వార్, మార్చి 6 అమృత స్నానం: 3 విషయాలు*
1. స్నానం: [ఘాట్], [ఉదయం] [సమయం] గంటల నుంచి
2. దారి: [మూసివేసిన లేదా మళ్లించిన మార్గం]
3. పార్కింగ్: [పార్కింగ్ స్థలం], అక్కడి నుంచి [n] కి.మీ. నడక
> మార్చి 5, 2027, [సాయంత్రం సమయం] నాటికి సమాచారం · మూలం: [మేళా యంత్రాంగం], [హరిద్వార్ పోలీసులు]
అధికారిక సైట్: https://haridwarkumbh.uk.gov.in
స్నానానికి వెళ్తున్న వారికి ఇది అందించండి
```
380 characters as typed, line breaks counted: body 380 / 450, whole 380 / 450. Line 1: 42.

## Voice note
Script (posted first (D9); about 21 words):

> హర హర గంగే. హరిద్వార్, మార్చి ఆరు: మూడు విషయాలు తెలుసుకోండి. స్నానం [ఘాట్] వద్ద; [మార్గం] మూసివేశారు; పార్కింగ్ [స్థలం]లో. స్నానానికి వెళ్తున్న వారికి ఇది అందించండి.

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only f3-te
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- WARN warn `licensed_photo`: needs: a licensed photo (never AI); renders without one
- 37 checks pass

## Notes
- Text: bulletins/examples.csv#f3-te + card-data/f3-te.json (E4/E5 with E6 fixes), unchanged unless a note says so.
- HOLD: every [slot] (ghat, route, lot, hour) is filled on 5 Mar by a person from the mela administration and Haridwar police notices; '2 things' if only 2 are confirmed, never pad (formats.md 1).
- Photo: card-data used Prismcast's photo/har-ki-pauri-1600.jpg (Whispyhistory, CC BY-SA 4.0); set card.background/image_credit to it before rendering. Never AI on F1/F3.
