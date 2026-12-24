# How it looks

Warm, clean, premium 3D, like a good animated film set in an Indian mall store. The people are soft sculptures of the owner's original drawings.

- **Light:** warm key from the front left, soft fill, a gentle glow on the wall. After hours: dimmer and slightly cool (`evening` in `close_tally.py`). A memory or a different place gets its own light (the pale medicine shop, the blue night in `study`).
- **Sets we have:** counter with shelves and the DSR poster (`behind`, `counter`), the sales floor (`storefloor`), two counters with a queue (`same_order.py`), the staff **break room with lockers** (`breakroom`), a home at night (`kavn` in `returns_fight.py`), a child's study table, a medicine shop (`pharm` in `cash_notes.py`), a restaurant table (`rest` in `mrp_round.py`). New in `kit/sets.py`: the **shop front from the mall** (`shopfront`, with a glass door that opens and a two-sided sign), the **door from inside** (`indoor`), the **stock room** (`stockroom`), a trial room and chair (`trialr` in `sup2.py`). Rain: `shopfront(rain=True)`, `indoor(rain=True)` and the moving `dict(k='rain', box=[left, top, right, bottom])` in the edit. Umbrellas open and closed: `umbrella()`. A camera can walk: `walk` in `sup2.py` (60 pictures at 1280). Build a new place when the story needs one and add it to `kit/sets.py`.
- **Electronics store:** `electro()` for the wall (TVs, laptops, headphones, speakers, phones), `demotable()` for the counter, single pieces `tv, laptop, headphones, speaker, phonestand, boxed`. Pictures on the screens: `kit/tex-electro.mjs` (run it once).
- **At home:** `homeroom()` (day or `night=True`), steel plates `thali()`. **Night ride:** `cabcar()`. Headphones on a head: `headset()` in `sup5.py`.
- **Fashion store:** `fashion()` with rails and folded stacks, the trial room mirror with lights (`mirr6` in `sup6.py`), the store's telephone `landline()`. A person who threatens is only ever seen from the back (`man7` in `sup7.py`).
- **Hospital room, store board, bus stop at night:** `ward()` and `monitor()` and `bord8` in `sup8.py`, `stop9` in `sup9.py` (the staff cab is a state of it).
- **No half bodies:** where a frame ends below the hips, use `person(..., full=True)`, or start the shot at zoom 1.11 with the origin at 14% height.
- **A thing in the hand on the viewer's left:** mirror the pose first (`np.array(q) * (-1, 1, 1)`, side -1), see `phon6` in `sup6.py`; otherwise it floats beside the hand.
- **Signs in a set** (bus stop, stock room) never sit under the logo at the top left or under a chip at the top right. A label chip never covers the DSR poster.
- **Props we have (`kit/sets.py`):** billing screen `pos`, sound box, QR stand, card machine `edc`, tablet, phone, printer, scanner, notes, coins, cash drawer `tray`, order card, packs, bottles, folded clothes, paper bag, desk lamp, kettle, cup, lockers, pen.

## Which store? (owner rule: the background fits the topic)
Decide it before the first shot, write it in the first line of the shot file, and keep it for the whole lesson: wall, shelves, tables, products in the hands, sounds.

| The lesson talks about | The store around it | What must be visible |
|---|---|---|
| phones, headphones, TV, laptop, charger | electronics store (`electro()` in `kit/sets.py`) | TV wall, laptops, headphones, speakers, cool light |
| kurta, shirt, jeans, trial room | fashion store (`fashion()`, `trialr`, mirror in `mirr6`) | rails, folded stacks, trial room, mirror |
| oil, dal, tea, soap, biscuits | supermarket | long shelves with packs and bottles, baskets |
| cream, lipstick, perfume | beauty store | small bottles, lit shelves, mirror |
| shoes, socks | footwear store | shoe wall, stool, boxes |
| lamp, cup, bedsheet, umbrella | home or department store (`behind`, `storefloor`) | mixed shelves |
| roster, huddle, talk with staff | break room, stock room, or the store of the story | lockers, notice board, racks |
| grocery, dates, filling | supermarket: `aisle`, `gondola` | packs of our own brand DSR Fresh, price tags |
| milk, temperature | `dairywall` | fridge with display and load line |
| fruit and vegetables | `produce` | wooden crates, handwritten record |
| weighing | dry fruit counter `loose5` | jars, scale with verification stamp |
| reports, rosters, AI | manager's office `office`, by day and by night | laptop, files, cup |
| shoes | `shoestore` | pairs of shoes, boxes |
| returns, complaints | `wall_('h_ret')`, `wall_('h_desk')` in `dcb4.py`, `dcb1.py` | the sign Returns or Customer Service, the product on the counter |

The framed DSR poster hangs in all of them. If a store in this table has no set yet, build it once, add it to `kit/sets.py` with its own name, and write it here.

The poster stands free: no shelf board may cross it, no head may hide it in the establishing shot.

## Colour
Paper `#F6F6F2`, ink `#17191E`, lime `#B9EA2B` (highlight on paper `#CDF85A`), red `#D9452F` for what is wrong, green `#2E9B57` for "approved".
**Lime only shows where to look.** One lime thing at a time. Type: Bricolage Grotesque, very bold numbers.

## Camera
- About 60% of the time we see the job as the employee sees it: hands, screens, papers. The rest is faces.
- A cut every 2 to 5 seconds. Under 1 second is a flash, over 8 seconds is slow. Every shot moves a little (zoom 1.00 to 1.05).
- Establish the place, then the face, then the object that matters. Hold the face after the hardest line.
- One set-up can come back several times with other moods, screens or zooms. 12 to 15 new set-ups are enough for a lesson.
- Never turn a whole screen into text. Three facts on a paper is the most.

## Words on screen
`chip` (top right, 2 to 5 words) and `term` (a big word with one short line). Only for a number, a rule name, a time jump ("2 din baad") or a hard word.
They must not cover the thing being shown. In our mixed language, in Latin letters.

## Small things that make it look wrong
- An arm that ends in a straight cut: a hand never moves away from the edge it comes from.
- An amount on a screen in the background that belongs to another scene.
- A finger, a number or a label on Gandhi ji's face on a note.
- Text hidden under the logo (top left) or the © line (bottom centre).
- A lamp, cup or note that jumps in brightness when it is put down. See the workflow, step 5.
