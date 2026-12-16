# Pilgrim news: sources and bulletin examples

Reference pack for the pilgrim WhatsApp channels: who to watch for news about each pilgrim site,
and worked examples of the posts (bulletins) in four editions. Every file is plain Markdown, CSV
or Excel, so you can paste or attach it in an LLM chat. Snapshot: 14 Dec 2026, updated 16 Dec 2026.

## Start here (for an LLM chat)
- **Need sources for a site?** Attach `sources/md/<channel>.md` (readable tables), or
  `sources/pilgrim-sources-master.csv` for all 422 sources at once.
- **Writing a post?** Attach `bulletins/examples.md` (12 finished samples) and
  `bulletins/formats-guide-four-languages.md` (the rules: names, greetings, share lines,
  transliteration, word budgets).
- **Writing a daily Panchang or news post?** Attach `bulletins/formats-v2-panchang-news-reactions.md`.
- **Fixing a mistake?** Attach `bulletins/correction-cards-guide.md`.
- **Checking a link?** `sources/do-not-use.md` lists fake and look-alike sites. Never link them.

## How to generate content

Three Claude Code skills turn the guides in this repo into posts. AI drafts only: a person reads every
date at its tier-1 source, the operator approves EN/HI, a native reader approves HR/TE, and a person publishes by hand.

| Step | Skill | In | Out |
|---|---|---|---|
| 1 | `pilgrim-research` ([skills/pilgrim-research/](skills/pilgrim-research/SKILL.md)) | a channel and a date | `day.yaml` + one **fact sheet** per post (tier-1 source URL, date, as-of) |
| 2 | `pilgrim-compose` ([skills/pilgrim-compose/](skills/pilgrim-compose/SKILL.md)) | a fact sheet | a **post bundle**: card text, caption, voice script, reaction block, channel mark, Prismcast render command, in EN, HI, HR, TE |
| 3 | `pilgrim-check` ([skills/pilgrim-check/](skills/pilgrim-check/SKILL.md)) | the post bundle | READY / HOLD / FAIL per edition, native-reader checklists, the **paste-and-post sheet** |

### Install (Claude Code plugin)

From GitHub (private repo; your GitHub login needs read access):

    /plugin marketplace add knivef/pilgrim-news
    /plugin install pilgrim-news@pilgrim-news

On Claude Code 2.1.275 or later, one step: `/plugin install pilgrim-news --marketplace knivef/pilgrim-news`.
To work on the skills themselves, clone the repo and load it with `claude --plugin-dir /path/to/pilgrim-news`.
Install the one Python dependency first: `pip install -r requirements.txt` (pyswisseph; without it
pilgrim-research leaves tithi and nakshatra as placeholders). Everything else is Python 3.9+ standard library.
If beatpack is installed, the skills use its scripts where they fit.

### Run: research → compose → check

Open Claude Code in your working folder and ask in plain words; each skill asks its questions as buttons.

