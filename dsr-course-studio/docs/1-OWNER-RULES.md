# The owner's rules

These are decisions of the owner, in their own words where possible. They win over anything else in this folder.

## Audience
- **Organised retail only**: brand stores, mall outlets, chain supermarkets. Never a kirana, a bazaar or a market stall as the setting.
- Learners are associates, cashiers and supervisors, watching on a phone, often between two shifts.

## Language
- **Mixed Hindi and English, never pure Hindi.** "dont use pure hindi, use hindi english mixed". Write as a good store trainer speaks:
  Hindi grammar and small everyday words, English for the working words.
  "Ek saathi ke saath abhyaas kijiye" is wrong. "Apne colleague ke saath practice kijiye" is right.

  | Not this | This |
  |---|---|
  | saathi, abhyaas, vyakti | colleague, practice, person |
  | jaanch, raashi, samay, antar | check, amount, time, difference |
  | pramaan, vivaad, nuksaan, apraadh | proof, dispute, loss, crime |
  | vaakya, shabd, vinamrata se | line, word, politely |
  | anumati, faisla, pratiksha | approval, decision, wait |
  | praapt hua, saunpna | receive hua, hand over karna |
  | raseed, kamaai, giraftaar | receipt, salary, arrest |
  | tasveer, chhapaai, syaahi, nishaan | photo, printing, ink, mark |
  | hara, neela, baayin or | green, blue, left side |
  | peeche, line, maal, grahak, dukaan | stock room, queue, stock / product, customer, store |

  Everyday Hindi stays: paise, sahi, galat, pehle, baad, yaad rakhiye, ghar, Maa, doubt karna, dar gayi.
- **Complete sentences with no second meaning.** "use complete sentances not like hilaye etc so that students doesn't find any double meaning".
  Say who does what to what. Never let these verbs stand alone: hilaana, daalna, nikaalna, pakadna, dabaana, ghusna, kholna, lena, dena, karna.
  Read the finished script once as a joking student would.
- **Always "aap" and "kijiye".** No slang, no fillers (arre, bas, na?), no hums or throat sounds.
- **Good vocabulary**: use the professional word the learner will need at work.

## Content
- Never mention the price of a course, "free", or the next lesson. Each lesson stands alone.
- Never invent a fact, a law, a statistic or a brand. Story amounts are fine, but say in the hand-off that they belong to the story.
- A real case is told as reported ("Police ke anusaar" / "RBI ki report ke hisaab se"), and shown as our own summary, never as a copied document.
- No real brand, bank or payment-app logos. QR codes and notes are drawings marked as samples.
- Characters have non-Muslim names. People are never mocked; there are no villains, only mistakes.
- Refunds, returns and corrections are always shown with a supervisor's approval.

## Picture
- **Full screen**, completely 3D, premium. Rejected by the owner: painted style, stick figures, plastic "doll" faces, faces that differ from the original drawings.
- **No running subtitles.** Only a difficult word, a number or a rule name appears on screen.
- "nikhil lips doesnt move while speaking ... ensure this never happens again": whoever speaks on camera has moving lips, always. `tools/lips.py` checks the plan before a render and measures the mouths in the finished file. A video that fails it is never sent.
- "the male characters chest looks like female": men have one broad, flat chest (`torso` in `kit/people.py`). Men photographed before 23 December 2026 have the old body: before using such a shot again, photograph the body again with `BODY=1` (see the workflow).
- "fix the females neck it looks like tumor", "from now onwards", "specially the female customers": a woman's neck widens smoothly down into the neckline (`person`, `fit == 'kurti'`, in `kit/people.py`); never a round ball of skin there. Women in a kurti photographed before 23 December 2026 (Meera, Kavita, Maa, Pihu) have the old neck: before using such a shot again, photograph the body again with `BODY=1`.
- "improve desais specs as they have pointed in the center": glasses, buttons and every round thing are smooth. Before a course is photographed, look at each new thing on a face at full size (`tools/facecheck.py`), not only at the small draft. The owner asked it for Desai ji, who stays blind as the story needs.
- "from now onwards keep the background as per the topic we are talking about like for electronics product show a electronic store's atomosphere": the store behind the people sells the product of the story. Set `GOODS` in the kit file (`'electronics'`: TVs, laptops, speakers, fridges, in `kit/sets.py`; `'general'`: bottles, bags, clothes). When a story needs another store (shoes, groceries, fashion, beauty), build its goods into `behind` and `storefloor` as another `GOODS`. Close-ups follow the same rule. The DSR poster stays.
- "while talking the head bounces too much": heads stay calm; life comes from mouth, eyes and hands.
- "© Delhi School of Retail" on every frame, the logo top left. The framed DSR poster hangs in every one of our stores.

## Working style
- "Build Lesson 4" means finish and send. Answer in plain, short sentences: the owner is not technical.
- Voices are recorded **once**. Never run a voice again just to try. New wording is a new recording and costs credits: say so.
- Tell the owner before anything that costs more than usual, and never ask for a key or password in chat.
- Finished videos are not stored in Git. Send them, and offer a zip at the end of a course.
