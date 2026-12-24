# The people

One cast for all courses. Learners meet the same people again, so keep their looks, voices and history. `LOOK` in `videos/scripts/three-d/kit/people.py` holds every
detail of the bodies; never change a face or hair.

## The team
| Name (key) | Who | Voice (ElevenLabs id) | Looks | Has lived through |
|---|---|---|---|---|
| **Neha** (`neha`; as supervisor `nehasup`) | Warm, careful, honest; becomes a supervisor | Pooja `Kst5kC1XP2R4S1YqEtCL` | ponytail, blue polo, gold bangle | found the sticker on the QR; nearly passed on a fake note, then stopped one politely; promoted in "First-Time Supervisor" |
| **Rohit** (`rohit`) | Fast, proud, generous; learns by losing | Niraj `e7ZLhtmSbbkWc2nP51X6` | glasses, short hair, black polo, watch | put the new milk in front and spoiled a birthday kheer; wanted to change a date sticker and was stopped; double-scanned Sharma ji's oil; gave a friend a discount and lost Meera's trust, then won it back with a 50 paise coin |
| **Priya** (`priya`) | Cheerful, quick, everybody's friend | Tarini `FFmp1h1BMl0iVHA0JxrI` | curly hair, light-blue polo, two bangles | taught Rohit the billing order; built a beautiful fridge wall that shut off the cold air; threw away the packet with the batch number, and her own mother had the same milk; took a lamp back without writing the reason; Neha's best friend, joined on the same day |
| **Ritu** (`ritu`) | Polite, anxious to please | Shivani `u85ZUJcrmMUUrog2JcvZ` | bun, black polo, watch | sold 30 empty boxes at the price of cashews, noticed it at home and said so herself; trusted a screenshot; doubted an honest customer; paid closing differences from her salary |
| **Nikhil** (staff `nikhilstaff`) | Young, kind, straightforward | Dishant `sd5bV3QomAJtiGe812sZ` | side parting, glasses, black polo, watch | logged 11 degrees when three hands said cold; nearly hit a child with a tower of cartons and wrote four rules; entered Sharma ji's PIN and was doubted for two days |
| **Harpreet** (`harpreet`) | Senior supervisor; gentle, asks one question; once passed on a fake note that reached his own mother | Jiten `jY0hmAM0C7rB85PzKWFO` | maroon turban, beard, navy jacket, kada | approves refunds, notices what is too perfect |
| **Vikram** (`vikram`) | Supervisor; calm, exact | Taksh `qDuRKMlYmrm8trt5QyBn` | moustache, dark polo | taught "bharosa sirf apni screen par"; asked where the lamp was |

## The customers
| Name (key) | Who | Voice |
|---|---|---|
| **Sharma ji** (`sharmaji`) | older man, dignified, never complains | Sanjay `PboFIQ6kckfADmG3UQYF` |
| **Meera** (`meera`) | regular for three years, notices everything | Gauri `eBGZ6ogyEfEpTLS0qE9E` |
| **Sneha** (`sneha`) | direct, has been doubted once and remembers | Kanika `xccfcojYYGnqTTxwZEDU` |
| **Kavita** (`kavita`) | mother of a schoolgirl | Kavita `EPxOXSi3HI8SSCmHimu3` |
| **Arjun** (`arjun`) | Rohit's old friend | Yash M `hC0z6DOwpu8grDLQlXgI` |
| **Anjali** (`anjali`) | in queues; the new customer of DSR Shoes who read the review | Monika `f1abxvIEijusskcPWE5x` |
| **Nikhil** as a customer (`nikhil`) | in queues | Dishant |
| **Simran** (`simran` in `sup9.py`) | new in the team, quiet, full of ideas; long braid, black polo | Riya `ZI6I4a3UGgs1DXxqWjBV` |
| **Rohit's father** (`papa`), **the doctor** (`doctor`), both in `sup8.py` | have not spoken yet; the father was in hospital in Supervisor 6 and is getting better in Supervisor 8 | |
| **Area manager** | only a voice on the phone, with `radio=True` | Kavita `EPxOXSi3HI8SSCmHimu3` |
| **Ritu at home** (`rituhome` in `grc5.py`) | the same Ritu in a mustard kurti, bun, no badge; for scenes with her mother or as a customer | her own voice: `**{'as':'ritu'}` |
| **A small boy** (`kid` in `grc7.py`) | in a yellow T-shirt, size .66, stands at the corner; never in danger longer than one second, never hurt | |
| **Ramesh ji** (`ramesh`), **Suraj** (`suraj`), **Tara** (`tara`), **Sharma ji's wife** (`sharmaain`) | first seen in AI for Store Managers; looks and voices in `12-AI-FOR-MANAGERS.md`; Mrs. Sharma speaks with Dulari `wSMP2ehaozb5I36yi8vg` | |
| **Maa** (`maa`; Harpreet's mother `harmaa` in `cash_notes.py`) | | Usha `0ZjDCKQAZkSKq2ixUh7h` |

**Narrator:** Viraj `FmBhnvP58BK0vz65OOj7`, always. **Sound box:** Riya `ZI6I4a3UGgs1DXxqWjBV` with `radio=True`. **A stranger who cheats:** Srikant `WeK8ylKjTV2trMlayizC`,
only ever a hand or a back, never one of the cast.

## Bodies
- **Men have one flat, broad chest and straight sides (owner rule, December 2026).** It is built into `torso()` in `kit/people.py`. Never use an older copy of that file, and look at men in light clothes and side light before a render.
- **Women's necks are natural (owner rule, December 2026: "it looks like tumor").** The neck runs flat into the collar bones, with a neat border round the neckline of a kurti (`neckline()` in `kit/people.py`). Never fill a neckline with a round ball of skin. This matters most for the customers Meera, Kavita and Maa.
- People with a phone: arm pose `P` in `nehaph` (`kit/sup2.py`), the phone at the ear on the same side as the hand.

## Casting
- Give the mistake to somebody whose nature explains it, and spread the mistakes: everyone has had one, nobody is "the bad one".
- A person who failed in one lesson is wiser in the next.
- Neha as a supervisor wears the badge with the lime "Supervisor" band (`nehasup`). In courses about other jobs she wears the old badge.
- Someone's hand must be theirs: watch for Rohit, Ritu, Nikhil; bangles for Neha, Priya, Kavita, Meera.
