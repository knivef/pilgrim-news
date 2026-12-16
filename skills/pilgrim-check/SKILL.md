---
name: pilgrim-check
description: "The gate before a person publishes a pilgrim WhatsApp Channel post. Takes a post bundle from pilgrim-compose (or a hand-made bundle.json) and checks every edition (EN, HI Devanagari, HI Roman, TE): card and caption caps, the source line and press marker, every printed date against the tier-1 fact sheet (and its weekday), never-link domains from sources/do-not-use.md plus hijacked shrigangasabha.org, the reaction block (only on P1/N1, last in the caption), the channel mark, the SAMPLE watermark until approved, and native-reader approval for HR/TE (EN and HI need only the operator). Writes a READY/HOLD/FAIL report, the native-reader checklists and the paste-and-post sheet. It never posts. Use it when someone says 'check this post', 'is the Haridwar Panchang ready', 'run pilgrim-check', 'make the paste sheet', 'what does the Telugu reader need to check', 'can we post the Ujjain alert', or hands over a compose output folder, even if they never say 'check'."
---

# pilgrim-check

Post bundle in, verdict out. One run checks every edition of one post (or every post in a pilgrim-compose
output folder) and writes what the people around the post need: a report, a checklist for each native
reader, and the paste-and-post sheet for the person who publishes by hand.

## Rules (never broken)

- Nothing is posted, scheduled, spent or pushed. A person reads every date at its tier-1 source and presses
  publish in WhatsApp.
- A FAIL is fixed in the bundle (or in pilgrim-compose) and re-checked; never waved through.
- HR and TE editions need their native reader's approval before posting (D10, D23). EN and HI need only the
  operator's approval; where a Hindi reader exists they approve HI and HR in one pass (D12f), but HI never
  waits for them.
- Everything is **SAMPLE — NOT FOR PUBLICATION** until the bundle says `status: approved` with `approval.by`
  and `approval.at`, on a fact sheet a person set to `check.status: checked`.
- Every question to the user is a button MCQ (AskUserQuestion), option descriptions of 200 characters or
  fewer, with room for a comment. Example: after a run with HOLDs, ask "Send the native-reader checklists
  now?" with options *Send Hindi + Telugu*, *Hindi only*, *Not yet*.

## How a run goes

1. **Find the bundle.** A pilgrim-compose output folder (`out/` with `bundle.json`, `paste/`, `cards/`), or a
   `bundle.json` in the shape of `references/post-bundle.md`.
2. **Run the check** (from the repo, or `${CLAUDE_PLUGIN_ROOT}` when installed as a plugin):
   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT:-.}"/skills/pilgrim-check/scripts/check_post.py <bundle-or-out-dir>
   ```
   Exit 0 = no FAIL (each edition READY or HOLD), 1 = some FAIL, 2 = the bundle can't be read.
   Output goes to `<bundle>/check/` (`--out DIR` to put it elsewhere).
3. **Read `check/report.md`.** Fix every FAIL (the line says which rule and which guide section). Explain each
   HOLD in one line to the user: sample status, placeholders, the fact gate, the native reader, an unrendered
   card. `references/checks.md` lists every check and its source.
4. **Hand out the sheets.** `check/native-reader-hindi.md` and `check/native-reader-telugu.md` go to the
   readers; their decision goes back into `bundle.json` → `editions.<ed>.native_reader`
   (`{name, decision: approved | approved-with-changes | rejected, at}`), then re-run.
   `check/paste-and-post.md` goes to the person who publishes: per edition, the order (voice first; FC card
   first), the card image, the caption to paste, the voice script and the ticks from E7 section 11.
5. **Report** to the user: per edition READY / HOLD / FAIL and what clears each HOLD. Never say "ready to
   post" while any HOLD remains.

## What it checks (details in `references/checks.md`)

| Check | Rule |
|---|---|
| `caps` | card words and code points (F1/F3/FC/N1 40, TE 33; P1 52, TE 43), source line length, caption as typed (F1/F3 400-450, FC 480-500, P1/N1 body + block + whole) |
| `source-line` | card source line and caption `> ` source line present; press marker while a date rests on press |
| `link` | the fact sheet's link on its own line, full domain, no shortener |
| `dates`, `fact-gate` | every printed date is in the fact sheet and rests on tier 1; weekdays match; FC shows the right date large |
| `placeholders` | `[...]` holes and a null `as_of` are listed (HOLD) |
| `never-link` | `sources/do-not-use.md` domains, `shrigangasabha.org`, card + caption + voice + fact-sheet URLs |
| `reaction-block`, `emoji` | only on P1/N1, last lines after the share line, 🙏 👍 ❤️ 😢 roles; none on F1/F3/FC; no 🙏 on FC |
| `channel-mark` | the card's top label is the channel name in the edition's script (E4 3, D53-PIL) |
| `sample-mark` | SAMPLE watermark until approved; approved needs approval + a checked, non-sample fact sheet |
| `operator-approval` | EN and HI approved by the operator (`operator_approval`) |
| `native-reader` | HR and TE approved by a named reader |
| `no-today`, `caption`, `card-image`, `voice` | no "today/आज" on cards, bold line 1, card rendered, voice script |

## beatpack

If the bundle folder was composed by beatpack's post-composer (it holds `lint.md` and `publish-sheet.md`),
the run reads beatpack's lint result too and fails an edition beatpack failed. beatpack's publish sheet stays
next to ours. Without beatpack, this skill's own script does the whole check.

## Worked example (Kumbh channel, Haridwar)

```bash
python3 skills/pilgrim-check/scripts/examples_to_bundles.py     # the 12 samples + 8 E7 samples -> bundles
python3 skills/pilgrim-check/scripts/check_post.py skills/pilgrim-check/examples/samples/kumbh-f1
```
→ `KUMBH-2027-AMRIT-01 (F1, sample): EN HOLD, HI HOLD, HR HOLD, TE HOLD`. Every edition holds on the open
fact gate (nobody has read the mela notice yet), the `[date]` placeholders, SAMPLE status and the missing
channel mark (the cards predate D53-PIL: a listed known gap); EN/HI wait for the operator, HR/TE for their reader. No FAIL.
Selftest: `python3 skills/pilgrim-check/scripts/selftest.py` (20 samples hold, 30 broken rules fail, an
approved post is READY).

## Files

`scripts/check_post.py` (the check), `scripts/pilgrim_rules.py` (every cap, label and list as data),
`scripts/examples_to_bundles.py`, `scripts/selftest.py`, `scripts/miniyaml.py` (vendored YAML reader);
`references/post-bundle.md`, `references/checks.md`; `examples/fact-sheets/`, `examples/samples/`.
