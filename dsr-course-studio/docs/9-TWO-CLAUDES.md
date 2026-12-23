# Two Claudes, one style

Two sessions, even on two accounts, can build at the same time if they follow these six rules.

1. **One course each.** Never both on the same course: stories, characters and the log depend on the lesson before.
2. **One branch each.** Work on the branch your own session was given. The studio lives in the folder `dsr-course-studio/` of the branch `claude/stoic-planck-1pxzpb`, which belongs to the first Claude: fetch from it, never push to it, never force-push anywhere.
   To get the newest version of a shared file: `git fetch origin claude/stoic-planck-1pxzpb && git checkout FETCH_HEAD -- dsr-course-studio/docs` (commit your own changes to those files first).
   **Never merge the studio into `main` and never open a pull request for it.** `main` is the website: everything in it can be opened by visitors, and this folder holds paid course scripts.
3. **Own files only.** A lesson adds new files (`lessons/<name>.py`, `kit/<name>.py`, `kit/tex-<slug>.mjs`, `scores/<slug>.py`, `public/lessons/<slug>/`, `shots/<slug>/`). They can never clash.
4. **Shared files only grow.** In `kit/sets.py`, `kit/people.py`, `docs/7-LESSON-LOG.md` and `docs/3-CHARACTERS.md` add at the end; do not change what is there. A new prop gets a new name. If something shared is really wrong, tell the owner and fix it in one small commit of its own.
5. **Characters have one life.** Before giving a character a new fact (a promotion, a family, a mistake), read `3-CHARACTERS.md` on the other branch too, if you can see it. Safest: each course has its own main characters, and the others only appear in small parts.
   Now: **Neha and Priya** lead "First-Time Supervisor". The other Claude should choose other leads.
6. **Bring the work together at the end of a course**, not in the middle: merge the course branch into the shared branch, run `python3 tools/library.py`, and check that one old lesson still passes `tools/gather.sh`.

If a Claude has no access to the repository, give it the zip of this folder. After a course, exchange only the new files.

## The first message for a new Claude (with this repository connected, and the course PDF attached)
> I am the owner of Delhi School of Retail. Another Claude is already building my courses in this repository. I want you to build a different course at the same time, in exactly the same style.
>
> First get our studio folder. Run: git fetch origin claude/stoic-planck-1pxzpb && git checkout FETCH_HEAD -- dsr-course-studio
>
> Then read dsr-course-studio/CLAUDE.md and all nine files in dsr-course-studio/docs, and run bash dsr-course-studio/tools/setup.sh. Follow docs/9-TWO-CLAUDES.md: work only on your own branch, and never merge anything into main.
>
> The PDF of my next course is attached. Choose main characters other than Neha and Priya. Build Lesson 1 completely and send me the finished video. If you need my ElevenLabs key, ask with the secure form.
