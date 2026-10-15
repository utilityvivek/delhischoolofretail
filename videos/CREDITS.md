# Credits and licences

## Typeface
- **Bricolage Grotesque** by Mathieu Triay. SIL Open Font License 1.1.
  `public/fonts/BricolageGrotesque.ttf` (variable font), licence text in `public/fonts/OFL.txt`.
  Source: https://github.com/google/fonts/tree/main/ofl/bricolagegrotesque

## Sound effects and music
All sound effects and the music bed are **original and synthesised from code** in
`scripts/synth-audio.mjs` (noise, sine and pluck synthesis, no samples). No
third-party audio is used, so there is nothing to attribute or license. Run
`npm run sfx` to regenerate them; the output is deterministic.

| File | What it is |
| --- | --- |
| `sfx/whoosh.wav`, `sfx/whoosh-soft.wav` | band-passed noise sweeps for transitions |
| `sfx/pop.wav`, `sfx/pop-high.wav` | pitched pops for cards and chat bubbles landing |
| `sfx/click.wav`, `sfx/tick.wav` | UI clicks for list items and the countdown |
| `sfx/chime.wav` | soft two-partial chime for the recap |
| `music/bed-warm.wav` | 92 BPM, 8-bar loop: soft keys pad, round bass, plucked arpeggio |

If you swap in outside audio later, add it to this table with its source URL
and licence (prefer CC0 or Pixabay Content Licence).

## Icons and illustration
Line icons in `src/components/Icon.tsx` are drawn for this project.

## Voice
Voiceover generated with Sarvam AI Bulbul (or ElevenLabs), under the
account holder's plan terms. Record the voice and model used for each lesson
in its `lesson.json` (`voice` block).
