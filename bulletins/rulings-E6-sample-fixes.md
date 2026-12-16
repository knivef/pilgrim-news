# E6: Rulings on the four places where the golden samples disagree (K4, K6, K10, K11)

Author: Editor (hh-editor, Opus 5.5) · Written 2026-12-16 · Task: D31-BP (the editor settles the four
editorial causes the F3b posts regression pinned)
· Inputs: `hq/build/F2-beatpack.md` (F3b section and its full difference table),
`hq/editorial/E4-four-language-formats.md` (E4b), `hq/editorial/E5-correction-cards.md`, the pilgrim
channel profile `~/Claude/beatpack/tools/fixtures/pilgrim/home/packs/channels/pilgrim-whatsapp/channel.yaml`
(read only), the language packs in `~/Claude/beatpack/packs/languages/` (read only), the engine's lint
(`lib/compose/lint.py`) and counter (`lib/compose/counts.py`), read to check what the engine can produce.
Binding: D9(c), D12, D14 (40 words, Telugu 33, all five card lines), D19 (correction caption caps
EN/HI 480, HR/TE 500).

All post text below is **SAMPLE — NOT FOR PUBLICATION**. Every Hindi, Roman Hindi and Telugu line
**needs native check** (D10, D12b, D12f). Nothing was posted, scheduled or sent. Nothing in
`~/Claude/beatpack` was edited: the builder applies the profile and pack changes in the YAML block (§3).

---

## Bottom line

1. **R1, K4 "today" in the correction body:** no edition says "today". The English sample follows
   E5's own pack phrase (`Our {time} post said`), and the Hindi, Roman Hindi and Telugu pack phrases drop
   `आज` / `aaj` / `ఈ రోజు`. The pack had "today" fixed in the phrase, so it would be false whenever a
   correction goes out the day after the wrong post. Golden text changes in E5 (4 captions), and pack
   data changes in 3 language packs.
2. **R2, K6 caption owner form:** captions use the **long** form, as the F1 alert caption does
   (`मेला प्रशासन की घोषणा, PTI के अनुसार`). The short form stays on cards only. E5's own caption rule
   already says line 6 is "the same receipt as the alert". The engine already writes this. Golden text
   changes in E5 (3 captions), and nothing changes in the profile or packs.
