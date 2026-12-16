# FC · EN · fc-en

**SAMPLE — NOT FOR PUBLICATION**

Channel: `Kumbh 2027–28 · English` (channel mark, top label, not counted) · group `kumbh`
Fact sheet: `input/KUMBH-2027-AMRIT-01-FIX.yaml`

## Card
```
Correction
Haridwar: third Amrit Snan is 14 Apr, not 14 Mar
14 Apr 2027
As of 1 Mar, 6:40 am IST · Source: mela administration, as reported by PTI
If you forwarded the earlier post, please forward this too.
[QR]
```
Count: **38 words**, 167 code points. Cap 40 / 190. ✓

## Caption, as typed (paste this)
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
479 characters as typed, line breaks counted: body 479 / 480, whole 479 / 480. Line 1: 39.

## Voice note
Script (posted after the card (corrections: card first, D19); about 38 words):

> Har Har Gange. A correction: at Haridwar, the third Amrit Snan is on the fourteenth of April, not the fourteenth of March. The fourteenth of April, twenty twenty-seven. If you forwarded the earlier post, please forward this too.

## Render
```bash
cd out && python3 "${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}/styles/whatsapp-pilgrim/make_samples.py" --content cards/content.json --out cards --only fc-en
```

## Self-check (pilgrim-compose; pilgrim-check is the gate)

- all checks pass
- 35 checks pass

## Notes
- Text: bulletins/examples.csv#fc-en + card-data/fc-en.json (E4/E5 with E6 fixes), unchanged unless a note says so.
- SAMPLE only (D52-BP hold): the 14 Mar error is invented for the sample. Operator order: post the correction card + caption, then the voice note, then delete the wrong card and its voice note; log it in corrections.jsonl. No reaction block, no 🙏, no poll that day.
