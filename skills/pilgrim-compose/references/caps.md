# Caps and counting

## How to count (E4 §8.1, E6)

- **Card:** all lines count (greeting, headline, fact or occasion + table rows, source, share).
  The channel mark, the QR, the AI label and the photo credit don't. Words are split on spaces;
  `·`, `–`, `—` and `[QR]` are not words. `[[accent]]` and `((big date))` brackets are stripped
  first. Code points are counted without spaces. A P1 table row counts as `label: value`.
- **Placeholders:** one bracket per printed word (`[दिन] [महीना] [वर्ष]`, `[d] [Mon] [yyyy]`), so the
  count as typed is the count when filled.
- **Caption:** counted as typed, line breaks included. Split at the blank line: body above, reaction
  block below.
- `scripts/compose_bundle.py` counts exactly like Prismcast's `check_pilgrim.py` and beatpack's lint.

## Card caps

| Format | EN | HI | HR | TE |
|---|---|---|---|---|
| N1, F1, F3, FC: words | ≤ 40 | ≤ 40 | ≤ 40 | **≤ 33** |
| N1, F1, F3, FC: code points | ≤ 190 | ≤ 175 | ≤ 190 | ≤ 200 |
| **P1: words** | **≤ 52** | **≤ 52** | **≤ 52** | **≤ 43** |
| **P1: code points** | ≤ 285 | ≤ 275 | ≤ 325 | ≤ 310 |
| Card source line (chars, warn; N1 may wrap) | ≤ 80 | ≤ 75 | ≤ 80 | ≤ 75 |
| F3 item values | ≤ 2 words each | | | |
| P1 table | ≤ 5 rows, ≤ 6 words a row, ≤ 10 text lines | | | |

## Caption caps (as typed, line breaks counted)

| Format | Part | EN | HI | HR | TE |
|---|---|---|---|---|---|
| F1, F3 | whole | ≤ 400 | ≤ 400 | ≤ 420 | ≤ 450 |
| FC (D19) | whole | ≤ 480 | ≤ 480 | ≤ 500 | ≤ 500 |
| P1, N1 | body (line 1 → share line) | ≤ 480 | ≤ 480 | ≤ 510 | ≤ 550 |
| P1, N1 | reaction block | ≤ 160 | ≤ 160 | ≤ 170 | ≤ 160 |
| P1, N1 | whole | ≤ 640 | ≤ 640 | ≤ 680 | ≤ 710 |
| all | line 1 target (one line at 360 dp) | ≈ 40 | ≈ 52 | ≈ 42 | ≈ 45 |

Line 1 may wrap; then place and date must lead. Drop the year from line 1 before anything else.

## Voice

≤ 30 s (about 60-75 spoken words). HR reuses the HI recording.

## What gives way (never shrink the type)

- **N1/F1/F3/FC:** (1) festival names or other detail leave the fact line for the caption; (2) the
  headline loses words the image or caption carries; (3) the time leaves the as-of stamp on F1 cards
  whose fact lasts days (never on status, checklist or correction cards).
- **P1:** (1) nakshatra end time → caption; (2) the muhurat row; (3) the deity half of the occasion.
- **Never cut:** greeting, share line, source owner, and the press marker ("PTI के अनुसार", "as
  reported by") while the fact rests on press.
