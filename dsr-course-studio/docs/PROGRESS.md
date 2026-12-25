# Where the work stands (read this first after a restart)

Order of 23 Dec 2026, evening: the owner sleeps and wants everything ready in the morning, one lesson after the other, no questions in between.

1. "Selling Without Pressure": all 12 lessons are finished; zip `videos/out/Selling-Without-Pressure-all-12-lessons.zip` (lesson 1 in it is the `-corrected` file). Handed over **when the owner asks for it**.
2. "Electronics: Explain It Simply" (8 lessons, the owner's PDF `09-electronics-explain-it-simply.pdf`), then a second zip `videos/out/Electronics-Explain-It-Simply-all-8-lessons.zip`.

3. "Fashion: Fitting Room to Billing" (7 lessons, the owner's PDF `07-fashion-fitting-room-to-billing.pdf`, ordered 24 Dec), then a third zip `videos/out/Fashion-Fitting-Room-to-Billing-all-7-lessons.zip`.

4. "Jewellery: Sell With Trust" (8 lessons, the owner's PDF `10-jewellery-sell-with-trust.pdf`, sent 24 Dec), then a fourth zip `videos/out/Jewellery-Sell-With-Trust-all-8-lessons.zip`.

5. "Beauty: Match, Don't Push" (7 lessons, the owner's PDF `11-beauty-match-dont-push.pdf`, sent 24 Dec), then a fifth zip `videos/out/Beauty-Match-Dont-Push-all-7-lessons.zip`.

6. 25 Dec 2026: the owner answered "Go ahead" after the message about the beauty course. No new PDF came with it, and none is in the repository or in the owner's Drive. **Next step: the PDF of the next course.**

**The 18 courses of the owner's guide on 25 Dec 2026.** Made on this branch: 4 Selling, 7 Fashion, 9 Electronics, 10 Jewellery, 11 Beauty. Made on `claude/stoic-planck-1pxzpb` (its commits say so): 1 Billing, 2 First-Time Supervisor, 3 First Week (2D), 6 Respect at Work, 8 Grocery, 12 Difficult Customers, 18 AI for Store Managers. Not begun on either branch: **5 Stop Stock Loss, 13 Festive Season Ready, 14 Be a Great Buddy, 15 WhatsApp and Online Orders, 16 Displays That Sell, 17 Read Your Store's Numbers.** Packs still incomplete: new joiner (14), grocery store (5), supervisor (5 and 17).

| Lesson | Files | State |
|---|---|---|
| ELX 1 to 8 | `lessons/eis1.py` ... `eis8.py`, `kit/eis1.py` ... `eis8.py`, `scores/<slug>.py` | **finished**, checked, in the zip (24 Dec, 03:25 UTC) |
| FAS 1 to 7 | `lessons/fas1.py` ... `fas7.py`, `kit/fas1.py` ... `fas7.py`, `kit/faskit.py`, `kit/tex-fashion-1-7.mjs`, `scores/<slug>.py` | **finished**, checked, in the zip (24 Dec, 09:55 UTC, 276 MB) |
| JEW 1 to 8 | `lessons/jew1.py` ... `jew8.py`, `kit/jew1.py` ... `jew8.py`, `kit/jewkit.py`, `kit/tex-jewellery-1-8.mjs`, `scores/<slug>.py` | **finished**, checked, in the zip (24 Dec, 14:12 UTC, 307 MB) |
| BEA 1 to 7 | `lessons/bea1.py` ... `bea7.py`, `kit/bea1.py` ... `bea7.py`, `kit/beakit.py`, `kit/tex-beauty-1-7.mjs`, `scores/<slug>.py` | **finished**, checked, in the zip (24 Dec, 20:24 UTC, 268 MB) |

Videos are not in Git. If the machine was replaced: `CRF=16 bash tools/render.sh <slug>` for each lesson (5 to 6 minutes), copy to the final names, zip again.
Selling, Lesson 3 (`add-ons-that-help`): Kavita and Pihu photographed again with the natural neck (the owner's correction came after that lesson was sent); done and in the zip (24 Dec, 03:45 UTC). Its store still has clothes and bottles behind the camera, because the rule about the background came later: change it only if the owner wants it.
The two picture helpers are finished and stopped.

Render numbers used for the fashion course (size 35 to 45 MB): lesson 1 `CRF=19.5` (woven cloth is heavy), 4 `CRF=15`, 5 `CRF=17`, all others `CRF=16`.
Render numbers used for the jewellery course (36 to 42 MB each): lessons 1 and 2 `CRF=18`, 3, 5, 7 and 8 `CRF=17`, 4 and 6 `CRF=16`. Rendered with nothing else running, one lesson takes about 4 minutes and its checks one more (`CONC=4`); several lessons in a row: write them into `work/q2.txt` and start `tools/queue.sh`.

## To confirm with the owner: beauty course
- The owner said "Go ahead" to these points on 25 Dec 2026. Still open from the owner's guide (page 3, "Should"): a senior beauty adviser looks at the course, and a dermatologist at Lessons 4, 6 and 7.
- Lesson 5: "use before" ends on the first day of the month, "expiry" on the last day (Gazette G.S.R. 513(E), 29 July 2025, Cosmetics Rules). The dates in the film are invented.
- Lesson 6: the three honest lines about pimples and creams (a doctor should look at them once); patch test of 7 to 10 days (American dermatologists; Indian packs often say 24 hours: then the pack counts).
- Lesson 7: what the store itself does with a rash (exchange, refund, report to the company), who reports, and how a phone number may be saved.
- Lesson 4: training powder that glows is only a story; cleaning of testers follows the rule of each brand.
- Example prices: moisturiser ₹499 and ₹249, budgets ₹300 and ₹1,000, and others in the lessons.

## To confirm with the owner: jewellery course
- The guide itself says: laws change, confirm before use. All facts were checked on 24 Dec 2026; several official pages did not open here, other sources were used.
- Lesson 6: cash of ₹2 lakh or more from one customer is not allowed (Section 186, Income-tax Act 2025, from 1 April 2026; penalty up to the amount, Section 451). PAN above ₹2 lakh (Rule 159, Income-tax Rules 2026; Form 97 without PAN): the sources disagree for gold jewellery, the owner's accountant decides. The store's own limits.
- Lesson 4: the sample estimate (22K ₹12,000 a gram, 10 g, making 10 %, stones ₹8,000, GST 3 % on the total, ₹1,44,200); hallmarking charge as its own line on the bill.
- Lesson 3: the words "laboratory-grown diamond" (IS 19469:2025). Lesson 2: what the BIS Care app shows; the BIS mark in our pictures is a simplified drawing, show a real one on a real piece.

## To confirm with the owner: fashion course
- The owner's own guide says: a fashion store manager and a tailor should look at it.
- Lesson 2: inseam is measured on a trouser that already fits, lying on a table; the size chart numbers of brands A, B, C are examples.
- Lesson 4: Section 77 BNS (1 to 3 years and a fine, first conviction) and the number 112. Lesson 7: defective products must be taken back (Consumer Protection Act 2019, section 2(47)); the 15 days are an example, every store uses its own terms. The official Gazette PDFs could not be opened from this machine.
- Lesson 1: the care symbols are our own drawings of the usual signs.

## To confirm with the owner in the morning
- Lesson 4: exchange of a used mixer. Lesson 5: prices, the honest answer about online prices. Lesson 6: invented prices of the two products. Lesson 7: ring size can be changed later.
- Lesson 8: points on every bill, discount on the next bill, "only messages, no calls", a birthday message: true in their programme?
- Electronics 1: a cake kept in the display fridge with the manager's permission. Electronics 4: refund on the same day for a product without the mark. Electronics 5: the example ₹24,000, 6 x ₹4,000, fee ₹200 + GST ₹36. Electronics 6: example plan "1 year + 2 years, manufacturing defects only". Electronics 8: the store books the service request and calls back.
