# Formats: which one, and what goes on each line

Sources: E3/E4 (F1, F3), E5 (FC), E7 (P1, N1, reaction block, WhatsApp Channels fit), D53-PIL.
Every format is **one card PNG + one caption block (+ one voice file)** per edition, built from one
fact sheet, pasted in posting order (W17).

## 1. Format choice rules

Decide in this order; the first row that fits wins.

| # | The item… | Format | Slot |
|---|---|---|---|
| 1 | is **our own** wrong post (wrong date, time, place, booking) | **FC** correction (SAMPLE only, D52-BP) | as soon as checked |
| 2 | is an official body **changing** a fact we reported right | **F1** "date changed" alert, naming who changed it (never FC) | any |
| 3 | needs action **within 48 hours**: closure, booking window opening, date/time change, official crowd or weather warning, live crowd status | **F1** alert | any; midday status if live |
| 4 | is the night-before "what to do" for tomorrow's snan or festival, each item with its own tier-1 source | **F3** evening checklist ("2 things" if only 2 are confirmed; never pad) | evening |
| 5 | is the day's panchang (`kind: panchang`) | **P1** Daily Panchang, by 7 am site time | morning |
| 6 | informs a plan days or weeks ahead: arrangements announced, road or travel-time change later, special trains or station changes for later dates, crowd or weather outlook | **N1** informative news | midday (if nothing urgent) |
| 7 | an N1 item whose effective date is now within 48 h | re-post as **F1** ("from tomorrow, 13 Jan" style, with the date); not a duplicate | any |

Ceiling: 3 posts a day per channel (P1 counts). A correction day gets **no** reaction block on any
post that sits next to it and no poll (E5 §3.8, E7 3.3).

## 2. P1 Daily Panchang (E7 §4)

