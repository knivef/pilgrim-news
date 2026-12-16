# N1 · EN · n1-en

**SAMPLE — NOT FOR PUBLICATION**

Channel: `Kumbh 2027–28 · English` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2026-N1-1217-HOLDING-AREA/fact-sheet.yaml`

## Card
```
Har Har Gange
Haridwar station, 16 Dec: holding area ready
Room for 10,000 passengers
As of [d] [Mon] [yyyy] · Source: Uttarakhand Chief Minister's Office
Send this to anyone going for the holy dip.
[QR]
```
Count: **33 words**, 164 code points. Cap 40 / 190. ✓

## Caption, as typed (paste this)
```
🚆 *Haridwar station holding area ready, 16 Dec*
- Capacity: 10,000 passengers
- Where: Haridwar railway station, Uttarakhand
- Announced by: Uttarakhand Chief Minister's Office, 16 Dec 2026
Not announced yet: where in the station it is, when it opens, and whether it runs only on bathing days.
> As of [date] · Source: Uttarakhand Chief Minister's Office (X post, 16 Dec 2026)
Read more: https://x.com/ukcmo/status/2133104344321102316
Send this to anyone going for the holy dip.

*Travelling for the Kumbh?* React 👇
👍 Travel by train or bus
🙏 Take a dip in the Ganga
❤️ Take elders along
😢 Can't go this time
```
608 characters as typed, line breaks counted: body 478 / 480, reaction block 128 / 160, whole 608 / 640. Line 1: 43.

## Voice note
Script (posted first (D9); about 29 words):

> Har Har Gange. Kumbh twenty twenty-seven: a holding area is ready at Haridwar station, with room for ten thousand passengers. Send this to anyone going for the holy dip.

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only n1-en
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- WARN warn `licensed_photo`: needs: a licensed photo (never AI); renders without one
- 42 checks pass

## Notes
- HOLD: the @ukcmo post was read through a mirror; a person opens it on x.com, confirms 10,000 and 16 Dec, then sets read_on/as_of.
- Opening date, location in the station and snan-day-only use are not announced: printed as the 'not announced yet' line, never guessed.
- New glossary rows (native check): holding area (होल्डिंग एरिया / holding area / హోల్డింగ్ ఏరియా), Uttarakhand CMO (मुख्यमंत्री कार्यालय, उत्तराखंड / Mukhyamantri karyalay, Uttarakhand / ఉత్తరాఖండ్ ముఖ్యమంత్రి కార్యాలయం).
- Photo: needs a licensed photo of Haridwar station (I1 library); renders without one.
- E8: headline carries the date (16 Dec, the CMO's announcement: the opening date is not announced). Reaction lines only from E7 §8.2 group 1 + §8.3, plus the train/bus 👍 row added by PM ruling D65-PIL (PS4), which fits a station item better than 'leave early for the dip'; HR and TE need native check. TE 'గంగాలో' is the slot filled literally; the reader may prefer 'గంగలో'.
