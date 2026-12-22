import { INTRO_S, OUTRO_S } from './brand';
import { bodyStartFrame, lineFrame, sceneWindows } from './timeline';
import type { Lesson } from './types';
import { pointDelay } from './scenes/Points';
import { chatDelay } from './scenes/Chat';
import { COMPARE_GOOD_DELAY } from './scenes/Compare';
import { reportDelay } from './scenes/Report';
import { paceDelay } from './scenes/Pace';
import { flowDelay } from './scenes/Flow';
import { CHECK_TICK, checkDelay } from './scenes/Checklist';
import { treeDelay } from './scenes/Tree';
import { FIX_DELAY } from './scenes/Funnel';
import { receiptDelay } from './scenes/Receipt';
import { waterfallDelay } from './scenes/Waterfall';
import { timelineDelay } from './scenes/Timeline';
import { QUIZ_COUNT } from './scenes/Quiz';
import { tileDelay } from './scenes/Tiles';
import { optionDelay } from './scenes/Options';
import { STAMP_DELAY, stampDelay } from './scenes/Stamps';
import { STRIKE_AFTER } from './scenes/Strike';

export type Cue = { src: string; frame: number; volume: number };

// Places sound effects on the moments the animation already marks:
// whooshes on transitions, pops when a card lands, clicks on list items,
// a soft chime on the recap. Kept low so they never fight the voice.
export function sfxCues(lesson: Lesson, fps: number, totalFrames: number): Cue[] {
  const cues: Cue[] = [];
  const add = (src: string, frame: number, volume: number) => cues.push({ src: `sfx-cc0/${src}.ogg`, frame: Math.max(0, Math.round(frame)), volume });
  const at = (id: string | undefined, startF: number, fallback: number) => (id ? lineFrame(lesson, id, fps) : startF + fallback);

  if (lesson.mixed) return cues; // the mix brings its own effects, from the logo to the end
  // intro: rail + drop, tag lands
  add('whoosh-soft', 1, 0.35);
  add('pop', 15, 0.5);
  add('whoosh', bodyStartFrame(fps) - 8, 0.4);

  const wins = sceneWindows(lesson, fps);
  lesson.scenes.forEach((s, i) => {
    const { startF, endF } = wins[i];
    if (i > 0 && lesson.mode !== 'doc' && !(s.type === 'film' && s.quiet)) add('whoosh-soft', startF - 5, 0.32);
    switch (s.type) {
      case 'hook':
        if (s.highlight) add('pop-high', startF + 5 + s.text.split(/\s+/).length * 3 + 6, 0.38);
        break;
      case 'film': case 'shiftclock': case 'packbag': case 'dresscode': case 'homework': {
        if (lesson.mixed) break;
        const q = (c?: { at?: string; delay?: number }) => at(c?.at, startF, 0) + Math.round((c?.delay ?? 0) * fps);
        if (s.type === 'film') {
          s.cams.forEach((c, j) => { if (j > 0 && !c.dur && !s.quiet) add('whoosh-soft', q(c) - 2, 0.16); });
          s.over?.forEach((o) => {
            if (o.kind === 'stamp') add('click', q(o) + 5, 0.7);
            else if (o.kind === 'bubble' || o.kind === 'diary') add('pop', q(o), 0.36);
            else if (o.kind === 'name' || o.kind === 'clock') add('pop-high', q(o), 0.3);
            o.items?.forEach((it) => add(o.kind === 'words' ? 'pop-high' : 'pop', q(it), o.kind === 'words' ? 0.2 : 0.38));
          });
          Object.entries(s.fx ?? {}).forEach(([k, v]) => v.forEach((c) => { if (k === 'locker') add('click', q(c) + (c.v ? 0 : 14), 0.5); if (k === 'door' && c.v) add('whoosh-soft', q(c), 0.26); if (k === 'phonein' && c.v) add('tick', q(c) + 6, 0.5); }));
        } else if (s.type === 'shiftclock') {
          add('pop', q(s.rightAt), 0.45); s.tasks.forEach((t) => { add('pop', q(t), 0.4); [0, 4, 8].forEach((d) => add('tick', q(t) + d, 0.22)); });
          add('whoosh', q(s.rewind), 0.4); [6, 11, 16, 21].forEach((d) => add('tick', q(s.rewind) + d, 0.26)); add('chime', q(s.ready), 0.3);
        } else if (s.type === 'packbag') {
          s.items.forEach((t) => { add('whoosh-soft', q(t), 0.24); add('pop', q(t) + 22, 0.42); }); add('whoosh', q(s.phone), 0.3);
          for (let k = q(s.typing); k < q(s.ask) - 4; k += 4) add('tick', k, 0.14); add('pop-high', q(s.ask), 0.5);
        } else if (s.type === 'dresscode') {
          add('pop', q(s.noteAt), 0.36); s.items.forEach((t) => add('pop', q(t), 0.42)); add('whoosh', q(s.shoesAt), 0.32); add('pop', q(s.fresh), 0.36); add('click', q(s.crossAt) + 4, 0.7);
        } else s.rows.forEach((r) => { add('whoosh-soft', q(r), 0.16); add('pop-high', q(r) + 22, 0.4); });
        break;
      }
      case 'storemap': {
        const q = (c?: { at?: string; delay?: number }) => at(c?.at, startF, 0) + Math.round((c?.delay ?? 0) * fps);
        if (!s.still) s.stops.forEach((p) => add('pop', q(p), 0.34));
        if (s.manager) add('pop-high', q(s.manager), 0.3);
        if (s.alert) add('click', q(s.alert) + 4, 0.6);
        if (s.slip) add('click', q(s.slip) + 8, 0.4);
        break;
      }
      case 'tenseconds': {
        const f0 = at(s.start.at, startF, 0) + Math.round((s.start.delay ?? 0) * fps), n = s.seconds ?? 10;
        for (let k = 0; k < n; k++) add('tick', f0 + k * fps, k >= n - 3 ? 0.7 : 0.45);
        add('chime', f0 + n * fps, 0.45);
        break;
      }
      case 'huddle': {
        const cueF = (c: { at?: string; delay?: number }) => at(c.at, startF, 0) + Math.round((c.delay ?? 0) * fps);
        s.shots.forEach((sh, j) => {
          const f = cueF(sh);
          if (sh.title) add('pop', f + 14, 0.42);
          if (sh.kind === 'demo') add('whoosh-soft', f - 2, 0.3);
          else if (j > 0 && s.shots[j - 1].kind === 'demo') add('whoosh-soft', f - 2, 0.22);
          if (sh.q) add('pop-high', f + 8, 0.36);
          if (sh.a) add('pop', f + 8, 0.34);
          [...(sh.a?.items ?? []), ...(sh.chips ?? [])].forEach((c) => add('click', cueF(c) + 2, 0.42));
          sh.words?.forEach((c) => add('pop', cueF(c) + 2, 0.46));
        });
        break;
      }
      case 'tag':
        add('pop', startF + 8, 0.5);
        break;
      case 'bigNumber': {
        add('pop', startF + 6, 0.45);
        const n = parseInt(s.value, 10);
        if (s.countdown && Number.isFinite(n) && n <= 20) {
          const countFrames = Math.max(fps * 1.5, endF - startF - 20);
          for (let k = 1; k <= n; k++) add('tick', startF + 8 + (countFrames * k) / n - countFrames / n, 0.22);
        }
        break;
      }
      case 'points':
        s.items.forEach((it, j) => add('click', at(it.at, startF, pointDelay(j)) + Math.round((it.delay ?? 0) * fps) + 2, 0.45));
        break;
      case 'chat':
        s.messages.forEach((m, j) => add('pop-high', at(m.at, startF, chatDelay(j)) + Math.round((m.delay ?? 0) * fps) + 3, 0.34));
        break;
      case 'compare':
        add('pop', at(s.good.at, startF, COMPARE_GOOD_DELAY) + 4, 0.48);
        break;
      case 'recap':
        add('chime', startF + 4, 0.32);
        break;
      case 'report':
        add('pop', startF + 4, 0.4);
        s.rows.forEach((r, j) => add('click', at(r.at, startF, reportDelay(j)) + 2, 0.4));
        s.focus?.forEach((x) => add('pop-high', at(x.at, startF, 0) + 2, 0.3));
        break;
      case 'pace':
        s.bars.forEach((b, j) => add('whoosh-soft', at(b.at, startF, paceDelay(j)), 0.3));
        if (s.note) add('pop', at(s.note.at, startF, 0) + 3, 0.45);
        break;
      case 'flow':
        s.steps.forEach((st, j) => add('pop', at(st.at, startF, flowDelay(j)) + Math.round((st.delay ?? 0) * fps) + 3, 0.42));
        break;
      case 'chain':
        add('pop', startF + 8, 0.4);
        if (s.switchAt) add('whoosh-soft', at(s.switchAt, startF, 0), 0.34);
        if (s.flag) add('pop-high', at(s.flag.at, startF, 0) + 3, 0.42);
        break;
      case 'tree':
        s.nodes.forEach((nd, j) => add('click', at(nd.at, startF, treeDelay(j)) + Math.round((nd.delay ?? 0) * fps) + 2, 0.32));
        s.focus?.forEach((f) => add('pop', at(f.at, startF, 0) + 3, 0.42));
        s.chips?.forEach((c) => add('click', at(c.at, startF, 0) + Math.round((c.delay ?? 0) * fps) + 2, 0.4));
        break;
      case 'funnel':
        s.leaks.forEach((l, j) => {
          const f = at(l.at, startF, 20 + j * 40);
          add('tick', f + 2, 0.3);
          add('pop-high', f + Math.round((l.fixDelay ?? FIX_DELAY) * fps) + 3, 0.4);
        });
        break;
      case 'receipt':
        s.items.forEach((it, j) => add('click', at(it.at, startF, receiptDelay(j)) + Math.round((it.delay ?? 0) * fps) + 2, 0.42));
        s.stats?.forEach((st, j) => add('pop', at(st.at, startF, 40 + j * 12) + Math.round((st.delay ?? 0) * fps) + 3, 0.4));
        break;
      case 'waterfall':
        s.bars.forEach((b, j) => add('whoosh-soft', at(b.at, startF, waterfallDelay(j)), 0.3));
        if (s.badge) add('pop-high', at(s.badge.at, startF, 0) + 3, 0.45);
        break;
      case 'timeline':
        s.items.forEach((it, j) => add('pop', at(it.at, startF, timelineDelay(j)) + Math.round((it.delay ?? 0) * fps) + 3, 0.42));
        break;
      case 'split':
        add('whoosh-soft', at(s.right.at, startF, 30) + Math.round((s.right.delay ?? 0) * fps), 0.32);
        if (s.verdict) add('pop-high', at(s.verdict.at, startF, 0) + Math.round((s.verdict.delay ?? 0) * fps) + 3, 0.45);
        break;
      case 'fab':
        s.rows.forEach((r, ri) => r.cells.forEach((c, ci) => add(ci === r.cells.length - 1 ? 'pop' : 'click', at(c.at, startF, 20 + ri * 40 + ci * 12) + Math.round((c.delay ?? 0) * fps) + 2, 0.38)));
        if (s.ask) add('pop-high', at(s.ask.at, startF, 0) + Math.round((s.ask.delay ?? 0) * fps) + 3, 0.4);
        break;
      case 'quiz': {
        const ans = at(s.answerAt, startF, 120);
        for (let k = QUIZ_COUNT; k >= 1; k--) add('tick', ans - k * fps, 0.26);
        add('chime', ans + 2, 0.34);
        break;
      }
      case 'match':
        s.pairs.forEach((p, j) => add('pop', at(p.at, startF, 30 + j * 40) + Math.round((p.delay ?? 0) * fps) + 10, 0.4));
        break;
      case 'tiles':
        s.items.forEach((it, j) => add('pop', at(it.at, startF, tileDelay(j)) + Math.round((it.delay ?? 0) * fps) + 3, 0.42));
        break;
      case 'filter':
        add('pop', startF + 6, 0.36);
        if (s.wobble) add('whoosh-soft', at(s.wobble, startF, 0), 0.3);
        s.filters?.forEach((f, j) => {
          const t = at(f.at, startF, 40 + j * 40) + Math.round((f.delay ?? 0) * fps);
          add('pop-high', t + 2, 0.4);
          add('click', t + 6, 0.32);
        });
        if (s.pick) add('chime', at(s.pick.at, startF, 0) + Math.round((s.pick.delay ?? 0) * fps) + 3, 0.34);
        break;
      case 'options':
        s.items.forEach((it, j) => add('pop', at(it.at, startF, optionDelay(j)) + 3, 0.38));
        add('chime', at(s.pick.at, startF, 60) + 3, 0.34);
        break;
      case 'stamps':
        s.items.forEach((it, j) => {
          const t = at(it.at, startF, stampDelay(j)) + Math.round((it.delay ?? 0) * fps);
          add('click', t + 2, 0.34);
          add('pop', t + Math.round(STAMP_DELAY * fps) + 1, 0.5);
        });
        break;
      case 'orbit': {
        const d = (c?: { at?: string; delay?: number }, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('pop', startF + 4, 0.4);
        s.examples?.forEach((e, j) => add('pop-high', d(e, 20 + j * 12) + 2, 0.32));
        s.tests?.forEach((t, j) => { const f = d(t, 40 + j * 40); add('click', f + 2, 0.38); add('tick', f + 8, 0.3); });
        if (s.win) add('chime', d(s.win) + 3, 0.34);
        break;
      }
      case 'journey':
        add('whoosh-soft', startF + 12, 0.28);
        add('pop', at(s.window.at, startF, 60) + Math.round((s.window.delay ?? 0) * fps) + 3, 0.45);
        if (s.early) add('pop-high', at(s.early.at, startF, 0) + Math.round((s.early.delay ?? 0) * fps) + 3, 0.4);
        break;
      case 'rewrite': {
        add('pop', at(s.bad.at, startF, 8) + 3, 0.36);
        const g = at(s.good.at, startF, 60);
        add('whoosh-soft', g, 0.32);
        for (let k = 0; k < Math.min(10, Math.ceil(s.good.text.length / 12)); k++) add('tick', g + 12 + k * 10, 0.14);
        if (s.note) add('pop-high', at(s.note.at, startF, 0) + 3, 0.4);
        break;
      }
      case 'ladder': {
        const d = (c?: { at?: string; delay?: number }, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.steps.forEach((st, j) => add('whoosh-soft', d(st, 8 + j * 12), 0.26));
        if (s.marker) add('pop-high', d(s.marker, 60) + 3, 0.42);
        break;
      }
      case 'balance': {
        const d = (c?: { at?: string; delay?: number }, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('pop', d(s.left, 10) + 2, 0.45);
        s.right.forEach((it, j) => add('click', d(it, 40 + j * 30) + 2, 0.42));
        if (s.verdict) add('chime', d(s.verdict) + 3, 0.34);
        break;
      }
      case 'calc': {
        const d = (c?: { at?: string; delay?: number }, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.terms.forEach((t, j) => add('pop', d(t, 10 + j * 20) + 2, 0.4));
        add('chime', d(s.result, 10 + s.terms.length * 20) + 3, 0.36);
        break;
      }
      case 'signals':
        s.items.forEach((it, j) => add('pop-high', at(it.at, startF, 10 + j * 40) + Math.round((it.delay ?? 0) * fps) + 2, 0.4));
        if (s.note) add('pop', at(s.note.at, startF, 0) + Math.round((s.note.delay ?? 0) * fps) + 3, 0.4);
        break;
      case 'decode': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        add('pop', startF + 3, 0.42);
        s.items.forEach((it, j) => add(j === 0 ? 'pop-high' : 'click', d(it, 40 + j * 24) + 2, 0.4));
        break;
      }
      case 'strike': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.items.forEach((it, j) => {
          const f = d(it, 10 + j * 60);
          add('pop', f + 2, 0.38);
          add('whoosh-soft', (it.strike ? d(it.strike, f - startF + STRIKE_AFTER * fps) : f + STRIKE_AFTER * fps) + 1, 0.3);
        });
        break;
      }
      case 'scriptcard':
        s.rows.forEach((r, j) => add('tick', at(r.at, startF, 20 + j * 50) + Math.round((r.delay ?? 0) * fps) + 3, 0.34));
        break;
      case 'narrow': {
        s.items.forEach((_, j) => { if (j % 3 === 0) add('tick', startF + 4 + j * 2 + 2, 0.22); });
        const nf = at(s.narrow.at, startF, 90) + Math.round((s.narrow.delay ?? 0) * fps);
        add('whoosh', nf, 0.34);
        add('pop-high', nf + 16, 0.42);
        break;
      }
      case 'rank':
        s.items.forEach((_, j) => add('tick', startF + 6 + j * 4 + 2, 0.22));
        s.picks.forEach((p, k) => {
          const f = at(p.at, startF, 40 + k * 40) + Math.round((p.delay ?? 0) * fps);
          add('whoosh-soft', f, 0.3);
          add('pop', f + 12, 0.42);
        });
        break;
      case 'versus': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        add('pop', startF + 4, 0.4);
        s.same.forEach((x, j) => add('click', d(x, 30 + j * 12) + 2, 0.36));
        s.diffs.forEach((x, j) => add('tick', d(x, 80 + j * 30) + 2, 0.34));
        if (s.verdict) add('chime', d(s.verdict, 200) + 3, 0.34);
        break;
      }
      case 'phone': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        add('whoosh-soft', startF + 2, 0.3);
        s.checks.forEach((x, j) => add('tick', d(x, 40 + j * 24) + 7, 0.34));
        s.perks.forEach((x, j) => add('pop', d(x, 140 + j * 16) + 2, 0.38));
        if (s.note) add('pop-high', d(s.note, 220) + 3, 0.38);
        break;
      }
      case 'gauge': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.signals.forEach((x, j) => { add('click', d(x, 30 + j * 40) + 2, 0.4); add('tick', d(x, 30 + j * 40) + 10, 0.26); });
        if (s.note) add('chime', d(s.note, 200) + 3, 0.32);
        break;
      }
      case 'spectrum':
        s.items.forEach((x, j) => add(x.pos < 0.5 ? 'pop' : 'pop-high', at(x.at, startF, 30 + j * 40) + Math.round((x.delay ?? 0) * fps) + 2, 0.4));
        break;
      case 'flipcards':
        s.cards.forEach((x, j) => add('whoosh-soft', at(x.at, startF, 40 + j * 50) + Math.round((x.delay ?? 0) * fps), 0.34));
        break;
      case 'timer': {
        const sf = at(s.pitchAt, startF, 30);
        for (let k = 0; k < 6; k++) add('tick', sf + k * fps, 0.18);
        if (s.pitchEnd) add('chime', at(s.pitchEnd, startF, 0) - 4, 0.32);
        (s.chips ?? []).forEach((c, j) => add('pop', at(c.at, startF, 0) + Math.round((c.delay ?? 0) * fps) + 2, 0.36));
        break;
      }
      case 'form': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        add('whoosh-soft', startF + 2, 0.3);
        s.fields.forEach((f, j) => { if (!f.locked) add('click', d(f, 20 + j * 20) + 2, 0.32); });
        if (s.purpose) add('pop', d(s.purpose, 80) + 2, 0.38);
        if (s.choice) add('click', d(s.choice, 140) + 2, 0.36);
        add('chime', d(s.consent, 200) + 2, 0.34);
        break;
      }
      case 'swipe': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.cards.forEach((c, j) => {
          const f = d(c, 20 + j * 90);
          add('whoosh-soft', f, 0.28);
          add(c.verdict === 'wrong' ? 'pop' : 'pop-high', (c.stamp ? d(c.stamp, f - startF + 40) : f + 40) + 2, 0.44);
        });
        break;
      }
      case 'loop': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.nodes.forEach((x, j) => add('pop', d(x, 20 + j * 30) + 1, 0.38));
        if (s.spin) { const f = d(s.spin, 200); add('whoosh', f, 0.3); for (let k = 0; k < 3; k++) add('tick', f + Math.round(fps * (0.4 + 1.6 * k)), 0.26); }
        break;
      }
      case 'tower': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.blocks.forEach((x, j) => add('click', d(x, 20 + j * 30) + 6, 0.42));
        if (s.crack) { const f = d(s.crack, 220); add('pop', f + 4, 0.46); add('whoosh', f + 12, 0.36); }
        break;
      }
      case 'notecard': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        add('whoosh-soft', startF + 2, 0.3);
        s.rows.forEach((x, j) => add('tick', d(x, 30 + j * 30) + 2, 0.32));
        if (s.consent) add('click', d(s.consent, 160) + 2, 0.4);
        if (s.tip) add('pop-high', d(s.tip, 200) + 3, 0.38);
        break;
      }
      case 'countertop':
        s.zones.forEach((z, j) => add('pop', at(z.at, startF, 40 + j * 30) + Math.round((z.delay ?? 0) * fps) + 4, 0.4));
        break;
      case 'drawer': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.slots.forEach((x, j) => add('click', d(x, 30 + j * 14) + 3, 0.34));
        if (s.small) add('pop-high', d(s.small, 0) + 2, 0.3);
        if (s.short) add('pop', d(s.short, 0) + 2, 0.42);
        if (s.fix) add('chime', d(s.fix, 0) + 6, 0.3);
        if (s.sign) add('tick', d(s.sign, 0) + 2, 0.26);
        break;
      }
      case 'posscreen': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        for (let k = 0; k < 4; k++) add('tick', startF + 10 + k * 7, 0.14);
        add('click', d(s.login, 60) + 1, 0.4);
        if (s.wrong) add('pop', d(s.wrong, 0) + 2, 0.4);
        s.home.rows.forEach((r, j) => add('tick', d(r, 150 + j * 20) + 2, 0.28));
        if (s.tag) add('pop-high', d(s.tag, 0) + 3, 0.3);
        break;
      }
      case 'printer': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        if (s.check) add('tick', d(s.check, 20) + 2, 0.3);
        add('pop', d(s.low, 60) + 2, 0.4);
        add('whoosh-soft', d(s.swap, 120), 0.32);
        const t = d(s.test, 160);
        for (let k = 0; k < 5; k++) add('tick', t + k * 9, 0.16);
        add('chime', t + 52, 0.28);
        if (s.spare) add('pop', d(s.spare, 0) + 6, 0.34);
        break;
      }
      case 'devices':
        s.items.forEach((it, i) => it.checks.forEach((c, j) => add('click', at(c.at, startF, 20 + i * 60 + j * 16) + Math.round((c.delay ?? 0) * fps) + 2, 0.34)));
        break;
      case 'opensign': {
        s.items.forEach((x, j) => add('tick', at(x.at, startF, 20 + j * 20) + Math.round((x.delay ?? 0) * fps) + 2, 0.3));
        const f = at(s.flip.at, startF, 150) + Math.round((s.flip.delay ?? 0) * fps);
        add('whoosh', f, 0.34);
        add('chime', f + 14, 0.32);
        break;
      }
      case 'scanbeam': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.scans.forEach((x, j) => { const f = d(x, 30 + j * 30); add('whoosh-soft', f - 10, 0.18); if (x.beep !== false) add('pop-high', f, 0.42); });
        (s.checks ?? []).forEach((x) => add('tick', d(x, 0) + 2, 0.28));
        if (s.fix) add('click', d(s.fix, 0) + 2, 0.36);
        break;
      }
      case 'skusplit': {
        const d = (c: { at?: string; delay?: number } | undefined) => (c ? at(c.at, startF, 0) + Math.round((c.delay ?? 0) * fps) : -1);
        if (s.same) add('tick', d(s.same) + 2, 0.28);
        if (s.diff) add('pop', d(s.diff) + 2, 0.34);
        if (s.qty) add('click', d(s.qty) + 2, 0.34);
        add('pop', d(s.wrong) + 3, 0.38);
        add('pop-high', d(s.right) + 3, 0.38);
        if (s.stock) add('tick', d(s.stock) + 2, 0.3);
        break;
      }
      case 'barcodefix': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('pop', d(s.fail, 20) + 2, 0.4);
        s.donts.forEach((x, j) => add('whoosh-soft', d(x, 40 + j * 30) + 8, 0.26));
        const t = d(s.type_, 120);
        for (let k = 0; k < 8; k++) add('tick', t + 6 + k * 6, 0.14);
        add('pop-high', d(s.found, 200) + 2, 0.4);
        if (s.fallback) add('click', d(s.fallback) + 2, 0.32);
        break;
      }
      case 'trolleyscan': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('whoosh-soft', d(s.sweep, 20), 0.26);
        add('pop', d(s.miss, 90) + 2, 0.42);
        if (s.ask) add('pop-high', d(s.ask) + 3, 0.32);
        if (s.done) add('chime', d(s.done) + 2, 0.3);
        break;
      }
      case 'scanpath': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('whoosh-soft', d(s.bad, 20), 0.26);
        add('pop', d(s.bad, 20) + Math.round(fps * 1.4), 0.26);
        add('whoosh-soft', d(s.good, 120), 0.3);
        add('pop-high', d(s.good, 120) + Math.round(fps * 1.6), 0.34);
        if (s.wipe) add('whoosh-soft', d(s.wipe) + 4, 0.26);
        break;
      }
      case 'barcoderecap': {
        s.items.forEach((x, j) => add('tick', at(x.at, startF, 20 + j * 30) + Math.round((x.delay ?? 0) * fps) + 2, 0.3));
        const f = at(s.sweep.at, startF, 200) + Math.round((s.sweep.delay ?? 0) * fps);
        add('whoosh-soft', f, 0.26);
        add('pop-high', f + 22, 0.42);
        add('chime', f + 26, 0.3);
        break;
      }
      case 'mismatch': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('pop-high', d(s.paid, 20) + 4, 0.34);
        add('whoosh-soft', d(s.billed, 80), 0.28);
        add('pop', d(s.billed, 80) + 10, 0.42);
        (s.gaps ?? []).forEach((g) => add('tick', d(g) + 2, 0.3));
        break;
      }
      case 'tender': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.modes.forEach((m, j) => add('click', d(m, 20 + j * 12) + 2, 0.36));
        if (s.rule) add('pop-high', d(s.rule) + 2, 0.36);
        if (s.split) add('pop', d(s.split) + 2, 0.34);
        if (s.ask) add('whoosh-soft', d(s.ask), 0.26);
        break;
      }
      case 'cardterminal': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        const e = d(s.enter, 20);
        for (let k = 0; k < 5; k++) add('tick', e + k * 4, 0.16);
        add('whoosh-soft', d(s.card, 60), 0.26);
        add('whoosh-soft', d(s.pin, 100), 0.22);
        for (let k = 0; k < 4; k++) add('tick', d(s.pin, 100) + 16 + k * 15, 0.16);
        if (s.never) add('pop', d(s.never) + 2, 0.4);
        add('chime', d(s.approved, 160) + 2, 0.32);
        if (s.decline) add('click', d(s.decline) + 2, 0.3);
        break;
      }
      case 'upipay': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('whoosh-soft', d(s.scan, 20), 0.24);
        add('tick', d(s.check, 60) + 2, 0.3);
        for (let k = 0; k < 6; k++) add('tick', d(s.pin, 100) + 4 + k * 6, 0.14);
        if (s.hands) add('pop', d(s.hands) + 2, 0.34);
        add('pop-high', d(s.received, 160) + 2, 0.42);
        add('chime', d(s.received, 160) + 10, 0.28);
        break;
      }
      case 'reconcile': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        if (s.modes) add('whoosh-soft', d(s.modes, 10), 0.24);
        s.rows.forEach((r, j) => add('click', d(r, 30 + j * 20) + 2, 0.32));
        if (s.wrong) add('pop', d(s.wrong) + 2, 0.4);
        if (s.fix) add('pop-high', d(s.fix) + 2, 0.38);
        if (s.match) add('chime', d(s.match) + 2, 0.32);
        break;
      }
      case 'keyrecap':
        s.keys.forEach((k, j) => add('click', at(k.at, startF, 20 + j * 30) + Math.round((k.delay ?? 0) * fps) + 1, 0.4));
        add('pop-high', at(s.enter.at, startF, 200) + Math.round((s.enter.delay ?? 0) * fps) + 2, 0.42);
        add('chime', at(s.enter.at, startF, 200) + Math.round((s.enter.delay ?? 0) * fps) + 8, 0.3);
        break;
      case 'twoscreens': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        if (s.rule) add('pop-high', d(s.rule) + 2, 0.36);
        add('pop', d(s.notProof, 60) + 3, 0.44);
        s.traps.forEach((t, j) => add('tick', d(t, 80 + j * 30) + 2, 0.3));
        add('whoosh-soft', d(s.store), 0.24);
        break;
      }
      case 'merchantcheck': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.devices.forEach((x, j) => add('click', d(x, 10 + j * 12) + 2, 0.32));
        s.checks.forEach((x, j) => add('tick', d(x, 80 + j * 20) + 2, 0.34));
        if (s.none) add('pop', d(s.none) + 2, 0.4);
        break;
      }
      case 'pinflow': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('whoosh-soft', d(s.inn, 20), 0.24);
        add('whoosh-soft', d(s.out, 60), 0.24);
        add('pop-high', d(s.request, 120) + 3, 0.34);
        add('pop', d(s.decline, 180) + 2, 0.42);
        break;
      }
      case 'pendinghold': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('pop', d(s.hold, 30) + 3, 0.44);
        add('whoosh-soft', d(s.say), 0.24);
        add('pop-high', d(s.check) + 2, 0.34);
        add('tick', d(s.double) + 2, 0.3);
        if (s.manager) add('click', d(s.manager) + 2, 0.3);
        break;
      }
      case 'stamprecap':
        s.items.forEach((x, j) => add('tick', at(x.at, startF, 20 + j * 30) + Math.round((x.delay ?? 0) * fps) + 2, 0.3));
        add('pop', at(s.seal.at, startF, 200) + Math.round((s.seal.delay ?? 0) * fps) + 3, 0.5);
        add('chime', at(s.seal.at, startF, 200) + Math.round((s.seal.delay ?? 0) * fps) + 8, 0.3);
        break;
      case 'notedrop': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('whoosh-soft', d(s.note, 20), 0.24);
        add('click', d(s.drop, 60) + 16, 0.36);
        add('tick', d(s.change, 90) + 4, 0.28);
        add('pop', d(s.claim) + 2, 0.36);
        add('pop', d(s.reply) + 2, 0.32);
        add('pop-high', d(s.doubt) + 2, 0.36);
        if (s.manager) add('click', d(s.manager) + 2, 0.3);
        if (s.rule) { add('pop', d(s.rule) + 3, 0.46); add('chime', d(s.rule) + 8, 0.22); }
        break;
      }
      case 'steprail': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.steps.forEach((x) => { if (x.at) add('click', d(x) + 2, 0.32); });
        s.say.forEach((x, j) => add('pop', d(x, 20 + j * 40) + 2, 0.3));
        add('whoosh-soft', d(s.note), 0.24);
        if (s.notDrawer) add('pop-high', d(s.notDrawer) + 2, 0.32);
        add('tick', d(s.pos) + 2, 0.26);
        add('pop', d(s.pos.change) + 2, 0.4);
        break;
      }
      case 'countup': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.hops.forEach((h, j) => add(h.coin ? 'tick' : 'click', d(h, 30 + j * 40) + 4, 0.34));
        if (s.match) add('pop', d(s.match) + 2, 0.4);
        if (s.ask) add('pop', d(s.ask) + 2, 0.28);
        if (s.close) { add('whoosh-soft', d(s.close), 0.24); add('click', d(s.close) + 30, 0.4); }
        break;
      }
      case 'onedeal': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.intrude.forEach((x, j) => add('pop-high', d(x, 20 + j * 40) + 2, 0.3));
        add('pop', d(s.hold) + 2, 0.4);
        add('click', d(s.close) + 2, 0.4);
        add('whoosh-soft', d(s.next), 0.24);
        if (s.restart) add('tick', d(s.restart) + 2, 0.3);
        if (s.manager) add('click', d(s.manager) + 2, 0.3);
        break;
      }
      case 'coinrecap':
        s.coins.forEach((x, j) => add('tick', at(x.at, startF, 10 + j * 16) + Math.round((x.delay ?? 0) * fps) + 12, 0.36));
        add('pop', at(s.line.at, startF, 120) + Math.round((s.line.delay ?? 0) * fps) + 3, 0.46);
        add('chime', at(s.line.at, startF, 120) + Math.round((s.line.delay ?? 0) * fps) + 8, 0.3);
        break;
      case 'wrongways': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.wrong.forEach((w, j) => { add('pop', d(w, 10 + j * 40) + 2, 0.32); if (w.strike) add('tick', d(w.strike) + 2, 0.3); });
        add('whoosh-soft', d(s.right), 0.24);
        s.right.checks.forEach((c, j) => add('pop-high', d(c, 40 + j * 14) + 2, 0.3));
        break;
      }
      case 'notecheck': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.steps.forEach((st, j) => { add('whoosh-soft', d(st, 10 + j * 150), 0.24); st.zones.forEach((z) => add('click', d(z) + 2, 0.3)); });
        break;
      }
      case 'mythflip': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('pop', d(s.rule, 6) + 2, 0.36);
        if (s.tool) add('click', d(s.tool) + 2, 0.3);
        s.cards.forEach((c, j) => add('pop-high', d(c, 60 + j * 30) + 8, 0.3));
        break;
      }
      case 'suspectflow': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.never.forEach((x, j) => add('tick', d(x, 20 + j * 20) + 2, 0.32));
        add('pop', d(s.say) + 2, 0.34);
        add('click', d(s.supervisor) + 2, 0.32);
        if (s.hold) add('tick', d(s.hold) + 2, 0.28);
        if (s.sop) add('pop-high', d(s.sop) + 2, 0.3);
        break;
      }
      case 'stakes': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('whoosh-soft', d(s.bill, 4), 0.22);
        add('pop', d(s.gap) + 2, 0.36);
        add('whoosh', d(s.big) + 4, 0.26);
        add('chime', d(s.big) + Math.round(fps * 1.5), 0.26);
        (s.big.parts ?? []).forEach((x, j) => add('tick', d(x, 40 + j * 14) + 2, 0.28));
        break;
      }
      case 'billbuild': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        if (s.chain) s.chain.items.forEach((_, j) => add('pop', d(s.chain, 0) + Math.round((s.chain?.gap ?? 0.9) * fps * j) + 2, 0.28));
        if (s.step) add('click', d(s.step) + 2, 0.3);
        s.items.forEach((x, j) => add('pop-high', d(x, 30 + j * 30) + 2, 0.3));
        if (s.skip) add('tick', d(s.skip) + 4, 0.34);
        add('pop', d(s.offer) + 2, 0.38);
        if (s.ring) add('chime', d(s.ring) + 4, 0.24);
        break;
      }
      case 'couponcheck': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('whoosh-soft', d(s.coupon, 0), 0.22);
        if (s.step) add('click', d(s.step) + 2, 0.3);
        add('pop-high', d(s.scan) + 6, 0.32);
        if (s.typed) { add('click', d(s.typed) + 2, 0.26); if (s.typed.strike) add('tick', d(s.typed.strike) + 2, 0.32); }
        add('pop', d(s.result) + 2, 0.36);
        s.reasons.forEach((x, j) => add('tick', d(x, 60 + j * 20) + 2, 0.28));
        if (s.hit) add('pop', d(s.hit) + 2, 0.32);
        break;
      }
      case 'forkpath': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('whoosh-soft', d(s.sign, 0), 0.22);
        if (s.neq) add('pop', d(s.neq) + 2, 0.34);
        s.paths.forEach((x, j) => add(x.ok ? 'pop-high' : 'tick', d(x, 40 + j * 30) + 2, 0.32));
        (s.after ?? []).forEach((x, j) => add('click', d(x, 140 + j * 24) + 2, 0.26));
        break;
      }
      case 'auditlog': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.rows.forEach((x, j) => add('click', d(x, 20 + j * 30) + 2, 0.26));
        if (s.rule) add('pop', d(s.rule) + 2, 0.32);
        if (s.shield) add('pop-high', d(s.shield) + 2, 0.32);
        break;
      }
      case 'savingsay': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        if (s.step) add('click', d(s.step) + 2, 0.3);
        add('whoosh-soft', d(s.screen, 0), 0.22);
        add('pop', d(s.say, 10) + 2, 0.3);
        if (s.paid) add('pop-high', d(s.paid) + 2, 0.32);
        add('whoosh-soft', d(s.receipt, 30), 0.22);
        if (s.ring) add('chime', d(s.ring) + 3, 0.26);
        break;
      }
      case 'refundroute': {
        const d = (c: { at?: string; delay?: number } | undefined, fb = 0) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        add('whoosh-soft', d(s.bill, 0), 0.22);
        if (s.pos) add('pop', d(s.pos) + 2, 0.36);
        s.routes.forEach((x, j) => add(x.ok === false ? 'tick' : 'pop-high', d(x, 30 + j * 20) + 2, 0.3));
        if (s.note) add('click', d(s.note) + 2, 0.28);
        break;
      }
      case 'couponrecap':
        s.stubs.forEach((x, j) => add('tick', at(x.at, startF, 30 + j * 30) + Math.round((x.delay ?? 0) * fps) + 2, 0.34));
        if (s.stamp) { add('pop', at(s.stamp.at, startF, 200) + Math.round((s.stamp.delay ?? 0) * fps) + 3, 0.44); add('chime', at(s.stamp.at, startF, 200) + Math.round((s.stamp.delay ?? 0) * fps) + 8, 0.28); }
        break;
      case 'posterrecap':
        s.checks.forEach((x, j) => add('pop', at(x.at, startF, 20 + j * 20) + Math.round((x.delay ?? 0) * fps) + 2, 0.34));
        s.rules.forEach((x, j) => add('tick', at(x.at, startF, 90 + j * 20) + Math.round((x.delay ?? 0) * fps) + 2, 0.3));
        add('chime', at(s.rules[s.rules.length - 1].at, startF, 200) + Math.round((s.rules[s.rules.length - 1].delay ?? 0) * fps) + 12, 0.28);
        break;
      case 'chapter':
        add('whoosh-soft', startF, 0.26);
        break;
      case 'doccard':
        s.lines.forEach((l, j) => add('tick', at(l.at, startF, 10 + j * 40) + Math.round((l.delay ?? 0) * fps) + 2, 0.22));
        break;
      case 'docshot':
        if (s.lowerThird) add('click', at(s.lowerThird.at, startF, 12) + Math.round((s.lowerThird.delay ?? 0) * fps) + 1, 0.22);
        (s.options?.items ?? []).forEach((x, j) => add('tick', at(x.at, startF, 20 + j * 20) + Math.round((x.delay ?? 0) * fps) + 2, 0.24));
        if (s.options?.pick) add('pop-high', at(s.options.pick.at, startF, 0) + Math.round((s.options.pick.delay ?? 0) * fps) + 2, 0.34);
        if (s.rewind) add('whoosh', at(s.rewind.at, startF, 0) + Math.round((s.rewind.delay ?? 0) * fps), 0.36);
        if (s.clock) { const f = at(s.clock.at, startF, 10) + Math.round((s.clock.delay ?? 0) * fps); for (let j = 0; j < Math.floor(s.clock.seconds); j++) add('tick', f + j * fps, 0.16); }
        if (s.promise) add('pop', at(s.promise.at, startF, 20) + Math.round((s.promise.delay ?? 0) * fps) + 4, 0.3);
        (s.flags?.items ?? []).forEach((x, j) => add('pop', at(x.at, startF, 20 + j * 30) + Math.round((x.delay ?? 0) * fps) + 2, 0.3));
        (s.trip?.legs ?? []).forEach((x, j) => add('whoosh-soft', at(x.at, startF, 20 + j * 40) + Math.round((x.delay ?? 0) * fps), 0.22));
        if (s.freeze) {
          const f0 = at(s.freeze.at, startF, 30) + Math.round((s.freeze.delay ?? 0) * fps);
          add('click', f0, 0.4);
          s.freeze.callouts.forEach((c, j) => add('tick', (c.at ? at(c.at, startF, 0) + Math.round((c.delay ?? 0) * fps) : f0 + 10 + j * 18) + 2, 0.26));
        }
        break;
      case 'stepcard':
        add('whoosh-soft', startF, 0.24);
        (s.reveal ?? []).forEach((r, j) => add('tick', at(r.at, startF, 10 + j * 20) + Math.round((r.delay ?? 0) * fps) + 2, 0.3));
        if (s.active !== undefined) add('pop', startF + 14, 0.22);
        break;
      case 'docmemo':
        add('whoosh-soft', startF, 0.2);
        (s.marks ?? []).forEach((m, j) => add('tick', at(m.at, startF, 30 + j * 40) + Math.round((m.delay ?? 0) * fps) + 2, 0.28));
        (s.stickies ?? []).forEach((x, j) => add('pop', at(x.at, startF, 30 + j * 30) + Math.round((x.delay ?? 0) * fps) + 2, 0.32));
        break;
      case 'docstat':
        s.bars.forEach((x, j) => add('whoosh-soft', at(x.at, startF, 10 + j * 30) + Math.round((x.delay ?? 0) * fps), 0.2));
        break;
      case 'docbox':
        add('whoosh-soft', startF + 4, 0.26);
        (s.marks ?? []).forEach((m, j) => add(j === 2 ? 'pop-high' : 'click', at(m.at, startF, 30 + j * 30) + Math.round((m.delay ?? 0) * fps) + 2, 0.32));
        break;
      case 'docpass': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        if (s.start !== 'last') s.stations.forEach((st, j) => { add('whoosh-soft', d(st, 20 + j * 50), 0.26); add('tick', d(st, 20 + j * 50) + 14, 0.26); });
        if (s.caption) add('pop', d(s.caption, 0) + 2, 0.26);
        if (s.own) { add('whoosh', d(s.own, 30), 0.3); add('chime', d(s.own, 30) + 16, 0.3); }
        break;
      }
      case 'docpodium':
        s.places.forEach((pl, j) => add(pl.rank === 1 ? 'pop-high' : 'click', at(pl.at, startF, 20 + j * 40) + Math.round((pl.delay ?? 0) * fps) + 4, 0.32));
        break;
      case 'docledger': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        add('whoosh-soft', startF, 0.2);
        s.right.rows.forEach((r, j) => add('tick', d(r, 80 + j * 40) + 2, 0.3));
        if (s.level) add('chime', d(s.level, 0) + 2, 0.3);
        if (s.extra) add('pop', d(s.extra, 0) + 2, 0.26);
        break;
      }
      case 'docsop': {
        const f = at(s.insert.at, startF, 40) + Math.round((s.insert.delay ?? 0) * fps);
        add('whoosh-soft', f + 6, 0.3);
        if (s.insert.stamp) add('pop-high', f + 24, 0.36);
        if (s.note) add('tick', at(s.note.at, startF, 0) + Math.round((s.note.delay ?? 0) * fps) + 2, 0.26);
        break;
      }
      case 'doccontact':
        s.frames.forEach((x, j) => add('click', at(x.at, startF, 20 + j * 40) + Math.round((x.delay ?? 0) * fps) + 2, 0.3));
        break;
      case 'docpanel': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.lamps.forEach((l, j) => { add('click', d(l, 30 + j * 60), 0.42); add('pop', d(l, 30 + j * 60) + 3, 0.22); });
        if (s.calm) add('chime', d(s.calm, 0) + 2, 0.26);
        break;
      }
      case 'docecho': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.times.forEach((t, j) => add('pop', d(t, 10 + j * 40) + 2, 0.26 - j * 0.04));
        if (s.stat) add('whoosh-soft', d(s.stat, 0), 0.26);
        break;
      }
      case 'docradio':
        s.lines.forEach((l, j) => { const f = at(l.at, startF, 20 + j * 60) + Math.round((l.delay ?? 0) * fps); add('click', f, 0.36); add('tick', f + 4, 0.2); });
        break;
      case 'dochandover': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.rows.forEach((r, j) => add('tick', d(r, 20 + j * 50) + 2, 0.28));
        if (s.pass) add('whoosh-soft', d(s.pass, 0), 0.3);
        if (s.counter) add('pop-high', d(s.counter, 0) + 2, 0.32);
        if (s.stay) add('pop', d(s.stay, 0) + 2, 0.24);
        break;
      }
      case 'docflow': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.checks.forEach((c, j) => add('click', d(c, 10 + j * 40) + 2, 0.3));
        if (s.foot) add('chime', d(s.foot, 0) + 2, 0.26);
        break;
      }
      case 'docqueue': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        if (s.open) add('click', d(s.open, 0) + 2, 0.4);
        if (s.wrong) { add('whoosh', d(s.wrong, 0), 0.3); add('pop', d(s.wrong, 0) + 16, 0.3); }
        if (s.right) { add('whoosh-soft', d(s.right, 0), 0.3); add('chime', d(s.right, 0) + 18, 0.26); }
        if (s.caption) add('tick', d(s.caption, 0) + 2, 0.24);
        break;
      }
      case 'dochourglass':
        add('whoosh-soft', startF + 2, 0.22);
        s.pairs.forEach((x, j) => add('tick', at(x.at, startF, 20 + j * 50) + Math.round((x.delay ?? 0) * fps) + 2, 0.28));
        break;
      case 'dochours': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        add('whoosh-soft', d(s.bars ?? {}, 10), 0.22);
        if (s.peak) add('pop', d(s.peak, 0) + 2, 0.34);
        if (s.prep) add('tick', d(s.prep, 0) + 2, 0.3);
        if (s.now) add('click', d(s.now, 0) + 2, 0.3);
        break;
      }
      case 'docboard': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.rows.forEach((r, j) => {
          add('whoosh-soft', d(r, 20 + j * 40), 0.16);
          if (r.ring) add('tick', d(r.ring, 0) + 2, 0.26);
          if (r.tick) add('pop', d(r.tick, 0) + 2, 0.3);
        });
        break;
      }
      case 'docfifo': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        (s.states ?? []).slice(1).forEach((st) => add('whoosh-soft', d(st, 0), 0.24));
        (s.flags ?? []).forEach((f) => add(f.tone === 'red' ? 'click' : 'pop', d(f, 0) + 2, 0.3));
        if (s.pack?.mfgRing) add('tick', d(s.pack.mfgRing, 0) + 2, 0.28);
        if (s.pack?.expRing) add('pop', d(s.pack.expRing, 0) + 2, 0.32);
        break;
      }
      case 'docplan': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.zones.forEach((z, j) => add('whoosh-soft', d(z.on ?? z, 10 + j * 14), 0.2));
        (s.racks ?? []).forEach((r, j) => add('tick', d(r.on ?? r, 6 + j * 4) + 2, 0.2));
        if (s.pick) add('pop', d(s.pick, 0) + 4, 0.32);
        if (s.aisle?.blocked) add('click', d(s.aisle.blocked, 0) + 2, 0.4);
        if (s.aisle?.clear) add('chime', d(s.aisle.clear, 0) + 6, 0.28);
        if (s.exit) add('pop', d(s.exit, 0) + 2, 0.26);
        break;
      }
      case 'docplano': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        (s.reads ?? []).forEach((r) => add('tick', d(r, 0) + 2, 0.24));
        if (s.fill) add('whoosh-soft', d(s.fill, 0), 0.24);
        if (s.checks) add('pop', d(s.checks, 0) + 2, 0.3);
        if (s.fix) add('whoosh-soft', d(s.fix, 0), 0.26);
        (s.flags ?? []).forEach((f) => add(f.tone === 'red' ? 'click' : 'pop', d(f, 0) + 2, 0.28));
        break;
      }
      case 'voxphoto': case 'voxtitle': case 'voxfold': case 'voxstack': case 'voxrail': case 'voxfaceout': case 'voxifthen': case 'voxlist': {
        // paper sounds: a soft tick for every cue in the scene, a whoosh for the big moves; the photo's own beats stay silent
        const d = (c: { at?: string; delay?: number }) => at(c.at, startF, 0) + Math.round((c.delay ?? 0) * fps);
        const big = new Set(['fix', 'sort', 'hooks', 'spacing', 'look', 'backs']);
        const walk = (o: unknown, key: string) => {
          if (!o || typeof o !== 'object') return;
          if (Array.isArray(o)) { o.forEach((x) => walk(x, key)); return; }
          const c = o as Record<string, unknown>;
          if (key === 'visual') return;
          if (typeof c.at === 'string' && key !== '') add(big.has(key) ? 'whoosh-soft' : 'tick', d(c as { at?: string; delay?: number }) + 1, big.has(key) ? 0.26 : 0.2);
          for (const [k, v] of Object.entries(c)) if (v && typeof v === 'object') walk(v, k);
        };
        walk(s, '');
        break;
      }
      case 'docsigns': {
        const d = (c: { at?: string; delay?: number } | undefined) => (c ? at(c.at, startF, 0) + Math.round((c.delay ?? 0) * fps) : -1);
        (s.signs ?? []).forEach((g) => { if (g.on) add('pop', d(g.on) + 2, 0.22); if (g.mark) add('click', d(g.mark) + 2, 0.28); if (g.fix) add('whoosh-soft', d(g.fix), 0.24); });
        if (s.pos) { add('tick', d(s.pos) + 2, 0.26); if (s.pos.match) add('chime', d(s.pos.match) + 4, 0.26); }
        (s.flags ?? []).forEach((f) => add(f.tone === 'red' ? 'click' : 'pop', d(f) + 2, 0.28));
        break;
      }
      case 'docrecap': {
        const d = (c: { at?: string; delay?: number } | undefined) => (c ? at(c.at, startF, 0) + Math.round((c.delay ?? 0) * fps) : -1);
        add('whoosh-soft', d({}) + 4, 0.18);
        s.rows.forEach((r) => { add('tick', d(r) + 1, 0.18); add('pop', d(r) + 24, 0.22); });
        break;
      }
      case 'docmannequin': {
        const d = (c: { at?: string; delay?: number } | undefined) => (c ? at(c.at, startF, 0) + Math.round((c.delay ?? 0) * fps) : -1);
        (s.wear ?? []).forEach((w) => add('whoosh-soft', d(w), 0.22));
        (s.fixes ?? []).forEach((f) => add(f.issue === 'creases' ? 'whoosh-soft' : 'pop', d(f) + 2, 0.26));
        if (s.clip) add('pop', d(s.clip) + 2, 0.26);
        if (s.handle) add('click', d(s.handle) + 2, 0.3);
        (s.cards ?? []).forEach((c) => { if (c.at) add('tick', d(c) + 1, 0.2); if (c.stockOn) add(c.stock === 'none' ? 'click' : 'tick', d(c.stockOn) + 1, 0.24); });
        (s.checks ?? []).forEach((c) => add('tick', d(c) + 1, 0.24));
        (s.flags ?? []).forEach((f) => add(f.tone === 'red' ? 'click' : 'pop', d(f) + 2, 0.28));
        break;
      }
      case 'docstorefront': {
        const d = (c: { at?: string; delay?: number } | undefined) => (c ? at(c.at, startF, 0) + Math.round((c.delay ?? 0) * fps) : -1);
        for (const k of ['fix', 'clear', 'wipe'] as const) if (s[k]) add('whoosh-soft', d(s[k]), 0.28);
        for (const k of ['triangle', 'focal', 'eyeline', 'zone', 'table', 'lights'] as const) if (s[k]) add('pop', d(s[k]) + 2, 0.24);
        (s.camera ?? []).forEach((c) => add('whoosh-soft', d(c), 0.18));
        (s.callouts ?? []).forEach((c) => add(c.tone === 'red' ? 'click' : 'pop', d(c) + 2, 0.26));
        (s.flags ?? []).forEach((f) => add(f.tone === 'red' ? 'click' : 'pop', d(f) + 2, 0.28));
        break;
      }
      case 'doccolour': {
        const d = (c: { at?: string; delay?: number } | undefined) => (c ? at(c.at, startF, 0) + Math.round((c.delay ?? 0) * fps) : -1);
        if (s.sort) add('whoosh-soft', d(s.sort), 0.3);
        if (s.blocks) add('pop', d(s.blocks) + 2, 0.24);
        (s.groups ?? []).forEach((g) => add('tick', d(g) + 2, 0.24));
        if (s.gradient) add('whoosh-soft', d(s.gradient), 0.22);
        if (s.eye) add('whoosh-soft', d(s.eye), 0.2);
        (s.spot ?? []).forEach((x) => add('tick', d(x) + 1, 0.22));
        if (s.sizes) add('tick', d(s.sizes) + 2, 0.24);
        if (s.wrong) { add('click', d(s.wrong) + 2, 0.32); if (s.wrong.fix) add('whoosh-soft', d(s.wrong.fix), 0.26); }
        if (s.empty?.refill) add('whoosh-soft', d(s.empty.refill), 0.26);
        (s.flags ?? []).forEach((f) => add(f.tone === 'red' ? 'click' : 'pop', d(f) + 2, 0.28));
        break;
      }
      case 'doczones': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.zones.forEach((z) => { if (z.on) add('whoosh-soft', d(z.on, 0), 0.2); });
        (s.spot ?? []).forEach((x) => add('tick', d(x, 0) + 1, 0.24));
        (s.items ?? []).forEach((it) => { if (it.on) add('tick', d(it.on, 0) + 2, 0.18); if (it.bad) add('click', d(it.bad, 0) + 2, 0.3); if (it.move) add('whoosh-soft', d(it.move, 0), 0.24); });
        (s.people ?? []).forEach((p) => add('pop', d(p, 0) + 2, 0.24));
        (s.flags ?? []).forEach((f) => add(f.tone === 'red' ? 'click' : 'pop', d(f, 0) + 2, 0.28));
        break;
      }
      case 'docwindow': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.stores.forEach((st) => { if (st.fix) add('whoosh-soft', d(st.fix, 0), 0.26); });
        (s.callouts ?? []).forEach((c) => add(c.tone === 'red' ? 'click' : 'pop', d(c, 0) + 2, 0.28));
        break;
      }
      case 'doctransfer': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        if (s.move) { add('whoosh-soft', d(s.move, 0), 0.26); if (s.move.arrive) add('click', d(s.move.arrive, 0), 0.3); }
        (s.docs ?? []).forEach((x) => add('tick', d(x, 0) + 1, 0.24));
        (s.chips ?? []).forEach((c) => add(c.tone === 'red' ? 'click' : 'pop', d(c, 0) + 2, 0.28));
        if (s.srcCount) add('tick', d(s.srcCount, 0), 0.22);
        if (s.dstCount) add('tick', d(s.dstCount, 0), 0.22);
        break;
      }
      case 'doccount': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.rows.forEach((r) => { (r.parts ?? []).forEach((pt) => add('tick', d(pt, 0) + 1, 0.24)); if (r.recount) add('tick', d(r.recount, 0) + 2, 0.26); });
        if (s.reveal) add('whoosh-soft', d(s.reveal, 0), 0.22);
        if (s.variance) add('pop', d(s.variance, 0) + 2, 0.3);
        (s.reasons?.items ?? []).forEach((it) => { add('tick', d(it, 0) + 1, 0.2); if (it.found) add('chime', d(it.found, 0) + 2, 0.26); });
        if (s.approve) add('click', d(s.approve, 0) + 4, 0.55);
        (s.flags ?? []).forEach((f) => add(f.tone === 'red' ? 'click' : 'pop', d(f, 0) + 2, 0.3));
        break;
      }
      case 'docmrp': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        const pk = s.pack;
        if (pk?.mrpRing) add('pop', d(pk.mrpRing, 0) + 2, 0.3);
        if (pk?.taxRing) add('tick', d(pk.taxRing, 0) + 2, 0.26);
        if (pk?.scale?.low) add('pop', d(pk.scale.low, 0) + 2, 0.28);
        if (pk?.scale?.high) add('click', d(pk.scale.high, 0) + 2, 0.32);
        if (pk?.scale?.pin) add('tick', d(pk.scale.pin, 0) + 2, 0.26);
        if (pk?.sticker) { add('whoosh-soft', d(pk.sticker, 0), 0.24); if (pk.sticker.strike) add('click', d(pk.sticker.strike, 0) + 2, 0.4); if (pk.sticker.move) add('whoosh-soft', d(pk.sticker.move, 0), 0.22); }
        (s.tag?.rows ?? []).forEach((r) => { if (r.ring) add('tick', d(r.ring, 0) + 2, 0.26); });
        (s.flags ?? []).forEach((f) => add(f.tone === 'red' ? 'click' : 'pop', d(f, 0) + 2, 0.3));
        break;
      }
      case 'docface': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        if (s.pull) add('whoosh-soft', d(s.pull, 0), 0.26);
        if (s.turn) add('whoosh-soft', d(s.turn, 0), 0.22);
        if (s.goback) { add('whoosh-soft', d(s.goback, 0), 0.26); add('click', d(s.goback, 0) + 18, 0.3); }
        if (s.damage) add('click', d(s.damage, 0) + 18, 0.3);
        if (s.tags) add('tick', d(s.tags, 0) + 8, 0.26);
        if (s.sweep) add('whoosh-soft', d(s.sweep, 0), 0.2);
        s.rows.forEach((r) => r.skus.forEach((k) => {
          if (k.count) add('pop', d(k.count, 0) + 2, 0.3);
          if (k.cover) { add('whoosh-soft', d(k.cover, 0), 0.22); if (k.cover.strike) add('click', d(k.cover.strike, 0) + 2, 0.4); }
        }));
        (s.flags ?? []).forEach((f) => add(f.tone === 'red' ? 'click' : 'pop', d(f, 0) + 2, 0.3));
        break;
      }
      case 'docshelf': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        if (s.flip) add('whoosh-soft', d(s.flip, 0), 0.24);
        if (s.swap) add('whoosh-soft', d(s.swap, 0) + 2, 0.26);
        (s.flags ?? []).forEach((f) => add(f.tone === 'red' ? 'click' : 'pop', d(f, 0) + 2, 0.32));
        break;
      }
      case 'docchallan': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.remark.forEach((r, j) => add('tick', d(r, 20 + j * 30) + 1, 0.2));
        if (s.signs) { add('whoosh-soft', d(s.signs, 0), 0.22); add('whoosh-soft', d(s.signs, 0) + Math.round((s.signs.second ?? 1.2) * fps), 0.22); }
        if (s.stamp) add('click', d(s.stamp, 0) + 4, 0.6);
        break;
      }
      case 'docmatch': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        s.cols.forEach((c, j) => add('whoosh-soft', d(c, 6 + j * 10), 0.2));
        s.rows.forEach((r, j) => { if (r.at) add('tick', d(r, 0) + 2, 0.24); if (r.status) add(r.status.kind === 'ok' ? 'pop' : 'click', d(r.status, 0) + 2, 0.32); });
        if (s.badge) add('chime', d(s.badge, 0) + 2, 0.26);
        if (s.note) add('pop', d(s.note, 0) + 2, 0.26);
        break;
      }
      case 'dockeys': {
        const d = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps) : -1);
        if (s.safe?.bag) add('whoosh', d(s.safe.bag, 0), 0.3);
        if (s.safe?.shut) { add('click', d(s.safe.shut, 0) + 14, 0.6); add('tick', d(s.safe.shut, 0) + 34, 0.4); }
        if (s.safe?.drawer) add('pop', d(s.safe.drawer, 0) + 2, 0.28);
        (s.keys ?? []).forEach((k, j) => { add('tick', d(k, 10 + j * 12) + 2, 0.3); if (k.out) add('click', d(k.out, 0), 0.4); });
        if (s.holders) add('pop', d(s.holders, 0) + 2, 0.28);
        (s.register?.rows ?? []).forEach((r) => r.cells.forEach((c) => add('tick', d(c, 0) + 1, 0.18)));
        (s.never ?? []).forEach((nv) => add('pop', d(nv, 0) + 2, 0.32));
        break;
      }
      case 'docswitch': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.switches.forEach((sw, j) => {
          add('tick', d(sw, 15 + j * 25) + 2, 0.22);
          if (sw.on) add('click', d(sw.on, 0) + 1, 0.55);
          if (sw.status) add(sw.status.kind === 'note' ? 'click' : 'pop', d(sw.status, 0) + 2, 0.3);
        });
        if (s.foot) add('chime', d(s.foot, 0) + 2, 0.26);
        break;
      }
      case 'docroute': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.stops.forEach((st, j) => {
          add('whoosh-soft', d(st, 15 + j * 40), 0.2);
          add('tick', d(st, 15 + j * 40) + 22, 0.28);
          if (st.status) add(st.status.kind === 'note' ? 'click' : 'pop', d(st.status, 0) + 2, 0.32);
        });
        if (s.foot) add('chime', d(s.foot, 0) + 2, 0.26);
        break;
      }
      case 'doctally': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        s.rows.forEach((r, j) => {
          add('tick', d(r, 15 + j * 30) + 2, 0.26);
          if (r.check) add(r.actual === r.pos ? 'pop' : 'pop-high', d(r.check, 0) + 2, 0.32);
        });
        if (s.sign) add('click', d(s.sign, 0) + 4, 0.3);
        if (s.seal) add('pop', d(s.seal, 0) + 2, 0.45);
        break;
      }
      case 'docreceipt':
        s.items.forEach((x, j) => add('tick', at(x.at, startF, 20 + j * 30) + Math.round((x.delay ?? 0) * fps) + 1, 0.3));
        if (s.total) add('chime', at(s.total.at, startF, 0) + Math.round((s.total.delay ?? 0) * fps) + 2, 0.28);
        break;
      case 'docphone': {
        const d = (c: { at?: string; delay?: number }, fb: number) => at(c.at, startF, fb) + Math.round((c.delay ?? 0) * fps);
        add('whoosh-soft', startF + 2, 0.22);
        s.lines.forEach((l, j) => add(s.mode === 'message' ? 'pop-high' : s.mode === 'camera' ? 'click' : 'tick', d(l, 20 + j * 40) + 2, s.mode === 'camera' ? 0.55 : 0.3));
        (s.side?.items ?? []).forEach((x, j) => add('click', d(x, 40 + j * 40) + 2, 0.26));
        break;
      }
      case 'docaxis':
        s.pins.forEach((p, j) => add('pop', at(p.at, startF, 20 + j * 40) + Math.round((p.delay ?? 0) * fps) + 10, 0.34));
        if (s.bracket) add('tick', at(s.bracket.at, startF, 0) + Math.round((s.bracket.delay ?? 0) * fps) + 2, 0.28);
        break;
      case 'docweek':
        s.entries.forEach((e, j) => add('pop', at(e.at, startF, 20 + j * 30) + Math.round((e.delay ?? 0) * fps) + 2, 0.3));
        break;
      case 'slate':
        add('whoosh-soft', startF, 0.22);
        add('click', startF + 12, 0.6);
        break;
      case 'docbuild':
        s.parts.forEach((x, j) => add('pop', at(x.at, startF, 10 + j * 40) + Math.round((x.delay ?? 0) * fps) + 2, 0.3));
        if (s.foot) add('chime', at(s.foot.at, startF, 220) + Math.round((s.foot.delay ?? 0) * fps) + 2, 0.22);
        break;
      case 'docredact':
        s.rows.forEach((r, j) => {
          const f = at(r.at, startF, 10 + j * 60) + Math.round((r.delay ?? 0) * fps);
          add('tick', f + 2, 0.22);
          add('click', f + Math.round(fps * 1.1) + 4, 0.34);
          add('pop', (r.fixAt ? at(r.fixAt, startF, 0) + Math.round((r.fixDelay ?? 0) * fps) : f + 60) + 2, 0.28);
        });
        break;
      case 'docsplit':
        add('whoosh-soft', startF, 0.22);
        (s.focus ?? []).forEach((x) => add('click', at(x.at, startF, 0) + Math.round((x.delay ?? 0) * fps) + 1, 0.26));
        break;
      case 'doctrio':
        s.items.forEach((it, j) => add('pop', at(it.at, startF, 10 + j * 24) + Math.round((it.delay ?? 0) * fps) + 2, 0.3));
        break;
      case 'docinsert':
        add('whoosh-soft', startF, 0.2);
        (s.marks ?? []).forEach((m, j) => add(j === 2 ? 'pop-high' : 'click', at(m.at, startF, 30 + j * 30) + Math.round((m.delay ?? 0) * fps) + 2, 0.3));
        break;
      case 'tabs':
        s.tabs.forEach((t, j) => add('click', at(t.at, startF, 30 + j * 60) + Math.round((t.delay ?? 0) * fps) + 1, 0.42));
        if (s.note) add('pop-high', at(s.note.at, startF, 0) + Math.round((s.note.delay ?? 0) * fps) + 3, 0.4);
        break;
      case 'checklist':
        s.items.forEach((it, j) => {
          const f = at(it.at, startF, checkDelay(j)) + Math.round((it.delay ?? 0) * fps);
          add('click', f + 2, 0.38);
          add('tick', f + CHECK_TICK + 2, 0.3);
        });
        break;
    }
    // speech bubbles inside illustrations get a soft pop
    const visual = 'visual' in s ? s.visual : undefined;
    visual?.beats.forEach((b) => {
      if (b.bubble) add('pop-high', at(b.at, startF, 0) + Math.round((b.delay ?? 0) * fps) + 2, 0.3);
    });
  });

  const outro0 = totalFrames - Math.round(OUTRO_S * fps);
  add('whoosh', outro0 - 4, 0.38);
  add('pop', outro0 + 15, 0.45);
  return cues;
}

