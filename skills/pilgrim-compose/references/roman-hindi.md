# Roman Hindi (HR): transliteration rules

Copied from E4 §4 (`bulletins/formats-guide-four-languages.md`, E4b + E6). E4 wins if they differ.

**The one rule above all:** HR is the HI text in Latin letters. Same words, same order. HR never adds, drops or rewords; if a Roman line reads badly, fix the Hindi line and transliterate again. Names and fixed terms come from `glossary.md` and beat the scheme. Every HR line **needs native check** (the Hindi reader approves HI and HR side by side, one tick for both).

Checks the build runs on HR: no Devanagari, no diacritics, no AM/PM/IST.

**Principle.** HR is the HI text written in Latin letters (the Hindi reader approves both in one pass), the way people already type Hindi
in chats. It is spelled phonetically, with no accents or symbols, and it fits the example D10 gives:
"Amrit Snan ki 3 tareekhein note kar lein". **Names and fixed terms come from the glossary (§7) and
override the scheme.** Everything else follows the table below.

## 1. The scheme

| Devanagari | Roman | Example |
|---|---|---|
| अ (inherent a) | a, and dropped wherever Hindi speakers drop it, always at the end of a word | कर → kar, अपनों → apnon, योजना → yojna |
| आ / ा | **aa** when it is a word's first letter or in a one-syllable word; **a** everywhere else | आज → aaj, आरती → aarti, बात → baat, नाम → naam; तारीख → tareekh, जानकारी → jankari, माता → mata |
| इ / ि | i | किसी → kisi |
| ई / ी | **ee** inside a word, **i** at the end | तारीख → tareekh, भीड़ → bheed; की → ki, जानकारी → jankari |
| उ / ु | u | उन → un |
| ऊ / ू | **oo** inside a word, **u** at the end | सूचना → soochna, दूसरी → doosri; खाटू → Khatu |
| ए / े | e | रहे → rahe |
| ऐ / ै | ai | है → hai |
| ओ / ो | o | को → ko |
| औ / ौ | au | और → aur |
| ं ँ (nasal) | n; **m** before p, ph, b, bh, m | संक्रांति → Sankranti, कुंभ → Kumbh |
| ें एँ | ein | लें → lein, भेजें → bhejein, तारीखें → tareekhein |
| ैं | ain | हैं → hain |
| ों | on | दोस्तों → doston |
| ीं | in | नहीं → nahin |
| Vowel after vowel | y between them, as spoken | पहुँचाएँ → pahunchayein, दबाएँ → dabayein |
| क ख ग घ | k kh g gh | |
| च छ ज झ | ch chh j jh | |
| ट ठ ड ढ / त थ द ध | t th d dh (retroflex and dental are not told apart) | |
| ड़ ढ़ | d, dh | जुड़े → jude, पढ़ें → padhein |
| न ण म | n n m | |
| प फ ब भ | p ph b bh | फाल्गुन → Phalgun |
| य र ल | y r l | |
| व | **w** after a consonant, **v** elsewhere | विश्वनाथ → Vishwanath, हरिद्वार → Haridwar; व्रत → vrat |
| श ष स ह | sh sh s h | |
| ऋ | ri | अमृत → Amrit |
| क्ष त्र ज्ञ | ksh, tr, gy | क्षेत्र → kshetra, यात्रा → yatra, ज्ञान → gyan |
| ज़ फ़ | z, f; other nukta letters as plain (ख़ → kh, क़ → k, ग़ → g) | सिर्फ़ → sirf |
| ॐ | Om | |
| । | . (full stop) | |

**Fixed spellings for common words** (they beat the scheme because everyone already types them this
way): hum (हम), tum (तुम), main (मैं), yeh (यह), woh (वह), hai, hain, nahin, kya, aur, mein (में),
se, ko, ka, ki, ke, bhi, ek, tak, par.

**English loanwords keep English spelling**, because HI writes them in Devanagari as loans: note,
booking, ticket, pass, train, parking, site, channel, circuit.

**Capitals:** sentence case. Capitalise names, deities, festivals and greetings (Ganga, Mahakal,
Amrit Snan, Har Har Gange). No hyphens inside words; keep a hyphen only where HI has one
(माता-पिता → Mata-pita).

- **Do:** `Jo snan ko ja rahe hain, un tak pahunchayein`
- **Don't:** `Jō snān kō jā rahē haĩ` (diacritics), `Jo snaan ko jaa rahe hai` (aa everywhere, and
  the nasal is lost), `Jo snan ko jaa rhe h` (chat shorthand)

Known quirk: बात → baat but बातें → batein, because the aa-rule counts syllables. The Hindi reader may
move either word into the fixed list; whatever they pick is then used every time.

## 2. Numbers, dates, times

- Digits: Western digits, exactly as in HI (`3`, `14`, `2027`). HI already uses Western digits
  (guide card: "14 दिसंबर 2026").
- Dates: `6 March 2027`, day first, the English month name spelled out (Hindi uses the English
  months: मार्च = March), no "6th". Weekdays in Hindi: Ravivar, Somvar, Mangalvar, Budhvar, Guruvar,
  Shukravar, Shanivar.
- Times: as HI says them, `subah 4 baje`, `shaam 6:30 baje`. No AM/PM, no IST (C4 fix 9).
- Hindu months and tithis come from the glossary: Phalgun Amavasya, Magh Purnima, Ekadashi.
- Placeholders are transliterated too: `[tareekh]`, `[samay]`, `[ghat]`.
- **Do:** `6 March 2027, Shanivar` **Don't:** `6th Mar '27, Sat`

