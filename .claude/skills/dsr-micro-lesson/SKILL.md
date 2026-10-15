---
name: dsr-micro-lesson
description: Make a Delhi School of Retail micro-lesson video (1–2 min, Hinglish, landscape 16:9 + reel 9:16) for organised-retail floor staff, using the Remotion pipeline in videos/. Use when asked for a new training video, lesson, reel, script or voiceover for delhischoolofretail.com, or to change an existing one.
---

# DSR micro-lesson

The pipeline lives in `videos/` (read `videos/README.md` first). One
`public/lessons/<slug>/lesson.json` renders both formats.

## Audience and content rules (from the owner)

- **Organised retail only.** Audience: associates, cashiers and supervisors in
  organised retail: brand stores, mall outlets, chain supermarkets,
  hypermarkets, department stores. Settings, examples and vocabulary must fit
  that world: store, floor, SOP, trial room, POS/billing counter, VM, shift,
  store manager. Never a kirana, "dukaan", or market-stall setting.
- **Don't assume anything.** If a fact, SOP, number, brand practice or
  setting isn't given or verifiable, ask the owner (AskUserQuestion) or keep the
  line general. Don't invent statistics, prices or brand names. When the
  script makes a claim, say so in the hand-off so the owner can check it.
- **Professional tone, still clear (owner rule, replaces the casual tone).** Use the
  correct retail and business terms (KPI, footfall, conversion rate, ABV, UPT, target,
  achievement, SOP, POS) and define each one precisely the first time. Measured,
  confident, trainer-like voice: no slang, no fillers ("arre", "bas", "na?"), no jokey
  lines. Hinglish stays, but in a polished register ("aapko", "kijiye", complete
  sentences). One concrete store example per point; worked numbers where relevant.
- One idea per video. Structure: hook in the first 3 s, the idea, one
  example from an organised-retail store, a one-line recap.
- Hinglish in a professional register; warm but business-like.
- **Never mention the cost of courses** (no prices, "free", ₹0) anywhere in a
  video: script, captions, intro, outro.
- **Build directly.** The owner wants finished videos: write the script,
  storyboard for your own check, voice, render and send the MP4s in one go,
  without stopping for approval. Still ask (AskUserQuestion) when a fact or SOP
  would otherwise have to be assumed.

## Brand

Bricolage Grotesque; paper #F6F6F2, ink #15171C, ink-soft #464852, lime
#C5F82A as accent only; the shelf price-tag motif; minimal, no emoji or clip-art.
Copyright "© Delhi School of Retail" (text only, no D mark) sits bottom-centre on
every frame; it's already in the composition. Header during the lesson body:
the new logo (`videos/public/brand/logo.png`) + "Delhi School of Retail" + the
category (`course` in lesson.json) as a small lime tag (`header: "brand"`, the
default). The old D mark is retired everywhere. Intro/outro style: **logo reveal
on ink** (`brand: "reveal"`, the default, chosen by the owner). The lesson label
is just "Micro-lesson" (no number). The outro line under the site address is
the tagline **"Building India's retail professionals."** (owner rule).

## Visuals

Every scene should carry a visual. Use the illustration engine
(`videos/src/illustrations/`): `story` scenes, or `visual` on `hook` and
`points` scenes. Sets: `store` (glass entrance, folding table, garment rack
with price tag) and `mall` (storefronts, `measure` marker). Actors:
`associate` (ink uniform, lime lanyard, name badge) and `customer`, with `x`,
`look`, `mouth`, `arms`, plus `folding`, `bubble` and `camera` beats keyed to
script line ids. **Vary people and places (owner rule): never reuse the same characters or the
same setting in consecutive lessons.** Pick a cast per visual
(`"cast": {"associate": "aman", "customer": "rahul"}`, names in
`videos/src/illustrations/cast.ts`), a set (`store` fashion, `footwear`,
`supermarket`, `electronics`, `trialroom` (with `trialOpen`), `mall`), and optionally `wall` for a tint. Use the
associate's name in the script to match the cast. When a lesson needs a new place (POS counter, trial room,
stockroom, supermarket aisle), add a set and fixtures in the same flat style,
not stock clip-art. Use `"snap": true` on an actor's first beat to place them
without a walk-in.

## Voice

- ElevenLabs connector, model **eleven_v4**, voice **Viraj**
  `FmBhnvP58BK0vz65OOj7` (Energetic & Clear Hindi Narrator).
- Each line in `lesson.json` has `text` (Roman Hinglish caption), `say`
  (Devanagari for the voice), `tag` (audio tag such as warmly or curious),
  and optional `"pauseBefore": "long"`.
- `npm run el-prompt -- <slug>` builds the prompt (tags plus [pause] between
  lines). Generate with `creative_generate_speech` and **`generations_count: 1`
  (owner rule: one take only)**; price it first with `estimate_only` and never
  re-run a generation to retry. Download the
  take to `public/lessons/<slug>/voiceover.mp3`, then
  `npm run retime -- <slug> voiceover.mp3` and check the printed timings.

## Course plan

`videos/curriculum/curriculum.json` lists the 10 mini courses and their topics
(category, role, PDF one-pager, review flag, status). Pick topics from it, use
the course `category` as the lesson `course` (header tag), and set the topic's
`status` to `done` when its videos ship. Topics with `review: true` touch safety,
law, money or policy: keep claims general and list them for the owner to check.

## Course hero images

**Text only, no characters (owner rule).** Each course in `curriculum.json` has
`"heroStyle": "type"` and `heroLines` (three short lesson ideas, e.g.
"Pehle 10 second.", "Signal padho.", "Sahi sawal."). `npm run hero -- <course-id>`
writes `course-images/<id>.jpg` (1600×600): ink base, dot grid, lime ring in the
top-right corner, the category as a lime tag with the logo and name, and the
lines as a numbered stack (white, lime, outlined). The left ~45% stays empty for
the site's title; keep text between x≈740 and x≈1300 so the 16:9 card crop works.
Check `out/<id>-hero-preview.png` before sending.

## Steps

1. Topic: take the owner's; if none was given, propose 3 (organised retail) and let them pick.
2. Write `lesson.json` (lines and scenes with visuals), then `npm run estimate -- <slug>`.
3. `npm run storyboard -- <slug>`; check the frames yourself and fix layout issues.
4. Voice (above), retime, then `npm run render -- <slug>` (loudness-normalised to -16 LUFS).
5. Mini ebook (owner rule: 3–5 pages, like an ebook, design **A Editorial**): write
   `ebook.json` (use `out-of-stock` as the model: cover + learn list, intro story,
   why, simple terms, 3 steps with lines to say and a tip, bad/good example, 8 ready
   lines, don'ts and cautions, role-play, checklist, rule) in the same newcomer-friendly
   Hinglish, then `npm run ebook -- <slug>` (editorial is the default). Check every page
   PNG: nothing may run into the footer. The old one-page `npm run pdf` is retired.
6. Spot-check frames against captions, send both MP4s (and the PDF), and commit on the working branch (never `main`, no PR unless asked).

Render env in Claude Code cloud: `REMOTION_BROWSER_EXECUTABLE=/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell`.

## Related skills

- `remotion-best-practices`: Remotion API guidance (official).
- `sound-effects`: CC0 SFX library and measured mixing; our SFX come from
  its kit (`videos/public/sfx-cc0/`).
