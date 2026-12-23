---
name: dsr-micro-lesson
description: Make a Delhi School of Retail micro-lesson video (1–3 min, Hinglish, landscape 16:9 + reel 9:16) for organised-retail floor staff, using the Remotion pipeline in videos/. Use when asked for a new training video, lesson, reel, script or voiceover for delhischoolofretail.com, or to change an existing one.
---

# DSR micro-lesson

The pipeline lives in `videos/` (read `videos/README.md` first). One
`public/lessons/<slug>/lesson.json` renders both formats.

**3D courses are made in the studio folder `dsr-course-studio/` (read its `CLAUDE.md`): rules, story method, characters, tools and finished shots in one place.**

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
- One idea per video, **1 to 3 minutes (owner rule)**: take the time needed to
  explain it well. Hook in the first 3 s, the idea, a worked store example,
  a recap.
- **Research, then design for the topic; never repeat a formula (owner rule).**
  Before writing, research the topic (WebSearch) for correct definitions and
  how it works in organised retail, and design the lesson around how the idea is
  best understood: a report that fills in, a formula that flips from last week
  to today, a method as connected steps, a pace meter, a chat, a checklist, an
  illustrated store moment. Don't reuse the previous lesson's scene sequence or
  its look (hook → tag → points → points → recap every time gets boring). Mix
  scene types, vary the opener and the recap style, and build a new scene type
  when the topic deserves one.
- Hinglish in a professional register; warm but business-like.
- **Captions sit just above the © line (owner rule).** Doc subtitles are anchored at the bottom of the frame,
  directly above "© Delhi School of Retail" (landscape and reel); keep shot overlays (notes, bubbles, flags) clear of that strip.
- **One-line karaoke captions (owner rule).** A doc caption is always a single line (≤52 chars landscape,
  ≤28 reel, chunked through the line) with the word being spoken highlighted in lime. The highlight follows
  the voice through `marks` (per-word `[start, end, letters]`), which `npm run align` writes on every line,
  so always re-run align after a new take; without marks it falls back to a linear sweep.
- **Enough information to understand the topic (owner rule).** A script teaches the topic, not just names it:
  define every term the first time it is said (e.g. GRN, PO, invoice), explain why it matters, give the steps in
  order with what to check at each, show one worked example with real-looking numbers, and say what to do when
  things go wrong (short, extra, wrong rate). A lesson may run longer (up to ~2 min of voice) to do this.
- **Every visual matches the voice (owner rule).** Each line gets a picture of exactly what is said, timed to the
  word: if the voice says "shutter lock", the shutter comes down and the padlock snaps on; if it lists steps, they
  light one by one. When no device can show a line faithfully, build one (or rewrite the line) rather than reuse a
  loosely related scene.
- **Cue keys never collide with data keys.** align reads `w` (word), `n` (occurrence) and `pad` on any object, and every scene's `from` is its start line: name data fields `qty`, `num`, `src`/`dst`, and put the cue of a box with a width in a nested `on`.
- **Anchor every cue.** A flag, status or insert with a `delay` but no `at` is timed from the scene's fallback
  (a route status never shows), so keep `at` on it when you hand-tune a delay. Check the last cue of a scene lands
  before the scene cuts, and that a speech bubble is not clipped at the top on a close zoom (≤1.1 with a bubble).
- **Plain, urban word choice (owner rule).** Use the everyday English word a store team actually says
  instead of formal or heavy Hindi: environment (not maahaul), percent (not pratishat), average (not
  ausat), order / sequence (not kram), temperature (not taapmaan), problem (not samasya), customer
  (not grahak), payment (not bhugtaan), safety (not suraksha), team, target, sale, focus, meeting,
  time, break. Keep simple Hindi glue words (hai, kijiye, pehle, baad mein, sab, kaam). Before
  voicing, reread every `text` line and swap any word a young mall associate would not use.
- **Professional retail words, not bazaar words (owner rule).** Say inventory, stock or products, never "maal";
  likewise customer (not grahak), billing (not hisaab), store (never dukaan), staff / team (not log). Pick the
  simple, professional word an organised-retail team uses on the floor and in its SOPs. Check every `text` and
  `say` line, every on-screen label and the ebook before voicing.
- **The background fits the topic (owner rule).** Electronics are shown in an electronics store, clothes in a fashion store, groceries in a supermarket, and so on (table in `dsr-course-studio/docs/4-LOOK.md`).
- **Never mention the next topic (owner rule)** anywhere: no "agle lesson mein…",
  "next module", or teaser line at the end of a video, and nothing about the next
  lesson in the ebook. Each lesson stands alone and ends on its recap.
- **Never mention the cost of courses** (no prices, "free", ₹0) anywhere in a
  video: script, captions, intro, outro.
- **Build directly.** The owner wants finished videos: write the script,
  storyboard for your own check, voice, render and send the MP4s in one go,
  without stopping for approval. Still ask (AskUserQuestion) when a fact or SOP
  would otherwise have to be assumed.

- **Recap = the good whiteboard (owner rule).** Every lesson's closing recap / checklist uses `docrecap`
  (`src/scenes/Whiteboard.tsx`): a real whiteboard with aluminium frame, corner caps, sheen, marker tray and
  the DSR magnet card; the title is written in marker and underlined, each row is written on cue with a marker
  riding the line and its hand-drawn box ticked green, the key row `star` red-circled. Not `stepcard` or
  `docboard` for recaps any more. Keep rows short (≤ 30 characters), 5–7 rows, one cue word per row.

## Lean production (owner rule: same quality, far less session usage)

Topic 7 used ~60% of a session. The cost came from process, not from the video, so:

- **Research: one pass, by you.** 6–10 WebSearch calls (standard mode), notes in a short
  scratch file. No multi-agent workflows, no separate critic. Page fetches are usually
  blocked here; search excerpts are enough, so say so in the claims table.
- **Fact-check: one agent, once, only for `review: true` topics** (law, money, safety),
  given the script lines and told to return at most 10 must-fix items. Other topics: check
  the claims yourself against your research notes.
- **Reuse before building.** There are 100+ scene types and 25+ sets. Configure existing
  devices first; build at most one or two new devices or one new set per lesson, only where
  the topic needs a picture nothing existing can show. Keep the variety rule by changing
  sequence, set, cast and device config, not by writing new components every time.
- **Timing: `npm run align -- <slug> <words.json>`** sets line windows and every cue that
  carries a `w` word (see `scripts/align.mjs`). Write `w` cues in lesson.json while
  scripting; never write a per-lesson align script.
- **Look at few, small images:** one storyboard pass, at most one round of fix stills, then
  `npm run spotcheck -- <slug>` (one frame per scene, small tiles) after the render. Don't
  re-read big files or research dumps; grep for what you need.
- **One lesson per session.** Start a fresh session for each new topic; this skill and the
  repo carry everything needed. Long sessions resend all earlier context on every step.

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

