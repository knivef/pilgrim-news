# pilgrim-check: N1-kumbh (N1 Informative news, channel 1)

**SAMPLE — NOT FOR PUBLICATION** (status: sample)

| Edition | Verdict | FAIL | HOLD | WARN |
|---|---|---|---|---|
| EN | **HOLD** | 0 | 8 | 0 |
| HI | **HOLD** | 0 | 8 | 0 |
| HR | **HOLD** | 0 | 8 | 3 |
| TE | **HOLD** | 0 | 8 | 1 |

READY = every check passed; a person still reads the source and presses publish. HOLD = known open items (sample, placeholders, fact gate, native reader). FAIL = a rule is broken: fix it.

## EN · English: HOLD

- HOLD `source-line` a source is press-only or signal-only: draft at most until tier 1 confirms (E7 5.4)
- HOLD `fact-gate` 16 Dec: nobody has read the tier-1 source yet (https://x.com/ukcmo/status/2133104344321102316)
- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` 4 placeholder(s) to fill from tier 1: [Mon], [d], [date], [yyyy]
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `operator-approval` English: the operator reads and approves this edition (operator_approval); no native reader needed (D23)
- HOLD `card-image` card not rendered yet (Prismcast whatsapp-pilgrim style)
- PASS `caps` card 33/40 words (3 · 7 · 4 · 10 · 9)
- PASS `caps` card 164/190 code points, no spaces
- PASS `caps` card source line 68/80 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 478/480 characters as typed
- PASS `caps` reaction block 128/160 characters as typed
- PASS `caps` whole caption 608/640 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` link https://x.com/ukcmo/status/2133104344321102316
- PASS `dates` 16 Dec = 2026-12-16 (fact, tier 1: uttarakhand_cmo, read-at-source)
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` reaction block: 4 role lines, last in the caption
- PASS `channel-mark` channel mark 'Kumbh 2027–28 · English'
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'

## HI · Hindi (Devanagari): HOLD

- HOLD `source-line` a source is press-only or signal-only: draft at most until tier 1 confirms (E7 5.4)
- HOLD `fact-gate` 16 Dec: nobody has read the tier-1 source yet (https://x.com/ukcmo/status/2133104344321102316)
- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` 4 placeholder(s) to fill from tier 1: [तारीख], [दिन], [महीना], [वर्ष]
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `operator-approval` Hindi (Devanagari): the operator reads and approves this edition (operator_approval); no native reader needed (D23)
- HOLD `card-image` card not rendered yet (Prismcast whatsapp-pilgrim style)
- PASS `caps` card 33/40 words (3 · 7 · 4 · 10 · 9)
- PASS `caps` card 167/175 code points, no spaces
- PASS `caps` card source line 75/75 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 442/480 characters as typed
- PASS `caps` reaction block 152/160 characters as typed
- PASS `caps` whole caption 596/640 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` link https://x.com/ukcmo/status/2133104344321102316
- PASS `dates` 16 Dec = 2026-12-16 (fact, tier 1: uttarakhand_cmo, read-at-source)
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` reaction block: 4 role lines, last in the caption
- PASS `channel-mark` channel mark 'कुंभ 2027–28 · हिंदी'
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'

## HR · Hindi (Roman script): HOLD

- HOLD `source-line` a source is press-only or signal-only: draft at most until tier 1 confirms (E7 5.4)
- HOLD `fact-gate` 16 Dec: nobody has read the tier-1 source yet (https://x.com/ukcmo/status/2133104344321102316)
- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` 4 placeholder(s) to fill from tier 1: [din], [maheena], [tareekh], [varsh]
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `native-reader` Hindi (Roman script): needs the native reader's approval before posting (native-reader-hindi.md)
- HOLD `card-image` card not rendered yet (Prismcast whatsapp-pilgrim style)
- WARN `caps` card source line 81/80 characters (may wrap, never trimmed: E5/E6)
- WARN `caption` line 1 is 53 characters (target about 42); place and date must lead if it wraps
- WARN `voice` no voice script (D9: voice note posted with the card)
- PASS `caps` card 33/40 words (3 · 7 · 4 · 10 · 9)
- PASS `caps` card 184/190 code points, no spaces
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 478/510 characters as typed
- PASS `caps` reaction block 163/170 characters as typed
- PASS `caps` whole caption 643/680 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` link https://x.com/ukcmo/status/2133104344321102316
- PASS `dates` 16 Dec = 2026-12-16 (fact, tier 1: uttarakhand_cmo, read-at-source)
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` reaction block: 4 role lines, last in the caption
- PASS `channel-mark` channel mark 'Kumbh 2027–28 · Hindi (Roman)'
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'

## TE · Telugu: HOLD

- HOLD `source-line` a source is press-only or signal-only: draft at most until tier 1 confirms (E7 5.4)
- HOLD `fact-gate` 16 Dec: nobody has read the tier-1 source yet (https://x.com/ukcmo/status/2133104344321102316)
- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` 3 placeholder(s) to fill from tier 1: [తేదీ], [నెల], [సంవత్సరం]
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `native-reader` Telugu: needs the native reader's approval before posting (native-reader-telugu.md)
- HOLD `card-image` card not rendered yet (Prismcast whatsapp-pilgrim style)
- WARN `caption` line 1 is 56 characters (target about 45); place and date must lead if it wraps
- PASS `caps` card 27/33 words (3 · 7 · 4 · 8 · 5)
- PASS `caps` card 185/200 code points, no spaces
- PASS `caps` card source line 72/75 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 508/550 characters as typed
- PASS `caps` reaction block 156/160 characters as typed
- PASS `caps` whole caption 666/710 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` link https://x.com/ukcmo/status/2133104344321102316
- PASS `dates` 16 Dec = 2026-12-16 (fact, tier 1: uttarakhand_cmo, read-at-source)
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` reaction block: 4 role lines, last in the caption
- PASS `channel-mark` channel mark 'కుంభమేళా 2027–28 · తెలుగు'
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'

