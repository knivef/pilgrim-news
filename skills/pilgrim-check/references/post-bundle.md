# The post bundle (what pilgrim-check reads)

pilgrim-check takes either of two shapes. Both rest on a pilgrim-research **fact sheet**
(`skills/pilgrim-research/references/fact-sheet.md`, beatpack `fact-sheet/1`).

## 1. A pilgrim-compose output folder (the normal hand-off)

The folder `compose_bundle.py build --out <dir>` writes (`skills/pilgrim-compose/references/bundle.md`):
`bundle.json` with `posts[]`, `paste/<id>.caption.txt`, `paste/<id>.voice.txt`, `cards/content.json`,
`cards/out/<id>.png`. pilgrim-check groups the posts by format and channel group and checks each group:
card = the Prismcast slide in `cards/content.json` (channel mark from its `channel`, watermark from
`shared.watermark`), caption and voice = the paste files exactly as a person would paste them,
fact sheet = `posts[].fact_sheet` (looked up beside `out/` and in its parent). Output:
`<out>/check/<format>-<group>/`. A post may carry `native_reader` (below); `sample: false` plus
`approval` at the top level lifts SAMPLE.

## 2. A `pilgrim-post-bundle/1` file (hand-made, or the repo samples)

```json
{
 "schema": "pilgrim-post-bundle/1",
 "id": "KUMBH-2027-AMRIT-01",
 "format": "F1",                          // P1 N1 F1 F3 FC (or panchang/news/alert-card/checklist/correction)
 "channel": 1,                            // 1-5, or the group id (kumbh, kashi-ayodhya-prayagraj, ...)
 "status": "sample",                      // sample | draft | approved
 "approval": {"by": null, "at": null},    // the user's yes for live posting; needed for "approved"
 "fact_sheet": "fact-sheet.yaml",         // path (relative to this file) or the sheet inline
 "correction_of_sheet": null,             // FC: the corrected post's sheet (its dates may be named)
 "known_gaps": [{"check": "channel-mark", "why": "..."}],   // turns that check's FAIL into HOLD; ignored once approved
 "editions": {
  "en": {
   "card": {"channel": "...", "greeting": "...", "headline": "...", "fact": "...", "source": "...", "share": "...",
            "watermark": "SAMPLE — NOT FOR PUBLICATION"},  // Prismcast slide keys; P1: occasion + table
   "card_text": "...",                    // instead of card: the lines as rendered (first line may be the mark)
   "card_data": "path/to/card.json",      // instead of card: a D2/Prismcast card JSON file
   "channel_mark": "Kumbh 2027–28 · English",   // with card_text: the mark the template prints
   "card_image": "cards/f1-en.png",
   "caption": "...as typed...",
   "voice": "...",
   "operator_approval": {"name": "...", "at": "2027-03-01"},                    // EN, HI (D23)
   "native_reader": {"name": "...", "decision": "approved", "at": "2027-03-01"}   // HR, TE (optional on HI)
  }
 }
}
```

Paths resolve against the bundle's folder, then the repo root. YAML works too (`bundle.yaml`).
`scripts/examples_to_bundles.py` writes this shape for the 12 samples in `bulletins/examples.csv` and the
8 E7 samples; read `examples/samples/*/bundle.json` for real ones.

## Native reader decision

`approved` or `approved-with-changes` (with `name` and `at`) passes; `rejected` fails; missing holds.
Required on HR and TE (D10, D23). EN and HI need only `operator_approval`; where a Hindi reader exists they
approve HI and HR in one pass (D12f), but HI never waits for them (a rejection of HI still fails). Record each before → after pair from
`check/native-reader-*.md` in the compose bundle too, so the change reaches the next run.