// Music bed level for a frame: fades in under the intro, ducks under the
// voice (fast attack, slow release), and fades out at the end.
export function musicVolume(lesson: Lesson, fps: number, totalFrames: number) {
  const base = lesson.musicVolume ?? 0.16;
  if (lesson.mixed) return () => base;
  const body0 = bodyStartFrame(fps);
  const spans = lesson.voiceover
    ? lesson.lines.map((l) => [body0 + l.start * fps, body0 + l.end * fps] as const)
    : [];
  const attack = 0.15 * fps, release = 0.5 * fps;
  return (f: number) => {
    let duck = 0;
    for (const [a, b] of spans) {
      let d = 0;
      if (f >= a && f <= b) d = 1;
      else if (f < a && f > a - attack) d = 1 - (a - f) / attack;
      else if (f > b && f < b + release) d = 1 - (f - b) / release;
      duck = Math.max(duck, d);
    }
    const fadeIn = Math.min(1, f / (INTRO_S * fps * 0.3));
    const fadeOut = Math.min(1, (totalFrames - f) / (fps * 1.2));
    // intro/outro sit a bit louder, like a sting
    const sting = f < body0 || f > totalFrames - OUTRO_S * fps ? 1.6 : 1;
    return base * sting * (1 - 0.68 * duck) * fadeIn * Math.max(0, fadeOut);
  };
}
