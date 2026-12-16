# pilgrim-check: KUMBH-2027-P1-0306 (P1 Daily Panchang, channel 1)

**SAMPLE — NOT FOR PUBLICATION** (status: sample)

| Edition | Verdict | FAIL | HOLD | WARN |
|---|---|---|---|---|
| EN | **HOLD** | 0 | 5 | 1 |
| HI | **HOLD** | 0 | 5 | 0 |
| HR | **HOLD** | 0 | 5 | 1 |
| TE | **HOLD** | 0 | 5 | 0 |

READY = every check passed; a person still reads the source and presses publish. HOLD = known open items (sample, placeholders, fact gate, native reader). FAIL = a rule is broken: fix it.

## EN · English: HOLD

- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `operator-approval` English: the operator reads and approves this edition (operator_approval); no native reader needed (D23)
- HOLD `card-image` card not rendered yet (Prismcast whatsapp-pilgrim style)
- WARN `caption` line 1 is 49 characters (target about 40); place and date must lead if it wraps
- PASS `caps` card 50/52 words (3 · 6 · 3 · 5 · 4 · 6 · 4 · 4 · 6 · 9)
- PASS `caps` card 271/285 code points, no spaces
- PASS `caps` card source line 56/80 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 463/480 characters as typed
- PASS `caps` reaction block 147/160 characters as typed
- PASS `caps` whole caption 612/640 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` link https://haridwarkumbh.uk.gov.in
- PASS `dates` 6 Mar 2027 = 2027-03-06 (calendar)
- PASS `dates` weekday Sat matches
- PASS `dates` weekday Sat matches
- PASS `dates` 7 Mar = 2027-03-07 (calendar-night)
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
- PASS `caps` card 49/52 words (3 · 6 · 3 · 5 · 4 · 6 · 3 · 4 · 6 · 9)
- PASS `caps` card 257/275 code points, no spaces
- PASS `caps` card source line 47/75 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 383/480 characters as typed
- PASS `caps` reaction block 152/160 characters as typed
- PASS `caps` whole caption 537/640 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` link https://haridwarkumbh.uk.gov.in
- PASS `dates` 6 Mar 2027 = 2027-03-06 (calendar)
- PASS `dates` weekday शनिवार matches
- PASS `dates` 7 Mar = 2027-03-07 (calendar-night)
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
- WARN `voice` no voice script (D9: voice note posted with the card)
- PASS `caps` card 49/52 words (3 · 6 · 3 · 5 · 4 · 6 · 3 · 4 · 6 · 9)
- PASS `caps` card 303/325 code points, no spaces
- PASS `caps` card source line 55/80 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 424/510 characters as typed
- PASS `caps` reaction block 167/170 characters as typed
- PASS `caps` whole caption 593/680 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` link https://haridwarkumbh.uk.gov.in
- PASS `dates` 6 Mar 2027 = 2027-03-06 (calendar)
- PASS `dates` weekday Shanivar matches
- PASS `dates` 7 Mar = 2027-03-07 (calendar-night)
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
- PASS `caps` card 41/43 words (3 · 6 · 2 · 5 · 3 · 4 · 3 · 4 · 6 · 5)
- PASS `caps` card 282/310 code points, no spaces
- PASS `caps` card source line 52/75 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption body 415/550 characters as typed
- PASS `caps` reaction block 150/160 characters as typed
- PASS `caps` whole caption 567/710 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `link` link https://haridwarkumbh.uk.gov.in
- PASS `dates` 6 Mar 2027 = 2027-03-06 (calendar)
- PASS `dates` weekday శనివారం matches
- PASS `dates` 7 Mar = 2027-03-07 (calendar-night)
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` reaction block: 4 role lines, last in the caption
- PASS `channel-mark` channel mark 'కుంభమేళా 2027–28 · తెలుగు'
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'