3. **R3, K10 F3 English share line:** the group's fixed line, `Send this to anyone going for the holy
   dip.` The golden line also broke two other rules: share lines are fixed per group, and it used
   "tomorrow" with no date. Golden text changes in E4 (1 caption).
4. **R4, K11 F3 headline place:** the card headline names the **place** where "tomorrow" stood:
   `Haridwar, 6 Mar: 3 things to know`. The voice reads it, so "कल छह मार्च" leaves the voice and the
   relative-day lint has nothing to flag. **No lint change is needed.** Word counts are unchanged
   (39/40/40/33). Golden text changes in E4 (4 cards and 3 voices), plus one rule text in the profile.
5. **What it takes off the ledger:** K6 (3 rows) and K10 (1 row) go. K11's 4 rows drop their two
   K11 errors and keep only `budgets: card placeholders`, which is K9. The 4 K4 rows stay pinned:
   their remaining gap is engine work (the wrong post's time from a fact-sheet field, `{wrong}` as a
   drafted clause), but the golden lines in those rows are now the new text.
6. **Caps re-counted.** Card words are unchanged everywhere (D14). Correction captions, counted the
   way the engine counts them (as typed, line breaks included), are HI 451/480, HR 498/500, EN 479/480
   and TE 451/500. That count also showed the **old EN FC sample was 485, over D19's 480**. E5's "about
   479" left out the line breaks. R1 brings it back under.

---

## 1. Rulings

| Ruling | Cause | Old | New | File | Reason |
|---|---|---|---|---|---|
| R1 | K4 | EN `Our 6 am post today said the third Amrit Snan is on 14 Mar.` · pack hi-Deva `हमने आज {time} की पोस्ट में…` (and hi-Latn `aaj`, te `ఈ రోజు`) | EN `Our 6 am post said the third Amrit Snan is on 14 Mar.` · pack `हमने {time} की पोस्ट में…` (and hi-Latn, te without the day word) | E5 §5.1-5.4 caption line 2 (applied), E5 §2.2 table (applied); `packs/languages/{hi-Deva,hi-Latn,te}.yaml` `phrases.correction_body` (builder) | A fixed "today" is false the morning after, and forwarded posts live for weeks (E3 §3.2, C4 fix 8, profile `relative_day_needs_date`). The engine can't know "today" from the phrase, but it can render the wrong post's own time, and its date when that was an earlier day, from one fact-sheet field. It saves 6 characters, which brings EN under D19's 480. |
| R2 | K6 | FC caption line 6 owner `मेला प्रशासन, PTI के अनुसार` (HR, TE alike) | `मेला प्रशासन की घोषणा, PTI के अनुसार` · `mela prashasan ki ghoshna, PTI ke anusar` · `మేళా యంత్రాంగం ప్రకటన, PTI ప్రకారం` | E5 §5.1, 5.2, 5.4 caption line 6; E5 §4.1 line 6 (applied) | E5 §4.1 already calls line 6 "the same receipt as the alert", and the F1 caption (byte-equal today) uses the long form. The long form says what PTI reported: the administration's *announcement*. Captions are not word-capped (E4 §8.3). The short form exists for the card's tight cap (pack comment on `reported_by_card`). The engine already composes the long form in captions. |
| R3 | K10 | F3 EN caption last line `Going tomorrow, or know someone who is? Send this to them.` | `Send this to anyone going for the holy dip.` | E4 §9 F3·EN caption (applied) | Share lines are fixed per group, byte for byte (E4 §3, profile `fixed_lines_match_pack`). The same card already uses the group line, and so do the HI, HR and TE captions. The old line also said "tomorrow" with no date (`relative_day_needs_date`). The engine produces it from `groups.kumbh.share_line`. |
| R4 | K11 | F3 card headline `Tomorrow, 6 Mar: 3 things to know` · `कल 6 मार्च: 3 बातें जान लें` · `Kal 6 March: 3 batein jaan lein` · `రేపు మార్చి 6: 3 విషయాలు తెలుసుకోండి`; voice `कल छह मार्च` / `Tomorrow, the sixth of March` / `రేపు, మార్చి ఆరు` | `Haridwar, 6 Mar: 3 things to know` · `हरिद्वार, 6 मार्च: 3 बातें जान लें` · `Haridwar, 6 March: 3 batein jaan lein` · `హరిద్వార్, మార్చి 6: 3 విషయాలు తెలుసుకోండి`; voice `हरिद्वार, छह मार्च` / `Haridwar, the sixth of March` / `హరిద్వార్, మార్చి ఆరు` | E4 §9 F3 cards and voices (applied); profile `formats.checklist.parts[card].lines[role=headline].rule` (builder) | The Kumbh channel covers three cities (Haridwar, Nashik, Ujjain), so a forwarded card must say which one. The profile already requires place and date in every headline (`line_must_carry`; F1 rule "Names the place and the date"). HI, HR and TE are at the D14 cap (40/40/33), so the place has to replace a word, and "tomorrow" is the one that goes stale when forwarded. The date already tells the evening reader it is tomorrow. This removes both K11 lint errors with no lint change. |

### R1 in full (K4: the correction body)

**The one form:** `correction_body` names our wrong post by **its own time**, never by "today".

| Edition | Old (golden caption line 2) | New | Status |
|---|---|---|---|
| EN | `Our 6 am post today said the third Amrit Snan is on 14 Mar. That was wrong.` | `Our 6 am post said the third Amrit Snan is on 14 Mar. That was wrong.` | applied in E5 §5.3 |
| HI | `हमने आज सुबह 6 बजे की पोस्ट में लिखा था कि तीसरा अमृत स्नान 14 मार्च को है। यह गलत था।` | `हमने सुबह 6 बजे की पोस्ट में लिखा था कि तीसरा अमृत स्नान 14 मार्च को है। यह गलत था।` | applied in E5 §5.1 · needs native check |
| HR | `Humne aaj subah 6 baje ki post mein likha tha ki teesra Amrit Snan 14 March ko hai. Yeh galat tha.` | `Humne subah 6 baje ki post mein likha tha ki teesra Amrit Snan 14 March ko hai. Yeh galat tha.` | applied in E5 §5.2 · needs native check |
| TE | `ఈ రోజు ఉదయం 6 గంటల పోస్టులో అర్ధ కుంభమేళా మూడో అమృత స్నానం మార్చి 14న అని రాశాం. అది తప్పు.` | `ఉదయం 6 గంటల పోస్టులో అర్ధ కుంభమేళా మూడో అమృత స్నానం మార్చి 14న అని రాశాం. అది తప్పు.` | applied in E5 §5.4 · needs native check |

Pack phrase `phrases.correction_body` (builder):

| Pack | Old | New |
|---|---|---|
| `en.yaml` | `Our {time} post said {wrong}. That was wrong.` | unchanged |
| `hi-Deva.yaml` | `हमने आज {time} की पोस्ट में लिखा था कि {wrong}। यह गलत था।` | `हमने {time} की पोस्ट में लिखा था कि {wrong}। यह गलत था।` |
| `hi-Latn.yaml` | `Humne aaj {time} ki post mein likha tha ki {wrong}. Yeh galat tha.` | `Humne {time} ki post mein likha tha ki {wrong}. Yeh galat tha.` |
| `te.yaml` | `ఈ రోజు {time} పోస్టులో {wrong} అని రాశాం. అది తప్పు.` | `{time} పోస్టులో {wrong} అని రాశాం. అది తప్పు.` |

**What the `{time}` slot holds** (written into E5 §2.2; the engine work stays under K4):
- The **wrong post's** time, not the re-check time (6 am, not 6:40). It needs a fact-sheet field,
  for example `correction.wrong_post_at` (a datetime).
- On the hour, no `:00`: `6 am`, `सुबह 6 बजे`, `subah 6 baje`, `ఉదయం 6 గంటల`. This is E4's existing
  time style (§4.2 `subah 4 baje`, §5.4 `ఉదయం 4 గంటలకు`), not a new rule.
- **No zone label in the body.** E4 §6 labels IST on times a reader acts on and in the stamp. Our
  own earlier post's time is a reference, and the caption's stamp two lines below already says IST.
- **If the wrong post went out on an earlier day than the correction,** the slot carries that
  date in the pack's short form: `28 Feb, 6 am` / `28 फ़रवरी, सुबह 6 बजे` / `28 February, subah 6 baje`
  / `ఫిబ్రవరి 28, ఉదయం 6 గంటల`. The engine decides this from data (the date of `wrong_post_at` against
  the date of `as_of`), so no language word is needed.

Why not "Our 1 Mar, 6 am post said" every time: it is always true, but it costs 7 characters, which
puts EN at 486/480. It also repeats the date the stamp gives two lines below. The date shows only
when it tells the reader something.

### R2 in full (K6: the caption's owner form)

**The one form:** card source line uses the short owner form (`reported_by_card`); every caption
source line uses the long one (`reported_by`). F1 already does this. FC now does too.

| Edition | Old (FC caption line 6) | New | Status |
|---|---|---|---|
| HI | `> 1 मार्च 2027, सुबह 6:40 बजे तक की जानकारी · स्रोत: मेला प्रशासन, PTI के अनुसार` | `> 1 मार्च 2027, सुबह 6:40 बजे तक की जानकारी · स्रोत: मेला प्रशासन की घोषणा, PTI के अनुसार` | applied in E5 §5.1 · needs native check |
| HR | `> 1 March 2027, subah 6:40 baje tak ki jankari · Srot: mela prashasan, PTI ke anusar` | `> 1 March 2027, subah 6:40 baje tak ki jankari · Srot: mela prashasan ki ghoshna, PTI ke anusar` | applied in E5 §5.2 · needs native check |
| TE | `> మార్చి 1, 2027, ఉదయం 6:40 గంటల నాటికి సమాచారం · మూలం: మేళా యంత్రాంగం, PTI ప్రకారం` | `> మార్చి 1, 2027, ఉదయం 6:40 గంటల నాటికి సమాచారం · మూలం: మేళా యంత్రాంగం ప్రకటన, PTI ప్రకారం` | applied in E5 §5.4 · needs native check |
| EN | `… Source: Haridwar mela administration, as reported by PTI` | unchanged (already the F1 caption's form) | — |

Also in E5 §4.1, line 6's budget: `≤ 90` → `about 90; may wrap, never trimmed`. The EN golden line
was already 90 characters, and HR's long form is 95. E4 §8.3 says never to cut the owner or the
"as reported by" marker, so this line may wrap.

No profile or pack change: the composer already writes `reported_by` in captions (F3b's "Got" column
for K6 is exactly the new text).

### R3 in full (K10: the F3 English share line)

| Where | Old | New | Status |
|---|---|---|---|
| E4 §9 F3·EN caption, last line | `Going tomorrow, or know someone who is? Send this to them.` | `Send this to anyone going for the holy dip.` | applied |

F3 EN caption: 340 characters as typed (budget 400). No profile change. `groups.kumbh.share_line.en`
already holds the new text.

### R4 in full (K11: the F3 headline place)

| Edition | Old card headline | New card headline | Card count (words · code points) | Status |
|---|---|---|---|---|
| EN | `Tomorrow, 6 Mar: 3 things to know` | `Haridwar, 6 Mar: 3 things to know` | 39 (3·7·9·11·9) · 179 → 179 / 190 | applied |
| HI | `कल 6 मार्च: 3 बातें जान लें` | `हरिद्वार, 6 मार्च: 3 बातें जान लें` | 40 (3·7·9·12·9) · 162 → 169 / 175 | applied · needs native check |
| HR | `Kal 6 March: 3 batein jaan lein` | `Haridwar, 6 March: 3 batein jaan lein` | 40 (3·7·9·12·9) · 182 → 188 / 190 | applied · needs native check |
| TE | `రేపు మార్చి 6: 3 విషయాలు తెలుసుకోండి` | `హరిద్వార్, మార్చి 6: 3 విషయాలు తెలుసుకోండి` | 33 (3·6·9·10·5) · 191 → 197 / 200 | applied · needs native check |

Re-counted by script with E4 §8.1's method (all five lines, split on spaces, `·` and `[QR]` not
counted, code points without spaces). Every card is within D14. TE is at the 33-word cap with 3 code
points to spare, and HR has 2 code points to spare.

Voice (D9c: the voice reads the card headline):

| Edition | Old | New | Status |
|---|---|---|---|
| HI | `हर हर गंगे। कल छह मार्च: तीन बातें जान लें।` | `हर हर गंगे। हरिद्वार, छह मार्च: तीन बातें जान लें।` | applied · needs native check |
| HR | the HI recording | the HI recording | — |
| EN | `Har Har Gange. Tomorrow, the sixth of March: three things to know.` | `Har Har Gange. Haridwar, the sixth of March: three things to know.` | applied |
| TE | `హర హర గంగే. రేపు, మార్చి ఆరు: మూడు విషయాలు తెలుసుకోండి.` | `హర హర గంగే. హరిద్వార్, మార్చి ఆరు: మూడు విషయాలు తెలుసుకోండి.` | applied · needs native check |

The caption headlines were already right (`Haridwar Amrit Snan, Sat 6 Mar: 3 things`) and are unchanged.
E4 §9's F3 intro now states the rule.

**Profile rule text (builder).** The F3 card headline's `rule` is what a drafting model reads, and
today it asks for the old form:
- old: `The date sits beside the word tomorrow: 'Tomorrow, 6 Mar: 3 things to know'.`
- new: `Place and date, no today or tomorrow: 'Haridwar, 6 Mar: 3 things to know'. The place takes the word 'tomorrow' had, so the count is unchanged; the date tells the evening reader it is tomorrow and stays true when forwarded.`

The relative-day lint's blind spot (it reads only digits, so `कल छह मार्च` fails) is no longer hit
by any golden sample. Whether a voice line may ever say "tomorrow" with the date in words is left as
an open point (§5, point 4). Nothing in the golden samples needs it now.

---

## 2. Effect on the known-diffs ledger (`tools/fixtures/pilgrim/posts-known-diffs.json`)

| Cause | Rows now | After the builder regenerates the golden captions and cards and updates the F3 replay drafts |
|---|---|---|
| K4 | 4 | **Stay pinned**, with the new golden line 2 (no "today"). They close when the engine reads the wrong post's time and drafts `{wrong}` as a clause. The ledger's K4 note should lose its "Also editorial" sentence. |
| K6 | 3 | **Removed**: composed = golden. |
| K10 | 1 | **Removed**: composed = golden. |
| K11 | 4 | The `line_must_carry` and `relative_day_needs_date` errors go. Each row keeps only `budgets: card placeholders`, so they are re-pinned under **K9** and the K11 cause is deleted. |
| K1, K2, K3, K5, K7, K8, K9 | — | Untouched. The F3 card's code points change (HI, HR, TE), so the K9 "kit count == lint count" rows need their golden numbers refreshed. |

Expected effect on the 7.2 line counts (estimate, the regression is the judge): FC from 29/52 to 32/52
byte-equal lines (K6 ×3), and F3 from 23/48 to 24/48 (K10). The F3 card headline lines were already
pinned only under K11's lint rows. Once the drafts match, they stay byte-equal.

---

## 3. Machine-readable rulings (for the builder)

Paths under `repo:` are relative to `~/Claude/beatpack`. `golden_text` entries are **already applied**
in `hq/editorial/` and are listed so the builder can regenerate the fixtures (`make_golden_posts.py`
records the sha256 of E4 and E5, so those hashes change). `profile` and `pack` entries are **not
applied**: the builder applies them, in the fixture copy and in every other copy listed.

```yaml
e6_rulings:
  decision: D31-BP
  date: "2026-12-16"
  by: hh-editor
  native_check: [hi-Deva, hi-Latn, te]     # every changed line in these editions is an AI draft
  rulings:
    - id: R1
      cause: K4
      form: "correction_body names the wrong post by its own time; no edition says today"
      golden_text:                           # applied in hq/editorial/E5-correction-cards.md
        - {file: E5, where: "§5.3 caption line 2", edition: en,
           old: "Our 6 am post today said the third Amrit Snan is on 14 Mar. That was wrong.",
           new: "Our 6 am post said the third Amrit Snan is on 14 Mar. That was wrong."}
        - {file: E5, where: "§5.1 caption line 2", edition: hi-Deva,
           old: "हमने आज सुबह 6 बजे की पोस्ट में लिखा था कि तीसरा अमृत स्नान 14 मार्च को है। यह गलत था।",
           new: "हमने सुबह 6 बजे की पोस्ट में लिखा था कि तीसरा अमृत स्नान 14 मार्च को है। यह गलत था।"}
        - {file: E5, where: "§5.2 caption line 2", edition: hi-Latn,
           old: "Humne aaj subah 6 baje ki post mein likha tha ki teesra Amrit Snan 14 March ko hai. Yeh galat tha.",
           new: "Humne subah 6 baje ki post mein likha tha ki teesra Amrit Snan 14 March ko hai. Yeh galat tha."}
        - {file: E5, where: "§5.4 caption line 2", edition: te,
           old: "ఈ రోజు ఉదయం 6 గంటల పోస్టులో అర్ధ కుంభమేళా మూడో అమృత స్నానం మార్చి 14న అని రాశాం. అది తప్పు.",
           new: "ఉదయం 6 గంటల పోస్టులో అర్ధ కుంభమేళా మూడో అమృత స్నానం మార్చి 14న అని రాశాం. అది తప్పు."}
      pack:                                  # NOT applied: builder
        - {repo: packs/languages/hi-Deva.yaml, path: phrases.correction_body,
           old: "हमने आज {time} की पोस्ट में लिखा था कि {wrong}। यह गलत था।",
           new: "हमने {time} की पोस्ट में लिखा था कि {wrong}। यह गलत था।"}
        - {repo: packs/languages/hi-Latn.yaml, path: phrases.correction_body,
           old: "Humne aaj {time} ki post mein likha tha ki {wrong}. Yeh galat tha.",
           new: "Humne {time} ki post mein likha tha ki {wrong}. Yeh galat tha."}
        - {repo: packs/languages/te.yaml, path: phrases.correction_body,
           old: "ఈ రోజు {time} పోస్టులో {wrong} అని రాశాం. అది తప్పు.",
           new: "{time} పోస్టులో {wrong} అని రాశాం. అది తప్పు."}
        - {repo: packs/languages/en.yaml, path: phrases.correction_body, change: none}
      also_copies:                           # same three edits, where these copies are still kept in step
        - "~/Claude/beatpack/docs/spec-files/packs/languages/{hi-Deva,hi-Latn,te}.yaml"
        - "hq/framework/F1-spec/packs/languages/hi-Deva.yaml"
      time_slot:                             # engine work, stays under K4 (not an editorial change)
        value: "the wrong post's time (fact-sheet field, e.g. correction.wrong_post_at), not as_of"
        on_the_hour: "no :00 (6 am, सुबह 6 बजे, subah 6 baje, ఉదయం 6 గంటల), per E4 4.2 and 5.4"
        zone_label: none                     # the caption's stamp carries IST
        earlier_day: "prefix the pack's short date: '28 Feb, 6 am'; decided from data (date of wrong_post_at != date of as_of)"
      ledger: {K4: "keep the 4 rows; refresh their golden text; drop the 'Also editorial' sentence from the cause note"}

    - id: R2
      cause: K6
      form: "card source line = short owner (reported_by_card); every caption source line = long owner (reported_by)"
      golden_text:                           # applied in hq/editorial/E5-correction-cards.md
        - {file: E5, where: "§5.1 caption line 6", edition: hi-Deva,
           old: "> 1 मार्च 2027, सुबह 6:40 बजे तक की जानकारी · स्रोत: मेला प्रशासन, PTI के अनुसार",
           new: "> 1 मार्च 2027, सुबह 6:40 बजे तक की जानकारी · स्रोत: मेला प्रशासन की घोषणा, PTI के अनुसार"}
        - {file: E5, where: "§5.2 caption line 6", edition: hi-Latn,
           old: "> 1 March 2027, subah 6:40 baje tak ki jankari · Srot: mela prashasan, PTI ke anusar",
           new: "> 1 March 2027, subah 6:40 baje tak ki jankari · Srot: mela prashasan ki ghoshna, PTI ke anusar"}
        - {file: E5, where: "§5.4 caption line 6", edition: te,
           old: "> మార్చి 1, 2027, ఉదయం 6:40 గంటల నాటికి సమాచారం · మూలం: మేళా యంత్రాంగం, PTI ప్రకారం",
           new: "> మార్చి 1, 2027, ఉదయం 6:40 గంటల నాటికి సమాచారం · మూలం: మేళా యంత్రాంగం ప్రకటన, PTI ప్రకారం"}
        - {file: E5, where: "§4.1 table, line 6 budget", old: "≤ 90", new: "about 90; may wrap, never trimmed"}
      profile: none
      pack: none
      ledger: {K6: "remove the 3 rows and the cause"}

    - id: R3
      cause: K10
      form: "the group's fixed share line, in the caption as on the card"
      golden_text:                           # applied in hq/editorial/E4-four-language-formats.md
        - {file: E4, where: "§9 F3·EN caption, last line", edition: en,
           old: "Going tomorrow, or know someone who is? Send this to them.",
           new: "Send this to anyone going for the holy dip."}
      profile: none                          # groups.kumbh.share_line.en already holds the new text
      ledger: {K10: "remove the 1 row and the cause"}

    - id: R4
      cause: K11
      form: "F3 card headline = place + date; the place replaces today/tomorrow; the voice reads it"
      golden_text:                           # applied in hq/editorial/E4-four-language-formats.md
        - {file: E4, where: "§9 F3·EN card line 2", edition: en,
           old: "Tomorrow, 6 Mar: 3 things to know", new: "Haridwar, 6 Mar: 3 things to know"}
        - {file: E4, where: "§9 F3·HI card line 2", edition: hi-Deva,
           old: "कल 6 मार्च: 3 बातें जान लें", new: "हरिद्वार, 6 मार्च: 3 बातें जान लें"}
        - {file: E4, where: "§9 F3·HR card line 2", edition: hi-Latn,
           old: "Kal 6 March: 3 batein jaan lein", new: "Haridwar, 6 March: 3 batein jaan lein"}
        - {file: E4, where: "§9 F3·TE card line 2", edition: te,
           old: "రేపు మార్చి 6: 3 విషయాలు తెలుసుకోండి", new: "హరిద్వార్, మార్చి 6: 3 విషయాలు తెలుసుకోండి"}
        - {file: E4, where: "§9 F3·EN voice", edition: en,
           old: "Tomorrow, the sixth of March: three things to know.", new: "Haridwar, the sixth of March: three things to know."}
        - {file: E4, where: "§9 F3·HI voice", edition: hi-Deva,
           old: "कल छह मार्च: तीन बातें जान लें।", new: "हरिद्वार, छह मार्च: तीन बातें जान लें।"}
        - {file: E4, where: "§9 F3·TE voice", edition: te,
           old: "రేపు, మార్చి ఆరు: మూడు విషయాలు తెలుసుకోండి.", new: "హరిద్వార్, మార్చి ఆరు: మూడు విషయాలు తెలుసుకోండి."}
      counts:                                # E4 8.1 method; D14 caps
        en: {words: 39, codepoints: 179, cap: "40 / 190"}
        hi-Deva: {words: 40, codepoints: 169, was: 162, cap: "40 / 175"}
        hi-Latn: {words: 40, codepoints: 188, was: 182, cap: "40 / 190"}
        te: {words: 33, codepoints: 197, was: 191, cap: "33 / 200"}
      profile:                               # NOT applied: builder
        - file: packs/channels/pilgrim-whatsapp/channel.yaml
          copies:
            - "~/Claude/beatpack/tools/fixtures/pilgrim/home/packs/channels/pilgrim-whatsapp/channel.yaml"
            - "~/Claude/beatpack/docs/spec-files/packs/channels/pilgrim-whatsapp/channel.yaml"
            - "hq/framework/F1-spec/packs/channels/pilgrim-whatsapp/channel.yaml"
            - "<project>/.beatpack/packs/channels/pilgrim-whatsapp/channel.yaml (when it exists; not on disk 2026-12-16)"
          path: "formats.checklist.parts[id=card].lines[role=headline].rule"
          old: "The date sits beside the word tomorrow: 'Tomorrow, 6 Mar: 3 things to know'."
          new: "Place and date, no today or tomorrow: 'Haridwar, 6 Mar: 3 things to know'. The place takes the word 'tomorrow' had, so the count is unchanged; the date tells the evening reader it is tomorrow and stays true when forwarded."
          note: "Regenerate tools/fixtures/bad/*.yaml if make_bad.py copies this profile."
      fixtures:                              # builder, from the golden_text above
        - {repo: tools/fixtures/pilgrim/posts/KUMBH-2027-AMRIT-01-EVE/drafts.yaml, path: "hi-Deva.card.headline", new: "हरिद्वार, 6 मार्च: 3 बातें जान लें"}
        - {repo: tools/fixtures/pilgrim/posts/KUMBH-2027-AMRIT-01-EVE/drafts.yaml, path: "hi-Deva.voice.headline", new: "हरिद्वार, छह मार्च: तीन बातें जान लें।"}
        - {repo: tools/fixtures/pilgrim/posts/KUMBH-2027-AMRIT-01-EVE/drafts.yaml, path: "en.card.headline", new: "Haridwar, 6 Mar: 3 things to know"}
        - {repo: tools/fixtures/pilgrim/posts/KUMBH-2027-AMRIT-01-EVE/drafts.yaml, path: "en.voice.headline", new: "Haridwar, the sixth of March: three things to know."}
        - {repo: tools/fixtures/pilgrim/posts/KUMBH-2027-AMRIT-01-EVE/drafts.yaml, path: "te.card.headline", new: "హరిద్వార్, మార్చి 6: 3 విషయాలు తెలుసుకోండి"}
        - {repo: tools/fixtures/pilgrim/posts/KUMBH-2027-AMRIT-01-EVE/drafts.yaml, path: "te.voice.headline", new: "హరిద్వార్, మార్చి ఆరు: మూడు విషయాలు తెలుసుకోండి."}
        - {repo: "tools/fixtures/pilgrim/golden/cards/f3-{en,hi,hr,te}.json", key: headline, new: "the four card headlines above"}
      lint: none                             # no lint change needed
      ledger: {K11: "delete the cause; re-pin the 4 rows' remaining 'budgets: card placeholders' error under K9"}

  regenerate:
    - "python3 tools/fixtures/pilgrim/make_golden_posts.py   # E4 and E5 sha256 change"
    - "python3 tools/regress.py pilgrim                      # then prune the ledger as in each ruling"
  outside_the_repo:                          # owners other than the builder
    - {file: "hq/design/D2-cards/cards/f3-{en,hi,hr,te}.json", key: headline, owner: designer, then: "re-render out/f3-*.png and re-run the checker"}
