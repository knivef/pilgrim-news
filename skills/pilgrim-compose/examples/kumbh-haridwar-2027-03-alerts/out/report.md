# Post bundle KUMBH-2027-ALERTS

**SAMPLE — NOT FOR PUBLICATION.** Composed by pilgrim-compose. Nothing was posted. Next: pilgrim-check (the gate), then a person posts by hand.

| Post | Format | Ed | Card words | Card cp | Caption (body / react / whole) | Voice | Errors | Warnings |
|---|---|---|---|---|---|---|---|---|
| [f1-hi](f1-hi.md) | F1 | HI | 38/40 | 151/175 | 323/400 · –/– · 323/400 | yes | 0 | 1 |
| [f1-hr](f1-hr.md) | F1 | HR | 39/40 | 168/190 | 341/420 · –/– · 341/420 | HI audio | 0 | 1 |
| [f1-en](f1-en.md) | F1 | EN | 39/40 | 159/190 | 385/400 · –/– · 385/400 | yes | 0 | 1 |
| [f1-te](f1-te.md) | F1 | TE | 32/33 | 176/200 | 394/450 · –/– · 394/450 | yes | 0 | 1 |
| [f3-hi](f3-hi.md) | F3 | HI | 40/40 | 169/175 | 341/400 · –/– · 341/400 | yes | 0 | 1 |
| [f3-hr](f3-hr.md) | F3 | HR | 40/40 | 188/190 | 363/420 · –/– · 363/420 | HI audio | 0 | 1 |
| [f3-en](f3-en.md) | F3 | EN | 39/40 | 179/190 | 340/400 · –/– · 340/400 | yes | 0 | 1 |
| [f3-te](f3-te.md) | F3 | TE | 33/33 | 197/200 | 380/450 · –/– · 380/450 | yes | 0 | 1 |
| [fc-hi](fc-hi.md) | FC | HI | 38/40 | 161/175 | 451/480 · –/– · 451/480 | yes | 0 | 0 |
| [fc-hr](fc-hr.md) | FC | HR | 38/40 | 173/190 | 498/500 · –/– · 498/500 | HI audio | 0 | 0 |
| [fc-en](fc-en.md) | FC | EN | 38/40 | 167/190 | 479/480 · –/– · 479/480 | yes | 0 | 0 |
| [fc-te](fc-te.md) | FC | TE | 31/33 | 153/200 | 451/500 · –/– · 451/500 | yes | 0 | 0 |

## Same numbers in every edition (caption body)

- F1: same in HI, HR, EN, TE
- F3: same in HI, HR, EN, TE
- FC: same in HI, HR, EN, TE

## Errors

- none

## Hand-off

- Render: `sh render.sh` (or the per-post command in each post file).
- Paste files: `paste/<id>.caption.txt`, `paste/<id>.voice.txt`.
- HI, HR and TE need their native reader before posting (D10, D12). A person checks every date against tier 1.
- Gate: run pilgrim-check on this folder.
