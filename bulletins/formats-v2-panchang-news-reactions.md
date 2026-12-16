# E7: Formats v2 for the pilgrim channels: Daily Panchang (P1), Informative news (N1), reaction block

Author: Editor (hh-editor, Opus 5.5) · Written 2026-12-16 · Task E7 (D41-PIL, D42-PIL, D46-PIL)
· Builds on: `hq/editorial/E4-four-language-formats.md` (E4b + E6 changes), `hq/editorial/E5-correction-cards.md`,
`hq/editorial/E6-golden-rulings.md`, `hq/DECISIONS.md` D9-D19, `hq/inputs/pilgrim-channels-launch-guide.pdf`,
`hq/research/R6-temple-panchang.md`. Read only: the beatpack pilgrim profile
(`~/Claude/beatpack/tools/fixtures/pilgrim/home/packs/channels/pilgrim-whatsapp/channel.yaml`) and the platform pack
(`~/Claude/beatpack/packs/platforms/whatsapp-channel.yaml`). Nothing in `~/Claude/beatpack` was edited.

> **Changes in E8 (2026-12-16, hh-editor; from F6's open items 1, 2 and 7, and D59-PIL).** E8 edits this file in
> place; everything not listed stands.
> 1. **N1 date.** The N1 card headline and caption line 1 now carry the start date in all four editions
>    (`13 जनवरी से` · `13 January se` · `from 13 Jan` · `జనవరి 13 నుంచి`), so the N1 posts meet `line_must_carry`
>    and `channel_fit` (D42-PIL). Rule in §5.2; §7.2 re-counted, all inside the caps. To make room, HI/HR drop
>    "मेले के लिए / Mele ke liye" and EN shortens its "not out yet" line.
> 2. **Reaction lines.** §8.2 is now the single source. The P1 samples' two lines that §8.2 lacked join it (a
>    festival-day 🙏 line in group 1, and the P1 😢 line for all groups, §8.3); the N1 EN sample now uses §8.2's lines.
> 3. **Weekday lines.** §4.5 gives all seven days, plus the Shirdi–Nashik Thursday, in four editions, each with its
>    deity and the art cue. HI, HR and TE need native check. One change to F6's fixture draft: TE Sunday.
> 4. **Anchor city by season (D59-PIL).** New §4.11: a calendar for all five channels, Jan 2027 to Mar 2028.
> 5. **For the builder:** every changed or added string is listed, old → new, in the YAML block at the end
>    ("E8 changes, machine-readable").

**E7 is additive.** E4, E5 and E6 stand. Where E7 changes F1, F3 or FC, §6 says so; the change takes effect when
the PM records it.

Every card, caption and voice script below is a **SAMPLE — NOT FOR PUBLICATION**. Nothing was posted, scheduled,
created or sent. Every Hindi, Roman Hindi and Telugu line is an AI draft and **needs native check** (D10, D12, D23).
The launch guide's rules still bind every format here: a person checks every date against tier 1 and presses
publish; the channels say "unofficial, information-only"; corrections follow rule 6 (E5).

Evidence marks: **V** verified on an official page (URL given), **S** secondary (press or blog), **O** observed in
the reference screenshots, **I** inference to confirm in the T1 device test.

---

## Bottom line

1. **Two new formats.** **P1 Daily Panchang** owns the morning slot on every channel in all four editions (it
   retires F3's "morning darshan" variant). **N1 Informative news** carries planning news (darshan arrangements,
   roads and travel time, special trains, crowd and weather outlooks) and owns the midday slot when nothing urgent
   is due. Alerts (F1), the evening checklist (F3) and corrections (FC) keep their jobs.
