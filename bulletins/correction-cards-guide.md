# E5: Correction card in four editions (English, Hindi, Hindi Roman, Telugu)

Author: Editor (hh-editor, Opus 5.5) · Written 2026-12-14 · Task E5
· Builds on: hq/DECISIONS.md D9-D16 (binding), launch guide rule 6 (`hq/inputs/pilgrim-channels-launch-guide.pdf`),
`hq/editorial/E3-whatsapp-announcement-formats.md` §3.8 and §5 (the Hindi and English correction template),
`hq/reviews/C4-whatsapp-formats.md` (Q5 default: correct, then delete), `hq/editorial/E4-four-language-formats.md`
(E4b: caps, scheme, glossary, runbook), `hq/framework/F1-spec.md` §4.5 findings 1 and 2.
Card JSON: `hq/editorial/E5-correction-cards/fc-{en,hi,hr,te}.json`.

Every card, caption and voice script below is a **SAMPLE — NOT FOR PUBLICATION**. The case is
invented to show the format. Nothing was posted, scheduled, created or sent. Every Hindi, Roman
Hindi and Telugu line is an AI draft and **needs native check** (D10, D12b, D12f).

---

## Changes in E6 (2026-12-16)

The editor's rulings in `hq/editorial/E6-golden-rulings.md` (D31-BP) changed the caption samples in
§5 and the phrase table in §2.2. The four cards and their JSON files are unchanged.

1. **No "today" in the correction body, in any edition** (E6 ruling R1, cause K4). The English
   sample now matches its own pack phrase `Our {time} post said {wrong}.`; the Hindi, Roman Hindi and
   Telugu phrases drop `आज` / `aaj` / `ఈ రోజు`, which would be false when the correction goes out the
   day after the wrong post. `{time}` is the wrong post's time; when the wrong post went out on an
   earlier day than the correction, the slot carries that day's date too (`28 Feb, 6 am`).
2. **The caption's source line uses the owner's long form, as the F1 alert caption does** (E6
   ruling R2, cause K6): `मेला प्रशासन की घोषणा, PTI के अनुसार` / `mela prashasan ki ghoshna, PTI ke
   anusar` / `మేళా యంత్రాంగం ప్రకటన, PTI ప్రకారం`. The card keeps the short form. EN was already the same.
3. **Caption lengths are now exact**, counted as the engine counts them (as typed, line breaks
   included): HI 451/480, HR 498/500, EN 479/480, TE 451/500. The old "about 479" for EN was 485 by
   that count, over D19's 480; ruling R1 brings it back under.

HI, HR and TE lines changed here still **need native check**.

---

## Bottom line

1. **The correction card keeps the launch card's five lines.** The greeting line becomes the
   correction word (`Correction` · `सुधार` · `Sudhar` · `సవరణ`); the headline says what changed, right
   fact first ("third Amrit Snan is 14 Apr, not 14 Mar"); the big fact line shows only the right
   fact; then the date-and-source line with the time; then the share line. The share line asks
   people to send the fix to whoever got the wrong post.
2. **Telugu now has its four correction phrases** (heading, body, removal note, share line). This
   was F1 finding 1, the pilot blocker. The Telugu reader approves them before the pilot.
3. **All four sample cards fit D14:** EN 38/40 words, HI 38/40, HR 38/40, TE 31/33 words and
   153/200 code points. They render with the D2 renderer and pass its checker: no overflow, smallest
   text 48 px, Telugu source line 52 px. The cards have no photo, so a correction never looks like a
   normal alert.
4. **Order of work: post the correction first, then delete the wrong card *and* its voice note.**
   So the removal line now reads "we are removing", not "we have removed": when the correction goes
   up, the old post is still there, and the line must be true at that moment.
5. **Roman Hindi fix:** `[mahina]` → `[maheena]` in E4 and E4-preview, as E4's own scheme spells it.
   The D2 card `f1-hr.json` still says `[mahina]` (listed, not edited). Two more spellings break the
   same scheme (`marg`, and the open one-syllable words `ja`, `tha`). They go to the Hindi reader (§6).

---

## 1. The case used for the samples (invented)

