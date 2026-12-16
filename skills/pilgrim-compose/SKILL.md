---
name: pilgrim-compose
description: "Turns a pilgrim-research fact sheet into ready-to-check WhatsApp Channel posts for one pilgrim channel in four editions (English, Hindi Devanagari, Hindi Roman, Telugu). It picks the format (P1 Daily Panchang, N1 informative news, F1 alert, F3 evening checklist, FC correction), writes the card text within its word caps, the caption (bold line 1 with place, date and key fact; source and link above the fold), the voice-note script, the reaction block on P1 and N1, the channel mark, and the Prismcast render command for each card, then self-checks the whole bundle. It never posts. Use it when someone says 'write today's Kumbh Panchang', 'compose the Haridwar P1', 'turn this fact sheet into posts', 'write the Ujjain alert', 'make the N1 for the train change', 'draft the Telugu edition', 'write the correction card', or hands over a fact sheet or day.yaml, even if they never say 'compose'."
---

# pilgrim-compose

Fact sheet in (from `pilgrim-research`), **post bundle** out (to `pilgrim-check`). One bundle per
channel per day: every post in posting order, each in the channel's four editions, each with card,
caption, voice script, reaction block (P1/N1 only), channel mark and render command.

## Hard rules (never bend)

- **Nothing is posted, scheduled, spent or pushed.** A person checks every date against tier 1 and
  publishes by hand. No paid image or voice generation without a yes.
- **Every output is `SAMPLE — NOT FOR PUBLICATION`** until pilgrim-check records approval.
  **Corrections (FC) compose as SAMPLE only** (D52-BP hold), whatever the sheet says.
- **HI, HR and TE are AI drafts: mark each `needs native check`** (D10, D12). HR is the HI text
  transliterated, never reworded (`references/roman-hindi.md`).
- **Never invent a fact.** Every number, date and name comes from the fact sheet or the glossary.
  A hole stays a visible `[placeholder]`, one bracket per printed word. Press-only facts keep the
  press marker ("PTI के अनुसार", "as reported by") and the post is **held** (N1 rule, E7 5.4).
- **Every question to the user is a button MCQ** (AskUserQuestion): 2-4 options, the recommended
  one first, each description ≤ 200 characters, the "Other" box left for comments. Ask only when
  the sheet and the rules can't decide (for example a festival-date clash with no temple date).

## Workflow

1. **Find the helpers.** `python3 scripts/compose_bundle.py detect` → beatpack mode or guides mode
   (`references/beatpack-mode.md`). Either way the bundle below is the output.
2. **Read the input.** A `day.yaml` (compose its `items` in order) or one `fact-sheet.yaml`
   (`references/input.md`). Refuse a sheet with no source, and keep `check.status` as it is: compose
   never sets `checked`.
3. **Choose the format** per item (`references/formats.md` §1): P1 for the morning panchang, N1 for
   planning news more than 48 h out, F1 for anything to act on within 48 h, F3 for the evening
   checklist, FC only for our own error.
4. **Draft each edition** in this order: HI (draft) → HR (transliterate HI, `roman-hindi.md`) → EN
   (rebuild for a far reader) → TE (rebuild, `telugu.md`). Fixed lines (channel mark, greeting,
   share line, reaction prompt, link label) come from `scripts/data/channels.json`; never retype
   them. Apply `references/rulings.md` (no "today" anywhere a forward can go stale, checklist
   headlines name the place, caption source in the long form).
5. **Card** within caps (`references/caps.md`); trim in the stated order, never shrink type.
   **Caption** in fixed order: bold line 1 (place + date + key fact) → facts (P1: opens with the Hindu
   month + paksha from the sheet's `masa`, purnimanta for EN/HI/HR, amanta for TE) → `>` source line →
   link → share line → blank line → reaction block (P1/N1 only; lines **only** from E7 §8.2-8.3, `references/reaction-block.md`).
   **Voice** (`references/voice.md`): P1 only on festival or snan days (D53-PIL); others voice first;
   FC card first.
6. **Write `bundle.json`** (`references/bundle.md`) and build:
   `python3 scripts/compose_bundle.py build --bundle bundle.json --out <dir>`. Fix every FAIL; read
   every WARN. The build writes one `<post-id>.md` per post, `paste/` files, `cards/content.json`,
   `render.sh` and `report.md`.
7. **Render** (optional, needs Chrome): `sh <dir>/render.sh` (Prismcast `whatsapp-pilgrim` style).
   No Prismcast → the cards stay `needs: card-image`, never a failure.
8. **Hand off** to pilgrim-check with the report path. Say what is held and why, and list the lines
   that need a native reader.

## References

| File | What's in it |
|---|---|
| `references/input.md` | the fact-sheet contract (PS1 v1 = beatpack fact-sheet/1), day.yaml, what compose reads |
| `references/formats.md` | format choice rules, and card/caption/voice line by line for P1, N1, F1, F3, FC |
| `references/caps.md` | every word, code-point and character cap, how to count, trim orders |
| `references/reaction-block.md` | emoji roles, rules, question stems, phrase sets per channel group (E7 §8) |
| `references/channels.md` | the five channel groups: names (channel marks), greetings, share lines, tone, anchor cities, markers |
| `references/roman-hindi.md` | Roman Hindi transliteration scheme (E4 §4) |
| `references/telugu.md` | Telugu rules (E4 §5) |
| `references/rulings.md` | E6 rulings and the standing wording rules (no "today", place in headlines, no outcome claims) |
| `references/glossary.md` | names and fixed terms in four editions (E4 §7 + E7 additions) |
| `references/voice.md` | voice-note scripts: when, what they read, numbers in words |
| `references/corrections.md` | FC: lines, phrases, operator order (SAMPLE only) |
| `references/bundle.md` | bundle.json input and the output folder |
| `references/beatpack-mode.md` | using beatpack's post-composer when it is installed |
| `examples/haridwar-2027-03-06/` | worked example: Haridwar Mahashivratri P1 (festival day, voice) + the Subedarganj N1, four editions, matches E7/E8 §7 counts |
| `examples/kumbh-haridwar-2026-12-17/` | run on PS1's real day index: weekday P1 (no voice, D53) + the Haridwar station holding-area N1 |
| `examples/kumbh-haridwar-2027-03-alerts/` | F1 Amrit Snan dates, F3 evening checklist, FC correction (SAMPLE only), Kumbh channel, four editions, from the E4/E5/E6 sample text |
| `scripts/selftest.py` | builds every example (0 errors) and checks that broken drafts fail (month system, reaction set, FC rules, caps) |

Source documents (pilgrim-news repo): `bulletins/formats-guide-four-languages.md` (E4),
`bulletins/correction-cards-guide.md` (E5), `bulletins/rulings-E6-sample-fixes.md` (E6),
`bulletins/formats-v2-panchang-news-reactions.md` (E7). Where a reference and a source differ, the
source wins; fix the reference.