1. **Research:** "Research tomorrow's Kumbh posts for Haridwar". pilgrim-research builds the Panchang data
   and the day's fact sheets, e.g. `python3 skills/pilgrim-research/scripts/panchang_day.py --group kumbh
   --date 2027-03-06 --out work/`, then `fact_sheet_lint.py work/kumbh/2027-03-06` (0 errors). Open every
   tier-1 URL it lists, confirm the date, and set `read_on`, `as_of` and `check.status: checked`.
2. **Compose:** "Write the Haridwar Panchang from this fact sheet". pilgrim-compose drafts `bundle.json` and
   builds it: `python3 skills/pilgrim-compose/scripts/compose_bundle.py build --bundle bundle.json --out out/`,
   then `sh out/render.sh` renders the cards with Prismcast's `whatsapp-pilgrim` style.
3. **Check:** "Check this post". pilgrim-check runs
   `python3 skills/pilgrim-check/scripts/check_post.py out/` and writes `out/check/`: `report.md`,
   `native-reader-hindi.md`, `native-reader-telugu.md` and `paste-and-post.md`. Fix every FAIL; send the
   reader checklists; post only editions marked READY, in the order the paste sheet gives.

Example run on the repo's own samples (no network needed):

    python3 skills/pilgrim-check/scripts/examples_to_bundles.py
    python3 skills/pilgrim-check/scripts/check_post.py skills/pilgrim-check/examples/samples/kumbh-p1
    # KUMBH-2027-P1-0306 (P1, sample): EN HOLD, HI HOLD, HR HOLD, TE HOLD
    #   -> skills/pilgrim-check/examples/samples/kumbh-p1/check/  (report, reader checklists, paste sheet)

HOLD here is expected: the samples are SAMPLE, their fact sheets are unchecked, EN/HI await the operator and HR/TE their reader. A FAIL would name the broken rule and the guide section.

## The five channels
| # | Channel | Sites |
|---|---|---|
| 1 | Kumbh 2027–28 | Haridwar, Nashik, Ujjain |
| 2 | Kashi–Ayodhya–Prayagraj | Varanasi, Ayodhya, Prayagraj (incl. Magh Mela) |
| 3 | Braj and Khatu Shyam | Mathura, Vrindavan, Govardhan, Barsana, Khatu Shyam |
| 4 | Mahakal and the Jyotirlingas | Ujjain, Omkareshwar, Somnath |
| 5 | Shirdi–Nashik circuit | Shirdi, Nashik, Trimbakeshwar, Shani Shingnapur |

Each channel runs in four editions, each its own WhatsApp channel: English, Hindi (Devanagari),
Hindi (Roman script: the same Hindi in Latin letters, not Hinglish) and Telugu.

## Files
| Path | What |
|---|---|
| `sources/pilgrim-sources-master.xlsx` | Master sheet: every source once, a tab per channel, Shared, teammate comparison, merged duplicates |
| `sources/pilgrim-sources-master.csv` | The master tab as CSV (422 rows) |
| `sources/by-channel/*.csv` | One CSV per channel + `shared.csv` |
| `sources/md/*.md` | The same per-channel lists as Markdown tables, grouped by tier |
| `sources/pilgrim-feeds.opml` | The 273 working RSS/Atom and Google News feeds, for any feed reader |
| `sources/do-not-use.md` | Scam, look-alike and unofficial domains, by region |
| `sources/README.md` | What the labels mean (tier, category, access, status) |
| `bulletins/examples.md` / `.csv` / `.xlsx` | 12 sample posts: alert card (F1), numbered checklist (F3), correction (FC) × 4 editions: card text, caption, voice note |
| `bulletins/cards/*.png` | The 12 rendered 1080 px cards (watermarked SAMPLE) |
| `bulletins/card-data/*.json` | The text behind each card image |
| `bulletins/formats-guide-four-languages.md` | The format rules for all four editions and 20 channels |
| `bulletins/correction-cards-guide.md` | How to post a correction, in all four editions |
| `bulletins/formats-v2-panchang-news-reactions.md` | NEW (16 Dec): formats v2 for WhatsApp Channels: P1 Daily Panchang, N1 Informative news, the action-based reaction block (🙏 👍 ❤️ 😢), changes to alert/checklist/correction, samples in all 4 editions, phrase sets per channel |
| `bulletins/rulings-E6-sample-fixes.md` | Four rulings that settled where the samples disagreed (16 Dec): no "today" in corrections, place-first checklist headline |
| `panchang/R6-temple-panchang.md` / `.csv` | Which temples publish a panchang or festival list (16 Dec). Daily Panchang posts use a hybrid: temple list for the vrat/festival line, times computed per city |
| `images/pilgrim-image-references.xlsx` / `.csv` / `.md` | 145 photo references for the 16 sites (links, credits, licence route). Links only: no image files in this repo |
| `bulletins/background-E3-format-proposal.md` | The original English/Hindi format proposal (background; superseded where the guides differ) |

## Rules that come with these files
- **Tiers:** 1 Official is the truth; 2 Regional press is fast; 3 Signal is an early warning only.
  A date or time is posted only when a tier-1 source confirms it.
- **A person checks every date and presses publish.** AI drafts only.
- **Telugu and Roman Hindi** samples are AI drafts and need a native reader before anything posts.
- **Samples are not for publication.** Dates in square brackets are placeholders. The correction
  sample's error is invented.
- **Photo:** the F1 cards use a CC BY-SA 4.0 photo (credited on the card), for samples only.
- **Sources age.** Rows marked `unverified`, `url to confirm` or `stale` need a check before use.
  Government sites often block servers outside India.
