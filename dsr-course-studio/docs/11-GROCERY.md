# Grocery: Fresh, Full and In Date (Course 8): facts, sets and rules

## Law and store rule are two different things. Say which one it is.
| What the lesson says | What it is | Where it stands |
|---|---|---|
| After the "use by" or expiry date the product may not be sold | **law** | FSSAI labelling and display compendium, version of 4 December 2026 |
| "Best before" is about quality; food can still be safe after it | law (definition) | same |
| Packing date, use by or expiry, and batch number are on every packet; best before is extra | law | same |
| Dates are read day, month, year | law (DD/MM/YY for a life up to 3 months) | same |
| **FEFO on the shelf** | **store rule, not law for a retailer.** Clause 5.2.5 of the FSSAI licensing compendium (4 December 2026) says that FIFO/FEFO does not apply to retailers. Never say "law" here | FSSAI licensing compendium |
| Chilled food 5 °C or below, frozen food -18 °C or below | FSSAI hygiene requirements | same, and the FoSTaC manual for retail |
| Raw meat below ready-to-eat food, doors closed, no overloading of the fridge | FoSTaC manual | same |
| Ill staff do not work with food, cuts are covered, hands are washed with soap before work and after the toilet | FSSAI hygiene requirements | same |
| At least 20 seconds of washing | CDC advice | cdc.gov/clean-hands |
| Scales are verified and stamped by the Legal Metrology department | law | Delhi Weights and Measures, FAQ |
| Changing a date or a label is against the law | law | FSSAI |
| Returned and rejected goods are marked and kept apart | FSSAI hygiene requirements | same |
| Ethylene from bananas and apples spoils leafy vegetables sooner | horticulture advice | Western Australia Department of Agriculture |
| The ten minutes when a fridge fails, the sticker for short dates, the top 20, the back-up zone, the call to the customers | store practice | the course outline; every store follows its own procedure |

Checked on 23 and 24 December 2026. Rules change: look again before a new version.
All shops, amounts, batch numbers and packets are invented. The brand on the packs is always our own "DSR Fresh".

## Words
- "Ethylene banaate hain", never "gas chhodte hain" (double meaning).
- "Shelf se hataiye", "scale par rakhiye", "tare button press kijiye": complete sentences.
- "Pet kharaab hai" is allowed when a colleague says why she is ill. No details.
- Nobody is laughed at: Rohit, Priya, Nikhil and Ritu each make a mistake out of good will or hurry, find it themselves and put it right.

## Sets (in `videos/scripts/three-d/kit/sets.py`, from `# ---- the supermarket` on)
| Call | What it is |
|---|---|
| `aisle()` | grocery shelves with atta, rice, dal, salt, sugar, tea, biscuits; the poster stands between them |
| `dairywall(temp='t_4')` | open milk fridge with a temperature display (`t_4`, `t_11`, `t_18`); returns the display |
| `produce(kinds=...)` | three steps of wooden crates; `crate(x, y, z, 'tomato')` places one |
| `gondola(x0, x1, y, rows)` | one white shelf; rows are product names, several with commas |
| `gput('milk', (x, y, z), size)` | one packet: milk, curd, paneer, atta, salt, sugar, tea, rice, dal, bisc, bread, juice |
| `scale5`, `pbox`, `cashews`, `jars`, `loose5` | weighing counter (in `grc5.py`) |
| `cart7` | a customer's trolley (in `grc7.py`) |
| `desk8` | customer service desk at night (in `grc8.py`) |
Things are built once and then copied (`bake`, `gi`), so even a full wall of packs renders quickly.

## Traps we fell into
- **A product that is missing in the story must be missing on every shelf in the picture.** `aisle(no='salt')` leaves it out.
- A thing that was thrown away may not stand on the counter in the next shot: give the shot a state without it (`nomilk` in `des8`).
- When the voice says "door band rakhiye", the fridge needs doors (`doors2` in `grc2.py`).
- Signs that a head covers, and chips over the poster: move the sign, or show the fact on a page.
- A reading that matters (0.460 kg) needs its own close-up, away from the copyright line.
- Never cut a rendered picture and glue it with stream copy: frame times go wrong. Render the whole picture again, or re-encode at 30 fps and check that all frames are evenly spaced.
