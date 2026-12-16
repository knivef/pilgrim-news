# pilgrim-check: P1-kumbh (P1 Daily Panchang, channel 1)

**SAMPLE — NOT FOR PUBLICATION** (status: sample)

| Edition | Verdict | FAIL | HOLD | WARN |
|---|---|---|---|---|
| EN | **HOLD** | 0 | 5 | 0 |
| HI | **HOLD** | 0 | 5 | 0 |
| HR | **HOLD** | 0 | 5 | 0 |
| TE | **HOLD** | 0 | 5 | 0 |

READY = every check passed; a person still reads the source and presses publish. HOLD = known open items (sample, placeholders, fact gate, native reader). FAIL = a rule is broken: fix it.

## EN · English: HOLD

- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `operator-approval` English: the operator reads and approves this edition (operator_approval); no native reader needed (D23)
- HOLD `card-image` card not rendered yet (Prismcast whatsapp-pilgrim style)
- PASS `caps` card 50/52 words (3 · 6 · 4 · 6 · 3 · 6 · 4 · 6 · 3 · 9)
- PASS `caps` card 250/285 code points, no spaces
- PASS `caps` card source line 25/80 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 374/480 characters as typed
- PASS `caps` reaction block 126/160 characters as typed
- PASS `caps` whole caption 502/640 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` P1 weekday-line day, no hook: no link line (E7 4.10)
- PASS `dates` 17 Dec 2026 = 2026-12-17 (calendar)
- PASS `dates` weekday Thu matches
- PASS `dates` weekday Thu matches
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` reaction block: 4 role lines, last in the caption
- PASS `channel-mark` channel mark 'Kumbh 2027–28 · English'
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'

## HI · Hindi (Devanagari): HOLD

- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `operator-approval` Hindi (Devanagari): the operator reads and approves this edition (operator_approval); no native reader needed (D23)
- HOLD `card-image` card not rendered yet (Prismcast whatsapp-pilgrim style)
- PASS `caps` card 50/52 words (3 · 6 · 5 · 6 · 3 · 6 · 3 · 6 · 3 · 9)
- PASS `caps` card 248/275 code points, no spaces
- PASS `caps` card source line 20/75 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 256/480 characters as typed
- PASS `caps` reaction block 143/160 characters as typed
- PASS `caps` whole caption 401/640 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` P1 weekday-line day, no hook: no link line (E7 4.10)
- PASS `dates` 17 Dec 2026 = 2026-12-17 (calendar)
- PASS `dates` weekday गुरुवार matches
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` reaction block: 4 role lines, last in the caption
- PASS `channel-mark` channel mark 'कुंभ 2027–28 · हिंदी'
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'

## HR · Hindi (Roman script): HOLD

- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `native-reader` Hindi (Roman script): needs the native reader's approval before posting (native-reader-hindi.md)
- HOLD `card-image` card not rendered yet (Prismcast whatsapp-pilgrim style)
- PASS `caps` card 50/52 words (3 · 6 · 5 · 6 · 3 · 6 · 3 · 6 · 3 · 9)
- PASS `caps` card 285/325 code points, no spaces
- PASS `caps` card source line 24/80 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 294/510 characters as typed
- PASS `caps` reaction block 165/170 characters as typed
- PASS `caps` whole caption 461/680 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` P1 weekday-line day, no hook: no link line (E7 4.10)
- PASS `dates` 17 Dec 2026 = 2026-12-17 (calendar)
- PASS `dates` weekday Guruvar matches
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` reaction block: 4 role lines, last in the caption
- PASS `channel-mark` channel mark 'Kumbh 2027–28 · Hindi (Roman)'
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'

## TE · Telugu: HOLD

- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `native-reader` Telugu: needs the native reader's approval before posting (native-reader-telugu.md)
- HOLD `card-image` card not rendered yet (Prismcast whatsapp-pilgrim style)
- PASS `caps` card 42/43 words (3 · 6 · 4 · 6 · 2 · 4 · 3 · 6 · 3 · 5)
- PASS `caps` card 287/310 code points, no spaces
- PASS `caps` card source line 23/75 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 286/550 characters as typed
- PASS `caps` reaction block 146/160 characters as typed
- PASS `caps` whole caption 434/710 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` P1 weekday-line day, no hook: no link line (E7 4.10)
- PASS `dates` 17 Dec 2026 = 2026-12-17 (calendar)
- PASS `dates` weekday గురువారం matches
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` reaction block: 4 role lines, last in the caption
- PASS `channel-mark` channel mark 'కుంభమేళా 2027–28 · తెలుగు'
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'

