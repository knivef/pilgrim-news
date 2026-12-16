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

Prismcast render of example 1: all 8 cards pass `check_pilgrim.py` (caps, 48 px floor, no overflow).
Rendered PNGs are not committed (`.gitignore`); `render.sh` makes them in `out/cards/out/`.

Open items for the editor/PM (also in the post notes):
1. The PS1 P1 sheet has no Hindu month (`masa`) field, so the 17 Dec captions print no month; TE needs the amanta name.
2. Group 1 (Kumbh) has no "travel by train" 👍 line; the holding-area N1 uses "leave early for the dip". Add a row to E7 §8.2?
3. TE slot fill `[నది]లో` + గంగా gives `గంగాలో`; the reader may prefer `గంగలో`.
