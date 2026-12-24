# How it sounds

## Voices
- ElevenLabs, model `eleven_v4`, one take per person per part of the story, recorded once (`videos/scripts/elevenlabs.py`).
- Tags: only `[calm] [confident] [warmly] [serious]`. Any other tag adds hums and breaths.
- Narrator speed 1.05 (`tempo`). Gaps before lines are part of the acting: .4 to .8 s inside a scene, 1.0 to 1.6 s when the scene changes, up to 2.6 s after the hardest line.
- Afterwards the whole track is heard back as text (`tools/voicecheck.sh`). Names come back with other spellings; that is normal. A wrong word is not.

- **Same voices everywhere:** use the owner's own ElevenLabs account, so every id in `3-CHARACTERS.md` works at once. With another account the voices must first be added there from the voice library; if one is missing, stop and tell the owner, never replace a character's voice. (A voice from the public library works directly by its id, without adding it to the account: Veer's does.)
- Two courses at the same time use the same credits: about 8,000 per lesson, each.

## Music
- `music_v2_5`, no vocals, three pieces per lesson: **worry**, **method**, **resolution**. Ask for "starts immediately at full level, no silent intro", a key, a tempo, the instruments, and one sentence about the feeling.
- Nylon guitar, felt piano, soft cello, muted electric guitar, marimba, light brushes. Never epic, never comic.
- **The most important line has no music at all**, only a little room sound.
- **Music that is heard in the store** (lesson 6: the demo speaker is switched on): `tune(..., small=True)` lets a piece sound as if it came out of a small speaker in the room. Begin it on the picture in which the finger lets go, let the light rings pulse on its beat (`rings()` in `lessons/swp6.py`), leave 4 to 5 seconds without a voice so it is really heard, and play the same piece in full at the end: then the ending already means something.
- The mix is a Python score that hangs every sound on a word (`videos/scripts/scores/<slug>.py`, engine `mixkit.py`). Music sits at about -25 to -28 dB and ducks under speech.
- The engine prints `CHECK` when a piece has silent seconds or is too short. Look at the levels before using a piece.

## Effects
Small, close and real: a pen, a cup, a drawer, a card machine. One per event, just after the word it answers, never on top of it. Room sound runs all the time.

## Loudness
The finished file is about **-16 LUFS** with the peak under -2 dB. `tools/render.sh` does it and prints it.

## What a lesson costs
Voices about 2,200 to 2,900 credits (one per letter), effects under 100, music about 38 per second, so 5,500 to 6,000. Together about 8,000.
**Use the library first**: every effect and every piece below is ours. `shared=(...)` in a score lets it use the files of earlier lessons. The full list is in `docs/SOUND-LIBRARY.md`.

**"tick" is not a tick.** `first-customer/sfx/tick.mp3` is a clock of ten seconds. Placed as a small sound for a check mark it keeps running under the voice and is heard in every silent passage. Take only its first .22 seconds: `hit()` at the top of every Beauty score. Before the mix, look at the length of every effect: a small sound is shorter than half a second.
