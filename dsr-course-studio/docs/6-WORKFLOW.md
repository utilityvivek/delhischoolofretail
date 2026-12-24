# Making a lesson, step by step

Most of the time is rendering in the background. A normal machine here has 4 cores: two lanes at once is the most it can do.
**Model lesson to copy from:** `lessons/billing_8_close_and_tally.py` with `kit/close_tally.py`, `kit/tex-close-and-tally.mjs` and `scores/close-and-tally.py`. All commands run from the top of this folder.

**Once per machine:** `bash tools/setup.sh`. ElevenLabs needs a key: if a call answers 401 or 403, ask for it with the secure credential form
(host `api.elevenlabs.io`, header `xi-api-key`), never in chat. The key is added by the network; it is never written into a file.

## 1. Read, check, think
- Read the course PDF (`pdftotext -layout`). Take the lesson's teaching points and its practice task word for word.
- Check every fact at its source. Prefer the regulator's own text. Keep the link for the hand-off.
- Read `docs/7-LESSON-LOG.md`, then find the human reason (see `docs/2-STORY.md`).

## 2. Write and record
- `bash tools/new.sh <slug> <kit name> "<Title>" "<Course>"` makes the empty lesson script, shot file, pictures file and score.
- Fill the `lines`, voices and tags in `lessons/<kit name>.py`. Do the script checks at the end of `docs/2-STORY.md`.
- `python3 lessons/<kit name>.py order`, then add `sfx` and `music` to `videos/public/lessons/<slug>/order.json`.
- `python3 videos/scripts/elevenlabs.py <slug>` records everything once.
- `bash tools/voicecheck.sh <slug> <music...>`: read the text that comes back, line by line; look at the music levels; note the line times.
- To add a pause inside a recorded line, split it into two lines of the same take with a bigger `gap`; nothing is recorded again.

## 3. Pictures the camera reads
Screens, papers, labels, signs: HTML in `videos/scripts/three-d/kit/tex-<slug>.mjs`, big and simple. `node` it, then `python3 tools/texsheet.py name1 name2 ...` and look.

## 4. Shots
- One function per camera set-up in `videos/scripts/three-d/kit/<kit name>.py`. Copy from the nearest earlier lesson.
- First see what can be used again: `docs/8-SHOT-LIBRARY.md`, then `bash tools/reuse.sh <slug> cash-and-suspect-notes/harsolo ...`.
- `bash tools/draft.sh <kit name> shot1 shot2 ...` (four at a time, 15 s each). Look at **every** draft. Fix. Draft again.
- Full quality in the background, two lanes: `bash tools/lane.sh <kit name> <slug> a people1 people2 ...` and `... b closeup1 closeup2 ...`. 30 to 60 minutes.
- A whole course at once: write one line `kit slug shot` per set-up into `work/photo.txt` (two lines `END` at the bottom) and start `nohup bash tools/photoqueue.sh 1 &` and `... 2 &`. Two photographs run all the time and you edit the lessons meanwhile. About 2 minutes a set-up. While the drafts of other lessons run, everything is slower: do the drafts first.
- `bash tools/draftst.sh <kit name> shot:state shot:state ...` drafts one state of a set (a card with the second line lit, a jacket with the stain). A state that nobody has drafted is a state that nobody has seen.
- `bash tools/soften.sh <slug> <shot> <hand>` for hands that move over a table.

