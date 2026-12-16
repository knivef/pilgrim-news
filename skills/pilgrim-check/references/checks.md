# Every check, its level and its source

Levels: **FAIL** a rule is broken (exit 1) · **HOLD** a known open item, not postable yet ·
**WARN** read it · **PASS**. Verdict per edition = the worst level (WARN still counts as READY).
All numbers live in `scripts/pilgrim_rules.py`; change them there.

| Check | FAIL when | HOLD / WARN when | Source |
|---|---|---|---|
| `caps` | card words or code points over the cap (F1/F3/FC/N1: 40/190 EN, 40/175 HI, 40/190 HR, 33/200 TE; P1: 52/285, 52/275, 52/325, 43/310); caption as typed over F1/F3 400/400/420/450, FC 480/480/500/500, P1/N1 body 480/480/510/550, block 160/160/170/160, whole 640/640/680/710; P1 > 10 lines or > 5 rows; F3 item value > 2 words | WARN: card source line over 80/75/80/75 (may wrap, never trimmed); P1 row > 6 words | E4 8.1-8.3, D12, D14, D19, E5, E7 4.7, 5.6 |
| `no-today` | आज / today / aaj / ఈరోజు on the card | | E7 4.4, E6 |
| `caption` | no caption; line 1 not bold | WARN: line 1 long, or no date in it | W5/W6, E4 8.4 |
| `source-line` | no card source line; no caption `> ` source line; press-based date without the press marker (as reported by / के अनुसार / ke anusar / ప్రకారం) on both | HOLD: a press-only or signal-only source | E4 8.3, E6 R2, E7 4.6, 5.4 |
| `link` | the fact sheet has a link but the caption has no link line (except a weekday-line P1, `almanac.observance` null: no hook, no link, E7 4.10, PS4), or it has no full https link; a shortener anywhere | WARN: link domain differs from the fact sheet; extra text on the link line | W10, E7 11 |
| `dates` | a printed date (card or caption, any script, day-first or month-first) not in the fact sheet; a date resting on a non-tier-1 source; a weekday that doesn't match its date; FC's large fact line not the right date, or showing the wrong one | | Brief rule "never invent a date"; tiers in README; E5 2.1 |
| `fact-gate` | | HOLD: `check.status` not `checked`; a tier-1 source nobody has read (`read_on` null) | D46, fact-sheet.md 3 |
| `placeholders` | | HOLD: `[...]` holes in card, caption or voice; `as_of` null | E4 8.1, fact-sheet.md 4 |
| `never-link` | a domain from `sources/do-not-use.md`, or shrigangasabha.org, shrikalaramsansthannashik.org, barsana.com, in the card, caption, voice or fact-sheet URLs | WARN: shribankebiharidarshan.org (never "booking"), live.sai.org.in, somnathprasad.com, upsrtc.com, facebook.com/ujjainsimhasth | do-not-use.md, R6, E7 4.6 |
| `reaction-block` | P1/N1: missing; question not bold, no 👇 at the end, says today; not after the share line and one blank line; anything after it; a role twice; 🙏 👍 or 😢 missing; a line with a dash, number, end emoji, pressure word or promised result. F1/F3/FC: any block. FC: any 🙏 | | E7 3.1-3.4, 6.1, D41a, E5 3.8 |
| `emoji` | more than 2 emoji outside the block; 👇 outside the prompt; ➡️, 😂, 😮 anywhere | | E7 3.2, 3.4 |
| `channel-mark` | no mark, or not the channel name in the edition's script | (HOLD if listed in `known_gaps` on a sample) | E4 3, E7 4.4, 6.2, D53-PIL |
| `sample-mark` | not approved and the card has no SAMPLE watermark; approved without approval.by/at, on an unchecked or `sample: true` sheet, or still watermarked | HOLD: every sample or draft | D15, brief |
| `operator-approval` | | HOLD: EN or HI without `operator_approval` {name, at} | D23 |
| `native-reader` | HR/TE reader rejected; a Hindi reader rejected HI | HOLD: HR or TE without an approval (HI never waits for a reader) | D10, D12f, D23 |
| `card-image` | | HOLD: card not rendered / file missing | D2, Prismcast |
| `voice` | | WARN: no voice script (not on P1 plain days, D53) | D9, D19, D53 |
| `beatpack-lint` | beatpack's `lint.md` in the bundle folder reports errors | | beatpack post-composer |

Not checked by the script (a person does it, and the paste sheet lists them): reading the tier-1 page,
the Panchang ±2 min cross-check, art and photo licence, posting time, deleting a wrong post.

Known limits: word and code-point counts follow E4 8.1 (split on spaces; `·`, `–`, `[QR]` and the channel
mark not counted); E7's N1 EN count says 164 code points where the script counts 163 (the `–`).
Dates written only in words (voice scripts) are not parsed; the reader checklist covers them.