| | |
|---|---|
| Channel | Kumbh 2027–28, all four editions (`कुंभ 2027–28 · हिंदी`, `Kumbh 2027–28 · Hindi (Roman)`, `Kumbh 2027–28 · English`, `కుంభమేళా 2027–28 · తెలుగు`) |
| Wrong post | Mon 1 Mar 2027, 6:00 am IST: a week-ahead reminder that gave the third Amrit Snan as **14 March**. |
| Cause | A typo in the fact sheet (`2027-03-14` for `2027-04-14`). All four editions are drafted from one fact sheet, so all four carried it, and the digit lint passed because every edition matched the sheet. |
| Found | 6:25 am, by a follower's reply that the operator saw. Mesh Sankranti always falls in mid-April. |
| Re-checked | 6:40 am, against the press report the dates rest on (PTI via [ThePrint, 15 Apr 2026](https://theprint.in/india/dates-announced-for-bathing-festivals-during-ardh-kumbh-mela-in-haridwar/2905092/)) and the official site's home page `haridwarkumbh.uk.gov.in`. The official snan page is still unread (E4 Escalation 2), so the source line keeps "as reported by PTI". |
| Right fact | Third Amrit Snan: **Wed 14 Apr 2027, Mesh Sankranti.** 6 Mar and 8 Mar were right. |
| Correction posted | About 6:50 am, under an hour after the error was found. |

The Amrit Snan dates and the source are real (as in E4). The wrong post, the times and the
follower's reply are invented. Weekdays are computed: 1 Mar 2027 is a Monday, 14 Apr 2027 is a Wednesday.

---

## 2. The correction card (format FC)

### 2.1 Five lines

| Line | Alert card F1 | Correction card FC | Budget |
|---|---|---|---|
| 1 | Greeting | **Correction word** in place of the greeting (E3 §5) | 1 word |
| 2 | Headline: the action | **What changed, right fact first:** `<place>: <thing> is <right>, not <wrong>` | ≤ 11 words (TE ≤ 9) |
| 3 | One fact, large | **The right fact only**, large. Never the wrong one. | ≤ 4 words |
| 4 | Date and source | Date and source **with the time** (`as_of_time_source`); the year can drop when line 3 carries it | ≤ 80 / 75 chars |
| 5 | Share line + QR | **Correction share line** + QR | ≤ 10 words |
| Caps | 40 words over all five lines; Telugu 33 words and 200 code points (D14) | same | |

Why each choice:
- **The time stays on the stamp.** It shows that the correction is newer than the wrong post. This
  is the exception to E4 §8.3's trim step 3, which drops the time on F1 cards.
- **The headline says the right fact before the wrong one.** Someone who reads only half a line
  gets the right date. The wrong fact appears once, in smaller type, after "not".
  - **Do:** `Haridwar: third Amrit Snan is 14 Apr, not 14 Mar`
  - **Don't:** `We said 14 Mar for the third Amrit Snan` (only the wrong date gets read) ·
    `~14 Mar~ 14 Apr` (strike-through is untested on Devanagari and Telugu, and copying the text loses it; E3 §5)
- **The big fact line carries only the right fact.** The big type is what people remember.
  - **Do:** `14 Apr 2027` **Don't:** `14 Apr 2027, not 14 Mar`
- **No photo.** The correction card drops the Har Ki Pauri photo (D15), so a scroller can't mistake
  it for an ordinary alert. The renderer draws its plain warm panel behind the correction word.
  Designer follow-up: a correction style of its own (§5).
- **No apology words, no softeners.** Say what was wrong. Never "minor error", "छोटी सी गलती",
  "small mistake", and never blame a source for our own error.
- **Our error or theirs?** A correction is for **our** mistake. If the official body moves a date,
  that is a new F1 alert ("date changed", saying who changed it), not a correction.
  - **Do (their change):** `🗓️ *Haridwar: mela administration moves third Amrit Snan to …*`
  - **Don't:** a `↩ Correction` for a change we reported correctly.

### 2.2 The phrases, in all four editions (pack strings)

`{date}` in the heading is the **right** value when the topic is a date, never the wrong one and
never the date of the bad post. A pilgrim who sees only the list preview gets the right date.
Four changes from the E3 and F1 pack text, marked ✱: (a) the removal line is in the present tense
(§3, step 4); (b) the Hindi body puts `{wrong}` after `लिखा था कि`, so it can be a full clause and
avoids gender agreement (`तारीख … लिखी थी`); (c) the English body names the kind of fact
(`The correct {what} is`) instead of "the correct detail"; (d) the right fact goes on its own
caption line.

| Phrase | EN | HI (needs native check) | HR (needs native check) | TE (needs native check) |
|---|---|---|---|---|
| `correction_band` (card line 1) | Correction | सुधार | Sudhar | సవరణ |
| `correction_head` (caption line 1) | Correction: {topic}, {date} | सुधार: {topic}, {date} | Sudhar: {topic}, {date} | సవరణ: {topic}, {date} |
| `correction_body` ✱ | Our {time} post said {wrong}. That was wrong.⏎The correct {what} is {right}. | हमने {time} की पोस्ट में लिखा था कि {wrong}। यह गलत था।⏎सही है: {right}। | Humne {time} ki post mein likha tha ki {wrong}. Yeh galat tha.⏎Sahi hai: {right}. | {time} పోస్టులో {wrong} అని రాశాం. అది తప్పు.⏎సరైన {what}: {right}. |
| `correction_removed` ✱ | We are removing the earlier post so the wrong {what} goes no further. | हम पिछली पोस्ट हटा रहे हैं ताकि गलत {what} आगे न जाए। | Hum pichhli post hata rahe hain taki galat {what} aage na jaye. | తప్పు {what} వ్యాపించకుండా గత పోస్ట్ తొలగిస్తున్నాం. |
| `correction_share` | If you forwarded the earlier post, please forward this too. | जिन्हें पिछली पोस्ट भेजी थी, उन्हें यह भी भेजें | Jinhein pichhli post bheji thi, unhein yeh bhi bhejein | గత పోస్ట్ అందిన వారికి ఇది కూడా పంపండి |
| `{what}` = date | date | तारीख | tareekh | తేదీ |
| `{what}` = time | time | समय | samay | సమయం |
| `{what}` = other | detail | जानकारी | jankari | సమాచారం |

⏎ = a new line in the caption.

`{time}` in `correction_body` (E6 R1) is the **wrong post's** time, not the time of the re-check:
on the hour without `:00` (`6 am`, `सुबह 6 बजे`, `subah 6 baje`, `ఉదయం 6 గంటల`), with no zone label
(the caption's stamp carries IST). If the wrong post went out on an earlier day than the correction,
the slot carries that date too (`28 Feb, 6 am`, `28 फ़रवरी, सुबह 6 बजे`). No edition writes
"today": it is false the morning after, and a forwarded correction lives for weeks.

Notes for the readers:
- **Telugu band.** `సవరణ` is the plain word for a correction or amendment. The reader may prefer
  `దిద్దుబాటు` or `పొరపాటు సవరణ`. I found no Telugu daily's correction notice to copy (one search,
  2026-12-14, nothing usable). Whatever the reader picks goes in the band and the heading.
- **Telugu share line.** Literally "send this too to those who received the earlier post". I chose
  `అందిన వారికి` ("to those who received") over `పంపిన వారికి`, which can also mean "to those who
  sent". `గత` ("previous") could be `ముందటి` or `ఇంతకుముందు`; the reader picks.
- **Telugu `పోస్టులో` / `పోస్ట్`.** The body uses the inflected `పోస్టులో`, which needs no
  zero-width non-joiner. The card and share line use `పోస్ట్`. The reader may make these consistent.
- **Hindi band.** C4 noted that Hindi papers head corrections `भूल सुधार`. It costs one more word
  on the card (still 39/40). The Hindi reader picks; HR follows (`Bhool sudhar`).
- **HR `Humne`.** The scheme gives `hamne`; I used `Humne` to match the fixed spelling `hum`. The
  reader decides, and the choice goes in the fixed spellings.
- **Care, not pressure.** The share line names who is helped: the people who got the wrong date.
  There are no counts, no blessing and no "must" (E3 §3.6). Keep 🙏 off correction posts (C4: it
  reads as engagement farming on corrections).

---

## 3. Operator steps (guide rule 6, E3 §3.8, C4 Q5, E4 §10.2)

The clock starts when **anyone on the team** learns of the error: a follower's reply, a reader's
fix, or a second look at the source. The correction is up within the hour.

1. **Stop and check (operator, 5-10 min).** Read the source the fact rests on (tier 1; for these
   dates, the PTI report until the official snan page is read). Write down the wrong fact, the right
   fact, the source, and the time you checked. If you can't confirm the right fact within the
   hour, still correct what you know: say the post was wrong and that the right detail will follow.
   Never guess.
2. **Fill a correction fact sheet** (`correction_of: <post id>`, wrong, right, `as_of` with the
   time). Draft every edition that carried the wrong post, in the usual order HI → HR → EN → TE.
   A language slip in one edition is corrected in that edition only. A Hindi slip is checked in HR
   too (E4 §10.2.7).
3. **Approvals.** A correction is never a slot-fill: the Hindi reader (HI + HR in one pass) and the
   Telugu reader each check it, even after the pilot. EN posts on the operator's tick. If the Telugu
   reader is late, EN, HI and HR go out, and TE goes out when ticked, even past the hour
   (corrections stay true; E4 §10.2.6). If a Telugu post was never published, it posts the right
   version only and needs no correction.
4. **Post the correction in each channel:** one update, the card with its caption. Then the voice
   note (§4.3).
5. **Then deal with the wrong post**, in each channel, after the correction is up:

   | The wrong post could… | Do | The correction says |
   |---|---|---|
   | Send someone on the wrong day, to the wrong place, or to the wrong booking (a date, time, closure, route, booking window) | **Delete the wrong card and its voice note.** The voice note said the wrong fact too. | the `correction_removed` line |
   | Not move anyone (a wrong festival name beside a right date, a wrong source name) | Leave it up. If the caption can be edited (untested, T1), **add** at its end: `↩ Corrected at [time]: see the next post`. An edit is never the correction itself (E3 row 14). | no removal line |
   | Only a typo that changes no fact | Edit the caption if you can, log it, and post no card. If a deity's or place's name is misspelt, the reader decides whether it needs a correction card. | none |

6. **Log it outside WhatsApp** (updates vanish after 30 days): `corrections.jsonl` gets the post
   ids per edition, wrong, right, cause, found at, found by, correction posted at, original deleted
   at (or "kept"), and minutes from finding to correction.
7. **Fix the cause.** In this case the digit lint passed because all four editions matched a wrong
   fact sheet. Proposal for framework-evolve: a `bathing date` fact must match a date already in the
   topic pack's confirmed list, or the operator must confirm the new date in a separate step.
8. **Not on the same day as a correction:** no poll, no 🙏 test line (E3, C4).

**Do:** correction up at 6:50, then the wrong card and voice note deleted at 6:52, both logged.
**Don't:** delete first and correct later. People who saw the old post then see nothing that tells
them it was wrong. **Don't** quietly edit the old caption and call it fixed: edits send no
notification.

---

## 4. Caption and voice note

### 4.1 Caption, line by line

| Line | Content | Budget |
|---|---|---|
| 1 | `↩ *` + `correction_head` + `*` (topic with place, right date) | one line: ≈ 40 EN, 42 HR, 52 HI, 45 TE |
| 2 | `correction_body`, first half: what we said and that it was wrong | — |
| 3 | `correction_body`, second half: the right fact, with weekday and festival | — |
| 4 | Context, optional: what was right and has not changed | ≤ 60 |
| 5 | `correction_removed`, only when the wrong post is deleted | — |
| 6 | `> ` date, time and source: the same receipt as the alert caption, owner in its long form (`reported_by`, E6 R2) | about 90; may wrap, never trimmed |
| 7 | `आधिकारिक साइट:` / `Official site:` / `Aadhikarik site:` / `అధికారిక సైట్:` + domain | domain |
| 8 | `correction_share` | one line |

**Caption budget for corrections: EN and HI ≤ 480, HR ≤ 500, TE ≤ 500 characters** (ordinary
posts: 400 / 420 / 400 / 450). The extra room is for saying the wrong fact and the right fact in
full. That is still under half of the documented 1,024-character limit (E3 row 17), and the head,
the wrong fact and the right fact sit in the first three lines. The pack's caption-length lint is
only a warning, so this is a per-format number, not an exception. The emoji rule holds: `↩` is text,
plus nothing else.

### 4.2 The voice note line

The voice note reads the card (D9c): the greeting, the correction word, the headline as a sentence,
the right date once more with the year, and the share line. No source and no date-of-check (D9c).
The greeting stays in the voice even though the card swaps it out. A voice note that starts with
"Correction" sounds abrupt on a devotional channel; the card's job is to look different, the
voice's job is to sound like the channel.

### 4.3 Order: card first, voice second, for corrections only

D9's default is voice first, then the card. For a correction I recommend the reverse: the text and
card are the correction and can go up the moment they're checked, while a recording takes a person
and a few minutes. Within the hour, text first. This is an editor's default, not a guide change, so
it's Q1 below.

---

## 5. The four samples

Counts follow E4 §8.1: all five lines, words split on spaces, `·` and `[QR]` not counted, code
points without spaces. They were checked by script and by the D2 checker (§5.5). All four editions
carry the same digits: 14, 14, 14, 2027, 1, 6, 40 on the card, and also 6 and 8 in the caption.

### 5.1 FC · HI · SAMPLE — NOT FOR PUBLICATION · needs native check
Card:
```
सुधार
हरिद्वार: तीसरा अमृत स्नान 14 अप्रैल को, 14 मार्च को नहीं
14 अप्रैल 2027
1 मार्च, सुबह 6:40 बजे तक की जानकारी · स्रोत: मेला प्रशासन, PTI के अनुसार
जिन्हें पिछली पोस्ट भेजी थी, उन्हें यह भी भेजें                    [QR]
```
Count: **38 words** (1 · 11 · 3 · 14 · 9), 161 code points, source line 73 characters. Cap 40 / 175 / 75. ✓

Caption, as typed:
```
↩ *सुधार: हरिद्वार अमृत स्नान, 14 अप्रैल*
हमने सुबह 6 बजे की पोस्ट में लिखा था कि तीसरा अमृत स्नान 14 मार्च को है। यह गलत था।
सही है: 14 अप्रैल 2027, बुधवार (मेष संक्रांति)।
बाकी दो तारीखें, 6 और 8 मार्च, सही थीं।
हम पिछली पोस्ट हटा रहे हैं ताकि गलत तारीख आगे न जाए।
> 1 मार्च 2027, सुबह 6:40 बजे तक की जानकारी · स्रोत: मेला प्रशासन की घोषणा, PTI के अनुसार
आधिकारिक साइट: https://haridwarkumbh.uk.gov.in
जिन्हें पिछली पोस्ट भेजी थी, उन्हें यह भी भेजें
```
451 characters as typed, line breaks counted (budget 480). Line 1: 37.

Voice (posted after the card; about 31 words, about 14 s):
`हर हर गंगे। सुधार: हरिद्वार में तीसरा अमृत स्नान चौदह अप्रैल को है, चौदह मार्च को नहीं। चौदह अप्रैल,
दो हज़ार सत्ताईस। जिन्हें पिछली पोस्ट भेजी थी, उन्हें यह भी भेजें।`

### 5.2 FC · HR · SAMPLE — NOT FOR PUBLICATION · needs native check
Card (a line-for-line transliteration of 5.1, E4 §4):
```
Sudhar
Haridwar: teesra Amrit Snan 14 April ko, 14 March ko nahin
14 April 2027
1 March, subah 6:40 baje tak ki jankari · Srot: mela prashasan, PTI ke anusar
Jinhein pichhli post bheji thi, unhein yeh bhi bhejein                [QR]
```
Count: **38 words** (1 · 11 · 3 · 14 · 9), 173 code points, source line 77 characters. Cap 40 / 190 / 80. ✓

Caption, as typed:
```
↩ *Sudhar: Haridwar Amrit Snan, 14 April*
Humne subah 6 baje ki post mein likha tha ki teesra Amrit Snan 14 March ko hai. Yeh galat tha.
Sahi hai: 14 April 2027, Budhvar (Mesh Sankranti).
Baki do tareekhein, 6 aur 8 March, sahi thin.
Hum pichhli post hata rahe hain taki galat tareekh aage na jaye.
> 1 March 2027, subah 6:40 baje tak ki jankari · Srot: mela prashasan ki ghoshna, PTI ke anusar
Aadhikarik site: https://haridwarkumbh.uk.gov.in
Jinhein pichhli post bheji thi, unhein yeh bhi bhejein
```
498 characters as typed, line breaks counted (budget 500). Line 1: 37.

Voice: the HI recording, unchanged (same language; device test permitting, as E4).

### 5.3 FC · EN · SAMPLE — NOT FOR PUBLICATION
Card:
```
Correction
Haridwar: third Amrit Snan is 14 Apr, not 14 Mar
14 Apr 2027
As of 1 Mar, 6:40 am IST · Source: mela administration, as reported by PTI
If you forwarded the earlier post, please forward this too.          [QR]
```
Count: **38 words** (1 · 10 · 3 · 14 · 10), 167 code points, source line 74 characters. Cap 40 / 190 / 80. ✓

Caption, as typed:
```
↩ *Correction: Haridwar Amrit Snan, 14 Apr*
Our 6 am post said the third Amrit Snan is on 14 Mar. That was wrong.
The correct date is Wed 14 Apr 2027 (Mesh Sankranti).
The other two dates, 6 and 8 Mar, were right.
We are removing the earlier post so the wrong date goes no further.
> As of 1 Mar 2027, 6:40 am IST · Source: Haridwar mela administration, as reported by PTI
Official site: https://haridwarkumbh.uk.gov.in
If you forwarded the earlier post, please forward this too.
```
479 characters as typed, line breaks counted (budget 480). Line 1: 39.

Voice (about 38 words, about 16 s):
`Har Har Gange. A correction: at Haridwar, the third Amrit Snan is on the fourteenth of April, not
the fourteenth of March. The fourteenth of April, twenty twenty-seven. If you forwarded the earlier
post, please forward this too.`

### 5.4 FC · TE · SAMPLE — NOT FOR PUBLICATION · needs native check
Card:
```
సవరణ
హరిద్వార్: మూడో అమృత స్నానం ఏప్రిల్ 14న, మార్చి 14న కాదు
ఏప్రిల్ 14, 2027
మార్చి 1, ఉదయం 6:40 గంటల నాటికి · మూలం: మేళా యంత్రాంగం, PTI ప్రకారం
గత పోస్ట్ అందిన వారికి ఇది కూడా పంపండి                    [QR]
```
Count: **31 words** (1 · 9 · 3 · 11 · 7), **153 code points**, source line 67 characters. Cap 33 / 200 / 75. ✓
`14న` follows E4 §5.4 (`మార్చి 6న`). The headline drops `అర్ధ కుంభమేళా` to fit, as the EN, HI and HR
headlines drop "Ardh Kumbh". The caption and voice carry it (D11b).

Caption, as typed:
```
↩ *సవరణ: హరిద్వార్ అమృత స్నానం, ఏప్రిల్ 14*
ఉదయం 6 గంటల పోస్టులో అర్ధ కుంభమేళా మూడో అమృత స్నానం మార్చి 14న అని రాశాం. అది తప్పు.
సరైన తేదీ: ఏప్రిల్ 14, 2027, బుధవారం (మేష సంక్రాంతి).
మిగతా రెండు తేదీలు, మార్చి 6, 8, సరైనవే.
తప్పు తేదీ వ్యాపించకుండా గత పోస్ట్ తొలగిస్తున్నాం.
> మార్చి 1, 2027, ఉదయం 6:40 గంటల నాటికి సమాచారం · మూలం: మేళా యంత్రాంగం ప్రకటన, PTI ప్రకారం
అధికారిక సైట్: https://haridwarkumbh.uk.gov.in
గత పోస్ట్ అందిన వారికి ఇది కూడా పంపండి
```
451 characters as typed, line breaks counted (budget 500). Line 1: 39.

Voice (about 30 words, about 15 s):
`హర హర గంగే. సవరణ: హరిద్వార్ అర్ధ కుంభమేళాలో మూడో అమృత స్నానం ఏప్రిల్ పద్నాలుగో తేదీన, మార్చి
పద్నాలుగో తేదీన కాదు. ఏప్రిల్ పద్నాలుగు, రెండు వేల ఇరవై ఏడు. గత పోస్ట్ అందిన వారికి ఇది కూడా పంపండి.`

### 5.5 The card JSON and the render check

`hq/editorial/E5-correction-cards/fc-en.json`, `fc-hi.json`, `fc-hr.json`, `fc-te.json` use the
same keys as `hq/design/D2-cards/cards/*.json`, with `"format": "FC"`. The correction word goes in
`greeting`, the right fact in `fact`, and `"image": ""` with no credit (no photo). Watermark, QR
stamp and placeholder QR are as in D2. Asset paths are relative to the D2 folder, as the renderer
expects. To draw them without touching D2's own `cards/`:

```bash
cd hq/design/D2-cards
python3 render_card.py ../../editorial/E5-correction-cards/fc-*.json   # writes build/fc-*.html, out/fc-*.png
```
(That command writes into D2's `build/` and `out/`, so the designer runs it. For this task I
rendered and checked them in a scratch copy of D2, leaving the design folder untouched.)

| Card | Words / cap | Code points / cap | Source chars / cap | Smallest text | Source line | Overflow |
|---|---|---|---|---|---|---|
| fc-en | 38 / 40 ✓ | 167 / 190 ✓ | 74 / 80 ✓ | 48 px = 13.9 dp ✓ | 50 px ✓ | no |
| fc-hi | 38 / 40 ✓ | 161 / 175 ✓ | 73 / 75 ✓ | 48 px = 13.9 dp ✓ | 50 px ✓ | no |
| fc-hr | 38 / 40 ✓ | 173 / 190 ✓ | 77 / 80 ✓ | 48 px = 13.9 dp ✓ | 50 px ✓ | no |
| fc-te | 31 / 33 ✓ | 153 / 200 ✓ | 67 / 75 ✓ | 48 px = 13.9 dp ✓ | 52 px ✓ | no |

D2 checker, 1080 × 1350, 356-410 KB each. Devanagari and Telugu conjuncts shaped correctly on visual
check (स्नान, प्रशासन, ప్రకారం, స్నానం, యంత్రాంగం).

**Designer follow-ups (not done here, D2 files not edited):** (a) a correction style in the template,
for example a solid dark panel and a `↩` mark instead of the warm photo gradient, which now fills a
quarter of the card with nothing; (b) the template's top band shows the SAMPLE watermark. On a real
correction card, the correction word could sit there instead, so the card says "Correction" twice
as loud as the error.

---

## 6. Roman Hindi: the placeholder E4b spelled against its own scheme

| Where | Was | Now | Status |
|---|---|---|---|
| `hq/editorial/E4-four-language-formats.md` line 624 (HR F1 card) | `[din] [mahina] [varsh]` | `[din] [maheena] [varsh]` | **fixed**; count line updated (167 → 168 code points; still 39 words, ✓) and noted as change 8 at the top |
| `hq/editorial/E4-preview.html` line 250 (+ note at line 274) | `[mahina]`, 167 code points | `[maheena]`, 168 | **fixed** |
| `hq/design/D2-cards/cards/f1-hr.json` line 8 | `[mahina]` | — | **listed, not edited** (design file). Designer changes it, re-renders `out/f1-hr.png`, and re-runs the checker (source line 75 → 76 of 80, still ✓). |
| `hq/design/D2-cards/build/f1-hr.html` line 73, and the rendered `out/f1-hr.png` | `[mahina]` | — | listed; both regenerate from the JSON |
| `hq/design/D2-cards/README.md` line 90, `checks/check-report.md` | "HR 167" | — | listed; regenerate with the checker |
| `hq/framework/F1-spec/packs/languages/hi-Latn.yaml` line 83, `F1-spec.md` §4.5 finding 2 | the open note | — | listed; F1b closes the note (the pack takes `maheena`) |

Why `maheena`: §4.1 says ई is **ee inside a word** (तारीख → tareekh, भीड़ → bheed); महीना has ई
inside, so `maheena`. If the Hindi reader prefers the common chat spelling `mahina`, it goes into
the fixed spellings and E4, the preview and the D2 card change back together.

**Two more spellings that break the same scheme (for the Hindi reader; not changed):**
1. **`[marg naam]`** (E4 F3 HR card and D2 `f3-hr.json`): मार्ग is one syllable, so §4.1's
   "aa in a one-syllable word" gives `maarg`. Indian road signs write `Marg`, so I recommend keeping
   `marg` and adding it to the fixed spellings, with no text change.
2. **The one-syllable rule itself.** It gives `jaa` and `thaa`, but E4 writes `ja` (`Jo snan ko ja
   rahe hain`, the guide's share line) and lists `jaa` as a **Don't**. My suggested wording:
   *aa only in a one-syllable word that ends in a consonant* (aaj, baat, naam, jaan, maarg). A word
   that ends in the vowel takes `a` (ja, tha, na). That matches every word E4 has already printed,
   except `marg` (item 1). This E5's HR lines follow it (`tha`, `ja` in `jaye`).

---

## 7. What this closes and what it hands on

| Item | State |
|---|---|
| F1 §4.5 finding 1 (no Telugu correction wording) | **Drafted**: four phrases in §2.2, plus the band. Closes when the Telugu reader approves; then they go into `languages/te.yaml` (the GAP note there goes). |
| F1 §4.5 finding 2 (`[mahina]`) | **Fixed** in E4 and the preview; D2 JSON and the hi-Latn pack note are listed for their owners. |
| F1b spec revision (D16) | Hand-on: the FC format in `channel.yaml` lists **4** card lines (band, fact, source, share). E5 uses **5**: add `{role: headline, from: draft, required: true, rule: "Right fact first, then 'not' + the wrong one."}` after the band, so the card keeps the guide's five lines and the 40/33 caps apply unchanged. Also: the pack phrase changes ✱ in §2.2, `{date}` = right value, the correction caption budget (§4.1), the voice-after-card order if Q1 agrees, and the fact-date lint (§3 step 7). |
| D2 | Hand-on: `f1-hr.json` placeholder, and an optional correction style (§5.5). |
| Pilot | Run one correction drill on the T1 throwaway channel: post, delete the wrong card and voice note, time it from finding to posting, and check whether a caption can be edited (E3 row 14 leaves it untested). |

---

## Assumptions

1. The correction word takes the greeting's slot on the card (E3 §5, the F1 spec's FC `band`
   role), and the guide's five-line card otherwise stands (D9c). Rule 6 asks for "a card that says
   what changed"; the headline does that.
2. "Within the hour" counts from when the team learns of the error, not from when the wrong post
   went out. Nobody can correct a post before they know it's wrong.
3. The wrong post in the sample went out in all four editions, so all four are corrected. If
   Telugu had not been approved yet, it would post only the right version (E4 §10.2.6).
4. D14 caps apply to the correction card as to every card. The caption budget for corrections
   (§4.1) is my proposal; the existing lint treats caption length as a warning.
5. The Telugu, Hindi and Roman Hindi text is an AI draft. I found no Telugu newspaper correction
   notice to copy (one web search, 2026-12-14); `సవరణ` is my pick for the reader to confirm.
6. The scenario's times and the follower's reply are invented; the Amrit Snan dates and their press
   source are real and unchanged from E4.

## Open questions

### Q1: For a correction, should the text card go up before the voice note?
header: Fix order
multi: no
why it matters: D9's default posts voice first; for a correction that can delay the fix by the minutes a recording takes.
- Card first, then voice (Recommended) :: The correction card and caption go up as soon as they're checked; the voice note follows. Fastest fix within the hour. Normal posts keep voice first.
- Voice first, as D9 :: Same order as every post. The correction waits until someone records the voice note, which may take a few minutes at dawn.
- No voice note :: Corrections are card and caption only. Saves a recording, but people who only listen to voice notes never hear the fix.

## Escalations

1. **The Telugu reader must approve the four correction phrases and the band before the pilot.**
   Until then a correction can't go out in Telugu, and rule 6 needs all four editions (F1 §4.5
   finding 1). The PM should put this in the Telugu reader's first batch.
2. **A correction drill belongs in the T1 device test** (§7): a person runs it on the throwaway
   channel. It needs the same yes as T1. Nothing was created here.
3. **Actions needing a yes:** none taken. No channel, post, render in the design folder or message
   was made. The D2 files and the F1 pack files are listed for their owners, not edited.