Things to know about the kit:
- Choose the store first: `GOODS = 'electronics'` (or another kind) near the top of the kit file, so that every background fits the product.
- `s.thing(name, root, states, catch=..., full=True)` is a hand or object that moves. It is photographed where its arm shows most. In the edit it may only move **towards** the edge it comes from (an arm from the right: x of 0 or more).
- `s.state(name, objects, fn)` changes something in the set. Give it every object when a shadow changes. List `thing` before the `state` that puts the same object down.
- A `state` that brings in an object with a soft shadow: give it the whole set (`s.all()`), or a faint square shows around the object.
- `s.gone = {objects}` hides things completely. In `kit/swp5.py` a draft hides them too, and `ST=open ... swp5.py draft 1 veep` drafts one opened state (`videos/shots/draft/veep-open.png`): look at every state before the full photo.
- An arm's wrist position is measured on its own side: +x is always outwards, for both arms.
- Material names are shared: never call a picture `ink`, `wall` or another name that `people.py` or `sets.py` uses.
- One state of a set again (a ring, a card), without the rest of the shot: `SHOTS=$PWD/videos/shots .venv/bin/python videos/scripts/three-d/kit/<file>.py full 2 <shot> <state>`, about 1 minute.
- Which number: films of 150 s `CRF=17` (about 42 MB), 160 to 192 s `CRF=18`. A finished film over 45 MB: `bash tools/fitsize.sh <slug> 42` in place of a new render (2 to 6 minutes, nobody sees the difference).
- Files under 35 MB: render again with a lower number (`CRF=16`, quiet films `CRF=15`); over 45 MB: a higher one. One step is about 12 percent.
- `BODY=1 .venv/bin/python kit/<file>.py full 2 <shot> <person>` photographs only a body again (15 to 40 s), with its gestures. **Never leave out the `<person>`**: without it the background is photographed too and the positions of the face are lost from `shot.json`. For a shot copied from an older lesson, link that lesson's name to your own shot folder and set `SHOTS` to the folder with the link, so the old lesson is not touched.
- A speaking mouth takes its smile from the FIRST mood in the list of `s.person`. For a sad or serious line, make a set-up of its own that starts with `sad` (`niks` in `kit/swp3.py`), or the person smiles while saying sorry.
- A `state` that is listed before `s.background` also changes the background. List it after, or photograph `bg` again on its own.
- Steam or smoke that passes in front of a person leaves speckles in the person's layer. Photograph the body on its own with the steam hidden (`hosp` in `kit/swp5.py`).
- When a picture has another name than the voice (`nikhilstaff` speaks with `nikhil`), add it to `tools/voice-of.json`. Without that the lips stay shut.

