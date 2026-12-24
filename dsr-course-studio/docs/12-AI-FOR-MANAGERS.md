# AI for Store Managers (Course 18): facts, screens and rules

## What we may say about AI
- AI is good at drafts, summaries, translation and ideas. It is weak at the store's own facts, today's prices and the law, and it sounds just as sure when it is wrong.
- Never name a product (no ChatGPT, Gemini, Claude, Copilot) and never show a real interface. Our tool is always "AI Assistant", a plain white page with a round teal sign. An unsafe tool is called "Free AI app".
- No promise about time saved is a fact. The minutes in the stories are invented examples.
- The AI is never the villain and never the hero. The person who checks is.

## Facts, checked on 24 December 2026
| What the lesson says | Source |
|---|---|
| The Digital Personal Data Protection Act protects customer and staff data; most duties for businesses apply from 13 May 2027 | DPDP Rules 2025, notified on 13 or 14 November 2025, 18 months later; the course outline (Taxmann) says 13 May 2027, one law firm says 14 May |
| Do not put personal or sensitive details into AI services; do not trust their output without checking | CERT-In advisory CIAD-2025-0013, March 2025 (read in press reports, not in the original) |
| Hours and weekly off: "match them with your company's rules" | on purpose without numbers: the Delhi Shops and Establishments (Amendment) Act 2026 (notified 11 March 2026) changed the limits |

**To check again in an older lesson:** Supervisor 4 (`fair-roster`) says 8 hours a day and 48 hours a week. The Delhi amendment of 2026 speaks of up to 10 hours a day including lunch and 60 hours a week in total, for places with 20 or more staff. An HR or labour law person should confirm the wording for Delhi stores.

## The privacy habit runs through all seven lessons
1. No customer name goes into the AI. The name is added by hand when the message is sent (Lesson 4).
2. Staff are Staff 1, Staff 2, or initials that are all different: S1 and S2 (Lessons 3 and 5).
3. Only totals from a report (Lesson 6).

## Screens
The laptop is photographed once with a blank screen (`common/lapd` by day, `common/lapn` by night). `addscr.py` lays 1200 x 750 pages onto it, `autopages.py <slug>` brings every page that the edit asks for. In the edit: `LP(cue, zoom, origin, ('page', on, off), ...)`.

## New sets (in `kit/sets.py`, from `# ---- the manager's office` on)
`office(night)`, `desk18()`, `shoestore()`, `shoewall()`, `sneaker()`, `shutter()`, `radio()`; the street at night (`night1` in `aib1.py`), the door with the note (`doo6` in `aib6.py`), the stock room with the small window (`back7` in `aib7.py`).

## New people
- **Ramesh ji** (`ramesh` in `aib7.py`): 22 years in the store, grey hair, white moustache, black polo; retired at the end of the last lesson. Voice Grandpa Danish `iBRcUZbbi4hxPMzDCm71`.
- **Suraj** (`suraj` in `aib5.py`): young colleague, short hair, black polo. Voice Ketan M `ejEbxInt9RlLEamjv6DW`.
- **Tara** (`tara` in `aib6.py`): Vikram's daughter, seven, ponytail, coral T-shirt, size .64. Voice Mini `nUX4UWK0Tf1qh5zvFZWR`.
- **Sharma ji's wife** (`sharmaain` in `aib4.py`): bun, glasses, wine-red kurti; has not spoken yet.
- **The AI**: voice Girish `puSx6jKmsrGQMNOlBw1X`, never a face.

## Traps we fell into
- A phone in a close-up needs `sharp=True` (and `s.spp = 16`), or its message looks washed out.
- People leave their shadow in the background picture. In a shot without them, use a set-up in which they stand away from the wall, or show them.
- A teaching page may not contradict the story: the page with the last three Sundays has to explain why Suraj is off this Sunday.
- The laptop fills the picture only with the zoom built into `LP`; without it the text is too small for a phone.
