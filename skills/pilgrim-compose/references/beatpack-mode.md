# beatpack mode (when beatpack is installed)

`python3 scripts/compose_bundle.py detect` reports `mode: beatpack` when it finds beatpack
(`$BEATPACK_DIR` or `~/Claude/beatpack`) **and** a home with the pilgrim profile
(`$BEATPACK_HOME`, else the test fixture `tools/fixtures/pilgrim/home`). Otherwise `mode: guides`:
draft from the references here.

## What beatpack adds

beatpack's `post-composer` renders fixed lines, dates, weekdays, source lines and links from its
packs, lints every post (digits match the fact sheet, names from the glossary, caps, banned links)
and writes checklists and a publish sheet. Use it as a **second lint and the source of fixed
strings**; the pilgrim bundle (this skill's output) stays the hand-off to pilgrim-check.

```bash
BP=~/Claude/beatpack
HOME_BP=${BEATPACK_HOME:-$BP/tools/fixtures/pilgrim/home}   # copy it first: compose writes <home>/posts/
cp -R "$HOME_BP" /tmp/bp-home
python3 $BP/skills/post-composer/scripts/compose.py check-sheet --home /tmp/bp-home --channel pilgrim-whatsapp --sheet fact-sheet.yaml
python3 $BP/skills/post-composer/scripts/compose.py prompt      --home /tmp/bp-home --channel pilgrim-whatsapp --sheet fact-sheet.yaml --date 2027-03-06
#   -> prompt.md lists only the `from: draft` lines; write them to drafts.yaml (<lang>: {<part>: {<line>: text}})
python3 $BP/skills/post-composer/scripts/compose.py compose     --home /tmp/bp-home --channel pilgrim-whatsapp --sheet fact-sheet.yaml --drafts drafts.yaml --date 2027-03-06
#   -> /tmp/bp-home/posts/pilgrim-whatsapp/<date>/<id>/post.<ED>.yaml, lint.md, checklists, publish-sheet.md
```

Then copy each edition's card lines and caption from `post.<ED>.yaml` into `bundle.json` and run
this skill's build (it adds the channel mark, reaction-block, D53 voice and render checks beatpack
does not make for the pilgrim bundle).

Rules carried over from post-composer: never set `check.status: checked`; never write a fixed line
or a date yourself in `drafts.yaml`; a `derive` edition (HR) gets no drafts, the script transliterates.

## Known differences (16 Dec 2026, beatpack main 3a2c2ea)

- The fixture home has no source registry, so `link_domain_in_registry` fails there; it is not a
  post error. A real home runs source-scout first.
- beatpack's P1 replay drafts put the caption body in the voice part; this skill writes the voice
  from `voice.md` instead (D53-PIL: festival/snan days only).
- Code points: beatpack and Prismcast count a P1 table row as `label: value`, so totals can differ
  from E7's hand counts by ±1; caps still hold.