2. **The reaction block becomes the channel's one feedback loop** (D41a, D42). Followers can't reply; they can
   react once per update ([V](https://faq.whatsapp.com/549900560675125),
   [V](https://faq.whatsapp.com/1137460963876321/?cms_platform=web)). Every reaction line is something the reader
   will **do**, and the four emojis are the ones in WhatsApp's default tray, with **fixed roles**:
   🙏 the devotional act · 👍 the practical step this post makes possible · ❤️ an act of giving or care ·
   😢 "can't this time". 😂 and 😮 are never used. **On P1 and N1 only**: never on F1, F3 or FC.
3. **P1 follows the hybrid source rule (D46).** The vrat/festival line comes from a temple's own list when one
   covers the date. Tithi, nakshatra, sunrise/sunset, Rahukaal and the one shubh muhurat are **computed for the
   site city** and checked against a published panchang before posting. The card says so:
   `व्रत: महाकालेश्वर पंचांग · समय: गणना (हरिद्वार)`. On the roughly 4 days in 5 with no temple festival, the
   line shows the weekday and its deity, labelled as the weekday (§4.5).
4. **The samples are real.** P1 is Haridwar on **Sat 6 Mar 2027** (Mahashivratri, and the first Amrit Snan of the
   Ardh Kumbh). The vrat line is from the Shri Mahakaleshwar temple's own list (R6), which has 6 Mar 2027 as
   Mahashivratri, Phalgun Krishna Trayodashi. The times are as printed by
   [Drik Panchang for Haridwar](https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1270351&date=06/03/2027).
   My own computation (NOAA solar formula) gives the same sunrise, sunset and Rahukaal to within a minute (§4.8).
   N1 is the **Prayagraj Express (12417/12418) starting and ending at Subedarganj, 13 Jan–8 Mar 2027**, for the Magh
   Mela. That rests on press reports (Amar Ujala, 4 Dec 2026, via HinduTone, 7 Dec 2026). The official NCR notice is
   not found yet, so the sample shows the press-honest source line and would be **held** until it is (Escalation 3).
5. **Caps.** N1 keeps the 40/33-word card (D12, D14). P1's card is a table, so it gets its own cap: **52 words, Telugu
   43**, derived the way D14 was (§4.7). P1 and N1 captions get about 80 more characters of body than F1/F3, the same
   headroom D19 gave corrections, plus a capped reaction block (§4.7, §5.6).
6. **What the references teach F1, F3 and FC** (§6): a bigger headline with one or two **accent-coloured keywords**
   (the fact, never an adjective), a channel mark on the card so a forward stands alone, and caption line 1 written
   for the muted Updates row. They also teach what not to copy: outcome claims ("दूर होगा मंगल दोष"), link
   shorteners, no named panchang source, and laughing-face emojis on a vrat.

---

## 1. Reference teardown: what News18 and the three articles do that we don't

### 1.1 The four News18 India "आज का पंचांग" posts (13-16 Dec 2026, O)

| Element | What News18 does | What our formats do today | Take / leave |
|---|---|---|---|
| **Card frame** | Thick red frame, white inner panel, outlet logo top centre. Same frame every day, so the post is recognisable before it is read. | D2 card: warm photo strip, five text lines, no frame, no channel mark. | **Take** a fixed frame and a channel mark top centre (the channel name in the edition's script, §10). **Leave** red as an alarm colour on non-alerts; the designer picks the accent from the brand palette. |
| **Deity art** | One deity per day, filling one side or the top: Ganesha (Sunday, Vinayak Chaturthi), Shiva-Parvati with Ram-Sita (Vivah Panchami), Hanuman (Tuesday), Surya on a chariot (Dhanu Sankranti). WhatsApp shows "AI content" under the 13 Dec post. | Photos only (D15). | **Take** for P1 and festival greetings only, with an AI label (D41d, §9). **Leave** AI art on news, alerts and corrections. |
| **Title + big date** | "आज का पंचांग" + "13 दिसंबर 2026" at the largest size on the card, then the vrat ("विनायक चतुर्थी व्रत", "मंगलवार हनुमान व्रत"). | The morning F3 headline carried place, date and tithi in one line. | **Take** big date + occasion. **Leave** "आज" on the card: a forwarded card lives for weeks (E6 R1 spirit); the date says which day. |
| **3-line headline with red keywords** | Under the art, a 3-line headline at very large size; 2-5 phrases in red ("सोमवार व्रत", "शिव पूजन", "शुभ व अशुभ मुहूर्त"). | One headline line at body size; no accent. | **Take** a bigger headline (≤ 3 lines) and **at most 2 accent runs, on the fact words** (date, festival, train number, station). **Leave** keyword stuffing ("सूर्य गोचर, धनु संक्रांति, खरमास प्रारंभ, बुधवार गणेश पूजा, रवि योग, देखें मुहूर्त, भद्रा, पंचक, राहुकाल") and red on calls to click ("देखें मुहूर्त", "जानें"). |
| **Full panchang table (16 Dec)** | Samvat, maas, tithi, nakshatra, yoga, karan on the left; sunrise/sunset, moonrise/moonset, punya kaal, shubh muhurat, Rahukaal on the right; a "विशेष" ticker. | None. | **Take** the label: value table, cut to what a pilgrim uses (§4.3). **Leave** the density: at a 312 dp card the table text is far below our 48 px floor (I, from the screenshot). |
| **Whose times?** | No city is named. Sunrise 07:07 and Rahukaal 12:17-1:35 on 16 Dec suggest Delhi (I). | — | **We name the city on every card** (D41b). Haridwar and Somnath sunrise differ by about 27 minutes on 6 Mar 2027 (§4.8). |
| **Panchang source** | None named on card or caption. | Receipt on every post (Prickle D4). | **Ours is the difference:** the card's source line names the temple list and says the times are computed for the city (D46). |
| **Caption headline** | Bold one-line headline that differs from the card headline: a sentence, where the card is keywords ("आज धनु संक्रांति और बुधवार व्रत, शुरू हो रहा खरमास, एक महीने नहीं होंगे शुभ काम"). | Caption line 1: marker + place + what + date. | **Take** the split: card = keywords at size; caption line 1 = the sentence that sells the post in the muted Updates row (D42). |
| **Body** | 2-3 sentences: the day, the deity, what devotees do, sometimes a hard fact ("सुबह 10 बजकर 29 मिनट पर सूर्य धनु राशि में गोचर करेंगे. खरमास मकर संक्रांति 2027 तक चलेगा"). | List + context line. | **Take** 2-3 sentences of hard facts. **Leave** outcome claims: "हनुमानजी की पूजा से दूर होगा मंगल दोष", "शिव पूजन से दूर होगी परेशानी" (already on our banned list), "सुख-समृद्धि और मंगलमय जीवन की कामना". We state customs as customs ("by custom") and promise nothing. |
| **Link** | "पूरी खबर यहां पढ़ें ➡️ <link>", using tinyurl.com and news18hindi.in short links. | "आधिकारिक साइट: <full domain>". | **Take** a "read more" line on its own line. **Leave** shorteners (the domain is the receipt) and ➡️ (banned marker; E3). |
| **Question** | 13-14 Dec: a statement or opinion question ("…कितना खास बनाता है?"). 15-16 Dec: "आज मंगलवार व्रत पर आप क्या करेंगे?" / "धनु संक्रांति पर आप क्या करेंगे?" | The 🙏 test line (D9d). | **Take** the 15-16 Dec form: "<occasion> पर आप क्या करेंगे?" (D41a). |
| **React prompt** | "रिएक्ट करें 👇" / "रिएक्शन दें 👇". | 👇 is on our banned list. | **Take** "रिएक्ट करें 👇" as the one allowed use of 👇 (§3.4). |
| **Reaction lines** | 4 lines: 🙏 ❤️ 😄 🙌 / 💯 / 👍. 15-16 Dec are actions ("पवित्र नदी में स्नान करेंगे", "जरूरतमंदों को दान करेंगे", "खरमास में शुभ कार्यों से परहेज करेंगे"); 13-14 Dec are sentiments ("दोनों देवों की पूजा का संयोग शुभ"). | — | **Take** the action form. **Leave** emoji that fight the line ("😄 मंगलवार का व्रत रखेंगे": a grin for a fast) and emoji outside the default tray (🙌, 💯, 😄 need the full picker, §2). |
| **AI label** | WhatsApp's own "AI content" chip at the foot of the 13 Dec post. | — | **Take** an on-card AI label we control, and keep the generator's metadata so WhatsApp can add its own (I; no WhatsApp help page found on this label, §2). |
| **Timing** | 6:53, 7:00, 7:00 and 7:12 am. | Morning slot "at dawn". | Same window. P1 goes out by 7 am site time, after the person's check (§4.9). |

### 1.2 The three pilgrim-travel articles (style references; Vaishno Devi is not one of our sites)

| Article | What it does well | What N1 takes |
|---|---|---|
| **NDTV, "Vaishno Devi Shrine Decked Up As Thousands Begin Navratri Yatra"** (Pradeep Dutta, 11 Oct 2026, O) | Concrete scale: "every inch of the 13-km track", "over 50,000 pilgrims daily"; arrangements listed (volunteers, medical kiosks round the clock, drinking water, holding areas, crowd management); a named official (the shrine board CEO). | Darshan-arrangement news as **a short list of facilities and numbers**, each tied to the named official who said it. We drop the pilgrim quotes and the adjectives ("spectacular", "divine energy"). |
| **NDTV Travel, "Delhi To Katra Travel Time To Drop From 14 Hours To 6"** (NDTV Travel Desk, 12 Dec 2026, O) | The headline is a before→after number; status by section with % complete and deadline ("Package 18 … 70% complete … expected by June 2027"); distance 727 → 588 km; cites NHAI's own X post. It also shows the trap: "on track to open next year" vs "entire corridor by March 2027" vs "Jammu packages … to November 2027". | Roads/travel-time news leads with the **number the reader plans by**, then each deadline **with its owner**. Where the owner's own dates differ, N1 states the range, not the rosiest date (Prickle D8: disputes in text). |
| **Business Today, "Planning a Vaishno Devi trip? Railways adds 10 special journeys between Delhi and Katra"** (BT Desk, updated 14 Dec 2026, O) | Gallery of 7 with a sub-head each ("Midnight journey", "Return surprise", "Eight stops", "Booking relief"): train number, days of the week, departure and arrival times, date range, stops; a named officer (Sr DCM, Jammu); and **what the announcement does not say**: "does not specify ticket fares, coach composition or booking availability." | N1's caption list: **one labelled line per thing the pilgrim needs** (number, days, times, dates, stops), and a fixed **"not announced yet"** line when the official item leaves a gap. That line is our best guard against readers filling gaps with rumours. |

---

## 2. WhatsApp Channels fit (D42)

What the official help pages say, and what each fact means for every format. Pages read on 2026-12-16.

| # | Platform fact | Mark and source | What our formats do about it |
|---|---|---|---|
| W1 | Followers can't reply or message admins; they can react with emoji and vote in polls. | V [About WhatsApp Channels](https://faq.whatsapp.com/549900560675125) | The reaction block (§3) is the feedback loop; the weekly poll joins at 500 followers (D9b). Nothing asks readers to "comment" or "reply". |
| W2 | One reaction per update; reactions can be added or changed for 30 days; viewers see the count per emoji but not who chose what; counts can't be hidden. | V [How to react to channel updates](https://faq.whatsapp.com/1137460963876321/?cms_platform=web) | Four options, one choice each: the block works like a single-answer poll. The per-emoji counts are public, so we never ask anything embarrassing to count. The desk logs the counts daily outside WhatsApp (updates go after 30 days). |
| W3 | Admins choose which reactions are allowed: **Any emoji, Default only, or None**. | V [How to manage channel info and settings](https://faq.whatsapp.com/214063281402212); also [admin controls](https://faq.whatsapp.com/360977646301595) | Recommend **Default only** on all 20 channels, so reactions land on our four roles and not across hundreds of emojis (Q7). |
| W4 | The default tray starts 👍 ❤️ 😂 😮 😢 🙏. Custom default sets are in testing, possibly for paid subscribers only. | S [9to5Mac, 14 Aug 2026](https://9to5mac.com/2026/08/14/whatsapp-working-on-customizable-emoji-reaction-sets-on-ios/); the help pages don't list the set | Our four roles use 🙏 👍 ❤️ 😢 only: one tap from the tray. Any other emoji needs the full picker (a long-press and a search), so it gets fewer taps (I). If custom trays roll out, some readers' trays will differ; the roles still work through the picker (I, device test). |
| W5 | Notifications are muted by default; followers turn on the bell per channel. | V [About channels](https://faq.whatsapp.com/549900560675125), [Manage channel notifications](https://faq.whatsapp.com/6074154625973804/?cms_platform=web) | Caption line 1 carries **place, date and the key fact** in bold, because the Updates row may be all a follower sees. The bell ask lives in the description and the welcome post, not in every caption. |
| W6 | Channel updates sit in the separate Updates tab. How much of a post the row shows is not stated. | V for the tab ([About channels](https://faq.whatsapp.com/549900560675125)); I for the row (platform pack fact `latest-in-row`) | Voice first, card second (D9), so the card owns the row. Line 1 targets one line at 360 dp (E4 §8.4 widths). |
| W7 | A forwarded update is labelled "Forwarded" and links to the channel that posted it. The description does not travel. | V for admin forwards: [How to forward to your channel](https://faq.whatsapp.com/699347952293912) ("Forwarded updates also have a link to the channel that originally posted the update"); the chat-forward page (305393838527652) was cited as V in the platform pack on 14 Dec but its body did not load today | **Every card must stand alone:** channel mark, date, place, source line, share line + QR (guide). This is why §6 adds the channel mark to F1/F3/FC too. |
| W8 | Admins can edit some updates for 30 days, with an "edited" tag and no notification. **Photos, videos, audio updates, polls and forwarded updates can't be edited.** | V [How to edit channel updates](https://faq.whatsapp.com/1549633222110625) | Our posts are photo + caption, so treat every post as **unfixable once sent** (I: whether a photo's caption counts as "the photo" is unclear). E5 step 5's "edit the caption if you can" will usually be "no": the fix is a correction post. Check before you press send. |
| W9 | Admins can delete updates for 30 days; saved media and forwards are not deleted. | V [How to delete channel updates](https://faq.whatsapp.com/251090924134584) | Unchanged from E5: correct first, then delete the wrong card and its voice note. |
| W10 | A link in an update "appears with a preview of the content and an image, when available". | V [How to share a channel update](https://faq.whatsapp.com/290544379966533/?cms_platform=android) | **The read-more link goes on its own line inside the image caption, never as a separate text update.** In all four News18 posts and the E3 reference, a link inside an image caption showed no preview card (O), so the image card stays the hero. A separate text update with a link would make a preview card that competes with ours and takes the Updates row (I). Full domain, never a shortener (E3). |
| W11 | Captions: no length limit or "Read more" fold is stated. | not on any page read; Business Platform API allows 1,024 (platform pack) | **Assume a fold** (I) and order every caption so the part above any fold is the whole post: line 1, facts, source, link, share line. The reaction block goes **last** and stays ≤ 160-170 characters. The device test finds where the fold falls per script. |
| W12 | Polls: question ≤ 255 characters, up to 12 options of ≤ 100 characters each, multiple answers on unless switched off, anyone can vote, no editing; photo polls can't be forwarded. | V [How to share channel polls and quizzes](https://faq.whatsapp.com/223836640775084) | Parked until 500 followers (D9b). When it starts, the poll takes over the planning question (true counts per option) and the reaction block stays on P1/N1. Single answer, always with a "not going" option (profile F4 rule). |
| W13 | Voice updates can be recorded and **turned into text transcripts**; video notes up to 60 s; PDFs can't be shared. | V [How to share a channel update](https://faq.whatsapp.com/290544379966533/?cms_platform=android) | Keep voice first (D9). A transcript means the voice script must be correct text too: numbers spoken in full and names from the glossary, because the transcript shows what the reader heard (I). |
| W14 | Insights: follows, reach (accounts reached), top regions, **emoji reactions and poll results**; none under 100 followers; numbers lag about a week. Admins see views per update. Forwards are not listed in the insights tabs. | V [Channel metrics and insights](https://faq.whatsapp.com/1446688872845683); views: [admin controls](https://faq.whatsapp.com/360977646301595) | Read each post's reaction counts on the post itself (W2); use insights for the weekly view. The forward count under each update was V in the platform pack (14 Dec); re-check in the device test. |
| W15 | Admins can see a follower's profile name next to reactions and poll votes. | V [About channels](https://faq.whatsapp.com/549900560675125) | Counts only. Never export, screenshot or post names (profile rule). |
| W16 | All channels are public; channel name ≤ 100 characters; a description field exists (its length is not stated). | V [admin controls](https://faq.whatsapp.com/360977646301595), [channel info](https://faq.whatsapp.com/214063281402212) | The platform pack's `channel_name_chars` moves from "untested" to 100 (V). Our longest name is 39 code points (E4 §3). |
| W17 | Scheduling: not stated on any admin page. | not stated (platform pack: inference) | **Built for paste-and-post:** every format is one card PNG + one caption block (+ one voice file), produced together from one fact sheet, in posting order (§11). |
| W18 | Pinned updates or pinned info for channels: not stated on any page read. | not stated | No format depends on pinning. The description carries the standing info (E4 §3). |

**Native features we use:** reactions (every P1/N1), voice updates (D9 default), the description (E4 §3), "Default
only" reactions (Q7), polls at 500 followers (D9b). **Not used:** pinning (not documented), separate link-only
updates (W10), editing as a fix (W8).

---

## 3. The reaction block (D41a)

### 3.1 Shape

```
*<question>* <react prompt> 👇
🙏 <devotional act>
👍 <practical step this post makes possible>
❤️ <act of giving or care>
😢 <can't this time>
```

- **Position:** the last lines of the caption, after the share line and one blank line. Everything a reader needs is
  above it (W11).
- **Question:** bold, one line, names the occasion or the trip, never "आज/today" (forwarded posts live on).
- **Lines:** emoji, one space, the act. No dash, no numbering, no emoji at the end. Order is free, but the emoji
  roles never change.

### 3.2 Fixed emoji roles

| Emoji | Role | Why this emoji |
|---|---|---|
| 🙏 | The day's **devotional act**: snan, darshan, puja, vrat, aarti, jaap | Folded hands is already how a devotee says "I will" (O: all four News18 posts open with it). |
| 👍 | The **practical step** this post makes possible: take the train, plan the trip, book on the official site, keep Rahukaal free, leave early | "Yes, will do": the plainest commitment emoji. |
| ❤️ | An act of **giving or care**: daan, seva, bhandara, taking elders along, sending the post to family | Love and care. |
| 😢 | **Can't this time** | An honest "no" keeps the other three counts meaningful (as the profile's poll rule asks for a not-going option). Sad, not mocking. |
| 😂 😮 | never | A laughing face on a vrat reads as mockery (the News18 15 Dec "😄 मंगलवार का व्रत रखेंगे" is the warning); "surprised" is not an act. |

Fixed roles make the counts comparable across posts and channels: the desk can say "👍 share on N1 train posts"
without reading each post's wording.

### 3.3 Rules

1. **Only on P1 and N1** (and on festival-greeting posts when that format exists). **Never on F1, F3 or FC** (§6).
   Never on a day's post that sits next to a correction (E5 §3.8 already bars the 🙏 line on correction days).
2. **Every line is an act the reader can do**, in the first person plural future (HI `करेंगे`, TE `చేస్తాం`, EN a verb
   or "I'll …"). No sentiments ("संयोग शुभ"), no opinions, no promised result ("कृपा मिलेगी", "दोष दूर होगा"), no
   astrology outcomes.
3. **The act must be possible and safe for the post's facts.** No "हर की पैड़ी पर स्नान करेंगे" on a day the ghat is
   closed; no "travel tonight" under a weather warning (then it's an F1, with no block anyway).
4. **No pressure.** No counts ("1 लाख 🙏"), no "ज़रूर", no "सबको भेजें". The share line above stays care for someone
   (E4 §3).
5. **One block per post, four lines.** Drop to three only if no honest giving/care act exists; never pad.
6. **Same block in all four editions of a channel, same roles,** so counts pool across editions (as E4 pooled the 🙏
   test). The words are written for each language (§8), not translated.
7. **It replaces the D9(d) single-🙏 test** (D41a). The 🙏 line and its schedule leave the profile.

### 3.4 Emoji budget

The profile's `max_emoji_per_caption: 2` keeps applying **outside** the reaction block (the line-1 marker plus at most
one more). The reaction block adds exactly five: 👇 once at the end of the prompt line, plus the four role emojis.
👇 stays banned everywhere else (E3), and ➡️ stays banned (we write "पूरी जानकारी:" or "आधिकारिक साइट:").

---

## 4. Format P1 "Daily Panchang" (morning, every channel, four editions)

### 4.1 Job and slot

The daily habit post (guide p.3: morning = "daily habit"). One per channel per day, by **7 am site time**, in all
four editions (D41b). It takes the morning slot and **retires F3's `morning-darshan` variant**. A temple's aarti or
darshan time can still appear as an optional caption line where the temple publishes a daily programme (R6: Shirdi,
Omkareshwar, Trimbakeshwar; Khatu's daily shringar post). P1 counts toward the 3-posts-a-day ceiling.

### 4.2 Where each field comes from (D46, hybrid)

| Field | Source | Tier and check |
|---|---|---|
| Vrat / festival of the day | The temple's own list when it covers the date (R6: Ujjain Mahakaleshwar JSON, Omkareshwar Parva Panchang, Khatu Shyam table, the Bihariji table **subject to D6(d)**, Escalation 1). For mela events: the mela authority (NTKMA for Nashik/Trimbak; Haridwar mela administration). | Tier 1 (temple or authority). A person checks the list entry for the date. |
| Tithi (at local sunrise), nakshatra | **Computed for the site city** (gochar.py, once it takes a city: Escalation 2). | A person checks against one published panchang for the same city before posting: same tithi and nakshatra names, end times within 2 minutes. If not, hold and re-check (Q3 handles festival-date clashes). |
| Sunrise / sunset | Computed for the site city. | Same check, ±2 min. |
| Rahukaal | Computed: day length ÷ 8, the weekday's segment (Mon 2nd, Sat 3rd, Fri 4th, Wed 5th, Thu 6th, Tue 7th, Sun 8th). | Same check. |
| One shubh muhurat | Computed. Pick in this order: (1) the window tied to the day's festival when the tradition has one (Nishita Kaal on Mahashivratri and Janmashtami); (2) Abhijit Muhurta; (3) none. Published panchangs often print no Abhijit on Wednesdays: then the row is dropped, never filled with another window. | Same check. |
| Deity the day honours | The festival's deity, from the pack's festival table; on non-festival days, the weekday deity (§4.5). | Pack data, reviewed once by the expert (§9.3). |

### 4.3 What fits a phone card, and what's left out

The card is read at 312 dp wide with nothing smaller than 48 px on a 1080 px card (D2, C4). That allows about
ten text lines beside a deity-art band. Choosing on "will a pilgrim act on it today?":

| On the card | In the caption only | Left out |
|---|---|---|
| Date with weekday · place · vrat/festival + deity · tithi with end time · nakshatra · sunrise/sunset · Rahukaal · one shubh muhurat · source line · share line + QR | Hindu month and paksha (purnimanta for HI/HR/EN; **amanta for TE**, below) · the mela/news hook of the day · optional temple aarti time · "by custom" gloss for Rahukaal (EN) | Samvat years, yoga, karan, moonrise/moonset, Bhadra, Panchak, Shivvas, choghadiya, rashi effects. They are on the News18 table but no pilgrim plans a trip by them, and each adds a line under 48 px. Bhadra goes in the caption only when the day's festival depends on it (Raksha Bandhan, Holika Dahan). |

**Telugu month naming:** Andhra Pradesh and Telangana use the **amanta** calendar, so the same day is "మాఘ బహుళ
త్రయోదశి" in Telugu and "फाल्गुन कृष्ण त्रयोदशी" in Hindi (Drik Panchang for Haridwar, 6 Mar 2027, prints
Purnimanta Phalguna, Amanta Magha). The TE caption uses the amanta month; the tithi itself is the same. This is the
kind of line that must be written for the language, not translated (native check).

### 4.4 Card lines

| # | Line | Rule | Words (typical) |
|---|---|---|---|
| – | Channel mark | Top centre, channel name in the edition's script (E4 §3). Not counted, like the QR. | – |
| 1 | Greeting | The group's greeting (E4 §3), on the art band. | 3 |
| 2 | Headline | `पंचांग · <place> · <date with year>, <weekday>`. No "आज/today". | 6 |
| 3 | Occasion | `<vrat/festival> · <deity>` in the accent colour, largest text after the date. On non-festival days: §4.5. | 2-4 |
| 4-8 | Table, ≤ 5 rows | `तिथि`, `नक्षत्र`, `सूर्योदय · सूर्यास्त`, `राहुकाल`, one muhurat. Label: value, each row ≤ 6 words. Times without AM/PM in HI/HR/TE (`सुबह 6:38`); EN uses am/pm. | 22 |
| 9 | Source | D46 form, both halves (§4.6). | 6-7 |
| 10 | Share line + QR | The group's line (E4 §3). | 5-9 |
| – | AI label | On the art, when the art is AI (§9). Not counted. | – |

### 4.5 Days with no temple festival (about 4 days in 5, R6)

The occasion line shows **the weekday and the deity that weekday honours**, written so it can't be read as a
claimed vrat. The source line then carries only the computed half.

Source line on these days (computed half only; the city is the season's anchor, §4.11):

| Edition | Source line |
|---|---|
| HI | `समय: गणना (हरिद्वार)` |
| HR | `Samay: ganana (Haridwar)` |
| EN | `Times: computed, Haridwar` |
| TE | `సమయాలు: గణన (హరిద్వార్)` |

**The seven weekday lines (E8; pack table `weekday_lines`).** HI, HR and TE: **needs native check**; the deity
column: **expert check** (content-expert, once). HR follows E4 §4 (weekday spellings from E4 §4.2), TE follows
E4 §5 (weekday names from E4 §5.4; `<deity>కి ప్రీతికరమైన రోజు` = "the day dear to <deity>", Monday's E7 pattern).

| Day | Deity traditionally honoured | EN | HI (needs native check) | HR (needs native check) | TE (needs native check) |
|---|---|---|---|---|---|
| Sun | Surya | `Sunday · Surya Dev's day` | `रविवार · सूर्य देव का दिन` | `Ravivar · Surya Dev ka din` | `ఆదివారం · సూర్యభగవానుడికి ప్రీతికరమైన రోజు` |
| Mon | Shiva | `Monday · Lord Shiva's day` | `सोमवार · भगवान शिव का दिन` | `Somvar · Bhagwan Shiv ka din` | `సోమవారం · శివుడికి ప్రీతికరమైన రోజు` |
| Tue | Hanuman | `Tuesday · Lord Hanuman's day` | `मंगलवार · हनुमान जी का दिन` | `Mangalvar · Hanuman ji ka din` | `మంగళవారం · హనుమంతుడికి ప్రీతికరమైన రోజు` |
| Wed | Ganesha | `Wednesday · Lord Ganesha's day` | `बुधवार · भगवान गणेश का दिन` | `Budhvar · Bhagwan Ganesh ka din` | `బుధవారం · వినాయకుడికి ప్రీతికరమైన రోజు` |
| Thu | Vishnu (as Brihaspati's day) | `Thursday · Lord Vishnu's day` | `गुरुवार · भगवान विष्णु का दिन` | `Guruvar · Bhagwan Vishnu ka din` | `గురువారం · విష్ణువుకు ప్రీతికరమైన రోజు` |
| Thu, **Shirdi–Nashik channel only** | Sai Baba (profile rhythm) | `Thursday · Sai Baba's day` | `गुरुवार · साईं बाबा का दिन` | `Guruvar · Sai Baba ka din` | `గురువారం · సాయిబాబాకు ప్రీతికరమైన రోజు` |
| Fri | Devi Lakshmi | `Friday · Devi Lakshmi's day` | `शुक्रवार · देवी लक्ष्मी का दिन` | `Shukravar · Devi Lakshmi ka din` | `శుక్రవారం · లక్ష్మీదేవికి ప్రీతికరమైన రోజు` |
| Sat | Shani Dev | `Saturday · Shani Dev's day` | `शनिवार · शनि देव का दिन` | `Shanivar · Shani Dev ka din` | `శనివారం · శనిదేవుడికి ప్రీతికరమైన రోజు` |

**Art cue per weekday (D41-PIL(d): AI devotional art allowed on P1, with the on-card AI label; §9.1-9.3 bind).**
The art band shows the weekday's deity. Prompt cues are for the art prompt and the person who checks it.

| Day | Art | Cue (must show, from §9.3) | Must not show |
|---|---|---|---|
| Sun | AI devotional art + AI label (§9.1) | Surya in a chariot drawn by **seven** horses, charioteer Aruna, a lotus in each of two hands, dawn sky | Four horses; a weapon |
| Mon | AI devotional art + label | Shiva: ash-pale or blue-grey skin, blue throat, third eye, matted locks with crescent moon and the Ganga stream, serpent at the neck, rudraksha, trishul with damaru, tiger skin; Nandi optional | Sindoor on the forehead, crown jewels, raised weapons, any named temple's lingam |
| Tue | AI devotional art + label | Hanuman: sindoor-orange body, gada, folded or blessing hands; Ram-Sita in his heart optional | A comic or fierce-cartoon look; a wrong mount |
| Wed | AI devotional art + label | Ganesha: elephant head, **one broken tusk**, four arms with goad, noose, modak and blessing hand; mouse | Both tusks whole; a different mount |
| Thu | AI devotional art + label | Vishnu: blue, four arms with conch, Sudarshana chakra, gada, lotus; yellow pitambar; Garuda optional | Conch and chakra hands swapped without the expert's ok |
| Thu, Shirdi–Nashik | **Never AI** (§9.2): a licensed photograph of Sai Baba from the I1 library once licensed, else no figure (lamp and flowers band, no label) | – | Any generated or "repainted" Sai Baba face; the Samadhi Mandir murti as AI |
| Fri | AI devotional art + label | Lakshmi on a lotus, red sari, lotuses in hand, gold coins; elephants optional | – |
| Sat | AI devotional art + label | Shani Dev: dark skin, dark clothes, on a crow (or vulture), sword or bow | The Shani Shingnapur shila drawn as a carved idol (§9.2) |

On a festival day the art follows the festival's deity, not the weekday's. Never a named temple's murti (§9.2).

**Card budget on a weekday-line day.** The weekday line is 4-5 words (TE 4) where the festival line was 2-3, but
the source line loses its vrat half (3 words), so the Haridwar sample on a weekday measures **HI 48, HR 48, EN 48,
TE 40 words** (caps 52/52/52/43); the longest TE line (Sunday) gives 274 code points (cap 310). ✓

**Notes for the expert and readers.**
- **One deity per day across all four editions,** so the art and the pooled reaction counts match. Regional
  practice differs: in Telugu homes Saturday is also Sri Venkateswara's day and Tuesday also Subrahmanya's; many
  north-Indian homes keep Friday for Santoshi Mata and Tuesday/Saturday for Hanuman. The line says whose day it
  is, not that it is the only one. If the TE reader wants a TE-only Saturday line, it becomes a per-edition override
  like the Shirdi Thursday.
- **Thursday** is Brihaspati's (Guru's) day, kept as Vishnu's day in the north; the line names Vishnu because the
  art needs a figure the §9.3 sheet covers.
- **Change from F6's fixture draft:** TE Sunday `సూర్యదేవుడికి` → `సూర్యభగవానుడికి` ("Surya Bhagavan", the usual
  Telugu devotional name). The other 31 strings are accepted as drafted.

Whether a **computed** monthly vrat (Ekadashi, Pradosh, Masik Shivratri, Purnima, Amavasya, Sankranti) may fill the
occasion line on a channel with no temple list is the PM's call (Q2). Channels 2 and 5 have no temple list at all
(R6). Until then, the weekday line above is the default.

### 4.6 Source line in all four editions (D46)

| Edition | Card (short form) | Caption (long form, E6 R2) |
|---|---|---|
| HI | `व्रत: <मंदिर> पंचांग · समय: गणना (<शहर>)` | `> व्रत: श्री <मंदिर> मंदिर का पंचांग · समय: <शहर> के लिए गणना` |
| HR | `Vrat: <mandir> Panchang · Samay: ganana (<shahar>)` | `> Vrat: Shri <mandir> mandir ka panchang · Samay: <shahar> ke liye ganana` |
| EN | `Festival: <temple> list · Times: computed, <city>` | `> Festival: Shri <temple> temple calendar · Times: computed for <city>, IST` |
| TE | `వ్రతం: <ఆలయం> పంచాంగం · సమయాలు: గణన (<నగరం>)` | `> వ్రతం: శ్రీ <ఆలయం> ఆలయ పంచాంగం · సమయాలు: <నగరం>కు గణన` |

- Temple short names come from a pack table (`महाकालेश्वर`, `ओंकारेश्वर`, `खाटू श्याम`), never typed by hand.
- `गणना` / `ganana` / `computed` / `గణన` says plainly that these are calculations, not the temple's numbers.
  Telugu `గణన` is my pick; the reader may prefer `లెక్కింపు` (native check).
- When the vrat line comes from a mela authority (an Amrit Snan day with no temple festival): `व्रत:` becomes
  `पर्व: मेला प्रशासन` / `Parv: mela prashasan` / `Event: mela administration` / `పర్వం: మేళా యంత్రాంగం`, with the
  press marker while the date rests on press (E4 §8.3).
- **Never cite `shrigangasabha.org`** (hijacked, R6). Haridwar has no temple list; see Q4 for the sample's choice.

### 4.7 Caps (new, justified)

The P1 card is a table, not five prose lines, so D12/D14's 40/33 can't hold it without dropping the fields D41b
asks for. I derived the cap the way D14 was derived: measure what the content needs, then scale Telugu by the card
ratio.

- **What the fields need:** greeting 3 + headline 6 + occasion 3 + five rows 22 + source 6 + share 9 ≈ **49-50 words**
  (the four samples: EN 50, HI 49, HR 49, TE 41).
- **Cap: 52 words** for EN, HI and HR. That leaves room for a two-word festival name ("मकर संक्रांति", "विवाह पंचमी")
  and nothing more. **Telugu: 52 × 0.83 = 43.2 → 43** (E4 §8.2's card ratio).
- **Code points (no spaces):** each sample's code points per word × 52, rounded up to 5: **HI 275, HR 325, EN 285**;
  Telugu = HI × 1.13 (E4 §8.2) = **310**.
- **Lines:** at most 10 text lines (§4.4), and at most 5 table rows of ≤ 6 words each.
- **What gives way when the card runs long:** (1) nakshatra end time → caption; (2) the muhurat row; (3) the deity
  half of the occasion line (it stays in the art). Never cut: the date, the place, the occasion, Rahukaal, the source
  line, the share line.

| Budget | EN | HR | HI | TE |
|---|---|---|---|---|
| P1 card words, all lines | ≤ 52 | ≤ 52 | ≤ 52 | ≤ 43 |
| P1 card code points, no spaces | ≤ 285 | ≤ 325 | ≤ 275 | ≤ 310 |
| P1/N1 caption body (line 1 to share line), as typed | ≤ 480 | ≤ 510 | ≤ 480 | ≤ 550 |
| Reaction block, as typed | ≤ 160 | ≤ 170 | ≤ 160 | ≤ 160 |
| Whole caption | ≤ 640 | ≤ 680 | ≤ 640 | ≤ 710 |
| Caption line 1 | ≈ 40 | ≈ 42 | ≈ 52 | ≈ 45 (E4 §8.4; place and date lead if it wraps) |
| Voice | ≤ 30 s | HI audio | ≤ 30 s | ≤ 30 s |

**Caption body:** F1/F3's base (400/420/400/450) + 80, the same headroom D19 gave corrections; HR and TE scale as E4
does (480 × 420/400 ≈ 505 → 510; 480 × 1.13 ≈ 545 → 550). P1 and N1 carry a list or table recap, a news hook and a
"not announced yet" line that F1 doesn't. **Reaction block:** the eight samples measure 138-167; the cap
keeps it short enough to sit below any fold without pushing the share line down (W11). All still well under the
1,024-character API figure. The lint counts captions as typed, line breaks included (E6).

### 4.8 Haridwar vs Somnath: why the city matters (D41b)

Sat 6 Mar 2027, Drik Panchang (published) and my independent check (NOAA solar formula, apparent sunrise, IST; script
in the task notes):

| City | Sunrise (Drik / mine) | Sunset (Drik / mine) | Rahukaal (Drik / mine) | Drik page |
|---|---|---|---|---|
| Haridwar | 06:38 / 06:39 | 18:19 / 18:20 | 09:34–11:01 / 09:34–11:01 | [link](https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1270351&date=06/03/2027) |
| Veraval (Somnath; Drik lists no "Somnath") | 07:05 / 07:05 | 18:55 / 18:55 | 10:03–11:31 / 10:03–11:31 | [link](https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1253237&date=06/03/2027) |
| Ujjain (mine only) | 06:45 | 18:32 | 09:42–11:10 | – |

Somnath's Rahukaal starts **29 minutes** later than Haridwar's. A Delhi time on the Mahakal channel would be wrong
for both Ujjain and Somnath. Which city a multi-site channel uses is Q1.

### 4.9 Caption, voice, workflow

**Caption order:** (1) marker 🪔 + bold line 1: place, date, occasion (and the day's hook if it fits); (2) 2-3
sentences of hard facts: month and tithi, Rahukaal, the muhurat, one news hook from a tier-1 or press-marked source;
(3) `>` source line, long form; (4) read-more link (§4.10); (5) share line; blank line; (6) reaction block.

**Voice (D9 default, posted first):** greeting, headline, occasion, Rahukaal, muhurat, share line; ≤ 30 s; numbers in
words. No source line in the voice (D9c). Whether P1 needs a voice note every day is Q6.

**Workflow per channel per day:** compute for the site city (automated) → read the temple list for the date → check
against a published panchang (±2 min) → fact sheet → four drafts → readers → render → post by 7 am. P1 is a
slot-fill template almost every day, so it is the first candidate for the post-pilot slot-fill decision (E4 Q1).

### 4.10 Read-more link on P1

No temple publishes a daily panchang page (R6), so P1 links to whichever **official page backs the day's hook**:
the temple's own calendar page when its list set the vrat line, or the mela authority's site for a snan day (the
sample uses `haridwarkumbh.uk.gov.in`, as E4 does). The cross-check panchang (Drik) goes in the fact sheet, not the
caption: we don't send readers to a third-party ad-supported site as our receipt. No hook, no link line.

### 4.11 Anchor city by season (D59-PIL, E8)

D59-PIL: every channel's Panchang anchor city follows **its biggest event of the season**. The anchor city is
the place on the card headline (`पंचांग · <place> · …`) and in the source line (`समय: गणना (<city>)`), and the
computed times are for it (D46, D53-PIL).

**Rules.**
1. **Default city** for the gaps: Kumbh → **Haridwar**; Kashi–Ayodhya–Prayagraj → **Varanasi**; Braj and Khatu
   Shyam → **Vrindavan**; Mahakal and the Jyotirlingas → **Ujjain**; Shirdi–Nashik → **Shirdi**.
2. A row below overrides the default from its first date to its last, both inclusive. Rows don't overlap; where
   a later edit makes them overlap, **the shorter row wins** (an event day beats a season).
3. **Every switch is confirmed 14 days ahead** against the event's owner (mela authority, temple list,
   district order). Rows marked **S** (press) or **I** (derived from the tithi) are not to be posted as a date to
   readers until the owner publishes; if the owner's date differs, the row moves with it. A `pending_official` row
   does not switch at all until the owner notifies.
4. **Why it matters.** Times change with longitude: Khatu is about 9 minutes behind Vrindavan, Prayagraj about
   5 behind Varanasi, Nashik about 17 behind Haridwar; Somnath's Rahukaal starts 21 minutes after Ujjain's (§4.8). Inside Braj (Vrindavan, Mathura,
   Barsana, Govardhan, all within ~50 km) the difference is a minute or two (I, NOAA formula as §4.8), so the Braj
   rows mostly change the place name a forwarded card shows, not the times.

**Calendar, 1 Jan 2027 – 31 Mar 2028.** Marks: V official page, S press or calendar sites, I derived from the
tithi (confirm). Where no row covers a date, the default applies.

| # | Channel | From | To | City | Event that drives it | Source |
|---|---|---|---|---|---|---|
| K1 | Kumbh | 1 Jan 2027 | 20 Apr 2027 | Haridwar | Haridwar Ardh Kumbh, 14 Jan–20 Apr 2027: Amrit Snan 6 Mar, 8 Mar, 14 Apr; last snan Chaitra Purnima 20 Apr (D53-PIL) | Mela administration via PTI: [ThePrint, 15 Apr 2026](https://theprint.in/india/dates-announced-for-bathing-festivals-during-ardh-kumbh-mela-in-haridwar/2905092/) (S); [Deccan Chronicle](https://deccanchronicle.com/nation/haridwar-kumbh-2027-to-be-held-from-january-14-to-april-20-1920343) (S) |
| K2 | Kumbh | 21 Apr 2027 | 31 Mar 2028 | Nashik | Nashik–Trimbakeshwar Simhastha: mela period from 15 Jun 2027; Nagar Pradakshina 29 Jul; Amrut Snan 2 Aug, 31 Aug, 11 Sep (Nashik) and 12 Sep (Trimbakeshwar, ~30 km: Nashik times, about a minute off, I); ends 24 Jul 2028 | [NTKMA snan calendar](https://simhasthamahakumbh.maharashtra.gov.in/snan-calendar) (V, R3d, R6) |
| K3 | Kumbh | Ujjain Simhastha start, when notified (press: 27 Mar 2028) | 27 May 2028 (press) | Ujjain | Ujjain Simhastha 2028; core baths reported 9 Apr–8 May 2028. **pending_official**: no official portal yet (R3c); until notified, K2 holds | [Daily Pioneer](https://www.dailypioneer.com/2024/state-editions/chief-minister-reviews-proposed-action-plan-of-simhastha-2028.html) (S); [The Week, 13 Mar 2025](https://www.theweek.in/news/india/2025/03/13/madhya-pradesh-to-begin-early-preparations-for-ujjains-simhastha.html) (S) |
| A1 | Kashi–Ayodhya–Prayagraj | 14 Jan 2027 | 6 Mar 2027 | Prayagraj | Magh Mela 2027: Makar Sankranti 14/15 Jan (lists differ), Paush Purnima 22 Jan, Mauni Amavasya 6 Feb, Basant Panchami 11 Feb, Maghi Purnima 20 Feb, Mahashivratri 6 Mar | [Curly Tales](https://curlytales.com/india/travel/magh-mela-dates-significance-how-it-differs-from-maha-kumbh/) (S); [HinduTone](https://hindutone.com/festivals/magh-mela-prayagraj/) (S: "schedule awaited from the Mela Authority"); no official Magh Mela 2027 site (R3a) |
| A2 | Kashi–Ayodhya–Prayagraj | 7 Apr 2027 | 15 Apr 2027 | Ayodhya | Chaitra Navratri to **Ram Navami, 15 Apr 2027** (start = Chaitra Shukla Pratipada, I) | Ram Navami: [Office Holidays](https://www.officeholidays.com/countries/india/ram_navami.php), [AstroSage 2027](https://www.astrosage.com/2027/hindu-holidays-2027.asp) (S) |
| A3 | Kashi–Ayodhya–Prayagraj | 27 Oct 2027 | 29 Oct 2027 | Ayodhya | **Deepotsav** (on the eve of Diwali, set by the UP government each year, I) and Diwali, 29 Oct 2027 | Diwali: [AstroSage 2027](https://www.astrosage.com/2027/hindu-holidays-2027.asp) (S); Deepotsav date: confirm with UP Tourism |
| A4 | Kashi–Ayodhya–Prayagraj | 15 Jan 2028 | 23 Feb 2028 | Prayagraj | Magh Mela 2028: Makar Sankranti to Mahashivratri (both I; no schedule published) | I; confirm with the Mela authority / prayagraj.nic.in |
| B1 | Braj and Khatu Shyam | 9 Mar 2027 | 15 Mar 2027 | Khatu | Phalguni **Lakkhi mela** opens (Phalgun Shukla Pratipada, 9 Mar) | [Bhakti Bharat](https://www.bhaktibharat.com/en/festival/falgun-mela) (S, start date); Khatu temple table (R6, V) for the tithis |
| B2 | Braj and Khatu Shyam | 16 Mar 2027 | 17 Mar 2027 | Barsana | **Lathmar Holi**, Barsana (16 or 17 Mar; Nandgaon the next day; sources conflict) | [Vrindavan tourism page](https://vrindavanmathuratourism.com/blogs/barsana-lathmar-holi-2027) (S); UP Tourism Rangotsav 16–30 Mar on [Incredible India](https://www.incredibleindia.gov.in/en/festivals-and-events/uttar-pradesh/rangotsav-2027) (S) |
| B3 | Braj and Khatu Shyam | 18 Mar 2027 | 19 Mar 2027 | Khatu | Lakkhi mela main days: **Phalgun Shukla Ekadashi 18 Mar** (Baba Shyam's main day), Dwadashi 19 Mar | Shri Shyam Mandir Committee table, Samvat 2083 (V, R6; Bihariji's list agrees on 18 Mar) |
| B4 | Braj and Khatu Shyam | 14 Jul 2027 | 18 Jul 2027 | Govardhan | **Mudiya Purnima** mela, parikrama to Guru Purnima (about 18 Jul 2027, I) | I; confirm (R3b: date not verified) |
| B5 | Braj and Khatu Shyam | 24 Aug 2027 | 25 Aug 2027 | Mathura | **Janmashtami** (Smarta 24 Aug, Vaishnava 25 Aug) | [Hindu Blog 2027 calendar](https://www.hindu-blog.com/2026/10/hindu-festivals-2027-calendar-important.html), [AstroSage 2027](https://www.astrosage.com/2027/hindu-holidays-2027.asp) (S); Bihariji's 2084 list not out (R6: table ends 22 Mar 2027) |
| B6 | Braj and Khatu Shyam | 8 Sep 2027 | 8 Sep 2027 | Barsana | **Radha Ashtami** (Bhadrapad Shukla Ashtami; about 8 Sep, I) | I; confirm against Bihariji's 2084 list |
| B7 | Braj and Khatu Shyam | 26 Feb 2028 | 8 Mar 2028 | Khatu | Phalguni Lakkhi mela 2028 (Phalgun Shukla Pratipada–Dwadashi, about 26 Feb–8 Mar, I). Split for Lathmar Holi 2028 as in B1-B3 once dates publish | I; confirm with the Khatu table for Samvat 2084 |
| M1 | Mahakal and the Jyotirlingas | 1 Jan 2027 | 31 Mar 2028 | Ujjain | Default all through: **Mahashivratri 6 Mar 2027** (Mahakal list, V); Shravan–Bhadrapad **sawaris**, about late Jul–early Sep 2027 (2027 schedule not out; 2026 ran 3 Aug–7 Sep); Simhastha 2028 run-up | Mahakal temple list (R6, V); [FPJ on the 2026 sawaris](https://www.freepressjournal.in/bhopal/shravan-2026-ujjain-mahakal-sawari-processions-to-begin-on-august-3-final-shahi-sawari-on-september-7) (S) |
| S1 | Shirdi–Nashik | 29 Jul 2027 | 12 Sep 2027 | Nashik | Simhastha's peak: Nagar Pradakshina 29 Jul → Amrut Snan 2 Aug, 31 Aug, 11 Sep (Nashik), 12 Sep (Trimbakeshwar) | [NTKMA snan calendar](https://simhasthamahakumbh.maharashtra.gov.in/snan-calendar) (V) |

**What stays on the default, and why.** Varanasi carries Kashi's Shravan Mondays and Dev Deepawali (Kartik
Purnima, Nov 2027). Vrindavan carries Holi itself (21-22 Mar 2027 per Bihariji, V) and Kartik. Shirdi carries
its three big festivals (Ram Navami 15 Apr, Guru Purnima about 18 Jul, Vijayadashami/Punyatithi in Oct 2027);
Guru Purnima falls before S1 starts. On the Mahakal channel, Somnath's Kartik Purnima fair (Nov) is the one event
that could earn its own row (Rahukaal 21 minutes later than Ujjain's, §4.8); I left it on Ujjain because the channel
is Mahakal-first. **PM call** if the desk wants a Somnath row.

---

## 5. Format N1 "Informative news" (darshan arrangements, travel and roads, special trains, crowd and weather)

### 5.1 Job and routing

Planning news a pilgrim uses days or weeks ahead. Routing against F1 (decided here, for the profile):

| The item… | Format |
|---|---|
| needs action within 48 hours, or is a closure, a booking window opening, a date or time change, or an official weather/crowd warning | **F1** (no reaction block) |
| informs a plan: arrangements announced for a festival, a road or travel-time change taking effect later, special trains or station changes announced for later dates, a crowd or weather outlook | **N1** |
| is an N1 item whose effective date comes within 48 hours | re-posted as **F1** ("Prayagraj Express from Subedarganj from tomorrow, 13 Jan"); not a duplicate |
| is a live crowd status | F1 midday status (E3) |

Use_for (profile): `darshan-arrangement`, `travel-time`, `road-works`, `special-train` (planning), `station-change`,
`crowd-outlook`, `weather-outlook`. Slot: midday when nothing urgent is due; it counts toward the ceiling.

### 5.2 Card

The guide's five lines and D14 caps, unchanged: greeting · headline · one fact · as-of + source · share + QR. What
changes is the look (§6.4, §10): channel mark, a **real licensed photo** (D41d: never AI on news), a bigger headline
with ≤ 2 accent runs on the fact words, and the fact line as the before→after or date-range number.

- Headline: `<event>: <what changes>`, names the place or the train **and carries a date** (the start or
  effective date; word order per language), as D42-PIL and the profile's `line_must_carry` require (E8): `माघ मेला: 13 जनवरी से प्रयागराज
  एक्सप्रेस सूबेदारगंज पर`. Caption line 1 carries the same date. The voice note keeps the headline without the
  date, since the voice speaks the fact line's date range right after it (D9c: no as-of date in the voice).
- Fact line: the number a reader plans by (`13 जनवरी – 8 मार्च`, `14 घंटे → 6 घंटे`, `72 स्पेशल ट्रेनें`).
- Source line: owner + evidence, as E4 (`उत्तर मध्य रेलवे, अमर उजाला के अनुसार` while press-only).

### 5.3 Caption

1. Marker (🚆 🚌 🚧 👥 🌧️ 🛕… from the profile's fact-kind list) + bold line 1: event, place or train, the change.
2. **Labelled list, one line per thing a pilgrim needs** (BT's gallery as lines): number and direction, days, times,
   dates, stops; for arrangements: facility + number + where; for roads: section + status + deadline with its owner.
3. One context line for far readers (EN/TE "rebuild" mode, E4 §2).
4. **"Not announced yet" line** whenever the official item leaves out what a pilgrim will ask: fares, booking,
   train numbers, timings, exact dates (`… अभी घोषित नहीं`). Never guess the gap.
5. `>` source line, long form, with the press date while press-only.
6. **Read-more line → the tier-1 or official page**: the exact notice when one exists; otherwise the owner's
   official site, labelled `आधिकारिक साइट:` (E4). Own line, full domain, never a shortener, never a press link as
   the "read more" (the press item is named in the source line). It stays inside the image caption (W10).
7. Share line; blank line; reaction block.

### 5.4 Evidence rule (launch guide rule 1, unchanged)

N1 is still "publish only what an official body has confirmed". A press-only item may be drafted, but it posts only
after a person reads the owner's notice (railway press release or X post, temple trust notice, district order).
While the evidence is press, the card and caption carry the press marker and the read-more goes to the owner's site.
The N1 sample is in exactly that state: **draft, hold** (Escalation 3).

### 5.5 Reaction block on N1

Same roles. 👍 is the step this news enables (take the train from Subedarganj, start early, book on the official site);
🙏 the devotional act of the trip; ❤️ care (take elders along, send to family); 😢 can't go this time.

### 5.6 Caps

Card: 40 words (TE 33), code points 190/175/190/200 (E4 §8.3, D14). Caption body, reaction block and whole caption:
the P1/N1 rows in §4.7. Source line on the card: the E4 warn levels (80/75); the N1 sample's source line wraps to a
second line in every edition (81-89 characters, warn only), which E5/E6 already allow ("may wrap, never trimmed").

---

## 6. Changes to F1 (alert), F3 (checklist) and FC (correction)

### 6.1 Reaction block: decided

| Format | Reaction block | Why |
|---|---|---|
| **F1 alert** | **No** (kept) | An alert asks the reader to act on a fact now; a poll-like block next to "the ghat is closed" reads as engagement farming (C4) and dilutes the action. |
| **FC correction** | **No** (kept) | E5 §2.2 and §3.8: nothing that asks for engagement on a correction or on its day. |
| **F3 evening checklist** | **No** (decided here) | (1) Every F3 item rests on its own tier-1 source, like an alert; it is the night-before "what to do" post. (2) Its job is forwards: the share line is its call to action and stays its last line (E6 R3). (3) P1 and N1 already give a reaction reading every day, so the desk loses no signal. (4) The planning question F3 might ask ("going tomorrow?") belongs to the weekly poll at 500 followers (D9b), which counts properly. Revisit after the pilot if F3's forwards are low and P1/N1 reactions are high. |

The D9(d) 🙏 line leaves F3's morning variant with it: that variant is retired (§4.1).

### 6.2 What the references teach all three

| Lesson | F1 | F3 | FC |
|---|---|---|---|
| **Bigger headline**, ≤ 3 lines, the largest text after the fact line (§10) | yes | yes | yes |
| **≤ 2 accent runs on the fact words** (date, place, train number, ghat) | yes: the date and the place | yes: place + date in the headline | **only the right fact**, never the wrong one (E5 §2.1); no red alarm styling on the whole card |
| **Channel mark** top centre so a forward stands alone (W7) | yes | yes | yes (on the correction panel) |
| Caption line 1 sells the post in the muted row (W5) | already the rule | already the rule | already the rule (right fact in the head) |
| Link on its own line, inside the image caption (W10) | already | already | already |
| Never edit as a fix (W8: photo updates can't be edited) | – | – | E5 step 5 rows 2-3: "edit the caption if you can" becomes "post a correction or log it"; the device test confirms whether a photo caption is editable at all |
| No outcome claims, no shorteners, no "आज/today" on cards | already | already | already |

**The channel mark changes the guide's card** (D9c: "as written", no footer). It is a top label, not a footer, and
it doesn't count toward the words, but it is still a change to the guide's card for F1/F3/FC, so it is Q5. P1 and N1
are new formats and carry it from the start.

### 6.3 Morning slot after E7

| Slot | Before | After |
|---|---|---|
| Morning | F3 `morning-darshan` (aarti times + 🙏 test) | **P1 Daily Panchang** (+ optional temple aarti line) |
| Midday | F1 status, skipped if nothing confirmed | **N1** planning news, or F1 if something is urgent; skip if neither |
| Evening | F3 evening digest | unchanged |
| Any time | F1 alert | unchanged; FC as needed |

### 6.4 Accent colour rule (cards)

- Accent runs only on fact words; at most 2 runs a headline; never on an adjective, a call to click ("देखें",
  "जानें") or a claim.
- The accent must reach 4.5:1 contrast on the card background and is also **bold**, so it still reads for
  colour-blind readers and in WhatsApp's compressed JPEG (I).
- Markup in the fact sheet: `[[...]]` around the run (`माघ मेला: [[प्रयागराज एक्सप्रेस]] [[सूबेदारगंज]] से`);
  the renderer colours it; the word lint strips the brackets before counting.

---

## 7. Samples

All counts follow E4 §8.1 (words split on spaces, `·`, `–` and `[QR]` not counted, code points without spaces) and
E6 (captions as typed, line breaks included). The caption is split for counting at its blank line: body above it,
reaction block below.

**Facts and sources used.**

*P1 (Haridwar, Sat 6 Mar 2027).*
- **Vrat line:** Shri Mahakaleshwar temple list, record 6 Mar 2027 "शनिवार · फाल्गुन · कृष्ण · त्रयोदशी ·
  महाशिवरात्रि" (served by the official site's backend, `https://prod-api.mahakal.brainabove.net/public/api/v1/panchang`,
  read by R6 on 16 Dec 2026, copy in `hq/research/R6-evidence/`). Haridwar has no temple list of its own; using a
  sibling site's list on the same channel is Q4.
- **Times and tithi/nakshatra:** as printed by Drik Panchang for Haridwar, Uttarakhand, 6 Mar 2027
  ([page](https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1270351&date=06/03/2027), read
  16 Dec 2026): sunrise 06:38 AM, sunset 06:19 PM, Tithi "Trayodashi upto 12:03 PM", Nakshatra "Dhanishtha upto
  Full Night", Rahu Kalam 09:34-11:01 AM, Nishita Muhurta 12:04-12:53 AM (7 Mar), Purnimanta Phalguna / Amanta Magha,
  festivals "Maha Shivaratri; Masik Shivaratri". My own computation agrees within one minute (§4.8). In production,
  these come from the city-aware gochar.py and Drik becomes the cross-check (D46).
- **The Amrit Snan hook:** 6 Mar 2027 is the first Amrit Snan, per the mela administration's announcement as
  reported by PTI ([ThePrint, 15 Apr 2026](https://theprint.in/india/dates-announced-for-bathing-festivals-during-ardh-kumbh-mela-in-haridwar/2905092/),
  as E4 §9). ThePrint was behind a bot check today, so this rests on E4's earlier reading. The official snan page is
  still unread (E4 Escalation 2).

*N1 (Prayagraj Express at Subedarganj).*
- **Train change:** 12417 starts at Subedarganj 14 Jan-8 Mar 2027, departing 10:15 pm; 12418 ends at Subedarganj
  13 Jan-7 Mar 2027, arriving 6:55 am. Source: [HinduTone, 7 Dec 2026](https://hindutone.com/news/magh-mela-2027-train-changes-prayagraj-express-subedarganj-vande-bharat-phaphamau-chunar/)
  (an aggregator), citing Amar Ujala reports of 4 Dec 2026 and NCR's chief PRO (Dr Shivam Sharma) on the temporary
  extensions.
- **"72 mela specials":** [Curly Tales, 26 Nov 2026](https://curlytales.com/india/trending/magh-mela-special-trains-pontoon-bridges-planned-in-prayagraj/):
  "The Prayagraj Railway Division will operate 72 special trains between January and March 6, 2027".
- **Owner:** North Central Railway (R3 master PS-342, `https://ncr.indianrailways.gov.in`, @CPRONCR).
- **Gaps:** the NCR notice itself was not found (one search, 16 Dec 2026); the Amar Ujala and Prabhat Khabar pages
  could not be read (Prabhat Khabar returns 410 Gone).
- **Status:** a press-only draft, held until a person reads the NCR notice. "Subedarganj is in Prayagraj city" is
  general knowledge, not from the sources (inference; the EN and TE context lines carry it).

### 7.1 P1 Daily Panchang: Haridwar, Sat 6 Mar 2027 (Kumbh channel)

#### P1 · HI · SAMPLE — NOT FOR PUBLICATION · needs native check

Card (top to bottom; the channel mark, the art label and the QR are not counted):
```
हर हर गंगे
पंचांग · हरिद्वार · 6 मार्च 2027, शनिवार
महाशिवरात्रि · भगवान शिव
तिथि: त्रयोदशी, दोपहर 12:03 तक
नक्षत्र: धनिष्ठा, पूरी रात
सूर्योदय: सुबह 6:38 · सूर्यास्त: शाम 6:19
राहुकाल: सुबह 9:34–11:01
निशीथ काल: रात 12:04–12:53
व्रत: महाकालेश्वर पंचांग · समय: गणना (हरिद्वार)
जो स्नान को जा रहे हैं, उन तक पहुँचाएँ                    [QR]
```
Count: **49 words** (3 · 6 · 3 · 5 · 4 · 6 · 3 · 4 · 6 · 9), 257 code points, source line 47 characters. Cap 52 / 275. ✓

Caption, as typed:
```
🪔 *हरिद्वार, 6 मार्च: महाशिवरात्रि और अमृत स्नान*
फाल्गुन कृष्ण त्रयोदशी दोपहर 12:03 तक। राहुकाल सुबह 9:34–11:01। निशीथ काल पूजा 6-7 मार्च की रात 12:04–12:53। इसी दिन अर्धकुंभ का पहला अमृत स्नान है (मेला प्रशासन, PTI के अनुसार)।
> व्रत: श्री महाकालेश्वर मंदिर का पंचांग · समय: हरिद्वार के लिए गणना
आधिकारिक साइट: https://haridwarkumbh.uk.gov.in
जो स्नान को जा रहे हैं, उन तक पहुँचाएँ

*महाशिवरात्रि पर आप क्या करेंगे?* रिएक्ट करें 👇
🙏 गंगा स्नान और शिव पूजा करेंगे
👍 स्नान के लिए सुबह जल्दी निकलेंगे
❤️ दान करेंगे
😢 इस बार नहीं कर पाएँगे
```
537 characters as typed, line breaks counted: body 383 / 480, reaction block 152 / 160, whole caption 537 / 640 ✓. Line 1: 49.

Voice (posted first; about 43 words): `हर हर गंगे। हरिद्वार पंचांग, छह मार्च, शनिवार: महाशिवरात्रि। राहुकाल सुबह नौ बजकर चौंतीस मिनट से ग्यारह बजकर एक मिनट तक। निशीथ काल रात बारह बजकर चार मिनट से बारह बजकर तिरपन मिनट तक। जो स्नान को जा रहे हैं, उन तक पहुँचाएँ।`

#### P1 · HR · SAMPLE — NOT FOR PUBLICATION · needs native check

Card (top to bottom; the channel mark, the art label and the QR are not counted):
```
Har Har Gange
Panchang · Haridwar · 6 March 2027, Shanivar
Mahashivratri · Bhagwan Shiv
Tithi: Trayodashi, dopahar 12:03 tak
Nakshatra: Dhanishtha, poori raat
Suryoday: subah 6:38 · Suryast: shaam 6:19
Rahukaal: subah 9:34–11:01
Nisheeth kaal: raat 12:04–12:53
Vrat: Mahakaleshwar Panchang · Samay: ganana (Haridwar)
Jo snan ko ja rahe hain, un tak pahunchayein                    [QR]
```
Count: **49 words** (3 · 6 · 3 · 5 · 4 · 6 · 3 · 4 · 6 · 9), 303 code points, source line 55 characters. Cap 52 / 325. ✓

Caption, as typed:
```
🪔 *Haridwar, 6 March: Mahashivratri aur Amrit Snan*
Phalgun Krishna Trayodashi dopahar 12:03 tak. Rahukaal subah 9:34–11:01. Nisheeth kaal pooja 6-7 March ki raat 12:04–12:53. Isi din Ardh Kumbh ka pahla Amrit Snan hai (mela prashasan, PTI ke anusar).
> Vrat: Shri Mahakaleshwar mandir ka panchang · Samay: Haridwar ke liye ganana
Aadhikarik site: https://haridwarkumbh.uk.gov.in
Jo snan ko ja rahe hain, un tak pahunchayein

*Mahashivratri par aap kya karenge?* React karein 👇
🙏 Ganga snan aur Shiv pooja karenge
👍 Snan ke liye subah jaldi niklenge
❤️ Daan karenge
😢 Is baar nahin kar payenge
```
593 characters as typed, line breaks counted: body 424 / 510, reaction block 167 / 170, whole caption 593 / 680 ✓. Line 1: 51.

Voice: the HI recording, unchanged (E4 §9).

#### P1 · EN · SAMPLE — NOT FOR PUBLICATION

Card (top to bottom; the channel mark, the art label and the QR are not counted):
```
Har Har Gange
Panchang · Haridwar · Sat 6 Mar 2027
Mahashivratri · Lord Shiva
Tithi: Trayodashi till 12:03 pm
Nakshatra: Dhanishtha, all night
Sunrise 6:38 am · Sunset 6:19 pm
Rahu Kaal: 9:34–11:01 am
Nishita Kaal: 12:04–12:53 am
Festival: Mahakaleshwar list · Times: computed, Haridwar
Send this to anyone going for the holy dip.                    [QR]
```
Count: **50 words** (3 · 6 · 3 · 5 · 4 · 6 · 4 · 4 · 6 · 9), 271 code points, source line 56 characters. Cap 52 / 285. ✓

Caption, as typed:
```
🪔 *Haridwar, Sat 6 Mar: Mahashivratri and Amrit Snan*
Trayodashi till 12:03 pm IST. Rahu Kaal (no new auspicious work, by custom): 9:34–11:01 am. Midnight puja window: 12:04–12:53 am, night of 6-7 Mar. Also the Ardh Kumbh's first main bathing day (mela administration, as reported by PTI).
> Festival: Shri Mahakaleshwar temple calendar · Times: computed for Haridwar, IST
Official site: https://haridwarkumbh.uk.gov.in
Send this to anyone going for the holy dip.

*What will you do on Mahashivratri?* React 👇
🙏 Take the Ganga dip, do Shiva puja
👍 Leave early for the dip
❤️ Give daan (charity)
😢 Can't this time
```
612 characters as typed, line breaks counted: body 463 / 480, reaction block 147 / 160, whole caption 612 / 640 ✓. Line 1: 53.

Voice (posted first; about 40 words): `Har Har Gange. Haridwar panchang, Saturday the sixth of March: Mahashivratri. Rahu Kaal from nine thirty-four to eleven oh-one in the morning. The midnight puja window, twelve oh-four to twelve fifty-three. Send this to anyone going for the holy dip.`

#### P1 · TE · SAMPLE — NOT FOR PUBLICATION · needs native check

Card (top to bottom; the channel mark, the art label and the QR are not counted):
```
హర హర గంగే
పంచాంగం · హరిద్వార్ · మార్చి 6, 2027, శనివారం
మహాశివరాత్రి · పరమశివుడు
తిథి: త్రయోదశి, మధ్యాహ్నం 12:03 వరకు
నక్షత్రం: ధనిష్ఠ, రాత్రంతా
సూర్యోదయం 6:38 · సూర్యాస్తమయం 6:19
రాహుకాలం: ఉదయం 9:34–11:01
నిశీథ కాలం: రాత్రి 12:04–12:53
వ్రతం: మహాకాళేశ్వర పంచాంగం · సమయాలు: గణన (హరిద్వార్)
స్నానానికి వెళ్తున్న వారికి ఇది అందించండి                    [QR]
```
Count: **41 words** (3 · 6 · 2 · 5 · 3 · 4 · 3 · 4 · 6 · 5), 282 code points, source line 52 characters. Cap 43 / 310. ✓

Caption, as typed:
```
🪔 *హరిద్వార్, మార్చి 6: మహాశివరాత్రి, అమృత స్నానం*
మాఘ బహుళ త్రయోదశి మధ్యాహ్నం 12:03 వరకు. రాహుకాలం ఉదయం 9:34–11:01. నిశీథ కాలం మార్చి 6-7 రాత్రి 12:04–12:53. అదే రోజు హరిద్వార్ (ఉత్తరాఖండ్) అర్ధ కుంభమేళాలో తొలి అమృత స్నానం (మేళా యంత్రాంగం ప్రకటన, PTI ప్రకారం).
> వ్రతం: శ్రీ మహాకాళేశ్వర ఆలయ పంచాంగం · సమయాలు: హరిద్వార్‌కు గణన
అధికారిక సైట్: https://haridwarkumbh.uk.gov.in
స్నానానికి వెళ్తున్న వారికి ఇది అందించండి

*మహాశివరాత్రి నాడు మీరు ఏం చేస్తారు?* రియాక్ట్ చేయండి 👇
🙏 గంగా స్నానం, శివపూజ చేస్తాం
👍 స్నానానికి ఉదయాన్నే బయలుదేరుతాం
❤️ దానం చేస్తాం
😢 ఈసారి కుదరదు
```
567 characters as typed, line breaks counted: body 415 / 550, reaction block 150 / 160, whole caption 567 / 710 ✓. Line 1: 50.

Voice (posted first; about 41 words): `హర హర గంగే. హరిద్వార్ పంచాంగం, మార్చి ఆరు, శనివారం: మహాశివరాత్రి. రాహుకాలం ఉదయం తొమ్మిది గంటల ముప్పై నాలుగు నిమిషాల నుంచి పదకొండు గంటల ఒక నిమిషం వరకు. నిశీథ కాలం రాత్రి పన్నెండు గంటల నాలుగు నిమిషాల నుంచి పన్నెండు గంటల యాభై మూడు నిమిషాల వరకు. స్నానానికి వెళ్తున్న వారికి ఇది అందించండి.`

### 7.2 N1 Informative news: Prayagraj Express at Subedarganj for the Magh Mela (Kashi–Ayodhya–Prayagraj channel)

#### N1 · HI · SAMPLE — NOT FOR PUBLICATION · needs native check

Card (top to bottom; the channel mark, the art label and the QR are not counted):
```
हर हर महादेव
माघ मेला: 13 जनवरी से प्रयागराज एक्सप्रेस सूबेदारगंज पर
13 जनवरी – 8 मार्च
[दिन] [महीना] [वर्ष] तक की जानकारी · स्रोत: उत्तर मध्य रेलवे, अमर उजाला के अनुसार
यात्रा की योजना बना रहे अपनों को भेजें                    [QR]
```
Count: **38 words** (3 · 9 · 4 · 14 · 8), 168 code points, source line 81 characters. Cap 40 / 175. ✓ (E8: date in the headline)

Caption, as typed:
```
🚆 *माघ मेला: 13 जनवरी से प्रयागराज एक्सप्रेस सूबेदारगंज पर*
- 12417 प्रयागराज–नई दिल्ली: 14 जनवरी–8 मार्च 2027, सूबेदारगंज से रात 10:15 बजे
- 12418 नई दिल्ली–प्रयागराज: 13 जनवरी–7 मार्च 2027, सूबेदारगंज तक सुबह 6:55 बजे
72 मेला स्पेशल ट्रेनें भी चलेंगी; उनके नंबर और समय अभी घोषित नहीं।
> [तारीख] तक की जानकारी · स्रोत: उत्तर मध्य रेलवे, अमर उजाला (4 दिसंबर 2026) के अनुसार
आधिकारिक साइट: https://ncr.indianrailways.gov.in
यात्रा की योजना बना रहे अपनों को भेजें

*माघ मेले की यात्रा पर आप क्या करेंगे?* रिएक्ट करें 👇
👍 सूबेदारगंज से ट्रेन लेंगे
🙏 संगम स्नान करेंगे
❤️ बुज़ुर्गों को साथ ले जाएँगे
😢 इस बार नहीं जा पाएँगे
```
619 characters as typed, line breaks counted: body 461 / 480, reaction block 156 / 160, whole caption 619 / 640 ✓. Line 1: 59 (over the ≈52 guide; place and date lead, so a wrap loses neither).

Voice (posted first; about 23 words): `हर हर महादेव। माघ मेला: प्रयागराज एक्सप्रेस सूबेदारगंज से। तेरह जनवरी से आठ मार्च तक। यात्रा की योजना बना रहे अपनों को भेजें।`

#### N1 · HR · SAMPLE — NOT FOR PUBLICATION · needs native check

Card (top to bottom; the channel mark, the art label and the QR are not counted):
```
Har Har Mahadev
Magh Mela: 13 January se Prayagraj Express Subedarganj par
13 January – 8 March
[din] [maheena] [varsh] tak ki jankari · Srot: Uttar Madhya Railway, Amar Ujala ke anusar
Yatra ki yojna bana rahe apnon ko bhejein                    [QR]
```
Count: **38 words** (3 · 9 · 4 · 14 · 8), 187 code points, source line 89 characters. Cap 40 / 190. ✓ (E8)

Caption, as typed:
```
🚆 *Magh Mela: 13 January se Prayagraj Express Subedarganj par*
- 12417 Prayagraj–Nai Dilli: 14 January–8 March 2027, Subedarganj se raat 10:15 baje
- 12418 Nai Dilli–Prayagraj: 13 January–7 March 2027, Subedarganj tak subah 6:55 baje
72 mela special trainein bhi chalengi; unke number aur samay abhi ghoshit nahin.
> [tareekh] tak ki jankari · Srot: Uttar Madhya Railway, Amar Ujala (4 December 2026) ke anusar
Aadhikarik site: https://ncr.indianrailways.gov.in
Yatra ki yojna bana rahe apnon ko bhejein

*Magh Mele ki yatra par aap kya karenge?* React karein 👇
👍 Subedarganj se train lenge
🙏 Sangam snan karenge
❤️ Buzurgon ko saath le jayenge
😢 Is baar nahin ja payenge
```
671 characters as typed, line breaks counted: body 503 / 510, reaction block 166 / 170, whole caption 671 / 680 ✓. Line 1: 62 (over the ≈42 guide; date leads).

Voice: the HI recording, unchanged (E4 §9).

#### N1 · EN · SAMPLE — NOT FOR PUBLICATION

Card (top to bottom; the channel mark, the art label and the QR are not counted):
```
Har Har Mahadev
Magh Mela: Prayagraj Express moves to Subedarganj from 13 Jan
13 Jan – 8 Mar
As of [d] [Mon] [yyyy] · Source: North Central Railway, as reported by Amar Ujala
Send this to family planning the trip.                    [QR]
```
Count: **38 words** (3 · 10 · 4 · 14 · 7), 173 code points, source line 81 characters. Cap 40 / 190. ✓ (E8)

Caption, as typed:
```
🚆 *Magh Mela: Prayagraj Express at Subedarganj from 13 Jan*
- 12417 to New Delhi: leaves Subedarganj 10:15 pm IST, 14 Jan–8 Mar 2027
- 12418 from New Delhi: ends at Subedarganj 6:55 am IST, 13 Jan–7 Mar 2027
Subedarganj is in Prayagraj city. 72 mela specials will also run; numbers, times not out yet.
> As of [date] · Source: North Central Railway, as reported by Amar Ujala (4 Dec 2026)
Official site: https://ncr.indianrailways.gov.in
Send this to family planning the trip.

*Travelling for the Magh Mela?* React 👇
👍 Board at Subedarganj
🙏 Bathe at the Sangam
❤️ Take elders along
😢 Can't go this time
```
604 characters as typed, line breaks counted: body 476 / 480, reaction block 126 / 160, whole caption 604 / 640 ✓. Line 1: 59 (over the ≈40 guide; place and date sit in the first 50). Reaction lines from §8.2 group 2 (E8).

Voice (posted first; about 28 words): `Har Har Mahadev. Magh Mela: the Prayagraj Express moves to Subedarganj, from the thirteenth of January to the eighth of March. Send this to family planning the trip.`

#### N1 · TE · SAMPLE — NOT FOR PUBLICATION · needs native check

Card (top to bottom; the channel mark, the art label and the QR are not counted):
```
హర హర మహాదేవ
మాఘ మేళా: జనవరి 13 నుంచి సూబేదార్‌గంజ్‌లో ప్రయాగ్‌రాజ్ ఎక్స్‌ప్రెస్
జనవరి 13 – మార్చి 8
[నెల] [తేదీ], [సంవత్సరం] నాటికి · మూలం: ఉత్తర మధ్య రైల్వే, అమర్ ఉజాలా ప్రకారం
యాత్రకు సిద్ధమవుతున్న మీ ఆత్మీయులకు పంపండి                    [QR]
```
Count: **31 words** (3 · 8 · 4 · 11 · 5), 188 code points, source line 77 characters. Cap 33 / 200. ✓ (E8)

Caption, as typed:
```
🚆 *మాఘ మేళా: జనవరి 13 నుంచి సూబేదార్‌గంజ్‌లో ప్రయాగ్‌రాజ్ ఎక్స్‌ప్రెస్*
- 12417 ప్రయాగ్‌రాజ్–న్యూఢిల్లీ: జనవరి 14–మార్చి 8, 2027, సూబేదార్‌గంజ్ నుంచి రాత్రి 10:15కు
- 12418 న్యూఢిల్లీ–ప్రయాగ్‌రాజ్: జనవరి 13–మార్చి 7, 2027, సూబేదార్‌గంజ్‌కు ఉదయం 6:55కు
సూబేదార్‌గంజ్ ప్రయాగ్‌రాజ్ నగరంలోనే ఉంది. 72 మేళా స్పెషల్ రైళ్లు కూడా నడుస్తాయి; నంబర్లు, సమయాలు ఇంకా ప్రకటించలేదు.
> [తేదీ] నాటికి సమాచారం · మూలం: ఉత్తర మధ్య రైల్వే, అమర్ ఉజాలా (డిసెంబర్ 4, 2026) ప్రకారం
అధికారిక సైట్: https://ncr.indianrailways.gov.in
యాత్రకు సిద్ధమవుతున్న మీ ఆత్మీయులకు పంపండి

*మాఘ మేళా యాత్రలో మీరు ఏం చేస్తారు?* రియాక్ట్ చేయండి 👇
👍 సూబేదార్‌గంజ్‌లో రైలు ఎక్కుతాం
🙏 సంగమ స్నానం చేస్తాం
❤️ పెద్దవాళ్లను వెంట తీసుకెళ్తాం
😢 ఈసారి వెళ్లలేం
```
709 characters as typed, line breaks counted: body 548 / 550, reaction block 159 / 160, whole caption 709 / 710 ✓ (tight: any longer TE N1 drops the context line's `నగరంలోనే` → `నగరంలో`). Line 1: 71 (over the ≈45 guide; place and date lead).

Voice (posted first; about 20 words): `హర హర మహాదేవ. మాఘ మేళా: ప్రయాగ్‌రాజ్ ఎక్స్‌ప్రెస్ సూబేదార్‌గంజ్ నుంచి. జనవరి పదమూడు నుంచి మార్చి ఎనిమిది వరకు. యాత్రకు సిద్ధమవుతున్న మీ ఆత్మీయులకు పంపండి.`


### 7.3 What the samples prove, and what they don't

- **P1 fits the phone:** 10 lines, 41-50 words, inside the new caps. Whether 10 lines and an art band fit at 48 px
  beside the art is the designer's render check (§10.1); if not, the trim order in §4.7 applies.
- **D46 source line works in four scripts**, 47-56 characters, inside the old source-line warn levels.
- **The amanta/purnimanta split shows** only in TE ("మాఘ బహుళ"), as it should.
- **N1 carries its date** in the card headline and caption line 1 in all four editions (E8), inside the 40/33
  caps (38/38/38/31 words).
- **N1 shows the hold state:** press marker on card and caption, read-more to the owner's site, and a "not announced
  yet" line for the 72 specials' numbers and times.
- **Not proved:** where WhatsApp folds these captions (W11), and how the Updates row shows line 1 per script (W6).
  Both are device-test items.

---

## 8. Reaction-block phrase sets per edition

Written for each language, not translated. HR follows E4 §4 (transliterated from the HI line; glossary spellings
win). TE follows E4 §5: respectful plural, everyday words, Western digits. The question is bold in the caption.
`[...]` = a slot filled from the glossary.

### 8.1 Question stems and the prompt

| Use | EN | HI | HR (needs native check) | TE (needs native check) |
|---|---|---|---|---|
| Festival day (P1) | What will you do on [festival]? | [पर्व] पर आप क्या करेंगे? | [parv] par aap kya karenge? | [పండుగ] నాడు మీరు ఏం చేస్తారు? |
| Weekday (P1, no festival) | Your plan for [weekday]? | [वार] को आप क्या करेंगे? | [vaar] ko aap kya karenge? | [వారం] రోజు మీరు ఏం చేస్తారు? |
| Snan day (P1/N1) | Going for the [snan day] dip? | [स्नान पर्व] पर स्नान को जा रहे हैं? | [snan parv] par snan ko ja rahe hain? | [స్నాన దినం] స్నానానికి వెళ్తున్నారా? |
| Trip / travel news (N1) | Travelling for [event]? | [मेला/यात्रा] की यात्रा पर आप क्या करेंगे? | [mela/yatra] ki yatra par aap kya karenge? | [మేళా] యాత్రలో మీరు ఏం చేస్తారు? |
| Darshan arrangements (N1) | Planning darshan at [temple]? | [मंदिर] दर्शन की क्या योजना है? | [mandir] darshan ki kya yojna hai? | [ఆలయం] దర్శనానికి మీ ప్లాన్ ఏంటి? |
| Road / weather outlook (N1) | How will you plan around this? | इसे देखते हुए यात्रा कैसे करेंगे? | Ise dekhte hue yatra kaise karenge? | దీన్ని బట్టి యాత్ర ఎలా ప్లాన్ చేస్తారు? |
| **Prompt (always last on the line)** | React 👇 | रिएक्ट करें 👇 | React karein 👇 | రియాక్ట్ చేయండి 👇 |

Telugu prompt: `రియాక్ట్ చేయండి` is the loanword Telugu social posts use (I); the reader may prefer
`ఎమోజీతో చెప్పండి 👇` ("tell us with an emoji"). HI "रिएक्शन दें 👇" (News18 15-16 Dec) is the alternative if the
reader prefers it.

### 8.2 Action lines per channel group

Each group: 9-10 reusable lines in the four roles. HR and TE need native check.

**Group 1 · Kumbh 2027–28 (Haridwar, Nashik, Ujjain): calm**

| Role | EN | HI | HR | TE |
|---|---|---|---|---|
| 🙏 | Take a dip in the [river] | [नदी] में स्नान करेंगे | [nadi] mein snan karenge | [నది]లో స్నానం చేస్తాం |
| 🙏 | Attend the [river] aarti | [नदी] आरती में शामिल होंगे | [nadi] aarti mein shamil honge | [నది] హారతికి హాజరవుతాం |
| 🙏 | Do puja at home | घर पर पूजा करेंगे | Ghar par pooja karenge | ఇంట్లోనే పూజ చేస్తాం |
| 🙏 | Keep the fast | व्रत रखेंगे | Vrat rakhenge | ఉపవాసం ఉంటాం |
| 🙏 | Take the [river] dip, do [deity] puja (festival day, E8) | [नदी] स्नान और [देवता] पूजा करेंगे | [nadi] snan aur [devta] pooja karenge | [నది] స్నానం, [దేవత]పూజ చేస్తాం |
| 👍 | Leave early for the dip | स्नान के लिए सुबह जल्दी निकलेंगे | Snan ke liye subah jaldi niklenge | స్నానానికి ఉదయాన్నే బయలుదేరుతాం |
| 👍 | Park only at the marked lots | तय पार्किंग में ही गाड़ी खड़ी करेंगे | Tay parking mein hi gadi khadi karenge | నిర్ణయించిన పార్కింగ్‌లోనే వాహనం నిలుపుతాం |
| 👍 | Keep Rahu Kaal free of new work | राहुकाल में नया शुभ काम शुरू नहीं करेंगे | Rahukaal mein naya shubh kaam shuru nahin karenge | రాహుకాలంలో కొత్త శుభకార్యం మొదలుపెట్టం |
| ❤️ | Give daan (charity) | दान करेंगे | Daan karenge | దానం చేస్తాం |
| ❤️ | Take elders along | बुज़ुर्गों को साथ ले जाएँगे | Buzurgon ko saath le jayenge | పెద్దవాళ్లను వెంట తీసుకెళ్తాం |
| 😢 | Can't go this time | इस बार नहीं जा पाएँगे | Is baar nahin ja payenge | ఈసారి వెళ్లలేం |

**Group 2 · Kashi–Ayodhya–Prayagraj: proud, practical**

| Role | EN | HI | HR | TE |
|---|---|---|---|---|
| 🙏 | Bathe at the Sangam | संगम स्नान करेंगे | Sangam snan karenge | సంగమ స్నానం చేస్తాం |
| 🙏 | Have darshan at Kashi Vishwanath | बाबा विश्वनाथ के दर्शन करेंगे | Baba Vishwanath ke darshan karenge | కాశీ విశ్వనాథుని దర్శనం చేసుకుంటాం |
| 🙏 | Have Ram Lalla's darshan | राम लला के दर्शन करेंगे | Ram Lalla ke darshan karenge | రామ్ లల్లా దర్శనం చేసుకుంటాం |
| 🙏 | Attend the Ganga aarti | गंगा आरती में शामिल होंगे | Ganga aarti mein shamil honge | గంగా హారతికి హాజరవుతాం |
| 👍 | Board at [station] | [स्टेशन] से ट्रेन लेंगे | [station] se train lenge | [స్టేషన్]లో రైలు ఎక్కుతాం |
| 👍 | Book only on the official site | बुकिंग सिर्फ़ आधिकारिक साइट पर करेंगे | Booking sirf aadhikarik site par karenge | అధికారిక సైట్‌లోనే బుక్ చేసుకుంటాం |
| 👍 | Cover all three cities in one trip | तीनों तीर्थ एक यात्रा में करेंगे | Teenon teerth ek yatra mein karenge | మూడు క్షేత్రాలూ ఒకే యాత్రలో చూస్తాం |
| ❤️ | Serve at a bhandara | भंडारे में सेवा करेंगे | Bhandare mein seva karenge | అన్నదానంలో సేవ చేస్తాం |
| ❤️ | Take elders along | बुज़ुर्गों को साथ ले जाएँगे | Buzurgon ko saath le jayenge | పెద్దవాళ్లను వెంట తీసుకెళ్తాం |
| 😢 | Can't go this time | इस बार नहीं जा पाएँगे | Is baar nahin ja payenge | ఈసారి వెళ్లలేం |

**Group 3 · Braj and Khatu Shyam: warm** (English loanwords in Devanagari are fine inside HI; HR still transliterates)

| Role | EN | HI | HR | TE |
|---|---|---|---|---|
| 🙏 | Have Banke Bihari's darshan | बांके बिहारी के दर्शन करेंगे | Banke Bihari ke darshan karenge | బాంకే బిహారీ దర్శనం చేసుకుంటాం |
| 🙏 | Have Shyam Baba's darshan | श्याम बाबा के दर्शन करेंगे | Shyam Baba ke darshan karenge | ఖాటూ శ్యామ్ దర్శనం చేసుకుంటాం |
| 🙏 | Do the Govardhan parikrama | गोवर्धन परिक्रमा करेंगे | Govardhan parikrama karenge | గోవర్ధన్ ప్రదక్షిణ చేస్తాం |
| 🙏 | Keep the Ekadashi fast | एकादशी का व्रत रखेंगे | Ekadashi ka vrat rakhenge | ఏకాదశి ఉపవాసం ఉంటాం |
| 🙏 | Sing bhajans at home | घर पर भजन-कीर्तन करेंगे | Ghar par bhajan-kirtan karenge | ఇంట్లో భజన చేస్తాం |
| 👍 | Go early to beat the crowd | भीड़ से बचने को सुबह जल्दी जाएँगे | Bheed se bachne ko subah jaldi jayenge | రద్దీ తప్పించుకోవడానికి ఉదయాన్నే వెళ్తాం |
| 👍 | Check temple timings first | मंदिर का समय देखकर निकलेंगे | Mandir ka samay dekhkar niklenge | ఆలయ సమయాలు చూసుకుని బయలుదేరుతాం |
| ❤️ | Do gau seva (care for cows) | गौ सेवा करेंगे | Gau seva karenge | గోసేవ చేస్తాం |
| ❤️ | Share prasad | प्रसाद बाँटेंगे | Prasad bantenge | ప్రసాదం పంచుతాం |
| 😢 | Can't go this time | इस बार नहीं जा पाएँगे | Is baar nahin ja payenge | ఈసారి వెళ్లలేం |

**Group 4 · Mahakal and the Jyotirlingas: short, intense** (the energy comes from the act, not adjectives)

| Role | EN | HI | HR | TE |
|---|---|---|---|---|
| 🙏 | Have Mahakal's darshan | महाकाल के दर्शन करेंगे | Mahakal ke darshan karenge | మహాకాల్ దర్శనం చేసుకుంటాం |
| 🙏 | Attend the Bhasma Aarti | भस्म आरती में शामिल होंगे | Bhasma Aarti mein shamil honge | భస్మ హారతికి హాజరవుతాం |
| 🙏 | Offer water to the Shivling | जलाभिषेक करेंगे | Jalabhishek karenge | జలాభిషేకం చేస్తాం |
| 🙏 | Keep the Monday fast | सोमवार का व्रत रखेंगे | Somvar ka vrat rakhenge | సోమవారం ఉపవాసం ఉంటాం |
| 🙏 | Walk the Omkareshwar parikrama | ओंकारेश्वर की परिक्रमा करेंगे | Omkareshwar ki parikrama karenge | ఓంకారేశ్వర ప్రదక్షిణ చేస్తాం |
| 👍 | Book Bhasma Aarti on the official site only | भस्म आरती की बुकिंग आधिकारिक साइट पर करेंगे | Bhasma Aarti ki booking aadhikarik site par karenge | భస్మ హారతి బుకింగ్ అధికారిక సైట్‌లోనే చేస్తాం |
| 👍 | Plan all three Jyotirlingas | तीनों ज्योतिर्लिंग की यात्रा तय करेंगे | Teenon Jyotirling ki yatra tay karenge | మూడు జ్యోతిర్లింగాల యాత్ర ప్లాన్ చేస్తాం |
| ❤️ | Give anna daan (food) | अन्नदान करेंगे | Anndan karenge | అన్నదానం చేస్తాం |
| ❤️ | Take elders along | बुज़ुर्गों को साथ ले जाएँगे | Buzurgon ko saath le jayenge | పెద్దవాళ్లను వెంట తీసుకెళ్తాం |
| 😢 | Can't go this time | इस बार नहीं जा पाएँगे | Is baar nahin ja payenge | ఈసారి వెళ్లలేం |

**Group 5 · Shirdi–Nashik circuit: gentle**

| Role | EN | HI | HR | TE |
|---|---|---|---|---|
| 🙏 | Have Sai Baba's darshan | साईं बाबा के दर्शन करेंगे | Sai Baba ke darshan karenge | సాయిబాబా దర్శనం చేసుకుంటాం |
| 🙏 | Attend the Kakad Aarti | काकड़ आरती में शामिल होंगे | Kakad Aarti mein shamil honge | కాకడ హారతికి హాజరవుతాం |
| 🙏 | Keep the Thursday Sai fast | गुरुवार को साईं व्रत रखेंगे | Guruvar ko Sai vrat rakhenge | గురువారం సాయి వ్రతం చేస్తాం |
| 🙏 | Offer oil to Shani Dev | शनि देव को तेल चढ़ाएँगे | Shani Dev ko tel chadhayenge | శనిదేవుడికి తైలాభిషేకం చేస్తాం |
| 🙏 | Have darshan at Trimbakeshwar | त्र्यंबकेश्वर के दर्शन करेंगे | Trimbakeshwar ke darshan karenge | త్రయంబకేశ్వర్ దర్శనం చేసుకుంటాం |
| 👍 | Get darshan passes only from the official site | दर्शन पास सिर्फ़ आधिकारिक साइट से लेंगे | Darshan pass sirf aadhikarik site se lenge | దర్శన పాస్ అధికారిక సైట్ నుంచే తీసుకుంటాం |
| 👍 | Check aarti timings before leaving | आरती का समय देखकर निकलेंगे | Aarti ka samay dekhkar niklenge | హారతి సమయం చూసుకుని బయలుదేరుతాం |
| ❤️ | Give anna daan (food) | अन्नदान करेंगे | Anndan karenge | అన్నదానం చేస్తాం |
| ❤️ | Take your parents along | माता-पिता को साथ ले जाएँगे | Mata-pita ko saath le jayenge | అమ్మానాన్నలను వెంట తీసుకెళ్తాం |
| 😢 | Can't go this time | इस बार नहीं जा पाएँगे | Is baar nahin ja payenge | ఈసారి వెళ్లలేం |

### 8.3 The 😢 line: P1 vs N1 (E8, all groups)

The 😢 line in each group table above ("can't **go** this time") is for **N1 and trip posts**. On **P1** the day's
act may be at home (a vrat, a puja), so P1 uses the "can't **do** it" form in every group:

| Role | Use | EN | HI | HR | TE |
|---|---|---|---|---|---|
| 😢 | P1, all groups | Can't this time | इस बार नहीं कर पाएँगे | Is baar nahin kar payenge | ఈసారి కుదరదు |
| 😢 | N1 and trip posts, all groups | Can't go this time | इस बार नहीं जा पाएँगे | Is baar nahin ja payenge | ఈసారి వెళ్లలేం |

**§8.2-8.3 are the only source for reaction lines** (E8). A sample or a post uses these lines with their `[...]`
slots filled from the glossary, or the editor adds a row here first. New slot: `[देवता]` / `[devta]` / `[deity]` /
`[దేవత]` (glossary rows: शिव / Shiv / Shiva / శివ for Mahashivratri). The §7.1 P1 samples use group 1's festival-day
🙏 line, its 👍 "leave early" and ❤️ "daan" lines, and the P1 😢 line; the §7.2 N1 samples use group 2's lines.

Notes for the readers: `Anndan` follows E4 §4.1 (आ not first → a); many write `Annadaan`, so it may go into the
fixed spellings. `Ram Lalla` and `రామ్ లల్లా` are new glossary rows. `[नदी]` fills from a new glossary row per city:
Ganga (Haridwar), Godavari (Nashik), Shipra (Ujjain). Telugu `చేస్తాం` vs `చేసుకుంటాం`: I used the reflexive for
darshan, as Telugu says `దర్శనం చేసుకోవడం`.

---

## 9. Deity art by post type (D41d)

### 9.1 The rule

| Post type | Art |
|---|---|
| N1 news, F1 alerts, F3 checklists, FC corrections | **Real licensed photos only** (temple, ghat, train, road), from the I1 library once marketing licenses them (D27, D36). Corrections have no photo (E5). Never AI. |
| P1 Daily Panchang, festival greetings | **AI devotional art allowed**, with an **on-card AI label** (`AI चित्र` · `AI chitra` · `AI image` · `AI చిత్రం`, 48 px, on the art's corner) and the generator's metadata kept in the file, so WhatsApp can add its own "AI content" chip as it did on News18's 13 Dec post (O; no WhatsApp help page on this label was found: Meta says it labels images by industry signals such as C2PA and by self-disclosure, [Meta](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/), I for WhatsApp). |

### 9.2 Never AI, on any post

- **Sai Baba.** He is a historical person with real photographs; an invented face is a misrepresentation. Use a
  licensed photo or no figure.
- **A specific temple's murti or darshan**: Ram Lalla at Ayodhya, Banke Bihari, the Khatu Shyam sheesh, the Shani
  Shingnapur shila, Mahakal's bhasma shringar, any jyotirlinga. AI art of "today's darshan" would be a fake record.
  Iconographic forms of the deity (Shiva, Krishna, Ram) are allowed; a named temple's murti is not.
- **Living people**: saints, officials, priests.

### 9.3 Accuracy sheet (for the art prompt and a person's check; the expert agent reviews it once)

| Deity (used on) | Must show | Must not show |
|---|---|---|
| **Shiva** (Mahashivratri, Mondays, Pradosh, Kashi/Mahakal/Somnath/Omkareshwar/Trimbak) | Ash-pale or blue-grey skin, blue throat, third eye, matted locks with crescent moon and the Ganga stream, serpent at the neck, rudraksha, trishul with damaru, tiger skin; Nandi optional | Sindoor on the forehead, crown jewels, weapons raised in anger, a lingam drawn as a specific temple's |
| **Ganga** (Kumbh channel, Ganga Dussehra) | Woman in white or pale robes, kalash and lotus, on her makara | A crocodile drawn as a modern reptile only; another river goddess's mount |
| **Ganesha** (Wednesdays, Chaturthi) | Elephant head, one broken tusk, four arms: goad, noose, modak, blessing hand; mouse | Both tusks whole; a mouse-less throne by habit is fine, a different mount is not |
| **Hanuman** (Tuesdays, Saturdays) | Orange-red (sindoor) body, gada, folded or blessing hands; Ram's name or Ram-Sita in his heart if shown | Hanuman with a non-vegetarian or comic look; wrong mount |
| **Surya** (Sundays, Sankranti) | Chariot of seven horses, charioteer Aruna, two lotuses in hand | Four horses; a weapon |
| **Vishnu** (Thursdays, Ekadashi) | Blue, four arms: conch, Sudarshana chakra, gada, lotus; yellow pitambar; Garuda optional | Any order that swaps conch/chakra hands without the expert's ok |
| **Krishna / Radha-Krishna** (Braj channel, Janmashtami, Ekadashi) | Dark blue, flute, peacock feather, yellow pitambar; Radha beside him in Braj posts | Banke Bihari's own murti and shringar (§9.2) |
| **Ram** (Ayodhya, Ram Navami) | Dark/blue, bow and arrows; with Sita, Lakshman, Hanuman | The Ram Lalla murti (§9.2) |
| **Lakshmi** (Fridays, Diwali) | On a lotus, red sari, lotuses, gold coins; elephants optional | – |
| **Shani Dev** (Saturdays, Shani Shingnapur channel) | Dark skin, dark clothes, on a crow (or vulture), sword or bow | The Shingnapur shila as a carved idol (§9.2) |

The `character-bible` skill can hold one locked reference per deity (colours, what each hand holds), so the art
does not drift day to day; budget and generator are the designer's call (no spend without a yes).

---

## 10. Designer notes (P1 and N1 templates) and beatpack fields

### 10.1 P1 card template (1080 × 1350, 4:5 as D2)

| Zone | Height (about) | Content |
|---|---|---|
| Frame | 24 px border | One fixed frame colour per network (brand palette), the same every day: the recognition cue News18 gets from its red frame. |
| Top band | 90 px | Channel mark, centred (channel name in the edition's script, ≥ 40 px, not counted). |
| Art band | ~40% | Deity art on the left 45%; on the right: greeting (≥ 52 px), headline with big date (date ≥ 88 px), occasion line in the accent colour (≥ 72 px). AI label 48 px in the art's lower corner. |
| Table | ~38% | Five rows, label left in a muted tone, value right in ink, ≥ 52 px (Telugu ≥ 54 px, line height ≥ 1.6, E4 §5.5). Thin rules between rows. Optional small icons per row (sun, moon) that carry no meaning on their own. |
| Source band | 1 line | D46 source line, ≥ 48 px (Telugu 52 px), on the source tint as D2. |
| Share row | 1 line | Share line + QR (D15). |

Checks: the D2 checker's 48 px floor and overflow test; a Telugu P1 at large phone font (E4 §10.3); the art band
must not carry text the word count misses (all card text goes through the counter). If 10 lines don't fit, apply
§4.7's trim order; don't shrink the type.

### 10.2 N1 card template

D2's five-line card with: frame and channel mark as P1; **licensed photo** in the top ~45% (photo credit 48 px on it,
D15); headline ≥ 76 px (HI), 72 px (EN/HR/TE), ≤ 3 lines, accent runs from `[[...]]`; fact line ≥ 88 px (the number
a reader plans by); source band; share + QR. No AI label ever (photos only).

### 10.3 F1, F3, FC

Same frame and channel mark (if Q5 says yes); headline ≥ 72-76 px with accent runs; FC keeps E5's correction style
(dark panel, no photo) with the accent only on the right fact.

### 10.4 beatpack: what changes (described, not edited)

**Channel profile `pilgrim-whatsapp/channel.yaml`:**
- `formats.panchang` (code P1, state planned): parts `voice` (optional, Q6), `card` (lines: `channel-mark` not
  counted, `greeting`, `headline`, `occasion`, `table-row` × ≤ 5, `source` from new phrase `panchang_source_card`,
  `share` + qr, `art-label` not counted), `caption` (lines: `marker-headline`, `body` 2-3 sentences, `source` from
  `panchang_source`, `link` optional `read_more`, `share`, `reaction-block`).
- `formats.news` (code N1): as `alert-card` plus caption roles `not-announced` (required when the fact sheet has
  `gaps:`), `link` as `read_more` (tier-1 page or the owner's official site), `reaction-block`; card `image_rule:
  licensed-photo-only`.
- `formats.checklist.variants.morning-darshan`: retired; `slots.morning` → `panchang`; `slots.midday` →
  `[news, alert-card]`.
- New `reaction` block: `allowed_formats: [panchang, news]`, `roles: {🙏: devotional, 👍: practical, ❤️: giving,
  😢: cant}`, `never: [😂, 😮]`, `lines_per_block: 4 (3 min)`, per-group `lines` (§8.2) and `question_stems` (§8.1).
- `markers`: add `panchang: 🪔`; `banned_emoji` keeps 👇 except as the last character of the reaction prompt;
  `max_emoji_per_caption` counted outside the reaction block; remove the pray-line experiment note.
- `groups.<id>`: add `panchang_city` (name, lat, lon; Q1), `temple_calendars` (source id, URL, tier, coverage,
  `d6_signal_only` flag for bihariji.org), `rivers` for `[नदी]`, `weekday_deity` overrides (Shirdi Thursday).
- `art_policy`: `ai_allowed_formats: [panchang, festival-greeting]`, `ai_label` per edition, `never_ai` list (§9.2),
  `iconography` table (§9.3).
- `budgets`: `card_words.per_format.panchang: {en: 52, hi-Deva: 52, hi-Latn: 52, te: 43}`;
  `card_codepoints.per_format.panchang: {en: 285, hi-Deva: 275, hi-Latn: 325, te: 310}`;
  `caption_chars.per_format.{panchang,news}: {body: {en: 480, hi-Deva: 480, hi-Latn: 510, te: 550}, reaction:
  {en: 160, hi-Deva: 160, hi-Latn: 170, te: 160}, whole: {en: 640, hi-Deva: 640, hi-Latn: 680, te: 710}}`;
  counting note: the caption splits at its last blank line into body and reaction block.
- `lint` (new rules): `reaction_block_only_on` [panchang, news]; `reaction_emoji_in_roles`;
  `reaction_line_is_action` (HI ends in a future verb `-ेंगे/-ँगे`, TE in `-తాం/-ం/-లేం`, EN starts with a verb,
  "I'll" or "Going"); `no_outcome_claims` (add `दूर होगा`, `दूर होगी`, `कृपा मिलेगी`, `मनोकामना पूरी`, `దోషం పోతుంది`);
  `accent_runs_max: 2` and not on banned call words; `no_relative_day_on_card` for P1 (`आज`, `today`, `ఈరోజు`,
  `aaj`); `panchang_crosscheck_present` (fact sheet has a second panchang within ±2 min);
  `read_more_domain_tier1_or_owner`.
- `banned_phrases.hi-Deva`: add the outcome claims above; `te`: add `దోషం పోతుంది` for the reader to confirm.

**Platform pack `platforms/whatsapp-channel.yaml`:**
- `limits.channel_name_chars: 100` (V, faq 214063281402212).
- `facts` add: `reaction-settings` (Any emoji / Default only / None, V 214063281402212); `one-reaction-30-days` (V
  1137460963876321); `default-tray` (👍 ❤️ 😂 😮 😢 🙏, S 9to5Mac); `media-not-editable` (photos, videos, audio, polls,
  forwards can't be edited, V 1549633222110625); `link-preview-when-available` (V 290544379966533; inside an image
  caption: O no preview); `voice-transcripts` (V 290544379966533); `insights-threshold` (100 followers, ~1 week lag,
  reactions and poll results included, V 1446688872845683); `no-pdfs` (V).
- `untested` add: where the caption fold falls per script; whether a photo update's caption is editable; whether
  "Default only" restricts our four roles cleanly on Android and iPhone; whether forwarded copies keep WhatsApp's AI
  chip.

**Language packs:** phrases `panchang_source_card`, `panchang_source`, `weekday_day` (`<वार> · <देवता> का दिन`),
`reaction_prompt`, `not_announced` (`… अभी घोषित नहीं` / `… abhi ghoshit nahin` / `… not out yet` /
`… ఇంకా ప్రకటించలేదు`), placeholders for panchang slots; glossary rows: पंचांग, तिथि names, नक्षत्र names, राहुकाल
(HR fixed `Rahukaal`), निशीथ काल, सूर्योदय/सूर्यास्त (HR `Suryoday`/`Suryast` by the E4 §7 "already spelt" rule),
Ram Lalla, Subedarganj (`सूबेदारगंज` / `Subedarganj` / `సూబేదార్‌గంజ్`), rivers.

**Tools:** gochar.py takes `--city` (lat, lon) and outputs sunrise, sunset, tithi at local sunrise with end time,
nakshatra with end time, Rahukaal, Abhijit and Nishita windows (Escalation 2).

---

## 11. Per-format checklist (D42: paste-and-post, WhatsApp Channels fit)

Tick before pressing send. One fact sheet → one card PNG + one caption block + one voice file per edition, in
posting order.

**Every format**
- [ ] The card stands alone when forwarded: channel mark, place, date, source line, share line + QR (W7).
- [ ] Caption line 1 is bold and carries place + date + the key fact (W5, W6).
- [ ] Source line and link sit **above** the reaction block (or there is no block); link on its own line, full
      domain, inside the image caption, no shortener (W10, W11).
- [ ] Checked once more before sending: photo posts can't be edited (W8).
- [ ] Voice posted first, then the card (D9), except corrections (D19).
- [ ] HI/HR/TE ticked by their reader during the pilot (D12, D23).

**P1 Daily Panchang**
- [ ] Vrat line from a temple list entry for this date, or the weekday line (§4.5); never computed into a festival
      without Q2's answer.
- [ ] Times computed for **this channel's city**, cross-checked with a published panchang within ±2 min.
- [ ] Card ≤ 52 words (TE 43) and code points within §4.7; no "आज/today" on the card.
- [ ] Source line says both halves (D46) in the edition's words.
- [ ] Art: AI allowed, AI label on it, iconography checked (§9.3); never Sai Baba or a temple murti.
- [ ] Reaction block: four role emojis, acts only, ≤ 160-170 characters.
- [ ] Posted by 7 am site time.

**N1 Informative news**
- [ ] Routed right: nothing needs action within 48 h (else F1).
- [ ] The owner's notice read (tier 1); while press-only, the press marker is on card and caption and the post is
      **held** (§5.4).
- [ ] "Not announced yet" line present when the notice leaves a gap readers will ask about.
- [ ] Read-more → tier-1 notice, or the owner's official site labelled as such.
- [ ] Photo is licensed (never AI); credit on the card.
- [ ] Card ≤ 40 words (TE 33); caption within §4.7's N1 rows; reaction block last.

**F1 alert** · [ ] no reaction block · [ ] accent on the date/place only · [ ] booking note on booking-window posts.

**F3 evening checklist** · [ ] no reaction block · [ ] each item has its own tier-1 source; "2 things" rather than
pad · [ ] share line is the last line (E6 R3).

**FC correction** · [ ] no reaction block, no 🙏, no poll that day · [ ] accent only on the right fact · [ ] card and
caption first, voice after (D19) · [ ] then delete the wrong card and its voice note (E5).

---

## Assumptions

1. D9-D19, D41-PIL, D42-PIL and D46-PIL bind. P1 and N1 are new formats, so D9(c)'s "card as written" binds them only
   as far as they keep the guide's spine (greeting, headline, fact, source, share + QR); P1's table and N1's look
   are new. The channel mark on F1/F3/FC is a change to the guide's card and is asked (Q5).
2. "Times for the channel's site city" (D41b) means one city per channel per day; for multi-site channels that city
   is the PM's call (Q1). The sample uses Haridwar because the Haridwar Ardh Kumbh runs 14 Jan-20 Apr 2027 (ANI via
   search result, 13 Dec 2026, S).
3. The Mahakaleshwar list entry for 6 Mar 2027 is treated as covering Haridwar's festival line because Mahashivratri
   falls on the same tithi everywhere and both cities are on channel 1 (R6, "Shared candidates"). If the PM says no
   (Q4), the Haridwar card's occasion line becomes `[व्रत/पर्व] · [देवता]` and the source line keeps only
   `समय: गणना (हरिद्वार)`.
4. My sunrise/Rahukaal check is the NOAA approximation (±1-2 min). It shows that D46's computed path can match a
   published panchang; it does not replace the gochar.py build.
5. The four reaction emojis are one tap away on every viewer's phone (S, 9to5Mac). If WhatsApp ships custom trays
   widely, some readers will need the full picker (I).
6. A photo update's caption is treated as not editable (W8 reading); the device test confirms.
7. Hindi, Roman Hindi and Telugu text is an AI draft; Telugu vocabulary choices (గణన, రియాక్ట్ చేయండి, నిశీథ కాలం vs
   లింగోద్భవ కాలం for Mahashivratri) are flagged for the reader.
8. No P1 or N1 post is ready to publish: P1 needs the gochar.py city build and the PM's answers to Q1-Q4; N1 needs the
   NCR notice.

## Open questions

### Q1: For channels that cover several cities, whose sunrise and Rahukaal does the daily Panchang use?
header: P1 city
multi: no
why it matters: Somnath's Rahukaal on 6 Mar 2027 starts 29 minutes after Haridwar's; one wrong city makes the card wrong for most readers.
- Anchor city per season (Recommended) :: One city per channel, set per season: Kumbh = Haridwar to 20 Apr 2027, then Nashik/Ujjain; Mahakal = Ujjain. The card names it. One computation a channel a day.
- Main city plus one line :: Card shows the anchor city; the caption adds one line with the other cities' sunrise and Rahukaal. More useful, about 30 more characters and more checking each day.
- Rotate the cities :: A different site city each day. Every city gets its day, but readers in one city get the wrong times most days.

### Q2: On days with no temple festival, what goes on the Panchang card's occasion line?
header: No-fest days
multi: no
why it matters: About 4 days in 5 have no temple-listed festival (R6), and channels 2 and 5 have no temple list at all.
- Weekday and its deity (Recommended) :: "सोमवार · भगवान शिव का दिन". No vrat claimed, so nothing to source; art follows the weekday deity. Monthly vrats appear only where a temple list names them.
- Add computed monthly vrats :: Ekadashi, Pradosh, Purnima, Amavasya, Sankranti shown from the computed tithi, labelled "गणना". Richer, but our own date can differ by a day from local practice.
- Leave the line empty :: The card shows date and times only on those days. Simplest; loses the deity hook and the art's reason.

### Q3: When a temple list and the computed tithi put a festival on different dates, what does the card say?
header: Date clash
multi: no
why it matters: R6 found Annakoot on 9 Nov (Bihariji) vs 10 Nov 2026 (Khatu); D46 says temple lists win, but the computed udaya tithi can still disagree.
- Temple date, rule logged (Recommended) :: Print the temple's date. The computed tithi is the one at local sunrise (udaya tithi); a clash is logged and an expert reviews it monthly. Readers see one date.
- Temple date plus a note :: Print the temple's date and add a caption line: "कुछ पंचांगों में <date>". Transparent; adds a line and may confuse elders.
- Hold for the expert :: On any clash, the festival line waits until the expert (vedic-astrologer review) rules that day. Safest; the morning post may go out late or without the line.

### Q4: May one temple's festival list fill the Panchang line for another site, and may bihariji.org be used?
header: Shared lists
multi: no
why it matters: Haridwar, Kashi, Ayodhya, Prayagraj, Shirdi and others have no list; D6(d) made bihariji.org a signal only.
- Same channel, same tithi (Recommended) :: A list may fill another site's line on the same channel when the festival's tithi is the same everywhere (Mahashivratri); the card names the temple. bihariji.org stays a signal.
- Own temple only :: Each site uses only its own temple's list; otherwise the weekday line. Strictest; Haridwar's Mahashivratri card shows a placeholder.
- Any listed temple, any channel :: Khatu's and Ujjain's lists fill vrat days on all channels, and bihariji.org counts as tier 1 for Braj festivals. Most coverage; reopens D6(d).

### Q5: Add a channel mark (the channel's name) to the top of the alert, checklist and correction cards?
header: Channel mark
multi: no
why it matters: Forwards carry no description (W7); D9(c) kept the guide's card as written.
- Yes, top label only (Recommended) :: The channel name in the edition's script, top centre, not counted in the 40 words. Forwards say whose post it is. P1 and N1 have it either way.
- Only on new formats :: P1 and N1 carry it; F1, F3 and FC stay as the guide wrote them. The look differs between formats.
- No :: No channel name on any card; the QR and the "Forwarded" link do the job. Matches the guide; a forwarded screenshot loses its origin.

### Q6: Does the daily Panchang need a voice note every day?
header: P1 voice
multi: no
why it matters: 20 channels × 3 recordings a morning (HR reuses HI) adds about 15 recordings at dawn.
- Festival days only (Recommended) :: Voice on days with a temple-listed festival or a snan day; card and caption alone on weekday-line days. Cuts most morning recordings.
- Every day, as D9 :: Voice first on every P1, as on every other post. Consistent; the heaviest load.
- Never on P1 :: P1 is card and caption only. Lightest; listeners who rely on voice miss the panchang.

### Q7: Set every channel's reactions to "Default only"?
header: Reactions
multi: no
why it matters: WhatsApp lets admins allow Any emoji, Default only, or None (faq 214063281402212); our four roles are all in the default tray.
- Default only (Recommended) :: Readers pick from the six default emojis, so counts land on our four roles (and a few 😂/😮). Cleaner numbers; less playful.
- Any emoji :: Readers can react with anything. More expressive; counts spread out and the roles get harder to read.

## Escalations

1. **bihariji.org vs D6(d).** R6 proposes the Bihariji festival table for Braj vrat lines; D6(d) made bihariji.org a
   signal only until the court-appointed committee publishes. Using it as a vrat source needs the user (Q4).
2. **gochar.py can't do D46 yet.** It computes tithi at Delhi sunrise only and has no sunrise, sunset, Rahukaal or
   muhurat output; `swisseph` is not installed on this machine. P1 can't run on D46's computed path until a builder
   adds a city parameter and those outputs (with a test against a published panchang for 3 cities). My NOAA check
   (§4.8) shows the arithmetic matches Drik within a minute.
3. **The N1 sample is press-only.** The Subedarganj change rests on Amar Ujala (4 Dec 2026) via an aggregator
   (HinduTone, 7 Dec 2026); the 72-specials figure on Curly Tales (26 Nov 2026). No NCR notice was found, and two
   press pages are gone or blocked. Before any real post, a person reads the NCR / Prayagraj division notice or
   @CPRONCR. Magh Mela 2027 official sources were already an R3 gap.
4. **The Ujjain API is vendor-hosted and undocumented** (R6). P1's Mahakal and Kumbh vrat lines would depend on it;
   keep the saved copy and ask the temple, as R6 says.
5. **Haridwar's Amrit Snan dates still rest on PTI** (E4 Escalation 2); `haridwarkumbh.uk.gov.in` returned only its
   title today.
6. **Actions needing a yes:** none taken. Nothing was posted, created, generated (no AI art), rendered in the design
   folder or edited in beatpack.

---

## E8 changes, machine-readable

For the builder to re-copy the goldens and the pack tables. `old: null` = new string. Strings are exact, as typed.
HI, HR and TE strings: `native_check: needed`.

```yaml
e8:
  date: 2026-12-16
  author: hh-editor
  doc: hq/editorial/E7-formats-v2.md
  decisions: [D42-PIL, D53-PIL, D59-PIL]
  native_check: {en: not-needed, hi-Deva: needed, hi-Latn: needed, te: needed}

  # 1. N1 date (golden/posts/n1-*.card.txt and n1-*.caption.txt)
  n1:
    hi-Deva:
      card_headline: {old: "माघ मेला: प्रयागराज एक्सप्रेस सूबेदारगंज से", new: "माघ मेला: 13 जनवरी से प्रयागराज एक्सप्रेस सूबेदारगंज पर"}
      caption_line1: {old: "🚆 *माघ मेला: प्रयागराज एक्सप्रेस सूबेदारगंज से*", new: "🚆 *माघ मेला: 13 जनवरी से प्रयागराज एक्सप्रेस सूबेदारगंज पर*"}
      caption_body:
        - {old: "मेले के लिए 72 मेला स्पेशल ट्रेनें भी चलेंगी; उनके नंबर और समय अभी घोषित नहीं।", new: "72 मेला स्पेशल ट्रेनें भी चलेंगी; उनके नंबर और समय अभी घोषित नहीं।"}
      counts: {card_words: 38, card_code_points: 168, caption_chars: 619, body: 461, reaction_block: 156, line1: 59}
    hi-Latn:
      card_headline: {old: "Magh Mela: Prayagraj Express Subedarganj se", new: "Magh Mela: 13 January se Prayagraj Express Subedarganj par"}
      caption_line1: {old: "🚆 *Magh Mela: Prayagraj Express Subedarganj se*", new: "🚆 *Magh Mela: 13 January se Prayagraj Express Subedarganj par*"}
      caption_body:
        - {old: "Mele ke liye 72 mela special trainein bhi chalengi; unke number aur samay abhi ghoshit nahin.", new: "72 mela special trainein bhi chalengi; unke number aur samay abhi ghoshit nahin."}
      counts: {card_words: 38, card_code_points: 187, caption_chars: 671, body: 503, reaction_block: 166, line1: 62}
    en:
      card_headline: {old: "Magh Mela: Prayagraj Express moves to Subedarganj", new: "Magh Mela: Prayagraj Express moves to Subedarganj from 13 Jan"}
      caption_line1: {old: "🚆 *Magh Mela: Prayagraj Express at Subedarganj*", new: "🚆 *Magh Mela: Prayagraj Express at Subedarganj from 13 Jan*"}
      caption_body:
        - {old: "Subedarganj is in Prayagraj city. 72 mela specials will also run; numbers and times are not out yet.", new: "Subedarganj is in Prayagraj city. 72 mela specials will also run; numbers, times not out yet."}
      reaction_lines:   # item 2: now §8.2 group 2 lines
        - {role: "👍", old: "I'll board at Subedarganj", new: "Board at Subedarganj"}
        - {role: "🙏", old: "Going for the Sangam dip", new: "Bathe at the Sangam"}
        - {role: "❤️", old: "Taking elders along", new: "Take elders along"}
      counts: {card_words: 38, card_code_points: 173, caption_chars: 604, body: 476, reaction_block: 126, line1: 59}
    te:
      card_headline: {old: "మాఘ మేళా: ప్రయాగ్‌రాజ్ ఎక్స్‌ప్రెస్ సూబేదార్‌గంజ్ నుంచి", new: "మాఘ మేళా: జనవరి 13 నుంచి సూబేదార్‌గంజ్‌లో ప్రయాగ్‌రాజ్ ఎక్స్‌ప్రెస్"}
      caption_line1: {old: "🚆 *మాఘ మేళా: ప్రయాగ్‌రాజ్ ఎక్స్‌ప్రెస్ సూబేదార్‌గంజ్ నుంచి*", new: "🚆 *మాఘ మేళా: జనవరి 13 నుంచి సూబేదార్‌గంజ్‌లో ప్రయాగ్‌రాజ్ ఎక్స్‌ప్రెస్*"}
      counts: {card_words: 31, card_code_points: 188, caption_chars: 709, body: 548, reaction_block: 159, line1: 71}
    voice: unchanged   # §5.2: the voice keeps the dateless headline

  # 2. Reaction lines: §8.2-8.3 are the single source (P1 samples unchanged; their lines are now in §8.2-8.3)
  reaction_lines_added:
    - group: kumbh
      role: "🙏"
      use: p1-festival-day
      en: {old: null, new: "Take the [river] dip, do [deity] puja"}
      hi-Deva: {old: null, new: "[नदी] स्नान और [देवता] पूजा करेंगे"}
      hi-Latn: {old: null, new: "[nadi] snan aur [devta] pooja karenge"}
      te: {old: null, new: "[నది] స్నానం, [దేవత]పూజ చేస్తాం"}
    - group: all
      role: "😢"
      use: p1
      en: {old: null, new: "Can't this time"}
      hi-Deva: {old: null, new: "इस बार नहीं कर पाएँगे"}
      hi-Latn: {old: null, new: "Is baar nahin kar payenge"}
      te: {old: null, new: "ఈసారి కుదరదు"}
  reaction_lines_rule: {p1_sad_line: "can't do (above)", n1_sad_line: "Can't go this time / इस बार नहीं जा पाएँगे / Is baar nahin ja payenge / ఈసారి వెళ్లలేం"}
  glossary_slots_added:
    - slot: deity
      forms: {en: "[deity]", hi-Deva: "[देवता]", hi-Latn: "[devta]", te: "[దేవత]"}
      example_fill: {en: Shiva, hi-Deva: शिव, hi-Latn: Shiv, te: శివ}
  fixture_s_rows: retire   # F6's s-* sample-only rows are covered by the two rows above plus the EN N1 change

  # 3. Weekday lines (pack table weekday_lines; E7 had Monday only, so the rest are new in E7)
  weekday_lines:
    - {dow: 7, day: Sunday, deity: Surya, en: "Sunday · Surya Dev's day", hi-Deva: "रविवार · सूर्य देव का दिन", hi-Latn: "Ravivar · Surya Dev ka din", te: "ఆదివారం · సూర్యభగవానుడికి ప్రీతికరమైన రోజు",
       changed_from_f6_draft: {te: {old: "ఆదివారం · సూర్యదేవుడికి ప్రీతికరమైన రోజు", new: "ఆదివారం · సూర్యభగవానుడికి ప్రీతికరమైన రోజు"}},
       art: {ai: true, cue: "Surya in a chariot drawn by seven horses, charioteer Aruna, a lotus in each of two hands, dawn sky", never: "four horses; a weapon"}}
    - {dow: 1, day: Monday, deity: Shiva, en: "Monday · Lord Shiva's day", hi-Deva: "सोमवार · भगवान शिव का दिन", hi-Latn: "Somvar · Bhagwan Shiv ka din", te: "సోమవారం · శివుడికి ప్రీతికరమైన రోజు",
       art: {ai: true, cue: "Shiva: ash-pale or blue-grey skin, blue throat, third eye, matted locks with crescent moon and the Ganga stream, serpent at the neck, rudraksha, trishul with damaru, tiger skin; Nandi optional", never: "sindoor on the forehead, crown jewels, raised weapons, a named temple's lingam"}}
    - {dow: 2, day: Tuesday, deity: Hanuman, en: "Tuesday · Lord Hanuman's day", hi-Deva: "मंगलवार · हनुमान जी का दिन", hi-Latn: "Mangalvar · Hanuman ji ka din", te: "మంగళవారం · హనుమంతుడికి ప్రీతికరమైన రోజు",
       art: {ai: true, cue: "Hanuman: sindoor-orange body, gada, folded or blessing hands; Ram-Sita in his heart optional", never: "comic or cartoon-fierce look; wrong mount"}}
    - {dow: 3, day: Wednesday, deity: Ganesha, en: "Wednesday · Lord Ganesha's day", hi-Deva: "बुधवार · भगवान गणेश का दिन", hi-Latn: "Budhvar · Bhagwan Ganesh ka din", te: "బుధవారం · వినాయకుడికి ప్రీతికరమైన రోజు",
       art: {ai: true, cue: "Ganesha: elephant head, one broken tusk, four arms with goad, noose, modak and blessing hand; mouse", never: "both tusks whole; a different mount"}}
    - {dow: 4, day: Thursday, deity: Vishnu, en: "Thursday · Lord Vishnu's day", hi-Deva: "गुरुवार · भगवान विष्णु का दिन", hi-Latn: "Guruvar · Bhagwan Vishnu ka din", te: "గురువారం · విష్ణువుకు ప్రీతికరమైన రోజు",
       art: {ai: true, cue: "Vishnu: blue, four arms with conch, Sudarshana chakra, gada, lotus; yellow pitambar; Garuda optional", never: "conch and chakra hands swapped without the expert's ok"}}
    - {dow: 5, day: Friday, deity: Lakshmi, en: "Friday · Devi Lakshmi's day", hi-Deva: "शुक्रवार · देवी लक्ष्मी का दिन", hi-Latn: "Shukravar · Devi Lakshmi ka din", te: "శుక్రవారం · లక్ష్మీదేవికి ప్రీతికరమైన రోజు",
       art: {ai: true, cue: "Lakshmi on a lotus, red sari, lotuses in hand, gold coins; elephants optional", never: null}}
    - {dow: 6, day: Saturday, deity: Shani Dev, en: "Saturday · Shani Dev's day", hi-Deva: "शनिवार · शनि देव का दिन", hi-Latn: "Shanivar · Shani Dev ka din", te: "శనివారం · శనిదేవుడికి ప్రీతికరమైన రోజు",
       art: {ai: true, cue: "Shani Dev: dark skin, dark clothes, on a crow (or vulture), sword or bow", never: "the Shani Shingnapur shila as a carved idol"}}
  weekday_lines_by_group:
    shirdi-nashik:
      - {dow: 4, day: Thursday, deity: Sai Baba, en: "Thursday · Sai Baba's day", hi-Deva: "गुरुवार · साईं बाबा का दिन", hi-Latn: "Guruvar · Sai Baba ka din", te: "గురువారం · సాయిబాబాకు ప్రీతికరమైన రోజు",
         art: {ai: false, cue: "licensed photograph of Sai Baba from the I1 library once licensed; else no figure (lamp and flowers band), no AI label", never: "any generated or repainted Sai Baba face"}}
  weekday_art_label: {en: "AI image", hi-Deva: "AI चित्र", hi-Latn: "AI chitra", te: "AI చిత్రం"}   # §9.1, only when ai: true

  # 4. Anchor city by season (D59-PIL, §4.11). Dates inclusive. Shorter row wins on overlap.
  anchor_cities:
    window: {from: 2027-01-01, to: 2028-03-31}
    confirm_days_ahead: 14
    defaults: {kumbh: Haridwar, kashi-ayodhya-prayagraj: Varanasi, braj-khatu-shyam: Vrindavan, mahakal-jyotirlingas: Ujjain, shirdi-nashik: Shirdi}
    rows:
      - {id: K1, group: kumbh, from: 2027-01-01, to: 2027-04-20, city: Haridwar, event: "Haridwar Ardh Kumbh (14 Jan–20 Apr 2027; Amrit Snan 6 Mar, 8 Mar, 14 Apr)", mark: S, status: confirm_by_desk, source: "https://theprint.in/india/dates-announced-for-bathing-festivals-during-ardh-kumbh-mela-in-haridwar/2905092/"}
      - {id: K2, group: kumbh, from: 2027-04-21, to: 2028-03-31, city: Nashik, event: "Nashik–Trimbakeshwar Simhastha (mela period from 15 Jun 2027; Amrut Snan 2 Aug, 31 Aug, 11 Sep Nashik, 12 Sep Trimbakeshwar; ends 24 Jul 2028)", mark: V, status: confirmed, source: "https://simhasthamahakumbh.maharashtra.gov.in/snan-calendar"}
      - {id: K3, group: kumbh, from: 2028-03-27, to: 2028-05-27, city: Ujjain, event: "Ujjain Simhastha 2028 (press dates; core baths 9 Apr–8 May 2028)", mark: S, status: pending_official, source: "https://www.dailypioneer.com/2024/state-editions/chief-minister-reviews-proposed-action-plan-of-simhastha-2028.html"}
      - {id: A1, group: kashi-ayodhya-prayagraj, from: 2027-01-14, to: 2027-03-06, city: Prayagraj, event: "Magh Mela 2027 (Makar Sankranti 14/15 Jan to Mahashivratri 6 Mar)", mark: S, status: confirm_by_desk, source: "https://curlytales.com/india/travel/magh-mela-dates-significance-how-it-differs-from-maha-kumbh/"}
      - {id: A2, group: kashi-ayodhya-prayagraj, from: 2027-04-07, to: 2027-04-15, city: Ayodhya, event: "Chaitra Navratri to Ram Navami (15 Apr 2027)", mark: S, status: confirm_by_desk, source: "https://www.officeholidays.com/countries/india/ram_navami.php"}
      - {id: A3, group: kashi-ayodhya-prayagraj, from: 2027-10-27, to: 2027-10-29, city: Ayodhya, event: "Deepotsav (Diwali eve) and Diwali 29 Oct 2027", mark: I, status: confirm_by_desk, source: "https://www.astrosage.com/2027/hindu-holidays-2027.asp"}
      - {id: A4, group: kashi-ayodhya-prayagraj, from: 2028-01-15, to: 2028-02-23, city: Prayagraj, event: "Magh Mela 2028 (Makar Sankranti to Mahashivratri, tithi-derived)", mark: I, status: confirm_by_desk, source: null}
      - {id: B1, group: braj-khatu-shyam, from: 2027-03-09, to: 2027-03-15, city: Khatu, event: "Phalguni Lakkhi mela opens (Phalgun Shukla Pratipada)", mark: S, status: confirm_by_desk, source: "https://www.bhaktibharat.com/en/festival/falgun-mela"}
      - {id: B2, group: braj-khatu-shyam, from: 2027-03-16, to: 2027-03-17, city: Barsana, event: "Lathmar Holi, Barsana (16 or 17 Mar; Nandgaon next day)", mark: S, status: confirm_by_desk, source: "https://www.incredibleindia.gov.in/en/festivals-and-events/uttar-pradesh/rangotsav-2027"}
      - {id: B3, group: braj-khatu-shyam, from: 2027-03-18, to: 2027-03-19, city: Khatu, event: "Lakkhi mela main days: Phalgun Shukla Ekadashi 18 Mar, Dwadashi 19 Mar", mark: V, status: confirmed, source: "https://www.shrishyammandir.com/wp-content/uploads/2026/05/IMG_0252.JPG.jpeg"}
      - {id: B4, group: braj-khatu-shyam, from: 2027-07-14, to: 2027-07-18, city: Govardhan, event: "Mudiya Purnima mela to Guru Purnima (about 18 Jul 2027)", mark: I, status: confirm_by_desk, source: null}
      - {id: B5, group: braj-khatu-shyam, from: 2027-08-24, to: 2027-08-25, city: Mathura, event: "Janmashtami (Smarta 24 Aug, Vaishnava 25 Aug 2027)", mark: S, status: confirm_by_desk, source: "https://www.astrosage.com/2027/hindu-holidays-2027.asp"}
      - {id: B6, group: braj-khatu-shyam, from: 2027-09-08, to: 2027-09-08, city: Barsana, event: "Radha Ashtami (about 8 Sep 2027)", mark: I, status: confirm_by_desk, source: null}
      - {id: B7, group: braj-khatu-shyam, from: 2028-02-26, to: 2028-03-08, city: Khatu, event: "Phalguni Lakkhi mela 2028 (about 26 Feb–8 Mar; split for Lathmar Holi 2028 once dates publish)", mark: I, status: confirm_by_desk, source: null}
      - {id: M1, group: mahakal-jyotirlingas, from: 2027-01-01, to: 2028-03-31, city: Ujjain, event: "Default all through: Mahashivratri 6 Mar 2027, Shravan–Bhadrapad sawaris (about late Jul–early Sep 2027), Simhastha 2028 run-up", mark: V, status: confirmed, source: "https://prod-api.mahakal.brainabove.net/public/api/v1/panchang"}
      - {id: S1, group: shirdi-nashik, from: 2027-07-29, to: 2027-09-12, city: Nashik, event: "Simhastha peak: Nagar Pradakshina 29 Jul, Amrut Snan 2 Aug, 31 Aug, 11 Sep (Nashik), 12 Sep (Trimbakeshwar)", mark: V, status: confirmed, source: "https://simhasthamahakumbh.maharashtra.gov.in/snan-calendar"}
    pm_calls: ["K3 switch date once MP notifies Simhastha 2028", "Somnath row for Kartik Purnima on mahakal-jyotirlingas: left out (on Ujjain)"]
```
