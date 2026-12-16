# pilgrim-check: KUMBH-2027-AMRIT-01 (F1 Alert card, channel 1)

**SAMPLE — NOT FOR PUBLICATION** (status: sample)

| Edition | Verdict | FAIL | HOLD | WARN |
|---|---|---|---|---|
| EN | **HOLD** | 0 | 7 | 0 |
| HI | **HOLD** | 0 | 7 | 0 |
| HR | **HOLD** | 0 | 7 | 0 |
| TE | **HOLD** | 0 | 7 | 0 |

READY = every check passed; a person still reads the source and presses publish. HOLD = known open items (sample, placeholders, fact gate, native reader). FAIL = a rule is broken: fix it.

## EN · English: HOLD

- HOLD `fact-gate` 6 Mar: nobody has read the tier-1 source yet (https://theprint.in/india/dates-announced-for-bathing-festivals-during-ardh-kumbh-mela-in-haridwar/2905092/)
- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` 4 placeholder(s) to fill from tier 1: [Mon], [d], [date], [yyyy]
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `channel-mark` no channel mark on the card; it must read 'Kumbh 2027–28 · English' (E7 4.4, D53-PIL)  [known gap: card rendered 14-16 Dec, before D53-PIL added the channel mark; re-render with Prismcast whatsapp-pilgrim]
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `operator-approval` English: the operator reads and approves this edition (operator_approval); no native reader needed (D23)
- PASS `caps` card 39/40 words (3 · 10 · 5 · 12 · 9)
- PASS `caps` card 159/190 code points, no spaces
- PASS `caps` card source line 72/80 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption 385/400 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `source-line` press marker on card and caption (date rests on press reporting an official)
- PASS `link` link https://haridwarkumbh.uk.gov.in
- PASS `dates` 6 Mar = 2027-03-06 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` 8 Mar = 2027-03-08 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` 14 Apr = 2027-04-14 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` weekday Sat matches
- PASS `dates` weekday Mon matches
- PASS `dates` weekday Wed matches
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` no reaction block (F1)
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'
- PASS `card-image` card image ../../../../../bulletins/cards/f1-en.png

## HI · Hindi (Devanagari): HOLD

- HOLD `fact-gate` 6 Mar: nobody has read the tier-1 source yet (https://theprint.in/india/dates-announced-for-bathing-festivals-during-ardh-kumbh-mela-in-haridwar/2905092/)
- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` 4 placeholder(s) to fill from tier 1: [तारीख], [दिन], [महीना], [वर्ष]
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `channel-mark` no channel mark on the card; it must read 'कुंभ 2027–28 · हिंदी' (E7 4.4, D53-PIL)  [known gap: card rendered 14-16 Dec, before D53-PIL added the channel mark; re-render with Prismcast whatsapp-pilgrim]
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `operator-approval` Hindi (Devanagari): the operator reads and approves this edition (operator_approval); no native reader needed (D23)
- PASS `caps` card 38/40 words (3 · 9 · 5 · 12 · 9)
- PASS `caps` card 151/175 code points, no spaces
- PASS `caps` card source line 71/75 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption 323/400 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `source-line` press marker on card and caption (date rests on press reporting an official)
- PASS `link` link https://haridwarkumbh.uk.gov.in
- PASS `dates` 6 Mar = 2027-03-06 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` 8 Mar = 2027-03-08 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` 14 Apr = 2027-04-14 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` weekday शनिवार matches
- PASS `dates` weekday सोमवार matches
- PASS `dates` weekday बुधवार matches
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` no reaction block (F1)
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'
- PASS `card-image` card image ../../../../../bulletins/cards/f1-hi.png

## HR · Hindi (Roman script): HOLD

- HOLD `fact-gate` 6 Mar: nobody has read the tier-1 source yet (https://theprint.in/india/dates-announced-for-bathing-festivals-during-ardh-kumbh-mela-in-haridwar/2905092/)
- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` 4 placeholder(s) to fill from tier 1: [din], [maheena], [tareekh], [varsh]
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `channel-mark` no channel mark on the card; it must read 'Kumbh 2027–28 · Hindi (Roman)' (E7 4.4, D53-PIL)  [known gap: card rendered 14-16 Dec, before D53-PIL added the channel mark; re-render with Prismcast whatsapp-pilgrim]
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `native-reader` Hindi (Roman script): needs the native reader's approval before posting (native-reader-hindi.md)
- PASS `caps` card 39/40 words (3 · 10 · 5 · 12 · 9)
- PASS `caps` card 168/190 code points, no spaces
- PASS `caps` card source line 76/80 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption 341/420 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `source-line` press marker on card and caption (date rests on press reporting an official)
- PASS `link` link https://haridwarkumbh.uk.gov.in
- PASS `dates` 6 Mar = 2027-03-06 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` 8 Mar = 2027-03-08 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` 14 Apr = 2027-04-14 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` weekday Shanivar matches
- PASS `dates` weekday Somvar matches
- PASS `dates` weekday Budhvar matches
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` no reaction block (F1)
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'
- PASS `card-image` card image ../../../../../bulletins/cards/f1-hr.png

## TE · Telugu: HOLD

- HOLD `fact-gate` 6 Mar: nobody has read the tier-1 source yet (https://theprint.in/india/dates-announced-for-bathing-festivals-during-ardh-kumbh-mela-in-haridwar/2905092/)
- HOLD `fact-gate` fact sheet check.status is 'unchecked': a person reads every tier-1 source and sets it to checked
- HOLD `placeholders` 3 placeholder(s) to fill from tier 1: [తేదీ], [నెల], [సంవత్సరం]
- HOLD `placeholders` fact sheet as_of is null: the as-of date prints as a placeholder
- HOLD `channel-mark` no channel mark on the card; it must read 'కుంభమేళా 2027–28 · తెలుగు' (E7 4.4, D53-PIL)  [known gap: card rendered 14-16 Dec, before D53-PIL added the channel mark; re-render with Prismcast whatsapp-pilgrim]
- HOLD `sample-mark` status sample: SAMPLE, not for publication until the channel is approved
- HOLD `native-reader` Telugu: needs the native reader's approval before posting (native-reader-telugu.md)
- PASS `caps` card 32/33 words (3 · 10 · 5 · 9 · 5)
- PASS `caps` card 176/200 code points, no spaces
- PASS `caps` card source line 67/75 characters
- PASS `no-today` no today/आज on the card
- PASS `caps` caption 398/450 characters as typed
- PASS `caption` line 1 bold
- PASS `source-line` card source line present
- PASS `source-line` caption source line present ('> ...', E6 R2)
- PASS `source-line` press marker on card and caption (date rests on press reporting an official)
- PASS `link` link https://haridwarkumbh.uk.gov.in
- PASS `dates` 6 Mar = 2027-03-06 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` 8 Mar = 2027-03-08 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` 14 Apr = 2027-04-14 (fact, tier 1: mela_administration, press-reporting-official)
- PASS `dates` weekday శనివారం matches
- PASS `dates` weekday సోమవారం matches
- PASS `dates` weekday బుధవారం matches
- PASS `never-link` no never-link domain (48 listed, incl. shrigangasabha.org)
- PASS `reaction-block` no reaction block (F1)
- PASS `sample-mark` card watermark 'SAMPLE — NOT FOR PUBLICATION'
- PASS `card-image` card image ../../../../../bulletins/cards/f1-te.png