**Faster from Lesson 5 of "Selling Without Pressure"** (pictures are about 30 of the minutes a lesson takes):
- The owner allowed 2 helper sessions ("Use 2 helpers"). Push the drafted kit file first. Each helper gets its own list of set-ups, works from that commit, runs only `setup.sh` and `lane.sh`, and pushes only its own `videos/shots/<slug>/<shot>` folders to a branch of its own. It records no voices, writes no story, and never touches `main` or another Claude's branch. Fetch the folders from those branches, then look at every picture as usual.
- Lesson 6 (3:12, 68 shots, 17 new set-ups): 41 minutes from the request to the sent film. Story, voices, sets and drafts 17, pictures with 2 helpers 18 (edit and score written meanwhile), render and checks 5.
- Before the render, read the cuts as a story: is an object that has just been sold or carried away back in the next picture? In lesson 7 the sold ring stood on the counter again in the practice part, and the film had to be rendered twice (5 minutes).
- After `cleanshadow.py`, look at the hand while it moves. If a dark patch still travels over a wall or a sign, let the shadow end about 140 pixels from the hand.
- A hand that puts something into a stand or a slot: do not move the object through the air, because its lower part was hidden when it was photographed and looks cut. Open the shot with the fingers still on the object, which already stands in its place, and let the empty hand leave (`ringt` in `swp7.py`). The object on the stand must not be in `catch`, or it cuts a notch into the fingers.
- Signs like "Agli subah" go into a picture with free space at the upper right (a product, one face). In a picture of two people they touch the hair of the person on the right.
- To photograph single states, separate them with commas: `full 2 ringt mo,mg`. Two processes on one set each write `shot.json`: put the crops of both together before using the set.
- Lesson 7 (3:24, 79 cuts, 15 new set-ups and three new places): 44 minutes. Story, voices, sets and drafts 18, pictures with 2 helpers 12, first render and checks 6, one correction and a second render 7.
- Eyes, mouths and heads are 40% of the picture time and do not depend on the background. For a close-up that exists with today's body and the same camera, copy it with `tools/reuse.sh`, photograph only `bg` again, and look at `tools/facecheck.py <slug> <shot>:<person>:<mood>` (the person put together, and the neck and chest large).
- A set copied whole from an old lesson brings the old body with it. Pihu's close-up from `add-ons-that-help` still had the round ball of skin at the neck (Electronics, Lesson 8). Look at every copied person with `tools/facecheck.py` before the render.
- When a thing changes in the story (a broken TV is repaired, night becomes noon), write down for every cut which state it is in, also in the background behind a close-up. In Electronics 6 the broken TV was still behind Rohit after the repair; in Electronics 8 it was night outside at 12 o'clock.
- A file over 400 MB cannot be sent to the owner: make course zips of at most 8 or 9 lessons (Selling: Part 1 and Part 2 with 6 lessons each).
- A helper with a long list: it writes the lines `kit slug shot` into its own `work/photo.txt`, starts `tools/photoqueue.sh 1` and `2`, and `bash tools/pushshots.sh <its own branch>` pushes every set as soon as it is finished. Before that `md5sum -c tools/tex-jewellery.md5 --quiet` shows whether its cards are the same as here (make such a list for each course: a card that differs would be photographed wrong).
- `bash tools/fetchshots.sh <slug> "saleN chota nik" <helper branch> <helper branch>` brings every finished set here, once. A set-up is pushed only when it is complete, so a long gesture (36 frames of waving took 11 minutes) should be the first of its lane, not the last.
- `.venv/bin/python tools/facegrid.py <slug>`: every person of a lesson in every mood on one sheet (`work/facegrid-a.jpg`, `-b` ...), nothing to type. Look at neck, chest, glasses, mouth, shoulders. `gather.sh` finds black holes between touching people by itself (`tools/holes.py`).
- `.venv/bin/python tools/edges.py <slug>`: measures the rim of every state against the background and names the ones that would show as a faint square or half an old object. 3 to 8: `tools/feather.py <slug> <shot>` makes the rim soft (never for all shots at once: over an old shadow it leaves a smear). More than that, or a leftover: `s.all()` in the kit file and photograph the state again. A big number on one side only ("top 45") means that something of the background, mostly the top of a hand, looks out beside the state: make the picture larger on that side with clean wood or wall from a neighbouring state.
- `.venv/bin/python tools/heal.py <picture> ...` retouches a seam or a patch on a plain surface (a wrist, a shirt under the collar) in seconds, in place of a new photograph.
- **Something that is only hidden comes back in the full photograph.** A can without its lid, a tray with one ring missing: really remove the object (or put it into `s.gone`), never `hide_render`. In the drafts it looks right and in the film the notes stick through the lid (Jewellery, Lessons 6 and 7).
- **A part that stands still before it moves** (an open lid that closes, a page that turns) needs `layer=True` in its `dict(k='seq', n='lid', layer=True, keys=[...])`. Without it the set shows its own picture until the movement starts: the tray of Lesson 7 was shut, sprang open and shut again. Look at three moments: before, in the middle, after (`tools/moments.sh`).
- **The same word twice in a line.** A cue listens to the first time the word is said. In "Rule two ... One, two, three" the picture of the 2 stood there from the start: write `A('e2', 'two', -.10, n=2)`. `tools/cuecheck.py <slug>` finds this (gather.sh runs it and prints STOP).
- **Draft every moving part at its start and in the middle** (`lock:lid@0`, `lock:lid@0.5`), not only at the end. A lid with the wrong sign looks right when it is closed and falls through its own tray on the way.
- `.venv/bin/python tools/look.py <slug> [shot | shot:state,state ...]` puts finished photographs on one sheet with everybody in them (`work/look.jpg`). Look at every set on the day it is photographed: a wrong shirt or a missing word costs 3 minutes then, and a second render later.
- `bash tools/early.sh <slug>` shows the edit while some sets are still missing. In lesson 6 it found four faults ten minutes before the last picture arrived.
- Give the slowest set-ups (people who speak, 3 to 5 minutes) to the helpers first and let them push every shot as soon as it is finished. Fetch single folders (`git checkout FETCH_HEAD -- .../<shot>`), never the whole lesson folder: that would bring back an older version of a shot corrected here.

