# Making a lesson, step by step

Most of the time is rendering in the background. A normal machine here has 4 cores: two lanes at once is the most it can do.
**Model lesson to copy from:** `lessons/billing_8_close_and_tally.py` with `kit/close_tally.py`, `kit/tex-close-and-tally.mjs` and `scores/close-and-tally.py`. All commands run from the top of this folder.

**Once per machine:** `bash tools/setup.sh`. ElevenLabs needs a key: if a call answers 401 or 403, ask for it with the secure credential form
(host `api.elevenlabs.io`, header `xi-api-key`), never in chat. The key is added by the network; it is never written into a file.

## Fast, without losing quality (the owner asked for this)
Rendering the pictures takes most of the time, so save it there, never in the checks.
1. **Order of work:** voices, then the **edit**, then the pictures. `camera.py` reads the finished edit and photographs only the moods and mouths it uses (`ALL=1` makes every mood, for the library).
2. **At most 8 new camera set-ups per lesson.** Look into `docs/8-SHOT-LIBRARY.md` first; a new screen or sheet in a known set-up is a `state`, not a new shot.
3. **Sheets need no rendering at all:** draw the pages at 1000 x 1040, run `python3 tools/addpages.py <slug> <shot> page1 page2 ...` and use `dict(k='paper', n='page1', on=..., off=...)`. They lie in the right perspective on a photographed blank sheet and look the same as a photograph (tested).
4. 8 samples for people and hands look the same as 12 (tested: 1 of 255 apart) and are 27% quicker.
5. A walking camera (60 full pictures) costs as much as five shots. Only when the lesson is about it.
6. **Work on two lessons at once:** while the pictures of one render, write and record the next. Never run more than two renders and one check at the same time on 4 cores: they only slow each other down.
7. Look at a man, a woman and a customer at full size **before** the full render. A late change to a character costs an hour.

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
- First decide the store that fits the topic (table in `docs/4-LOOK.md`). Reuse only shots from that kind of store.
- One function per camera set-up in `videos/scripts/three-d/kit/<kit name>.py`. Copy from the nearest earlier lesson.
- First see what can be used again: `docs/8-SHOT-LIBRARY.md`, then `bash tools/reuse.sh <slug> cash-and-suspect-notes/harsolo ...`.
- `bash tools/draft.sh <kit name> shot1 shot2 ...` (four at a time, 15 s each). Look at **every** draft. Fix. Draft again.
- Full quality in the background, two lanes: `bash tools/lane.sh <kit name> <slug> a people1 people2 ...` and `... b closeup1 closeup2 ...`. 30 to 60 minutes.
- `bash tools/soften.sh <slug> <shot> <hand>` for hands that move over a table.

Things to know about the kit:
- `s.thing(name, root, states, catch=..., full=True)` is a hand or object that moves. It is photographed where its arm shows most. In the edit it may only move **towards** the edge it comes from (an arm from the right: x of 0 or more).
- `s.state(name, objects, fn)` changes something in the set. Give it every object when a shadow changes. List `thing` before the `state` that puts the same object down.
- `s.gone = {objects}` hides things completely. Drafts ignore it.
- An arm's wrist position is measured on its own side: +x is always outwards, for both arms.
- Material names are shared: never call a picture `ink`, `wall` or another name that `people.py` or `sets.py` uses.
- `BODY=1 .venv/bin/python kit/<file>.py full 2 <shot> <person>` photographs only a body again (40 s).

- People side by side stand at least 1.7 apart (both rows), or their sleeves cut into each other and leave a black wedge.
- People baked into a background keep one face for the whole shot: give them `happy=-.45` when the scene is sad.
- A hand that puts something on a pile: leave the pile out of `catch`, or its edge shows as a hard line in the moving shadow.
- A person who is not in the picture yet must not leave a shadow: put `kids(p['R'])` into `s.gone` for the background, and bring the shadow back with a `state`.
- In the edit, a `seq` that turns something stands before the hand that turns it, or its picture covers the fingers.
- In the edit, list people **from back to front**, in the order of the shot file. `checkparts.py` prints a NOTE when the order is wrong: a sleeve that lies inside another body shows as a black patch.
- When something on a table stands in front of a person, zoom at most to 1.06, or the person and the table shift against each other.
- Clocks, amounts and signs in a reused shot belong to the old scene: give the shot a `state` for the new time.
- Keep room signs out of the top left corner (the logo is there).
- Look at every held object at full size: no finger inside a cup, no thumb through a card.

## 5. Edit
- Write `SHOTS` in the lesson script. Everything hangs on words, so the timing follows the voice. The words of `lessonkit.py` are explained at its top.
- `python3 lessons/<kit name>.py && (cd videos && python3 scripts/dialogue.py <slug>)`, then `bash tools/timing.sh <slug>`.
- `bash tools/stills.sh <slug>`: one still per shot. Look for: hidden text, wrong amounts, a face that does not fit the line, © over text, and things that do not belong to that time in the story (a new badge in an old memory).
- `bash tools/moments.sh <slug> b2+0.3 b2+0.6 ...` for **every moving hand**: arrival, work, leaving. This is where the flaws are.

## 6. Sound
Write the score, `python3 videos/scripts/scores/<slug>.py`. The opening should be near -33 dB, the hard line near -45 or lower, the end above -30.

## 7. Render and check
- In the background: `bash tools/render.sh <slug>` (about 7 minutes). It prints the loudness, black or frozen parts, and what a listener hears.
- `bash tools/strips.sh <slug> a1+0 b2+1 ...`: look at the important moments in the finished file.
- The file is `videos/out/<slug>-landscape.mp4`. Send it as `<Course>-<number>-<Title>.mp4`.

## 8. Hand over and remember
- To the owner: what viewers learn, moments to look for, what to confirm, credits (an estimate). Say plainly what you could not check.
- Add the lesson to `docs/7-LESSON-LOG.md`, new voices or facts about people to `docs/3-CHARACTERS.md`, run `python3 tools/library.py`, commit and push.
