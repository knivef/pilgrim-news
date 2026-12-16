# Telugu (TE): rules

Copied from E4 §5 (`bulletins/formats-guide-four-languages.md`). E4 wins if they differ.

TE is **rebuilt** from the fact sheet for a far reader (Andhra Pradesh, Telangana, abroad), with the HI text as a tone reference only: never translated line by line. Every TE line **needs native check**.

Also from E7: P1 captions name the Hindu month in the **amanta** system (`మాఘ బహుళ త్రయోదశి` where HI says `फाल्गुन कृष्ण त्रयोदशी`); the tithi is the same. Telugu card cap is 33 words / 200 code points (P1: 43 / 310). Reaction lines end in `-తాం` / `-ం` / `-లేం`; the prompt is `రియాక్ట్ చేయండి 👇` (the reader may prefer `ఎమోజీతో చెప్పండి 👇`). `గణన` for "computed" is the editor's pick; the reader may prefer `లెక్కింపు`.

Checks the build runs on TE: Western digits only, no Devanagari, `ప్రయాగ్‌రాజ్` keeps U+200C.

## 1. Register: respectful, simple
- Modern written Telugu as in the dailies (vyavaharika), not the classical literary style
  (granthika) and not regional slang.
- Address the reader in the respectful plural: `-ండి` imperatives (చేసుకోండి, పంపండి, నొక్కండి).
- Short sentences, one fact each. Use common loanwords where readers use them (బుకింగ్, పార్కింగ్,
  సైట్); use Telugu where it is the everyday word (రైలు, not ట్రైన్; హారతి, not ఆర్తీ).
- The guide's per-channel tone carries over through word choice: calm for Kumbh, warm for Braj,
  gentle for Shirdi.
- **Do:** `అమృత స్నానం 3 తేదీలు నోట్ చేసుకోండి` **Don't:** `అమృతస్నాన తిథిత్రయమును గమనింపుడు` (classical)
  or `డేట్స్ నోట్ చేస్కో` (slangy, singular)

## 2. Names of deities, places and festivals
1. Where Telugu has an established form, use it, with Telugu endings: హారతి, దర్శనం, స్నానం,
   మహాశివరాత్రి, ఏకాదశి, కుంభమేళా, బృందావనం, ఉజ్జయిని, మహాకాళేశ్వర.
2. Otherwise transliterate the Hindi name: హరిద్వార్, నాసిక్, ఖాటూ శ్యామ్, బాంకే బిహారీ, బర్సానా.
3. Pick the spelling Telugu newspapers use most. I counted Google News Telugu titles today
   (secondary; the native reader has the final word): హరిద్వార్ 36 vs 0 for హరిద్వారా; ఉజ్జయిని 73
   vs 1 for ఉజ్జయిన్; షిర్డీ 86 vs 36 for షిరిడీ; బృందావనం 56 vs 32 for బృందావన్; కుంభమేళా 93 vs 8 for
   కుంభ మేళా; భస్మ హారతి 7 vs 1; నాసిక్ 41 vs 1; సోమనాథ్ 40. Thin data, so it needs the reader's
   choice: అమృత స్నానం, త్రయంబకేశ్వర్, శని శింగణాపూర్, ఖాటూ శ్యామ్.
4. **ప్రయాగ్‌రాజ్ needs the zero-width non-joiner (U+200C) after గ్.** Without it the letters join
   into a conjunct (ప్రయాగ్రాజ్). Titles: 33 with the joiner-breaker, 1 without. Copy it from the
   glossary; never retype it.
5. Name the state on first mention when a Telugu reader could confuse the place with a local one
   (ఉజ్జయిని, కాశీ; §3).
6. Agency names and URLs stay in Latin (PTI, `haridwarkumbh.uk.gov.in`). Telugu papers often write
   పీటీఐ; the reader may switch to that.
- **Do:** `కాశీ (వారణాసి)`, `ప్రయాగ్‌రాజ్` **Don't:** `కాశి`, `ప్రయాగ్రాజ్`, `ఉజ్జయిన్`

## 3. Numerals: Western digits (recommended)
- **Western digits (0-9) everywhere, card and caption.** Evidence: none of the three Telugu dailies'
  home pages fetched today uses a single Telugu digit (Eenadu, Sakshi, Andhra Jyothy; observed,
  2026-12-14). Readers see Western digits in Telugu every day.
- Second reason: one fact sheet, four editions. With Western digits in all four, a script can check
  that every edition carries the same digits as the fact sheet. Telugu digits (౬, ౮, ౧౪) would break
  that check and look old-fashioned.
- **Do:** `మార్చి 6` **Don't:** `మార్చి ౬`

## 4. Dates and times
- Month first, as Sakshi and Eenadu write: `మార్చి 6`; with the year, `మార్చి 6, 2027`; "on a
  date" takes `న`: `మార్చి 6న`. Gregorian months as the papers spell them: జనవరి, ఫిబ్రవరి, మార్చి,
  ఏప్రిల్, మే, జూన్, జూలై, ఆగస్టు, సెప్టెంబర్, అక్టోబర్, నవంబర్, డిసెంబర్.
- Weekdays: ఆదివారం, సోమవారం, మంగళవారం, బుధవారం, గురువారం, శుక్రవారం, శనివారం.
- Times: `ఉదయం 4 గంటలకు`, `సాయంత్రం 6:30కు`. No AM/PM. No IST (readers in India). Telugu readers
  abroad are many; revisit after the pilot if follower data shows it.
- "As of": on the card, `[తేదీ] నాటికి` (the short stamp keeps the card within 33 words); in the
  caption, `[తేదీ] నాటికి సమాచారం`. The native reader confirms the short stamp reads naturally. Source: `మూలం: …`. Administration: `యంత్రాంగం`, as in the
  dailies' `జిల్లా యంత్రాంగం`.
- **Do:** `మార్చి 6, 2027, శనివారం` **Don't:** `06/03/2027` (month and day order is ambiguous to
  readers abroad)

## 5. Font and rendering checks on the card (before the first Telugu card ships)
1. **Shaping engine.** The card renderer must shape text with HarfBuzz (a browser or Skia renderer,
   or Pillow built with libraqm). Without it, Telugu conjuncts and vowel signs fall apart (స్నా
   renders as స + ్ + న + ా). The same applies to Devanagari. Test strings: స్నానం,
   ప్రయాగ్‌రాజ్, త్రయంబకేశ్వర్, జ్యోతిర్లింగాలు, అర్ధ, శ్రీ, క్ష.
2. **Font:** Noto Sans Telugu (open licence, weights 100-900), with Noto Sans as the fallback for
   Latin and digits. Check that digits sit on the same baseline as the Telugu.
3. **Line height ≥ 1.6** for Telugu (1.5 for Devanagari, 1.3 for Latin). Telugu stacks consonants
   below the line (vattulu) and vowel marks above. Check that nothing is clipped by the source band
   or the image edge.
4. **Size floor:** no card text under 48 px on a 1080 px card (C4's floor: about 13 dp on a 360 dp
   phone). Telugu glyphs look smaller at the same size, so set the Telugu source line at 52 px.
5. **Caption fonts differ by phone:** Android draws captions in Noto Sans Telugu, and iPhone uses
   its own Telugu font, so lines break in different places. The device test checks both (I).
6. **Bold in captions:** check that `*…చేసుకోండి*` closes when the last letter carries a vowel sign
   or a virama, as for Devanagari.
7. **The joiner-breaker survives:** paste ప్రయాగ్‌రాజ్ from the drafting tool into WhatsApp and
   check it still shows the halant form.