## 5. Edit
- Write `SHOTS` in the lesson script. Everything hangs on words, so the timing follows the voice. The words of `lessonkit.py` are explained at its top.
- `python3 lessons/<kit name>.py && (cd videos && python3 scripts/dialogue.py <slug>)`, then `bash tools/timing.sh <slug>`.
- How a zoom works: the set and its states grow by .6 of the zoom, people by 1, a moving hand by 1.25. So a product in a hand looks bigger than the same product on the table: give `thing(..., d=.6)` when the two are compared. A person **behind a counter**: put the zoom's centre on the counter's edge (`'50% 79%'` in `veep`), or the shirt slides over the counter.
- Never cut from a set-up to the same set-up with nearly the same framing: it looks like a hiccup. Put a listening face of 1 to 1.5 s between them.
- **A hand that writes** (lesson 6): `pen_writes()` in `lessons/swp6.py`, set-up `notb` in `kit/swp6.py`. The line appears exactly under the pen (`from`, `to` of a wiped state; `spring=True` and the same `dur` for the hand; `d=.6` for both). A hand may only move **right and down** from where it was photographed: moved to the left, its arm is cut off in mid-air at the edge. So photograph it with the camera's window moved to the side (`cam.data.shift_x`): the same hand, but with its whole arm.
- After photographing a hand with its shadow over letters or paper: `.venv/bin/python tools/cleanshadow.py <slug> <shot> <thing>`. Otherwise a faint copy of the letters travels with the hand.
- **Our logo and the copyright line** cover the corner at the top left (to 376, 97) and the middle of the bottom (from 1022 down). A title that starts there: zoom from `'0% 0%'`, so it moves away from the logo. A sign at the bottom: zoom from `'50% 100%'`. A bun or tall hair: `'50% 6%'`.
- `bash tools/stills.sh <slug>`: one still per shot. Look for: hidden text, wrong amounts, a face that does not fit the line, © over text.
- `bash tools/moments.sh <slug> b2+0.3 b2+0.6 ...` for **every moving hand**: arrival, work, leaving. This is where the flaws are.

## 6. Sound
Write the score, `python3 videos/scripts/scores/<slug>.py`. The opening should be near -33 dB, the hard line near -45 or lower, the end above -30.

## 7. Render and check
- In the background: `bash tools/render.sh <slug>` (about 7 minutes; while photographs are being taken: `CONC=2`, about 10 to 15 minutes, otherwise the drafts stop on the way). It prints the loudness, black or frozen parts, and what a listener hears.
- It ends with `lips.py`: every speaking line must show mouth movement (a still mouth measures under 2, a speaking one 4 or more). At `STOP`, do not send the video. A line whose speaker is meant to be unseen gets `off=True`.
- `bash tools/strips.sh <slug> a1+0 b2+1 ...`: look at the important moments in the finished file.
- The file is `videos/out/<slug>-landscape.mp4`. Send it as `<Course>-<number>-<Title>.mp4`.

## 8. Hand over and remember
- To the owner: what viewers learn, moments to look for, what to confirm, credits (an estimate). Say plainly what you could not check.
- Add the lesson to `docs/7-LESSON-LOG.md`, new voices or facts about people to `docs/3-CHARACTERS.md`, run `python3 tools/library.py`, commit and push.

