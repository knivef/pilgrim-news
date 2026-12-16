# The reaction block (E7 §3, §8 as revised by E8; D41-PIL, D53-PIL)

**E7 §8.2-8.3 (E8) are the only source for reaction lines.** A post uses a line below with its `[...]` slots filled
from the glossary, or the editor adds a row to E7 §8.2 first (then here). The build checks every line against
these tables (`reaction_line_from_set`).

Followers can't reply; they react once per update. The block is the channel's one feedback loop.
Channels are set to **"Default only"** reactions (D53-PIL), so the four roles are one tap away.

## Shape (last lines of the caption, after the share line and one blank line)

```
*<question>* <prompt> 👇
🙏 <devotional act>
👍 <practical step this post makes possible>
❤️ <act of giving or care>
😢 <can't this time>
```

## Fixed roles

| Emoji | Role |
|---|---|
| 🙏 | the day's devotional act: snan, darshan, puja, vrat, aarti, jaap |
| 👍 | the practical step this post makes possible: take the train, leave early, book on the official site, keep Rahukaal free |
| ❤️ | giving or care: daan, seva, bhandara, taking elders along |
| 😢 | can't this time |
| 😂 😮 | never |

## Rules

1. **Only on P1 and N1.** Never on F1, F3 or FC, and never on a post next to a correction.
2. Every line is an act the reader can do, first-person plural future (HI `करेंगे`, TE `చేస్తాం`, EN a
   verb, "I'll …" or "Going …"). No sentiments, opinions, promised results or astrology outcomes.
3. The act must be possible and safe for the post's facts (no ghat snan on a day the ghat is closed).
4. No pressure: no counts, no "ज़रूर", no "सबको भेजें".
5. Four lines, one per role, order free. Three only if no honest giving/care act exists (drop ❤️).
6. Same roles in all four editions of a channel; the words are written per language, not translated.
7. Question: bold, one line, names the occasion or trip, never "आज/today".
8. Emoji budget: the block adds exactly five (👇 + four roles); the caption's 2-emoji limit applies
   outside it.

## Question stems and prompt (E7 §8.1)

| Use | EN | HI | HR | TE |
|---|---|---|---|---|
| Festival day (P1) | What will you do on [festival]? | [पर्व] पर आप क्या करेंगे? | [parv] par aap kya karenge? | [పండుగ] నాడు మీరు ఏం చేస్తారు? |
| Weekday (P1, no festival) | Your plan for [weekday]? | [वार] को आप क्या करेंगे? | [vaar] ko aap kya karenge? | [వారం] రోజు మీరు ఏం చేస్తారు? |
| Snan day (P1/N1) | Going for the [snan day] dip? | [स्नान पर्व] पर स्नान को जा रहे हैं? | [snan parv] par snan ko ja rahe hain? | [స్నాన దినం] స్నానానికి వెళ్తున్నారా? |
| Trip / travel news (N1) | Travelling for [event]? | [मेला/यात्रा] की यात्रा पर आप क्या करेंगे? | [mela/yatra] ki yatra par aap kya karenge? | [మేళా] యాత్రలో మీరు ఏం చేస్తారు? |
| Darshan arrangements (N1) | Planning darshan at [temple]? | [मंदिर] दर्शन की क्या योजना है? | [mandir] darshan ki kya yojna hai? | [ఆలయం] దర్శనానికి మీ ప్లాన్ ఏంటి? |
| Road / weather outlook (N1) | How will you plan around this? | इसे देखते हुए यात्रा कैसे करेंगे? | Ise dekhte hue yatra kaise karenge? | దీన్ని బట్టి యాత్ర ఎలా ప్లాన్ చేస్తారు? |
| **Prompt** (always last) | React 👇 | रिएक्ट करें 👇 | React karein 👇 | రియాక్ట్ చేయండి 👇 |

## Phrase sets per channel group (E7 §8.2; HR and TE need native check)