```

---

## 4. What I checked

- **Counts** were run by script on the new text. F3 cards: words 39/40/40/33 (unchanged), code
  points 179/169/188/197. FC captions, as typed with line breaks, the way `lib/compose/counts.py`
  counts them: 479/451/498/451 (EN/HI/HR/TE) against 480/480/500/500. F3 EN caption 340/400. No FC
  card changed, so the FC card counts (38/38/38/31) stand.
- **Lint, by reading the code** (not run here, since I don't run the repo's tools): `line_must_carry`
  finds the entity in the new F3 headlines (`Haridwar` / `हरिद्वार` / `హరిద్వార్` are the glossary forms
  the F1 headlines already match). `relative_day_needs_date` no longer sees `कल` / `tomorrow` / `రేపు` in
  the F3 card, caption or voice, or `आज` / `aaj` / `ఈ రోజు` in the FC caption.
- **Digits:** no ruling adds or removes a digit, so the digit order in the ledger's K7 and K9 rows
  is unaffected by these changes.
- **E4-preview.html** shows F1 only. No F3 or FC text is in it, so it needs no change.
- **Neutrality and sourcing:** no ruling changes a fact, a source, or the "as reported by PTI"
  marker. R2 makes the receipt fuller, not shorter.

---

## 5. Open points (for the PM; nothing here needs the user now)

1. **HR correction caption has 2 characters to spare (498/500).** If the Hindi reader picks `भूल
   सुधार` / `Bhool sudhar` as the band (an E5 option), the head line adds 6 characters and HR goes to
   504. The fix then is to trim the optional context line (`Baki do tareekhein, 6 aur 8 March, sahi
   thin.` → `6 aur 8 March sahi thin.`), not to drop the receipt. Raising HR's cap would be a D19
   change for the user.
2. **No zone label in the correction body** (R1) reads E4 §6 "Times in IST, labelled" as covering
   times a reader acts on and the stamp. If the PM reads it as every time, EN becomes `Our 6 am IST
   post said` and the caption is 483/480: trim the context line as in point 1.
3. **"Tomorrow" leaves the F3 card** (R4). The evening post's urgency now rests on the date, the
   evening slot and the caption. If the Kumbh pilot week's reader log shows evening readers missing
   it, the fallback is `Haridwar, tomorrow 6 Mar: 3 things`. That drops "to know" / "जान लें" to stay
   at the cap. It keeps today's lint rules, but the voice would need the lint's number-word blind spot
   fixed. Review after the pilot, not before.
4. **Lint blind spot, left as is.** `relative_day_needs_date` checks for digits, so a voice line
   with the date in words (`कल छह मार्च`) fails even though the date is there. No golden sample needs
   this now. If a later format needs "tomorrow" in a voice line, the lint should read the pack's
   number words for voice parts (engine change, F-task).
5. **Native check.** Every changed HI, HR and TE line is an AI draft. Specific asks for the readers:
   `हमने सुबह 6 बजे की पोस्ट में` (without `आज`) reads naturally; `ఉదయం 6 గంటల పోస్టులో` as a sentence
   opener; `హరిద్వార్, మార్చి 6:` in a headline.
6. **K4 engine work stays.** The rows close only when the fact sheet carries the wrong post's time
   and the composer takes `{wrong}` as a drafted clause. That is the builder's Q2 scope ("close every
   engine gap"), not editorial.
7. **Designer.** `hq/design/D2-cards/cards/f3-*.json` still carry the old headlines. The designer
   changes them and re-renders. The FC JSONs in `hq/editorial/E5-correction-cards/` need no change.
