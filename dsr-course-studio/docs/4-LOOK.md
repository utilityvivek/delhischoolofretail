# How it looks

Warm, clean, premium 3D, like a good animated film set in an Indian mall store. The people are soft sculptures of the owner's original drawings.

- **Light:** warm key from the front left, soft fill, a gentle glow on the wall. After hours: dimmer and slightly cool (`evening` in `close_tally.py`). A memory or a different place gets its own light (the pale medicine shop, the blue night in `study`).
- **Sets we have:** counter with shelves and the DSR poster (`behind`, `counter`), the sales floor (`storefloor`), two counters with a queue (`same_order.py`), the staff **break room with lockers** (`breakroom`), a home at night (`kavn` in `returns_fight.py`), a child's study table, a medicine shop (`pharm` in `cash_notes.py`), a restaurant table (`rest` in `mrp_round.py`), an **electronics store** and a **home and kitchen store** (`GOODS = 'electronics'` or `'home'`), a kitchen (`kitchen` in `swp4.py`), a small flat at night with a child's drawing (`flat` in `swp5.py`), a hospital desk at 3 in the morning (`hosp` in `swp5.py`). A **jewellery store** (`GOODS = 'jewellery'`: plum wall, brass shelves, busts, bangles, ring boxes, mirrors), a coffee counter (`cafe`, `cafecounter` in `swp7.py`) and a hospital garden with a bench in the early morning (`garden`, `bench` in `swp7.py`). Build a new place when the story needs one and add it to `kit/sets.py`.
- **Props we have (`kit/sets.py`):** billing screen `pos`, sound box, QR stand, card machine `edc`, tablet, phone, printer, scanner, notes, coins, cash drawer `tray`, order card, packs, bottles, folded clothes, paper bag, desk lamp, kettle, cup, lockers, pen.

## Colour
Paper `#F6F6F2`, ink `#17191E`, lime `#B9EA2B` (highlight on paper `#CDF85A`), red `#D9452F` for what is wrong, green `#2E9B57` for "approved".
**Lime only shows where to look.** One lime thing at a time. A lime ring is always a full ring, in front of the thing: half hidden behind it, it looks like a mistake. Type: Bricolage Grotesque, very bold numbers.

## Camera
- About 60% of the time we see the job as the employee sees it: hands, screens, papers. The rest is faces.
- A cut every 2 to 5 seconds. Under 1 second is a flash, over 8 seconds is slow. Every shot moves a little (zoom 1.00 to 1.05).
- Establish the place, then the face, then the object that matters. Hold the face after the hardest line.
- One set-up can come back several times with other moods, screens or zooms. 12 to 15 new set-ups are enough for a lesson.
- Never turn a whole screen into text. Three facts on a paper is the most.

## Words on screen
`chip` (top right, 2 to 5 words) and `term` (a big word with one short line). Only for a number, a rule name, a time jump ("2 din baad") or a hard word.
They must not cover the thing being shown. In our mixed language, in Latin letters.
A page on a phone in a hand is a small lamp: thin letters wash out and blur. Camera close (lens about 104), the focus point exactly on the glass (not on the hand behind it), heavy dark letters, the page a little darker (`filter:brightness(.74)`), and the thumb beside the text, never on it. Example: `explain-every-line/phx`.

## Small things that make it look wrong
- An empty table that waits for its first card longer than half a second: show people or the thing itself until the word comes, then cut to the cards.
- A name badge that differs from the others: everybody in the store wears lime band, our logo, name (`idb()` in `tex-fashion-1-7.mjs`).
- An arm that ends in a straight cut: a hand never moves away from the edge it comes from.
- An amount on a screen in the background that belongs to another scene.
- A finger, a number or a label on Gandhi ji's face on a note.
- Text hidden under the logo (top left) or the © line (bottom centre).
- Several people side by side: every person is photographed alone. Where an elbow pushes into a neighbour's sleeve, a pure black patch stays. Leave a hand's width between them (about 1.75 between two standing people); `tools/gather.sh` finds what is left and closes it (`tools/holes.py`).
- A person who stands in the set but is forgotten in the edit: an empty place in the shop. `gather.sh` names them.
- Signs that hang from the ceiling: not in the top left corner (our logo), matt, below 9 percent of the picture.
- Hair, a head or a braid that grows through a neighbour: look at every group at full size (`work/crop.py` style: only the region between two people).
- Another shop's bag, a doll or a flag in our lime: lime belongs to us and to what the viewer should look at.
- A lamp, cup or note that jumps in brightness when it is put down. See the workflow, step 5.