Scene types (`videos/src/types.ts`): `hook`, `story`, `points`, `bigNumber`,
`tag`, `compare`, `chat` (messages, with optional `delay` seconds after `at`),
`report` (a report card that fills row by row, values count up, `focus` cues),
`pace` (progress bars against a pace line, hatched shortfall, note),
`flow` (numbered steps joined by arrows), `chain` (a formula as number cards;
`prev` values flip to `value` at `switchAt`, `flag` picks out the cause),
`checklist` (clipboard plan, items tick on their lines, optional `visual`),
`tree`, `funnel`, `receipt`, `waterfall`, `timeline`, `split`, `fab`, `quiz`,
`match`, `tiles`, `filter`, `options`, `stamps`, `orbit`, `journey`, `rewrite`,
`ladder` (good/better/best steps, arrow + pin on the step that fits the need),
`balance` (extra price on one pan, benefits tip it back), `calc` (a worked sum
as tiles, result counts up), `signals` (traffic light: green/yellow/red cards),
(`flow` steps, `signals` cards, `split` items and `points` items also take `delay`/`w` cues),
`decode` (a customer phrase branching into its possible meanings), `strike`
(reflex replies struck through, with the reason), `scriptcard` (ruled index
card, highlighter on the row being spoken), `tabs` (one tab per case, the panel
swaps to that case's answer), `narrow` (a wall of options fades to the kept two
with a VS badge), `rank` (criteria chips fly into numbered priority slots),
`versus` (two models: shared-features band, difference rows, verdict ring) and
`phone` (online listing on a phone, checks highlight its rows, store perks),
`gauge` (readiness dial: each signal moves the needle into the ready zone),
`spectrum` (lines placed on a pressure-to-help scale) and `flipcards` (technique
cards that flip over to an example line), `timer` (countdown ring while a pitch
line lights up word by word), `form` (consent-first sign-up: locked field, purpose,
customer's choice, consent tick) and `swipe` (statement cards stamped SAHI/GALAT
and flicked into bins), `loop` (a cycle of stations with a circling customer token
and a visit counter), `tower` (habits stack as bricks; a crack topples the top ones)
and `notecard` (clipped customer card: facts written in, consent toggle, tip),
and the billing-counter devices (course 4, `src/scenes/Counter.tsx`): `countertop` (overhead counter
map, numbered pins drop on drawer / POS / printer / payment zones), `drawer` (open cash tray fills slot by
slot beside a float sheet; `small` rings the small notes, `short` counts one slot short until `fix`,
`sign` scribbles two signatures), `posscreen` (own-ID login typed on a POS screen, struck-out colleague
ID sticky, then home rows ticked), `printer` (receipt printer with a window on the roll: magnifier
check, end-of-roll stripe, new roll, test print rising, spare roll), `devices` (card machine, UPI QR
standee, soundbox cards; each check lights the device) and `opensign` (hanging counter sign: checks
tick on the closed side, then it flips to the lime open side), and the scanning devices
(`src/scenes/Scan.tsx`): `scanbeam` (flatbed scanner close-up beside the POS list: items cross the glass,
beep rings, a `beep: false` miss, a `dup` double scan struck by `fix`, `checks` chips for naam/price/qty),
`skusplit` (look-alike cups at one price: one scan ×n vs each scanned, with the stock-record verdict),
`barcodefix` (damaged label: no read, two struck don'ts, digits typed in, item found, fallback chip),
`trolleyscan` (scan line sweeps a loaded trolley; the bottom tray is missed until asked), `scanpath`
(top-down lane: rushed path vs one straight line, plus a glass wipe) and `barcoderecap` (rules appear as a
barcode's digit groups, then a laser sweep and beep), and the payment devices (`src/scenes/Pay.tsx`):
`mismatch` (what the customer paid on a phone vs the mode printed on the bill, ≠, gap pills), `tender`
(POS payment screen: total, Cash/Card/UPI tiles, rule pill, split row, the opening question), `cardterminal`
(card machine: amount typed, card in sight with tap waves, machine turns to the customer for the PIN, a
struck "PIN bata dijiye?", approved + charge slip, decline chip), `upipay` (store QR → customer's phone:
scan, store name + amount checked, PIN "customer khud", paid → soundbox "received" + POS chip),
`reconcile` (closing board per mode: POS vs actual, a wrong tender shows −/+ gaps until the mode chip
switches and the rows match) and `keyrecap` (recap as a POS keypad: rule keys press in turn, then ENTER),
and the UPI-check devices (`src/scenes/Upi.tsx`): `twoscreens` (customer's "Successful" phone stamped PROOF
NAHI, trap tags, the store's silent soundbox), `merchantcheck` (store-device chips, a merchant-app payment
card with amount / status / time ringed as each is checked, a "nothing came" rule; a device with `hint: true`
draws as a dashed, muted chip, e.g. the soundbox, which is only a hint, never proof), `pinflow` (receiving
needs no PIN or approval vs a UPI PIN / fingerprint approval sends money out; an approve request on the store
phone with Approve struck, optional `request.note` for a fake "Receive" note),
`pendinghold` (POS bill with a spinning PENDING pill and a HOLD stamp, a polite line, check-before-retry, a
double debit, manager chip) and `stamprecap` (recap lines tick on a bill, then a CONFIRMED stamp lands),
and the cash devices (`src/scenes/Cash.tsx`; notes and coins stay stylised: colour + denomination, not real
proportions, no portrait or bank text, no ₹2000): `notedrop` (overhead open drawer: the customer's note slides
straight into its slot, change goes back, then claim / reply bubbles, `?` rings on look-alike slots, a manager
chip and a `rule` pill), `steprail` (five-step rail; panels for say-aloud bubbles, the note on the cashier-side
change tray with the drawer struck, and the POS cash tender typed with change), `countup` (count-up ladder from
`bill` to `paid`: hops with denomination chips, running total, change laid out coins first, POS match, order
chips, an ask bubble, then the note drops into the drawer and it shuts; optional mini `rail`), `onedeal` (one
transaction at a time: requests shake against Len-den 1, a hold chip, a POORA stamp, the request moves to
Len-den 2; restart and manager chips) and `coinrecap` (recap words on coins that drop into a row, then a banner),
and the note-check devices (`src/scenes/NoteCheck.tsx`; banknotes are only ever a labelled diagram card:
3:2-ish, "DIAGRAM · ASLI NOTE NAHI", no portrait, emblem, bank text or serial numbers): `wrongways` (two wrong
reactions struck, then the right way as three check tiles), `notecheck` (one diagram card checked three ways
in turn: `feel` ripples and a fingertip over raised zones, `light` backlight reveals watermark, continuous thread
and the see-through numeral, `tilt` rocks the card in 3D while thread and corner numeral shift green to blue;
zones ring and number as named), `mythflip` (rule bar with three ticks and a machine chip, then cards flip;
`front` / `back` set the labels), `suspectflow` (never-do list, law line, the polite request, supervisor, a
`hold` chip for the note meanwhile, store SOP) and `posterrecap` (recap as a pinned counter poster),
and the offer devices (`src/scenes/Offer.tsx`; no real brands, coupons or bank offers): `stakes` (a bill with the
missed offer line, then an order amount counting up with chips; `big.dec` sets the final decimals), `billbuild`
(role chain chips, then a POS bill that fills as items scan; `skip` drops the free item into a bag with flags until
it is scanned, then the offer line and a FREE ring), `couponcheck` (app coupon on a phone, code scanned into the
POS field, a typed amount struck, the reject message, reason chips with `hitIndex`), `forkpath` (sign ≠ POS, blocked
roads with barriers, the supervisor road and `after` chips), `auditlog` (POS log rows typed against the login, a
lock rule card and a shield card), `savingsay` (the saving said aloud with the customer display; `paid` pill, then
the receipt with the offer line ringed, since the receipt only exists after payment) and `couponrecap` (recap on a
perforated coupon: header stub, numbered stubs tick, stamp),
and `refundroute` (`src/scenes/Returns.tsx`: the original bill stamped RETURN, then refund routes back to the paying mode;
`ok: false` strikes a route, plus a store-policy `note`; checklist items now take `delay`/`w` cues),
and the void devices (`src/scenes/Void.tsx`): `voidpos` (POS bill before payment: a `flag` chip on the duplicate
line, `steps` badges (use `num`, not `n`, which align reads as a word occurrence), the told-the-customer `say` card, a
reason menu per void between `select` and `done`, the line struck VOID with its reason (it stays on screen, logged),
the total counting down, a store-policy `note` and a mini customer `display`) and `voidtime` (the bill's stages on a rail
with a red payment `gate`, a BILL token moving by `marks`, and before/after cards: cashier fixes vs supervisor + store
policy),
and `recap` (`variant: "ink"` poster with `chips`, or the default price tag).
Optional cues that may be absent must be guarded (`Number.isFinite`) before
they reach `spring`.

**Documentary mode (owner rule: the default style for new lessons from course 4 topic 11 on; scenes show what the voice is saying, line by line).** `"mode": "doc"` in lesson.json switches the
lesson to a documentary look: `docshot` scenes (full-bleed illustration with film framing:
`visual.zoom`/`focusY`/first-beat `camera`, a slow `push`, optional `grade`, `tag`, `stamp`,
`lowerThird`, and overlays `meter`, `talk`, `notes`; `reel` overrides the framing for 9:16),
`chapter` title cards and `doccard` text cards, under letterbox, grain, vignette, a small logo and
plain subtitles. Keep it to the logo intro/outro and the © line. Also: `stepcard` (a method as a
numbered rail (more than five steps, or four or more longer than 16 characters: a vertical list in landscape too, and a smaller one on reels): `reveal` cues light each step, `active` makes it a chapter card for that step),
`docinsert` (macro close-up on a counter: `compare` bill vs shelf tag with ringed prices and a
difference badge, or `swap` old tag off / corrected tag on / team note), and on `docshot` a
`tracker` (small step rail; `steps` gives one cue per label so it lights as the voice names each step) and `freeze` (the shot stops and greys; `callouts` ring points given as
frame fractions, `rx`/`ry`/`rside` for the reel), `levels` on `docshot` (live voice waveforms per
person, loudness from `env` keyframes), `docredact` (bad line typed, redacted, better line under it),
`docsplit` (same moment two ways, Galat/Sahi halves with focus cues; stacked on reels) and `doctrio`
(three tools as big words with icon badges), `slate` (clapperboard "Take 1/Take 2" card), `rewind` on
`docshot` (the shot runs backwards at 3x under a VHS look) and `docbuild` (a model sentence assembled part
by part with labels), `docmemo` (pinned notice close-up: highlighter `marks` with margin notes,
`stickies` for a recap), `docstat` (research bars growing to their values) and `options` on `docshot`
(cards slide in beside the shot; `pick` lights the chosen one), `docbox` (overhead macro of an open
shoebox: size on each insole ringed, `7 ≠ 8` / `7 = 7` badge), `docpass` (a "Galti" chip hops to each
excuse station; `own` brings it home in lime), `docpodium` (research ranking as a podium), `docledger`
(what the customer lost vs what the store gave back over a balance beam; `extra` = overdoing it barely
moves it), `docsop` (laminated counter SOP: a new step slides in with a NAYA stamp), `doccontact` (recap as
a film contact sheet, frames circled in grease pencil), and on `docshot` a `clock` (stopwatch) and
`trip` (customer's home→store trips), `docpanel` (alarm panel: a lamp + toggle per sign, a green
"handle it yourself" lamp), `docecho` (the customer's story repeated as stacked echoes, ×n badge, a
survey number), `docradio` (walkie-talkie close-up: LCD channel, TX/RX lights, radio log), `dochandover`
(handover slip filled row by row, passed to the manager's chip; `stay` and a "0 times repeated"
counter), `docflow` (decision flowchart recap), `docqueue` (top-down checkout lanes as rows of dots: a
lane opens, the wrong move (back of the line rushes) then the right move (front goes, rest step up)),
`dochourglass` (what makes a wait feel long vs short, pair by pair) and `docreceipt` (a POS receipt
printing the recap with a total; `printer` relabels the printer head), `docphone` (phone close-up: `message` thread (a line with `photo: true` carries photo thumbnails), `call` screen with live
transcript, `reminder`, or `camera` (viewfinder on a dented carton; each line is one photo, flash and thumbnail on its cue, framing moves closer shot by shot); a `side` card ticks points off), `docaxis` (trust scale with pins and a bracket)
and `docweek` (week planner recap), `doctally` (day-end closing sheet on a clipboard: per mode the POS figure and the counted
figure, a `check` cue gives a lime "Mila" tick or a red gap pill; `sign` draws two signatures and `seal` stamps it), `docroute` (top-down store plan: the walk route draws stop by stop
from the entrance, a status chip per stop (`ok` / `fixed` / `note`) and a clock with each stop's `time`), `docswitch` (the store's switch plate:
one rocker per system, labelled on cue, flipped ON with a lit LED by `on`, then a status chip), `docboard` (huddle whiteboard: rows written in marker
on cue, key in a marker colour, optional `ring` and `tick`; keep it to 5 rows), `dochours` (back-office tablet: hourly footfall bars, then a lime
`peak` band, an amber hatched `prep` window and a red `now` line on cue), `docfifo` (FIFO/FEFO: one shelf lane from the side, customer side left; `units` are dated packs (`old` / `new` / `exp` tones) and each `state` sets their `order` front→back ('' leaves a gap) or lifts them `out` above the shelf, easing between states; `flags` pills; or `pack`: one pack close-up with MFG and EXP lines ringed on cue, `pao` adds the open-jar 12M symbol with a label, `smudged` blurs the expiry date; `minMark` draws a dashed min-level line after that slot; lanes up to ~12 units auto-shrink to fit), `docplan` (backroom from above, blueprint style: `zones` fill in on cue (x/y/w/h fractions; `w` is the width, so cue a zone or rack by a voice word through its `on: {at, w}`, never a top-level `w`), `racks` with codes, `pick` opens a rack into numbered shelves with a callout (A-2 …), an `aisle` that can be `blocked` with cartons and a red X, an `exit` sign), `docplano` (a planogram sheet beside the real shelf: `sheet` {bay, version, date, shelves of blocks with name / code / facings}; `reads` ring the header, a shelf number or a block with a label; `fill` stocks the empty shelf in the sheet's order (top shelf first, left to right); `actual` is what's on the shelf now, `checks` marks each item ok / swap / facings / missing and `fix` turns it into the sheet's layout; `view: "sheet"` shows the sheet alone; `flags` sit under the frame), `doczones` (shelf height zones on one gondola, 0–7 ft with a ft ruler: four `zones` top to bottom (stretch, eye, touch, stoop) whose labels fade in on `on` (an empty `name` hides a zone's label); `spot` lights one band and dims the rest (zone −1 clears); `items` stand on their zone's shelf (`qty` facings, `kind` box / bag / bottle / jar, `tag` pill, `on` to appear), `bad` rings one red with a label and `move` carries it to another zone; `people` add an adult (~5 ft eye line) or a child (~3 ft) with a dashed eye line across the shelf; `flags` sit under the frame), `doccolour` (a detailed colour-blocked apparel wall in `src/scenes/Colour.tsx`: lit bay with two shelves of shaded folded polo stacks over a chrome rail of side-hung polos, one column per `cols` entry (`group` marks neutrals / prints, `pattern: "check"`); `mixed` + `sort` fly every piece from a jumbled wall into its column; `blocks` tints and labels the columns; `groups` bracket runs of columns under the wall (keys `first` / `last`, never `from`); `gradient` light→dark bar; `eye` the customer's eye path across; `spot` dims all but some columns; `sizes` tags one column; `wrong` hangs a piece in the wrong block until `fix`; `empty` clears a column until `refill`), `docstorefront` (a detailed mall storefront in `src/scenes/Storefront.tsx`, drawn in a 1600×700 space: lit fascia sign, a window with a spotlight track and an entrance doorway looking into the store. `window: "messy"` (crowded rail, crooked old sale posters, smudged glass, a dead spot) until `fix`, else a festive three-mannequin set (dress, kurta with dupatta on a plinth, nehru jacket) on a marigold backdrop with one offer card (`theme`, `offerDate`); overlays `triangle`, `focal`, `eyeline`, `wipe` (glass clean), `lights`; `door: "blocked"` with cartons and a trolley until `clear`, then the empty `zone` just inside and a display `table`; `walkers` shoppers pass and after `stop` two pause at the window and one walks in; `focus` / `camera` frame `all`, `window` or `door`; `callouts` pin labels at x / y with the pill at tx / ty, fractions of the facade), `docmannequin` (a styling studio with one large, detailed mannequin in `src/scenes/MannequinStudio.tsx`: `look` colours per part (churidar `bottom`, kurta `top` with `trim`, dupatta `layer`, juttis `shoes`, potli `bag`); `has` parts are on from the start, `wear` drops parts in on cue; `issues` creases / baggy / tag fixed by `fixes` (creases = a steamer sweep); `clip` back-clip close-up circle; `handle` rings body and stand and crosses head and arms; side card of look `cards` with `stock` (sizes or "none" on `stockOn`) or ticking `checks`), `docrecap` (the recap whiteboard, see the owner rule above: `title`, red `sub`, `rows` {text, color, star} written on cue and ticked), `docsigns` (offer signage on a detailed personal-care bay in `src/scenes/Signs.tsx`: shelf 0 shampoo, 1 soap, 2 face wash, `slot` 0..1; `signs` are `talker` cards at the shelf edge, `wobbler` discs or the `header` board; `problem` far / cover / expired / handwritten / torn / extra is ringed on `mark` and fixed on `fix` (`fixTo`, `fixText` / `fixSub`, `remove`); `pos` card compares sign and billing price, `match` turns it green), `docwindow` (VM: one or two storefronts seen from the mall corridor: `messy` (dim, jumbled garments, old torn SALE sign) or `neat` (lit window, mannequin in a full look, rail and stack in colour order, NEW FESTIVE poster); `fix` turns a messy front neat on cue; `walkers` shoppers cross the corridor and after `stopAt` some turn into that store; `callouts` pin lime / red labels at x / y fractions of a front), `doctransfer` (stock leaving one place for another: `src` and `dst` cards (never `from`/`to`: `from` is the scene's start line) with optional `stock` counters that tick on `srcCount` / `dstCount`, a carton that travels the dashed route on `move` and lands short of the card on `move.arrive`, `docs` chips riding on it, status `chips` pinned to `src`, `dst` or the `path`), `doccount` (cycle-count sheet on a clipboard: per row location `parts` (`qty`, not `n`) pop in and add up into the count cell, `blind` masks the system column until `reveal`, `variance` pills show count − system, a second person's `recount` (`qty`, `by`); a `reasons` card beside it whose one `found` turns lime, and an `approve` stamp), `docmrp` (MRP and shelf tags: `view: "pack"` is a pack's back label with `mrpRing` / `taxRing` on the MRP and "incl. of all taxes" lines, an optional `scale` price bar (₹0 to past the MRP: `low` allowed zone, `high` never zone, a `pin` for the selling price) and a `sticker` that slides over the MRP, is struck on `strike` and moves off the pack on `move`; `view: "tag"` is a shelf price tag whose `rows` (`s` / `m` / `xl`) ring on cue, with an `offer` validity band; `flags` pills), `docface` (a shelf bay front-on for facing: per row `skus` with `qty`; `back` packs sit small and dark until `pull` brings them to the edge (top row first, left to right), `turned` packs show their plain side until `turn`, a row `stray` flies to the GO-BACK basket on `goback` and a `damaged` pack to the DAMAGE tray on `damage`, the row closing up; `crooked` price tags straighten on `tags`; `count` numbers one product's facings and dims the rest; `sweep` draws the working order row by row; `empty` slots plus `cover` slide the wrong product in until its `strike`; `flags` pills sit in a right column (reel: the last two at the top)), `docshelf` (one shelf front-on: shoeboxes with UK size labels, `blank` boxes turn their label out on `flip`, `swap` trades two into size order, `flags` pin a pill over a box, a shelf-edge location `tag`), `docchallan` (the vendor's delivery challan close-up: header and item lines, the receiver's `remark` handwritten line by line, two `signs` drawn on cue (`second` = seconds to the second one), a red `stamp` such as "RECEIVED SUBJECT TO REMARKS"), `docmatch` (documents side by side: column cards (PO / invoice / counted goods / GRN) rise on cue, item rows fill across, a status pill per row (`ok`, `short`, `extra`, `diff`) rings the cells listed in `ring`, a ribbon `badge`, a sticky `note`; 2–4 columns), `dockeys` (back office: `safe` = cash bag drops in, door swings shut with the dial spinning, an empty till drawer chip; `keys` = wall key cabinet, keys hang on cue and `out` lifts one away, `holders` chip, a `register` written cell by cell with `~` for a signature, red `never` pills), and on `docshot` `promise` (a hanging WADA tag) and `flags` (warning pills; `meter.reelTop` moves the
meter on reels, `meter.hideValue` hides its number when it would read as a real measurement). Reel lower
thirds sit at the top under the stamp; `lowerThird.side: "right"` keeps a landscape card off the
customer. A third person can walk in: `manager` on beats and `cast.manager` (a castable associate shown
in a blazer via `managerLook`). Any regular device (`drawer`, `calc` …) can sit in a doc lesson: it is shown as a paper insert on the
stage. The `cashdesk`, `fashion`, `trialroom` and `gadget` sets draw a `manager` too (and `cast.customer` can be a
second associate, e.g. for a team huddle); with a `tracker`, `flags` sit below it. Vary the devices from one doc lesson
to the next. If the narrator runs sentences
together, set line start/end from the forced-alignment words (retime splits on pauses only).

Every scene should carry a visual. Use the illustration engine
(`videos/src/illustrations/`): `story` scenes, or `visual` on `hook` and
`points` scenes. Sets: `store` (glass entrance, folding table, garment rack
with price tag) and `mall` (storefronts, `measure` marker). Actors:
`associate` (ink uniform, lime lanyard, name badge) and `customer`, with `x`,
`look`, `mouth`, `arms` (down, fold, wave, open, bag, bill, explain, emphasis, clasp; **owner rule: talking
characters use the calm clasp gesture**, applied automatically when `mouth: talk` with open/down arms), plus `folding`, `bubble` and `camera` beats keyed to
script line ids. **Vary people and places (owner rule): never reuse the same characters or the
same setting in consecutive lessons.** **Non-Muslim characters only (owner rule).** Castable: associates Ritu,
Neha, Priya, Rohit, Vikram, Harpreet; customers Meera, Anjali, Sneha, Kavita, Nikhil, Arjun,
Sharma ji; premium clients for luxury lessons (course 12): Malini (senior, emerald silk, pearls), Tanvi (camel blazer),
Devika (bride-to-be), Aditya (navy suit), Mehra ji (ivory kurta), Varun (charcoal jacket), with `necklace`, `pocketSquare`
and `handbag` (gold clasp) in `PersonStyle`; sheet: `npx remotion still PremiumChart out/premium-clients-chart.png`. Farhan, Aman, Sara and Rahul are retired (kept in `cast.ts` only so older lessons
render); never cast them or use those names in a script. The character chart (`npx remotion still CastChart out/cast-chart.png
--props='{"variant":"soft","label":"..."}'`) shows the cast, expressions and poses; the drawing
style for every scene is `PERSON_VARIANT` in `cast.ts`: the owner chose `soft` (soft flat).
**In-set branding (owner rule): every set carries framed Delhi School of Retail wall posters**
(`STORE_BRANDING = 'poster'` in `src/illustrations/branding.ts`; spots per set in `BRAND_SLOTS` in
`Illustration.tsx`). When you add a set, give it at least one free wall spot and check it in a still. Pick a cast per visual
(`"cast": {"associate": "aman", "customer": "rahul"}`, names in
`videos/src/illustrations/cast.ts`), a set (`store` fashion, `footwear`,
`supermarket`, `electronics`, `trialroom` (with `trialOpen`), `luggage`, `appliances`, `optical`, `billing` (POS counter + queue), `helpdesk` (help/returns desk), `ethnic` (wedding wear: mannequins, alteration counter, seating
corner, background shoppers), `whitegoods` (washing machines, fridges, delivery desk), `fashion` (rack, wall cubbies, exchange
counter, policy board), `beauty` (department-store beauty counter: tester table, lit skin-care wall,
glass counter with mirror, staff-room door), `checkout` (hypermarket tills with numbered lane lights,
a queue of shoppers, impulse rack; `laneOpen` lights lane 3, `queue` sets the shoppers ahead, and it draws a `manager` too), `eyewear`
(eye-test corner, frame wall, ready-for-pickup shelf, order desk with phone; `arms: "phone"` puts a phone
to the ear), `cashdesk` (brand-store cash desk: card machine, UPI QR standee, soundbox, receipt printer and
POS monitor, bag shelf, wall clock; `clock` sets the time, `alerts` pins red warning pills with leader lines
to the drawer / printer / card machine, `printing` raises a receipt from the printer and `tear` removes it;
use `zoom: 1.2, focusY: 525` and a first-beat `camera: 860` so the reel frames both people), `scanlane` (hypermarket
checkout from the side: belt with groceries, flatbed scanner and tower, POS, bagging shelf, lane pole;
`trolley` adds the customer's loaded trolley in front of the bagging shelf and `lowerRing` circles its
bottom tray; cashier at 1060, customer at 1560), the `billing` set also takes `queue: 0` (no shoppers, e.g. at closing) and a `manager`, `sale` (apparel store on a
sale day: SEASON SALE sign, tee table with an offer standee (`offer: {text, sub}`), SALE rack, BILLING counter with a
customer display (`screen` states: `lines`, `total`, `save` pill) and folded tees (`items` states: `{n}`); cashier at
1540, customer at 1130; `zoom: 1.2, focusY: 525`, `reel: {zoom: 1.15, camera: 1330}`; the customer can hold a phone
with a coupon, `arms: "coupon"`), `backroom` (stockroom receiving bay; `backroomKind: "footwear"` fills the racks with shoeboxes, `rackLabels` adds bay signs (A MEN, B WOMEN) and shelf numbers, `messy` strews boxes on the floor and jumbles the racks from its cue (`messy.clean` tidies it); `backroomKind: "appliance"` swaps in white appliance boxes on a pallet with a crushed corner for `torn`, and a different `wall` tint makes it read as another store: roller door open to the vendor's van, `cartons` stacked on the floor (`torn` adds a torn one), a receiving table that the associate stands behind (associate ~1180, delivery person in the customer slot ~470–880), `openBox` puts a cut-open carton on the table, steel racks of stock; `zoom: 1.0, focusY: 460` keeps speech bubbles inside the frame), `shopfront` (a shop seen from the mall corridor at night: lit glass front, rolling shutter; `shutter` is a list of states (0 up, 1 shut; the first is the start, later ones ease over 1.6 s), `lightsOff` and `padlock` cues; actors stand outside, ~700–1100; use `zoom: 0.8, focusY: 430`, reel `zoom: 0.8, camera: 900`), `homeware` (home & kitchen store: crockery wall, pendant lamps, wooden till desk with a cashier-side change
tray, a customer pole display and the POS monitor; `tray` lists what lies in the tray state by state, `pole`
sets the display text state by state; cashier at 1160, customer at ~600; use `zoom: 1.2, focusY: 525`,
`reel: {zoom: 1.15, camera: 900}`), `gadget` (electronics
accessories store: headphone pegboard, the cash desk, BILLING sign; `soundSay` makes the soundbox announce a
payment in a lime pill; `appCard` (any set) pops the store's merchant-app confirmation into the stage corner
and dims the soundbox pill, since the app is the proof and the sound only a hint; cashier at 1160, customer at 690; `arms: "show"` holds a phone out with a payment
screen), `sports` (sneaker wall, fitting poufs + foot measure, shoebox shelf behind the
billing/exchange counter, stock-room door; associate can carry a shoebox with `arms: "box"`), `boutique` (luxury watch boutique for course 12: seating corner with armchairs and a water tray, lit wall
niches of watches under pendant lamps, a glass display counter on dark wood (`watchTray: n` puts n watches on a velvet
tray), a PRIVATE VIEWING door; associate behind the counter at 1260, client at ~880; landscape `zoom: 1.1, focusY: 450`
for shots with bubbles, reel `{zoom: 0.72, camera: 1070}`), `plate` (owner request: a background for every retail format; `plate: '<id>'` picks one of 53 store recipes in
`src/illustrations/Plates.tsx`: apparel, accessories, luxury, beauty, electronics, grocery, food, home, health, leisure and
formats such as department or convenience store; each has wall/floor tints, front counters drawn over the associate, and
the usual associate/customer spots; catalogue `npm run plates` → `out/backgrounds/sheet.png` + one PNG per plate (set A,
one warm cream look); set B (owner: "all has same colortone") adds `plateArt`: `'auto'` gives each store its own art
direction from `ART_FOR`, or name one of `noir`, `industrial`, `terracotta`, `fresh`, `pastel`, `tech`, `nordic`,
`heritage`, `bold` to put any plate in that look (wall, ceiling, floor and fixture finishes change; layout and spots stay);
omit it for set A; catalogue `npm run plates -- b` → `out/backgrounds-b/`; keep one look per lesson; prefer
a dedicated set when the lesson needs props that change on cues), `grocery` (billing exit + Aisle 4 with
shelf-edge labels; `price` sets the readable tag; `shelfGap` {label, refill cue} empties a bottom-row slot and fills it back on cue), `mall`), and optionally `wall` for a tint. Use the
associate's name in the script to match the cast. When a lesson needs a new place (POS counter, trial room,
stockroom, supermarket aisle), add a set and fixtures in the same flat style,
not stock clip-art. Use `"snap": true` on an actor's first beat to place them
without a walk-in. Any `visual` can take `reel: {zoom, camera, focusY}`, a framing override used only for
square and portrait frames (the reel), so a wide set can be framed separately for 9:16.

### Team Q&A ending (multi-voice, lip-synced)

`huddle` (`src/scenes/Huddle.tsx`) is a staff Q&A in the store: a trainer (a cast member in a blazer) and up to four
associates, each with their own voice, with cuts between a wide, close-ups (`cu` with `q` for the question or `a` for
the answer), a `group` shot and `demo` inserts (any `visual`, plus ticking `chips`). Model: `pehle-10-second-sawaal`.

1. Write `public/lessons/<slug>/dialogue.json`: `base` (an existing lesson the Q&A is added to), `lines` (`who`, `take`,
   `text`, `gap`, `to`, `gest`, and `words` = the service's word times), `swap` (a narrator line now spoken by a
   character), `scenes`, and `fix` for small corrections to the base scenes.
2. One ElevenLabs take per speaker in `takes/<name>.mp3` (`narrator.mp3` = the base lesson's voiceover).
3. `python3 scripts/dialogue.py <slug>` (needs numpy) builds `voiceover.mp3` and `lesson.json`: timing, captions, cues and mouth shapes.
   No paid lip-sync: shapes come from the spoken vowels and the loudness of the voice.

`"alive": true` in lesson.json makes every character blink, breathe, turn and lip-sync; lessons without it render as before.
Extra gestures for it: `raise` (hand up), `chest` (hand on chest), `invite` (open hand to the group).

### Acted lessons ("Your First Week in a Store")

Course script: the owner's PDF (8 lessons, 4 quick checks). Ravi in the script is **Rohit**; Neha is the senior. Model: `day-1-walk-in-ready`.

- `film` (`src/scenes/Film.tsx`): actors, camera, moving props and overlays on cue lists. Sets `street` (outside the store,
  sliding door, wall clock), `staff` (lockers), `home`, `floor`. Overlays: `bubble`, `chips`, `list` (numbered questions),
  `diary`, `words`, `stamp`, `clock`, `name`, `label`.
- `src/scenes/FirstWeek.tsx`: `shiftclock`, `packbag`, `dresscode`, and `homework` (the "Aaj ka kaam" end card, a diary page).
- Arms added for it: `namaste`, `text` / `reach` with `item: "phone"`, `write` (diary and pen). Styles: `rohitday1`, `rohitin`, `guard`, `maa`.
- `dialogue.json` without `base` is a whole lesson. Give each line `say` (Devanagari, word for word as voiced) and put the word
  times in `takes/<name>.words.json`; `tempo` slows a take without changing pitch (0.92 for the narrator, as the owner's notes ask).
  Lines are cut at the real silence between words. After building, transcribe `voiceover.mp3`: a doubled word means a bad cut.
- The owner's scripts for this course end on a teaser for the next lesson, so it is kept here (elsewhere the no-teaser rule stands).

### Full screen, no running subtitles (owner rules, from lesson 3 of "Your First Week in a Store")

- **The animation fills the whole frame.** `"full": true` in the lesson: no card, no paper margin, hard cuts, only a small logo pill
  on top and the © line. Tell the lesson as `film` scenes from end to end; draw boards, tags, screens and diary pages as full-frame
  close-ups (`src/scenes/FullSets.tsx`: `mart`, `cartons`, `tag`, `pos`, `shelf`, `roster`, `diary`), not as cards on a background.
- **No subtitles.** `"subtitles": false`. Put a word on screen only when it is difficult or long (SKU, POS, FIFO, planogram, an
  abbreviation's full form) with the `term` overlay, for as long as it is being explained. Words that are already in the picture
  (on the diary page, the roster, the tag) don't need one.
- Keep faces clear of overlays and of the logo pill (top left) and clock (top right). Model: `ten-words`.
- `dialogue.json` extras: `same` plays an earlier recording again (`first: n` breaks it off after n words), `rate` changes one line's
  speed. `diary` pages take a `hand` (`a`, `b`, `neha`, `rohit`), so different people's writing looks different. Scores share
  `scripts/scores/kit.py`.

### Good vocabulary (owner rule, from lesson 6 of "Your First Week in a Store")

Use the correct, professional retail word, even where the owner's course PDF is more casual. The learner should pick up the word
they will need at work. Read every line for this before recording.

| Don't say | Say |
|---|---|
| back, peeche se | stock room |
| line | queue |
| maal, cheez, saamaan | stock, product, item |
| help karo, sahayata | assist kijiye |
| paisa aa gaya, atak gaya | payment confirm hua, payment pending hai |
| saboot, pramaan | proof |
| jhagda, vivaad | dispute |
| daam | price, MRP |
| khud se haan mat bolo | apni ore se haan ya na mat kahiye |
| wo aadmi, wo aurat | customer (with "the", "thin": respectful form) |

### Mixed Hindi and English, never pure Hindi (owner rule, from lesson 4 of "Billing Without Losses")

The owner's words: "dont use pure hindi, use hindi english mixed". Write the way a good store trainer speaks: Hindi grammar and small everyday
words, English for the working words. "Ek saathi ke saath abhyaas kijiye" is wrong; "Apne colleague ke saath practice kijiye" is right.
This goes with the other rules: still "aap" and "kijiye", still complete sentences, no slang, no double meaning. Read every line once only for this.

| Not this | This |
|---|---|
| saathi, abhyaas | colleague, practice |
| jaanch, jaanchiye | check, check kijiye |
| raashi, samay, antar | amount, time, difference |
| pramaan, vivaad, nuksaan | proof, dispute, loss |
| vaakya, shabd, vinamrata se | line, word, politely |
| anumati, faisla, pratiksha | approval, decision, wait |
| praapt hua, saunpna | receive hua, hand over karna |
| raseed, kamaai, giraftaar | receipt, salary, arrest |
| apraadh, vyakti, ke anusaar | crime, person, ke hisaab se |
| tasveer, chhapaai, syaahi, nishaan | photo, printing, ink, mark |
| hara, neela, baayin or, khaali jagah | green, blue, left side, blank area |

Everyday Hindi stays: paise, note, sahi, galat, pehle, baad, yaad rakhiye, pehchaan, ghar, Maa. Model script: `cash-and-suspect-notes`.

### Real music and sound effects (owner request, from lesson 4)

- Lessons use **ElevenLabs music and effects**, not the code-made score. Music `eleven_music_v2_5` (`duration_seconds`,
  `lyrics_type: instrumental`), effects `eleven_text_to_sound_v3` (one clear sound per prompt, `generations_count: 1`, `loop` for room
  sound). About 38 credits per second of music and 10 per second of effects; a 3-minute lesson costs about 7,500 in all.
- Order music **after** the voice is laid out, one piece per part of the story, in one key with shared instruments. Bring a theme back
  when its person or feeling comes back. Leave the most important moment without music.
- **Order everything with `python3 scripts/elevenlabs.py <slug>`** (from lesson 5). It reads `order.json` in the lesson folder (takes, sfx,
  music), calls the ElevenLabs API directly and writes the files plus exact word times, usually within a minute or two. It never orders a file
  that exists and never repeats a failed order. The key is a network secret for `api.elevenlabs.io` on the owner's cloud environment;
  if calls return 401, ask for it with the credential form, never in chat. The Flows connector is the fallback; it can queue for hours.
- Priya's voice is **Tarini** `FFmp1h1BMl0iVHA0JxrI` (from lesson 7). List what the account can use directly with `GET /v2/voices`; a voice
  found in the connector's library is not always there.
- **A serious subject (lesson 7, harassment):** never draw the person or the act. A shadow on the floor, shaking hands and one plain sentence are
  enough. No music while the character tells it; the warm piece starts when help arrives. End on what to do: write it down, tell someone,
  Internal Committee, 112. Keep legal facts to the owner's script.
  Keep a clear gap between people in these scenes: nobody reaches over, behind or towards the person's face or body.
- Safety sets are in `src/scenes/SafetySets.tsx` (`lift`, `ladder`, `safestore`, `stockroom`, `fire`, `rest`), `road` has a daylight look
  (`fx.noon`), tone `alarm`, overlay `three` (three words to keep), actor key `shake` (trembling hands), items `carton` and `water`.
- Maa's voice is **Usha** `0ZjDCKQAZkSKq2ixUh7h`; Nikhil's is Dishant. Pay sets are in `src/scenes/PaySets.tsx` (`sum`, `salary`, `slip`,
  `jar`, `hospital`, `certificate`). Rohit wears `rohitin` at home; Nikhil's first-day look is `nikhilday1`; `fx.newname` puts a second
  name on the lockers.
- A line that was recorded but isn't wanted stays in `lines` with `"unused": true`, so the rest of its take still matches.
- If Sarvam answers "No credits available", check with ElevenLabs instead: `POST /v1/speech-to-text`, `model_id=scribe_v2`,
  `language_code=hi`. It takes the whole lesson in one file.
- To change a few lines of a finished lesson, record only the new sentences in one small extra take and mark the old lines `unused`.
- Transcribe single short lines too: "Ji Maa" was heard as "Ji waah". Change the wording and record only that line in its own small take.
- **Measure every file that comes back.** One piece of music arrived completely silent. Check the level of music and effects before mixing.
- `scripts/scores/mixkit.py` places files at line and word times (`hit`, `bed`, `tune`, `dip`), ducks music 10 dB under the voice and
  writes `mix.mp3`. In the lesson: `"mixed": true, "music": "lessons/<slug>/mix.mp3", "musicVolume": 1`. Rerun it after any timing change.
- Keep one take under about 500 characters; split a long narrator into `narrator`, `narrator2` and so on.
- New film pieces: sets `kurtas` and `label`, tone `evening`, item `kurta`, overlays `call`, `timer`, `say` (the one line to learn by
  heart), `never` (answers held back, struck through), `lids` (seeing through someone's eyes), and `k`/`y` keys to come at the camera.
  Model: `first-customer`.

### Style decisions so far

- A painted, angular character style was tried and rejected by the owner ("looks terrible"). Don't bring it back.
- The owner wants the videos to feel **premium** to retail employees. Audit of lessons 3 to 8: about two thirds of the screen time shows people
  and one third shows the work itself (tag, slip, shelf, bill). The object close-ups are the best-looking shots.

- **3D is the style (owner approved after two samples: "Go ahead build the full suite and then build 1st video").** See the next section.
- The course being made is "Billing Without Losses" (8 lessons, about 29 min; owner's outline, the scripts are ours). Lesson 1: `open-the-counter`.

### 3D lessons (owner approved; from lesson 1 of "Billing Without Losses")

Everything on screen is 3D: products and hands close up, the store, and the cast sculpted from their original drawings. Model: `open-the-counter`.

1. **Voices first**, as always: `dialogue.json`, `order.json`, `scripts/elevenlabs.py`, `scripts/dialogue.py`. `"radio": true` on a line makes a small speaker's voice.
2. **Pictures the camera reads** (sheet, screens, phone, QR): one `kit/tex-<slug>.mjs` per lesson. First `node labels.mjs; node poster.mjs; node kit/tex-cast.mjs`.
   QR codes are samples that say so; notes are plain drawings, never copies of real ones; no logos of real payment apps.
3. **Shots**: one function per camera set-up in `kit/<lesson>.py` (model `open_counter.py`), using `kit/people.py` (14 people, hair, clothes, `POSE`, hand
   shapes `HP`, `aim`, `inhand`), `kit/sets.py` (`behind`, `storefloor`, `counter`, `qr_stand`, `sound_box`, `pos`, `printer`, `scanner`, `notes`, `phone`,
   `pen`, `handrig`) and `kit/camera.py` (`Shot`: `background`, `person`, `thing`, `state`, `seq`; `MOOD`). Needs Python 3.13 with `bpy` and `scikit-image` in its own venv.
   Always run `draft` for every shot first (about 15 s each, four at a time), look at all of them, then `full` in the background: about 1 hour for 22 set-ups.
   A `thing` that slides is rendered where its arm shows most (furthest from the edge it enters by), so moving it never shows a cut arm; then run
   `kit/softshadow.py <shot> <name>` on hands with a shadow. `peelseq` is for real movement on its own (30 frames, 1.5 s). Two shots at a time, two threads each.
   The store's own payment app is `tablet` in `kit/sets.py`. A cheat in a story is only ever a hand and a voice, never one of the cast.
   Notes: the ₹500 teaching note (`tex-cash-and-suspect-notes.mjs`, `bn()` in `cash_notes.py`) is a drawing marked SAMPLE; never put a finger or a number on Gandhi ji's face.
   `BODY=1` with a person's name renders only that body again (about 40 s), for a changed prop in the hand. `softshadow.py` needs the kit's own Python.
   A hand never moves past the place it was photographed, away from its own edge (no negative `x` for an arm from the right): the arm would end in a straight cut. Check moving hands in a strip of frames, not in one still.
   The card machine is `edc` in `kit/sets.py`. `kit/cctv.py <shot folder>` turns a finished picture into a security recording: show a scene once in colour, then again as the recording.
   Every amount on every screen must fit its scene: check the billing screen behind people too.
   Before any render: `python3 scripts/three-d/checkparts.py public/lessons/<slug>/lesson.json <shot folder>` finds a picture the edit asks for that does not exist.
   When a thing is put down or picked up: list `thing` before the `state` that shows it standing there (or it is photographed twice), give that `state` every object so its shadow has no edge, and put the state before the hand in the edit.
4. **Edit**: a `shots` scene in `dialogue.json` (`src/scenes/Shots.tsx`): cuts, taps, ticks, moods and gestures each hang on a word. A set-up can be used many times.
   Copy the finished shot folders to `public/lessons/<slug>/3d/` (not in git) before rendering.
5. About 60% of the time shows the job through the employee's eyes, the rest shows faces. Lime only marks where to look.

Lesson 2 (`same-order-every-bill`, `kit/same_order.py`) adds two counters with a queue of full-length people (`hall`, `crowd`), the oil bottle, folded kurta, packs,
order card and paper bag (its front is a separate piece, so things go in behind it), and `num` items that count things on the counter. Shots of one lesson can be
copied to the next (`rohit`, `harpreet`). Someone who arrives later must not leave a shadow before: `state('before', …)` with `s.gone`.

Listen for words that lose their last soft sound (beep, cup, lot): give the line `"more": 0.25`, and never put an effect on top of the word it illustrates; let it answer just after.

Learned the hard way: whose hand is it? Each person acts with their own hand (Rohit's watch, Neha's bangle), above all when two people must sign; nothing may pass through anything (leave a gap, bring the arm from the viewer's side); things held up to the camera are rendered sharp
(`sharp=True`); a closed mouth always has a mood, never a flat line; the hair's inner layer must stay clear of the mouth; the © line must not touch a price tag.

### Detailed characters (owner request, after lesson 8 of "Your First Week in a Store")

`"people": "detailed"` in lesson.json draws everyone with `src/illustrations/PersonRich.tsx` instead of the simple figure in `Person.tsx`.
Lessons without it keep the simple drawing, pixel for pixel.

- **Face and hair stay as they were from the front (owner rule).** Extra detail appears only when someone turns to the side: ear, jaw, nose,
  the hair behind the ear, the arm of the glasses, a ponytail that trails. Don't add clips, flowers, strands or new eyes.
- **The head stays calm while talking (owner rule).** Nod at most ±0.4 units, tilt at most ±0.7°, slower than once a second, easing in and
  out with the line (`talkAmt`). Life comes from the mouth, eyes and hands, not from the head.
- Sloping shoulders; hands with fingers, thumbs and nails; cloth with folds, collars, prints, borders, bangles, watches; name on the ID card.
  Per person extras go in `rich: { … }` in `cast.ts`, which the simple drawing ignores.
- Walk: the feet stay planted (stride follows the distance covered), knees bend, arms swing against the legs, cloth and hair follow.
  Above about 345 units a second it becomes a run.
- New `arms`: `count1`, `count2`, `count3`, `thumb`, `stop`, `think`, `welcome`, `hips`. Use them on the word that calls for them.
- `PeopleSheet` (views `compare`, `cast`, `gestures`, `turn`, `walk`) shows every character; look at it after any change to the drawing.

### Complete sentences, no double meaning (owner rule, from lesson 8 of "Your First Week in a Store")

Students must not be able to hear a second meaning in any line. For every line, spoken or on screen:

- **Say the whole sentence**: who does it, to what, and the verb. No bare commands and no clipped replies. "Hilaakar dekhiye" becomes
  "Carton uthaane se pehle uska weight check kijiye." "Aur paise?" becomes "Aur ilaaj ke paise kahan se aayenge?"
- **Avoid verbs that are often twisted when they stand alone**: hilaana, daalna, nikaalna, pakadna, dabaana, ghusna, kholna, lena, dena,
  karna. Use a precise word (check karna, count karna, jama karna, rakhna) and always name the object.
- Read the finished script once only for this, as a joking student would, before ordering voices. Headings, labels and lists on screen may
  stay short, but must be clear by themselves.

### Story first (owner request, from lesson 2 of "Your First Week in a Store")

The owner wants real stories that play with emotion and hold the viewer to the end, not a script with pictures.
Method: the StoryScope paper (arXiv 2604.03136, 61,608 stories) on what human stories do that AI stories don't.
Model: `know-your-store`. For every acted lesson:

1. **Open out of order**, on an object or a moment that makes no sense yet (a shirt on a carton). Say that something is being held back.
2. **One reveal that changes an earlier scene** (he looked at his watch: not angry, late). Two is better (the supervisor already knew).
3. **A flawed hero.** Rohit does something wrong and hides it; the lesson is what he does next. No villains.
4. **A second small story that mirrors the first** (someone once walked with him).
5. **Dialogue over narration**, each speaker in their own voice. Name feelings plainly ("woh darr gaya"); no throbbing hearts or sweat.
6. **Raise the stakes every 20 to 30 seconds.** Flat escalation is the known weakness to fight.
7. **Never state the moral.** End on an image, with something left unknown. Then speak to the viewer directly and give the task.
8. The teaching points live inside the plot: the hero needs each fact at the moment it is given.

Tools: `film` cams can cut to another `set` and take a `tone` (`flash` for the past, `night`, `dim`, `cctv`); `quiet: true` drops cut
whooshes; actors have `only` / `in`, `down` (eyes lowered) and `happy` from -1 (worried) to 1; `slip` is a note that unfolds;
`storemap` draws the store in a diary; `tenseconds` is a real countdown. Write a score to the story (`scripts/scores/<slug>.py`,
rerun after any timing change) and leave true silence at the hardest line.

### Vox style (explainer collage)

When the owner asks for a "Vox-style" video, keep `mode: "doc"` (same header, karaoke captions and ©) and
build every scene from the `vox*` devices in `src/scenes/Vox.tsx`: warm textured paper with fibres, moving
film grain and a vignette; DM Serif Display headlines (`VoxHead`: red kicker + serif line, `hl` part swept
with a yellow highlighter); torn paper cards held with tape; hand-drawn red circles, arrows and notes in
Caveat. Fonts: `public/fonts/DMSerifDisplay.woff2`, `Caveat-Bold.woff2` (OFL), loaded in `Root.tsx`.
Devices: `voxphoto` (a store set shot as a taped print, `notes` circle a point x / y and label it at tx / ty,
fractions of the print, `reel` overrides; `stamp` caption strip; optional `head`), `voxtitle` (big serif
statement line by line with `hl`, then torn `chips`), `voxfold` (T-shirt folded on a board; six `steps` drive
the stages: face down, board, sides in, bottom up, flip, logo circled), `voxstack` (folded stack messy →
standard on `fix`, `extra` pieces over the limit leave; `notes` kinds edge / sizes / height / align),
`voxrail` (rail from the front: `wrong` hooks turn on `hooks`, `sort` into size order, `markers` size
dividers, `spacing` opens a crowded rail; `zoom` close-up whose `fixes` close buttons, straighten the
collar, tuck the tag; `notes` point at an item, `low` from below, `lx` landscape label x), `voxfaceout`
(face-out arm: full `look` in front, `sizes` behind on `backs`), `voxifthen` ("Agar…" cards → sticky note
of what to do), `voxlist` (recap on a ruled notebook page, rows highlighted and ticked). Paper ticks and
whooshes come from `sound.ts` automatically for every cue. First lesson in this style: `folding-hanging`.
Any vox device takes `plain: true` to draw in the house style instead (clean light paper, Bricolage, lime
highlighter, no grain), so the fold, stack, rail and face-out animations work in a normal doc lesson too:
`folding-hanging-doc` is the same lesson and audio in the usual style (the curriculum points to it).
The moving grain makes Vox renders ~100 MB; after `render`, re-encode both MP4s with
`ffmpeg -i in.mp4 -c:v libx264 -crf 27 -preset slow -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4`
(~7–8 MB, audio untouched), then run the audio check.

## Voice

- ElevenLabs connector, model **eleven_v4**, voice **Viraj**
  `FmBhnvP58BK0vz65OOj7` (Energetic & Clear Hindi Narrator).
- Each line in `lesson.json` has `text` (Roman Hinglish caption), `say`
  (Devanagari for the voice), `tag` (audio tag such as warmly or curious),
  and optional `"pauseBefore": "long"`.
- **No "hmm" or throat sounds (owner rule).** The `[clear]` tag is read as
  "clear throat" and `[curious]`/`[sighs]`/`[slowly]` add hums and breaths
  between lines. Use only `confident`, `warmly`, `serious`, `calm` (and no tag
  for neutral lines); `el-prompt` drops anything else and turns "…" into commas.
- `npm run el-prompt -- <slug>` builds the prompt (tags plus [pause] between
  lines). Generate with `creative_generate_speech` and **`generations_count: 1`
  (owner rule: one take only)**; price it first with `estimate_only` and never
  re-run a generation to retry. Download the
  take to `public/lessons/<slug>/voiceover.mp3`.
- **Clean the take before retiming.** Run `creative_transcribe_audio`
  (eleven_scribe_v1) with `connect_from` = the speech node of the take (a
  forced alignment against the prompt: 0 credits; never transcribe an uploaded
  file, that is a paid ASR run), download its `words_download_url`, then
  `npm run clean-voice -- <slug> words.json`. It mutes everything between one
  line's last word and the next line's first word (throat clears, hums,
  breaths) without touching speech.
- **Owner-uploaded takes (no connector):** `npm run retime -- <slug> voiceover.mp3`, then
  `python3 scripts/estimate-words.py <slug> words.json` (word times estimated from the pauses inside each line) and
  `npm run align -- <slug> words.json`, so `w` cues still resolve. Skip `clean-voice` (estimated word ends could clip
  speech) and say in the hand-off that timing is estimated. Then `npm run align -- <slug> words.json` (line windows
  from the words, plus every `w` cue); `npm run retime` is only the fallback when there is no
  words file.

## Course plan

`videos/curriculum/curriculum.json` lists the 10 mini courses and their topics
(category, role, PDF one-pager, review flag, status). Pick topics from it, use
the course `category` as the lesson `course` (header tag), and set the topic's
`status` to `done` when its videos ship. Topics with `review: true` touch safety,
law, money or policy: keep claims general and list them for the owner to check.

## Course hero images

**Always use the owner's set (owner rule): the three `CourseThumb` styles** — `ink`
(ink, dot grid, lime ring), `lime` (lime field, ink tag, logo tile) and `tag` (shelf price
tag hanging from a rail). Course title + category, text only, no characters. Render all
three for a new course and let the owner pick:

    npx remotion still src/index.ts CourseThumb out/<id>-<style>.png \
      --props='{"title":"<course title>","category":"<category>","variant":"ink|lime|tag"}'

(1132×640, 16:9.) Check long titles wrap cleanly. The older `CourseHero`/`KpiHero`
1600×600 designs are retired.

## Steps

1. Topic: take the owner's; if none was given, propose 3 (organised retail) and let them pick.
2. Write `lesson.json` (lines and scenes with visuals), then `npm run estimate -- <slug>`.
3. `npm run storyboard -- <slug>`; check the frames yourself and fix layout issues.
4. Voice (above), retime, then `npm run render -- <slug>` (loudness-normalised to -16 LUFS).
5. Mini ebook (owner rules: like a real ebook, Editorial look, **varied layout per
   topic**, and **always a closing thank-you page** about Delhi School of Retail with
   the website CTA). Write `ebook.json` in the `pages` format (model:
   `daily-store-report`): `cover` (`ink` or `lime`, optional `coverReport` card),
   `title`, `subtitle`, `learn`, `readTime`, then `pages`: 3 content pages, each a
   list of typed blocks — `h`, `h3`, `p`, `story`, `quote`, `tip`, `cards`, `terms`,
   `report` (with `legend`), `formula`, `flow`, `pace`, `table` (with `verdict`),
   `fill`, `quiz` + `answers`, `two`, `checks`, `rule`, `gap`, `dialog`, `numbered`,
   `scenario`, `fab`, `chips`, `worksheet`, `pairs`, `journey`, `tree`, `receipt`,
   `side`, `bars`, `planner`, `ladder` (`fit`, `fitLabel`), `signals` (with `say`) and
   `script` (printable index card: `head`, rows of `tag`/`cue`/`reply`, `foot`),
   `stats` (big numbers, `vs`, `caption`), `versus` (two products, `same`, `diffs`, `verdict`),
   `gauge` (dial + signal `groups`), `spectrum` (`ends`, items with `pos`) `trio` (three techniques with examples),
   `annotated` (one sentence in labelled parts), `consent` (sign-up mock + notes), `verdicts` (Sahi/Galat list),
   `cycle` (ring diagram with notes), `bricks` (habit wall + what breaks it) and `custcard` (printable customer card), `casefile` (case-file dossier), `timelog` (timestamped
   incident log with step chips), `steps4` (2×2 step cards: do, say, avoid) and `pocketcard` (cut-and-fold
   pocket card, front steps + back checklist), `heat` (anger-level ladder: sign + action per level),
   `swapline` (redacted line → better line) and `stance` (top-down Galat/Sahi standing diagram), `takes` (Take 1 vs Take 2 script cards) and `picker`
   (situation → what to say, tagged Shukriya / Maafi + hal), `policymemo` (printed notice with a highlighted
   line and margin note) and `doors` (band vs khula darwaaza phrases), `passmap` (excuses pushing the
   mistake elsewhere → the one owning line), `podium` (research ranking), `ledger` (galti ka hisaab with a
   verdict stamp), `sopcard` (printable SOP card, new step highlighted) and `fixnote` (team note after a mistake), `lamps`
   (escalation signs as coloured lamps with examples), `escflow` (when-to-escalate flowchart), `handoff`
   (three-step warm handover) and `handslip` (printable handover slip), `hourglass` (long vs short waits),
   `lanemap` (wrong vs right move when a till opens) and `queuecard` (printable till card with blanks),
   `weekstrip` (a week, without vs with follow-up), `trustscale`, `callflow` (parts of a delay call) and
   `promiselog` (printable promise register), `countermap` (overhead counter with numbered zones + legend),
   `floatsheet` (printable float count sheet: worked example column, blanks for today, signatures) and
   `opencheck` (cut-out counter-opening checklist in four groups), `screenread` (mock POS screen with
   column callouts and a flagged double-scan row), `lookalike` (look-alike items table: pair, difference,
   action), `barcodeanat` (barcode with the digits highlighted + a no-scan decision flow and "kabhi nahi")
   and `scancard` (printable scanner-side card with four rules), `modecards` (cash / card / UPI cards: steps
   and a "kabhi nahi" line each) and `recontable` (closing board, wrong tender vs right, gaps per mode), `proofsides` (customer side vs store side:
   what is and is not proof), `statusflow` (SUCCESS / PENDING / FAILED: steps and a line each) and `upicard`
   (printable UPI payment check card; `cut` overrides the scissor caption), `twopaths` (wrong vs right path as step chains with an outcome badge),
   `stepstrip` (five step cards: word, what to do, what to say), `countladder` (worked count-up rows from bill to
   note with hop chips, plus blank practice rows), `ifthen` (situation / kya karein / kya kahein table; `say` is optional) and
   `tillcard` (printable cash-counter card: five steps, kabhi nahi, foot line), `threechecks` (three check columns with how-to and points),
   `featureposter` (printable poster: the diagram card with numbered pins plus a legend grouped by check; `pin`
   overrides a pin position), `denomtable` (feature table across denominations), `doubtflow` (numbered steps with
   say / why lines; `tone: "no"` for a never-do step) and `mythbust` (myth vs fact rows), `casebox` (reported cases:
   small amount → big order, what, where), `rolechain` (who does what as linked role cards), `billanat` (dark POS bill
   with numbered callouts and notes), `coupontc` (mock coupon + reason / matlab / aap kya kahein table), `offertypes`
   (offer cards: where it applies, what to check), `redlines` (lock-icon never-do list) and `offercard` (printable
   POS-side card: steps, a mismatch box, a pre-shift checklist); `billanat` lines also take `kind: "void"`
   (struck amount + VOID tag) and `kind: "why"` (italic reason row under a void). Note `q` adds its own quote marks, so don't quote `say` text. Block CSS is global: give new classes a
   block prefix (`fs-ex`, not `ex`), since a bare `.ex` collides with an existing style.
   Covers: `ink`, `lime` or `paper`; rotate them. Pick blocks that suit
   the topic and don't copy the previous ebook's page plan. The thank-you page
   (about DSR, clickable delhischoolofretail.com, QR code; no next-lesson teaser) is
   added automatically, so the book is 5 pages. `npm run ebook -- <slug>`, then check
   every page PNG: nothing may run into the footer. The fixed legacy layout and the
   one-page `npm run pdf` are retired.
6. Spot-check frames against captions, send both MP4s (and the PDF), and commit on the working branch (never `main`, no PR unless asked).

Render env in Claude Code cloud: `REMOTION_BROWSER_EXECUTABLE` set to the headless shell under `/opt/pw-browsers/` (e.g.
`chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`; the version folder changes, so `ls` it), after `npm ci` in `videos/`.

## Related skills

- `remotion-best-practices`: Remotion API guidance (official).
- `sound-effects`: CC0 SFX library and measured mixing; our SFX come from
  its kit (`videos/public/sfx-cc0/`).
