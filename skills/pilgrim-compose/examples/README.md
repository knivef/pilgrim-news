# pilgrim-compose worked examples

Both are **SAMPLE — NOT FOR PUBLICATION**. HI, HR and TE are AI drafts and **need native check**.
Nothing was posted. Rebuild either one:

```bash
cd <example> && python3 ../../scripts/compose_bundle.py build --bundle bundle.json --out out   # 0 errors
sh out/render.sh                                                                                # cards via Prismcast (needs Chrome)
```

| Example | Input | Posts | What it shows |
|---|---|---|---|
| `haridwar-2027-03-06/` | `fact-sheet.P1.yaml`, `fact-sheet.N1.yaml` (beatpack fixture copies of the E7 facts) | P1 Kumbh/Haridwar, Sat 6 Mar 2027 (Mahashivratri, first Amrit Snan) + N1 Kashi–Ayodhya–Prayagraj (Prayagraj Express at Subedarganj), 4 editions each | Festival-day P1 with voice; temple-list vrat line + computed times; press-only N1 **held**; "not announced yet" line; counts equal E7/E8 §7 (card words, caption lengths) |
| `kumbh-haridwar-2026-12-17/` | `input/day.yaml` + two sheets from pilgrim-research (PS1's worked example) | P1 Kumbh/Haridwar, Thu 17 Dec 2026 (no temple festival) + N1 Haridwar station holding area (tier-1 CM Office post), 4 editions each | Weekday line (Thursday · Vishnu), computed-only source line, **no voice** (D53-PIL), trim order step 1 (nakshatra end time to the caption), no hook → no link; N1 with the announcement date in the headline, held until a person opens the @ukcmo post |
| `kumbh-haridwar-2027-03-alerts/` | `input/KUMBH-2027-AMRIT-01*.yaml` (beatpack fixtures, as pilgrim-check uses) + the E4/E5/E6 sample text (`bulletins/examples.csv`, `card-data/`) | F1 Haridwar Amrit Snan dates, F3 evening checklist (5 Mar 2027), FC correction (14 Apr, not 14 Mar), Kumbh channel, 4 editions each | F1/F3/FC lines, no reaction block, FC **SAMPLE only** (D52-BP) with the correction band and share line, F3 slots left as `[placeholders]`; counts equal the E4/E5 samples (FC HI 38 words / 161 cp / 451 chars). TE F1 prints **మాఘ అమావాస్య** (amanta) where E4 had ఫాల్గుణ |

Prismcast render of example 1: all 8 cards pass `check_pilgrim.py` (caps, 48 px floor, no overflow).
Rendered PNGs are not committed (`.gitignore`); `render.sh` makes them in `out/cards/out/`.

Self-test: `python3 scripts/selftest.py` builds every example (0 errors) and checks that broken drafts fail.

Open items for the editor/PM (also in the post notes):
1. ~~No Hindu month on the 17 Dec P1~~ PS4: printed from the sheet's `masa` (Margashirsha shukla); 6 Mar's sheet carries Phalguna/Magha.
2. ~~No "travel by train" 👍 line~~ PS4 (D65-PIL): added to group 1; the 17 Dec N1 uses it.
3. TE slot fill `[నది]లో` + గంగా gives `గంగాలో`; the reader may prefer `గంగలో`.
