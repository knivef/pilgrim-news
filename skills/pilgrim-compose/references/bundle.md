# The post bundle

## Input: `bundle.json` (what you draft)

```json
{
 "bundle_id": "KUMBH-2027-P1-0306",
 "sample": true,
 "posts": [
  {
   "id": "p1-hi",                       // card id, also the Prismcast slide id
   "format": "P1",                      // P1 N1 F1 F3 FC
   "edition": "HI",                     // EN HI HR TE
   "group": "kumbh",                    // channel group (channels.md)
   "place": "हरिद्वार",                  // must appear in caption line 1
   "fact_sheet": "fact-sheet.P1.yaml",
   "correction_of_sheet": null,          // FC only: the corrected post's sheet, so pilgrim-check accepts its dates ("the other two dates, 6 and 8 Mar, were right")
   "festival_or_snan_day": true,        // P1 only: voice note yes/no (D53-PIL)
   "card": {                            // Prismcast whatsapp-pilgrim keys (its STYLE.md)
     "greeting": "हर हर गंगे",
     "headline": "पंचांग · हरिद्वार · ((6 मार्च 2027)), शनिवार",
     "occasion": "[[महाशिवरात्रि]] · भगवान शिव",
     "table": [["तिथि", "त्रयोदशी, दोपहर 12:03 तक"], ["राहुकाल", "सुबह 9:34–11:01"]],
     "source": "व्रत: महाकालेश्वर पंचांग · समय: गणना (हरिद्वार)",
     "art_note": "AI चित्र"
   },
   "caption": {
     "marker": "🪔",
     "line1": "हरिद्वार, 6 मार्च: महाशिवरात्रि और अमृत स्नान",   // written bold by the build
     "body": ["…facts, one string per line…"],
     "source": "व्रत: श्री महाकालेश्वर मंदिर का पंचांग · समय: हरिद्वार के लिए गणना",   // "> " added
     "link": {"kind": "home-page", "url": "https://haridwarkumbh.uk.gov.in"},     // label filled
     "reaction": {"question": "महाशिवरात्रि पर आप क्या करेंगे?",
                  "lines": [["🙏", "…"], ["👍", "…"], ["❤️", "…"], ["😢", "…"]]}  // P1/N1 only
   },
   "voice": "…script, numbers in words…",   // null when none (HR, P1 plain days)
   "notes": ["held: press-only", "…"]
  }
 ]
}
```

Left out, the build fills these from `scripts/data/channels.json`: `card.channel` (channel mark),
`card.share` and `caption.share` (the group's line; FC: the correction share line), `card.greeting`
(single-greeting groups; FC: the band), the reaction `prompt`, the link `label`, the P1 `art_note`
when `art` is set. N1/F1/F3 cards take `fact` instead of `occasion`/`table`, plus `background`,
`image_position`, `image_credit` for the licensed photo (path relative to bundle.json).

## Build

```bash
python3 scripts/compose_bundle.py build --bundle bundle.json --out out/
```

Exit 1 on any FAIL. Fix and rebuild; read the WARNs (wrapping source lines, a missing photo, line 1
longer than one phone line).

## Output folder (what pilgrim-check reads)

| File | What |
|---|---|
| `report.md` | one row per post: card words/code points vs caps, caption body/reaction/whole vs caps, voice, errors, warnings; same-numbers check across editions; hand-off |
| `<id>.md` | the post: SAMPLE + needs-native-check tags, channel mark, card text with counts, caption as typed with counts, voice script, render command, self-check, notes |
| `paste/<id>.caption.txt` | the caption exactly as it is pasted |
| `paste/<id>.voice.txt` | the script a person records |
| `cards/content.json` | Prismcast content (SAMPLE watermark + QR stamp while `sample`) |
| `render.sh` | renders every card: `make_samples.py --content cards/content.json --out cards` → `cards/out/<id>.png`, checks in `cards/checks/` |
| `bundle.json` | a copy of the input |

Posting order inside one channel: voice note → card with caption (FC: card → voice).