**Card** (1080×1350; `#` lines count toward the cap, `–` lines don't):

| # | Line | Rule |
|---|---|---|
| – | Channel mark | channel name in the edition's script, top centre (D53-PIL) |
| 1 | Greeting | the group's greeting |
| 2 | Headline | `पंचांग · <place> · ((<date with year>)), <weekday>` — big date in `((…))`; never "आज/today" |
| 3 | Occasion | `[[<festival>]] · <deity>` (accent on the festival). No festival: `<weekday> · <deity> का दिन` (§2.1) |
| 4-8 | Table ≤ 5 rows, each ≤ 6 words | `तिथि`, `नक्षत्र`, `सूर्योदय · सूर्यास्त`, `राहुकाल`, one muhurat. HI/HR/TE times without AM/PM (`सुबह 6:38`); EN am/pm |
| 9 | Source | both halves (D46): `व्रत: <मंदिर> पंचांग · समय: गणना (<शहर>)` |
| 10 | Share line + QR | the group's line |
| – | AI label | on the art when it is AI (`AI चित्र` · `AI chitra` · `AI image` · `AI చిత్రం`) |

Muhurat pick: (1) the festival's own window (Nishita Kaal on Mahashivratri, Janmashtami); (2)
Abhijit; (3) none → drop the row, never fill it with another window.
Trim order when long: nakshatra end time → caption; the muhurat row; the deity half of the
occasion line. Never cut date, place, occasion, Rahukaal, source line, share line.

**Source line, card / caption (long form, E6 R2):**

| Ed | Card | Caption (`> `) |
|---|---|---|
| HI | `व्रत: <मंदिर> पंचांग · समय: गणना (<शहर>)` | `व्रत: श्री <मंदिर> मंदिर का पंचांग · समय: <शहर> के लिए गणना` |
| HR | `Vrat: <mandir> Panchang · Samay: ganana (<shahar>)` | `Vrat: Shri <mandir> mandir ka panchang · Samay: <shahar> ke liye ganana` |
| EN | `Festival: <temple> list · Times: computed, <city>` | `Festival: Shri <temple> temple calendar · Times: computed for <city>, IST` |
| TE | `వ్రతం: <ఆలయం> పంచాంగం · సమయాలు: గణన (<నగరం>)` | `వ్రతం: శ్రీ <ఆలయం> ఆలయ పంచాంగం · సమయాలు: <నగరం>కు గణన` |

Mela snan day with no temple festival: `व्रत:` → `पर्व: मेला प्रशासन` / `Parv: mela prashasan` /
`Event: mela administration` / `పర్వం: మేళా యంత్రాంగం`, with the press marker while press-only.
**Never cite shrigangasabha.org** (hijacked). bihariji.org is a signal only (D6(d), D53-PIL).

### 2.1 No-festival days (about 4 in 5): the weekday lines (E7 §4.5, E8)

Occasion line = the weekday and its deity, so it can't be read as a claimed vrat. Source line = the computed
half only (`समय: गणना (<शहर>)` · `Samay: ganana (<shahar>)` · `Times: computed, <city>` · `సమయాలు: గణన (<నగరం>)`).
No voice note on these days (D53-PIL). HI, HR, TE need native check; the deity column an expert check.

| Day | EN | HI | HR | TE |
|---|---|---|---|---|
| Sun | `Sunday · Surya Dev's day` | `रविवार · सूर्य देव का दिन` | `Ravivar · Surya Dev ka din` | `ఆదివారం · సూర్యభగవానుడికి ప్రీతికరమైన రోజు` |
| Mon | `Monday · Lord Shiva's day` | `सोमवार · भगवान शिव का दिन` | `Somvar · Bhagwan Shiv ka din` | `సోమవారం · శివుడికి ప్రీతికరమైన రోజు` |
| Tue | `Tuesday · Lord Hanuman's day` | `मंगलवार · हनुमान जी का दिन` | `Mangalvar · Hanuman ji ka din` | `మంగళవారం · హనుమంతుడికి ప్రీతికరమైన రోజు` |
| Wed | `Wednesday · Lord Ganesha's day` | `बुधवार · भगवान गणेश का दिन` | `Budhvar · Bhagwan Ganesh ka din` | `బుధవారం · వినాయకుడికి ప్రీతికరమైన రోజు` |
| Thu | `Thursday · Lord Vishnu's day` | `गुरुवार · भगवान विष्णु का दिन` | `Guruvar · Bhagwan Vishnu ka din` | `గురువారం · విష్ణువుకు ప్రీతికరమైన రోజు` |
| Thu, **shirdi-nashik only** | `Thursday · Sai Baba's day` | `गुरुवार · साईं बाबा का दिन` | `Guruvar · Sai Baba ka din` | `గురువారం · సాయిబాబాకు ప్రీతికరమైన రోజు` |
| Fri | `Friday · Devi Lakshmi's day` | `शुक्रवार · देवी लक्ष्मी का दिन` | `Shukravar · Devi Lakshmi ka din` | `శుక్రవారం · లక్ష్మీదేవికి ప్రీతికరమైన రోజు` |
| Sat | `Saturday · Shani Dev's day` | `शनिवार · शनि देव का दिन` | `Shanivar · Shani Dev ka din` | `శనివారం · శనిదేవుడికి ప్రీతికరమైన రోజు` |

**Art:** the weekday's deity as AI devotional art with the on-card AI label (E7 §9.3 cues), except the
Shirdi–Nashik Thursday: **never AI** for Sai Baba (a licensed photo, or a lamp-and-flowers band with no label).
On a festival day the art follows the festival's deity. Never a named temple's murti.
No computed monthly vrat on the occasion line (D53-PIL Q2).

**Caption:** `🪔 *<place>, <date>: <occasion> [and the day's hook]*` → 2-3 sentences of hard facts
(month + tithi, Rahukaal, muhurat, one news hook from a tier-1 or press-marked source; EN glosses
Rahu Kaal "no new auspicious work, by custom") → `> ` source long form → read-more link (§2.2) →
share line → blank → reaction block. HI/HR/EN use purnimanta month names; **TE uses amanta**.

**Month + paksha** (E7 §4.x, §7.1; PS4): the first body sentence opens `<month> <paksha> <tithi>`:
`फाल्गुन कृष्ण त्रयोदशी` · `Phalgun Krishna Trayodashi` · `మాఘ బహుళ త్రయోదశి` (6 Mar 2027). Take the
names from the sheet's `almanac.fields.masa` and `scripts/data/channels.json` → `masa`, `paksha`,
`adhika` (an adhika month prints `अधिक` / `Adhik` / `అధిక` first). EN/HI/HR read `masa.purnimanta`, TE reads
`masa.amanta`; in krishna paksha they differ by one month. HI, HR, TE must print it; EN may (E7 7.1 leaves
it out of the tight EN caption; 17 Dec prints `Margashirsha Shukla Ashtami`). The build checks it:
`p1_month_paksha` (present, right system) and `p1_month_system` (never the other system's month). Not on
the card (E7's card has no month row).

### 2.2 P1 read-more link

The official page behind the day's hook: the temple's calendar page when its list set the vrat
line, the mela authority's site on a snan day (`https://haridwarkumbh.uk.gov.in`). Never Drik or any
third-party panchang (that is the fact sheet's cross-check, not our receipt). No hook → no link line.

## 3. N1 Informative news (E7 §5)

**Card** (D12/D14 five lines): greeting · headline `<event>: <what changes>` naming the place or
train **and carrying the start or effective date** (E8: `माघ मेला: 13 जनवरी से प्रयागराज एक्सप्रेस सूबेदारगंज पर`;
no effective date announced → the announcement date, `हरिद्वार स्टेशन, 16 दिसंबर: होल्डिंग एरिया तैयार`), ≤ 2 accent
runs on fact words · fact line = the number a reader plans by (`13 जनवरी – 8 मार्च`,
`14 घंटे → 6 घंटे`, `72 स्पेशल ट्रेनें`) · as-of + source (owner + evidence; press marker while
press-only) · share + QR. **Licensed photo only, never AI**; credit on the card.

**Caption:**
1. marker (🚆 🚌 🚧 👥 🌧️ 🛕) + bold line 1: **place + date + key fact**, the same date as the card headline
   (`माघ मेला: 13 जनवरी से प्रयागराज एक्सप्रेस सूबेदारगंज पर`). It may run past one phone line if place and date lead.
2. Labelled list, one line per thing a pilgrim needs: number and direction, days, times, dates,
   stops; arrangements: facility + number + where; roads: section + status + deadline with its
   owner. Where the owner's dates differ, state the range, not the rosiest date.
3. One context line for EN/TE far readers ("Subedarganj is in Prayagraj city").
4. **"Not announced yet" line** whenever the notice leaves out what a pilgrim will ask (fares,
   booking, numbers, timings). Never guess the gap.
5. `> ` source line, long form, with the press date while press-only.
6. Read-more → the tier-1 notice, or the owner's official site labelled `आधिकारिक साइट:`. Inside the
   image caption, on its own line, full domain (W10).
7. Share line; blank line; reaction block.

**Evidence:** publish only what an official body confirmed. Press-only → draft, **hold**, press marker
on card and caption (E7 5.4).

## 4. F1 Alert (E4 §9)

Card: greeting · headline = the action for the pilgrim, names place and date (`हरिद्वार अर्धकुंभ 2027:
3 अमृत स्नान नोट कर लें`) · one fact, large (`6, 8 मार्च · 14 अप्रैल`) · as-of + source (time may
drop on facts that last days) · share + QR. Licensed photo. Accent on the date and place only.
Caption: `🗓️ *<place> <what>: <dates>*` → list with weekdays and festival names → EN/TE context line
→ `> ` source long form → link → share line. **No reaction block.** Booking-window posts add the
booking note ("book only on the official site").

## 5. F3 Evening checklist (E4 §9 + E6 R4)

Card headline **names the place and the date, never "tomorrow"**: `हरिद्वार, 6 मार्च: 3 बातें जान लें`.
Fact line: `स्नान: [घाट नाम] · रास्ता: [मार्ग नाम] · पार्किंग: [स्थल नाम]`, each value ≤ 2 words.
As-of with date and time (no year on the card). Caption: `🗓️ *<place>, <date> <event>: 3 बातें*` →
numbered items, each with its own tier-1 source → `> ` stamp with year → link → share line (**last
line**, E6 R3). **No reaction block.** If one item is unconfirmed, post "2 बातें".

## 6. FC Correction (E5; SAMPLE only)

See `corrections.md`. Card: correction band in the greeting slot (`सुधार`) · `<place>: <thing> is
<right>, not <wrong>` · the right fact only, large · as-of **with the time** · correction share line.
No photo, no reaction block, no 🙏, no poll that day. Caption body never says "today" (E6 R1).

## 7. Every format

- Card stands alone when forwarded: channel mark, place, date, source line, share line + QR (W7).
- Caption line 1 bold, carrying place + date + key fact (W5/W6: the muted Updates row may be all a
  follower sees).
- Source and link **above** any "Read more" fold: line 1, facts, source, link, share; the reaction
  block goes last (W11). Assume a fold; the device test finds it.
- Photo posts can't be edited once sent (W8): check before send.
- Emoji: the line-1 marker plus at most one more outside the reaction block. Banned everywhere:
  🚨 ⚠️ ‼️ 🔥 ✅ ❌ ➡️ 💯 😱 📅 1️⃣; 👇 only as the last character of the reaction prompt.
- No hype, no adjectives that pick a side, no outcome claims (`दूर होगा`, `कृपा मिलेगी`), customs
  stated as customs ("by custom").