## Several lessons at once (learnt in December 2026)
- **Write stories as a list:** `tools/mk.py` has `build(n, slug, title, about, L, sfx, music)`. `L` holds one line per sentence: `(id, who, take number, tag, Hindi spelling, English letters, gap)`, tag `c` calm, `w` warm, `f` confident, `s` serious. It writes the lesson file and the order for voices, effects and music. Never run it again after the shot list is written: it starts the file anew. Change `eis` in it to the prefix of your course.
- **ElevenLabs answers at most 5 requests at the same time:** two lessons at once at most. Run the command again, only missing files are ordered.
- **One picture file for several lessons:** cards are written with the short words of `kit/texkit-cards.txt` (`tall`, `wide`, `rows`, `plan`, `fone`) between `texkit-head.txt` and `texkit-tail.txt`.
- **The toolboxes:** `kit/swpkit.py` (two people, close-ups, phones in a hand, counter) and `kit/eiskit.py` (fridge, stove, iron, TV, cricket things, living room, call centre, store phone, wall clock, rows of cards). A new kit file is then 40 lines.
- **Faces first from the library:** copy a finished folder without `bg.webp` and `done`, photograph only `bg`, then `touch done`. 25 seconds in place of 4 minutes. `tools/facecheck.py` before you use it.
- **Render queue:** `tools/queue.sh` renders the lines "`slug crf`" of `work/q2.txt` one after the other while you go on with the next lesson. Results in `work/q2.done`.
- A lesson of 25 to 31 lines has a voice track of 145 to 165 seconds. Under 141 seconds the film is shorter than 2:30: add a real sentence, never longer pauses.

## Learnt with the Beauty course (24 December 2026)
- **New sound under a finished film:** run the score, then `bash tools/resound.sh <slug>`: a minute in place of a render. It needs `videos/out/<slug>-picture.mp4`, which the render leaves there.
- **Handwriting:** photograph the finished page, then `tools/rows.py` cuts it into rows and `pen_rows()` of `lessonkit.py` lets each row appear under the pen. The end of a row and the hand always share the same start, the same duration and `d=.6`.
- **A state over the whole picture hides the people:** `tools/cutstates.py <slug> <shot> a b c` keeps only what is new in it.
- **One photograph as the video shows it, large:** `tools/compose.py <slug> <shot> <out.png> [state] [who:mood]`.
- **People who run, walk or clap** (`run5` in `kit/bea5.py`, `out` and `party` in `kit/bea6.py`): arms and legs are built again for every picture, so the list of parts must be read again each time: `s.seq('run', live(lambda: kids(a['R'])), 8, fn)`. `live` is in `beakit.py`. A normal list fails with "StructRNA of type Object has been removed".
- **Room between people:** neighbours on the same depth stand at least 1.86 apart, or their arms go through each other.
- **Something that falls or flies over a plain wall** brings its shadow in a rectangle: make the edge of these pictures soft over 80 to 100 pixels (Lesson 7, the jar and the dustbin).
- **Sun outdoors** puts a white patch on dark hair and hard shadows on a T-shirt: `tools/calmsun.py` calms both in seconds (Lesson 6, `out`).
- **Order of the pieces in a shot:** what is listed later lies on top. A state listed after a hand covers the hand.
- **People seen from behind** (a crowd in front of a stage): after `folk(...)` call `closed_back(a['R'], who)` from `people.py`. Without it the neckline is open at the back; a round piece put there looks like a lump on the neck, which the owner does not want.
- **Look at the crowd as well as at the hero.** In the finished sheet, enlarge every necks-and-backs row once, and compare every clock and screen in the background with the time in the story (Lesson 5: the big screen said 10:00 while the story was at 11:45).
- **One picture for a screen or a card again:** `ONLY=be5_s1145 node videos/scripts/three-d/kit/tex-beauty-1-7.mjs`, two seconds in place of all of them.
- **The usage limit of the account is shared with the helpers.** Three sessions that work at the same time reach it in about four hours; then everything stands still for up to five. Push often.