`[...]` fills from the glossary. Rivers for `[नदी]`: Ganga (Haridwar), Godavari (Nashik), Shipra (Ujjain). Deity
slot (E8) `[देवता]` / `[devta]` / `[deity]` / `[దేవత]`: शिव / Shiv / Shiva / శివ on Mahashivratri. The group-1
"[river] dip, [deity] puja" line is for festival days.

### The 😢 line: P1 vs N1 (E8 §8.3, all groups)

| Use | EN | HI | HR | TE |
|---|---|---|---|---|
| P1 (the act may be at home) | Can't this time | इस बार नहीं कर पाएँगे | Is baar nahin kar payenge | ఈసారి కుదరదు |
| N1 and trip posts | Can't go this time | इस बार नहीं जा पाएँगे | Is baar nahin ja payenge | ఈసారి వెళ్లలేం |

The 😢 rows in the group tables are the N1 form; P1 always uses the first row above.

### kumbh (Haridwar, Nashik, Ujjain): calm

| Role | EN | HI | HR | TE |
|---|---|---|---|---|
| 🙏 | Take a dip in the [river] | [नदी] में स्नान करेंगे | [nadi] mein snan karenge | [నది]లో స్నానం చేస్తాం |
| 🙏 | Attend the [river] aarti | [नदी] आरती में शामिल होंगे | [nadi] aarti mein shamil honge | [నది] హారతికి హాజరవుతాం |
| 🙏 | Do puja at home | घर पर पूजा करेंगे | Ghar par pooja karenge | ఇంట్లోనే పూజ చేస్తాం |
| 🙏 | Keep the fast | व्रत रखेंगे | Vrat rakhenge | ఉపవాసం ఉంటాం |
| 🙏 | Take the [river] dip, do [deity] puja | [नदी] स्नान और [देवता] पूजा करेंगे | [nadi] snan aur [devta] pooja karenge | [నది] స్నానం, [దేవత]పూజ చేస్తాం |
| 👍 | Leave early for the dip | स्नान के लिए सुबह जल्दी निकलेंगे | Snan ke liye subah jaldi niklenge | స్నానానికి ఉదయాన్నే బయలుదేరుతాం |
| 👍 | Park only at the marked lots | तय पार्किंग में ही गाड़ी खड़ी करेंगे | Tay parking mein hi gadi khadi karenge | నిర్ణయించిన పార్కింగ్‌లోనే వాహనం నిలుపుతాం |
| 👍 | Keep Rahu Kaal free of new work | राहुकाल में नया शुभ काम शुरू नहीं करेंगे | Rahukaal mein naya shubh kaam shuru nahin karenge | రాహుకాలంలో కొత్త శుభకార్యం మొదలుపెట్టం |
| 👍 | Travel by train or bus | ट्रेन या बस से जाएँगे | Train ya bus se jayenge | రైలు లేదా బస్సులో వెళ్తాం |
| ❤️ | Give daan (charity) | दान करेंगे | Daan karenge | దానం చేస్తాం |
| ❤️ | Take elders along | बुज़ुर्गों को साथ ले जाएँगे | Buzurgon ko saath le jayenge | పెద్దవాళ్లను వెంట తీసుకెళ్తాం |
| 😢 | Can't go this time | इस बार नहीं जा पाएँगे | Is baar nahin ja payenge | ఈసారి వెళ్లలేం |

The **"Travel by train or bus"** 👍 row is a PM ruling (**D65-PIL**, PS4), not yet in E7 §8.2: for station, train
and bus news (the Haridwar holding-area N1). Same neutral plural as the other rows (`जाएँगे`, no
जाऊँगा/जाऊँगी). **HR and TE need native check** (`Train ya bus se jayenge`, `రైలు లేదా బస్సులో వెళ్తాం`).

### kashi-ayodhya-prayagraj: proud, practical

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

### braj-khatu-shyam: warm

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

### mahakal-jyotirlingas: short, intense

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

### shirdi-nashik: gentle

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

Need a line that isn't here? Don't improvise it in a post: ask the editor (button MCQ to the PM) to add a row to
E7 §8.2, then add it here.
