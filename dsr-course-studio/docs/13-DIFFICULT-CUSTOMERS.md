# Difficult Customers and Returns (Course 12): facts, words and rules

## The idea of the course
Nobody is a villain. The customer always has a reason, and our person usually does something right for the wrong moment. Each lesson leaves one thing a store can copy: a question, five lines, a table with yes / no / ask, a signal, a note.

## Facts, checked on 24 December 2026
| What the lesson says | Source |
|---|---|
| 78 of 100 patients finish within two minutes when the doctor does not interrupt (Lesson 2) | Langewitz and others, BMJ 2002, 335 patients |
| 21 percent withdrew a bad review for money, 45 percent for an apology with the reason (Lesson 3) | Abeler and others, "The Power of Apology", Nottingham 2009, 632 customers of one online seller; exact figures 21.1 and 44.8. The email said sorry **and** gave the reason: keep both words |
| Defective goods: refusing to take them back within the time on the bill, or within 30 days if none is written, is an unfair trade practice (Lesson 4) | Consumer Protection Act 2019, section 2(47)(viii) (read on a law blog, not in the Gazette) |
| A sign "No exchange" or "No refund under any circumstances" is an unfair trade practice without legal weight (Lesson 4) | Consumer Handbook, Department of Consumer Affairs, page 4 |
| National Consumer Helpline 1915 (Lesson 4) | consumerhelpline.gov.in, daily 8 to 8 except national holidays |
| Sharing personal information that a customer gave in confidence is an unfair trade practice (Lesson 7) | the same Act, section 2(47)(ix) |

A lawyer should confirm the points on returns. "Changed mind" is always the store's own policy, and the days in the stories (7, 15, 40) are invented.

## Words we teach
- The question: "Sabse pehle, main aapke liye kya karoon?"
- Never "hum call karenge": "Main, Ritu, kal shaam 5 baje tak, khud aapko call karoongi."
- Five pairs: shaant ho jaaiye / main samajh sakta hoon; yeh policy hai / main aapke liye yeh kar sakta hoon; aapki galti hai / saath mein dekhte hain, kya hua; mera kaam nahi hai / sahi person se connect karta hoon; mujhe nahi pata / main abhi pata karta hoon.
- No, politely: what I can do, the reason in one line, two options. No false hope ("Dekhte hain, kal aaiye").
- The line: "Sir, main aapki help karna chahta hoon. Please, respect se baat kijiye." The signal of this course is a hand on the badge (the "blue file" belongs to Respect at Work).

## New in the kit
- `heater()`, `saree()`, `samosa()`, `plate_()`, `fridge()`, `earphone()` (a phone or a receiver at the ear), `REACH` and `BADGE` arm poses, `man_()` with a phone that shows the picture he films: all in `dcb1..7.py`, common part at the top.
- `dict(k='rec', on=..., **{'from': 12})` in the edit draws the recording frame of a phone (corner marks, red dot, running seconds).
- **Running** (`run4` in `dcb4.py`): `stride(k)` poses legs and arms for one whole step cycle, photographed as 12 bodies; in the edit `{**G('r', line, None, -3, dur=.1), 'loop': 1.55}` repeats it 1.55 times a second and lets the body bounce a little. A frozen running pose looks wrong.
- `solo_()`: electronics store with the poster on the left, for one person in the middle, so that no head hides the poster.
- A phone lying on a table (`pho2` in `dcb2.py`) has a blank screen: draw pages of 620 x 1300 and lay them on with `PH_`.

## New people
- **Mrs. Sharma** (`sharmaain`) speaks now: voice Dulari `wSMP2ehaozb5I36yi8vg`.
- **Anjali** has her own voice now: Monika `f1abxvIEijusskcPWE5x` (she used to share Ritu's).
- **Sharma ji's daughter** (`beti`): lives in Canada, only a picture on the tablet (`kit/tex/beti1.png`, made by `beti.py`).
- **The customer who films** is a back and a voice (Srikant), as always.

## Traps we fell into
- Two laptops share one material: give the one in front its own copy before you change its screen.
- Music with sharp finger snaps clips even when it is quiet: run it once through a compressor.
- Meera already buys at DSR Shoes in the AI course, so she cannot be "a new customer" there.
- A person keeps the light in which they were photographed: a room with the heater on and the same room with the heater off need two shots (`war4`, `cof4`).
- A lesson that says a sign has no legal weight must not show that sign in its happy ending.
- `state()` in a scene with a person: give it a list without the person's parts, or it fails after the person has been photographed.
- In the player, a zoom above 1.10 grows as one flat picture (`flat` in `Shots.tsx`), so hands and the things on a table stay together. For product close-ups use about 1.13 with the origin at the bottom, so that no face is cut in half.
