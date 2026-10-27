import React from 'react';
import { AbsoluteFill, Easing, Freeze, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT, OUTRO_S, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Illustration } from '../illustrations/Illustration';
import { bodyStartFrame } from '../timeline';
import type { Line, Scene } from '../types';
import type { IconName } from '../components/Icon';
import { Icon } from '../components/Icon';
import { RED } from './Report';
import { inr } from './Offer';

// Documentary mode: full-bleed reconstructed shots with slow camera moves,
// chapter cards and text cards, under a film chrome (letterbox, grain,
// vignette, small logo) with plain subtitles instead of the caption box.

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const NIGHT = '#0E0F12';
const CORAL = '#E08A6B';

// Letterbox height for the landscape frame (2.39:1 picture inside 16:9).
export const barH = (w: number, h: number) => (w > h ? Math.round((h - w / 2.39) / 2) : 0);

// Cuts with a short dip: each shot fades up over a few frames and down at the end.
export const DocShell: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { frame, duration } = useScene();
  const o = interpolate(frame, [0, 6, duration - 5, duration], [0, 1, 1, 0], clamp);
  return <AbsoluteFill style={{ opacity: o, background: NIGHT }}>{children}</AbsoluteFill>;
};

const cueOf = (at: (id: string | undefined, fb: number) => number, fps: number) => (c: { at?: string; delay?: number } | undefined, fb: number) =>
  c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity;

export const DocShot: React.FC<{ scene: Extract<Scene, { type: 'docshot' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width, height } = useVideoConfig();
  const L = useLayout();
  const R = L.isReel;
  const cue = cueOf(at, fps);
  const bar = barH(width, height);
  const freezeF = scene.freeze ? cue(scene.freeze, 30) : Infinity;
  const rewindF = scene.rewind ? cue(scene.rewind, 0) : Infinity;
  const rewinding = frame >= rewindF;
  // rewind: from its cue the picture runs backwards at 3x
  const shownF = rewinding ? Math.max(0, rewindF - (frame - rewindF) * 3) : frame;
  const frozen = frame >= freezeF || rewinding;
  const holdF = rewinding ? shownF : freezeF;
  const t = interpolate(Math.min(shownF, freezeF), [0, duration], [0, 1], clamp);
  const [s0, s1] = scene.push ?? [1, 1.05];
  const [x0, x1] = scene.pan ?? [0, 0];
  const scale = interpolate(t, [0, 1], [s0, s1], { easing: Easing.inOut(Easing.sin) });
  const tx = interpolate(t, [0, 1], [x0, x1], { easing: Easing.inOut(Easing.sin) });
  const filter = rewinding ? 'saturate(0.6) contrast(1.15) brightness(0.95)' : frozen ? 'saturate(0.12) contrast(1.06) brightness(0.86)' : scene.grade === 'mono' ? 'saturate(0.15) contrast(1.08) brightness(0.92)' : scene.grade === 'warm' ? 'saturate(1.05) sepia(0.12) contrast(1.04)' : 'saturate(0.92) contrast(1.05)';
  const pad = R ? 60 : 96;
  // per-format framing: reels can override zoom, camera and focus
  const framed = R && scene.reel
    ? {
        ...scene.visual,
        zoom: scene.reel.zoom ?? scene.visual.zoom,
        focusY: scene.reel.focusY ?? scene.visual.focusY,
        beats: scene.visual.beats.map((b, i) => (i === 0 && scene.reel?.camera !== undefined ? { ...b, camera: scene.reel.camera } : b)),
      }
    : scene.visual;
  const imgTop = bar, imgBottom = height - bar;

  const stampF = cue(scene.stamp, 8);
  const ltF = cue(scene.lowerThird, 12);
  const ltP = spring({ frame: Number.isFinite(ltF) ? frame - ltF : -1, fps, config: SPRING.soft });

  return (
    <AbsoluteFill style={{ background: NIGHT, overflow: 'hidden' }}>
      <div style={{ position: 'absolute', inset: 0, transform: `translateX(${tx + (rewinding ? Math.sin(frame * 2.3) * 7 : 0)}px) scale(${scale})`, filter }}>
        {frozen ? (
          <Freeze frame={holdF}><Illustration visual={framed} width={width} height={height} bare /></Freeze>
        ) : (
          <Illustration visual={framed} width={width} height={height} bare />
        )}
      </div>
      {frozen && !rewinding ? <div style={{ position: 'absolute', inset: 0, background: '#fff', opacity: interpolate(frame - freezeF, [0, 7], [0.55, 0], clamp) }} /> : null}
      {rewinding ? (
        <>
          <div style={{ position: 'absolute', inset: 0, background: 'repeating-linear-gradient(0deg, rgba(0,0,0,0.12) 0 2px, transparent 2px 5px)' }} />
          <div style={{ position: 'absolute', left: 0, right: 0, top: `${((frame - rewindF) * 37) % 110 - 5}%`, height: R ? 60 : 44, background: 'linear-gradient(rgba(255,255,255,0), rgba(255,255,255,0.35), rgba(255,255,255,0))' }} />
          <div style={{ position: 'absolute', left: pad, top: imgTop + (R ? 236 : 30), display: 'flex', alignItems: 'center', gap: 12, background: 'rgba(14,15,18,0.78)', color: C.surface, borderRadius: 8, padding: '8px 16px', fontFamily: FONT, fontSize: R ? 34 : 30, fontWeight: 800, letterSpacing: '0.08em' }}>
            <span style={{ color: RED }}>◀◀</span> REWIND
          </div>
        </>
      ) : null}
      {scene.tag ? (
        <div style={{ position: 'absolute', right: pad, top: imgTop + (R ? 236 : 30), fontFamily: FONT, fontSize: R ? 26 : 22, fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.92)', background: 'rgba(14,15,18,0.55)', borderRadius: 6, padding: '6px 12px' }}>{scene.tag}</div>
      ) : null}
      {scene.stamp && frame >= stampF ? (() => {
        const chars = Math.floor(interpolate(frame - stampF, [0, 22], [0, scene.stamp.text.length], clamp));
        return (
          <div style={{ position: 'absolute', left: pad, top: imgTop + (R ? (scene.tracker ? 306 : 236) : 30), fontFamily: FONT, fontSize: R ? 30 : 28, fontWeight: 650, letterSpacing: '0.04em', color: C.surface, background: 'rgba(14,15,18,0.72)', borderRadius: 8, padding: '8px 16px', display: 'flex', alignItems: 'center', gap: 12 }}>
            <span style={{ width: 12, height: 12, borderRadius: '50%', background: C.lime }} />
            {scene.stamp.text.slice(0, chars)}
          </div>
        );
      })() : null}
      {scene.lowerThird && frame >= ltF ? (
        // reels: under the stamp at the top, clear of the people
        <div style={{ position: 'absolute', left: pad, ...(R ? { top: imgTop + 236 + (scene.stamp ? 84 : 0) + (scene.tracker ? 70 : 0) } : { bottom: (height - imgBottom) + 150 }), ...(!R && scene.lowerThird.side === 'right' ? { left: 'auto', right: pad } : {}), display: 'flex', alignItems: 'stretch', gap: 0, opacity: Math.min(1, ltP * 1.5), transform: `translateX(${(1 - ltP) * (!R && scene.lowerThird.side === 'right' ? 30 : -30)}px)` }}>
          <div style={{ width: 8, background: C.lime, borderRadius: 2 }} />
          <div style={{ background: 'rgba(14,15,18,0.78)', padding: R ? '14px 24px' : '12px 22px', fontFamily: FONT }}>
            <div style={{ fontSize: R ? 40 : 38, fontWeight: 760, color: C.surface, letterSpacing: '-0.02em', lineHeight: 1.1 }}>{scene.lowerThird.name}</div>
            <div style={{ fontSize: R ? 26 : 24, fontWeight: 600, color: 'rgba(255,255,255,0.72)', marginTop: 2 }}>{scene.lowerThird.role}</div>
          </div>
        </div>
      ) : null}
      {scene.meter ? <Meter meter={scene.meter} top={R ? scene.meter.reelTop ?? 1150 : imgBottom - 330} right={R ? pad : width - pad - 460} /> : null}
      {scene.talk ? <TalkBars talk={scene.talk} left={pad} top={R ? 1150 : imgBottom - 300} /> : null}
      {scene.notes ? <Notes notes={scene.notes} right={pad} top={R ? 1060 : imgTop + 60} /> : null}
      {scene.options ? <Options options={scene.options} left={pad} top={R ? 990 : imgBottom - 450} /> : null}
      {scene.levels ? <Levels levels={scene.levels} left={pad} top={R ? 1070 : imgBottom - 300} /> : null}
      {scene.freeze && frozen ? <Callouts callouts={scene.freeze.callouts} f0={freezeF} /> : null}
      {scene.tracker ? <Tracker tracker={scene.tracker} top={imgTop + (R ? 236 : 30)} right={pad} /> : null}
      {scene.clock ? <Stopwatch clock={scene.clock} top={imgTop + (R ? 236 : 30)} right={pad} /> : null}
      {scene.flags ? <Flags flags={scene.flags} top={imgTop + (R ? 236 : 30) + (scene.tracker ? (R ? 64 : 56) : 0)} right={pad} /> : null}
      {scene.promise ? <PromiseTag promise={scene.promise} top={imgTop + (R ? 290 : 80)} right={pad + 20} /> : null}
      {scene.trip ? <Trip trip={scene.trip} left={pad} top={imgTop + (R ? 236 : 30)} /> : null}
    </AbsoluteFill>
  );
};

// Option cards that slide in beside the shot; the pick turns lime with a tick.
const Options: React.FC<{ options: NonNullable<Extract<Scene, { type: 'docshot' }>['options']>; left: number; top: number }> = ({ options, left, top }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const fs = options.items.map((it, i) => cue(it, 20 + i * 20));
  const pickF = options.pick ? cue(options.pick, Infinity) : Infinity;
  const picked = frame >= pickF;
  const pp = spring({ frame: Number.isFinite(pickF) ? frame - pickF : -1, fps, config: SPRING.pop });
  return (
    <div style={{ position: 'absolute', left, top, width: R ? 960 : 520, display: 'flex', flexDirection: 'column', gap: R ? 12 : 10, fontFamily: FONT }}>
      {options.items.map((it, i) => {
        if (frame < fs[i]) return null;
        const s = spring({ frame: frame - fs[i], fps, config: SPRING.soft });
        const isPick = picked && options.pick?.index === i;
        const dim = picked && !isPick;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14, background: isPick ? C.lime : 'rgba(255,255,255,0.94)', color: C.ink, borderRadius: 14, padding: R ? '12px 18px' : '10px 16px', boxShadow: '0 16px 30px -18px rgba(0,0,0,0.55)', opacity: Math.min(1, s * 1.4) * (dim ? 0.45 : 1), transform: `translateX(${(1 - s) * -40}px) scale(${isPick ? interpolate(pp, [0, 1], [0.96, 1.03]) : 1})`, transformOrigin: 'left center' }}>
            <span style={{ width: R ? 46 : 40, height: R ? 46 : 40, borderRadius: 10, background: isPick ? C.ink : C.lime, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
              <Icon name={isPick ? 'check' : it.icon} size={R ? 28 : 24} strokeWidth={2.4} color={isPick ? C.lime : C.ink} />
            </span>
            <span style={{ fontSize: R ? 32 : 30, fontWeight: 720, letterSpacing: '-0.01em', lineHeight: 1.2, flex: 1 }}>{it.text}</span>
            {isPick && options.pick?.label ? <span style={{ fontSize: R ? 24 : 20, fontWeight: 800, background: C.ink, color: C.lime, borderRadius: 999, padding: '4px 12px', whiteSpace: 'nowrap' }}>{options.pick.label}</span> : null}
          </div>
        );
      })}
    </div>
  );
};

// Live voice levels: each person's waveform grows left to right as they speak;
// loudness follows keyframes so a shouting voice can be seen coming down.
const Levels: React.FC<{ levels: NonNullable<Extract<Scene, { type: 'docshot' }>['levels']>; left: number; top: number }> = ({ levels, left, top }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const f0 = at(levels.at, 10) + Math.round((levels.delay ?? 0) * fps);
  const tNow = Math.max(0, (frame - f0) / fps);
  const o = interpolate(frame - f0, [0, 10], [0, 1], clamp);
  const W = R ? 760 : 640, N = R ? 52 : 46, H = R ? 64 : 56;
  const nameW = R ? 120 : 96;
  const waveW = W - nameW - 14;
  const bw = waveW / N;
  const env = (pts: [number, number][], t: number) => {
    if (t <= pts[0][0]) return pts[0][1];
    for (let k = 1; k < pts.length; k++) if (t <= pts[k][0]) {
      const [t0, v0] = pts[k - 1], [t1, v1] = pts[k];
      return v0 + ((v1 - v0) * (t - t0)) / (t1 - t0);
    }
    return pts[pts.length - 1][1];
  };
  return (
    <div style={{ position: 'absolute', left, top, width: W + 40, background: 'rgba(14,15,18,0.68)', borderRadius: 14, padding: '14px 20px 16px', fontFamily: FONT, opacity: o, display: 'flex', flexDirection: 'column', gap: 10 }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: R ? 26 : 22, fontWeight: 760, letterSpacing: '0.1em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.78)' }}>
        <span style={{ width: 11, height: 11, borderRadius: '50%', background: '#E5484D', opacity: frame % 30 < 18 ? 1 : 0.3 }} />
        {levels.title ?? 'Awaaz ka level'}
      </div>
      {levels.rows.map((r, i) => {
        const col = r.color === 'coral' ? CORAL : C.lime;
        const step = levels.seconds / N;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
            <div style={{ width: nameW, fontSize: R ? 30 : 26, fontWeight: 720, color: C.surface }}>{r.who}</div>
            <svg width={waveW} height={H}>
              <line x1={0} y1={H / 2} x2={waveW} y2={H / 2} stroke="rgba(255,255,255,0.14)" strokeWidth={2} />
              {Array.from({ length: N }, (_, k) => {
                const t = k * step;
                if (t > tNow) return null;
                const n = Math.sin(k * 12.9898 + i * 78.233) * 43758.5453;
                const amp = env(r.env, t) * (0.4 + 0.6 * (n - Math.floor(n)));
                const h = Math.max(3, amp * H);
                return <rect key={k} x={k * bw + 1} y={(H - h) / 2} width={Math.max(2, bw - 3)} height={h} rx={2} fill={col} />;
              })}
            </svg>
          </div>
        );
      })}
    </div>
  );
};

// Rings drawn round the evidence in a frozen frame, each with a label.
const Callouts: React.FC<{ callouts: NonNullable<Extract<Scene, { type: 'docshot' }>['freeze']>['callouts']; f0: number }> = ({ callouts, f0 }) => {
  const { frame, fps, at } = useScene();
  const { width, height } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const rad = R ? 74 : 64;
  return (
    <AbsoluteFill style={{ pointerEvents: 'none' }}>
      {callouts.map((c, i) => {
        const f = c.at ? cue(c, 0) : f0 + 10 + i * 18;
        if (frame < f) return null;
        const draw = interpolate(frame - f, [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
        const lab = interpolate(frame - f - 8, [0, 10], [0, 1], clamp);
        const x = (R ? c.rx ?? c.x : c.x) * width, y = (R ? c.ry ?? c.y : c.y) * height;
        const col = c.tone === 'lime' ? C.lime : RED;
        const side = (R ? c.rside ?? c.side : c.side) ?? 'right';
        const vert = side === 'up' || side === 'down';
        const dir = side === 'right' || side === 'down' ? 1 : -1;
        const reach = rad + (R ? 70 : 80);
        const lx = vert ? x : x + dir * reach, ly = vert ? y + dir * reach : y;
        const circ = 2 * Math.PI * rad;
        return (
          <React.Fragment key={i}>
            <svg width={width} height={height} style={{ position: 'absolute', inset: 0 }}>
              <circle cx={x} cy={y} r={rad} fill="none" stroke={col} strokeWidth={7} strokeDasharray={circ} strokeDashoffset={circ * (1 - draw)} strokeLinecap="round" transform={`rotate(-90 ${x} ${y})`} />
              {vert
                ? <line x1={x} y1={y + dir * rad} x2={x} y2={y + dir * rad + (ly - y - dir * rad) * lab} stroke={col} strokeWidth={5} strokeLinecap="round" />
                : <line x1={x + dir * rad} y1={y} x2={x + dir * rad + (lx - x - dir * rad) * lab} y2={y} stroke={col} strokeWidth={5} strokeLinecap="round" />}
            </svg>
            <div style={{ position: 'absolute', ...(vert
              ? { top: ly, left: Math.min(width - 300, Math.max(20, lx - 130)), transform: `translateY(${dir > 0 ? 0 : -100}%)` }
              : { top: y, ...(dir > 0 ? { left: lx } : { right: width - lx }), transform: 'translateY(-50%)' }), opacity: lab, display: 'flex', alignItems: 'stretch', fontFamily: FONT, whiteSpace: 'nowrap' }}>
              <div style={{ width: 8, background: col }} />
              <div style={{ background: 'rgba(14,15,18,0.86)', color: C.surface, fontSize: R ? 38 : 34, fontWeight: 760, letterSpacing: '-0.01em', padding: R ? '12px 22px' : '10px 20px' }}>{c.text}</div>
            </div>
          </React.Fragment>
        );
      })}
    </AbsoluteFill>
  );
};

// A small step rail in the corner of the shot: done steps ticked, the current one lit.
const Tracker: React.FC<{ tracker: { labels: string[]; active: number; steps?: { at?: string; delay?: number }[] }; top: number; right: number }> = ({ tracker, top, right }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const o = interpolate(frame, [4, 14], [0, 1], clamp);
  const d = R ? 34 : 28;
  // with step cues, the step the voice has reached is current and the ones before it are done
  const cue = cueOf(at, fps);
  const active = tracker.steps ? tracker.steps.filter((st) => frame >= cue(st, Infinity)).length - 1 : tracker.active;
  return (
    <div style={{ position: 'absolute', top, ...(R ? { left: '50%', transform: 'translateX(-50%)' } : { right }), opacity: o, display: 'flex', alignItems: 'center', gap: R ? 12 : 10, background: 'rgba(14,15,18,0.72)', borderRadius: 999, padding: R ? '10px 20px' : '8px 18px', fontFamily: FONT, whiteSpace: 'nowrap' }}>
      {tracker.labels.map((l, i) => {
        const done = i < active, cur = i === active;
        return (
          <React.Fragment key={i}>
            {i ? <div style={{ width: R ? 22 : 20, height: 3, borderRadius: 2, background: done || cur ? C.lime : 'rgba(255,255,255,0.25)' }} /> : null}
            <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
              <div style={{ width: d, height: d, borderRadius: '50%', display: 'grid', placeItems: 'center', fontSize: R ? 19 : 16, fontWeight: 800, background: done || cur ? C.lime : 'transparent', color: C.ink, border: `2px solid ${done || cur ? C.lime : 'rgba(255,255,255,0.4)'}`, boxShadow: cur ? `0 0 0 ${R ? 5 : 4}px rgba(197,248,42,0.28)` : 'none' }}>
                {done ? '✓' : <span style={{ color: cur ? C.ink : 'rgba(255,255,255,0.6)' }}>{i + 1}</span>}
              </div>
              <span style={{ fontSize: R ? 26 : 22, fontWeight: cur ? 780 : 620, color: cur ? C.surface : done ? 'rgba(255,255,255,0.75)' : 'rgba(255,255,255,0.45)' }}>{l}</span>
            </div>
          </React.Fragment>
        );
      })}
    </div>
  );
};

// A thin rising line for a feeling (e.g. anger) over the shot.
const Meter: React.FC<{ meter: NonNullable<Extract<Scene, { type: 'docshot' }>['meter']>; top: number; right: number }> = ({ meter, top, right }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const cue = cueOf(at, fps);
  const pts = meter.points.map((p, i) => ({ f: cue(p, 20 + i * 40), v: p.value }));
  const W = L.isReel ? 520 : 460, H = L.isReel ? 220 : 200;
  const shown = pts.filter((p) => frame >= p.f);
  if (!shown.length) return null;
  const last = shown[shown.length - 1];
  const grow = interpolate(frame - last.f, [0, 14], [0, 1], clamp);
  const seq = [{ x: 0, v: 0.12 }, ...pts.map((p, i) => ({ x: (i + 1) / pts.length, v: p.v }))];
  const n = shown.length;
  const path = seq.slice(0, n + 1).map((p, i) => {
    const prev = seq[Math.max(0, i - 1)];
    const isLast = i === n;
    const x = (isLast ? prev.x + (p.x - prev.x) * grow : p.x) * (W - 20) + 10;
    const v = isLast ? prev.v + (p.v - prev.v) * grow : p.v;
    return `${i ? 'L' : 'M'}${x.toFixed(1)} ${(H - 30 - v * (H - 60)).toFixed(1)}`;
  }).join(' ');
  const cur = seq[n - 1].v + (seq[n].v - seq[n - 1].v) * grow;
  return (
    <div style={{ position: 'absolute', right, top, width: W, height: H, background: 'rgba(14,15,18,0.62)', borderRadius: 14, fontFamily: FONT }}>
      <div style={{ position: 'absolute', left: 18, top: 12, fontSize: L.isReel ? 28 : 24, fontWeight: 760, letterSpacing: '0.1em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.85)' }}>{meter.label}</div>
      <div style={{ position: 'absolute', right: 18, top: 10, fontSize: L.isReel ? 34 : 30, fontWeight: 800, color: cur > 0.6 ? RED : C.surface, fontVariantNumeric: 'tabular-nums' }}>{meter.hideValue ? '' : Math.round(cur * 100)}</div>
      <svg width={W} height={H} style={{ position: 'absolute', inset: 0 }}>
        <line x1={10} y1={H - 30} x2={W - 10} y2={H - 30} stroke="rgba(255,255,255,0.25)" strokeWidth={2} />
        <path d={path} stroke={RED} strokeWidth={5} fill="none" strokeLinejoin="round" strokeLinecap="round" />
      </svg>
    </div>
  );
};

// Who is talking, as a strip per person filling in over time.
const TalkBars: React.FC<{ talk: NonNullable<Extract<Scene, { type: 'docshot' }>['talk']>; left: number; top: number }> = ({ talk, left, top }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const f0 = at(talk.at, 10);
  const tNow = Math.max(0, (frame - f0) / fps);
  const W = L.isReel ? 760 : 620;
  const o = interpolate(frame - f0, [0, 10], [0, 1], clamp);
  return (
    <div style={{ position: 'absolute', left, top, width: W + 40, background: 'rgba(14,15,18,0.62)', borderRadius: 14, padding: '16px 20px', fontFamily: FONT, opacity: o, display: 'flex', flexDirection: 'column', gap: 12 }}>
      <div style={{ fontSize: L.isReel ? 26 : 22, fontWeight: 760, letterSpacing: '0.1em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.75)' }}>Kaun bol raha hai</div>
      {talk.rows.map((r, i) => (
        <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
          <div style={{ width: L.isReel ? 120 : 100, fontSize: L.isReel ? 30 : 26, fontWeight: 720, color: C.surface }}>{r.who}</div>
          <div style={{ position: 'relative', flex: 1, height: L.isReel ? 30 : 26, borderRadius: 6, background: 'rgba(255,255,255,0.1)' }}>
            {r.segments.map(([a, b], k) => {
              if (tNow < a) return null;
              const e = Math.min(b, tNow);
              return <div key={k} style={{ position: 'absolute', left: `${(a / talk.seconds) * 100}%`, width: `${((e - a) / talk.seconds) * 100}%`, top: 0, bottom: 0, borderRadius: 6, background: r.color === 'coral' ? CORAL : C.lime }} />;
            })}
          </div>
        </div>
      ))}
    </div>
  );
};

// Handwritten-style notes appearing beside the shot.
const Notes: React.FC<{ notes: NonNullable<Extract<Scene, { type: 'docshot' }>['notes']>; right: number; top: number }> = ({ notes, right, top }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const cue = cueOf(at, fps);
  const fs = notes.items.map((it, i) => cue(it, 20 + i * 30));
  if (frame < fs[0] - 8) return null;
  const o = interpolate(frame - fs[0] + 8, [0, 10], [0, 1], clamp);
  return (
    <div style={{ position: 'absolute', right, top, width: L.isReel ? 640 : 540, background: '#FFFDF5', borderRadius: 10, padding: '18px 26px 22px', fontFamily: FONT, opacity: o, transform: 'rotate(-2deg)', boxShadow: '0 30px 60px -30px rgba(0,0,0,0.7)', backgroundImage: 'repeating-linear-gradient(#FFFDF5 0 47px, #DCE5F1 47px 49px)' }}>
      {notes.title ? <div style={{ fontSize: L.isReel ? 28 : 24, fontWeight: 760, letterSpacing: '0.1em', textTransform: 'uppercase', color: C.muted, marginBottom: 6 }}>{notes.title}</div> : null}
      {notes.items.map((it, i) => {
        if (frame < fs[i]) return null;
        const k = interpolate(frame - fs[i], [0, 14], [0, 1], clamp);
        return (
          <div key={i} style={{ fontSize: L.isReel ? 38 : 34, fontWeight: 680, lineHeight: '48px', color: C.ink, display: 'flex', gap: 12 }}>
            <span style={{ color: C.inkSoft }}>—</span>
            <span style={{ clipPath: `inset(0 ${100 - k * 100}% 0 0)` }}>{it.text}</span>
          </div>
        );
      })}
    </div>
  );
};

export const Chapter: React.FC<{ scene: Extract<Scene, { type: 'chapter' }> }> = ({ scene }) => {
  const { frame, fps } = useScene();
  const L = useLayout();
  const p = spring({ frame: frame - 4, fps, config: { damping: 30, stiffness: 60, mass: 1 } });
  const line = interpolate(frame, [8, 30], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill style={{ background: NIGHT, alignItems: 'center', justifyContent: 'center', fontFamily: FONT }}>
      <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18 }}>
        <div style={{ fontSize: L.isReel ? 32 : 28, fontWeight: 760, letterSpacing: '0.3em', textTransform: 'uppercase', color: C.lime, opacity: p }}>{scene.num}</div>
        <div style={{ width: (L.isReel ? 240 : 300) * line, height: 2, background: 'rgba(255,255,255,0.4)' }} />
        <div style={{ fontSize: L.isReel ? 110 : 128, fontWeight: 780, letterSpacing: interpolate(p, [0, 1], [0.04, -0.035]) + 'em', color: C.surface, opacity: p, transform: `translateY(${(1 - p) * 16}px)` }}>{scene.title}</div>
        {scene.sub ? <div style={{ fontSize: L.isReel ? 36 : 34, fontWeight: 560, color: 'rgba(255,255,255,0.7)', opacity: p }}>{scene.sub}</div> : null}
      </div>
    </AbsoluteFill>
  );
};

export const DocCard: React.FC<{ scene: Extract<Scene, { type: 'doccard' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = cueOf(at, fps);
  const fs = scene.lines.map((l, i) => cue(l, 10 + i * 40));
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  return (
    <AbsoluteFill style={{ background: NIGHT, alignItems: 'center', justifyContent: 'center', fontFamily: FONT }}>
      <div style={{ width: R ? 900 : 1360, display: 'flex', flexDirection: 'column', gap: R ? 30 : 26, marginTop: R ? -120 : 0 }}>
        {scene.kicker ? <div style={{ fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: k }}>{scene.kicker}</div> : null}
        {scene.lines.map((l, i) => {
          if (frame < fs[i]) return null;
          const p = interpolate(frame - fs[i], [0, 16], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
          const latest = fs.reduce((acc, f, j) => (frame >= f ? j : acc), -1) === i;
          return (
            <div key={i} style={{ display: 'flex', gap: 24, alignItems: 'baseline', opacity: p * (latest || !scene.numbered ? 1 : 0.55), transform: `translateY(${(1 - p) * 14}px)` }}>
              {scene.numbered ? <span style={{ fontSize: R ? 44 : 48, fontWeight: 800, color: C.lime, fontVariantNumeric: 'tabular-nums' }}>{i + 1}</span> : null}
              <span style={{ fontSize: scene.numbered ? (R ? 58 : 66) : (R ? 60 : 70), fontWeight: 740, color: C.surface, letterSpacing: '-0.03em', lineHeight: 1.15 }}>{l.text}</span>
            </div>
          );
        })}
        {scene.source && frame >= fs[0] + 20 ? (
          <div style={{ marginTop: 8, fontSize: R ? 26 : 24, fontWeight: 560, color: 'rgba(255,255,255,0.5)', letterSpacing: '0.02em', opacity: interpolate(frame - fs[0] - 20, [0, 12], [0, 1], clamp) }}>{scene.source}</div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// The method as a rail of numbered steps. Reveal mode lights each step on its
// cue; chapter mode (active) names one step big and fills the rail up to it.
export const StepCard: React.FC<{ scene: Extract<Scene, { type: 'stepcard' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const n = scene.steps.length;
  const chapter = scene.active !== undefined;
  const a = scene.active ?? -1;
  const litF = scene.steps.map((_, i) => (chapter ? (i < a ? -100 : i === a ? 18 : Infinity) : cue(scene.reveal?.[i], 10 + i * 20)));
  const p = spring({ frame: frame - 4, fps, config: { damping: 30, stiffness: 60, mass: 1 } });
  const lit = (i: number) => frame >= litF[i];
  const node = (i: number, size: number, font: number) => {
    const k = spring({ frame: Number.isFinite(litF[i]) ? frame - litF[i] : -1, fps, config: SPRING.pop });
    const on = lit(i);
    const done = chapter && i < a;
    return (
      <div style={{ width: size, height: size, borderRadius: '50%', flexShrink: 0, display: 'grid', placeItems: 'center', fontSize: font, fontWeight: 800, fontVariantNumeric: 'tabular-nums',
        background: on ? C.lime : 'transparent', color: on ? C.ink : 'rgba(255,255,255,0.45)', border: `3px solid ${on ? C.lime : 'rgba(255,255,255,0.3)'}`,
        transform: `scale(${on && !done ? interpolate(k, [0, 1], [0.7, 1]) : 1})`, boxShadow: on && i === a ? '0 0 0 10px rgba(197,248,42,0.22)' : 'none' }}>
        {done ? '✓' : i + 1}
      </div>
    );
  };
  // segment i joins node i to node i+1; it fills as node i+1 lights
  const seg = (i: number) => (chapter ? (i < a - 1 ? 1 : i === a - 1 ? interpolate(frame, [4, 20], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) }) : 0) : interpolate(frame, [litF[i + 1] - 12, litF[i + 1]], [0, 1], clamp));

  const longest = Math.max(...scene.steps.map((st) => st.length));
  if (!chapter && (R || n > 5 || (n >= 4 && longest > 16))) {
    // reel reveal (and landscape with more than five steps, or four or more long ones): a vertical list
    const z = R ? (n > 5 ? { node: 88, nf: 40, tf: 60, seg: 26, w: 820, mt: -100, kb: 34, gap: 28 } : { node: 112, nf: 50, tf: 80, seg: 54, w: 760, mt: -160, kb: 40, gap: 34 }) : { node: 62, nf: 28, tf: 50, seg: 18, w: 900, mt: -40, kb: 24, gap: 26 };
    return (
      <AbsoluteFill style={{ background: NIGHT, alignItems: 'center', justifyContent: 'center', fontFamily: FONT }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 0, marginTop: z.mt, width: z.w }}>
          {scene.kicker ? <div style={{ fontSize: R ? 30 : 24, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: p, marginBottom: z.kb }}>{scene.kicker}</div> : null}
          {scene.steps.map((st, i) => (
            <div key={i}>
              <div style={{ display: 'flex', alignItems: 'center', gap: z.gap }}>
                {node(i, z.node, z.nf)}
                <span style={{ fontSize: z.tf, fontWeight: 780, letterSpacing: '-0.035em', color: lit(i) ? C.surface : 'rgba(255,255,255,0.25)' }}>{st}</span>
              </div>
              {i < n - 1 ? <div style={{ marginLeft: z.node / 2 - 2, width: 4, height: z.seg, background: 'rgba(255,255,255,0.18)', position: 'relative' }}><div style={{ position: 'absolute', left: 0, top: 0, width: 4, height: `${seg(i) * 100}%`, background: C.lime }} /></div> : null}
            </div>
          ))}
        </div>
      </AbsoluteFill>
    );
  }

  const railW = chapter ? (R ? 880 : 1100) : 1500;
  const size = chapter ? (R ? 58 : 64) : 120;
  const font = chapter ? (R ? 26 : 28) : 52;
  const labF = chapter ? (R ? 30 : 30) : 52;
  const gapW = (railW - size * n) / (n - 1);
  return (
    <AbsoluteFill style={{ background: NIGHT, alignItems: 'center', justifyContent: 'center', fontFamily: FONT }}>
      <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: chapter ? (R ? 26 : 22) : 50, marginTop: R ? -160 : 0 }}>
        {chapter ? (
          <>
            <div style={{ fontSize: R ? 32 : 28, fontWeight: 760, letterSpacing: '0.3em', textTransform: 'uppercase', color: C.lime, opacity: p }}>{scene.kicker ?? `Kadam ${a + 1} / ${n}`}</div>
            <div style={{ fontSize: R ? 130 : 150, fontWeight: 790, letterSpacing: interpolate(p, [0, 1], [0.04, -0.04]) + 'em', color: C.surface, opacity: p, transform: `translateY(${(1 - p) * 18}px)`, marginBottom: R ? 40 : 46 }}>{scene.steps[a]}</div>
          </>
        ) : scene.kicker ? (
          <div style={{ fontSize: 30, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: p }}>{scene.kicker}</div>
        ) : null}
        <div style={{ position: 'relative', width: railW, height: size + (labF + 26) }}>
          {scene.steps.slice(0, -1).map((_, i) => (
            <div key={i} style={{ position: 'absolute', left: size * (i + 1) + gapW * i + 10, top: size / 2 - 2, width: gapW - 20, height: 4, borderRadius: 2, background: 'rgba(255,255,255,0.18)' }}>
              <div style={{ width: `${seg(i) * 100}%`, height: 4, borderRadius: 2, background: C.lime }} />
            </div>
          ))}
          {scene.steps.map((st, i) => (
            <div key={i} style={{ position: 'absolute', left: (size + gapW) * i, top: 0, width: size, display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
              {node(i, size, font)}
              <div style={{ marginTop: chapter ? 16 : 24, fontSize: labF, fontWeight: i === a || (!chapter && lit(i)) ? 780 : 620, whiteSpace: 'nowrap', letterSpacing: '-0.02em', color: i === a || (!chapter && lit(i)) ? C.surface : lit(i) ? 'rgba(255,255,255,0.7)' : 'rgba(255,255,255,0.3)' }}>{st}</div>
            </div>
          ))}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// A close-up "insert" on the counter: the bill beside the shelf tag with the
// prices ringed, or the old tag peeled off and the corrected one put up.
export const DocInsert: React.FC<{ scene: Extract<Scene, { type: 'docinsert' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width, height } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const m = (i: number) => cue(scene.marks?.[i], 30 + i * 30);
  const push = interpolate(frame, [0, duration], [1, 1.06], clamp);
  const ringP = (i: number) => interpolate(frame - m(i), [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });

  // pathLength normalises the ellipse so the draw-on never leaks a stub before its cue
  const ring = (w: number, h: number, p: number, color = RED) => (p <= 0 ? null : (
    <svg width={w + 40} height={h + 40} style={{ position: 'absolute', left: -20, top: -20, overflow: 'visible', pointerEvents: 'none' }}>
      <ellipse cx={w / 2 + 20} cy={h / 2 + 20} rx={w / 2 + 14} ry={h / 2 + 2} fill="none" stroke={color} strokeWidth={6} pathLength={100} strokeDasharray="100 100" strokeDashoffset={100 * (1 - p)} strokeLinecap="round" transform={`rotate(-8 ${w / 2 + 20} ${h / 2 + 20})`} />
    </svg>
  ));

  const label = (price: string, k: number, extra?: React.CSSProperties) => (
    <div style={{ position: 'relative', fontFamily: FONT, width: R ? 330 : 320, background: '#FFFFFF', border: `3px solid ${C.ink}`, borderRadius: 10, overflow: 'hidden', boxShadow: '0 22px 40px -24px rgba(0,0,0,0.6)', ...extra }}>
      <div style={{ height: 22, background: C.lime }} />
      <div style={{ padding: '12px 20px 14px' }}>
        <div style={{ fontSize: 24, fontWeight: 700, color: C.inkSoft }}>{scene.item}</div>
        <div style={{ position: 'relative', display: 'inline-block', fontSize: 92, fontWeight: 820, letterSpacing: '-0.04em', lineHeight: 1.05, color: C.ink }}>
          {price}
          {k >= 0 ? ring(R ? 190 : 185, 96, ringP(k)) : null}
        </div>
        <div style={{ display: 'flex', gap: 3, marginTop: 6, height: 26 }}>
          {Array.from({ length: 26 }, (_, i) => <div key={i} style={{ width: i % 3 ? 3 : 6, background: C.ink, opacity: 0.85 }} />)}
        </div>
      </div>
    </div>
  );

  const shelfEdge = (children: React.ReactNode) => (
    <div style={{ position: 'relative', width: R ? 780 : 760 }}>
      {/* bottoms of the rice sacks on the shelf above the edge */}
      <div style={{ display: 'flex', gap: 14, paddingLeft: 20, height: 120, alignItems: 'flex-end', overflow: 'hidden' }}>
        {Array.from({ length: 6 }, (_, i) => (
          <div key={i} style={{ width: 110, height: 150, borderRadius: '30px 30px 6px 6px', background: ['#EFE6D3', '#E2D2B0', '#F3EEE2'][i % 3], border: '2px solid rgba(21,23,28,0.12)', position: 'relative', flexShrink: 0 }}>
            <div style={{ position: 'absolute', left: 12, right: 12, top: 40, height: 34, borderRadius: 4, background: ['#C9785B', '#6E8B7A', '#D9A441'][i % 3] }} />
          </div>
        ))}
      </div>
      <div style={{ height: 64, background: '#F4F1E6', border: `2px solid ${C.borderStrong}`, borderRadius: 6 }} />
      <div style={{ position: 'absolute', left: R ? 230 : 220, top: 108 }}>{children}</div>
    </div>
  );

  let body: React.ReactNode;
  if (scene.variant === 'compare') {
    const items: [number, string][] = [[150, '64.00'], [0, scene.bill ?? ''], [120, '120.00'], [90, '45.00']];
    const receipt = (
      <div style={{ position: 'relative', width: R ? 470 : 440, background: '#FFFEFA', padding: '30px 34px 50px', transform: 'rotate(-4deg)', boxShadow: '0 30px 50px -30px rgba(0,0,0,0.65)', clipPath: 'polygon(0 0, 100% 0, 100% calc(100% - 14px), 95% 100%, 90% calc(100% - 14px), 85% 100%, 80% calc(100% - 14px), 75% 100%, 70% calc(100% - 14px), 65% 100%, 60% calc(100% - 14px), 55% 100%, 50% calc(100% - 14px), 45% 100%, 40% calc(100% - 14px), 35% 100%, 30% calc(100% - 14px), 25% 100%, 20% calc(100% - 14px), 15% 100%, 10% calc(100% - 14px), 5% 100%, 0 calc(100% - 14px))', fontFamily: 'ui-monospace, Menlo, monospace' }}>
        <div style={{ textAlign: 'center', fontFamily: FONT, fontSize: 24, fontWeight: 800, letterSpacing: '0.18em' }}>TAX INVOICE</div>
        <div style={{ height: 10, width: 200, margin: '10px auto 0', background: C.sunken, borderRadius: 3 }} />
        <div style={{ borderTop: '3px dashed #B9BBC2', margin: '20px 0 14px' }} />
        {items.map(([w, amt], i) => (
          <div key={i} style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', height: 54, fontSize: 28, fontWeight: i === 1 ? 800 : 600, color: i === 1 ? C.ink : C.inkSoft }}>
            {i === 1 ? <span style={{ fontFamily: FONT, fontSize: 26, fontWeight: 760 }}>{scene.item}</span> : <span style={{ width: w, height: 12, background: '#D6D6CF', borderRadius: 3 }} />}
            <span style={{ position: 'relative' }}>
              {amt}
              {i === 1 ? ring(104, 34, ringP(0)) : null}
            </span>
          </div>
        ))}
        <div style={{ borderTop: '3px dashed #B9BBC2', margin: '14px 0 12px' }} />
        <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 30, fontWeight: 800 }}>
          <span style={{ fontFamily: FONT }}>TOTAL</span><span>478.00</span>
        </div>
      </div>
    );
    const bp = spring({ frame: frame - m(2), fps, config: SPRING.pop });
    const badge = frame >= m(2) ? (
      <div style={{ position: 'absolute', ...(R ? { left: '50%', top: 900 } : { left: '50%', top: 660 }), transform: `translateX(-50%) scale(${interpolate(bp, [0, 1], [0.6, 1])})`, opacity: Math.min(1, bp * 2), background: C.ink, color: C.surface, borderRadius: 999, padding: '14px 30px', fontFamily: FONT, fontSize: R ? 44 : 42, fontWeight: 780, whiteSpace: 'nowrap', border: `3px solid ${RED}` }}>
        {scene.diff}
      </div>
    ) : null;
    body = R ? (
      <>
        <div style={{ position: 'absolute', left: 100, top: 300, transform: 'scale(1.18)', transformOrigin: '0 0' }}>{receipt}</div>
        <div style={{ position: 'absolute', right: 80, top: 1000, transform: 'rotate(2deg) scale(1.15)', transformOrigin: '100% 0' }}>{label(scene.tag, 1)}</div>
        {badge}
      </>
    ) : (
      <>
        <div style={{ position: 'absolute', left: 300, top: 175, transform: 'scale(1.12)', transformOrigin: '0 0' }}>{receipt}</div>
        <div style={{ position: 'absolute', left: 1120, top: 300, transform: 'rotate(2deg) scale(1.2)', transformOrigin: '0 0' }}>{label(scene.tag, 1)}</div>
        {badge}
      </>
    );
  } else {
    const off = interpolate(frame - m(0), [0, 22], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) });
    const inP = spring({ frame: frame - m(1), fps, config: SPRING.soft });
    const np = spring({ frame: frame - m(2), fps, config: SPRING.soft });
    const tags = (
      <div style={{ position: 'relative' }}>
        {off < 1 ? <div style={{ position: 'absolute', left: 0, top: 0, transform: `translate(${off * -60}px, ${off * 420}px) rotate(${off * -24}deg)`, opacity: 1 - off * 0.9 }}>{label(scene.tag, -1)}</div> : null}
        {frame >= m(1) ? (
          <div style={{ position: 'absolute', left: 0, top: 0, transform: `translateY(${(1 - inP) * -260}px)`, opacity: Math.min(1, inP * 2) }}>
            {label(scene.next ?? '', -1)}
            <div style={{ position: 'absolute', right: -24, top: -22, background: C.lime, color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '4px 16px', fontFamily: FONT, fontSize: 24, fontWeight: 800, transform: `scale(${interpolate(inP, [0.6, 1], [0, 1], clamp)})` }}>Naya tag</div>
          </div>
        ) : null}
      </div>
    );
    const note = scene.note && frame >= m(2) ? (
      <div style={{ position: 'absolute', ...(R ? { left: 90, right: 90, top: 1000 } : { right: 120, top: 300, width: 520 }), transform: `translateY(${(1 - np) * 40}px)`, opacity: Math.min(1, np * 1.6), background: '#FFFFFF', borderRadius: 22, padding: '22px 28px', boxShadow: '0 30px 60px -34px rgba(0,0,0,0.7)', fontFamily: FONT }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, fontSize: R ? 26 : 22, fontWeight: 780, letterSpacing: '0.1em', textTransform: 'uppercase', color: C.muted }}>
          <span style={{ width: 14, height: 14, borderRadius: '50%', background: C.lime, border: `2px solid ${C.ink}` }} />Team update
        </div>
        <div style={{ marginTop: 10, fontSize: R ? 38 : 34, fontWeight: 700, lineHeight: 1.3, color: C.ink }}>{scene.note}</div>
      </div>
    ) : null;
    body = R ? (
      <>
        <div style={{ position: 'absolute', left: 70, top: 330, transform: 'scale(1.15)', transformOrigin: '0 0' }}>{shelfEdge(tags)}</div>
        {note}
      </>
    ) : (
      <>
        <div style={{ position: 'absolute', left: 130, top: 180, transform: 'scale(1.3)', transformOrigin: '0 0' }}>{shelfEdge(tags)}</div>
        {note}
      </>
    );
  }

  return (
    <AbsoluteFill style={{ background: '#CFC7BA', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, background: 'repeating-linear-gradient(90deg, rgba(255,255,255,0.05) 0 3px, rgba(0,0,0,0.03) 3px 7px), radial-gradient(ellipse at 40% 40%, #DAD3C7 0%, #C2B9AA 100%)' }}>
        {body}
      </div>
    </AbsoluteFill>
  );
};

// Close-up of a pinned policy notice. Marks run a highlighter over a line and
// add a handwritten note; sticky notes slap onto the board for a recap.
export const DocMemo: React.FC<{ scene: Extract<Scene, { type: 'docmemo' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const R = useLayout().isReel;
  const { height } = useVideoConfig();
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.05], clamp);
  const marks = (scene.marks ?? []).map((m, i) => ({ ...m, f: cue(m, 30 + i * 40) }));
  const stF = (scene.stickies ?? []).map((st, i) => cue(st, 30 + i * 30));
  const sheet = R ? { x: 70, y: 280, w: 940, lh: 112, top: 170 } : { x: 190, y: 190, w: 880, lh: 104, top: 160 };
  const lineY = (i: number) => sheet.top + i * sheet.lh;
  const STICKY = [C.lime, '#F5E27A', '#F5B8C4', '#BFE0F5'];
  return (
    <AbsoluteFill style={{ background: '#D8CFC2', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, background: 'radial-gradient(ellipse at 40% 40%, #E6DED2 0%, #CFC5B6 100%)' }}>
        {/* the sheet */}
        <div style={{ position: 'absolute', left: sheet.x, top: sheet.y, width: sheet.w, height: sheet.top + scene.lines.length * sheet.lh + 40, background: '#FFFFFF', borderRadius: 6, boxShadow: '0 30px 60px -30px rgba(0,0,0,0.55)', transform: 'rotate(-1.2deg)', fontFamily: FONT }}>
          <div style={{ position: 'absolute', left: sheet.w / 2 - 50, top: -16, width: 100, height: 34, background: 'rgba(240,235,220,0.85)', transform: 'rotate(2deg)' }} />
          <div style={{ margin: '34px 40px 0', background: C.ink, borderRadius: 6, padding: R ? '14px 22px' : '12px 22px', color: C.lime, fontSize: R ? 40 : 38, fontWeight: 800, letterSpacing: '0.08em' }}>{scene.title}</div>
          {scene.lines.map((ln, i) => {
            const m = marks.find((x) => x.line === i);
            const hp = m ? interpolate(frame - m.f, [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) }) : 0;
            const np = m ? interpolate(frame - m.f - 10, [0, 12], [0, 1], clamp) : 0;
            return (
              <div key={i} style={{ position: 'absolute', left: 44, right: 40, top: lineY(i), display: 'flex', flexDirection: 'column', gap: 6 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
                  <span style={{ width: 14, height: 14, borderRadius: '50%', background: C.ink, flexShrink: 0 }} />
                  <span style={{ position: 'relative', fontSize: R ? 40 : 40, fontWeight: 700, color: C.ink, letterSpacing: '-0.01em' }}>
                    <span style={{ position: 'absolute', left: -6, right: `calc(${(1 - hp) * 100}% - 6px)`, top: '18%', bottom: '8%', background: 'rgba(197,248,42,0.6)', borderRadius: 4 }} />
                    <span style={{ position: 'relative' }}>{ln}</span>
                  </span>
                </div>
                {m?.note && np > 0 && R ? <div style={{ marginLeft: 32, fontSize: 32, fontWeight: 720, fontStyle: 'italic', color: '#B4492F', opacity: np }}>↳ {m.note}</div> : null}
              </div>
            );
          })}
        </div>
        {/* margin notes (landscape) */}
        {!R ? marks.map((m, i) => {
          if (!m.note) return null;
          const np = interpolate(frame - m.f - 10, [0, 12], [0, 1], clamp);
          if (np <= 0) return null;
          const y = sheet.y + lineY(m.line) + 6;
          return (
            <div key={i} style={{ position: 'absolute', left: sheet.x + sheet.w + 40, top: y, display: 'flex', alignItems: 'center', gap: 14, opacity: np, transform: `translateX(${(1 - np) * -20}px)`, fontFamily: FONT }}>
              <span style={{ fontSize: 44, fontWeight: 800, color: '#B4492F' }}>←</span>
              <span style={{ fontSize: 38, fontWeight: 740, fontStyle: 'italic', color: '#B4492F', maxWidth: 700, lineHeight: 1.2 }}>{m.note}</span>
            </div>
          );
        }) : null}
        {/* sticky notes */}
        {(scene.stickies ?? []).map((st, i) => {
          if (frame < stF[i]) return null;
          const s = spring({ frame: frame - stF[i], fps, config: { damping: 12, stiffness: 180, mass: 0.7 } });
          const rot = [-4, 3, -2, 4][i % 4];
          const pos = R ? { left: 70 + i * 316, top: Math.min(height - 760, 1010) } : { left: sheet.x + sheet.w + 70 + (i % 2) * 20, top: 190 + i * 210 };
          return (
            <div key={i} style={{ position: 'absolute', ...pos, width: R ? 296 : 330, minHeight: R ? 170 : 170, background: STICKY[i % STICKY.length], borderRadius: 4, padding: R ? '18px 20px' : '20px 24px', boxShadow: '0 22px 30px -18px rgba(0,0,0,0.5)', transform: `rotate(${rot}deg) scale(${interpolate(s, [0, 1], [1.3, 1])})`, opacity: Math.min(1, s * 2), fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: 6 }}>
              <span style={{ fontSize: R ? 26 : 26, fontWeight: 800, color: 'rgba(21,23,28,0.55)' }}>{i + 1}</span>
              <span style={{ fontSize: R ? 36 : 40, fontWeight: 800, color: C.ink, letterSpacing: '-0.02em', lineHeight: 1.1 }}>{st.text}</span>
            </div>
          );
        })}
        {scene.tag ? <div style={{ position: 'absolute', right: R ? 60 : 96, top: R ? 236 : 168, fontFamily: FONT, fontSize: R ? 26 : 22, fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.95)', background: 'rgba(14,15,18,0.6)', borderRadius: 6, padding: '6px 12px' }}>{scene.tag}</div> : null}
      </div>
    </AbsoluteFill>
  );
};

// A research result as bars growing to their values, with a caption.
export const DocStat: React.FC<{ scene: Extract<Scene, { type: 'docstat' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const fs = scene.bars.map((b, i) => cue(b, 10 + i * 30));
  const capF = scene.caption ? cue(scene.caption, 200) : Infinity;
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  const trackW = R ? 660 : 1100;
  const cp = interpolate(frame - capF, [0, 14], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: NIGHT, alignItems: 'center', justifyContent: 'center', fontFamily: FONT }}>
      <div style={{ width: R ? 920 : 1400, display: 'flex', flexDirection: 'column', gap: R ? 44 : 40, marginTop: R ? -140 : 0 }}>
        {scene.kicker ? <div style={{ fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: k }}>{scene.kicker}</div> : null}
        {scene.bars.map((b, i) => {
          const p = interpolate(frame - fs[i], [0, 26], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
          const shown = frame >= fs[i];
          return (
            <div key={i} style={{ display: 'flex', flexDirection: 'column', gap: 12, opacity: shown ? 1 : 0.25 }}>
              <div style={{ fontSize: R ? 38 : 36, fontWeight: 700, color: C.surface }}>{b.label}</div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 24 }}>
                <div style={{ position: 'relative', width: trackW, height: R ? 56 : 52, borderRadius: 12, background: 'rgba(255,255,255,0.08)', flexShrink: 0 }}>
                  <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: `${b.value * p}%`, borderRadius: 12, background: b.hl ? C.lime : '#8E9098' }} />
                </div>
                <div style={{ fontSize: R ? 64 : 72, fontWeight: 800, color: b.hl ? C.lime : C.surface, fontVariantNumeric: 'tabular-nums', minWidth: 160 }}>{Math.round(b.value * p)}%</div>
              </div>
            </div>
          );
        })}
        {scene.caption && frame >= capF ? <div style={{ fontSize: R ? 40 : 42, fontWeight: 720, color: C.surface, opacity: cp, transform: `translateY(${(1 - cp) * 10}px)`, lineHeight: 1.25 }}>{scene.caption.text}</div> : null}
        {scene.source ? <div style={{ fontSize: R ? 24 : 22, fontWeight: 560, color: 'rgba(255,255,255,0.5)', opacity: k }}>{scene.source}</div> : null}
      </div>
    </AbsoluteFill>
  );
};

// Clapperboard title card. The stick claps shut, then the take's title lands.
export const Slate: React.FC<{ scene: Extract<Scene, { type: 'slate' }> }> = ({ scene }) => {
  const { frame, fps } = useScene();
  const R = useLayout().isReel;
  const clapF = 12;
  const shut = spring({ frame: frame - clapF + 6, fps, config: { damping: 14, stiffness: 260, mass: 0.6 } });
  const ang = interpolate(shut, [0, 1], [-26, 0]);
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  const tp = spring({ frame: frame - clapF - 4, fps, config: SPRING.pop });
  const W = R ? 820 : 760, H = R ? 400 : 360;
  const col = scene.tone === 'red' ? RED : C.lime;
  const chalk = 'rgba(255,255,255,0.88)';
  const stripes = 'repeating-linear-gradient(115deg, #F4F4F0 0 44px, #15171C 44px 88px)';
  return (
    <AbsoluteFill style={{ background: NIGHT, alignItems: 'center', justifyContent: 'center', fontFamily: FONT }}>
      <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: R ? 54 : 44, marginTop: R ? -160 : 0, opacity: k, transform: `translateY(${(1 - k) * 20}px)` }}>
        <div style={{ position: 'relative', width: W }}>
          {/* clapper stick */}
          <div style={{ position: 'absolute', left: 0, top: 0, width: W, height: 62, borderRadius: 8, background: stripes, border: '4px solid #15171C', transformOrigin: '6px 58px', transform: `rotate(${ang}deg)` }} />
          <div style={{ position: 'absolute', left: 0, top: 66, width: W, height: 54, borderRadius: 6, background: stripes, border: '4px solid #15171C' }} />
          {/* board */}
          <div style={{ position: 'relative', marginTop: 124, width: W, height: H - 124, background: '#24262C', borderRadius: 12, border: '4px solid #15171C', display: 'grid', gridTemplateColumns: '1.6fr 1fr', color: chalk }}>
            <div style={{ borderRight: `3px solid ${chalk}`, padding: '18px 26px' }}>
              <div style={{ fontSize: R ? 24 : 22, fontWeight: 700, letterSpacing: '0.2em', opacity: 0.7 }}>SCENE</div>
              <div style={{ fontSize: R ? 56 : 52, fontWeight: 760, letterSpacing: '-0.02em', marginTop: 6 }}>{scene.scene}</div>
            </div>
            <div style={{ padding: '18px 26px' }}>
              <div style={{ fontSize: R ? 24 : 22, fontWeight: 700, letterSpacing: '0.2em', opacity: 0.7 }}>TAKE</div>
              <div style={{ fontSize: R ? 110 : 100, fontWeight: 800, lineHeight: 1, marginTop: 2 }}>{scene.take}</div>
            </div>
          </div>
        </div>
        <span style={{ background: col, color: scene.tone === 'red' ? C.surface : C.ink, borderRadius: 999, padding: R ? '12px 36px' : '10px 32px', fontSize: R ? 52 : 50, fontWeight: 800, letterSpacing: '-0.02em', transform: `scale(${interpolate(tp, [0, 1], [0.7, 1])})`, opacity: Math.min(1, tp * 2) }}>{scene.title}</span>
      </div>
    </AbsoluteFill>
  );
};

// A model sentence assembled part by part; each part gets its own label.
const PART_TINTS = [C.lime, '#9CC9F5', '#F5C98A', '#C9B6F5'];
export const DocBuild: React.FC<{ scene: Extract<Scene, { type: 'docbuild' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const fs = scene.parts.map((p, i) => cue(p, 10 + i * 40));
  const footF = scene.foot ? cue(scene.foot, 220) : Infinity;
  const latest = fs.reduce((acc, f, j) => (frame >= f ? j : acc), -1);
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  const fp = interpolate(frame - footF, [0, 14], [0, 1], clamp);
  const big = scene.parts.every((p) => p.text.length <= 18); // short words read as big tiles
  return (
    <AbsoluteFill style={{ background: NIGHT, alignItems: 'center', justifyContent: 'center', fontFamily: FONT }}>
      <div style={{ width: R ? 920 : 1560, display: 'flex', flexDirection: 'column', gap: R ? 40 : 40, marginTop: R ? -140 : 0 }}>
        {scene.kicker ? <div style={{ fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: k }}>{scene.kicker}</div> : null}
        <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', flexWrap: 'wrap', gap: R ? 22 : 20, alignItems: 'flex-start' }}>
          {scene.parts.map((p, i) => {
            if (frame < fs[i]) return null;
            const s = spring({ frame: frame - fs[i], fps, config: SPRING.pop });
            const tint = PART_TINTS[i % PART_TINTS.length];
            return (
              <div key={i} style={{ display: 'flex', flexDirection: 'column', gap: 10, opacity: Math.min(1, s * 1.5) * (i === latest ? 1 : 0.62), transform: `translateY(${(1 - s) * 24}px)` }}>
                <div style={{ background: 'rgba(255,255,255,0.06)', borderTop: `6px solid ${tint}`, borderRadius: 10, padding: big ? (R ? '18px 28px' : '20px 30px') : '14px 22px', fontSize: big ? (R ? 64 : 66) : (R ? 46 : 44), fontWeight: big ? 790 : 720, color: C.surface, lineHeight: 1.2, maxWidth: R ? 900 : 760 }}>{p.text}</div>
                <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: R ? 28 : 26, fontWeight: 760, color: tint }}>
                  <span style={{ width: 30, height: 30, borderRadius: '50%', background: tint, color: C.ink, display: 'grid', placeItems: 'center', fontSize: 17, fontWeight: 800 }}>{i + 1}</span>
                  {p.label}
                </div>
              </div>
            );
          })}
        </div>
        {scene.foot && frame >= footF && !R ? <div style={{ fontSize: R ? 40 : 40, fontWeight: 740, color: C.surface, opacity: fp, transform: `translateY(${(1 - fp) * 10}px)` }}>{scene.foot.text}</div> : null}
      </div>
    </AbsoluteFill>
  );
};

// Lines that make anger worse: each is typed, then redacted, then the better
// line appears under it.
export const DocRedact: React.FC<{ scene: Extract<Scene, { type: 'docredact' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const rowF = scene.rows.map((r, i) => cue(r, 10 + i * 60));
  const fixF = scene.rows.map((r, i) => (r.fixAt ? at(r.fixAt, 0) + Math.round((r.fixDelay ?? 0) * fps) : rowF[i] + 60));
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  return (
    <AbsoluteFill style={{ background: NIGHT, alignItems: 'center', justifyContent: 'center', fontFamily: FONT }}>
      <div style={{ width: R ? 920 : 1400, display: 'flex', flexDirection: 'column', gap: R ? 56 : 46, marginTop: R ? -140 : 0 }}>
        {scene.kicker ? <div style={{ fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: k }}>{scene.kicker}</div> : null}
        {scene.rows.map((r, i) => {
          if (frame < rowF[i]) return null;
          const typed = Math.floor(interpolate(frame - rowF[i], [0, 16], [0, r.bad.length], clamp));
          const redF = rowF[i] + Math.round(fps * 1.1);
          const bar = interpolate(frame - redF, [0, 10], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
          const fx = interpolate(frame - fixF[i], [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
          return (
            <div key={i} style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
              <div style={{ position: 'relative', alignSelf: 'flex-start', fontSize: R ? 54 : 60, fontWeight: 740, color: 'rgba(255,255,255,0.92)', letterSpacing: '-0.02em', padding: '2px 8px' }}>
                {r.bad.slice(0, typed)}
                {bar > 0 ? <div style={{ position: 'absolute', left: 0, top: 6, bottom: 6, width: `${bar * 100}%`, background: 'rgba(5,5,6,0.82)', border: `3px solid ${RED}`, borderRadius: 4 }} /> : null}
                {bar >= 1 ? <span style={{ position: 'absolute', left: '100%', marginLeft: 18, top: '50%', transform: 'translateY(-50%)', color: RED, fontSize: R ? 50 : 54, fontWeight: 800 }}>✕</span> : null}
              </div>
              {frame >= fixF[i] ? (
                <div style={{ display: 'flex', alignItems: 'stretch', opacity: fx, transform: `translateY(${(1 - fx) * 12}px)` }}>
                  <div style={{ width: 8, background: C.lime, borderRadius: 2, flexShrink: 0 }} />
                  <div style={{ padding: R ? '12px 22px' : '10px 24px', fontSize: R ? 44 : 46, fontWeight: 720, color: C.surface, background: 'rgba(255,255,255,0.07)', lineHeight: 1.25 }}>{r.good}</div>
                </div>
              ) : null}
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// The same moment two ways, side by side (stacked on reels). Focus cues dim
// the half that is not being talked about.
export const DocSplit: React.FC<{ scene: Extract<Scene, { type: 'docsplit' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const { width, height } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const bar = barH(width, height);
  const sw = (scene.focus ?? []).map((f) => ({ side: f.side, f: cue(f, 0) })).sort((a, b) => a.f - b.f);
  const stateAt = (n: number) => (n < 0 ? 'both' : sw[n].side);
  let last = -1;
  sw.forEach((x, i) => { if (frame >= x.f) last = i; });
  const t = last < 0 ? 1 : interpolate(frame - sw[last].f, [0, 8], [0, 1], clamp);
  const dimOf = (st: string, side: 'left' | 'right') => (st === 'both' || st === side ? 0 : 0.55);
  const half = (h: Extract<Scene, { type: 'docsplit' }>['left'], side: 'left' | 'right') => {
    const w = R ? width : width / 2 - 4, hh = R ? height / 2 - 4 : height;
    const framed = R && h.reel
      ? { ...h.visual, zoom: h.reel.zoom ?? h.visual.zoom, focusY: h.reel.focusY ?? h.visual.focusY, beats: h.visual.beats.map((b, i) => (i === 0 && h.reel?.camera !== undefined ? { ...b, camera: h.reel.camera } : b)) }
      : h.visual;
    const dim = dimOf(stateAt(last - 1), side) + (dimOf(stateAt(last), side) - dimOf(stateAt(last - 1), side)) * t;
    const col = h.tone === 'red' ? RED : C.lime;
    const labelTop = R ? (side === 'left' ? 236 : 36) : bar + 30;
    return (
      <div style={{ position: 'absolute', left: R ? 0 : side === 'left' ? 0 : width / 2 + 4, top: R ? (side === 'left' ? 0 : height / 2 + 4) : 0, width: w, height: hh, overflow: 'hidden', background: NIGHT }}>
        <div style={{ position: 'absolute', inset: 0, filter: 'saturate(0.92) contrast(1.05)' }}>
          <Illustration visual={framed} width={w} height={hh} bare />
        </div>
        <div style={{ position: 'absolute', inset: 0, background: '#000', opacity: dim }} />
        <div style={{ position: 'absolute', left: R ? 48 : 60, top: labelTop, display: 'flex', flexDirection: 'column', gap: 8, fontFamily: FONT }}>
          <span style={{ alignSelf: 'flex-start', background: col, color: h.tone === 'red' ? C.surface : C.ink, borderRadius: 999, padding: '6px 22px', fontSize: R ? 34 : 32, fontWeight: 800, letterSpacing: '0.08em', textTransform: 'uppercase' }}>{h.label}</span>
          {h.caption ? <span style={{ alignSelf: 'flex-start', background: 'rgba(14,15,18,0.72)', color: C.surface, borderRadius: 8, padding: '6px 14px', fontSize: R ? 30 : 28, fontWeight: 650 }}>{h.caption}</span> : null}
        </div>
      </div>
    );
  };
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      {half(scene.left, 'left')}
      {half(scene.right, 'right')}
    </AbsoluteFill>
  );
};

// Three tools as big words with icon badges, each lighting up on its cue.
export const DocTrio: React.FC<{ scene: Extract<Scene, { type: 'doctrio' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const fs = scene.items.map((it, i) => cue(it, 10 + i * 24));
  const footF = scene.foot ? cue(scene.foot, 200) : Infinity;
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  const fp = interpolate(frame - footF, [0, 14], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: NIGHT, alignItems: 'center', justifyContent: 'center', fontFamily: FONT }}>
      <div style={{ display: 'flex', flexDirection: 'column', alignItems: R ? 'flex-start' : 'center', gap: R ? 50 : 60, marginTop: R ? -150 : -10 }}>
        {scene.kicker ? <div style={{ fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: k }}>{scene.kicker}</div> : null}
        <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 44 : 100 }}>
          {scene.items.map((it, i) => {
            const on = frame >= fs[i];
            const p = spring({ frame: on ? frame - fs[i] : -1, fps, config: SPRING.pop });
            return (
              <div key={i} style={{ display: 'flex', flexDirection: R ? 'row' : 'column', alignItems: 'center', gap: R ? 34 : 24, width: R ? 800 : 380, opacity: on ? 1 : 0.28 }}>
                <div style={{ width: R ? 136 : 156, height: R ? 136 : 156, borderRadius: '50%', flexShrink: 0, background: on ? C.lime : 'transparent', border: `3px solid ${on ? C.lime : 'rgba(255,255,255,0.35)'}`, display: 'grid', placeItems: 'center', transform: `scale(${on ? interpolate(p, [0, 1], [0.7, 1]) : 0.9})` }}>
                  <Icon name={it.icon} size={R ? 72 : 82} strokeWidth={2} color={on ? C.ink : 'rgba(255,255,255,0.6)'} progress={on ? Math.min(1, p) : 1} />
                </div>
                <div style={{ display: 'flex', flexDirection: 'column', alignItems: R ? 'flex-start' : 'center', gap: 8 }}>
                  <div style={{ fontSize: R ? 86 : 92, fontWeight: 790, letterSpacing: '-0.04em', color: C.surface, lineHeight: 1 }}>{it.label}</div>
                  {it.sub ? <div style={{ fontSize: R ? 32 : 30, fontWeight: 600, color: 'rgba(255,255,255,0.68)', textAlign: R ? 'left' : 'center' }}>{it.sub}</div> : null}
                </div>
              </div>
            );
          })}
        </div>
        {scene.foot && frame >= footF ? <div style={{ fontSize: R ? 40 : 42, fontWeight: 720, color: C.surface, opacity: fp, transform: `translateY(${(1 - fp) * 10}px)`, maxWidth: R ? 880 : 1400, textAlign: R ? 'left' : 'center' }}>{scene.foot.text}</div> : null}
      </div>
    </AbsoluteFill>
  );
};

// Film chrome over the lesson body: letterbox, grain, vignette and a small logo.
export const DocChrome: React.FC<{ category: string }> = ({ category }) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();
  const L = useLayout();
  const body0 = bodyStartFrame(fps);
  const outro0 = durationInFrames - Math.round(OUTRO_S * fps);
  if (frame < body0 || frame >= outro0) return null;
  const o = interpolate(frame, [body0, body0 + 8, outro0 - 6, outro0], [0, 1, 1, 0], clamp);
  const bar = barH(width, height);
  const seed = frame % 8;
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', opacity: o }}>
      {/* vignette */}
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.45) 100%)' }} />
      {/* grain */}
      <svg width={width} height={height} style={{ position: 'absolute', inset: 0, opacity: 0.09, mixBlendMode: 'overlay' }}>
        <filter id={`g${seed}`}><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={seed} stitchTiles="stitch" /></filter>
        <rect width={width} height={height} filter={`url(#g${seed})`} />
      </svg>
      {bar ? (
        <>
          <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: bar, background: '#000' }} />
          <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: bar, background: '#000' }} />
        </>
      ) : null}
      {/* small brand mark */}
      {/* reels have no letterbox, so the mark sits on its own dark pill */}
      <div style={{ position: 'absolute', left: L.isReel ? 48 : 96, top: bar ? (bar - 44) / 2 : 140, display: 'flex', alignItems: 'center', gap: 12, fontFamily: FONT, opacity: 0.92, ...(bar ? {} : { background: 'rgba(14,15,18,0.72)', borderRadius: 999, padding: '8px 18px 8px 10px' }) }}>
        <Img src={staticFile('brand/logo.png')} style={{ width: L.isReel ? 52 : 44, height: L.isReel ? 52 : 44 }} />
        <span style={{ fontSize: L.isReel ? 26 : 22, fontWeight: 700, color: C.surface, letterSpacing: '0.02em' }}>Delhi School of Retail</span>
        <span style={{ fontSize: L.isReel ? 22 : 18, fontWeight: 700, color: C.ink, background: C.lime, borderRadius: 6, padding: '2px 10px' }}>{category}</span>
      </div>
    </AbsoluteFill>
  );
};

// Documentary subtitles (owner rules): one line at a time, sitting just above
// the © line, with the word being spoken highlighted in lime. The Roman
// caption words are mapped onto the spoken (Devanagari) word timings by
// letter share; without `marks` the line is paced evenly.
export const DocSubtitles: React.FC<{ lines: Line[] }> = ({ lines }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const L = useLayout();
  const t = (frame - bodyStartFrame(fps)) / fps;
  const line = lines.find((l) => t >= l.start - 0.05 && t < l.end + 0.25);
  if (!line) return null;
  const words = line.text.split(' ').filter(Boolean);
  // how far through the line the voice is, 0..1, weighted by letters
  let f: number;
  if (line.marks && line.marks.length) {
    const total = line.marks.reduce((a, m) => a + m[2], 0) || 1;
    f = line.marks.reduce((a, [s0, e0, n]) => a + n * Math.min(1, Math.max(0, (t - s0) / Math.max(0.05, e0 - s0))), 0) / total;
  } else f = Math.min(1, Math.max(0, (t - line.start) / Math.max(0.01, line.end - line.start)));
  const lens = words.map((w) => w.replace(/[^\p{L}\p{N}]/gu, '').length || 1);
  const tot = lens.reduce((a, b) => a + b, 0);
  let acc = 0;
  let active = words.length - 1;
  for (let k = 0; k < words.length; k++) { acc += lens[k]; if (acc / tot > f + 1e-6) { active = k; break; } }
  if (t > line.end) active = words.length; // line done: nothing lit
  // one-line chunks
  const max = L.isReel ? 28 : 52;
  const chunks: number[][] = [];
  let cur: number[] = [], len = 0;
  words.forEach((w, k) => {
    if (cur.length && len + 1 + w.length > max) { chunks.push(cur); cur = []; len = 0; }
    cur.push(k); len += (cur.length > 1 ? 1 : 0) + w.length;
  });
  if (cur.length) chunks.push(cur);
  const ci = Math.max(0, chunks.findIndex((c) => c.includes(Math.min(active, words.length - 1))));
  const chunk = chunks[ci] ?? chunks[chunks.length - 1];
  // owner rule: the caption sits at the bottom, just above the © line (bottom 26 landscape / 64 reel)
  return (
    <div style={{ position: 'absolute', left: 0, right: 0, bottom: L.isReel ? 132 : 66, display: 'flex', justifyContent: 'center', padding: '0 40px' }}>
      <div style={{ whiteSpace: 'nowrap', textAlign: 'center', fontFamily: FONT, fontSize: L.isReel ? 44 : 42, fontWeight: 650, lineHeight: 1.3, color: C.surface, background: 'rgba(0,0,0,0.6)', padding: '8px 18px', borderRadius: 8, textShadow: '0 2px 6px rgba(0,0,0,0.5)' }}>
        {chunk.map((k, n) => (
          <span key={k}>
            {n ? ' ' : ''}
            <span style={k === active ? { background: C.lime, color: C.ink, borderRadius: 6, padding: '0 4px', margin: '0 -1px', textShadow: 'none' } : { opacity: k < active ? 1 : 0.85 }}>{words[k]}</span>
          </span>
        ))}
      </div>
    </div>
  );
};

// ---------- devices for "Galti hamari ho toh"

// Draw-on ring as an SVG ellipse (pathLength keeps it from leaking before its cue).
const DrawRing: React.FC<{ cx: number; cy: number; rx: number; ry: number; p: number; color: string; w?: number; rot?: number }> = ({ cx, cy, rx, ry, p, color, w = 8, rot = -6 }) =>
  p <= 0 ? null : <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke={color} strokeWidth={w} pathLength={100} strokeDasharray="100 100" strokeDashoffset={100 * (1 - p)} strokeLinecap="round" transform={`rotate(${rot} ${cx} ${cy})`} />;

// Overhead macro of an open shoebox: the pair inside, the size printed on each
// insole; rings mark the sizes and a badge says whether they match.
const SHOE = 'M0 190 C-62 190 -74 130 -72 70 C-70 10 -84 -70 -76 -120 C-66 -176 -34 -194 0 -194 C34 -194 66 -176 76 -120 C84 -70 70 10 72 70 C74 130 62 190 0 190 Z';
export const DocBox: React.FC<{ scene: Extract<Scene, { type: 'docbox' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width, height } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.06], clamp);
  const lid = interpolate(frame, [4, 28], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const mf = (i: number) => cue(scene.marks?.[i], 30 + i * 30);
  const rp = (i: number) => interpolate(frame - mf(i), [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const match = scene.mode === 'match';
  const bp = spring({ frame: Number.isFinite(mf(2)) ? frame - mf(2) : -1, fps, config: SPRING.pop });
  const noteF = scene.note ? cue(scene.note, 200) : Infinity;
  const np = interpolate(frame - noteF, [0, 12], [0, 1], clamp);
  const upper = scene.color ?? '#4B5D7C';
  const sc = R ? 1.02 : 0.9;
  const ringCol = (i: number) => (match || i === 0 ? C.lime : RED);
  const shoe = (cx: number, size: string, k: number, i: number) => (
    <g transform={`translate(${cx} 300) scale(${k})`}>
      <path d={SHOE} fill="#F4F4F0" transform="scale(1.07)" stroke="rgba(21,23,28,0.25)" strokeWidth={3} />
      <path d={SHOE} fill={upper} />
      <path d="M-60 -60 Q-40 -10 -66 40 M60 -60 Q40 -10 66 40" stroke="rgba(255,255,255,0.35)" strokeWidth={7} fill="none" strokeLinecap="round" />
      <rect x={-32} y={-118} width={64} height={136} rx={28} fill={shadeTone(upper)} />
      {[0, 1, 2, 3, 4, 5].map((j) => <line key={j} x1={-34} y1={-100 + j * 22} x2={34} y2={-92 + j * 22} stroke="#F4F4F0" strokeWidth={6} strokeLinecap="round" />)}
      <ellipse cx={0} cy={108} rx={54} ry={68} fill="#2A2D33" />
      <ellipse cx={0} cy={112} rx={44} ry={58} fill="#EDE6D8" />
      <text x={0} y={92} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={700} fontSize={20} fill={C.inkSoft}>UK</text>
      <text x={0} y={146} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={820} fontSize={56} fill={C.ink}>{size}</text>
      <DrawRing cx={0} cy={112} rx={70} ry={86} p={rp(i)} color={ringCol(i)} />
    </g>
  );
  return (
    <AbsoluteFill style={{ background: '#CFC7BA', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, background: 'radial-gradient(ellipse at 45% 40%, #E7E1D6 0%, #C9C0B1 100%)' }}>
        <svg width={1000} height={720} viewBox="0 0 1000 720" style={{ position: 'absolute', left: width / 2 - 500 * sc, top: (R ? height * 0.42 : height / 2 - 24) - 360 * sc, width: 1000 * sc, height: 720 * sc, overflow: 'visible' }}>
          <rect x={110} y={84} width={800} height={580} rx={18} fill="rgba(0,0,0,0.22)" />
          {/* box front face with the size sticker */}
          <rect x={100} y={530} width={800} height={120} rx={8} fill="#B5664B" />
          <rect x={560} y={552} width={310} height={78} rx={6} fill="#FFFFFF" />
          <text x={580} y={584} fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={28} fill={C.ink}>{scene.label}</text>
          {Array.from({ length: 30 }, (_, j) => <rect key={j} x={580 + j * 9} y={596} width={j % 3 ? 3 : 6} height={24} fill={C.ink} />)}
          <DrawRing cx={715} cy={591} rx={176} ry={52} p={match ? 0 : rp(3)} color={C.lime} w={6} rot={-3} />
          {/* open top */}
          <rect x={100} y={60} width={800} height={478} rx={10} fill="#C9785B" />
          <rect x={124} y={84} width={752} height={430} rx={6} fill="#8E4F3A" />
          <path d="M140 96 L860 96 L848 502 L152 502 Z" fill="#EFE9DC" />
          <path d="M500 96 L500 502 M140 96 L300 300 M860 96 L700 300" stroke="rgba(21,23,28,0.07)" strokeWidth={4} />
          {shoe(355, scene.sizes[0], 1, 0)}
          {shoe(645, scene.sizes[1], match ? 1 : 1.05, 1)}
          {/* lid slides away */}
          <g transform={`translate(${lid * 1250} ${-lid * 820}) rotate(${lid * 20} 500 300)`}>
            <rect x={92} y={52} width={816} height={494} rx={12} fill="#C26F55" />
            <rect x={92} y={52} width={816} height={494} rx={12} fill="none" stroke="#A9573F" strokeWidth={8} />
          </g>
          {scene.badge && bp > 0.01 ? (
            <g transform={`translate(500 46) scale(${interpolate(bp, [0, 1], [0.6, 1])})`} opacity={Math.min(1, bp * 2)}>
              <rect x={-120} y={-46} width={240} height={92} rx={46} fill={match ? C.lime : RED} />
              <text x={0} y={20} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={820} fontSize={56} fill={match ? C.ink : C.surface}>{scene.badge}</text>
            </g>
          ) : null}
        </svg>
        {scene.note && np > 0 ? (
          <div style={{ position: 'absolute', left: R ? 60 : 96, top: R ? 236 : 168, display: 'flex', alignItems: 'center', gap: 12, background: 'rgba(14,15,18,0.78)', color: C.surface, borderRadius: 8, padding: '10px 18px', fontFamily: FONT, fontSize: R ? 34 : 30, fontWeight: 700, opacity: np, transform: `translateY(${(1 - np) * -10}px)` }}>
            <span style={{ width: 12, height: 12, borderRadius: '50%', background: C.lime }} />
            {scene.note.text}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

function shadeTone(hex: string) {
  const n = parseInt(hex.replace('#', ''), 16);
  const ch = (s: number) => Math.round(((n >> s) & 255) * 0.82);
  return `rgb(${ch(16)},${ch(8)},${ch(0)})`;
}

// Blame passed around: a "Galti" chip hops from the counter to each excuse in
// turn and never settles. In an own scene it flies home and turns lime.
export const DocPass: React.FC<{ scene: Extract<Scene, { type: 'docpass' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const n = scene.stations.length;
  const last = scene.start === 'last';
  const fs = scene.stations.map((st, i) => (last ? -100 : cue(st, 20 + i * 50)));
  const ownF = scene.own ? cue(scene.own, 30) : Infinity;
  const capF = scene.caption ? cue(scene.caption, Infinity) : Infinity;
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  const L = R
    ? { cw: 310, gap: 335, sy: 660, chipDy: -96, hy: 1230, capY: 1020, kick: 320, arc: 110 }
    : { cw: 440, gap: 520, sy: 412, chipDy: -86, hy: 742, capY: 624, kick: 172, arc: 84 };
  const sx = (i: number) => width / 2 + (i - (n - 1) / 2) * L.gap;
  const homeP = { x: width / 2, y: L.hy + L.chipDy };
  const stP = (i: number) => ({ x: sx(i), y: L.sy + L.chipDy });
  // the chip's stops in time; after the caption it keeps hopping round the excuses
  const stops: { f: number; p: { x: number; y: number }; i: number }[] = [{ f: -1000, p: last ? stP(n - 1) : homeP, i: last ? n - 1 : -1 }];
  if (!last) fs.forEach((f, i) => stops.push({ f, p: stP(i), i }));
  if (Number.isFinite(capF)) for (let f = capF, j = 0; f < duration; f += 20, j++) stops.push({ f, p: stP(j % n), i: j % n });
  if (Number.isFinite(ownF)) stops.push({ f: ownF, p: homeP, i: -2 });
  stops.sort((a, b) => a.f - b.f);
  let cur = 0;
  stops.forEach((s, j) => { if (frame >= s.f) cur = j; });
  const from = stops[Math.max(0, cur - 1)].p, to = stops[cur].p;
  const hop = cur === 0 ? 1 : interpolate(frame - stops[cur].f, [0, 16], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
  const cx = from.x + (to.x - from.x) * hop;
  const cy = from.y + (to.y - from.y) * hop - Math.sin(Math.PI * hop) * L.arc;
  const owned = frame >= ownF + 16;
  const ownP = spring({ frame: Number.isFinite(ownF) ? frame - ownF - 14 : -1, fps, config: SPRING.pop });
  const at_ = stops[cur].i;
  const capP = interpolate(frame - capF, [0, 12], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: NIGHT, fontFamily: FONT }}>
      {scene.kicker ? <div style={{ position: 'absolute', left: 0, right: 0, top: L.kick, textAlign: 'center', fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: k }}>{scene.kicker}</div> : null}
      {scene.stations.map((st, i) => {
        const shown = frame >= fs[i] - 4;
        const here = at_ === i && hop > 0.6 && !owned;
        const qp = last ? 1 : interpolate(frame - fs[i], [4, 4 + Math.max(16, st.quote.length * 0.9)], [0, 1], clamp);
        return (
          <div key={i} style={{ position: 'absolute', left: sx(i) - L.cw / 2, top: L.sy - (R ? 60 : 55), width: L.cw, opacity: shown || last ? 1 : 0.28 }}>
            <div style={{ height: R ? 120 : 110, borderRadius: 18, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 16, background: here ? 'rgba(229,72,77,0.16)' : 'rgba(255,255,255,0.06)', border: `3px solid ${here ? RED : 'rgba(255,255,255,0.18)'}` }}>
              <span style={{ width: R ? 56 : 52, height: R ? 56 : 52, borderRadius: 14, background: 'rgba(255,255,255,0.1)', display: 'grid', placeItems: 'center' }}>
                <Icon name={st.icon} size={R ? 32 : 30} strokeWidth={2.2} color={C.surface} />
              </span>
              <span style={{ fontSize: R ? 40 : 42, fontWeight: 780, color: C.surface, letterSpacing: '-0.02em' }}>{st.label}</span>
            </div>
            <div style={{ position: 'relative', marginTop: R ? 22 : 18, fontSize: R ? 31 : 31, fontWeight: 620, lineHeight: 1.3, color: last ? 'rgba(255,255,255,0.42)' : 'rgba(255,255,255,0.88)', textAlign: 'center', clipPath: `inset(0 0 ${(1 - qp) * 100}% 0)` }}>
              “{st.quote}”
              {last ? <div style={{ position: 'absolute', left: '6%', right: '6%', top: '50%', height: 4, background: RED, borderRadius: 2, transform: 'rotate(-4deg)' }} /> : null}
            </div>
          </div>
        );
      })}
      {scene.caption && capP > 0 ? (
        <div style={{ position: 'absolute', left: 0, right: 0, top: L.capY, textAlign: 'center', fontSize: R ? 42 : 40, fontWeight: 760, color: C.surface, opacity: capP, letterSpacing: '-0.01em' }}>{scene.caption.text}</div>
      ) : null}
      {/* home: the counter */}
      <div style={{ position: 'absolute', left: width / 2 - (R ? 300 : 320), top: L.hy - (R ? 62 : 58), width: R ? 600 : 640, height: R ? 124 : 116, borderRadius: 20, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 18, background: owned ? C.lime : 'rgba(255,255,255,0.1)', border: `3px solid ${owned ? C.lime : 'rgba(255,255,255,0.3)'}`, transform: `scale(${owned ? interpolate(ownP, [0, 1], [0.94, 1]) : 1})` }}>
        <Icon name="user" size={R ? 40 : 38} strokeWidth={2.2} color={owned ? C.ink : C.surface} />
        <div style={{ display: 'flex', flexDirection: 'column' }}>
          <span style={{ fontSize: R ? 44 : 44, fontWeight: 800, color: owned ? C.ink : C.surface, letterSpacing: '-0.02em', lineHeight: 1.05 }}>{owned && scene.own ? scene.own.label : scene.home.label}</span>
          {scene.home.sub && !owned ? <span style={{ fontSize: R ? 26 : 24, fontWeight: 600, color: 'rgba(255,255,255,0.6)' }}>{scene.home.sub}</span> : null}
        </div>
      </div>
      {/* the chip */}
      <div style={{ position: 'absolute', left: cx, top: cy, transform: 'translate(-50%, -50%)', background: owned ? C.ink : RED, color: owned ? C.lime : C.surface, border: owned ? `3px solid ${C.lime}` : 'none', borderRadius: 999, padding: R ? '12px 30px' : '10px 28px', fontSize: R ? 40 : 38, fontWeight: 820, letterSpacing: '-0.01em', boxShadow: '0 18px 30px -16px rgba(0,0,0,0.7)', whiteSpace: 'nowrap' }}>{scene.chip}</div>
    </AbsoluteFill>
  );
};

// Research ranking as a podium: blocks rise on their cues, first place in lime.
export const DocPodium: React.FC<{ scene: Extract<Scene, { type: 'docpodium' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  const base = R ? 1180 : 690;
  const bw = R ? 300 : 330, gap = R ? 18 : 30;
  const HT: Record<number, number> = R ? { 1: 380, 2: 270, 3: 190 } : { 1: 300, 2: 215, 3: 150 };
  const slot: Record<number, number> = { 2: -1, 1: 0, 3: 1 };
  const capF = scene.caption ? cue(scene.caption, Infinity) : Infinity;
  const cp = interpolate(frame - capF, [0, 12], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: NIGHT, fontFamily: FONT }}>
      {scene.kicker ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 420 : 186, textAlign: 'center', fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: k }}>{scene.kicker}</div> : null}
      <div style={{ position: 'absolute', left: width / 2 - (bw * 1.5 + gap) - 30, width: bw * 3 + gap * 2 + 60, top: base, height: 4, background: 'rgba(255,255,255,0.3)', borderRadius: 2 }} />
      {scene.places.map((pl, i) => {
        const f = cue(pl, 20 + i * 40);
        const p = spring({ frame: Number.isFinite(f) ? frame - f : -1, fps, config: { damping: 18, stiffness: 120, mass: 0.8 } });
        const lp = interpolate(frame - f - 10, [0, 12], [0, 1], clamp);
        const h = HT[pl.rank] * p;
        const left = width / 2 + slot[pl.rank] * (bw + gap) - bw / 2;
        const first = pl.rank === 1;
        return (
          <React.Fragment key={i}>
            <div style={{ position: 'absolute', left, top: base - h, width: bw, height: h, borderRadius: '14px 14px 0 0', background: first ? C.lime : '#2E3036', border: first ? 'none' : '2px solid rgba(255,255,255,0.14)', overflow: 'hidden', display: 'flex', justifyContent: 'center' }}>
              <span style={{ marginTop: 18, fontSize: R ? 110 : 100, fontWeight: 820, lineHeight: 1, color: first ? C.ink : 'rgba(255,255,255,0.75)', opacity: lp }}>{pl.rank}</span>
            </div>
            <div style={{ position: 'absolute', left: left - 30, width: bw + 60, top: base - HT[pl.rank] - (R ? 22 : 18), transform: 'translateY(-100%)', textAlign: 'center', fontSize: first ? (R ? 44 : 42) : (R ? 36 : 34), fontWeight: first ? 800 : 700, color: first ? C.lime : C.surface, letterSpacing: '-0.02em', lineHeight: 1.15, opacity: lp }}>{pl.label}</div>
          </React.Fragment>
        );
      })}
      {scene.caption && cp > 0 ? <div style={{ position: 'absolute', left: R ? 80 : 0, right: R ? 80 : 0, top: base + (R ? 46 : 28), textAlign: 'center', fontSize: R ? 40 : 36, fontWeight: 720, color: C.surface, opacity: cp, lineHeight: 1.25 }}>{scene.caption.text}</div> : null}
      {scene.source ? <div style={{ position: 'absolute', left: 0, right: 0, top: base + (R ? 200 : 86), textAlign: 'center', fontSize: R ? 24 : 22, fontWeight: 560, color: 'rgba(255,255,255,0.5)', opacity: k }}>{scene.source}</div> : null}
    </AbsoluteFill>
  );
};

// A ledger page: what the customer lost against what the store gave back. The
// beam below starts tipped to the loss and comes level as the fixes land; giving
// more than needed barely moves it.
export const DocLedger: React.FC<{ scene: Extract<Scene, { type: 'docledger' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const lf = scene.left.rows.map((r, i) => cue(r, 14 + i * 16));
  const rf = scene.right.rows.map((r, i) => cue(r, 80 + i * 40));
  const levelF = scene.level ? cue(scene.level, Infinity) : Infinity;
  const exF = scene.extra ? cue(scene.extra, Infinity) : Infinity;
  const on = (f: number, d = 14) => interpolate(frame - f, [0, d], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const loss = lf.reduce((a, f) => a + on(f), 0);
  const gain = rf.reduce((a, f) => a + on(f), 0) + on(exF, 20) * 0.25;
  const tilt = interpolate(gain - loss, [-3, 3], [-10, 10], clamp);
  const lp = spring({ frame: Number.isFinite(levelF) ? frame - levelF : -1, fps, config: SPRING.pop });
  const W = R ? 960 : 1360, colW = R ? 430 : 600, rowH = R ? 92 : 66, fs = R ? 34 : 34;
  const top = R ? 290 : 160;
  const row = (text: string, p: number, good: boolean, dim = false) => (
    <div style={{ height: rowH, display: 'flex', alignItems: 'center', gap: 14, opacity: p * (dim ? 0.62 : 1), transform: `translateX(${(1 - p) * (good ? 20 : -20)}px)` }}>
      <span style={{ width: R ? 38 : 36, height: R ? 38 : 36, borderRadius: 8, flexShrink: 0, display: 'grid', placeItems: 'center', background: good ? (dim ? '#D8D6CC' : C.lime) : '#F3D2C6', color: good ? C.ink : '#B4492F', fontSize: 26, fontWeight: 900 }}>{good ? '+' : '−'}</span>
      <span style={{ fontSize: fs, fontWeight: 700, color: C.ink, letterSpacing: '-0.01em', lineHeight: 1.12 }}>{text}</span>
    </div>
  );
  const exP = on(exF, 14);
  const beamW = R ? 760 : 900;
  const panY = R ? 110 : 84;
  return (
    <AbsoluteFill style={{ background: '#D8CFC2', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, background: 'radial-gradient(ellipse at 45% 35%, #E6DED2 0%, #CFC5B6 100%)', fontFamily: FONT }}>
        <div style={{ position: 'absolute', left: width / 2 - W / 2, top, width: W, background: '#FFFDF5', borderRadius: 8, boxShadow: '0 30px 60px -30px rgba(0,0,0,0.55)', transform: 'rotate(-0.8deg)', padding: R ? '30px 40px 34px 70px' : '22px 46px 26px 86px', backgroundImage: `repeating-linear-gradient(#FFFDF5 0 ${rowH - 2}px, #DCE5F1 ${rowH - 2}px ${rowH}px)`, backgroundPosition: `0 ${R ? 138 : 100}px` }}>
          <div style={{ position: 'absolute', left: R ? 48 : 62, top: 0, bottom: 0, width: 3, background: '#E7A9A0' }} />
          <div style={{ fontSize: R ? 50 : 46, fontWeight: 820, color: C.ink, letterSpacing: '-0.03em', display: 'inline-block', borderBottom: `8px solid ${C.lime}`, lineHeight: 1.1 }}>{scene.title}</div>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: R ? 26 : 16 }}>
            {[scene.left, scene.right].map((col, c) => (
              <div key={c} style={{ width: colW }}>
                <div style={{ height: rowH, display: 'flex', alignItems: 'center', fontSize: R ? 28 : 26, fontWeight: 800, letterSpacing: '0.1em', textTransform: 'uppercase', color: c ? '#3E6B12' : '#B4492F' }}>{col.head}</div>
                {col.rows.map((r, i) => <React.Fragment key={i}>{row(r.text, on(c ? rf[i] : lf[i]), c === 1)}</React.Fragment>)}
                {c === 1 && scene.extra ? (
                  <div style={{ height: rowH, display: 'flex', alignItems: 'center', gap: 14, opacity: exP, transform: `translateX(${(1 - exP) * 20}px)` }}>
                    <span style={{ width: R ? 38 : 36, height: R ? 38 : 36, borderRadius: 8, flexShrink: 0, display: 'grid', placeItems: 'center', background: '#D8D6CC', color: C.ink, fontSize: 26, fontWeight: 900 }}>+</span>
                    <div style={{ display: 'flex', flexDirection: 'column', lineHeight: 1.05 }}>
                      <span style={{ fontSize: R ? 30 : 28, fontWeight: 700, color: 'rgba(21,23,28,0.6)' }}>{scene.extra.text}</span>
                      <span style={{ fontSize: R ? 24 : 22, fontWeight: 800, fontStyle: 'italic', color: '#B4492F', opacity: on(exF + 12) }}>{scene.extra.note}</span>
                    </div>
                  </div>
                ) : null}
              </div>
            ))}
          </div>
          {/* balance beam */}
          <div style={{ position: 'relative', height: R ? 230 : 150, marginTop: R ? 20 : 4 }}>
            <svg width={W - (R ? 110 : 132)} height={R ? 230 : 150} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}>
              {(() => {
                const cx = (W - (R ? 110 : 132)) / 2, cy = R ? 60 : 44;
                const a = (tilt * Math.PI) / 180;
                const ex = Math.cos(a) * beamW / 2, ey = Math.sin(a) * beamW / 2;
                const pan = (x: number, y: number, label: string, good: boolean) => (
                  <g>
                    <line x1={x} y1={y} x2={x - 50} y2={y + panY} stroke={C.inkSoft} strokeWidth={3} />
                    <line x1={x} y1={y} x2={x + 50} y2={y + panY} stroke={C.inkSoft} strokeWidth={3} />
                    <path d={`M${x - 70} ${y + panY} Q${x} ${y + panY + 34} ${x + 70} ${y + panY} Z`} fill={good ? C.lime : '#F3D2C6'} stroke={C.ink} strokeWidth={3} />
                    <text x={x} y={y + panY - 10} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={780} fontSize={R ? 26 : 22} fill={C.ink}>{label}</text>
                  </g>
                );
                return (
                  <>
                    <path d={`M${cx - 34} ${cy + (R ? 150 : 100)} L${cx} ${cy} L${cx + 34} ${cy + (R ? 150 : 100)} Z`} fill={C.ink} />
                    <line x1={cx - ex} y1={cy - ey} x2={cx + ex} y2={cy + ey} stroke={C.ink} strokeWidth={9} strokeLinecap="round" />
                    <circle cx={cx} cy={cy} r={10} fill={C.lime} stroke={C.ink} strokeWidth={4} />
                    {pan(cx - ex, cy - ey, 'Nuksaan', false)}
                    {pan(cx + ex, cy + ey, 'Bharpaai', true)}
                  </>
                );
              })()}
            </svg>
          </div>
          {scene.source ? <div style={{ textAlign: 'right', fontSize: R ? 22 : 20, fontWeight: 600, color: 'rgba(21,23,28,0.55)', marginTop: R ? 8 : 0, opacity: on(exF + 16) }}>{scene.source}</div> : null}
          {scene.level && lp > 0.01 ? (
            <div style={{ position: 'absolute', right: R ? 36 : 50, top: R ? 26 : 18, transform: `rotate(-6deg) scale(${interpolate(lp, [0, 1], [1.6, 1])})`, opacity: Math.min(1, lp * 2), border: `5px solid ${C.ink}`, background: C.lime, color: C.ink, borderRadius: 12, padding: R ? '6px 20px' : '4px 18px', fontSize: R ? 34 : 32, fontWeight: 860, letterSpacing: '0.08em', textTransform: 'uppercase', whiteSpace: 'nowrap' }}>{scene.level.text}</div>
          ) : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// A laminated SOP card on the counter. On its cue a new step slides in, the
// steps below make room and renumber, and a stamp marks it new.
export const DocSop: React.FC<{ scene: Extract<Scene, { type: 'docsop' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.05], clamp);
  const insF = cue(scene.insert, 40);
  const make = spring({ frame: Number.isFinite(insF) ? frame - insF : -1, fps, config: SPRING.soft });
  const slide = spring({ frame: Number.isFinite(insF) ? frame - insF - 8 : -1, fps, config: SPRING.soft });
  const st = spring({ frame: Number.isFinite(insF) ? frame - insF - 22 : -1, fps, config: { damping: 12, stiffness: 200, mass: 0.6 } });
  const noteF = scene.note ? cue(scene.note, Infinity) : Infinity;
  const np = interpolate(frame - noteF, [0, 14], [0, 1], clamp);
  const W = R ? 960 : 1180, rowH = R ? 118 : 96, head = R ? 104 : 88;
  const top = R ? 330 : 176;
  const idx = scene.insert.index;
  const numFor = (i: number) => (i >= idx && make > 0.5 ? i + 2 : i + 1);
  const nodeEl = (num: number, lit: boolean) => (
    <span style={{ width: R ? 62 : 54, height: R ? 62 : 54, borderRadius: '50%', flexShrink: 0, display: 'grid', placeItems: 'center', fontSize: R ? 32 : 28, fontWeight: 820, background: lit ? C.ink : C.sunken, color: lit ? C.lime : C.ink, fontVariantNumeric: 'tabular-nums' }}>{num}</span>
  );
  const cardH = head + (scene.steps.length + make) * rowH + 36;
  return (
    <AbsoluteFill style={{ background: '#CBCBC4', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, background: 'radial-gradient(ellipse at 40% 30%, #E4E4DE 0%, #C3C3BB 100%)', fontFamily: FONT }}>
        <div style={{ position: 'absolute', left: width / 2 - W / 2, top, width: W, height: cardH, background: '#FFFFFF', borderRadius: 22, boxShadow: '0 30px 60px -30px rgba(0,0,0,0.55)', border: '10px solid rgba(255,255,255,0.65)', outline: '2px solid rgba(21,23,28,0.12)', overflow: 'hidden', transform: 'rotate(0.8deg)' }}>
          <div style={{ height: head, background: C.ink, display: 'flex', alignItems: 'center', gap: 16, padding: '0 34px' }}>
            <span style={{ width: 26, height: 26, borderRadius: 6, background: C.lime }} />
            <span style={{ fontSize: R ? 38 : 36, fontWeight: 800, letterSpacing: '0.08em', color: C.surface, textTransform: 'uppercase' }}>{scene.title}</span>
          </div>
          {scene.steps.map((s, i) => {
            const y = head + 18 + (i + (i >= idx ? make : 0)) * rowH;
            return (
              <div key={i} style={{ position: 'absolute', left: 34, right: 34, top: y, height: rowH, display: 'flex', alignItems: 'center', gap: 22, borderBottom: '2px solid #ECEAE3' }}>
                {nodeEl(numFor(i), false)}
                <span style={{ fontSize: R ? 40 : 38, fontWeight: 700, color: C.ink, letterSpacing: '-0.01em' }}>{s}</span>
              </div>
            );
          })}
          {make > 0.01 ? (
            <div style={{ position: 'absolute', left: 20, right: 20, top: head + 18 + idx * rowH, height: rowH - 6, display: 'flex', alignItems: 'center', gap: 22, padding: '0 14px', borderRadius: 14, background: C.lime, opacity: Math.min(1, slide * 1.6), transform: `translateX(${(1 - slide) * W * 0.6}px)` }}>
              {nodeEl(idx + 1, true)}
              <span style={{ fontSize: R ? 38 : 38, fontWeight: 800, color: C.ink, letterSpacing: '-0.015em', lineHeight: 1.12, flex: 1 }}>{scene.insert.text}</span>
            </div>
          ) : null}
          {/* lamination glare */}
          <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(115deg, rgba(255,255,255,0) 40%, rgba(255,255,255,0.35) 50%, rgba(255,255,255,0) 60%)', pointerEvents: 'none' }} />
        </div>
        {scene.insert.stamp && st > 0.01 ? (
          <div style={{ position: 'absolute', left: width / 2 + W / 2 - (R ? 270 : 150), top: top + head + 18 + idx * rowH - (R ? 44 : 40), transform: `rotate(-10deg) scale(${interpolate(st, [0, 1], [1.8, 1])})`, opacity: Math.min(1, st * 2), border: `5px solid ${RED}`, color: RED, borderRadius: 10, padding: '4px 16px', fontSize: R ? 40 : 36, fontWeight: 860, letterSpacing: '0.12em', background: 'rgba(255,255,255,0.75)' }}>{scene.insert.stamp}</div>
        ) : null}
        {scene.note && np > 0 ? (
          <div style={{ position: 'absolute', left: width / 2 - W / 2 + 10, top: top + cardH + (R ? 44 : 26), display: 'flex', alignItems: 'center', gap: 14, background: 'rgba(14,15,18,0.82)', color: C.surface, borderRadius: 10, padding: '10px 20px', fontSize: R ? 34 : 30, fontWeight: 700, opacity: np, transform: `translateY(${(1 - np) * 10}px)` }}>
            <Icon name="chat" size={R ? 32 : 28} strokeWidth={2.2} color={C.lime} />
            {scene.note.text}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// Recap as a film contact sheet: frames from the lesson on strips, each circled
// in lime grease pencil with its caption when it is spoken.
export const DocContact: React.FC<{ scene: Extract<Scene, { type: 'doccontact' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  // two frames per strip; reels caption under each frame, landscape lists the captions beside the sheet
  const fw = R ? 452 : 480, fh = Math.round(fw * 9 / 16), gap = R ? 26 : 16, hole = R ? 40 : 28;
  const perRow = 2;
  const rows = Math.ceil(scene.frames.length / perRow);
  const stripW = perRow * fw + (perRow - 1) * gap + 60;
  const stripL = R ? width / 2 - stripW / 2 : 130;
  const top0 = R ? 360 : 158;
  const rowStep = fh + hole * 2 + (R ? 130 : 12);
  const fsF = scene.frames.map((f, i) => cue(f, 20 + i * 40));
  const latestI = fsF.reduce((acc, f, j) => (frame >= f ? j : acc), -1);
  return (
    <AbsoluteFill style={{ background: '#1A1B1F', fontFamily: FONT }}>
      {scene.kicker ? <div style={{ position: 'absolute', ...(R ? { left: 0, right: 0, top: 268, textAlign: 'center' } : { left: stripL + stripW + 70, top: 190 }), fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: k }}>{scene.kicker}</div> : null}
      {Array.from({ length: rows }, (_, r) => (
        <div key={r} style={{ position: 'absolute', left: stripL, top: top0 + r * rowStep, width: stripW, height: fh + hole * 2, background: '#0B0B0D', borderRadius: 6, opacity: k }}>
          {[0, 1].map((e) => (
            <div key={e} style={{ position: 'absolute', left: 14, right: 14, top: e ? fh + hole + 8 : 8, height: hole - 16, display: 'flex', justifyContent: 'space-between' }}>
              {Array.from({ length: Math.floor(stripW / 34) }, (_, j) => <span key={j} style={{ width: 16, height: hole - 16, borderRadius: 3, background: '#3A3B40' }} />)}
            </div>
          ))}
          <div style={{ position: 'absolute', right: 20, top: fh + hole + 4, fontSize: 13, fontWeight: 800, color: '#C98A3A', letterSpacing: '0.2em' }}>DSR · 5063</div>
        </div>
      ))}
      {scene.frames.map((fr, i) => {
        const r = Math.floor(i / perRow), c = i % perRow;
        const x = stripL + 30 + c * (fw + gap);
        const y = top0 + r * rowStep + hole;
        const on = frame >= fsF[i];
        const p = interpolate(frame - fsF[i], [0, 16], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
        const cp = interpolate(frame - fsF[i] - 8, [0, 12], [0, 1], clamp);
        const latest = latestI === i;
        return (
          <React.Fragment key={i}>
            <div style={{ position: 'absolute', left: x, top: y, width: fw, height: fh, overflow: 'hidden', borderRadius: 3, filter: on ? 'none' : 'saturate(0.2) brightness(0.55)' }}>
              <Illustration visual={fr.visual} width={fw} height={fh} bare />
            </div>
            <div style={{ position: 'absolute', left: x + 8, top: y + fh + 3, fontSize: 13, fontWeight: 800, color: '#C98A3A', letterSpacing: '0.12em' }}>{`${12 + i}A`}</div>
            <svg width={fw + 60} height={fh + 60} style={{ position: 'absolute', left: x - 30, top: y - 30, overflow: 'visible', pointerEvents: 'none' }}>
              <DrawRing cx={fw / 2 + 30} cy={fh / 2 + 30} rx={fw / 2 + 12} ry={fh / 2 + 14} p={p} color={C.lime} w={latest ? 9 : 7} rot={-3 + i * 2} />
            </svg>
            {R ? (
              <div style={{ position: 'absolute', left: x - 10, width: fw + 20, top: y + fh + hole + 18, textAlign: 'center', fontSize: 40, fontWeight: 800, color: latest ? C.lime : C.surface, letterSpacing: '-0.02em', lineHeight: 1.12, opacity: cp, transform: `translateY(${(1 - cp) * 10}px) rotate(${-1 + (i % 2) * 2}deg)` }}>
                <span style={{ color: C.lime, marginRight: 10 }}>{i + 1}</span>{fr.caption}
              </div>
            ) : null}
          </React.Fragment>
        );
      })}
      {!R ? (
        <div style={{ position: 'absolute', left: stripL + stripW + 70, top: 270, display: 'flex', flexDirection: 'column', gap: 34 }}>
          {scene.frames.map((fr, i) => {
            const cp = interpolate(frame - fsF[i], [0, 12], [0, 1], clamp);
            const on = frame >= fsF[i];
            return (
              <div key={i} style={{ display: 'flex', alignItems: 'baseline', gap: 20, opacity: on ? 0.55 + 0.45 * cp : 0.22, transform: `translateX(${on ? (1 - cp) * -14 : 0}px)` }}>
                <span style={{ fontSize: 44, fontWeight: 820, color: C.lime, fontVariantNumeric: 'tabular-nums' }}>{i + 1}</span>
                <span style={{ fontSize: 46, fontWeight: 780, letterSpacing: '-0.03em', color: latestI === i ? C.lime : C.surface, lineHeight: 1.08 }}>{fr.caption}</span>
              </div>
            );
          })}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

// Stopwatch on a shot: minutes count up (sped up) while the fix happens.
const Stopwatch: React.FC<{ clock: NonNullable<Extract<Scene, { type: 'docshot' }>['clock']>; top: number; right: number }> = ({ clock, top, right }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const f0 = at(clock.at, 10) + Math.round((clock.delay ?? 0) * fps);
  const t = interpolate(frame - f0, [0, clock.seconds * fps], [0, 1], clamp);
  const o = interpolate(frame - f0, [-8, 4], [0, 1], clamp);
  const secs = Math.round(t * clock.to * 60);
  const mm = String(Math.floor(secs / 60)).padStart(2, '0'), ss = String(secs % 60).padStart(2, '0');
  const r = R ? 40 : 36, circ = 2 * Math.PI * r;
  return (
    <div style={{ position: 'absolute', right, top, display: 'flex', alignItems: 'center', gap: 18, background: 'rgba(14,15,18,0.78)', borderRadius: 16, padding: R ? '14px 26px 14px 16px' : '12px 24px 12px 14px', fontFamily: FONT, opacity: o }}>
      <svg width={r * 2 + 12} height={r * 2 + 12}>
        <circle cx={r + 6} cy={r + 6} r={r} fill="none" stroke="rgba(255,255,255,0.15)" strokeWidth={7} />
        <circle cx={r + 6} cy={r + 6} r={r} fill="none" stroke={C.lime} strokeWidth={7} strokeDasharray={circ} strokeDashoffset={circ * (1 - ((secs % 60) / 60))} strokeLinecap="round" transform={`rotate(-90 ${r + 6} ${r + 6})`} />
      </svg>
      <div style={{ display: 'flex', flexDirection: 'column' }}>
        <span style={{ fontSize: R ? 24 : 20, fontWeight: 760, letterSpacing: '0.12em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.7)' }}>{clock.label}</span>
        <span style={{ fontSize: R ? 60 : 54, fontWeight: 820, color: C.surface, fontVariantNumeric: 'tabular-nums', lineHeight: 1 }}>{mm}:{ss}</span>
      </div>
    </div>
  );
};

// The customer's trips from home to the store, each line drawn on its cue.
const Trip: React.FC<{ trip: NonNullable<Extract<Scene, { type: 'docshot' }>['trip']>; left: number; top: number }> = ({ trip, left, top }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const fs = trip.legs.map((l, i) => cue(l, 20 + i * 40));
  const o = interpolate(frame - fs[0], [-10, 0], [0, 1], clamp);
  const lineW = R ? 300 : 240;
  return (
    <div style={{ position: 'absolute', left, top, background: 'rgba(14,15,18,0.78)', borderRadius: 16, padding: R ? '18px 26px' : '16px 24px', fontFamily: FONT, opacity: o, display: 'flex', flexDirection: 'column', gap: R ? 16 : 12 }}>
      {trip.title ? <div style={{ fontSize: R ? 26 : 22, fontWeight: 760, letterSpacing: '0.12em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.72)' }}>{trip.title}</div> : null}
      {trip.legs.map((l, i) => {
        const p = interpolate(frame - fs[i], [0, 20], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
        const col = l.tone === 'coral' ? CORAL : C.lime;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14, opacity: frame >= fs[i] ? 1 : 0.3 }}>
            <Icon name="home" size={R ? 36 : 32} strokeWidth={2.2} color={C.surface} />
            <svg width={lineW} height={14}>
              <line x1={4} y1={7} x2={lineW - 4} y2={7} stroke="rgba(255,255,255,0.18)" strokeWidth={4} strokeDasharray="10 9" strokeLinecap="round" />
              <line x1={4} y1={7} x2={4 + (lineW - 8) * p} y2={7} stroke={col} strokeWidth={5} strokeDasharray="10 9" strokeLinecap="round" />
              {p > 0 && p < 1 ? <circle cx={4 + (lineW - 8) * p} cy={7} r={7} fill={col} /> : null}
            </svg>
            <Icon name="store" size={R ? 36 : 32} strokeWidth={2.2} color={C.surface} />
            <span style={{ fontSize: R ? 32 : 30, fontWeight: 740, color: l.tone === 'coral' ? CORAL : C.surface, marginLeft: 6, opacity: interpolate(p, [0.6, 1], [0, 1], clamp), whiteSpace: 'nowrap' }}>{l.label}</span>
          </div>
        );
      })}
    </div>
  );
};

// ---------- devices for "Kab manager ko bulaayein"

const TONES: Record<'red' | 'amber' | 'blue' | 'violet', string> = { red: '#E5484D', amber: '#F0A030', blue: '#4C8DF6', violet: '#9B6CF0' };

// Warning flags pinned to a shot: what makes this a case to escalate.
const Flags: React.FC<{ flags: NonNullable<Extract<Scene, { type: 'docshot' }>['flags']>; top: number; right: number }> = ({ flags, top, right }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  return (
    <div style={{ position: 'absolute', right, top, display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: R ? 14 : 12, fontFamily: FONT }}>
      {flags.items.map((it, i) => {
        const f = cue(it, 20 + i * 30);
        if (frame < f) return null;
        const s = spring({ frame: frame - f, fps, config: SPRING.soft });
        const col = it.tone === 'amber' ? TONES.amber : TONES.red;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'stretch', opacity: Math.min(1, s * 1.5), transform: `translateX(${(1 - s) * 40}px)`, boxShadow: '0 16px 30px -18px rgba(0,0,0,0.7)' }}>
            <div style={{ width: R ? 60 : 54, background: col, display: 'grid', placeItems: 'center', borderRadius: '10px 0 0 10px' }}>
              <Icon name={it.icon} size={R ? 32 : 28} strokeWidth={2.4} color={C.surface} />
            </div>
            <div style={{ background: 'rgba(14,15,18,0.86)', color: C.surface, fontSize: R ? 34 : 32, fontWeight: 740, padding: R ? '12px 22px' : '10px 20px', borderRadius: '0 10px 10px 0', whiteSpace: 'nowrap' }}>{it.text}</div>
          </div>
        );
      })}
    </div>
  );
};

// A wall-mounted alarm panel. Each escalation sign has a lamp and a toggle that
// flip on its cue; a green "handle it yourself" lamp sits apart at the bottom.
export const DocPanel: React.FC<{ scene: Extract<Scene, { type: 'docpanel' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const W = R ? 960 : 1240, rowH = R ? 136 : 104, head = R ? 92 : 76;
  const top = R ? 330 : 166;
  const lampD = R ? 70 : 60;
  const row = (label: string, sub: string | undefined, col: string, icon: IconName | null, f: number, i: number) => {
    const on = frame >= f;
    const k = spring({ frame: Number.isFinite(f) ? frame - f : -1, fps, config: SPRING.pop });
    const pulse = on ? 0.75 + 0.25 * Math.sin((frame - f) * 0.25) : 0;
    return (
      <div key={i} style={{ height: rowH, display: 'flex', alignItems: 'center', gap: R ? 26 : 28, padding: R ? '0 30px' : '0 34px', borderTop: i ? '2px solid rgba(255,255,255,0.07)' : 'none' }}>
        <div style={{ width: lampD, height: lampD, borderRadius: '50%', flexShrink: 0, background: on ? col : '#2A2C31', border: `5px solid ${on ? 'rgba(255,255,255,0.35)' : '#3A3C42'}`, boxShadow: on ? `0 0 ${24 * pulse}px ${8 * pulse}px ${col}88, inset 0 -6px 10px rgba(0,0,0,0.25)` : 'inset 0 4px 8px rgba(0,0,0,0.5)', transform: `scale(${on ? interpolate(k, [0, 1], [0.85, 1]) : 1})`, display: 'grid', placeItems: 'center' }}>
          {icon ? <Icon name={icon} size={R ? 32 : 28} strokeWidth={2.4} color={on ? C.surface : '#55575E'} /> : null}
        </div>
        <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 2 }}>
          <span style={{ fontSize: R ? 44 : 42, fontWeight: 780, letterSpacing: '-0.02em', color: on ? C.surface : 'rgba(255,255,255,0.32)', lineHeight: 1.1 }}>{label}</span>
          {sub ? <span style={{ fontSize: R ? 28 : 26, fontWeight: 600, color: on ? 'rgba(255,255,255,0.7)' : 'rgba(255,255,255,0.2)', lineHeight: 1.2 }}>{sub}</span> : null}
        </div>
        {/* toggle */}
        <div style={{ width: R ? 92 : 84, height: R ? 46 : 42, borderRadius: 999, background: on ? col : '#2A2C31', border: '3px solid #43454B', position: 'relative', flexShrink: 0 }}>
          <div style={{ position: 'absolute', top: 3, left: on ? `calc(100% - ${R ? 40 : 36}px)` : 3, width: R ? 34 : 30, height: R ? 34 : 30, borderRadius: '50%', background: '#E9E9E4' }} />
        </div>
      </div>
    );
  };
  const fs = scene.lamps.map((l, i) => cue(l, 30 + i * 60));
  const calmF = scene.calm ? cue(scene.calm, Infinity) : Infinity;
  return (
    <AbsoluteFill style={{ background: '#2B2D31', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, background: 'radial-gradient(ellipse at 50% 30%, #3B3E44 0%, #232428 100%)' }}>
        <div style={{ position: 'absolute', left: width / 2 - W / 2, top, width: W, background: 'linear-gradient(180deg, #1E2024, #17181B)', borderRadius: 22, border: '4px solid #43454B', boxShadow: '0 40px 70px -30px rgba(0,0,0,0.8)', overflow: 'hidden' }}>
          {[[16, 16], [W - 30, 16]].map(([x, y], i) => <div key={i} style={{ position: 'absolute', left: x, top: y, width: 12, height: 12, borderRadius: '50%', background: '#55575E' }} />)}
          <div style={{ height: head, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 14, borderBottom: '3px solid #43454B' }}>
            <span style={{ width: 14, height: 14, borderRadius: 3, background: C.lime }} />
            <span style={{ fontSize: R ? 32 : 30, fontWeight: 800, letterSpacing: '0.16em', textTransform: 'uppercase', color: C.surface }}>{scene.title}</span>
          </div>
          {scene.lamps.map((l, i) => row(l.label, l.sub, TONES[l.tone], l.icon, fs[i], i))}
          {scene.calm ? (
            <div style={{ borderTop: '4px dashed #43454B', background: 'rgba(197,248,42,0.04)' }}>
              {row(scene.calm.label, scene.calm.sub, '#5DBB63', 'check', calmF, 0)}
            </div>
          ) : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// The customer's story said again and again: each retelling stacks below the
// last, fainter and more tired; then a survey number lands beside it.
export const DocEcho: React.FC<{ scene: Extract<Scene, { type: 'docecho' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const fs = scene.times.map((t, i) => cue(t, 10 + i * 40));
  const statF = scene.stat ? cue(scene.stat, Infinity) : Infinity;
  const sp = spring({ frame: Number.isFinite(statF) ? frame - statF : -1, fps, config: SPRING.soft });
  const n = fs.filter((f) => frame >= f).length;
  const bubbleW = R ? 900 : 860;
  const left = R ? (width - bubbleW) / 2 : 150;
  const top0 = R ? 300 : 190;
  const step = R ? 170 : 150;
  return (
    <AbsoluteFill style={{ background: NIGHT, fontFamily: FONT }}>
      {scene.times.map((t, i) => {
        if (frame < fs[i]) return null;
        const s = spring({ frame: frame - fs[i], fps, config: SPRING.soft });
        const fade = 1 - i * 0.18;
        return (
          <div key={i} style={{ position: 'absolute', left: left + i * (R ? 0 : 36), top: top0 + i * step, width: bubbleW - (R ? 0 : 72), opacity: Math.min(1, s * 1.5) * fade, transform: `translateY(${(1 - s) * 16}px)` }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginBottom: 8 }}>
              <span style={{ fontSize: R ? 26 : 24, fontWeight: 800, letterSpacing: '0.12em', textTransform: 'uppercase', color: i ? CORAL : C.lime }}>{t.label}</span>
            </div>
            <div style={{ background: i ? 'rgba(255,255,255,0.08)' : 'rgba(255,255,255,0.14)', border: `2px solid ${i ? 'rgba(224,138,107,0.5)' : 'rgba(255,255,255,0.25)'}`, borderRadius: '18px 18px 18px 4px', padding: R ? '16px 22px' : '14px 22px', fontSize: R ? 34 : 32, fontWeight: 650, color: C.surface, lineHeight: 1.3 }}>
              “{scene.quote}”
            </div>
          </div>
        );
      })}
      {n > 1 ? (
        <div style={{ position: 'absolute', ...(R ? { right: 70, top: top0 - 20 } : { left: left + bubbleW - 30, top: top0 - 24 }), background: CORAL, color: C.ink, borderRadius: 999, padding: '6px 20px', fontSize: R ? 40 : 38, fontWeight: 840, fontVariantNumeric: 'tabular-nums', transform: `scale(${interpolate(frame - fs[n - 1], [0, 8], [1.4, 1], clamp)})` }}>×{n}</div>
      ) : null}
      {scene.stat && sp > 0.01 ? (
        <div style={{ position: 'absolute', ...(R ? { left: 90, right: 90, top: top0 + scene.times.length * step + 40 } : { left: 1180, width: 600, top: 260 }), background: '#1C1E22', border: '2px solid rgba(255,255,255,0.12)', borderRadius: 22, padding: R ? '28px 34px' : '30px 34px', opacity: Math.min(1, sp * 1.5), transform: `translateY(${(1 - sp) * 24}px)` }}>
          <div style={{ fontSize: R ? 130 : 140, fontWeight: 840, color: C.lime, letterSpacing: '-0.05em', lineHeight: 1 }}>{scene.stat.value}</div>
          <div style={{ fontSize: R ? 36 : 36, fontWeight: 720, color: C.surface, lineHeight: 1.25, marginTop: 10 }}>{scene.stat.text}</div>
          {scene.stat.source ? <div style={{ fontSize: R ? 22 : 22, fontWeight: 560, color: 'rgba(255,255,255,0.5)', marginTop: 14, lineHeight: 1.3 }}>{scene.stat.source}</div> : null}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

// A walkie-talkie close-up: the LCD shows the channel and a live waveform while
// someone talks; the call is logged line by line beside it.
export const DocRadio: React.FC<{ scene: Extract<Scene, { type: 'docradio' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.05], clamp);
  const fs = scene.lines.map((l, i) => cue(l, 20 + i * 60));
  let cur = -1;
  fs.forEach((f, i) => { if (frame >= f) cur = i; });
  const live = cur >= 0 && frame - fs[cur] < fps * 2.6;
  const tx = cur >= 0 && scene.lines[cur].tx;
  const sc = R ? 0.86 : 1;
  const rx = R ? width / 2 - 170 * sc : 250, ry = R ? 250 : 170;
  return (
    <AbsoluteFill style={{ background: '#C9CDD2', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, background: 'radial-gradient(ellipse at 35% 40%, #E3E6EA 0%, #B8BDC4 100%)' }}>
        {/* the radio */}
        <div style={{ position: 'absolute', left: rx, top: ry, width: 340, height: 660, transform: `scale(${sc})`, transformOrigin: 'top left' }}>
          <div style={{ position: 'absolute', left: 230, top: -120, width: 34, height: 150, borderRadius: 14, background: '#1B1C20' }} />
          <div style={{ position: 'absolute', left: 60, top: -40, width: 46, height: 60, borderRadius: 10, background: '#2A2B30' }} />
          <div style={{ position: 'absolute', inset: 0, borderRadius: 46, background: 'linear-gradient(160deg, #34363C, #1E1F23)', boxShadow: '0 40px 60px -30px rgba(0,0,0,0.7)' }} />
          {/* LEDs */}
          <div style={{ position: 'absolute', left: 50, top: 34, display: 'flex', gap: 14 }}>
            <span style={{ width: 16, height: 16, borderRadius: '50%', background: live && tx ? '#E5484D' : '#4A2B2D', boxShadow: live && tx ? '0 0 14px #E5484D' : 'none' }} />
            <span style={{ width: 16, height: 16, borderRadius: '50%', background: live && !tx ? '#5DBB63' : '#2B4A2E', boxShadow: live && !tx ? '0 0 14px #5DBB63' : 'none' }} />
          </div>
          {/* LCD */}
          <div style={{ position: 'absolute', left: 40, top: 70, width: 260, height: 150, borderRadius: 14, background: live ? '#C8E6A0' : '#9FB58A', border: '6px solid #121316', padding: '10px 14px', fontFamily: 'ui-monospace, Menlo, monospace', color: '#1E2A12' }}>
            <div style={{ fontSize: 22, fontWeight: 800, letterSpacing: '0.04em' }}>{scene.channel}</div>
            <div style={{ fontSize: 18, fontWeight: 700, marginTop: 2 }}>{live ? (tx ? 'TX ▲ ' : 'RX ▼ ') + scene.lines[cur].who : 'STANDBY'}</div>
            <svg width={228} height={52} style={{ marginTop: 4 }}>
              {Array.from({ length: 24 }, (_, j) => {
                const n = Math.sin(j * 12.9898 + frame * 0.9) * 43758.5453;
                const h = live ? 6 + (n - Math.floor(n)) * 40 : 3;
                return <rect key={j} x={j * 9.5} y={(52 - h) / 2} width={6} height={h} rx={2} fill="#1E2A12" />;
              })}
            </svg>
          </div>
          {/* speaker grille */}
          <div style={{ position: 'absolute', left: 50, top: 260, width: 240, height: 230, borderRadius: 24, background: 'repeating-linear-gradient(0deg, #15161A 0 10px, #2C2E33 10px 20px)' }} />
          {/* PTT key on the side */}
          <div style={{ position: 'absolute', left: -22, top: 230, width: 30, height: 130, borderRadius: 10, background: live && tx ? C.lime : '#3A3C42', boxShadow: live && tx ? `0 0 18px ${C.lime}` : 'none' }} />
          <div style={{ position: 'absolute', left: 0, right: 0, top: 540, textAlign: 'center', fontSize: 22, fontWeight: 800, letterSpacing: '0.3em', color: '#8E9098' }}>PTT · CH</div>
        </div>
        {/* radio log */}
        <div style={{ position: 'absolute', ...(R ? { left: 70, right: 70, top: 900 } : { left: 760, width: 1000, top: 210 }), display: 'flex', flexDirection: 'column', gap: R ? 22 : 22 }}>
          {scene.lines.map((l, i) => {
            if (frame < fs[i]) return null;
            const p = interpolate(frame - fs[i], [0, 8 + l.text.length * 0.7], [0, 1], clamp);
            const chars = Math.floor(p * l.text.length);
            return (
              <div key={i} style={{ display: 'flex', flexDirection: 'column', gap: 6, background: l.tx ? '#15171C' : '#FFFFFF', color: l.tx ? C.surface : C.ink, borderRadius: 16, padding: R ? '16px 22px' : '16px 24px', boxShadow: '0 20px 34px -22px rgba(0,0,0,0.6)', alignSelf: l.tx ? 'flex-start' : 'flex-end', maxWidth: R ? '92%' : 860 }}>
                <span style={{ fontSize: R ? 24 : 22, fontWeight: 800, letterSpacing: '0.1em', textTransform: 'uppercase', color: l.tx ? C.lime : '#3E6B12' }}>{l.tx ? '▲ ' : '▼ '}{l.who}</span>
                <span style={{ fontSize: R ? 36 : 36, fontWeight: 700, lineHeight: 1.25 }}>{l.text.slice(0, chars)}</span>
              </div>
            );
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// A handover slip filled in row by row, then passed across to the manager. A
// counter shows how much the customer had to repeat.
export const DocHandover: React.FC<{ scene: Extract<Scene, { type: 'dochandover' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const fs = scene.rows.map((r, i) => cue(r, 20 + i * 50));
  const passF = scene.pass ? cue(scene.pass, Infinity) : Infinity;
  const pass = spring({ frame: Number.isFinite(passF) ? frame - passF : -1, fps, config: { damping: 20, stiffness: 90, mass: 0.9 } });
  const cntF = scene.counter ? cue(scene.counter, Infinity) : Infinity;
  const cp = spring({ frame: Number.isFinite(cntF) ? frame - cntF : -1, fps, config: SPRING.pop });
  const W = R ? 900 : 860;
  const slipL = R ? (width - W) / 2 : 230;
  const slipT = R ? 300 : 176;
  const dx = R ? 0 : pass * 620, dy = R ? pass * 120 : 0;
  const toX = R ? width / 2 - 230 : 1220, toY = R ? 900 : 440;
  const chip = (label: string, x: number, y: number, lit: boolean) => (
    <div style={{ position: 'absolute', left: x, top: y, display: 'flex', alignItems: 'center', gap: 14, background: lit ? C.lime : 'rgba(255,255,255,0.9)', borderRadius: 999, padding: '10px 26px 10px 12px', boxShadow: '0 16px 30px -18px rgba(0,0,0,0.6)' }}>
      <span style={{ width: 52, height: 52, borderRadius: '50%', background: C.ink, display: 'grid', placeItems: 'center' }}><Icon name="user" size={30} strokeWidth={2.2} color={C.lime} /></span>
      <span style={{ fontSize: R ? 38 : 36, fontWeight: 800, color: C.ink, whiteSpace: 'nowrap' }}>{label}</span>
    </div>
  );
  return (
    <AbsoluteFill style={{ background: '#D8CFC2', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, background: 'radial-gradient(ellipse at 40% 35%, #E9E2D7 0%, #CBC0B0 100%)' }}>
        {chip(scene.who.to, toX, toY, pass > 0.9)}
        {scene.stay && frame >= cue(scene.stay, Infinity) ? (() => {
          const sp2 = spring({ frame: frame - cue(scene.stay, Infinity), fps, config: SPRING.soft });
          return <div style={{ opacity: Math.min(1, sp2 * 1.5), transform: `translateY(${(1 - sp2) * 14}px)` }}>{chip(`${scene.who.from} · saath`, toX + (R ? 40 : 30), toY + (R ? 96 : 92), false)}</div>;
        })() : null}
        <div style={{ position: 'absolute', left: slipL, top: slipT, width: W, background: '#FFF8D6', borderRadius: 8, boxShadow: '0 30px 60px -30px rgba(0,0,0,0.55)', transform: `translate(${dx}px, ${dy}px) rotate(${-1.5 + pass * 2}deg) scale(${1 - pass * (R ? 0.18 : 0.42)})`, transformOrigin: R ? 'center top' : 'left top', padding: R ? '26px 34px 30px' : '24px 34px 28px' }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', borderBottom: '3px solid #15171C', paddingBottom: 12 }}>
            <span style={{ fontSize: R ? 34 : 32, fontWeight: 840, letterSpacing: '0.12em', textTransform: 'uppercase', color: C.ink }}>Handover</span>
            <span style={{ fontSize: R ? 28 : 28, fontWeight: 720, color: C.inkSoft }}>{scene.who.from} → {scene.who.to}</span>
          </div>
          {scene.rows.map((r, i) => {
            const on = frame >= fs[i];
            const p = interpolate(frame - fs[i], [0, 6 + r.text.length * 0.55], [0, 1], clamp);
            return (
              <div key={i} style={{ display: 'flex', gap: 18, alignItems: 'baseline', padding: R ? '18px 0' : '16px 0', borderBottom: '2px dashed #D9CFA8' }}>
                <span style={{ width: R ? 210 : 190, flexShrink: 0, fontSize: R ? 26 : 24, fontWeight: 800, letterSpacing: '0.08em', textTransform: 'uppercase', color: on ? '#8A6A12' : '#C9BD93' }}>{i + 1} · {r.label}</span>
                <span style={{ fontSize: R ? 36 : 36, fontWeight: 720, color: C.ink, lineHeight: 1.25, fontStyle: 'italic' }}>{r.text.slice(0, Math.floor(p * r.text.length))}</span>
              </div>
            );
          })}
        </div>
        {scene.counter && cp > 0.01 ? (
          <div style={{ position: 'absolute', ...(R ? { left: 0, right: 0, top: 1110, display: 'flex', justifyContent: 'center' } : { left: 1220, top: 640 }), opacity: Math.min(1, cp * 2), transform: `scale(${interpolate(cp, [0, 1], [0.8, 1])})` }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 16, background: C.ink, color: C.surface, borderRadius: 18, padding: R ? '18px 28px' : '18px 28px', maxWidth: R ? 900 : 560 }}>
              <span style={{ fontSize: R ? 76 : 72, fontWeight: 860, color: C.lime, lineHeight: 1 }}>0</span>
              <span style={{ fontSize: R ? 32 : 30, fontWeight: 720, lineHeight: 1.25 }}>{scene.counter.text}</span>
            </div>
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// Decision flowchart as the recap: each check lights in turn; every "haan"
// drops to the manager bar, the last "nahi" goes to handling it yourself.
export const DocFlow: React.FC<{ scene: Extract<Scene, { type: 'docflow' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  const n = scene.checks.length;
  const fs = scene.checks.map((c, i) => cue(c, 10 + i * 40));
  const footF = scene.foot ? cue(scene.foot, Infinity) : Infinity;
  const lastF = fs[n - 1];
  const p = (f: number, d = 14) => interpolate(frame - f, [0, d], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const lime = C.lime, dim = 'rgba(255,255,255,0.18)';
  if (R) {
    // reel: a vertical chain, each check with its own "Haan → manager" chip
    const top = 330, step = 196, dw = 330, dh = 150, cx = 270;
    return (
      <AbsoluteFill style={{ background: NIGHT, fontFamily: FONT }}>
        {scene.kicker ? <div style={{ position: 'absolute', left: 0, right: 0, top: 236, textAlign: 'center', fontSize: 30, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: lime, opacity: k }}>{scene.kicker}</div> : null}
        <svg width={width} height={1920} style={{ position: 'absolute', inset: 0 }}>
          {scene.checks.map((_, i) => {
            const y = top + i * step + dh / 2;
            const on = frame >= fs[i];
            return (
              <g key={i}>
                <path d={`M${cx} ${y - dh / 2} L${cx + dw / 2} ${y} L${cx} ${y + dh / 2} L${cx - dw / 2} ${y} Z`} fill={on ? '#22252B' : '#17181B'} stroke={on ? lime : dim} strokeWidth={4} />
                <line x1={cx + dw / 2} y1={y} x2={cx + dw / 2 + 140 * p(fs[i] + 6)} y2={y} stroke={on ? lime : dim} strokeWidth={5} />
                {i < n - 1 ? <line x1={cx} y1={y + dh / 2} x2={cx} y2={y + step - dh / 2} stroke={frame >= fs[i + 1] ? 'rgba(255,255,255,0.55)' : dim} strokeWidth={4} strokeDasharray="10 8" /> : null}
              </g>
            );
          })}
          <line x1={cx} y1={top + (n - 1) * step + dh} x2={cx} y2={top + (n - 1) * step + dh + 70 * p(lastF + 20)} stroke="rgba(255,255,255,0.55)" strokeWidth={4} strokeDasharray="10 8" />
        </svg>
        {scene.checks.map((c, i) => {
          const y = top + i * step;
          const on = frame >= fs[i];
          return (
            <React.Fragment key={i}>
              <div style={{ position: 'absolute', left: cx - dw / 2 + 40, width: dw - 80, top: y, height: dh, display: 'grid', placeItems: 'center', textAlign: 'center', fontSize: 28, fontWeight: 760, color: on ? C.surface : 'rgba(255,255,255,0.3)', lineHeight: 1.15 }}>{c.q}</div>
              <div style={{ position: 'absolute', left: cx + dw / 2 + 150, top: y + dh / 2 - 30, height: 60, display: 'flex', alignItems: 'center', gap: 10, padding: '0 20px', borderRadius: 12, background: on ? lime : 'transparent', border: on ? 'none' : `2px solid ${dim}`, color: C.ink, fontSize: 28, fontWeight: 800, opacity: on ? p(fs[i] + 10) : 0.3, whiteSpace: 'nowrap' }}>Haan → {scene.yes}</div>
            </React.Fragment>
          );
        })}
        <div style={{ position: 'absolute', left: cx - 170, top: top + (n - 1) * step + dh + 80, width: 340, textAlign: 'center', padding: '14px 10px', borderRadius: 14, border: '3px solid #5DBB63', color: '#9FE3A3', fontSize: 30, fontWeight: 800, opacity: p(lastF + 26) }}>Nahi → {scene.no}</div>
        {scene.foot && frame >= footF ? <div style={{ position: 'absolute', left: 70, right: 70, top: top + (n - 1) * step + dh + 190, textAlign: 'center', background: '#1C1E22', border: `2px solid ${lime}`, borderRadius: 16, padding: '16px 20px', color: C.surface, fontSize: 34, fontWeight: 760, lineHeight: 1.25, opacity: p(footF) }}>{scene.foot.text}</div> : null}
      </AbsoluteFill>
    );
  }
  // landscape: checks in a row; "haan" drops to a manager bar, "nahi" moves right
  const y0 = 330, dw = 250, dh = 170, gap = 330, x0 = 230;
  const xs = scene.checks.map((_, i) => x0 + i * gap);
  const barY = 560, barL = x0 - 100, barR = xs[n - 1] + 100;
  const endX = xs[n - 1] + gap - 20;
  return (
    <AbsoluteFill style={{ background: NIGHT, fontFamily: FONT }}>
      {scene.kicker ? <div style={{ position: 'absolute', left: 0, right: 0, top: 168, textAlign: 'center', fontSize: 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: lime, opacity: k }}>{scene.kicker}</div> : null}
      <svg width={width} height={1080} style={{ position: 'absolute', inset: 0 }}>
        {scene.checks.map((_, i) => {
          const x = xs[i];
          const on = frame >= fs[i];
          return (
            <g key={i}>
              <path d={`M${x} ${y0 - dh / 2} L${x + dw / 2} ${y0} L${x} ${y0 + dh / 2} L${x - dw / 2} ${y0} Z`} fill={on ? '#22252B' : '#17181B'} stroke={on ? lime : dim} strokeWidth={4} />
              <line x1={x} y1={y0 + dh / 2} x2={x} y2={y0 + dh / 2 + (barY - y0 - dh / 2) * p(fs[i] + 6)} stroke={on ? lime : dim} strokeWidth={5} />
              {i < n - 1 ? <line x1={x + dw / 2} y1={y0} x2={xs[i + 1] - dw / 2} y2={y0} stroke={frame >= fs[i + 1] ? 'rgba(255,255,255,0.55)' : dim} strokeWidth={4} strokeDasharray="10 8" /> : null}
            </g>
          );
        })}
        <line x1={xs[n - 1] + dw / 2} y1={y0} x2={xs[n - 1] + dw / 2 + (endX - 120 - xs[n - 1] - dw / 2) * p(lastF + 20)} y2={y0} stroke="rgba(255,255,255,0.55)" strokeWidth={4} strokeDasharray="10 8" />
      </svg>
      {scene.checks.map((c, i) => {
        const on = frame >= fs[i];
        return (
          <React.Fragment key={i}>
            <div style={{ position: 'absolute', left: xs[i] - dw / 2 + 34, width: dw - 68, top: y0 - dh / 2, height: dh, display: 'grid', placeItems: 'center', textAlign: 'center', fontSize: 26, fontWeight: 760, color: on ? C.surface : 'rgba(255,255,255,0.3)', lineHeight: 1.15 }}>{c.q}</div>
            <div style={{ position: 'absolute', left: xs[i] + 10, top: y0 + dh / 2 + 6, fontSize: 22, fontWeight: 800, color: lime, opacity: on ? p(fs[i] + 8) : 0 }}>Haan</div>
            {i < n - 1 ? <div style={{ position: 'absolute', left: xs[i] + dw / 2 + 8, top: y0 - 34, fontSize: 20, fontWeight: 700, color: 'rgba(255,255,255,0.55)', opacity: frame >= fs[i + 1] ? 1 : 0 }}>Nahi</div> : null}
          </React.Fragment>
        );
      })}
      <div style={{ position: 'absolute', left: barL, width: barR - barL, top: barY, height: 76, borderRadius: 16, background: frame >= fs[0] ? lime : 'transparent', border: frame >= fs[0] ? 'none' : `2px solid ${dim}`, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 14, color: C.ink, fontSize: 38, fontWeight: 820, opacity: Math.max(0.3, p(fs[0] + 14)) }}>
        <Icon name="user" size={34} strokeWidth={2.4} color={C.ink} /> {scene.yes}
      </div>
      <div style={{ position: 'absolute', left: endX - 120, width: 240, top: y0 - 60, height: 120, borderRadius: 16, border: '3px solid #5DBB63', display: 'grid', placeItems: 'center', textAlign: 'center', color: '#9FE3A3', fontSize: 28, fontWeight: 800, lineHeight: 1.15, opacity: p(lastF + 26), padding: '0 12px' }}>{scene.no}</div>
      {scene.foot && frame >= footF ? <div style={{ position: 'absolute', left: barL, width: barR - barL, top: barY + 100, textAlign: 'center', background: '#1C1E22', border: `2px solid ${lime}`, borderRadius: 16, padding: '14px 20px', color: C.surface, fontSize: 34, fontWeight: 760, lineHeight: 1.25, opacity: p(footF) }}>{scene.foot.text}</div> : null}
    </AbsoluteFill>
  );
};

// ---------- devices for "Lambi queue aur intezaar"

// A top-down checkout map. Lanes are rows (columns on a reel) with the till at
// the end; customers are dots. A closed lane can light up; then the wrong move
// (the back of the line rushes over) and the right move (the front goes, the
// rest step up) play on their cues.
export const DocQueue: React.FC<{ scene: Extract<Scene, { type: 'docqueue' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  const n = scene.lanes.length;
  const openF = scene.open ? cue(scene.open, Infinity) : Infinity;
  const wrongF = scene.wrong ? cue(scene.wrong, Infinity) : Infinity;
  const rightF = scene.right ? cue(scene.right, Infinity) : Infinity;
  const capF = scene.caption ? cue(scene.caption, Infinity) : Infinity;
  const mv = (f: number, d = 22) => interpolate(frame - f, [0, d], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  // geometry: slot k of lane i (k = 0 is the front, next to the till)
  const L = R
    ? { x0: 120, x1: width - 120, tillY: 400, step: 88, top: 300, bottom: 1150 }
    : { y0: 210, y1: 770, tillX: 1320, step: 92 };
  const laneC = (i: number) => (R ? (L as any).x0 + ((i + 0.5) * ((L as any).x1 - (L as any).x0)) / n : (L as any).y0 + ((i + 0.5) * ((L as any).y1 - (L as any).y0)) / n);
  const pos = (i: number, slot: number) => (R ? { x: laneC(i), y: (L as any).tillY + 120 + slot * (L as any).step } : { x: (L as any).tillX - 120 - slot * (L as any).step, y: laneC(i) });
  const laneOpen = (i: number) => scene.lanes[i].open || (scene.open?.lane === i && frame >= openF);
  const wrongP = mv(wrongF);
  const undo = Number.isFinite(rightF) ? interpolate(frame - rightF, [0, 10], [1, 0], clamp) : 1;
  const rightP = mv(rightF, 24);
  const dots: React.ReactNode[] = [];
  scene.lanes.forEach((ln, i) => {
    for (let s = 0; s < ln.count; s++) {
      let p = pos(i, s);
      let col = '#8E9098', ring: string | null = null;
      const op = 1;
      const isYou = scene.you && scene.you.lane === i && scene.you.pos === s;
      if (scene.right && scene.right.lane === i) {
        if (s === 0) { const a = pos(i, 0), b = pos(scene.right.to, 0); p = { x: a.x + (b.x - a.x) * rightP, y: a.y + (b.y - a.y) * rightP }; if (rightP > 0) ring = C.lime; }
        else { const a = pos(i, s), b = pos(i, s - 1); p = { x: a.x + (b.x - a.x) * rightP, y: a.y + (b.y - a.y) * rightP }; }
      }
      if (scene.wrong && scene.wrong.lane === i && s === ln.count - 1 && wrongP > 0) {
        // the back of the line rushes to the new till, then goes back to its place
        const b = pos(scene.wrong.to, 0);
        const t = wrongP * undo;
        p = { x: p.x + (b.x - p.x) * t, y: p.y + (b.y - p.y) * t };
        if (undo > 0.02) ring = RED;
      }
      if (isYou) { col = C.lime; }
      dots.push(
        <g key={`${i}-${s}`} opacity={op}>
          <circle cx={p.x} cy={p.y} r={R ? 30 : 28} fill={col} stroke={ring ?? 'rgba(0,0,0,0.35)'} strokeWidth={ring ? 7 : 3} />
          {isYou ? <text x={p.x} y={p.y - (R ? 46 : 44)} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={R ? 30 : 28} fill={C.lime}>{scene.you!.label}</text> : null}
        </g>,
      );
    }
  });
  // labels sit beside the new till (landscape) or under the lanes (reel), clear of the dots
  const tag = (txt: string, x: number, y: number, col: string, p: number, mark: string) => (p <= 0.01 ? null : (
    <div style={{ position: 'absolute', left: x, top: y, transform: R ? 'translate(-50%, 0)' : 'translate(0, -50%)', opacity: p, display: 'flex', alignItems: 'center', gap: 10, background: 'rgba(14,15,18,0.9)', border: `3px solid ${col}`, color: C.surface, borderRadius: 12, padding: R ? '8px 16px' : '8px 16px', fontFamily: FONT, fontSize: R ? 30 : 30, fontWeight: 760, whiteSpace: 'nowrap' }}>
      <span style={{ color: col, fontWeight: 900 }}>{mark}</span>{txt}
    </div>
  ));
  const wTo = scene.wrong ? pos(scene.wrong.to, 0) : { x: 0, y: 0 };
  const rTo = scene.right ? pos(scene.right.to, 0) : { x: 0, y: 0 };
  return (
    <AbsoluteFill style={{ background: '#1B1D21', fontFamily: FONT }}>
      {/* the caption takes over the kicker's place, clear of the subtitles */}
      {scene.kicker ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 236 : 166, textAlign: 'center', fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: k * (1 - mv(capF, 8)) }}>{scene.kicker}</div> : null}
      <svg width={width} height={R ? 1920 : 1080} style={{ position: 'absolute', inset: 0 }}>
        {/* floor tiles */}
        {Array.from({ length: 30 }, (_, j) => <line key={j} x1={j * 80} y1={0} x2={j * 80} y2={1920} stroke="rgba(255,255,255,0.03)" strokeWidth={2} />)}
        {scene.lanes.map((ln, i) => {
          const on = laneOpen(i);
          const lit = scene.open?.lane === i ? mv(openF, 8) : on ? 1 : 0;
          if (R) {
            const x = laneC(i), w = (L as any).x1 - (L as any).x0;
            return (
              <g key={i}>
                <rect x={x - w / n / 2 + 10} y={(L as any).tillY - 70} width={w / n - 20} height={120} rx={14} fill={on ? '#2E3238' : '#24262B'} stroke={on ? C.lime : '#3A3C42'} strokeWidth={4} />
                <text x={x} y={(L as any).tillY + 10} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={820} fontSize={52} fill={on ? C.lime : '#55575E'}>{ln.n}</text>
                <circle cx={x + w / n / 2 - 34} cy={(L as any).tillY - 46} r={10} fill={on ? C.lime : '#4A4C52'} opacity={0.4 + 0.6 * lit} />
                <line x1={x} y1={(L as any).tillY + 70} x2={x} y2={(L as any).bottom} stroke="rgba(255,255,255,0.07)" strokeWidth={w / n - 60} strokeLinecap="round" />
              </g>
            );
          }
          const y = laneC(i), h = ((L as any).y1 - (L as any).y0) / n;
          return (
            <g key={i}>
              <line x1={240} y1={y} x2={(L as any).tillX - 40} y2={y} stroke="rgba(255,255,255,0.06)" strokeWidth={h - 34} strokeLinecap="round" />
              <rect x={(L as any).tillX} y={y - h / 2 + 10} width={180} height={h - 20} rx={14} fill={on ? '#2E3238' : '#24262B'} stroke={on ? C.lime : '#3A3C42'} strokeWidth={4} />
              <text x={(L as any).tillX + 70} y={y + 18} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={820} fontSize={50} fill={on ? C.lime : '#55575E'}>{ln.n}</text>
              <circle cx={(L as any).tillX + 142} cy={y} r={11} fill={on ? C.lime : '#4A4C52'} opacity={0.4 + 0.6 * lit} />
              {!on && !(scene.open?.lane === i && frame >= openF) ? <text x={(L as any).tillX + 200} y={y + 10} fontFamily="Bricolage Grotesque" fontWeight={760} fontSize={24} fill="#6A6C72">band</text> : null}
            </g>
          );
        })}
        {dots}
      </svg>
      {scene.wrong ? tag(scene.wrong.label, R ? width / 2 : (L as any).tillX + 200, R ? 1170 : wTo.y, RED, Math.min(wrongP, undo), '✕') : null}
      {scene.right ? tag(scene.right.label, R ? width / 2 : (L as any).tillX + 200, R ? 1170 : rTo.y, C.lime, rightP, '✓') : null}
      {scene.caption && frame >= capF ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 226 : 156, textAlign: 'center', fontSize: R ? 40 : 40, fontWeight: 800, color: C.lime, letterSpacing: '-0.01em', opacity: mv(capF, 12) }}>{scene.caption.text}</div> : null}
    </AbsoluteFill>
  );
};

// An hourglass between two columns: what makes a wait feel long (left) and
// what makes it feel short (right), lit pair by pair while the sand runs.
export const DocHourglass: React.FC<{ scene: Extract<Scene, { type: 'dochourglass' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  const fs = scene.pairs.map((p, i) => cue(p, 20 + i * 50));
  const t = interpolate(frame, [0, duration], [0.08, 0.9], clamp);
  const gw = R ? 220 : 240, gh = R ? 380 : 520;
  const gx = width / 2 - gw / 2, gy = R ? 280 : 200;
  const half = gh / 2 - 20;
  const topSand = half * (1 - t), botSand = half * t;
  const row = (txt: string, on: boolean, p: number, side: 'l' | 'r') => (
    <div style={{ display: 'flex', alignItems: 'center', gap: 14, justifyContent: side === 'l' ? 'flex-end' : 'flex-start', opacity: on ? Math.min(1, p * 1.4) : 0.15, transform: `translateX(${(1 - p) * (side === 'l' ? -20 : 20)}px)`, minHeight: R ? 96 : 92 }}>
      {side === 'r' ? <span style={{ width: 14, height: 14, borderRadius: '50%', background: C.lime, flexShrink: 0 }} /> : null}
      <span style={{ fontSize: R ? 34 : 40, fontWeight: 760, color: side === 'l' ? CORAL : C.surface, letterSpacing: '-0.02em', lineHeight: 1.1, textAlign: side === 'l' ? 'right' : 'left' }}>{txt}</span>
      {side === 'l' ? <span style={{ width: 14, height: 14, borderRadius: '50%', background: CORAL, flexShrink: 0 }} /> : null}
    </div>
  );
  const colW = R ? 470 : 560;
  return (
    <AbsoluteFill style={{ background: NIGHT, fontFamily: FONT }}>
      <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 220 : 164, textAlign: 'center', fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: k }}>{scene.title}</div>
      <svg width={gw + 40} height={gh + 40} style={{ position: 'absolute', left: gx - 20, top: gy + (R ? 30 : 20) }}>
        <g transform="translate(20 20)">
          <rect x={-10} y={-10} width={gw + 20} height={18} rx={6} fill="#8C6A4F" />
          <rect x={-10} y={gh - 8} width={gw + 20} height={18} rx={6} fill="#8C6A4F" />
          <path d={`M10 8 L${gw - 10} 8 Q${gw - 10} ${gh * 0.3} ${gw / 2 + 12} ${gh / 2} Q${gw - 10} ${gh * 0.7} ${gw - 10} ${gh - 8} L10 ${gh - 8} Q10 ${gh * 0.7} ${gw / 2 - 12} ${gh / 2} Q10 ${gh * 0.3} 10 8 Z`} fill="rgba(227,232,234,0.12)" stroke="rgba(255,255,255,0.5)" strokeWidth={4} />
          <clipPath id="hgTop"><path d={`M10 8 L${gw - 10} 8 Q${gw - 10} ${gh * 0.3} ${gw / 2 + 12} ${gh / 2} L${gw / 2 - 12} ${gh / 2} Q10 ${gh * 0.3} 10 8 Z`} /></clipPath>
          <clipPath id="hgBot"><path d={`M${gw / 2 - 12} ${gh / 2} L${gw / 2 + 12} ${gh / 2} Q${gw - 10} ${gh * 0.7} ${gw - 10} ${gh - 8} L10 ${gh - 8} Q10 ${gh * 0.7} ${gw / 2 - 12} ${gh / 2} Z`} /></clipPath>
          <rect x={0} y={gh / 2 - topSand} width={gw} height={topSand} fill="#E8C27A" clipPath="url(#hgTop)" />
          <rect x={0} y={gh - 8 - botSand} width={gw} height={botSand} fill="#E8C27A" clipPath="url(#hgBot)" />
          <line x1={gw / 2} y1={gh / 2} x2={gw / 2} y2={gh - 8 - botSand} stroke="#E8C27A" strokeWidth={4} strokeDasharray="6 6" strokeDashoffset={-frame * 2} />
        </g>
      </svg>
      {/* column heads */}
      <div style={{ position: 'absolute', ...(R ? { left: 50, width: colW, top: gy + gh + 90 } : { right: width / 2 + gw / 2 + 60, width: colW, top: 230 }), textAlign: R ? 'left' : 'right', fontSize: R ? 24 : 24, fontWeight: 800, letterSpacing: '0.14em', textTransform: 'uppercase', color: CORAL, opacity: k }}>{scene.left}</div>
      <div style={{ position: 'absolute', ...(R ? { right: 50, width: colW, top: gy + gh + 90, textAlign: 'right' } : { left: width / 2 + gw / 2 + 60, width: colW, top: 230 }), fontSize: R ? 24 : 24, fontWeight: 800, letterSpacing: '0.14em', textTransform: 'uppercase', color: C.lime, opacity: k }}>{scene.right}</div>
      <div style={{ position: 'absolute', ...(R ? { left: 50, width: colW, top: gy + gh + 140 } : { right: width / 2 + gw / 2 + 60, width: colW, top: 290 }), display: 'flex', flexDirection: 'column', gap: R ? 10 : 14 }}>
        {scene.pairs.map((p, i) => <React.Fragment key={i}>{R ? (
          <div style={{ opacity: frame >= fs[i] ? 1 : 0.15 }}><span style={{ fontSize: 32, fontWeight: 760, color: CORAL }}>{p.long}</span></div>
        ) : row(p.long, frame >= fs[i], interpolate(frame - fs[i], [0, 12], [0, 1], clamp), 'l')}</React.Fragment>)}
      </div>
      <div style={{ position: 'absolute', ...(R ? { right: 50, width: colW, top: gy + gh + 140 } : { left: width / 2 + gw / 2 + 60, width: colW, top: 290 }), display: 'flex', flexDirection: 'column', gap: R ? 10 : 14 }}>
        {scene.pairs.map((p, i) => <React.Fragment key={i}>{R ? (
          <div style={{ textAlign: 'right', opacity: frame >= fs[i] ? 1 : 0.15 }}><span style={{ fontSize: 32, fontWeight: 760, color: C.surface }}>{p.short}</span></div>
        ) : row(p.short, frame >= fs[i], interpolate(frame - fs[i] - 6, [0, 12], [0, 1], clamp), 'r')}</React.Fragment>)}
      </div>
      {scene.source ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 1290 : 790, textAlign: 'center', fontSize: R ? 22 : 22, fontWeight: 560, color: 'rgba(255,255,255,0.5)', opacity: k }}>{scene.source}</div> : null}
    </AbsoluteFill>
  );
};

// A POS receipt printing out of a till printer, one line per point, ending in a total.
export const DocReceipt: React.FC<{ scene: Extract<Scene, { type: 'docreceipt' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const fs = scene.items.map((it, i) => cue(it, 20 + i * 30));
  const totF = scene.total ? cue(scene.total, Infinity) : Infinity;
  const lineH = R ? 82 : 66;
  const W = R ? 760 : 700;
  const printed = fs.filter((f) => frame >= f).length + (frame >= totF ? 1.6 : 0);
  const lastF = Math.max(...fs.filter((f) => frame >= f), frame >= totF ? totF : -Infinity);
  const feed = Number.isFinite(lastF) ? interpolate(frame - lastF, [0, 10], [0, 1], clamp) : 0;
  const paperH = 120 + Math.max(0, printed - 1 + feed) * lineH;
  const top = R ? 300 : 150;
  const mono = 'ui-monospace, Menlo, monospace';
  return (
    <AbsoluteFill style={{ background: '#2A2C30', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 30%, #3A3D42 0%, #1E1F23 100%)' }} />
      {/* paper */}
      <div style={{ position: 'absolute', left: width / 2 - W / 2 + 30, top: top + 96, width: W - 60, height: paperH, background: '#FFFEFA', boxShadow: '0 30px 50px -30px rgba(0,0,0,0.7)', overflow: 'hidden', clipPath: 'polygon(0 0, 100% 0, 100% calc(100% - 12px), 96% 100%, 92% calc(100% - 12px), 88% 100%, 84% calc(100% - 12px), 80% 100%, 76% calc(100% - 12px), 72% 100%, 68% calc(100% - 12px), 64% 100%, 60% calc(100% - 12px), 56% 100%, 52% calc(100% - 12px), 48% 100%, 44% calc(100% - 12px), 40% 100%, 36% calc(100% - 12px), 32% 100%, 28% calc(100% - 12px), 24% 100%, 20% calc(100% - 12px), 16% 100%, 12% calc(100% - 12px), 8% 100%, 4% calc(100% - 12px), 0 100%)' }}>
        <div style={{ position: 'absolute', left: 0, right: 0, bottom: 14, padding: '0 34px', display: 'flex', flexDirection: 'column' }}>
          <div style={{ textAlign: 'center', fontFamily: FONT, fontSize: R ? 30 : 28, fontWeight: 840, letterSpacing: '0.18em', color: C.ink, height: 70, display: 'flex', alignItems: 'center', justifyContent: 'center', borderBottom: '3px dashed #B9BBC2' }}>{scene.head}</div>
          {scene.items.map((it, i) => frame >= fs[i] ? (
            <div key={i} style={{ height: lineH, display: 'flex', alignItems: 'center', gap: 16, fontFamily: mono, fontSize: R ? 32 : 28, fontWeight: 700, color: C.ink }}>
              <span style={{ color: '#6A6C75' }}>1 x</span>
              <span style={{ flex: 1, fontFamily: FONT, fontSize: R ? 36 : 32, fontWeight: 760, letterSpacing: '-0.01em' }}>{it.text}</span>
              <span style={{ color: '#3E6B12', fontWeight: 900 }}>✓</span>
            </div>
          ) : null)}
          {scene.total && frame >= totF ? (
            <div style={{ height: lineH * 1.6, display: 'flex', flexDirection: 'column', justifyContent: 'center', borderTop: '3px dashed #B9BBC2' }}>
              <div style={{ display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', fontFamily: mono, fontSize: R ? 36 : 32, fontWeight: 900, color: C.ink }}>
                <span>{scene.total.label}</span><span style={{ fontSize: R ? 60 : 54, background: C.lime, padding: '0 14px', borderRadius: 6 }}>{scene.total.value}</span>
              </div>
              {scene.foot ? <div style={{ textAlign: 'center', fontSize: R ? 24 : 22, fontWeight: 600, color: '#6A6C75', marginTop: 6 }}>{scene.foot}</div> : null}
            </div>
          ) : null}
        </div>
      </div>
      {/* printer */}
      <div style={{ position: 'absolute', left: width / 2 - W / 2, top, width: W, height: 110, borderRadius: 22, background: 'linear-gradient(180deg, #3B3E44, #202226)', boxShadow: '0 20px 40px -20px rgba(0,0,0,0.8)' }}>
        <div style={{ position: 'absolute', left: 40, right: 40, bottom: 14, height: 12, borderRadius: 6, background: '#0B0B0D' }} />
        <div style={{ position: 'absolute', left: 34, top: 26, width: 14, height: 14, borderRadius: '50%', background: C.lime, boxShadow: `0 0 12px ${C.lime}` }} />
        <div style={{ position: 'absolute', right: 34, top: 20, fontSize: 20, fontWeight: 800, letterSpacing: '0.2em', color: '#8E9098' }}>{scene.printer ?? 'POS · LANE 2'}</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- devices for "Wada kiya hai toh nibhao"

// A hanging tag with the promise just made, swinging in on its string (the
// shelf price-tag motif).
const PromiseTag: React.FC<{ promise: NonNullable<Extract<Scene, { type: 'docshot' }>['promise']>; top: number; right: number }> = ({ promise, top, right }) => {
  const { frame, fps, at } = useScene();
  const R = useLayout().isReel;
  const f = at(promise.at, 20) + Math.round((promise.delay ?? 0) * fps);
  if (frame < f) return null;
  const s = spring({ frame: frame - f, fps, config: { damping: 9, stiffness: 90, mass: 0.9 } });
  const swing = interpolate(s, [0, 1], [-28, 0]) + Math.sin((frame - f) * 0.12) * 2 * Math.max(0, 1 - (frame - f) / 90);
  return (
    <div style={{ position: 'absolute', right, top, width: R ? 340 : 330, transformOrigin: '50% -40px', transform: `rotate(${swing}deg)`, opacity: Math.min(1, s * 2), fontFamily: FONT }}>
      <div style={{ position: 'absolute', left: '50%', top: -44, width: 3, height: 46, background: 'rgba(255,255,255,0.7)' }} />
      <div style={{ background: '#FFFFFF', border: `3px solid ${C.ink}`, borderRadius: 12, overflow: 'hidden', boxShadow: '0 22px 40px -22px rgba(0,0,0,0.7)' }}>
        <div style={{ background: C.lime, padding: '8px 18px', display: 'flex', alignItems: 'center', gap: 10 }}>
          <span style={{ width: 14, height: 14, borderRadius: '50%', border: `3px solid ${C.ink}` }} />
          <span style={{ fontSize: R ? 26 : 24, fontWeight: 860, letterSpacing: '0.16em', color: C.ink }}>{promise.label ?? 'WADA'}</span>
        </div>
        <div style={{ padding: R ? '12px 18px 16px' : '12px 18px 14px', fontSize: R ? 34 : 32, fontWeight: 780, color: C.ink, lineHeight: 1.15, letterSpacing: '-0.01em' }}>{promise.text}</div>
      </div>
    </div>
  );
};

// A phone close-up. Message: a thread of bubbles. Call: contact, running timer
// and the live transcript. Reminder: an alarm card. A side card can tick off
// the points of the call as they are said.
// A white appliance carton with a crushed top corner, for photos of a damaged delivery.
const DentedCarton: React.FC<{ w: number }> = ({ w }) => (
  <svg width={w} height={w * 0.8} viewBox="0 0 200 160" style={{ display: 'block' }}>
    <path d="M30 40 L60 18 L190 18 L160 40 Z" fill="#E4E1DA" />
    <path d="M160 40 L190 18 L190 128 L160 150 Z" fill="#D2CEC5" />
    <path d="M10 40 L160 40 L160 150 L10 150 Z" fill="#F4F2EE" stroke="#C9C6BF" strokeWidth={2} />
    <rect x={10} y={108} width={150} height={20} fill="#3F6FB5" />
    <rect x={24} y={60} width={34} height={38} rx={6} fill="#3F6FB5" />
    <rect x={98} y={56} width={48} height={14} rx={3} fill="#C9C6BF" />
    <path d="M120 40 L160 40 L160 82 Z" fill="#9C978A" />
    <path d="M120 40 L142 58 L160 82" fill="none" stroke="#5E5A50" strokeWidth={3} strokeLinejoin="round" />
    <path d="M130 50 l8 2 M148 66 l6 -2" stroke="#5E5A50" strokeWidth={2.5} strokeLinecap="round" />
  </svg>
);

export const DocPhone: React.FC<{ scene: Extract<Scene, { type: 'docphone' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const fs = scene.lines.map((l, i) => cue(l, 20 + i * 40));
  const side = scene.side;
  // reels: a smaller phone when a side card sits under it, so the card clears the subtitles
  const pw = R ? (side ? 360 : 420) : 380, ph = R ? (side ? 610 : 820) : 680;
  const px = R ? width / 2 - pw / 2 : side ? 380 : width / 2 - pw / 2;
  const py = R ? 240 : 160;
  const secs = Math.max(0, Math.floor(frame / fps));
  const lastI = fs.reduce((acc, f, j) => (frame >= f ? j : acc), -1);
  const screen = (() => {
    if (scene.mode === 'call') {
      return (
        <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(180deg, #23303F, #12161C)', display: 'flex', flexDirection: 'column', alignItems: 'center', paddingTop: 70 }}>
          <div style={{ width: 120, height: 120, borderRadius: '50%', background: '#4B5D7C', display: 'grid', placeItems: 'center' }}><Icon name="user" size={64} strokeWidth={2} color={C.surface} /></div>
          <div style={{ marginTop: 18, fontSize: 38, fontWeight: 780, color: C.surface }}>{scene.title}</div>
          <div style={{ marginTop: 4, fontSize: 22, fontWeight: 620, color: 'rgba(255,255,255,0.6)' }}>{scene.sub ?? 'Outgoing call'} · 0{Math.floor(secs / 60)}:{String(secs % 60).padStart(2, '0')}</div>
          <div style={{ position: 'absolute', left: 18, right: 18, top: 330, display: 'flex', flexDirection: 'column', gap: 10 }}>
            {lastI >= 0 ? (() => {
              const l = scene.lines[lastI];
              const p = interpolate(frame - fs[lastI], [0, 8 + l.text.length * 0.6], [0, 1], clamp);
              return <div style={{ background: 'rgba(255,255,255,0.1)', borderRadius: 14, padding: '12px 16px', fontSize: 25, fontWeight: 650, color: C.surface, lineHeight: 1.35 }}>“{l.text.slice(0, Math.floor(p * l.text.length))}”</div>;
            })() : null}
          </div>
          <div style={{ position: 'absolute', bottom: 46, width: 76, height: 76, borderRadius: '50%', background: '#E5484D', display: 'grid', placeItems: 'center' }}><Icon name="phone" size={36} strokeWidth={2.4} color={C.surface} /></div>
        </div>
      );
    }
    if (scene.mode === 'camera') {
      // the shot framing moves per photo: whole carton, then closer, then the crushed corner
      const shots = [{ s: 1, x: 0, y: 0 }, { s: 1.6, x: 40, y: 30 }, { s: 2.3, x: -90, y: 70 }, { s: 1.3, x: 20, y: -10 }];
      const cur = shots[Math.max(0, lastI + 1) % shots.length];
      const prev = shots[Math.max(0, lastI) % shots.length];
      const mv = lastI >= 0 ? interpolate(frame - fs[lastI], [6, 26], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) }) : 0;
      const sc = prev.s + (cur.s - prev.s) * mv, tx = prev.x + (cur.x - prev.x) * mv, ty = prev.y + (cur.y - prev.y) * mv;
      const flash = lastI >= 0 ? interpolate(frame - fs[lastI], [0, 2, 7], [0, 0.9, 0], clamp) : 0;
      return (
        <div style={{ position: 'absolute', inset: 0, background: '#0B0C0E' }}>
          <div style={{ position: 'absolute', left: 0, right: 0, top: 60, bottom: 150, background: 'linear-gradient(180deg, #E9E6DF, #CFCAC0)', overflow: 'hidden' }}>
            <div style={{ position: 'absolute', left: '50%', top: '52%', transform: `translate(-50%, -50%) translate(${tx}px, ${ty}px) scale(${sc})` }}><DentedCarton w={260} /></div>
            {[[0, 0], [1, 0], [0, 1], [1, 1]].map(([a, b], k) => (
              <div key={k} style={{ position: 'absolute', [a ? 'right' : 'left']: 40, [b ? 'bottom' : 'top']: 40, width: 34, height: 34, borderColor: '#FFE14A', borderStyle: 'solid', borderWidth: 0, ...(a ? { borderRightWidth: 4 } : { borderLeftWidth: 4 }), ...(b ? { borderBottomWidth: 4 } : { borderTopWidth: 4 }) } as React.CSSProperties} />
            ))}
            <div style={{ position: 'absolute', left: 14, top: 12, background: 'rgba(0,0,0,0.55)', color: '#FFFFFF', borderRadius: 8, padding: '4px 10px', fontSize: 18, fontWeight: 760 }}>{scene.title}</div>
            {lastI >= 0 ? <div style={{ position: 'absolute', right: 14, top: 12, background: '#FFE14A', color: C.ink, borderRadius: 8, padding: '4px 10px', fontSize: 18, fontWeight: 820 }}>{scene.lines[lastI].text}</div> : null}
            <div style={{ position: 'absolute', inset: 0, background: '#FFFFFF', opacity: flash }} />
          </div>
          <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: 150, display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 22px' }}>
            <div style={{ display: 'flex', gap: 6 }}>
              {scene.lines.map((l, i) => frame >= fs[i] ? <div key={i} style={{ width: 44, height: 44, borderRadius: 8, overflow: 'hidden', border: '2px solid #FFFFFF', background: '#E9E6DF', display: 'grid', placeItems: 'center' }}><DentedCarton w={40} /></div> : null)}
            </div>
            <div style={{ width: 74, height: 74, borderRadius: '50%', border: '5px solid #FFFFFF', display: 'grid', placeItems: 'center' }}><div style={{ width: 58, height: 58, borderRadius: '50%', background: flash > 0.1 ? '#C9CBD1' : '#FFFFFF' }} /></div>
            <div style={{ width: 44, fontSize: 18, fontWeight: 800, color: '#FFE14A', textAlign: 'right' }}>{Math.max(0, lastI + 1)}</div>
          </div>
        </div>
      );
    }
    if (scene.mode === 'reminder') {
      const k = spring({ frame: frame - 6, fps, config: SPRING.pop });
      const ring = Math.sin(frame * 0.9) * 6 * Math.max(0, 1 - frame / 45);
      return (
        <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(180deg, #2A2F37, #15181D)', padding: '60px 18px' }}>
          <div style={{ textAlign: 'center', fontSize: 74, fontWeight: 300, color: C.surface, fontVariantNumeric: 'tabular-nums' }}>{scene.sub ?? '4:00'}</div>
          <div style={{ marginTop: 30, background: C.lime, borderRadius: 18, padding: '16px 18px', transform: `scale(${interpolate(k, [0, 1], [0.9, 1])}) rotate(${ring * 0.2}deg)`, opacity: Math.min(1, k * 2) }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: 20, fontWeight: 800, letterSpacing: '0.1em', textTransform: 'uppercase', color: C.ink }}><Icon name="clock" size={24} strokeWidth={2.4} color={C.ink} /> Reminder</div>
            <div style={{ marginTop: 6, fontSize: 30, fontWeight: 800, color: C.ink, lineHeight: 1.2 }}>{scene.title}</div>
            {scene.lines.map((l, i) => frame >= fs[i] ? <div key={i} style={{ marginTop: 6, fontSize: 23, fontWeight: 650, color: '#2B3445', lineHeight: 1.3 }}>· {l.text}</div> : null)}
          </div>
        </div>
      );
    }
    return (
      <div style={{ position: 'absolute', inset: 0, background: '#ECE5DD', display: 'flex', flexDirection: 'column' }}>
        <div style={{ background: '#2F3A4A', padding: '46px 18px 14px', display: 'flex', alignItems: 'center', gap: 12 }}>
          <div style={{ width: 46, height: 46, borderRadius: '50%', background: C.lime, display: 'grid', placeItems: 'center', fontSize: 20, fontWeight: 900, color: C.ink }}>{scene.title.slice(0, 1)}</div>
          <div><div style={{ fontSize: 24, fontWeight: 780, color: C.surface }}>{scene.title}</div><div style={{ fontSize: 17, color: 'rgba(255,255,255,0.6)' }}>{scene.sub ?? ''}</div></div>
        </div>
        <div style={{ flex: 1, padding: '18px 14px', display: 'flex', flexDirection: 'column', gap: 12 }}>
          {scene.lines.map((l, i) => {
            if (frame < fs[i]) return null;
            const s = spring({ frame: frame - fs[i], fps, config: SPRING.pop });
            const me = l.from === 'me';
            return <div key={i} style={{ alignSelf: me ? 'flex-end' : 'flex-start', maxWidth: '86%', background: me ? '#DCF8C6' : '#FFFFFF', borderRadius: me ? '14px 14px 4px 14px' : '14px 14px 14px 4px', padding: '10px 14px', fontSize: 24, fontWeight: 620, color: C.ink, lineHeight: 1.3, boxShadow: '0 2px 4px rgba(0,0,0,0.12)', transform: `scale(${interpolate(s, [0, 1], [0.8, 1])})`, transformOrigin: me ? 'right bottom' : 'left bottom', opacity: Math.min(1, s * 2) }}>{l.photo ? <div style={{ display: 'flex', gap: 6, marginBottom: 8 }}>{[0, 1, 2].map((k) => <div key={k} style={{ width: 86, height: 70, borderRadius: 8, background: '#E9E6DF', display: 'grid', placeItems: 'center', overflow: 'hidden' }}><DentedCarton w={80 + k * 14} /></div>)}</div> : null}{l.text}</div>;
          })}
        </div>
      </div>
    );
  })();
  return (
    <AbsoluteFill style={{ background: '#C9CDD2', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, background: 'radial-gradient(ellipse at 40% 40%, #E3E6EA 0%, #B4B9C0 100%)' }}>
        <div style={{ position: 'absolute', left: px, top: py, width: pw, height: ph, borderRadius: 54, background: '#0E0F12', padding: 14, boxShadow: '0 40px 70px -30px rgba(0,0,0,0.7)' }}>
          <div style={{ position: 'relative', width: '100%', height: '100%', borderRadius: 42, overflow: 'hidden' }}>
            {screen}
            <div style={{ position: 'absolute', left: '50%', top: 12, transform: 'translateX(-50%)', width: 110, height: 28, borderRadius: 14, background: '#0E0F12' }} />
          </div>
        </div>
        {side ? (
          <div style={{ position: 'absolute', ...(R ? { left: 70, right: 70, top: py + ph + 40 } : { left: px + pw + 90, width: 760, top: 210 }), background: '#FFFFFF', borderRadius: 20, padding: R ? '22px 28px' : '24px 30px', boxShadow: '0 30px 50px -30px rgba(0,0,0,0.5)' }}>
            <div style={{ fontSize: R ? 26 : 24, fontWeight: 800, letterSpacing: '0.12em', textTransform: 'uppercase', color: C.inkSoft, marginBottom: 10 }}>{side.title}</div>
            {side.items.map((it, i) => {
              const f = cue(it, 40 + i * 40);
              const on = frame >= f;
              const p = interpolate(frame - f, [0, 10], [0, 1], clamp);
              return (
                <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 16, padding: R ? '10px 0' : '10px 0', borderTop: i ? '2px solid #EEEEE8' : 'none' }}>
                  <span style={{ width: R ? 40 : 38, height: R ? 40 : 38, borderRadius: 10, flexShrink: 0, display: 'grid', placeItems: 'center', background: on ? C.lime : C.sunken, transform: `scale(${on ? interpolate(p, [0, 1], [0.7, 1]) : 1})` }}>{on ? <Icon name="check" size={R ? 26 : 24} strokeWidth={2.8} color={C.ink} /> : null}</span>
                  <span style={{ fontSize: R ? 36 : 38, fontWeight: on ? 780 : 650, color: on ? C.ink : '#A7A9AF', letterSpacing: '-0.01em' }}>{it.text}</span>
                </div>
              );
            })}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// A scale from losing trust to gaining it. Pins drop to their positions on cue;
// a bracket can join two pins that land close together.
export const DocAxis: React.FC<{ scene: Extract<Scene, { type: 'docaxis' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const k = spring({ frame: frame - 2, fps, config: SPRING.soft });
  const x0 = R ? 110 : 260, x1 = R ? width - 110 : width - 260, y = R ? 900 : 580;
  const X = (p: number) => x0 + ((p + 1) / 2) * (x1 - x0);
  const tone = (t: string) => (t === 'red' ? CORAL : t === 'lime' ? C.lime : '#8E9098');
  const brF = scene.bracket ? cue(scene.bracket, Infinity) : Infinity;
  const bp = interpolate(frame - brF, [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill style={{ background: NIGHT, fontFamily: FONT }}>
      {scene.kicker ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 330 : 176, textAlign: 'center', fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: k }}>{scene.kicker}</div> : null}
      <svg width={width} height={R ? 1920 : 1080} style={{ position: 'absolute', inset: 0 }}>
        <defs>
          <linearGradient id="axg" x1="0" x2="1"><stop offset="0" stopColor={CORAL} /><stop offset="0.5" stopColor="#5A5C66" /><stop offset="1" stopColor={C.lime} /></linearGradient>
        </defs>
        <rect x={x0} y={y - 6} width={(x1 - x0) * k} height={12} rx={6} fill="url(#axg)" />
        <line x1={X(0)} y1={y - 26} x2={X(0)} y2={y + 26} stroke="rgba(255,255,255,0.5)" strokeWidth={3} />
        {scene.pins.map((p, i) => {
          const f = cue(p, 20 + i * 40);
          if (frame < f) return null;
          const s = spring({ frame: frame - f, fps, config: { damping: 11, stiffness: 140, mass: 0.8 } });
          const h = (R ? 150 : 120) + (i % 2) * (R ? 120 : 90);
          const py = y - h * s;
          return (
            <g key={i}>
              <line x1={X(p.pos)} y1={y} x2={X(p.pos)} y2={py} stroke={tone(p.tone)} strokeWidth={4} />
              <circle cx={X(p.pos)} cy={y} r={14} fill={tone(p.tone)} stroke={NIGHT} strokeWidth={4} />
            </g>
          );
        })}
        {scene.bracket && bp > 0 ? (() => {
          const a = X(scene.pins[scene.bracket.from].pos), b = X(scene.pins[scene.bracket.to].pos);
          const by = y + (R ? 70 : 60);
          return <path d={`M${a} ${by - 16} L${a} ${by} L${a + (b - a) * bp} ${by} ${bp > 0.98 ? `L${b} ${by - 16}` : ''}`} stroke={C.surface} strokeWidth={4} fill="none" />;
        })() : null}
      </svg>
      {scene.pins.map((p, i) => {
        const f = cue(p, 20 + i * 40);
        if (frame < f) return null;
        const s = spring({ frame: frame - f, fps, config: { damping: 11, stiffness: 140, mass: 0.8 } });
        const h = (R ? 150 : 120) + (i % 2) * (R ? 120 : 90);
        return <div key={i} style={{ position: 'absolute', left: X(p.pos), top: y - h * s, transform: 'translate(-50%, -100%)', background: tone(p.tone), color: p.tone === 'grey' ? C.surface : C.ink, borderRadius: 12, padding: R ? '10px 18px' : '10px 20px', fontSize: R ? 34 : 34, fontWeight: 800, whiteSpace: 'nowrap', opacity: Math.min(1, s * 2) }}>{p.label}</div>;
      })}
      <div style={{ position: 'absolute', left: x0, top: y + (R ? 150 : 30), fontSize: R ? 28 : 26, fontWeight: 760, color: CORAL, opacity: k }}>← {scene.ends[0]}</div>
      <div style={{ position: 'absolute', right: (R ? 1080 : 1920) - x1, top: y + (R ? 150 : 30), fontSize: R ? 28 : 26, fontWeight: 760, color: C.lime, opacity: k }}>{scene.ends[1]} →</div>
      {scene.bracket && bp > 0.6 ? (() => {
        const a = X(scene.pins[scene.bracket.from].pos), b = X(scene.pins[scene.bracket.to].pos);
        return <div style={{ position: 'absolute', left: (a + b) / 2, top: y + (R ? 84 : 72), transform: 'translateX(-50%)', fontSize: R ? 32 : 30, fontWeight: 780, color: C.surface, whiteSpace: 'nowrap', opacity: interpolate(bp, [0.6, 1], [0, 1]) }}>{scene.bracket.text}</div>;
      })() : null}
      {scene.source ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 1180 : 760, textAlign: 'center', fontSize: R ? 22 : 22, fontWeight: 560, color: 'rgba(255,255,255,0.5)', opacity: k }}>{scene.source}</div> : null}
    </AbsoluteFill>
  );
};

// A week planner page as the recap: entries land on their days as they are said.
export const DocWeek: React.FC<{ scene: Extract<Scene, { type: 'docweek' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const n = scene.days.length;
  const W = R ? 960 : 1560, top = R ? 300 : 170, H = R ? 1040 : 640;
  const tint = (t?: string) => (t === 'coral' ? '#F5C9B8' : t === 'ink' ? C.ink : C.lime);
  const count = scene.entries.map((e, i) => scene.entries.slice(0, i).filter((x) => x.day === e.day).length);
  return (
    <AbsoluteFill style={{ background: '#D8CFC2', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, background: 'radial-gradient(ellipse at 45% 35%, #E9E2D7 0%, #CBC0B0 100%)' }}>
        <div style={{ position: 'absolute', left: width / 2 - W / 2, top, width: W, height: H, background: '#FFFDF5', borderRadius: 14, boxShadow: '0 30px 60px -30px rgba(0,0,0,0.55)', transform: 'rotate(-0.6deg)', overflow: 'hidden' }}>
          {scene.title ? <div style={{ height: R ? 80 : 70, display: 'flex', alignItems: 'center', padding: '0 30px', fontSize: R ? 36 : 34, fontWeight: 820, color: C.ink, borderBottom: '3px solid #15171C' }}>{scene.title}</div> : null}
          <div style={{ position: 'absolute', left: 0, right: 0, top: scene.title ? (R ? 80 : 70) : 0, bottom: 0, display: 'flex', flexDirection: R ? 'column' : 'row' }}>
            {scene.days.map((d, i) => (
              <div key={i} style={{ flex: 1, borderLeft: !R && i ? '2px solid #E7E1D2' : 'none', borderTop: R && i ? '2px solid #E7E1D2' : 'none', display: 'flex', flexDirection: R ? 'row' : 'column' }}>
                <div style={{ ...(R ? { width: 170, paddingLeft: 24, display: 'flex', alignItems: 'center' } : { height: 56, display: 'flex', alignItems: 'center', justifyContent: 'center', borderBottom: '2px solid #E7E1D2' }), fontSize: R ? 30 : 26, fontWeight: 800, letterSpacing: '0.06em', textTransform: 'uppercase', color: C.inkSoft }}>{d}</div>
              </div>
            ))}
          </div>
          {scene.entries.map((e, i) => {
            const f = cue(e, 20 + i * 30);
            if (frame < f) return null;
            const s = spring({ frame: frame - f, fps, config: { damping: 12, stiffness: 170, mass: 0.7 } });
            const colW = W / n;
            const rowH = (H - (scene.title ? (R ? 80 : 70) : 0)) / n;
            const pos = R
              ? { left: 190 + count[i] * 360, top: (scene.title ? 80 : 0) + e.day * rowH + rowH / 2 - 52, width: 340 }
              : { left: e.day * colW + 14, top: (scene.title ? 70 : 0) + 72 + count[i] * 150, width: colW - 28 };
            const rot = [-2.5, 2, -1.5, 3][i % 4];
            return (
              <div key={i} style={{ position: 'absolute', ...pos, minHeight: R ? 104 : 130, background: tint(e.tone), color: e.tone === 'ink' ? C.surface : C.ink, borderRadius: 6, padding: R ? '12px 16px' : '14px 16px', fontSize: R ? 30 : 30, fontWeight: 800, lineHeight: 1.15, letterSpacing: '-0.01em', boxShadow: '0 16px 24px -16px rgba(0,0,0,0.5)', transform: `rotate(${rot}deg) scale(${interpolate(s, [0, 1], [1.3, 1])})`, opacity: Math.min(1, s * 2) }}>{e.text}</div>
            );
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- device for "End of Day: Cash Closing"

// The day-end closing sheet on a clipboard, seen from above on the dark cash
// desk. Each mode's row writes in its POS figure and counts up the actual
// figure; on its check cue it gets a lime "Mila" tick or a red gap pill. A
// register note, two signatures and a SEALED stamp can follow.
export const DocTally: React.FC<{ scene: Extract<Scene, { type: 'doctally' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const rowF = scene.rows.map((r, i) => cue(r, 15 + i * 30));
  const chkF = scene.rows.map((r) => cue(r.check, Infinity));
  const noteF = cue(scene.note, Infinity), signF = cue(scene.sign, Infinity), sealF = cue(scene.seal, Infinity);
  const W = R ? 980 : 1240;
  const top = R ? 290 : 120;
  const rowH = R ? 128 : 104;
  const cols = R ? [230, 230, 230, 210] : [300, 300, 300, 260];
  const mono = 'ui-monospace, Menlo, monospace';
  const pen = '#1D3C8F';
  const fsz = R ? 34 : 32;
  return (
    <AbsoluteFill style={{ background: '#2B2722', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 35%, #4A4239 0%, #221E1A 100%)' }} />
      <div style={{ position: 'absolute', left: width / 2 - W / 2, top, width: W, transform: `scale(${push}) rotate(-0.6deg)`, transformOrigin: '50% 40%' }}>
        {/* clipboard */}
        <div style={{ position: 'absolute', inset: '-26px -26px -26px -26px', borderRadius: 26, background: 'linear-gradient(160deg, #A9875E, #7C5E3E)', boxShadow: '0 50px 80px -40px rgba(0,0,0,0.85)' }} />
        <div style={{ position: 'absolute', left: W / 2 - 130, top: -52, width: 260, height: 64, borderRadius: 14, background: 'linear-gradient(180deg, #C9CCD2, #8E9198)', boxShadow: '0 8px 14px -6px rgba(0,0,0,0.6)' }} />
        <div style={{ position: 'relative', background: '#FFFEFA', borderRadius: 8, padding: R ? '44px 34px 34px' : '40px 46px 30px' }}>
          <div style={{ display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', borderBottom: `4px solid ${C.ink}`, paddingBottom: 14 }}>
            <span style={{ fontSize: R ? 44 : 44, fontWeight: 840, letterSpacing: '-0.02em', color: C.ink }}>{scene.title}</span>
            {scene.sub ? <span style={{ fontSize: R ? 26 : 26, fontWeight: 650, color: C.muted }}>{scene.sub}</span> : null}
          </div>
          <div style={{ display: 'flex', fontSize: R ? 22 : 22, fontWeight: 800, letterSpacing: '0.12em', color: C.muted, padding: '14px 0 8px', borderBottom: `2px solid ${C.borderStrong}` }}>
            {['MODE', 'POS KE HISAAB SE', 'ASAL', 'FARK'].map((h, i) => <span key={h} style={{ width: cols[i], textAlign: i === 0 ? 'left' : 'right' }}>{h}</span>)}
          </div>
          {scene.rows.map((r, i) => {
            const t = frame - rowF[i];
            const on = interpolate(t, [0, 10], [0, 1], clamp);
            const counted = Math.round(interpolate(t, [8, 32], [0, r.actual], { ...clamp, easing: Easing.out(Easing.cubic) }) / 10) * 10;
            const c = frame - chkF[i];
            const cs = c >= 0 ? spring({ frame: c, fps, config: SPRING.snappy }) : 0;
            const gap = r.actual - r.pos;
            return (
              <div key={i} style={{ display: 'flex', alignItems: 'center', height: rowH, borderBottom: `2px dashed ${C.borderStrong}`, opacity: on, background: c >= 0 && gap !== 0 ? `rgba(180,73,47,${0.08 * cs})` : 'transparent' }}>
                <span style={{ width: cols[0], fontSize: R ? 38 : 38, fontWeight: 800, color: C.ink }}>{r.label}</span>
                <span style={{ width: cols[1], textAlign: 'right', fontFamily: mono, fontSize: fsz, fontWeight: 800, color: C.ink }}>{t >= 0 ? inr(r.pos) : ''}</span>
                <span style={{ width: cols[2], textAlign: 'right', fontFamily: mono, fontSize: fsz + 2, fontWeight: 800, color: pen, fontStyle: 'italic' }}>{t >= 8 ? inr(counted) : ''}</span>
                <span style={{ width: cols[3], display: 'flex', justifyContent: 'flex-end' }}>
                  {c >= 0 ? (
                    <span style={{ display: 'inline-flex', alignItems: 'center', gap: 8, padding: R ? '8px 18px' : '8px 18px', borderRadius: 999, fontSize: R ? 28 : 28, fontWeight: 840, border: `3px solid ${C.ink}`, background: gap === 0 ? C.lime : RED, color: gap === 0 ? C.ink : '#FFF', transform: `scale(${0.6 + 0.4 * cs})` }}>
                      {gap === 0 ? '✓ Mila' : `${inr(Math.abs(gap))} ${gap < 0 ? 'kam' : 'zyaada'}`}
                    </span>
                  ) : null}
                </span>
              </div>
            );
          })}
          <div style={{ display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', gap: 24, minHeight: R ? 210 : 150, paddingTop: 18 }}>
            <div style={{ flex: 1 }}>
              {scene.note && frame >= noteF ? (
                <div style={{ display: 'inline-block', fontFamily: mono, fontStyle: 'italic', fontSize: R ? 28 : 28, fontWeight: 760, color: pen, borderLeft: `6px solid ${RED}`, paddingLeft: 14, opacity: interpolate(frame - noteF, [0, 10], [0, 1], clamp), maxWidth: R ? 420 : 520 }}>{scene.note.text}</div>
              ) : null}
            </div>
            {scene.sign ? scene.sign.names.map((n, k) => {
              const f = signF + k * Math.round(0.9 * fps);
              const p = frame >= f ? interpolate(frame - f, [0, 18], [0, 1], clamp) : 0;
              return (
                <div key={k} style={{ width: R ? 220 : 250, textAlign: 'center' }}>
                  <div style={{ height: R ? 64 : 60, display: 'flex', alignItems: 'flex-end', justifyContent: 'center', overflow: 'hidden' }}>
                    <span style={{ fontFamily: 'cursive', fontStyle: 'italic', fontSize: R ? 46 : 44, fontWeight: 600, color: pen, clipPath: `inset(0 ${100 - p * 100}% 0 0)`, whiteSpace: 'nowrap' }}>{n}</span>
                  </div>
                  <div style={{ borderTop: `2px solid ${C.ink}`, marginTop: 4, paddingTop: 6, fontSize: R ? 22 : 22, fontWeight: 760, color: C.muted, letterSpacing: '0.08em' }}>{scene.sign!.roles[k].toUpperCase()}</div>
                </div>
              );
            }) : null}
          </div>
        </div>
        {scene.seal && frame >= sealF ? (() => {
          const s = spring({ frame: frame - sealF, fps, config: { damping: 12, stiffness: 180, mass: 0.7 } });
          return (
            <div style={{ position: 'absolute', left: R ? 50 : 70, bottom: R ? 70 : 50, transform: `rotate(-8deg) scale(${interpolate(s, [0, 1], [1.8, 1])})`, opacity: Math.min(1, s * 1.4), border: `6px solid ${RED}`, borderRadius: 12, padding: '8px 22px', color: RED, fontSize: R ? 40 : 42, fontWeight: 900, letterSpacing: '0.14em', background: 'rgba(255,254,250,0.6)', mixBlendMode: 'multiply' }}>{scene.seal.text}</div>
          );
        })() : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------- device for "Before Opening: The Floor Walk"

// A top-down plan of the store on the night background. From the entrance the
// walk route draws to each stop on its cue while a dot walks it; each stop can
// then get a status chip (lime ok, ink fixed, amber note) and the clock in the
// corner shows the time at the latest stop.
const ROUTE_POS: [number, number][] = [[0.1, 0.9], [0.14, 0.42], [0.5, 0.14], [0.86, 0.36], [0.8, 0.82]];
export const DocRoute: React.FC<{ scene: Extract<Scene, { type: 'docroute' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width, height } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const box = R ? { x: 90, y: 400, w: width - 180, h: 840 } : { x: 400, y: 220, w: 1120, h: 480 };
  const pts = scene.stops.map((st, i) => {
    const [fx, fy] = st.pos ?? ROUTE_POS[i % ROUTE_POS.length];
    return { x: box.x + fx * box.w, y: box.y + fy * box.h };
  });
  const door = { x: box.x + 0.1 * box.w, y: box.y + box.h };
  const fs = scene.stops.map((st, i) => cue(st, 15 + i * 40));
  const stF = scene.stops.map((st) => (st.status ? cue(st.status, Infinity) : Infinity));
  const footF = cue(scene.foot, Infinity);
  const SEG = 22; // frames to walk one leg
  const legP = (i: number) => interpolate(frame - fs[i], [0, SEG], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
  // the walker: on the newest leg that has started
  let walker = door;
  scene.stops.forEach((_, i) => {
    if (frame >= fs[i]) {
      const a = i === 0 ? door : pts[i - 1];
      const t = legP(i);
      walker = { x: a.x + (pts[i].x - a.x) * t, y: a.y + (pts[i].y - a.y) * t };
    }
  });
  const reached = scene.stops.map((_, i) => frame >= fs[i] + SEG);
  const lastTime = scene.stops.reduce<string | undefined>((acc, st, i) => (frame >= fs[i] && st.time ? st.time : acc), undefined);
  const TONE = { ok: { bg: C.lime, fg: C.ink, mark: '✓' }, fixed: { bg: '#FFFFFF', fg: C.ink, mark: '✓' }, note: { bg: '#F2B84B', fg: C.ink, mark: '✎' } } as const;
  const lbl = R ? 34 : 30;
  return (
    <AbsoluteFill style={{ background: NIGHT, overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 45%, #1F2A3A 0%, #0E0F12 75%)' }} />
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 50%' }}>
        <svg width={width} height={height} style={{ position: 'absolute', inset: 0 }}>
          <defs>
            <pattern id="dr-grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0 L0 0 0 40" fill="none" stroke="rgba(150,190,255,0.08)" strokeWidth="1.5" /></pattern>
          </defs>
          <rect x={box.x} y={box.y} width={box.w} height={box.h} fill="url(#dr-grid)" />
          {/* walls with a door gap */}
          <path d={`M ${door.x - 70} ${box.y + box.h} L ${box.x} ${box.y + box.h} L ${box.x} ${box.y} L ${box.x + box.w} ${box.y} L ${box.x + box.w} ${box.y + box.h} L ${door.x + 70} ${box.y + box.h}`} fill="none" stroke="#C9D6EA" strokeWidth={6} strokeLinejoin="round" />
          {scene.stops.map((_, i) => {
            if (frame < fs[i]) return null;
            const a = i === 0 ? door : pts[i - 1];
            const b = pts[i];
            const t = legP(i);
            return <line key={i} x1={a.x} y1={a.y} x2={a.x + (b.x - a.x) * t} y2={a.y + (b.y - a.y) * t} stroke={C.lime} strokeWidth={5} strokeLinecap="round" strokeDasharray="14 12" opacity={0.95} />;
          })}
          {scene.stops.map((_, i) => (
            <circle key={i} cx={pts[i].x} cy={pts[i].y} r={R ? 22 : 20} fill={reached[i] ? C.lime : '#1B2230'} stroke={reached[i] ? C.ink : '#6F7F99'} strokeWidth={4} />
          ))}
          {frame >= fs[0] ? <circle cx={walker.x} cy={walker.y} r={R ? 14 : 12} fill="#FFFFFF" stroke={C.lime} strokeWidth={5} /> : null}
        </svg>
        <div style={{ position: 'absolute', left: door.x - 90, top: box.y + box.h + 14, width: 180, textAlign: 'center', color: '#C9D6EA', fontSize: R ? 24 : 22, fontWeight: 800, letterSpacing: '0.16em' }}>↑ ENTRANCE</div>
        {scene.stops.map((st, i) => {
          const p = pts[i];
          const on = interpolate(frame - fs[i], [SEG - 6, SEG + 6], [0, 1], clamp);
          const left = p.x > box.x + box.w * 0.6;
          const s = frame >= stF[i] ? spring({ frame: frame - stF[i], fps, config: SPRING.snappy }) : 0;
          const tone = st.status ? TONE[st.status.kind] : TONE.ok;
          return (
            <div key={i} style={{ position: 'absolute', top: p.y - (R ? 40 : 36), ...(left ? { right: width - p.x + 36 } : { left: p.x + 36 }), opacity: on, display: 'flex', flexDirection: 'column', alignItems: left ? 'flex-end' : 'flex-start', gap: 8 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                <span style={{ width: R ? 38 : 34, height: R ? 38 : 34, borderRadius: '50%', background: C.ink, border: `3px solid ${C.lime}`, color: C.lime, fontSize: R ? 22 : 20, fontWeight: 900, display: 'inline-flex', alignItems: 'center', justifyContent: 'center' }}>{i + 1}</span>
                <span style={{ fontSize: lbl, fontWeight: 840, color: '#FFFFFF', letterSpacing: '-0.01em' }}>{st.label}</span>
              </div>
              {st.sub ? <span style={{ fontSize: R ? 24 : 22, fontWeight: 620, color: '#9FB0C8' }}>{st.sub}</span> : null}
              {st.status && s > 0 ? (
                <span style={{ display: 'inline-flex', alignItems: 'center', gap: 8, padding: '6px 16px', borderRadius: 999, background: tone.bg, color: tone.fg, border: `3px solid ${C.ink}`, fontSize: R ? 24 : 22, fontWeight: 840, transform: `scale(${0.6 + 0.4 * s})`, transformOrigin: left ? 'right center' : 'left center' }}>{tone.mark} {st.status.text}</span>
              ) : null}
            </div>
          );
        })}
      </div>
      {scene.title ? <div style={{ position: 'absolute', left: R ? 90 : 400, top: R ? 300 : 160, fontSize: R ? 26 : 22, fontWeight: 800, letterSpacing: '0.2em', color: C.lime }}>{scene.title.toUpperCase()}</div> : null}
      {lastTime ? (
        <div style={{ position: 'absolute', right: R ? 90 : 400, top: R ? 280 : 140, display: 'flex', alignItems: 'center', gap: 12, background: '#1B2230', border: '3px solid #3A4760', borderRadius: 16, padding: R ? '10px 22px' : '8px 20px' }}>
          <span style={{ fontSize: R ? 22 : 20, fontWeight: 800, letterSpacing: '0.14em', color: '#9FB0C8' }}>SAMAY</span>
          <span style={{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: R ? 44 : 40, fontWeight: 900, color: '#FFFFFF' }}>{lastTime}</span>
        </div>
      ) : null}
      {scene.foot && frame >= footF ? (
        <div style={{ position: 'absolute', left: 0, right: 0, top: R ? box.y - 72 : 140, display: 'flex', justifyContent: 'center', opacity: interpolate(frame - footF, [0, 10], [0, 1], clamp) }}>
          <span style={{ background: C.lime, color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 28px', fontSize: R ? 32 : 28, fontWeight: 840 }}>{scene.foot.text}</span>
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

// ---------- device for "Lights, Music, AC and Signage Check"

// The store's switch plate in close-up: a brushed plate with one rocker per
// system. Each label lights on its cue, the rocker flips up with a lime LED on
// its `on` cue, and a status chip can follow. Two rows of two on reels.
export const DocSwitch: React.FC<{ scene: Extract<Scene, { type: 'docswitch' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const n = scene.switches.length;
  const cols = R ? 2 : n;
  const cell = R ? { w: 380, h: 420 } : { w: 300, h: 420 };
  const gap = R ? 40 : 34;
  const plateW = cols * cell.w + (cols - 1) * gap + (R ? 100 : 120);
  const rows = Math.ceil(n / cols);
  const plateH = rows * cell.h + (rows - 1) * gap + (R ? 100 : 90);
  const top = R ? 400 : 250;
  const footF = cue(scene.foot, Infinity);
  const TONE = { ok: { bg: C.lime, fg: C.ink, mark: '✓' }, fixed: { bg: '#FFFFFF', fg: C.ink, mark: '✓' }, note: { bg: '#F2B84B', fg: C.ink, mark: '✎' } } as const;
  return (
    <AbsoluteFill style={{ background: '#2E2B27', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 40%, #4A4540 0%, #1C1A17 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 150, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', left: width / 2 - plateW / 2, top, width: plateW, height: plateH, transform: `scale(${push})`, transformOrigin: '50% 40%', borderRadius: 26, background: 'linear-gradient(160deg, #E4E2DD 0%, #C9C6BF 55%, #B7B3AB 100%)', boxShadow: '0 50px 80px -40px rgba(0,0,0,0.85), inset 0 2px 0 rgba(255,255,255,0.7)' }}>
        {[[18, 18], [plateW - 30, 18], [18, plateH - 30], [plateW - 30, plateH - 30]].map(([x, y], k) => (
          <div key={k} style={{ position: 'absolute', left: x, top: y, width: 12, height: 12, borderRadius: '50%', background: 'radial-gradient(circle at 35% 35%, #F2F1EE, #8E8A83)' }} />
        ))}
        <div style={{ position: 'absolute', left: R ? 50 : 60, top: R ? 50 : 45, display: 'grid', gridTemplateColumns: `repeat(${cols}, ${cell.w}px)`, gap }}>
          {scene.switches.map((sw, i) => {
            const lf = cue(sw, 15 + i * 25);
            const of = sw.on ? cue(sw.on, Infinity) : Infinity;
            const sf = sw.status ? cue(sw.status, Infinity) : Infinity;
            const shown = interpolate(frame - lf, [0, 10], [0.25, 1], clamp);
            const flip = frame >= of ? spring({ frame: frame - of, fps, config: { damping: 14, stiffness: 260, mass: 0.6 } }) : 0;
            const glow = frame >= of ? 0.75 + 0.25 * Math.sin((frame - of) * 0.25) : 0;
            const ss = frame >= sf ? spring({ frame: frame - sf, fps, config: SPRING.snappy }) : 0;
            const tone = sw.status ? TONE[sw.status.kind] : TONE.ok;
            return (
              <div key={i} style={{ height: cell.h, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14, opacity: shown }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 10, background: C.ink, borderRadius: 999, padding: '8px 18px 8px 10px' }}>
                  <span style={{ width: R ? 40 : 34, height: R ? 40 : 34, borderRadius: '50%', background: flip > 0.5 ? C.lime : '#3A3D45', display: 'inline-flex', alignItems: 'center', justifyContent: 'center' }}>
                    <Icon name={sw.icon} size={R ? 24 : 20} color={flip > 0.5 ? C.ink : '#C9CBD1'} />
                  </span>
                  <span style={{ fontSize: R ? 34 : 28, fontWeight: 840, color: '#FFFFFF' }}>{sw.label}</span>
                </div>
                {/* rocker */}
                <div style={{ position: 'relative', width: R ? 150 : 130, height: R ? 210 : 180, borderRadius: 18, background: 'linear-gradient(180deg, #F6F5F2, #D9D6D0)', boxShadow: 'inset 0 0 0 3px #A9A59D, 0 10px 16px -8px rgba(0,0,0,0.5)' }}>
                  <div style={{ position: 'absolute', left: 14, right: 14, top: 14, bottom: 14, borderRadius: 12, background: flip > 0.5 ? '#E9F8B8' : '#ECEAE6', transform: `perspective(400px) rotateX(${interpolate(flip, [0, 1], [-16, 16])}deg)`, boxShadow: `inset 0 ${interpolate(flip, [0, 1], [-14, 14])}px 18px rgba(0,0,0,0.18)` }}>
                    <div style={{ position: 'absolute', left: '50%', top: interpolate(flip, [0, 1], [70, 18]) + '%', width: 34, height: 8, marginLeft: -17, borderRadius: 4, background: flip > 0.5 ? '#6E9A12' : '#A9A59D' }} />
                  </div>
                </div>
                <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                  <span style={{ width: 18, height: 18, borderRadius: '50%', background: glow > 0 ? C.lime : '#5B5F68', boxShadow: glow > 0 ? `0 0 ${18 * glow}px ${C.lime}` : 'none', border: '2px solid #2A2C30' }} />
                  <span style={{ fontSize: R ? 24 : 22, fontWeight: 800, letterSpacing: '0.14em', color: glow > 0 ? '#2F3A12' : '#6A6C75' }}>{glow > 0 ? 'ON' : 'OFF'}</span>
                </div>
                {sw.sub ? <span style={{ fontSize: R ? 24 : 21, fontWeight: 650, color: '#45474F', textAlign: 'center', maxWidth: cell.w - 20 }}>{sw.sub}</span> : null}
                {sw.status && ss > 0 ? (
                  <span style={{ display: 'inline-flex', alignItems: 'center', gap: 8, padding: '6px 16px', borderRadius: 999, background: tone.bg, color: tone.fg, border: `3px solid ${C.ink}`, fontSize: R ? 24 : 21, fontWeight: 840, transform: `scale(${0.6 + 0.4 * ss})` }}>{tone.mark} {sw.status.text}</span>
                ) : null}
              </div>
            );
          })}
        </div>
      </div>
      {scene.foot && frame >= footF ? (
        <div style={{ position: 'absolute', left: 0, right: 0, top: R ? top - 82 : top + plateH + 26, display: 'flex', justifyContent: 'center', opacity: interpolate(frame - footF, [0, 10], [0, 1], clamp) }}>
          <span style={{ background: C.lime, color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 28px', fontSize: R ? 32 : 28, fontWeight: 840 }}>{scene.foot.text}</span>
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

// ---------- device for "The Opening Huddle"

// The huddle whiteboard in close-up: an aluminium-framed board with a marker
// tray. Each row is written left to right on its cue (key in a marker colour,
// value in black); a row can get a hand-drawn ring and a tick afterwards.
export const DocBoard: React.FC<{ scene: Extract<Scene, { type: 'docboard' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const W = R ? 960 : 1300;
  const top = R ? 330 : 150;
  const rowH = R ? 150 : 104;
  const H = (R ? 170 : 130) + scene.rows.length * rowH + 40;
  const INK = { blue: '#1F4FB5', red: '#C2362B', green: '#1E7A3C' } as const;
  const hand = "'Bricolage Grotesque', sans-serif";
  return (
    <AbsoluteFill style={{ background: '#D9D4CB', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 35%, #ECE8E1 0%, #BDB6AA 100%)' }} />
      <div style={{ position: 'absolute', left: width / 2 - W / 2, top, width: W, height: H, transform: `scale(${push})`, transformOrigin: '50% 30%' }}>
        <div style={{ position: 'absolute', inset: 0, borderRadius: 14, background: 'linear-gradient(180deg, #C9CDD3, #9EA3AB)', boxShadow: '0 40px 70px -40px rgba(0,0,0,0.6)' }} />
        <div style={{ position: 'absolute', inset: 14, borderRadius: 6, background: 'linear-gradient(170deg, #FFFFFF 0%, #F3F5F7 60%, #E9ECEF 100%)' }}>
          <div style={{ position: 'absolute', left: R ? 40 : 56, top: R ? 34 : 26, right: R ? 40 : 56, display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', borderBottom: `4px solid ${INK.blue}`, paddingBottom: 10 }}>
            <span style={{ fontFamily: hand, fontStyle: 'italic', fontSize: R ? 50 : 50, fontWeight: 800, color: INK.blue, letterSpacing: '-0.01em' }}>{scene.title}</span>
            {scene.sub ? <span style={{ fontFamily: hand, fontStyle: 'italic', fontSize: R ? 30 : 30, fontWeight: 700, color: '#5B606A' }}>{scene.sub}</span> : null}
          </div>
          {scene.rows.map((r, i) => {
            const f = cue(r, 20 + i * 40);
            const p = interpolate(frame - f, [0, 22], [0, 1], clamp);
            const rf = r.ring ? cue(r.ring, Infinity) : Infinity;
            const rp = interpolate(frame - rf, [0, 14], [0, 1], clamp);
            const tf = r.tick ? cue(r.tick, Infinity) : Infinity;
            const ts = frame >= tf ? spring({ frame: frame - tf, fps, config: SPRING.snappy }) : 0;
            const y = (R ? 150 : 118) + i * rowH;
            const col = INK[r.color ?? 'blue'];
            return frame >= f ? (
              <div key={i} style={{ position: 'absolute', left: R ? 40 : 56, right: R ? 40 : 56, top: y, height: rowH, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'flex-start' : 'center', justifyContent: R ? 'center' : 'flex-start', gap: R ? 4 : 24, clipPath: `inset(-20px ${100 - p * 100}% -20px -20px)` }}>
                <span style={{ fontFamily: hand, fontStyle: 'italic', fontSize: R ? 32 : 34, fontWeight: 800, color: col, minWidth: R ? 0 : 250 }}>{r.k}</span>
                <span style={{ position: 'relative', fontFamily: hand, fontStyle: 'italic', fontSize: R ? 40 : 40, fontWeight: 760, color: '#1B1D22', letterSpacing: '-0.01em' }}>
                  {r.v}
                  {rp > 0 ? (
                    <svg style={{ position: 'absolute', left: -18, top: -14, width: 'calc(100% + 36px)', height: 'calc(100% + 28px)', overflow: 'visible' }} viewBox="0 0 100 40" preserveAspectRatio="none">
                      <path d="M4 22 C 6 6, 90 2, 96 18 C 100 34, 18 40, 6 28 C 2 22, 8 12, 22 9" fill="none" stroke={INK.red} strokeWidth={2.2} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - rp} vectorEffect="non-scaling-stroke" />
                    </svg>
                  ) : null}
                </span>
                {ts > 0 ? <span style={{ position: R ? 'absolute' : 'relative', right: R ? 0 : undefined, fontSize: R ? 50 : 46, fontWeight: 900, color: INK.green, transform: `scale(${0.5 + 0.5 * ts}) rotate(-8deg)`, marginLeft: R ? 0 : 'auto' }}>✓</span> : null}
              </div>
            ) : null;
          })}
        </div>
        {/* marker tray with markers */}
        <div style={{ position: 'absolute', left: 40, right: 40, bottom: -22, height: 22, borderRadius: '0 0 10px 10px', background: 'linear-gradient(180deg, #B4B8BF, #8C9098)' }} />
        {[INK.blue, INK.red, INK.green].map((c, k) => (
          <div key={k} style={{ position: 'absolute', left: 80 + k * 110, bottom: -14, width: 90, height: 16, borderRadius: 8, background: `linear-gradient(90deg, ${c} 0 26%, #F2F2F2 26% 100%)`, boxShadow: '0 2px 3px rgba(0,0,0,0.3)' }} />
        ))}
      </div>
    </AbsoluteFill>
  );
};

// ---------- device for "Preparing for Peak Hours"

// A back-office tablet showing the hourly footfall report. Bars grow on the
// `bars` cue, then the peak hours light lime with a label, the prep window
// before them gets an amber hatched band, and a "now" line can drop in.
export const DocHours: React.FC<{ scene: Extract<Scene, { type: 'dochours' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const W = R ? 980 : 1320;
  const H = R ? 900 : 640;
  const top = R ? 380 : 150;
  const pad = { l: R ? 50 : 70, r: R ? 40 : 60, t: R ? 170 : 130, b: R ? 90 : 80 };
  const n = scene.values.length;
  const max = Math.max(...scene.values) * 1.12;
  const cw = (W - pad.l - pad.r) / n;
  const ch = H - pad.t - pad.b;
  const barsF = cue(scene.bars, 10);
  const peakF = scene.peak ? cue(scene.peak, Infinity) : Infinity;
  const prepF = scene.prep ? cue(scene.prep, Infinity) : Infinity;
  const nowF = scene.now ? cue(scene.now, Infinity) : Infinity;
  const inPeak = (i: number) => !!scene.peak && i >= scene.peak.from && i <= scene.peak.to && frame >= peakF;
  const band = (from: number, to: number, f: number, fill: string, label: string, color: string, stripes: boolean) => {
    const p = interpolate(frame - f, [0, 12], [0, 1], clamp);
    return (
      <div style={{ position: 'absolute', left: pad.l + from * cw, top: pad.t - 50, width: (to - from + 1) * cw, height: ch + 50, opacity: p, background: stripes ? `repeating-linear-gradient(135deg, ${fill} 0 12px, transparent 12px 24px)` : fill, borderRadius: 10, border: `3px dashed ${color}` }}>
        <span style={{ position: 'absolute', left: 0, right: 0, top: 8, textAlign: 'center', fontSize: R ? 26 : 24, fontWeight: 900, letterSpacing: '0.14em', color }}>{label.toUpperCase()}</span>
      </div>
    );
  };
  return (
    <AbsoluteFill style={{ background: NIGHT, overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 40%, #2A2F38 0%, #0E0F12 80%)' }} />
      <div style={{ position: 'absolute', left: width / 2 - W / 2 - 22, top: top - 22, width: W + 44, height: H + 44, borderRadius: 40, background: '#1A1C21', boxShadow: '0 50px 80px -40px rgba(0,0,0,0.9), inset 0 0 0 2px #2E3139', transform: `scale(${push})`, transformOrigin: '50% 40%' }}>
        <div style={{ position: 'absolute', left: 22, top: 22, width: W, height: H, borderRadius: 20, background: '#FAFAF7', overflow: 'hidden' }}>
          <div style={{ position: 'absolute', left: pad.l, right: pad.r, top: R ? 34 : 26, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'flex-start' : 'baseline', justifyContent: 'space-between', gap: 6 }}>
            <span style={{ fontSize: R ? 38 : 36, fontWeight: 840, color: C.ink, letterSpacing: '-0.02em' }}>{scene.title}</span>
            {scene.sub ? <span style={{ fontSize: R ? 24 : 22, fontWeight: 650, color: C.muted }}>{scene.sub}</span> : null}
          </div>
          {scene.tag ? <span style={{ position: 'absolute', left: pad.l, top: R ? 124 : 74, fontSize: R ? 20 : 18, fontWeight: 800, letterSpacing: '0.14em', color: '#8A8C94' }}>{scene.tag.toUpperCase()}</span> : null}
          {scene.prep ? band(scene.prep.from, scene.prep.to, prepF, 'rgba(242,184,75,0.22)', scene.prep.label, '#B07A10', true) : null}
          {scene.peak ? band(scene.peak.from, scene.peak.to, peakF, 'rgba(197,248,42,0.28)', scene.peak.label, '#4E6B07', false) : null}
          {scene.values.map((v, i) => {
            const p = interpolate(frame - barsF - i * 3, [0, 18], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
            const h = (v / max) * ch * p;
            const hot = inPeak(i);
            return (
              <div key={i}>
                <div style={{ position: 'absolute', left: pad.l + i * cw + cw * 0.18, width: cw * 0.64, top: pad.t + ch - h, height: h, borderRadius: '8px 8px 0 0', background: hot ? C.ink : '#B9BDC6' }} />
                {p > 0.9 ? <span style={{ position: 'absolute', left: pad.l + i * cw, width: cw, top: pad.t + ch - h - (R ? 34 : 30), textAlign: 'center', fontSize: R ? 20 : 20, fontWeight: 800, color: hot ? C.ink : '#8A8C94' }}>{v}</span> : null}
                <span style={{ position: 'absolute', left: pad.l + i * cw, width: cw, top: pad.t + ch + 12, textAlign: 'center', fontSize: R ? 22 : 22, fontWeight: 760, color: C.inkSoft }}>{scene.hours[i]}</span>
              </div>
            );
          })}
          <div style={{ position: 'absolute', left: pad.l, right: pad.r, top: pad.t + ch, height: 3, background: C.ink }} />
          {scene.now && frame >= nowF ? (() => {
            const p = interpolate(frame - nowF, [0, 12], [0, 1], clamp);
            const x = pad.l + (scene.now.index + 0.5) * cw;
            return (
              <div style={{ position: 'absolute', left: x - 2, top: pad.t - 10, width: 4, height: (ch + 10) * p, background: RED }}>
                <span style={{ position: 'absolute', left: 10, top: R ? 70 : 50, whiteSpace: 'nowrap', background: RED, color: '#FFF', borderRadius: 999, padding: '4px 12px', fontSize: R ? 22 : 20, fontWeight: 840 }}>{scene.now.label}</span>
              </div>
            );
          })() : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- device for "At Closing: Cash, Keys and Security"

// The back office in close-up. With `safe`: the open safe, the day's cash bag
// drops in, the door swings shut with the dial spinning, and an empty till
// drawer beside it. With `keys`: the wall key cabinet (keys hang on their hooks
// on cue, `out` lifts one away) next to the key register, written cell by cell
// ("~" draws a signature), and red "never" pills under it.
export const DocKeys: React.FC<{ scene: Extract<Scene, { type: 'dockeys' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const pop = (f: number) => (frame >= f ? spring({ frame: frame - f, fps, config: SPRING.pop }) : 0);
  const BRASS = '#D4B062';
  const keyShape = (s: number) => (
    <svg width={44 * s} height={110 * s} viewBox="0 0 44 110" style={{ display: 'block', overflow: 'visible' }}>
      <circle cx={22} cy={20} r={15} fill="none" stroke={BRASS} strokeWidth={8} />
      <rect x={17} y={34} width={10} height={70} rx={3} fill={BRASS} />
      <rect x={27} y={78} width={10} height={7} rx={2} fill={BRASS} />
      <rect x={27} y={92} width={14} height={7} rx={2} fill={BRASS} />
    </svg>
  );
  const kicker = scene.title ? (
    <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 168, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime }}>{scene.title.toUpperCase()}</div>
  ) : null;

  // ---- safe layout
  let safeEl: React.ReactNode = null;
  if (scene.safe) {
    const sw = R ? 600 : 520, sh = R ? 700 : 600;
    const sx = R ? width / 2 - sw / 2 : width / 2 - 560, sTop = R ? 360 : 236;
    const bagF = cue(scene.safe.bag, Infinity), shutF = cue(scene.safe.shut, Infinity), drF = cue(scene.safe.drawer, Infinity);
    const bag = frame >= bagF ? spring({ frame: frame - bagF, fps, config: { damping: 13, stiffness: 120, mass: 0.8 } }) : 0;
    const shut = frame >= shutF ? spring({ frame: frame - shutF, fps, config: { damping: 18, stiffness: 90, mass: 1 } }) : 0;
    const dial = frame >= shutF ? interpolate(frame - shutF, [8, 40], [0, 300], { ...clamp, easing: Easing.out(Easing.cubic) }) : 0;
    const lockP = pop(shutF + 34);
    const dp = pop(drF);
    const dx = R ? width / 2 - 300 : width / 2 + 120, dTop = R ? 1130 : 366, dw = R ? 600 : 520;
    safeEl = (
      <>
        <div style={{ position: 'absolute', left: sx, top: sTop, width: sw, height: sh, perspective: 1400 }}>
          {/* body */}
          <div style={{ position: 'absolute', inset: 0, borderRadius: 22, background: 'linear-gradient(160deg, #6A6E78 0%, #474B54 60%, #383B43 100%)', boxShadow: '0 50px 80px -40px rgba(0,0,0,0.9), inset 0 2px 0 rgba(255,255,255,0.25)' }} />
          {/* interior */}
          <div style={{ position: 'absolute', left: 34, right: 34, top: 34, bottom: 34, borderRadius: 12, background: 'linear-gradient(180deg, #17191E, #24272E)', overflow: 'hidden' }}>
            <div style={{ position: 'absolute', left: 0, right: 0, top: '58%', height: 10, background: '#555963' }} />
            {bag > 0.01 ? (
              <div style={{ position: 'absolute', left: '50%', top: '58%', width: R ? 230 : 200, height: R ? 200 : 176, marginLeft: R ? -115 : -100, marginTop: R ? -200 : -176, transform: `translateY(${(1 - bag) * -420}px)`, borderRadius: '30px 30px 22px 22px', background: 'linear-gradient(180deg, #A07A55, #7E5D3F)', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 6, boxShadow: 'inset 0 -10px 0 rgba(0,0,0,0.15)' }}>
                <div style={{ position: 'absolute', top: -14, width: 70, height: 24, borderRadius: 12, background: '#6B4E34' }} />
                <span style={{ fontSize: R ? 64 : 56, fontWeight: 860, color: '#F4E6CF', lineHeight: 1 }}>₹</span>
                <span style={{ fontSize: R ? 24 : 21, fontWeight: 800, color: '#F4E6CF', letterSpacing: '0.06em' }}>DAY CASH</span>
              </div>
            ) : null}
          </div>
          {/* door: hinged on the left, swings shut */}
          <div style={{ position: 'absolute', left: 20, top: 20, width: sw - 40, height: sh - 40, transformOrigin: 'left center', transform: `rotateY(${interpolate(shut, [0, 1], [-104, 0])}deg)`, borderRadius: 16, background: 'linear-gradient(150deg, #7C808A 0%, #575B64 70%, #4A4E57 100%)', boxShadow: 'inset 0 0 0 4px #3C3F47', backfaceVisibility: 'visible' }}>
            <div style={{ position: 'absolute', left: '50%', top: '40%', width: R ? 170 : 150, height: R ? 170 : 150, marginLeft: R ? -85 : -75, marginTop: R ? -85 : -75, borderRadius: '50%', background: 'radial-gradient(circle at 40% 35%, #D9DBE0, #8C9099)', boxShadow: '0 6px 12px rgba(0,0,0,0.4)', transform: `rotate(${dial}deg)` }}>
              {Array.from({ length: 12 }, (_, i) => (
                <div key={i} style={{ position: 'absolute', left: '50%', top: 8, width: 3, height: 14, marginLeft: -1.5, background: '#3A3D45', transformOrigin: `50% ${(R ? 85 : 75) - 8}px`, transform: `rotate(${i * 30}deg)` }} />
              ))}
              <div style={{ position: 'absolute', left: '50%', top: '50%', width: 40, height: 40, margin: -20, borderRadius: '50%', background: '#3A3D45' }} />
            </div>
            <div style={{ position: 'absolute', left: '50%', top: '72%', width: R ? 120 : 104, height: 16, marginLeft: R ? -60 : -52, borderRadius: 8, background: '#C9CBD1', boxShadow: '0 4px 8px rgba(0,0,0,0.4)' }} />
          </div>
          {lockP > 0 ? (
            <div style={{ position: 'absolute', left: '50%', bottom: -34, transform: `translateX(-50%) scale(${0.6 + 0.4 * lockP})`, display: 'flex', alignItems: 'center', gap: 10, background: C.lime, color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '8px 22px', fontSize: R ? 30 : 26, fontWeight: 860, whiteSpace: 'nowrap' }}>
              <Icon name="lock" size={R ? 28 : 24} color={C.ink} /> Safe locked
            </div>
          ) : null}
        </div>
        {scene.safe.drawer && dp > 0 ? (
          <div style={{ position: 'absolute', left: dx, top: dTop, width: dw, opacity: Math.min(1, dp * 1.5), transform: `translateY(${(1 - dp) * 30}px)` }}>
            <div style={{ fontSize: R ? 26 : 22, fontWeight: 800, letterSpacing: '0.16em', color: '#C9CBD1', marginBottom: 12 }}>TILL DRAWER</div>
            <div style={{ height: R ? 220 : 200, borderRadius: 14, background: 'linear-gradient(180deg, #2F3238, #24262C)', border: '6px solid #5C5F67', display: 'grid', gridTemplateColumns: 'repeat(5, 1fr)', gap: 10, padding: 14, boxSizing: 'border-box' }}>
              {Array.from({ length: 5 }, (_, i) => <div key={i} style={{ borderRadius: 8, background: '#1A1C21', boxShadow: 'inset 0 6px 10px rgba(0,0,0,0.6)' }} />)}
            </div>
            <div style={{ marginTop: 18, display: 'inline-flex', alignItems: 'center', gap: 10, background: C.lime, color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '8px 22px', fontSize: R ? 30 : 26, fontWeight: 860 }}>✓ {scene.safe.drawer.text}</div>
          </div>
        ) : null}
      </>
    );
  }

  // ---- key cabinet + register layout
  let keysEl: React.ReactNode = null;
  if (scene.keys) {
    const cw = R ? 760 : 560, ch = R ? 520 : 560;
    const cx = R ? width / 2 - cw / 2 : width / 2 - 770, cTop = R ? 360 : 250;
    const rw = R ? 960 : 900, rx = R ? width / 2 - rw / 2 : width / 2 - 130, rTop = R ? 980 : 250;
    const n = scene.keys.length, cols = 2, rows = Math.ceil(n / cols);
    const hp = scene.holders ? pop(cue(scene.holders, Infinity)) : 0;
    const colW = [0.28, 0.28, 0.2, 0.24];
    const rowH = R ? 84 : 78;
    keysEl = (
      <>
        <div style={{ position: 'absolute', left: cx, top: cTop, width: cw, height: ch, borderRadius: 18, background: 'linear-gradient(160deg, #D9D7D2, #B4B0A8)', boxShadow: '0 50px 80px -40px rgba(0,0,0,0.9)', padding: 26, boxSizing: 'border-box' }}>
          <div style={{ position: 'relative', width: '100%', height: '100%', borderRadius: 10, background: '#3A3D45', backgroundImage: 'radial-gradient(#4C5059 2px, transparent 2.5px)', backgroundSize: '22px 22px', display: 'grid', gridTemplateColumns: `repeat(${cols}, 1fr)`, gridTemplateRows: `repeat(${rows}, 1fr)` }}>
            {scene.keys.map((k, i) => {
              const kf = cue(k, 10 + i * 12);
              const outF = k.out ? cue(k.out, Infinity) : Infinity;
              const kin = pop(kf);
              const out = frame >= outF ? spring({ frame: frame - outF, fps, config: SPRING.soft }) : 0;
              const tagP = interpolate(frame - kf, [0, 8], [0, 1], clamp);
              return (
                <div key={i} style={{ position: 'relative', display: 'flex', flexDirection: 'column', alignItems: 'center', paddingTop: 22 }}>
                  <div style={{ width: 22, height: 22, borderRadius: '50%', background: 'radial-gradient(circle at 35% 35%, #F2F1EE, #8E8A83)', zIndex: 2 }} />
                  <div style={{ marginTop: -18, opacity: kin * (1 - out), transform: `translateY(${(1 - kin) * -26 - out * 60}px) rotate(${(1 - kin) * 8}deg)`, transformOrigin: '50% 0' }}>{keyShape(R ? 0.95 : 1)}</div>
                  <div style={{ position: 'absolute', bottom: R ? 14 : 18, display: 'flex', alignItems: 'center', gap: 8, opacity: tagP, background: '#FFFFFF', borderRadius: 8, padding: '4px 12px', fontSize: R ? 26 : 22, fontWeight: 820, color: C.ink, whiteSpace: 'nowrap' }}>
                    {k.label}
                    {out > 0.5 ? <span style={{ fontSize: R ? 20 : 17, fontWeight: 800, background: C.ink, color: C.lime, borderRadius: 6, padding: '2px 8px' }}>BAHAR</span> : null}
                  </div>
                </div>
              );
            })}
          </div>
          {scene.holders && hp > 0 ? (
            <div style={{ position: 'absolute', left: '50%', top: -30, transform: `translateX(-50%) scale(${0.6 + 0.4 * hp})`, display: 'flex', alignItems: 'center', gap: 10, background: C.ink, color: '#FFFFFF', border: `3px solid ${C.lime}`, borderRadius: 999, padding: '8px 22px 8px 12px', fontSize: R ? 28 : 24, fontWeight: 820, whiteSpace: 'nowrap' }}>
              <span style={{ width: R ? 38 : 34, height: R ? 38 : 34, borderRadius: '50%', background: C.lime, display: 'inline-flex', alignItems: 'center', justifyContent: 'center' }}><Icon name="key" size={R ? 24 : 20} color={C.ink} /></span>
              {scene.holders.text}
            </div>
          ) : null}
        </div>
        {scene.register ? (
          <div style={{ position: 'absolute', left: rx, top: rTop, width: rw, borderRadius: 10, background: '#FBFAF6', boxShadow: '0 50px 80px -40px rgba(0,0,0,0.9)', overflow: 'hidden', transform: `rotate(${R ? 0 : 0.6}deg) scale(${push})` }}>
            <div style={{ background: C.ink, color: C.lime, padding: R ? '18px 28px' : '16px 26px', fontSize: R ? 28 : 24, fontWeight: 840, letterSpacing: '0.16em' }}>KEY REGISTER</div>
            <div style={{ display: 'flex', padding: '0 20px', borderBottom: '3px solid #15171C' }}>
              {['Key', 'Naam', 'Time', 'Sign'].map((h, j) => (
                <div key={j} style={{ width: `${colW[j] * 100}%`, padding: '12px 8px', fontSize: R ? 24 : 21, fontWeight: 800, color: '#6A6C75', letterSpacing: '0.08em', textTransform: 'uppercase' }}>{h}</div>
              ))}
            </div>
            {[...scene.register.rows, ...Array.from({ length: Math.max(0, 3 - scene.register.rows.length) }, () => ({ cells: [] as { text: string; at?: string; delay?: number }[] }))].map((row, r) => (
              <div key={r} style={{ display: 'flex', alignItems: 'center', height: rowH, padding: '0 20px', borderBottom: '2px solid #D8D6CF' }}>
                {[0, 1, 2, 3].map((j) => {
                  const c = row.cells[j];
                  const f = c ? cue(c, Infinity) : Infinity;
                  const p = interpolate(frame - f, [0, 12], [0, 1], clamp);
                  const sig = c?.text === '~';
                  return (
                    <div key={j} style={{ width: `${colW[j] * 100}%`, padding: '0 8px', fontSize: R ? 32 : 29, fontWeight: 700, color: '#1F3A8A', fontStyle: 'italic', whiteSpace: 'nowrap', overflow: 'hidden' }}>
                      {c && p > 0 ? (sig ? (
                        <svg width={150} height={50} viewBox="0 0 150 50"><path d="M6 34 C 20 6, 30 6, 34 30 S 52 44, 60 20 S 80 6, 86 30 S 110 40, 144 16" fill="none" stroke="#1F3A8A" strokeWidth={4} strokeLinecap="round" strokeDasharray={260} strokeDashoffset={260 * (1 - p)} /></svg>
                      ) : c.text.slice(0, Math.ceil(c.text.length * p))) : null}
                    </div>
                  );
                })}
              </div>
            ))}
          </div>
        ) : null}
        {scene.never ? (
          <div style={{ position: 'absolute', left: R ? width / 2 - rw / 2 : rx, top: R ? rTop + 120 + 3 * rowH + 90 + 60 : rTop + 120 + 3 * rowH + 110, width: rw, display: 'flex', flexWrap: 'wrap', gap: R ? 16 : 14 }}>
            {scene.never.map((nv, i) => {
              const p = pop(cue(nv, Infinity));
              return p > 0 ? (
                <span key={i} style={{ display: 'inline-flex', alignItems: 'center', gap: 10, background: '#FFFFFF', color: C.ink, border: `3px solid ${RED}`, borderRadius: 999, padding: '8px 22px 8px 10px', fontSize: R ? 30 : 26, fontWeight: 820, transform: `scale(${0.6 + 0.4 * p})`, transformOrigin: 'left center' }}>
                  <span style={{ width: R ? 36 : 32, height: R ? 36 : 32, borderRadius: '50%', background: RED, color: '#FFFFFF', display: 'inline-flex', alignItems: 'center', justifyContent: 'center', fontSize: R ? 22 : 19, fontWeight: 900 }}>✕</span>
                  {nv.text}
                </span>
              ) : null;
            })}
          </div>
        ) : null}
      </>
    );
  }

  return (
    <AbsoluteFill style={{ background: '#22252B', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 40%, #3D414A 0%, #16181C 100%)' }} />
      {kicker}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 45%' }}>
        {safeEl}
        {keysEl}
      </div>
    </AbsoluteFill>
  );
};

// ---------- device for "GRN Basics"

// The three documents laid side by side on the receiving desk: one paper card
// per column (PO, invoice, the counted goods) rises on its cue, item rows fill
// across left to right, and each row can end in a status pill (lime ok, red
// short / diff, amber extra) that rings the cells that disagree. A lime ribbon
// `badge` spans the cards; a sticky `note` lands under them.
export const DocMatch: React.FC<{ scene: Extract<Scene, { type: 'docmatch' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.03], clamp);
  const n = scene.cols.length;
  const itemW = R ? 300 : 380, colW = R ? (n >= 4 ? 160 : n === 3 ? 214 : 300) : n >= 4 ? 240 : n === 3 ? 300 : 380, gap = R ? 12 : 22, statusW = R ? 0 : 300;
  const total = itemW + n * (colW + gap) + (statusW ? gap + statusW : 0);
  const left = width / 2 - total / 2;
  const top = R ? 430 : 268;
  const headH = R ? 130 : 124, rowH = R ? 138 : 100;
  const TONE = { ok: { bg: C.lime, fg: C.ink, mark: '✓' }, short: { bg: RED, fg: '#FFFFFF', mark: '−' }, diff: { bg: RED, fg: '#FFFFFF', mark: '≠' }, extra: { bg: '#F2B84B', fg: C.ink, mark: '+' } } as const;
  const colF = scene.cols.map((c, j) => cue(c, 6 + j * 10));
  const rowF = scene.rows.map((r, i) => cue(r, 4 + i * 4));
  const badgeF = cue(scene.badge, Infinity), noteF = cue(scene.note, Infinity);
  const bp = frame >= badgeF ? spring({ frame: frame - badgeF, fps, config: SPRING.pop }) : 0;
  const np = frame >= noteF ? spring({ frame: frame - noteF, fps, config: SPRING.pop }) : 0;
  const colX = (j: number) => left + itemW + gap + j * (colW + gap);
  const bodyH = headH + scene.rows.length * rowH + 24;
  return (
    <AbsoluteFill style={{ background: '#22252B', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 40%, #3D414A 0%, #16181C 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 168, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 45%' }}>
        {/* column cards */}
        {scene.cols.map((c, j) => {
          const p = frame >= colF[j] ? spring({ frame: frame - colF[j], fps, config: SPRING.soft }) : 0;
          return (
            <div key={j} style={{ position: 'absolute', left: colX(j), top, width: colW, height: bodyH, borderRadius: 10, background: '#FBFAF6', boxShadow: '0 40px 70px -40px rgba(0,0,0,0.9)', opacity: Math.min(1, p * 1.4), transform: `translateY(${(1 - p) * 60}px) rotate(${(j - 1) * 0.5}deg)` }}>
              <div style={{ height: headH, borderBottom: '3px solid #15171C', padding: R ? '16px 14px' : '14px 18px', boxSizing: 'border-box' }}>
                <div style={{ fontSize: R ? (n >= 4 ? 27 : 36) : 40, fontWeight: 880, color: C.ink, letterSpacing: '-0.01em' }}>{c.label}</div>
                {c.sub ? <div style={{ fontSize: R ? 22 : 23, fontWeight: 650, color: '#5A5C66', marginTop: 4, lineHeight: 1.2 }}>{c.sub}</div> : null}
              </div>
            </div>
          );
        })}
        {/* rows */}
        {scene.rows.map((r, i) => {
          const f = rowF[i];
          if (frame < f) return null;
          const p = interpolate(frame - f, [0, 8], [0, 1], clamp);
          const y = top + headH + 12 + i * rowH;
          const sf = r.status ? cue(r.status, Infinity) : Infinity;
          const sp = frame >= sf ? spring({ frame: frame - sf, fps, config: SPRING.pop }) : 0;
          const tone = r.status ? TONE[r.status.kind] : TONE.ok;
          const pill = r.status && sp > 0 ? (
            <span style={{ display: 'inline-flex', alignItems: 'center', gap: 8, padding: R ? '4px 14px' : '6px 18px', borderRadius: 999, background: tone.bg, color: tone.fg, border: `3px solid ${C.ink}`, fontSize: R ? 24 : 24, fontWeight: 860, whiteSpace: 'nowrap', transform: `scale(${0.6 + 0.4 * sp})`, transformOrigin: 'left center' }}>{tone.mark} {r.status.text}</span>
          ) : null;
          return (
            <React.Fragment key={i}>
              <div style={{ position: 'absolute', left, top: y, width: itemW, height: rowH - 12, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 8, opacity: p, transform: `translateX(${(1 - p) * -20}px)` }}>
                <span style={{ fontSize: R ? 30 : 36, fontWeight: 820, color: '#FFFFFF', lineHeight: 1.1 }}>{r.item}</span>
                {R ? <div style={{ height: 40 }}>{pill}</div> : null}
              </div>
              {r.vals.map((v, j) => {
                const vf = Math.max(f, colF[j]) + j * 5;
                const vp = interpolate(frame - vf, [0, 6], [0, 1], clamp);
                const ringed = (r.ring ?? []).includes(j) && sp > 0;
                return (
                  <div key={j} style={{ position: 'absolute', left: colX(j), top: y, width: colW, height: rowH - 12, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                    <span style={{ position: 'relative', fontSize: R ? 44 : 50, fontWeight: 760, color: '#1F3A8A', fontStyle: 'italic', opacity: vp, fontVariantNumeric: 'tabular-nums' }}>
                      {v}
                      {ringed ? <svg style={{ position: 'absolute', left: -26, top: -14, overflow: 'visible' }} width={(v.length * 26) + 52} height={78}><ellipse cx={(v.length * 26) / 2 + 26} cy={39} rx={(v.length * 26) / 2 + 22} ry={34} fill="none" stroke={RED} strokeWidth={5} strokeDasharray={400} strokeDashoffset={400 * (1 - sp)} /></svg> : null}
                    </span>
                  </div>
                );
              })}
              {!R ? <div style={{ position: 'absolute', left: colX(n), top: y, width: statusW, height: rowH - 12, display: 'flex', alignItems: 'center' }}>{pill}</div> : null}
              <div style={{ position: 'absolute', left: colX(0), top: y + rowH - 12, width: n * (colW + gap) - gap, height: 2, background: '#D8D6CF', opacity: p }} />
            </React.Fragment>
          );
        })}
        {scene.badge && bp > 0 ? (
          <div style={{ position: 'absolute', left: colX(0) - 10, top: top - (R ? 70 : 62), width: n * (colW + gap) - gap + 20, display: 'flex', justifyContent: 'center', transform: `scale(${0.7 + 0.3 * bp})`, opacity: Math.min(1, bp * 1.5) }}>
            <span style={{ background: C.lime, color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: R ? '8px 26px' : '8px 30px', fontSize: R ? 30 : 28, fontWeight: 880 }}>{scene.badge.text}</span>
          </div>
        ) : null}
        {scene.note && np > 0 ? (
          <div style={{ position: 'absolute', left: R ? width / 2 - 380 : colX(n - 1) - 120, top: top + bodyH + (R ? 40 : 26), width: R ? 760 : 560, transform: `rotate(-2deg) scale(${0.7 + 0.3 * np})`, opacity: Math.min(1, np * 1.5), background: '#FFE97A', borderRadius: 6, padding: R ? '18px 24px' : '14px 22px', boxShadow: '0 20px 30px -18px rgba(0,0,0,0.7)', fontSize: R ? 32 : 28, fontWeight: 760, color: '#1F3A8A', fontStyle: 'italic' }}>{scene.note.text}</div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------- device for "Recording Damaged or Short Deliveries"

// The vendor's delivery challan in close-up on the receiving table: printed
// header and item lines, then the receiver's remark handwritten line by line
// in blue, two signatures drawn on cue (receiver, then delivery person) and a
// red "received subject to remarks" stamp.
export const DocChallan: React.FC<{ scene: Extract<Scene, { type: 'docchallan' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.035], clamp);
  const W = R ? 960 : 1180;
  const left = width / 2 - W / 2;
  const top = R ? 300 : 150;
  const BLUE = '#1F3A8A';
  const signF = cue(scene.signs, Infinity);
  const sign2F = Number.isFinite(signF) ? signF + Math.round((scene.signs?.second ?? 1.2) * fps) : Infinity;
  const stampF = cue(scene.stamp, Infinity);
  const sp = frame >= stampF ? spring({ frame: frame - stampF, fps, config: { damping: 11, stiffness: 220, mass: 0.6 } }) : 0;
  const sig = (f: number) => interpolate(frame - f, [0, 16], [0, 1], clamp);
  const fsz = R ? 30 : 28;
  return (
    <AbsoluteFill style={{ background: '#B9A98F', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 40%, #D8C9AE 0%, #8E7E64 100%)' }} />
      <div style={{ position: 'absolute', left, top, width: W, transform: `scale(${push}) rotate(${R ? 0 : -0.8}deg)`, transformOrigin: '50% 30%', background: '#FBFAF4', borderRadius: 6, boxShadow: '0 50px 80px -40px rgba(0,0,0,0.8)', padding: R ? '28px 34px' : '26px 40px', boxSizing: 'border-box' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end', borderBottom: '3px solid #15171C', paddingBottom: 12 }}>
          <div>
            <div style={{ fontSize: R ? 22 : 20, fontWeight: 800, letterSpacing: '0.2em', color: '#6A6C75' }}>DELIVERY CHALLAN</div>
            <div style={{ fontSize: R ? 36 : 34, fontWeight: 860, color: C.ink }}>{scene.vendor}</div>
          </div>
          <div style={{ textAlign: 'right', fontSize: R ? 24 : 22, fontWeight: 700, color: '#45474F', lineHeight: 1.4 }}>No. {scene.number}<br />{scene.date}</div>
        </div>
        {scene.items.map((it, i) => (
          <div key={i} style={{ display: 'flex', justifyContent: 'space-between', padding: '12px 0', borderBottom: '2px solid #E2DFD6', fontSize: fsz, fontWeight: 700, color: C.ink }}>
            <span>{it.text}</span><span style={{ fontVariantNumeric: 'tabular-nums' }}>{it.qty}</span>
          </div>
        ))}
        <div style={{ marginTop: 16, fontSize: R ? 22 : 20, fontWeight: 800, letterSpacing: '0.16em', color: '#6A6C75' }}>REMARKS</div>
        <div style={{ minHeight: scene.remark.length * (R ? 52 : 48), backgroundImage: 'repeating-linear-gradient(transparent 0 46px, #DAD6CB 46px 48px)', paddingTop: 4 }}>
          {scene.remark.map((r, i) => {
            const f = cue(r, 20 + i * 30);
            const p = interpolate(frame - f, [0, 10 + r.text.length * 0.7], [0, 1], clamp);
            return <div key={i} style={{ height: R ? 52 : 48, fontSize: R ? 29 : 32, fontWeight: 700, fontStyle: 'italic', color: BLUE, whiteSpace: 'nowrap' }}>{r.text.slice(0, Math.floor(p * r.text.length))}</div>;
          })}
        </div>
        {scene.signs ? (
          <div style={{ display: 'flex', gap: 40, marginTop: 22 }}>
            {[0, 1].map((k) => {
              const p = sig(k ? sign2F : signF);
              return (
                <div key={k} style={{ flex: 1 }}>
                  <svg width="100%" height={60} viewBox="0 0 300 60" preserveAspectRatio="xMinYMid meet">
                    <path d={k ? 'M10 44 C 40 10, 60 50, 90 26 S 140 8, 160 40 S 220 50, 280 20' : 'M10 40 C 30 8, 50 8, 60 36 S 90 52, 110 22 S 150 6, 170 34 S 230 44, 290 14'} fill="none" stroke={BLUE} strokeWidth={4} strokeLinecap="round" strokeDasharray={420} strokeDashoffset={420 * (1 - p)} />
                  </svg>
                  <div style={{ borderTop: '2px solid #15171C', paddingTop: 6, fontSize: R ? 22 : 20, fontWeight: 760, color: '#45474F' }}>{scene.signs!.roles[k]}{p > 0.5 ? ` · ${scene.signs!.names[k]}` : ''}</div>
                </div>
              );
            })}
          </div>
        ) : null}
        {scene.stamp && sp > 0 ? (
          <div style={{ position: 'absolute', right: R ? 24 : 50, bottom: R ? 130 : 120, transform: `rotate(-10deg) scale(${interpolate(sp, [0, 1], [1.8, 1])})`, opacity: Math.min(1, sp * 2), border: `5px solid ${RED}`, color: RED, borderRadius: 10, padding: '6px 18px', fontSize: R ? 30 : 30, fontWeight: 880, letterSpacing: '0.08em', textAlign: 'center', lineHeight: 1.15, maxWidth: R ? 360 : 420, background: 'rgba(255,255,255,0.6)' }}>{scene.stamp.text}</div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------- devices for "Keeping the Backroom Organised"

// The backroom from above, drawn like a blueprint: zones fill in on their cues
// (receiving, damage, ready-for-floor ...), racks carry their codes, a `pick`
// opens one rack into numbered shelves with a callout (A-2 ...), the aisle can
// fill with cartons and a red X, then clear with a lime chip, and an exit sign.
export const DocPlan: React.FC<{ scene: Extract<Scene, { type: 'docplan' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.035], clamp);
  const W = R ? 960 : 1340, H = R ? 1040 : 640;
  const left = width / 2 - W / 2, top = R ? 330 : 220;
  const TONE = { lime: ['rgba(197,248,42,0.22)', C.lime], amber: ['rgba(242,184,75,0.22)', '#F2B84B'], red: ['rgba(229,72,77,0.22)', '#E5484D'], blue: ['rgba(110,160,230,0.22)', '#7FA8E6'], grey: ['rgba(255,255,255,0.08)', '#9EA3AD'] } as const;
  const box = (b: { x: number; y: number; w: number; h: number }) => ({ left: b.x * W, top: b.y * H, width: b.w * W, height: b.h * H });
  const a = scene.aisle;
  const aF = a ? cue(a, 0) : Infinity, bF = a?.blocked ? cue(a.blocked, Infinity) : Infinity, cF = a?.clear ? cue(a.clear, Infinity) : Infinity;
  const blockP = frame >= bF ? interpolate(frame - bF, [0, 10], [0, 1], clamp) * (1 - interpolate(frame - cF, [0, 14], [0, 1], clamp)) : 0;
  const clearP = frame >= cF ? spring({ frame: frame - cF - 8, fps, config: SPRING.pop }) : 0;
  const pk = scene.pick;
  const pF = pk ? cue(pk, Infinity) : Infinity;
  const pp = frame >= pF ? spring({ frame: frame - pF, fps, config: SPRING.soft }) : 0;
  const exF = scene.exit ? cue(scene.exit, Infinity) : Infinity;
  const ex = frame >= exF ? spring({ frame: frame - exF, fps, config: SPRING.pop }) : 0;
  return (
    <AbsoluteFill style={{ background: '#16263A', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 40%, #22395A 0%, #0F1A28 100%)' }} />
      <div style={{ position: 'absolute', inset: 0, backgroundImage: 'linear-gradient(rgba(255,255,255,0.05) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.05) 1px, transparent 1px)', backgroundSize: '40px 40px' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 156, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', left, top, width: W, height: H, transform: `scale(${push})`, transformOrigin: '50% 45%', border: '4px solid rgba(255,255,255,0.75)', borderRadius: 6 }}>
        {/* door gap at the bottom left: the way in from the shop floor */}
        <div style={{ position: 'absolute', left: W * 0.06, bottom: -6, width: W * 0.16, height: 8, background: '#16263A' }} />
        <div style={{ position: 'absolute', left: W * 0.06, bottom: -40, width: W * 0.16, textAlign: 'center', fontSize: R ? 22 : 18, fontWeight: 800, letterSpacing: '0.16em', color: 'rgba(255,255,255,0.75)' }}>↑ FLOOR SE</div>
        {a && frame >= aF ? (
          <div style={{ position: 'absolute', ...box(a), background: 'repeating-linear-gradient(135deg, rgba(255,255,255,0.08) 0 10px, transparent 10px 20px)', border: '2px dashed rgba(255,255,255,0.45)', borderRadius: 6, opacity: interpolate(frame - aF, [0, 10], [0, 1], clamp) }}>
            {a.label ? <div style={{ position: 'absolute', left: 0, right: 0, top: '50%', transform: 'translateY(-50%)', textAlign: 'center', fontSize: R ? 24 : 20, fontWeight: 800, letterSpacing: '0.2em', color: 'rgba(255,255,255,0.7)' }}>{a.label}</div> : null}
            {blockP > 0 ? (
              <>
                {[[0.12, 0.2, -8], [0.38, 0.5, 12], [0.62, 0.15, -4], [0.8, 0.55, 18]].map(([fx, fy, r], k) => (
                  <div key={k} style={{ position: 'absolute', left: `${fx * 100}%`, top: `${fy * 100}%`, width: R ? 70 : 64, height: R ? 54 : 48, background: '#C9A77C', border: '3px solid #8C6A4F', borderRadius: 4, transform: `rotate(${r}deg) scale(${blockP})`, opacity: blockP }} />
                ))}
                <svg style={{ position: 'absolute', inset: 0, overflow: 'visible', opacity: blockP }} width="100%" height="100%" viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M10 10 L90 90 M90 10 L10 90" stroke="#E5484D" strokeWidth={4} vectorEffect="non-scaling-stroke" style={{ strokeWidth: 8 }} /></svg>
              </>
            ) : null}
            {clearP > 0 && a.clear ? (
              <div style={{ position: 'absolute', left: '50%', top: '50%', transform: `translate(-50%, -50%) scale(${0.6 + 0.4 * clearP})`, background: C.lime, color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '8px 22px', fontSize: R ? 28 : 26, fontWeight: 860, whiteSpace: 'nowrap' }}>✓ {a.clear.text}</div>
            ) : null}
          </div>
        ) : null}
        {scene.zones.map((z, i) => {
          const f = cue(z.on ?? z, 10 + i * 14);
          if (frame < f) return null;
          const p = interpolate(frame - f, [0, 12], [0, 1], clamp);
          const [bg, fg] = TONE[z.tone];
          return (
            <div key={i} style={{ position: 'absolute', ...box(z), background: bg, border: `3px solid ${fg}`, borderRadius: 8, opacity: p, transform: `scale(${0.94 + 0.06 * p})`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: 8, boxSizing: 'border-box' }}>
              <div style={{ fontSize: R ? 32 : 30, fontWeight: 860, color: '#FFFFFF', lineHeight: 1.1 }}>{z.label}</div>
              {z.sub ? <div style={{ fontSize: R ? 22 : 19, fontWeight: 650, color: 'rgba(255,255,255,0.75)', marginTop: 4 }}>{z.sub}</div> : null}
            </div>
          );
        })}
        {(scene.racks ?? []).map((r, i) => {
          const f = cue(r.on ?? r, 6 + i * 4);
          if (frame < f) return null;
          const p = interpolate(frame - f, [0, 10], [0, 1], clamp);
          const picked = pk && pk.rack === i && pp > 0;
          return (
            <div key={i} style={{ position: 'absolute', ...box(r), background: picked ? '#3A4A2A' : '#4A5568', border: `3px solid ${picked ? C.lime : '#A9B1BF'}`, borderRadius: 6, opacity: p, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10 }}>
              <span style={{ width: R ? 46 : 42, height: R ? 46 : 42, borderRadius: 8, background: C.lime, color: C.ink, display: 'grid', placeItems: 'center', fontSize: R ? 28 : 26, fontWeight: 900 }}>{r.code}</span>
              {r.sub ? <span style={{ fontSize: R ? 22 : 20, fontWeight: 760, color: '#FFFFFF' }}>{r.sub}</span> : null}
            </div>
          );
        })}
        {pk && pp > 0 && scene.racks ? (() => {
          const r = scene.racks[pk.rack];
          const b = box(r);
          const cw = R ? 420 : 380, sh = R ? 52 : 46;
          // landscape: to the right of the rack; reel: below the racks, over the aisle
          const cx = R ? b.left : b.left + b.width + 30;
          const cy = R ? H * 0.56 : Math.max(10, b.top + b.height / 2 - (pk.shelves * sh) / 2 - 40);
          return (
            <div style={{ position: 'absolute', left: cx, top: cy, width: cw, opacity: Math.min(1, pp * 1.5), transform: `scale(${0.8 + 0.2 * pp})`, transformOrigin: R ? 'left top' : 'left center', background: '#FBFAF6', borderRadius: 12, padding: 14, boxShadow: '0 30px 50px -24px rgba(0,0,0,0.8)' }}>
              <div style={{ fontSize: R ? 24 : 21, fontWeight: 820, color: '#5A5C66', letterSpacing: '0.1em', marginBottom: 8 }}>RACK {r.code}</div>
              {Array.from({ length: pk.shelves }, (_, k) => {
                const n = k + 1;
                const on = n === pk.shelf;
                return (
                  <div key={k} style={{ height: sh, marginBottom: 6, borderRadius: 6, display: 'flex', alignItems: 'center', gap: 10, padding: '0 10px', background: on ? C.lime : '#ECEAE4', border: on ? `3px solid ${C.ink}` : '3px solid transparent' }}>
                    <span style={{ fontSize: R ? 24 : 22, fontWeight: 900, color: C.ink, width: 56 }}>{r.code}-{n}</span>
                    {on ? <span style={{ fontSize: R ? 24 : 21, fontWeight: 780, color: C.ink }}>{pk.text}</span> : null}
                  </div>
                );
              })}
            </div>
          );
        })() : null}
        {scene.exit && ex > 0 ? (
          <div style={{ position: 'absolute', left: scene.exit.x * W, top: scene.exit.y * H, transform: `translate(-50%, -50%) scale(${0.6 + 0.4 * ex})`, background: '#1F9D55', color: '#FFFFFF', borderRadius: 8, padding: '8px 16px', fontSize: R ? 26 : 22, fontWeight: 880, letterSpacing: '0.08em', whiteSpace: 'nowrap', border: '3px solid #FFFFFF' }}>FIRE EXIT</div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// One shelf seen front-on: shoeboxes in a row. Before `flip` the boxes show
// their blank sides; on `flip` each turns to show its size label. `swap`
// trades two boxes into size order with a little hop, `flags` pin a pill over
// a box, and the shelf edge carries the location tag (the shelf-tag motif).
export const DocShelf: React.FC<{ scene: Extract<Scene, { type: 'docshelf' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const n = scene.boxes.length;
  const bw = R ? 150 : 190, bh = R ? 120 : 140, gap = R ? 10 : 16;
  const rowW = n * bw + (n - 1) * gap;
  const left = width / 2 - rowW / 2;
  const base = R ? 900 : 640;
  const flipF = scene.flip ? cue(scene.flip, Infinity) : -1;
  const sw = scene.swap;
  const swF = sw ? cue(sw, Infinity) : Infinity;
  const sp = frame >= swF ? interpolate(frame - swF, [0, 22], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) }) : 0;
  const posOf = (i: number) => {
    const x0 = left + i * (bw + gap);
    if (!sw || sp === 0 || (i !== sw.a && i !== sw.b)) return { x: x0, y: 0 };
    const other = i === sw.a ? sw.b : sw.a;
    const x1 = left + other * (bw + gap);
    return { x: x0 + (x1 - x0) * sp, y: -Math.sin(sp * Math.PI) * (i === sw.a ? 90 : 40) };
  };
  return (
    <AbsoluteFill style={{ background: '#2B2925', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 45%, #4A463F 0%, #1A1815 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 156, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 55%' }}>
        {/* rack uprights and the shelf board */}
        <div style={{ position: 'absolute', left: left - 50, top: base - 420, width: 18, height: 560, background: '#80838B' }} />
        <div style={{ position: 'absolute', left: left + rowW + 32, top: base - 420, width: 18, height: 560, background: '#80838B' }} />
        <div style={{ position: 'absolute', left: left - 60, top: base, width: rowW + 120, height: 22, background: 'linear-gradient(180deg, #B5B8BF, #8E9198)', borderRadius: 3 }} />
        {scene.tag ? (
          <div style={{ position: 'absolute', left: width / 2 - (R ? 230 : 260), top: base + 26, width: R ? 460 : 520, background: '#FFFFFF', borderRadius: 6, borderLeft: `14px solid ${C.lime}`, padding: R ? '10px 18px' : '10px 20px', fontSize: R ? 28 : 28, fontWeight: 840, color: C.ink, boxShadow: '0 12px 20px -12px rgba(0,0,0,0.7)', textAlign: 'center' }}>{scene.tag}</div>
        ) : null}
        {scene.boxes.map((b, i) => {
          const { x, y } = posOf(i);
          const fp = flipF < 0 || !b.blank ? 1 : interpolate(frame - flipF - i * 3, [0, 10], [0, 1], clamp);
          const showLabel = fp > 0.5;
          const sx = Math.abs(Math.cos(fp * Math.PI));
          const col = b.color ?? '#E07B39';
          return (
            <div key={i} style={{ position: 'absolute', left: x, top: base - bh + y, width: bw, height: bh, transform: `scaleX(${Math.max(0.08, sx)})`, background: showLabel ? col : '#B8A588', border: '3px solid rgba(0,0,0,0.25)', borderRadius: 6, boxShadow: '0 14px 20px -12px rgba(0,0,0,0.7)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              {showLabel ? (
                <div style={{ background: '#FFFFFF', borderRadius: 4, padding: R ? '6px 10px' : '8px 14px', textAlign: 'center', minWidth: R ? 90 : 110 }}>
                  <div style={{ fontSize: R ? 16 : 16, fontWeight: 800, letterSpacing: '0.12em', color: '#6A6C75' }}>UK SIZE</div>
                  <div style={{ fontSize: R ? 40 : 46, fontWeight: 900, color: C.ink, lineHeight: 1 }}>{b.size}</div>
                </div>
              ) : <div style={{ width: '70%', height: 8, borderRadius: 4, background: 'rgba(0,0,0,0.12)' }} />}
            </div>
          );
        })}
        {(scene.flags ?? []).map((f, k) => {
          const ff = cue(f, Infinity);
          if (frame < ff) return null;
          const p = spring({ frame: frame - ff, fps, config: SPRING.pop });
          const { x } = posOf(f.box);
          const red = f.tone === 'red';
          return (
            <div key={k} style={{ position: 'absolute', left: x + bw / 2, top: base - bh - (R ? 70 : 76) - (k % 2) * 0, transform: `translateX(-50%) scale(${0.6 + 0.4 * p})`, opacity: Math.min(1, p * 1.5), background: red ? RED : C.lime, color: red ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: R ? '6px 16px' : '8px 20px', fontSize: R ? 26 : 26, fontWeight: 860, whiteSpace: 'nowrap' }}>{red ? '✕' : '✓'} {f.text}</div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------- device for "FIFO and FEFO"

// One shelf lane seen from the side: the customer's side is on the left
// ("aage"), the back of the shelf on the right ("peeche"). Each pack carries
// its date sticker; `states` reorder the packs front to back and `out` lifts
// packs above the shelf (taken out to check, or waiting to go back), easing
// between states. `flags` pin pills over the lane. With `pack`, a single pack
// in close-up shows its MFG and EXP lines and rings each on its cue.
export const DocFifo: React.FC<{ scene: Extract<Scene, { type: 'docfifo' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.035], clamp);
  const TONE = { old: { bg: '#F2E6C9', band: '#C9A24A' }, new: { bg: '#E3F0FB', band: '#3F6FB5' }, exp: { bg: '#F6D9D6', band: '#C2453B' } } as const;
  const title = scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 156, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime }}>{scene.title.toUpperCase()}</div> : null;
  const flagsEl = (top: number) => (
    <div style={{ position: 'absolute', left: 0, right: 0, top, display: 'flex', justifyContent: 'center', gap: 14, flexWrap: 'wrap', padding: '0 40px' }}>
      {(scene.flags ?? []).map((f, k) => {
        const ff = cue(f, Infinity);
        if (frame < ff) return null;
        const p = spring({ frame: frame - ff, fps, config: SPRING.pop });
        const bg = f.tone === 'red' ? RED : f.tone === 'amber' ? '#F2B84B' : C.lime;
        return <span key={k} style={{ background: bg, color: f.tone === 'red' ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: R ? '8px 20px' : '8px 24px', fontSize: R ? 28 : 28, fontWeight: 860, transform: `scale(${0.6 + 0.4 * p})`, opacity: Math.min(1, p * 1.5), whiteSpace: 'nowrap' }}>{f.text}</span>;
      })}
    </div>
  );

  if (scene.pack) {
    const pk = scene.pack;
    const mF = pk.mfgRing ? cue(pk.mfgRing, Infinity) : Infinity, eF = pk.expRing ? cue(pk.expRing, Infinity) : Infinity;
    const mp = frame >= mF ? interpolate(frame - mF, [0, 14], [0, 1], clamp) : 0, ep = frame >= eF ? interpolate(frame - eF, [0, 14], [0, 1], clamp) : 0;
    const PW = R ? 540 : 560, PH = R ? 740 : 640;
    const ring = (p: number, color: string, label: string, right: boolean) => p > 0 ? (
      <>
        <svg style={{ position: 'absolute', left: -24, top: -16, overflow: 'visible' }} width={PW - 40} height={92}><rect x={4} y={4} width={PW - 48} height={84} rx={42} fill="none" stroke={color} strokeWidth={6} strokeDasharray={1400} strokeDashoffset={1400 * (1 - p)} /></svg>
        <span style={{ position: 'absolute', ...(R ? { left: PW - 64, top: 12 } : { [right ? 'left' : 'right']: PW - 10, top: 8 }), whiteSpace: 'nowrap', background: color, color: color === C.lime ? C.ink : '#FFFFFF', border: `3px solid ${C.ink}`, borderRadius: 999, padding: R ? '4px 12px' : '6px 18px', fontSize: R ? 21 : 26, fontWeight: 860, opacity: p } as React.CSSProperties}>{label}</span>
      </>
    ) : null;
    return (
      <AbsoluteFill style={{ background: '#2B2925', overflow: 'hidden', fontFamily: FONT }}>
        <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 45%, #4A463F 0%, #1A1815 100%)' }} />
        {title}
        <div style={{ position: 'absolute', left: width / 2 - PW / 2 - (R ? 90 : 0), top: R ? 360 : 200, width: PW, height: PH, transform: `scale(${push})`, borderRadius: 26, background: 'linear-gradient(160deg, #F7F3EA, #E6DECD)', boxShadow: '0 50px 80px -40px rgba(0,0,0,0.9)', overflow: 'visible' }}>
          <div style={{ height: PH * 0.42, borderRadius: '26px 26px 0 0', background: 'linear-gradient(160deg, #3F6FB5, #2D4F82)', display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#FFFFFF', fontSize: R ? 54 : 48, fontWeight: 900, letterSpacing: '-0.02em' }}>{pk.name}</div>
          <div style={{ padding: R ? '40px 40px' : '34px 36px', display: 'flex', flexDirection: 'column', gap: R ? 40 : 34 }}>
            {[['MFG', pk.mfg, mp, '#8E9098', pk.mfgRing?.text ?? ''], ['EXP', pk.exp, ep, C.lime, pk.expRing?.text ?? '']].map(([k, v, p, col, lab], i) => (
              <div key={i} style={{ position: 'relative', display: 'flex', alignItems: 'baseline', gap: 18, fontVariantNumeric: 'tabular-nums' }}>
                <span style={{ fontSize: R ? 30 : 28, fontWeight: 860, letterSpacing: '0.14em', color: '#6A6C75', width: R ? 110 : 96 }}>{k as string}</span>
                <span style={{ fontSize: R ? 50 : 46, fontWeight: 880, color: C.ink, filter: i === 1 && pk.smudged ? 'blur(7px)' : 'none' }}>{v as string}</span>
                {ring(p as number, col as string, lab as string, i === 1)}
              </div>
            ))}
            {pk.pao ? (() => {
              const pf = cue(pk.pao, Infinity);
              const pp = frame >= pf ? spring({ frame: frame - pf, fps, config: SPRING.pop }) : 0;
              return (
                <div style={{ display: 'flex', alignItems: 'center', gap: 22 }}>
                  <svg width={R ? 110 : 100} height={R ? 110 : 100} viewBox="0 0 100 100" style={{ transform: `scale(${1 + 0.12 * pp})` }}>
                    <path d="M18 26 L34 8 L80 8 L64 26 Z" fill="none" stroke={C.ink} strokeWidth={5} strokeLinejoin="round" />
                    <rect x={18} y={34} width={64} height={56} rx={8} fill="none" stroke={C.ink} strokeWidth={5} />
                    <text x={50} y={72} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={900} fontSize={26} fill={C.ink}>{pk.pao.text}</text>
                    {pp > 0 ? <circle cx={50} cy={50} r={48} fill="none" stroke={C.lime} strokeWidth={6} strokeDasharray={310} strokeDashoffset={310 * (1 - Math.min(1, pp))} /> : null}
                  </svg>
                  {pp > 0 ? <span style={{ background: C.lime, color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: R ? '6px 16px' : '6px 18px', fontSize: R ? 24 : 24, fontWeight: 860, opacity: Math.min(1, pp * 1.5) }}>{pk.pao.label}</span> : null}
                </div>
              );
            })() : <div style={{ display: 'flex', gap: 6, marginTop: 6 }}>{Array.from({ length: 28 }, (_, k) => <div key={k} style={{ width: k % 3 ? 4 : 8, height: 60, background: C.ink }} />)}</div>}
          </div>
        </div>
        {flagsEl(R ? 1220 : 880)}
      </AbsoluteFill>
    );
  }

  const units = scene.units ?? [];
  const states = scene.states ?? [];
  const maxN = Math.max(...states.map((s) => s.order.length), 1);
  const gap = R ? 12 : 24;
  // long lanes shrink the packs so the whole lane fits the frame
  const uw = Math.min(R ? 118 : 190, Math.floor(((R ? 960 : 1720) - gap * (maxN - 1)) / maxN)), uh = R ? 190 : 270;
  const laneW = maxN * uw + (maxN - 1) * gap;
  const left = width / 2 - laneW / 2;
  const base = R ? 1000 : 790;
  // slot positions for a state: order → x, out → raised row above
  const place = (st: { order: string[]; out?: string[] } | undefined, id: string) => {
    if (!st) return null;
    const i = st.order.indexOf(id);
    if (i >= 0) return { x: left + i * (uw + gap), y: 0, o: 1 };
    const j = (st.out ?? []).indexOf(id);
    if (j >= 0) return { x: left + j * (uw + gap) + uw * 0.3, y: -(uh + (R ? 60 : 40)), o: 1 };
    return null;
  };
  const stF = states.map((s, i) => (i === 0 ? -1 : cue(s, Infinity)));
  let cur = 0;
  stF.forEach((f, i) => { if (frame >= f) cur = i; });
  const tr = cur > 0 ? interpolate(frame - stF[cur], [0, Math.round(fps * 0.7)], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) }) : 1;
  return (
    <AbsoluteFill style={{ background: '#2B2925', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 45%, #4A463F 0%, #1A1815 100%)' }} />
      {title}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 60%' }}>
        {/* the shelf: board, back panel, the customer's side marked */}
        <div style={{ position: 'absolute', left: left - 40, top: base - uh - 60, width: laneW + 80, height: uh + 60, background: 'rgba(255,255,255,0.05)', borderRight: '10px solid #6C6F78' }} />
        <div style={{ position: 'absolute', left: left - 60, top: base, width: laneW + 120, height: 24, background: 'linear-gradient(180deg, #B5B8BF, #8E9198)', borderRadius: 3 }} />
        <div style={{ position: 'absolute', left: left - 60, top: base + 40, display: 'flex', alignItems: 'center', gap: 10, fontSize: R ? 26 : 24, fontWeight: 820, color: C.lime }}><Icon name="eye" size={R ? 30 : 28} color={C.lime} /> AAGE · customer ki taraf</div>
        {scene.minMark && frame >= cue(scene.minMark, Infinity) ? (() => {
          const mx = left + scene.minMark.slot * (uw + gap) - gap / 2;
          const mp = interpolate(frame - cue(scene.minMark, Infinity), [0, 10], [0, 1], clamp);
          return (
            <>
              <div style={{ position: 'absolute', left: mx - 2, top: base - uh - 50, width: 4, height: (uh + 74) * mp, backgroundImage: `repeating-linear-gradient(180deg, ${C.lime} 0 12px, transparent 12px 22px)` }} />
              <span style={{ position: 'absolute', left: mx, top: base - uh - 90, transform: 'translateX(-50%)', background: C.lime, color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '6px 18px', fontSize: R ? 24 : 24, fontWeight: 860, whiteSpace: 'nowrap', opacity: mp }}>{scene.minMark.label}</span>
            </>
          );
        })() : null}
        <div style={{ position: 'absolute', right: width - (left + laneW + 60), top: base + 40, fontSize: R ? 26 : 24, fontWeight: 820, color: 'rgba(255,255,255,0.6)' }}>PEECHE</div>
        {units.map((u) => {
          const a = place(states[Math.max(0, cur - 1)], u.id) ?? place(states[cur], u.id);
          const b = place(states[cur], u.id);
          const prevVisible = cur > 0 ? place(states[cur - 1], u.id) : b;
          let x: number, y: number, o: number;
          if (b && prevVisible) { x = prevVisible.x + (b.x - prevVisible.x) * tr; y = prevVisible.y + (b.y - prevVisible.y) * tr; o = 1; }
          else if (b) { x = b.x + (1 - tr) * 220; y = b.y; o = tr; } // arrives from the back
          else if (prevVisible) { x = prevVisible.x; y = prevVisible.y - tr * 60; o = 1 - tr; } // leaves
          else return null;
          void a;
          const t = TONE[u.tone];
          return (
            <div key={u.id} style={{ position: 'absolute', left: x, top: base - uh + y, width: uw, height: uh, opacity: o, borderRadius: 14, background: t.bg, border: '3px solid rgba(0,0,0,0.25)', boxShadow: '0 16px 24px -14px rgba(0,0,0,0.8)', overflow: 'hidden', display: 'flex', flexDirection: 'column' }}>
              <div style={{ height: uh * 0.28, background: t.band }} />
              <div style={{ margin: R ? '10px 8px' : '14px 12px', background: '#FFFFFF', borderRadius: 6, padding: R ? '6px 4px' : '8px 6px', textAlign: 'center' }}>
                <div style={{ fontSize: R ? 22 : 30, fontWeight: 900, color: C.ink, lineHeight: 1.05 }}>{u.top}</div>
                {u.sub ? <div style={{ fontSize: R ? 15 : 20, fontWeight: 760, color: '#5A5C66', marginTop: 4 }}>{u.sub}</div> : null}
              </div>
            </div>
          );
        })}
      </div>
      {flagsEl(R ? 400 : 196)}
    </AbsoluteFill>
  );
};

// ---------- device for "Shelf facing"

// A shelf bay seen front-on, as the customer sees it. Packs pushed to the
// back sit smaller and darker until `pull` brings each one to the shelf edge
// (top shelf first, left to right); `turned` packs show their plain side until
// `turn`; on `goback` a stray item flies into the GO-BACK basket and damaged
// packs into the DAMAGE tray, and the row closes up; `tags` straighten crooked
// price tags under the right product; `count` numbers one product's facings;
// `sweep` traces the working order row by row; `cover` slides a wrong product
// into an empty slot until its `strike`.
type FaceKind = 'bottle' | 'box' | 'jar';
const FacePack: React.FC<{ kind: FaceKind; color: string; name: string; w: number; h: number; side?: boolean; damaged?: boolean; R: boolean }> = ({ kind, color, name, w, h, side, damaged, R }) => {
  const bodyW = kind === 'bottle' ? w * 0.66 : kind === 'jar' ? w * 0.86 : w;
  const capH = kind === 'bottle' ? h * 0.16 : kind === 'jar' ? h * 0.13 : 0;
  const bodyH = h - capH;
  const fs = Math.max(R ? 13 : 14, Math.round(bodyW * 0.17));
  return (
    <div style={{ position: 'relative', width: w, height: h }}>
      {capH ? <div style={{ position: 'absolute', left: (w - (kind === 'bottle' ? w * 0.32 : w * 0.92)) / 2, top: 0, width: kind === 'bottle' ? w * 0.32 : w * 0.92, height: capH + 4, borderRadius: '8px 8px 2px 2px', background: '#464852' }} /> : null}
      <div style={{ position: 'absolute', left: (w - bodyW) / 2, top: capH, width: bodyW, height: bodyH, borderRadius: kind === 'box' ? 6 : 14, background: side ? `linear-gradient(90deg, ${color}, rgba(0,0,0,0.25)), ${color}` : color, backgroundBlendMode: 'multiply', border: '3px solid rgba(0,0,0,0.22)', overflow: 'hidden', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        {side ? (
          <div style={{ display: 'flex', gap: 3, height: bodyH * 0.26, alignItems: 'stretch', opacity: 0.55 }}>{[3, 1, 2, 1, 3, 1, 2].map((t, k) => <div key={k} style={{ width: t, background: '#15171C' }} />)}</div>
        ) : (
          <div style={{ width: '100%', background: '#FFFDF5', padding: '5px 3px', textAlign: 'center', fontSize: fs, lineHeight: 1.05, fontWeight: 840, color: C.ink }}>{name}</div>
        )}
        {damaged ? (
          <svg style={{ position: 'absolute', inset: 0 }} width={bodyW} height={bodyH}><path d={`M${bodyW * 0.15} ${bodyH * 0.12} L${bodyW * 0.45} ${bodyH * 0.38} L${bodyW * 0.3} ${bodyH * 0.55} L${bodyW * 0.7} ${bodyH * 0.88}`} stroke={RED} strokeWidth={5} fill="none" strokeLinejoin="round" /></svg>
        ) : null}
      </div>
    </div>
  );
};

export const DocFace: React.FC<{ scene: Extract<Scene, { type: 'docface' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.03], clamp);
  const nr = scene.rows.length;
  const area = R ? { l: 40, r: 1040 } : { l: 110, r: 1500 };
  const areaW = area.r - area.l;
  const ug = R ? 5 : 8, sg = R ? 16 : 26;
  const pullF = cue(scene.pull, Infinity), turnF = cue(scene.turn, Infinity), goF = cue(scene.goback, Infinity), tagF = cue(scene.tags, Infinity);
  const FLY = 18;
  const dmgF = scene.damage ? cue(scene.damage, Infinity) : goF + 8;
  const bins = scene.goback || scene.bins || scene.damage;
  const binF = scene.bins ? cue(scene.bins, Infinity) : Math.min(goF, dmgF) - 15;
  const binPos = R ? [{ x: 300, y: 1500, label: 'GO-BACK' }, { x: 780, y: 1500, label: 'DAMAGE' }] : [{ x: 1700, y: 680, label: 'GO-BACK' }, { x: 1700, y: 850, label: 'DAMAGE' }];
  // slot layout per row; removed slots (stray, damaged) collapse once they have flown
  const maxSlots = Math.max(...scene.rows.map((r) => r.skus.reduce((a, s) => a + s.qty, 0) + (r.stray ? 1 : 0)));
  const maxSkus = Math.max(...scene.rows.map((r) => r.skus.length + (r.stray ? 1 : 0)));
  const uw = Math.min(R ? 124 : 140, Math.floor((areaW - (maxSkus - 1) * sg - (maxSlots - maxSkus) * ug) / maxSlots));
  const UH = R ? 170 : 150;
  const hOf = (k: FaceKind = 'box') => Math.min(UH, Math.round(uw * (k === 'bottle' ? 1.35 : k === 'jar' ? 1.05 : 1.0)));
  const pitch = R ? 290 : 210;
  const mid = R ? 870 : 540;
  const baseOf = (r: number) => Math.round(mid + (r - (nr - 1) / 2) * pitch + UH / 2 - 10);
  const goneF = goF + FLY;
  const collapse = interpolate(frame - goneF, [0, 12], [1, 0], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const collapseD = interpolate(frame - dmgF - FLY, [0, 12], [1, 0], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  type Slot = { kind: 'unit' | 'stray'; sku: number; i: number; w: number; x: number; gapAfter: number };
  const layout = scene.rows.map((row) => {
    const slots: Slot[] = [];
    row.skus.forEach((s, j) => {
      for (let i = 0; i < s.qty; i++) {
        const removed = s.damaged === i;
        slots.push({ kind: 'unit', sku: j, i, w: removed ? uw * collapseD : uw, x: 0, gapAfter: i < s.qty - 1 ? ug : sg });
      }
      if (row.stray && row.stray.after === j) slots.push({ kind: 'stray', sku: j, i: 0, w: uw * collapse, x: 0, gapAfter: sg * Math.max(collapse, 0) });
    });
    const tot = slots.reduce((a, s, k) => a + s.w + (k < slots.length - 1 ? s.gapAfter : 0), 0);
    let x = area.l + (areaW - tot) / 2;
    slots.forEach((s) => { s.x = x; x += s.w + s.gapAfter; });
    return slots;
  });
  const order = (r: number, k: number) => r * 12 + k * 2;
  const pillStyle = (tone: 'red' | 'lime' | 'amber', p: number): React.CSSProperties => ({ background: tone === 'red' ? RED : tone === 'amber' ? '#F2B84B' : C.lime, color: tone === 'red' ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: R ? 999 : 22, padding: R ? '8px 20px' : '8px 20px', fontSize: R ? 26 : 26, fontWeight: 860, transform: `scale(${0.6 + 0.4 * p})`, transformOrigin: R ? '50% 50%' : '100% 50%', opacity: Math.min(1, p * 1.5), maxWidth: R ? 900 : 330, textAlign: R ? 'center' : 'right', lineHeight: 1.2 });
  const flagItems: { text: string; tone: 'red' | 'lime' | 'amber'; f: number }[] = [];
  scene.rows.forEach((row) => row.skus.forEach((s) => { if (s.count) flagItems.push({ text: s.count.text, tone: 'lime', f: cue(s.count, Infinity) }); }));
  (scene.flags ?? []).forEach((f) => flagItems.push({ text: f.text, tone: f.tone, f: cue(f, Infinity) }));
  flagItems.sort((a, b) => a.f - b.f);
  const countSkus = scene.rows.flatMap((row, r) => row.skus.map((s, j) => (s.count ? { r, j, f: cue(s.count, Infinity) } : null)).filter(Boolean)) as { r: number; j: number; f: number }[];
  const focusOf = (r: number, j: number) => {
    const c = countSkus.find((c) => frame >= c.f && frame < c.f + 4 * fps);
    if (!c) return 1;
    const k = interpolate(frame - c.f, [0, 8], [0, 1], clamp) * interpolate(frame - c.f, [4 * fps - 10, 4 * fps], [1, 0], clamp);
    return c.r === r && c.j === j ? 1 : 1 - 0.65 * k;
  };
  const sweep = scene.sweep;
  const swF = sweep ? cue(sweep, Infinity) : Infinity;
  const swDur = Math.round((sweep?.dur ?? 3) * fps);
  return (
    <AbsoluteFill style={{ background: '#2B2925', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 45% 50%, #4A463F 0%, #1A1815 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: R ? 0 : area.l, right: R ? 0 : width - area.r, top: R ? 250 : 160, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '45% 55%' }}>
        {/* bay uprights */}
        <div style={{ position: 'absolute', left: area.l - 34, top: baseOf(0) - UH - 40, width: 16, height: baseOf(nr - 1) - baseOf(0) + UH + 110, background: '#80838B' }} />
        <div style={{ position: 'absolute', left: area.r + 18, top: baseOf(0) - UH - 40, width: 16, height: baseOf(nr - 1) - baseOf(0) + UH + 110, background: '#80838B' }} />
        {scene.rows.map((row, r) => {
          const base = baseOf(r);
          const slots = layout[r];
          return (
            <React.Fragment key={r}>
              <div style={{ position: 'absolute', left: area.l - 18, top: base - UH - 8, width: areaW + 36, height: UH + 8, background: 'linear-gradient(180deg, #1C1A17, #35312B)', borderRadius: 4 }} />
              {slots.map((sl, k) => {
                const s = row.skus[sl.sku];
                const fo = focusOf(r, sl.sku);
                if (sl.kind === 'stray') {
                  const st = row.stray!;
                  const h = hOf(st.kind);
                  const fp = frame >= goF ? interpolate(frame - goF, [0, FLY], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) }) : 0;
                  const b = binPos[0];
                  const x = sl.x + (b.x - uw / 2 - sl.x) * fp, y = base - h + (b.y + 10 - h - (base - h)) * fp - Math.sin(fp * Math.PI) * 120;
                  return (
                    <div key={k} style={{ position: 'absolute', left: x, top: y, transform: `rotate(${6 - 6 * fp}deg) scale(${1 - 0.45 * fp})`, transformOrigin: '50% 100%', zIndex: fp > 0 ? 5 : 1 }}>
                      <FacePack kind={st.kind ?? 'box'} color={st.color} name={st.name} w={uw} h={h} R={R} />
                    </div>
                  );
                }
                const h = hOf(s.kind);
                const empty = (s.empty ?? []).includes(sl.i);
                if (empty) {
                  const cv = s.cover;
                  if (!cv) return null;
                  const cF = cue(cv, Infinity), sF = cv.strike ? cue(cv.strike, Infinity) : Infinity;
                  if (frame < cF) return null;
                  const inP = interpolate(frame - cF - k * 2, [0, 12], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
                  const outP = interpolate(frame - sF - 24, [0, 12], [0, 1], clamp);
                  const xp = frame >= sF ? interpolate(frame - sF, [0, 10], [0, 1], clamp) : 0;
                  return (
                    <div key={k} style={{ position: 'absolute', left: sl.x, top: base - h - 60 * (1 - inP) - 80 * outP, opacity: inP * (1 - outP) }}>
                      <FacePack kind={s.kind ?? 'box'} color={cv.color} name={cv.name} w={uw} h={h} R={R} />
                      {xp > 0 ? <svg style={{ position: 'absolute', left: -8, top: -8 }} width={uw + 16} height={h + 16}><path d={`M8 8 L${uw + 8} ${h + 8} M${uw + 8} 8 L8 ${h + 8}`} stroke={RED} strokeWidth={8} strokeLinecap="round" strokeDasharray={600} strokeDashoffset={600 * (1 - xp)} /></svg> : null}
                    </div>
                  );
                }
                const isBack = (s.back ?? []).includes(sl.i);
                const pp = isBack ? interpolate(frame - pullF - order(r, k), [0, 12], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) }) : 1;
                const isTurned = (s.turned ?? []).includes(sl.i);
                const tp = isTurned ? interpolate(frame - turnF - order(r, k), [0, 10], [0, 1], clamp) : 1;
                const side = isTurned && tp < 0.5;
                const sx = isTurned ? Math.max(0.08, Math.abs(Math.cos(tp * Math.PI))) : 1;
                const dmg = s.damaged === sl.i;
                const fp = dmg && frame >= dmgF ? interpolate(frame - dmgF, [0, FLY], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) }) : 0;
                const b = binPos[1];
                const sc = (0.78 + 0.22 * pp) * (1 - 0.45 * fp);
                const x = sl.x + (b.x - uw / 2 - sl.x) * fp, y = base - h - (1 - pp) * 22 + (b.y + 10 - h - (base - h - (1 - pp) * 22)) * fp - Math.sin(fp * Math.PI) * 120;
                const cnt = s.count ? cue(s.count, Infinity) : Infinity;
                const ci = frame >= cnt ? spring({ frame: frame - cnt - sl.i * 8, fps, config: SPRING.pop }) : 0;
                return (
                  <div key={k} style={{ position: 'absolute', left: x, top: y, transform: `scale(${sc}) scaleX(${sx})`, transformOrigin: '50% 100%', filter: `brightness(${0.45 + 0.55 * pp})`, opacity: fo, zIndex: fp > 0 ? 5 : 1 }}>
                    <FacePack kind={s.kind ?? 'box'} color={s.color} name={s.name} w={uw} h={h} side={side} damaged={dmg} R={R} />
                    {ci > 0 ? <div style={{ position: 'absolute', left: uw / 2 - 24, top: -30, width: 48, height: 48, borderRadius: 24, background: C.lime, border: `3px solid ${C.ink}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 26, fontWeight: 900, color: C.ink, transform: `scale(${ci})` }}>{sl.i + 1}</div> : null}
                  </div>
                );
              })}
              {/* the shelf edge */}
              <div style={{ position: 'absolute', left: area.l - 30, top: base, width: areaW + 60, height: 18, background: 'linear-gradient(180deg, #C9CCD2, #8E9198)', borderRadius: 3 }} />
              {row.skus.map((s, j) => {
                if (!s.price) return null;
                const mine = slots.filter((sl) => sl.kind === 'unit' && sl.sku === j);
                const x0 = mine[0].x, x1 = mine[mine.length - 1].x + uw;
                const tw = Math.min(x1 - x0, R ? 120 : 150);
                const fix = s.crooked ? interpolate(frame - tagF - j * 4, [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) }) : 1;
                const off = s.crooked ? (1 - fix) * Math.min((x1 - x0) * 0.35, uw * 0.9) : 0;
                const ring = s.crooked && frame >= tagF ? interpolate(frame - tagF - j * 4, [8, 16, 40, 50], [0, 1, 1, 0], clamp) : 0;
                return (
                  <div key={j} style={{ position: 'absolute', left: (x0 + x1) / 2 - tw / 2 + off, top: base + 22, width: tw, transform: `rotate(${(1 - fix) * -10}deg)`, background: '#FFFFFF', borderRadius: 5, borderLeft: `10px solid ${C.lime}`, padding: '4px 6px', fontSize: R ? 20 : 22, fontWeight: 860, color: C.ink, textAlign: 'center', opacity: focusOf(r, j), zIndex: 4, boxShadow: ring > 0 ? `0 0 0 ${5 * ring}px ${C.lime}` : '0 8px 14px -8px rgba(0,0,0,0.7)', whiteSpace: 'nowrap' }}>{s.price}</div>
                );
              })}
            </React.Fragment>
          );
        })}
        {/* working order: row by row, left to right */}
        {frame >= swF ? scene.rows.map((_, r) => {
          const seg = swDur / nr;
          const p = interpolate(frame - swF - r * seg, [0, seg * 0.85], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
          const fade = interpolate(frame - swF - swDur, [fps * 1.2, fps * 1.8], [1, 0], clamp);
          if (p <= 0) return null;
          const y = baseOf(r) - UH * 0.5;
          const x0 = area.l + 10, x1 = area.r - 10;
          return (
            <React.Fragment key={`sw${r}`}>
              <div style={{ position: 'absolute', left: area.l - 92, top: y - 26, width: 52, height: 52, borderRadius: 26, background: C.lime, border: `3px solid ${C.ink}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 28, fontWeight: 900, color: C.ink, opacity: fade, zIndex: 6 }}>{r + 1}</div>
              <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible', opacity: fade, zIndex: 6 }} width={1} height={1}>
                <line x1={x0} y1={y} x2={x0 + (x1 - x0) * p} y2={y} stroke={C.lime} strokeWidth={8} strokeLinecap="round" />
                <path d={`M${x0 + (x1 - x0) * p - 22} ${y - 18} L${x0 + (x1 - x0) * p + 4} ${y} L${x0 + (x1 - x0) * p - 22} ${y + 18}`} stroke={C.lime} strokeWidth={8} fill="none" strokeLinecap="round" strokeLinejoin="round" />
              </svg>
            </React.Fragment>
          );
        }) : null}
        {/* go-back basket and damage tray */}
        {bins && frame >= binF ? binPos.map((b, k) => {
          const p = spring({ frame: frame - binF - k * 4, fps, config: SPRING.pop });
          return (
            <div key={k} style={{ position: 'absolute', left: b.x - (R ? 140 : 120), top: b.y - 40, width: R ? 280 : 240, transform: `scale(${0.7 + 0.3 * p})`, opacity: Math.min(1, p * 1.5), zIndex: 7, pointerEvents: 'none' }}>
              <div style={{ height: 96, borderRadius: '6px 6px 18px 18px', background: k === 0 ? 'rgba(197,248,42,0.92)' : 'rgba(224,90,80,0.92)', border: `4px solid ${C.ink}`, backgroundImage: 'repeating-linear-gradient(90deg, transparent 0 26px, rgba(21,23,28,0.25) 26px 30px)', display: 'flex', alignItems: 'flex-end', justifyContent: 'center', paddingBottom: 10 }}>
                <span style={{ background: C.ink, color: k === 0 ? C.lime : '#FFFFFF', borderRadius: 6, padding: '4px 12px', fontSize: R ? 24 : 22, fontWeight: 880, letterSpacing: '0.12em' }}>{b.label}</span>
              </div>
            </div>
          );
        }) : null}
      </div>
      {/* pills: facings count and flags */}
      <div style={{ position: 'absolute', ...(R ? { left: 40, right: 40, top: 310, alignItems: 'center' } : { right: 60, width: 360, top: 200, alignItems: 'flex-end' }), display: 'flex', flexDirection: 'column', gap: 12 }}>
        {flagItems.filter((f) => frame >= f.f).slice(R ? -2 : -5).map((f, k) => {
          const p = spring({ frame: frame - f.f, fps, config: SPRING.pop });
          return <span key={k} style={pillStyle(f.tone, p)}>{f.text}</span>;
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------- device for "Correct price tags and MRP"

// MRP and the shelf tag in close-up. `pack`: the back label of a pack with its
// MRP line ("incl. of all taxes") ringed on cue, a price bar from ₹0 past the
// MRP (allowed zone below, never zone above, a pin for the selling price) and a
// store sticker that wrongly covers the MRP, is struck, then moves aside so
// the MRP shows again. `tag`: a shelf price tag whose rows ring one by one.
export const DocMrp: React.FC<{ scene: Extract<Scene, { type: 'docmrp' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.035], clamp);
  const pop = (f: number) => (frame >= f ? spring({ frame: frame - f, fps, config: SPRING.pop }) : 0);
  const draw = (f: number) => interpolate(frame - f, [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const pill = (text: string, tone: 'red' | 'lime' | 'amber', p: number, extra?: React.CSSProperties) => (
    <span style={{ background: tone === 'red' ? RED : tone === 'amber' ? '#F2B84B' : C.lime, color: tone === 'red' ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: 22, padding: '8px 20px', fontSize: R ? 26 : 26, fontWeight: 860, opacity: Math.min(1, p * 1.5), transform: `scale(${0.6 + 0.4 * Math.min(p, 1)})`, lineHeight: 1.2, display: 'inline-block', ...extra }}>{text}</span>
  );
  // a hand-drawn oval hugging the text, revealed left to right
  const ringed = (node: React.ReactNode, p: number, color: string) => (
    <span style={{ position: 'relative', display: 'inline-block' }}>
      {node}
      {p > 0 ? <span style={{ position: 'absolute', inset: '-10px -18px', border: `6px solid ${color}`, borderRadius: '50%', clipPath: `inset(0 ${100 - p * 100}% 0 0)`, pointerEvents: 'none' }} /> : null}
    </span>
  );
  const title = scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 160, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime }}>{scene.title.toUpperCase()}</div> : null;
  // pills collected in cue order: flags plus (on reels) the tag-row ring labels
  const stack: { text: string; tone: 'red' | 'lime' | 'amber'; f: number }[] = (scene.flags ?? []).map((f) => ({ text: f.text, tone: f.tone, f: cue(f, Infinity) }));
  if (R && scene.tag) scene.tag.rows.forEach((r) => { if (r.ring) stack.push({ text: r.ring.text, tone: 'lime', f: cue(r.ring, Infinity) }); });
  if (R && scene.pack) [scene.pack.mrpRing, scene.pack.taxRing].forEach((r) => { if (r) stack.push({ text: r.text, tone: 'lime', f: cue(r, Infinity) }); });
  stack.sort((a, b) => a.f - b.f);
  const stackEl = (
    <div style={{ position: 'absolute', ...(R ? { left: 40, right: 40, top: scene.view === 'pack' ? 1220 : 1150, alignItems: 'center' } : { right: 60, width: 360, top: 200, alignItems: 'flex-end' }), display: 'flex', flexDirection: 'column', gap: 12, textAlign: R ? 'center' : 'right' }}>
      {stack.filter((f) => frame >= f.f).slice(R ? -3 : -5).map((f, k) => <React.Fragment key={k}>{pill(f.text, f.tone, pop(f.f))}</React.Fragment>)}
    </div>
  );
  const bg = (
    <>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 45% 50%, #4A463F 0%, #1A1815 100%)' }} />
      {title}
    </>
  );

  if (scene.view === 'tag' && scene.tag) {
    const tg = scene.tag;
    const TW = R ? 900 : 860;
    const left = R ? (width - TW) / 2 : 260;
    const top = R ? 420 : 250;
    return (
      <AbsoluteFill style={{ background: '#2B2925', overflow: 'hidden', fontFamily: FONT }}>
        {bg}
        <div style={{ position: 'absolute', left, top, width: TW, transform: `scale(${push})`, transformOrigin: '50% 40%' }}>
          <div style={{ background: '#FFFFFF', borderRadius: 14, borderLeft: `28px solid ${C.lime}`, boxShadow: '0 40px 70px -36px rgba(0,0,0,0.9)', padding: R ? '30px 40px 30px' : '28px 40px 28px', display: 'flex', flexDirection: 'column', gap: R ? 18 : 14 }}>
            {tg.rows.map((r, i) => {
              const f = r.ring ? cue(r.ring, Infinity) : Infinity;
              const p = draw(f);
              const fs = r.size === 'xl' ? (R ? 130 : 120) : r.size === 'm' ? (R ? 44 : 40) : (R ? 32 : 30);
              return (
                <div key={i} style={{ position: 'relative', alignSelf: 'flex-start' }}>
                  <div style={{ position: 'relative', fontSize: fs, fontWeight: r.size === 'xl' ? 900 : r.size === 'm' ? 820 : 720, color: r.size === 's' ? C.inkSoft : C.ink, letterSpacing: r.size === 'xl' ? '-0.04em' : 0, lineHeight: 1.05, whiteSpace: 'nowrap' }}>
                    {ringed(r.text, p, C.lime)}
                  </div>
                  {!R && r.ring && frame >= f ? <div style={{ position: 'absolute', left: TW - 40 + 30, top: '50%', transform: 'translateY(-50%)', whiteSpace: 'nowrap' }}>{pill(r.ring.text, 'lime', pop(f))}</div> : null}
                </div>
              );
            })}
            {tg.offer ? <div style={{ alignSelf: 'stretch', background: '#F2B84B', borderRadius: 8, padding: '8px 16px', fontSize: R ? 30 : 28, fontWeight: 860, color: C.ink }}>{tg.offer}</div> : null}
            <div style={{ display: 'flex', gap: 4, height: 34, marginTop: 4 }}>{Array.from({ length: 34 }, (_, k) => <div key={k} style={{ width: k % 3 ? 3 : 7, background: C.ink }} />)}</div>
          </div>
        </div>
        {stackEl}
      </AbsoluteFill>
    );
  }

  const pk = scene.pack!;
  const LW = R ? 520 : 580, LH = R ? 700 : 660;
  const lx = R ? 40 : 230, ly = R ? 380 : 220;
  const mF = pk.mrpRing ? cue(pk.mrpRing, Infinity) : Infinity, tF = pk.taxRing ? cue(pk.taxRing, Infinity) : Infinity;
  const st = pk.sticker;
  const sF = st ? cue(st, Infinity) : Infinity, sxF = st?.strike ? cue(st.strike, Infinity) : Infinity, smF = st?.move ? cue(st.move, Infinity) : Infinity;
  const sIn = interpolate(frame - sF, [0, 12], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const sMove = interpolate(frame - smF, [0, 18], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const lineRow = (text: string, fs: number, weight: number, ringF: number, ringText?: string, rowKey?: string) => {
    const p = draw(ringF);
    return (
      <div key={rowKey} style={{ position: 'relative', alignSelf: 'flex-start', fontSize: fs, fontWeight: weight, color: C.ink, whiteSpace: 'nowrap', lineHeight: 1.15 }}>
        {ringed(text, p, C.lime)}
        {!R && ringText && frame >= ringF ? <div style={{ position: 'absolute', left: '100%', marginLeft: 40, top: '50%', transform: 'translateY(-50%)', zIndex: 3, whiteSpace: 'nowrap' }}>{pill(ringText, 'lime', pop(ringF), { fontSize: R ? 22 : 24, padding: '6px 14px' })}</div> : null}
      </div>
    );
  };
  const sc = pk.scale;
  const barTop = R ? 420 : 240, barBot = R ? 1060 : 860, bx = R ? 600 : 1180;
  const yOf = (v: number) => (sc ? barBot - (v / sc.max) * (barBot - barTop) : 0);
  return (
    <AbsoluteFill style={{ background: '#2B2925', overflow: 'hidden', fontFamily: FONT }}>
      {bg}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '40% 55%' }}>
        {/* back label of the pack */}
        <div style={{ position: 'absolute', left: lx, top: ly, width: LW, height: LH, borderRadius: 26, background: 'linear-gradient(160deg, #F7F3EA, #E6DECD)', boxShadow: '0 50px 80px -40px rgba(0,0,0,0.9)' }}>
          <div style={{ height: R ? 150 : 140, borderRadius: '26px 26px 0 0', background: 'linear-gradient(160deg, #6B8F71, #4B6B52)', display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#FFFFFF', fontSize: R ? 44 : 42, fontWeight: 900, letterSpacing: '-0.02em', textAlign: 'center', padding: '0 20px' }}>{pk.name}</div>
          <div style={{ padding: R ? '28px 34px' : '26px 36px', display: 'flex', flexDirection: 'column', gap: R ? 14 : 12 }}>
            <div style={{ fontSize: R ? 28 : 26, fontWeight: 720, color: C.inkSoft }}>Net quantity: {pk.qty}</div>
            <div style={{ position: 'relative' }}>
              {lineRow(`MRP ${pk.mrp}`, R ? 58 : 56, 900, mF, pk.mrpRing?.text, 'mrp')}
              {st && frame >= sF ? (
                <div style={{ position: 'absolute', left: (R ? -6 : -8) + sMove * (R ? 170 : LW + 40), top: -8 + sMove * (R ? 540 : 140) - (1 - sIn) * 80, opacity: sIn, transform: `rotate(${-4 + sMove * 8}deg)`, background: '#FFE14D', border: `3px solid ${C.ink}`, borderRadius: 10, padding: R ? '10px 18px' : '10px 18px', fontSize: R ? 40 : 40, fontWeight: 900, color: C.ink, whiteSpace: 'nowrap', boxShadow: '0 12px 20px -10px rgba(0,0,0,0.6)', zIndex: 4 }}>
                  {st.text}
                  {frame >= sxF && sMove < 1 ? <svg style={{ position: 'absolute', left: -10, top: -10, overflow: 'visible' }} width={1} height={1}><path d={`M0 0 L${R ? 300 : 300} 80 M${R ? 300 : 300} 0 L0 80`} stroke={RED} strokeWidth={9} strokeLinecap="round" pathLength={100} strokeDasharray="100 100" strokeDashoffset={100 * (1 - draw(sxF))} /></svg> : null}
                  {sMove >= 1 ? <span style={{ position: 'absolute', right: -24, top: -24, width: 46, height: 46, borderRadius: 23, background: C.lime, border: `3px solid ${C.ink}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 28 }}>✓</span> : null}
                </div>
              ) : null}
            </div>
            {lineRow('(Incl. of all taxes)', R ? 30 : 30, 760, tF, pk.taxRing?.text, 'tax')}
            <div style={{ height: R ? 30 : 34 }} />
            <div style={{ fontSize: R ? 24 : 22, fontWeight: 620, color: C.inkSoft, lineHeight: 1.5 }}>Mfd. by: ________________<br />Best before: 24 months</div>
            <div style={{ display: 'flex', gap: 5, height: 60, marginTop: 6 }}>{Array.from({ length: 30 }, (_, k) => <div key={k} style={{ width: k % 3 ? 4 : 8, background: C.ink }} />)}</div>
          </div>
        </div>
        {/* price bar: allowed below the MRP, never above it */}
        {sc ? (() => {
          const lF = sc.low ? cue(sc.low, Infinity) : Infinity, hF = sc.high ? cue(sc.high, Infinity) : Infinity, pF = sc.pin ? cue(sc.pin, Infinity) : Infinity;
          const lp = draw(lF), hp = draw(hF), pp = pop(pF);
          const my = yOf(sc.mrp);
          const labW = R ? 360 : 380;
          return (
            <>
              <div style={{ position: 'absolute', left: bx, top: barTop, width: 56, height: barBot - barTop, borderRadius: 28, background: '#3B3833', border: '3px solid #5A564E', overflow: 'hidden' }}>
                <div style={{ position: 'absolute', left: 0, right: 0, top: my - barTop, bottom: 0, background: '#4CAF6A', opacity: lp }} />
                <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: my - barTop, background: RED, opacity: hp, backgroundImage: 'repeating-linear-gradient(45deg, transparent 0 12px, rgba(0,0,0,0.18) 12px 22px)' }} />
              </div>
              <div style={{ position: 'absolute', left: bx - 24, top: my - 3, width: 104, height: 6, background: '#FFFFFF' }} />
              <div style={{ position: 'absolute', left: bx + 80, top: my - 22, fontSize: R ? 28 : 32, fontWeight: 900, color: '#FFFFFF', whiteSpace: 'nowrap' }}>MRP {pk.mrp}</div>
              <div style={{ position: 'absolute', left: bx + 80, top: barBot - 30, fontSize: R ? 24 : 26, fontWeight: 760, color: '#B9B4A7' }}>₹0</div>
              {sc.high && frame >= hF ? <div style={{ position: 'absolute', left: bx + 80, top: (barTop + my) / 2 - 30, width: labW }}>{pill(sc.high.text, 'red', pop(hF), R ? { fontSize: 22, padding: '6px 14px' } : undefined)}</div> : null}
              {sc.low && frame >= lF ? <div style={{ position: 'absolute', left: bx + 80, top: my + (barBot - my) * 0.62 - 26, width: labW }}>{pill(sc.low.text, 'lime', pop(lF), R ? { fontSize: 22, padding: '6px 14px' } : undefined)}</div> : null}
              {sc.pin && frame >= pF ? (
                <div style={{ position: 'absolute', left: bx - 10, top: yOf(sc.pin.value) - 22, display: 'flex', alignItems: 'center', gap: 12, transform: `scale(${0.6 + 0.4 * Math.min(pp, 1)})`, transformOrigin: '0 50%', opacity: Math.min(1, pp * 1.5) }}>
                  <div style={{ width: 76, height: 44, borderRadius: 22, background: '#FFFFFF', border: `4px solid ${C.ink}` }} />
                  <span style={{ background: '#FFFFFF', color: C.ink, borderRadius: 10, padding: '4px 12px', fontSize: R ? 24 : 26, fontWeight: 860, whiteSpace: 'nowrap' }}>{sc.pin.text}</span>
                </div>
              ) : null}
            </>
          );
        })() : null}
      </div>
      {stackEl}
    </AbsoluteFill>
  );
};

// ---------- device for "Cycle counts"

// A cycle-count sheet on a clipboard. Each row's location `parts` pop in as
// chips and add up into the count cell; with `blind` the system column stays
// masked until `reveal`; `variance` shows count minus system as a pill; a
// second person's `recount` fills its cell. Beside it a `reasons` card lists
// what to check, one `found` turns lime, and `approve` stamps the sheet.
export const DocCount: React.FC<{ scene: Extract<Scene, { type: 'doccount' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.03], clamp);
  const pop = (f: number) => (frame >= f ? spring({ frame: frame - f, fps, config: SPRING.pop }) : 0);
  const pill = (text: string, tone: 'red' | 'lime' | 'amber', p: number, extra?: React.CSSProperties) => (
    <span style={{ background: tone === 'red' ? RED : tone === 'amber' ? '#F2B84B' : C.lime, color: tone === 'red' ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: 22, padding: '6px 16px', fontSize: R ? 24 : 24, fontWeight: 860, opacity: Math.min(1, p * 1.5), transform: `scale(${0.6 + 0.4 * Math.min(p, 1)})`, display: 'inline-block', whiteSpace: 'nowrap', ...extra }}>{text}</span>
  );
  const revF = scene.reveal ? cue(scene.reveal, Infinity) : -1;
  const varF = scene.variance ? cue(scene.variance, Infinity) : Infinity;
  const mask = scene.blind ? 1 - interpolate(frame - revF, [0, 14], [0, 1], clamp) : 0;
  const SW = R ? 1000 : 1060;
  const sx = R ? 40 : 110, sy = R ? 360 : 190;
  const cols = R ? [330, 150, 150, 170, 170] : [390, 150, 150, 170, 170];
  const colX = cols.map((_, i) => cols.slice(0, i).reduce((a, b) => a + b, 0));
  const fs = R ? 30 : 30;
  const cell = (i: number, node: React.ReactNode, extra?: React.CSSProperties) => (
    <div style={{ position: 'absolute', left: colX[i], width: cols[i], top: 0, height: '100%', display: 'flex', alignItems: 'center', justifyContent: i === 0 ? 'flex-start' : 'center', paddingLeft: i === 0 ? 24 : 0, ...extra }}>{node}</div>
  );
  const head = ['Item', 'Count', 'System', 'Variance', 'Recount'];
  const flags = (scene.flags ?? []).map((f) => ({ ...f, f: cue(f, Infinity) })).filter((f) => frame >= f.f);
  const rs = scene.reasons;
  const ap = scene.approve;
  const apF = ap ? cue(ap, Infinity) : Infinity;
  const apP = pop(apF);
  return (
    <AbsoluteFill style={{ background: '#2B2925', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 40% 50%, #4A463F 0%, #1A1815 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 156, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', left: sx, top: sy, width: SW, transform: `scale(${push})`, transformOrigin: '50% 30%' }}>
        {/* clipboard and sheet */}
        <div style={{ position: 'absolute', left: SW / 2 - 110, top: -26, width: 220, height: 52, borderRadius: 12, background: '#80838B', border: '4px solid #5D6068', zIndex: 2 }} />
        <div style={{ background: '#FFFDF5', borderRadius: 16, boxShadow: '0 50px 80px -40px rgba(0,0,0,0.9)', padding: R ? '44px 0 28px' : '44px 0 26px', position: 'relative' }}>
          <div style={{ padding: '0 24px 14px', display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', borderBottom: `3px solid ${C.ink}` }}>
            <span style={{ fontSize: R ? 32 : 30, fontWeight: 900, letterSpacing: '0.06em', color: C.ink }}>{scene.head}</span>
            {scene.sub ? <span style={{ fontSize: R ? 22 : 22, fontWeight: 700, color: C.inkSoft }}>{scene.sub}</span> : null}
          </div>
          <div style={{ position: 'relative', height: 54, borderBottom: '2px solid #D9D4C6' }}>
            {head.map((h, i) => cell(i, <span style={{ fontSize: R ? 20 : 20, fontWeight: 840, letterSpacing: '0.12em', color: C.inkSoft, textTransform: 'uppercase' }}>{h}</span>))}
          </div>
          {scene.rows.map((r, k) => {
            const parts = (r.parts ?? []).map((pt) => ({ ...pt, f: cue(pt, Infinity) }));
            const shown = parts.filter((pt) => frame >= pt.f);
            const cF = r.countAt ? cue(r.countAt, Infinity) : parts.length ? Infinity : 0;
            const sum = shown.reduce((a, pt) => a + pt.qty, 0);
            const allIn = parts.length > 0 && shown.length === parts.length;
            const countShown = frame >= cF || shown.length > 0;
            const cv = frame >= cF ? r.count : sum;
            const v = r.count - r.system;
            const vp = pop(varF + k * 4);
            const rc = r.recount;
            const rcF = rc ? cue(rc, Infinity) : Infinity;
            const rcP = pop(rcF);
            return (
              <div key={k} style={{ borderBottom: '2px solid #E4DFD1', padding: '6px 0 10px' }}>
                <div style={{ position: 'relative', height: R ? 66 : 62 }}>
                  {cell(0, <span style={{ fontSize: fs, fontWeight: 820, color: C.ink }}>{r.item}</span>)}
                  {cell(1, countShown ? <span style={{ fontSize: R ? 46 : 44, fontWeight: 900, color: '#1F4FA0', fontVariantNumeric: 'tabular-nums', padding: '0 10px', borderBottom: allIn || frame >= cF ? `4px solid #1F4FA0` : 'none' }}>{cv}</span> : <span style={{ fontSize: 30, color: '#C9C3B4' }}>—</span>)}
                  {cell(2, <span style={{ position: 'relative', fontSize: R ? 40 : 40, fontWeight: 860, color: C.ink, fontVariantNumeric: 'tabular-nums' }}>{r.system}{mask > 0 ? <span style={{ position: 'absolute', left: -46, right: -46, top: -10, bottom: -10, borderRadius: 10, background: '#5D6068', opacity: mask, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 18, fontWeight: 880, letterSpacing: '0.14em', color: '#FFFFFF' }}>BLIND</span> : null}</span>)}
                  {cell(3, frame >= varF ? pill(v === 0 ? '0 ✓' : v > 0 ? `+${v}` : `−${-v}`, v === 0 ? 'lime' : v > 0 ? 'amber' : 'red', vp, { fontSize: R ? 30 : 30 }) : null)}
                  {cell(4, rc && frame >= rcF ? <span style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: Math.min(1, rcP * 1.5) }}><span style={{ fontSize: R ? 40 : 40, fontWeight: 900, color: '#1F4FA0' }}>{rc.qty}</span><span style={{ fontSize: 18, fontWeight: 760, color: C.inkSoft }}>{rc.by}</span></span> : null)}
                </div>
                {parts.length ? (
                  <div style={{ display: 'flex', gap: 10, paddingLeft: 24, flexWrap: 'wrap', minHeight: 40 }}>
                    {parts.map((pt, i) => frame >= pt.f ? <span key={i} style={{ background: '#E9F0FA', border: '2px solid #1F4FA0', color: '#1F4FA0', borderRadius: 999, padding: '3px 14px', fontSize: R ? 22 : 22, fontWeight: 800, transform: `scale(${0.7 + 0.3 * Math.min(1, pop(pt.f))})` }}>{pt.label}: {pt.qty}</span> : null)}
                  </div>
                ) : null}
              </div>
            );
          })}
          {ap && frame >= apF ? (
            <div style={{ position: 'absolute', right: 30, bottom: -34, transform: `rotate(-8deg) scale(${1.6 - 0.6 * Math.min(1, apP)})`, opacity: Math.min(1, apP * 1.6), border: `5px solid #1F9D55`, color: '#1F9D55', borderRadius: 10, padding: '6px 16px', fontSize: R ? 26 : 26, fontWeight: 900, letterSpacing: '0.08em', background: 'rgba(255,253,245,0.9)', textAlign: 'center' }}>
              {ap.text}<div style={{ fontSize: 18, fontWeight: 760, letterSpacing: 0 }}>{ap.by}</div>
            </div>
          ) : null}
        </div>
      </div>
      {/* right column (reel: below): flags, then the reasons card */}
      <div style={{ position: 'absolute', ...(R ? { left: 40, right: 40, top: 1000 } : { left: 1230, right: 60, top: 190 }), display: 'flex', flexDirection: 'column', gap: 12, alignItems: R ? 'center' : 'flex-start' }}>
        {flags.slice(R ? -2 : -3).map((f, k) => <React.Fragment key={k}>{pill(f.text, f.tone, pop(f.f), { whiteSpace: 'normal', lineHeight: 1.2 })}</React.Fragment>)}
        {rs && rs.items.some((it) => frame >= cue(it, Infinity)) ? (
          <div style={{ background: '#FFFFFF', borderRadius: 14, padding: '16px 20px', boxShadow: '0 30px 50px -30px rgba(0,0,0,0.8)', width: R ? 760 : '100%', display: 'flex', flexDirection: 'column', gap: 10 }}>
            <div style={{ fontSize: 20, fontWeight: 860, letterSpacing: '0.14em', color: C.inkSoft, textTransform: 'uppercase' }}>{rs.title ?? 'Wajah dhoondhiye'}</div>
            {rs.items.map((it, i) => {
              const f = cue(it, Infinity);
              if (frame < f) return null;
              const p = Math.min(1, pop(f));
              const fd = it.found ? cue(it.found, Infinity) : Infinity;
              const hit = frame >= fd;
              const others = rs.items.some((o) => o.found && frame >= cue(o.found, Infinity));
              return (
                <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 12, opacity: p * (others && !hit ? 0.4 : 1), transform: `translateX(${(1 - p) * 20}px)` }}>
                  <span style={{ width: 30, height: 30, borderRadius: 8, border: `3px solid ${C.ink}`, background: hit ? C.lime : '#FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 20, fontWeight: 900, flexShrink: 0 }}>{hit ? '✓' : '?'}</span>
                  <span style={{ fontSize: R ? 26 : 25, fontWeight: 760, color: C.ink, lineHeight: 1.2 }}>{it.text}{hit && it.found ? <b style={{ display: 'block', fontSize: R ? 22 : 21, color: '#1F7A3F' }}>{it.found.text}</b> : null}</span>
                </div>
              );
            })}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------- device for "Stock transfers and vendor returns"

// Stock leaving one place for another: two cards (from / to) with stock
// counters, a dashed route between them (left to right on landscape, top to
// bottom on reels), a carton that travels it on `move` and lands on
// `arrive`, document chips riding on the carton, status chips pinned to
// either card or the route, and counters that tick to new values.
export const DocTransfer: React.FC<{ scene: Extract<Scene, { type: 'doctransfer' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.03], clamp);
  const pop = (f: number) => (frame >= f ? spring({ frame: frame - f, fps, config: SPRING.pop }) : 0);
  const tone = (t: 'red' | 'lime' | 'amber' | 'ink') => (t === 'red' ? { bg: RED, fg: '#FFFFFF' } : t === 'amber' ? { bg: '#F2B84B', fg: C.ink } : t === 'ink' ? { bg: C.ink, fg: '#FFFFFF' } : { bg: C.lime, fg: C.ink });
  const CW = R ? 520 : 420, CH = R ? 250 : 300;
  const A = R ? { x: 540, y: 470 } : { x: 380, y: 560 };
  const B = R ? { x: 540, y: 1250 } : { x: 1540, y: 560 };
  const mv = scene.move;
  const mF = mv ? cue(mv, Infinity) : Infinity;
  const aF = mv?.arrive ? cue(mv.arrive, Infinity) : mF + Math.round(2.2 * fps);
  const t = frame < mF ? 0 : interpolate(frame, [mF, Math.max(mF + 1, aF)], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  // route endpoints sit at the facing card edges
  const P0 = R ? { x: A.x, y: A.y + CH / 2 + 20 } : { x: A.x + CW / 2 + 20, y: A.y };
  const P1 = R ? { x: B.x, y: B.y - CH / 2 - 20 } : { x: B.x - CW / 2 - 20, y: B.y };
  // the carton stops short of the receiving card
  const Q1 = R ? { x: B.x, y: B.y - CH / 2 - 90 } : { x: B.x - CW / 2 - 110, y: B.y };
  const box = { x: P0.x + (Q1.x - P0.x) * t, y: P0.y + (Q1.y - P0.y) * t - Math.sin(t * Math.PI) * (R ? 0 : 40) };
  const count = (base: number | undefined, c: { qty: number; at?: string; delay?: number } | undefined) => {
    if (base === undefined) return null;
    if (!c) return base;
    const f = cue(c, Infinity);
    return Math.round(interpolate(frame - f, [0, 18], [base, c.qty], clamp));
  };
  const card = (n: { name: string; sub?: string; stock?: number; icon?: IconName }, pos: { x: number; y: number }, val: number | null, side: 'src' | 'dst') => {
    const chips = (scene.chips ?? []).filter((c) => c.side === side).map((c) => ({ ...c, f: cue(c, Infinity) })).filter((c) => frame >= c.f);
    return (
      <div style={{ position: 'absolute', left: pos.x - CW / 2, top: pos.y - CH / 2, width: CW, height: CH }}>
        <div style={{ width: '100%', height: '100%', background: '#FFFDF5', borderRadius: 18, boxShadow: '0 40px 70px -36px rgba(0,0,0,0.9)', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 10, borderTop: `14px solid ${side === 'src' ? C.lime : '#9DB4CF'}` }}>
          {n.icon ? <Icon name={n.icon} size={R ? 46 : 50} color={C.ink} /> : null}
          <div style={{ fontSize: R ? 38 : 38, fontWeight: 900, color: C.ink, textAlign: 'center', lineHeight: 1.05 }}>{n.name}</div>
          {n.sub ? <div style={{ fontSize: R ? 24 : 22, fontWeight: 720, color: C.inkSoft }}>{n.sub}</div> : null}
          {val !== null ? <div style={{ marginTop: 4, fontSize: R ? 26 : 24, fontWeight: 760, color: C.inkSoft }}>System stock: <b style={{ fontSize: R ? 40 : 40, color: '#1F4FA0', fontVariantNumeric: 'tabular-nums' }}>{val}</b></div> : null}
        </div>
        <div style={{ position: 'absolute', left: R ? CW + 20 : -40, right: R ? -520 : -40, ...(R ? { top: 10 } : { top: CH + 22 }), display: 'flex', flexDirection: 'column', alignItems: R ? 'flex-start' : 'center', gap: 10 }}>
          {chips.map((c, k) => { const p = pop(c.f); const tn = tone(c.tone); return <span key={k} style={{ background: tn.bg, color: tn.fg, border: `3px solid ${C.ink}`, borderRadius: 22, padding: '6px 16px', fontSize: R ? 24 : 26, fontWeight: 860, opacity: Math.min(1, p * 1.5), transform: `scale(${0.6 + 0.4 * Math.min(1, p)})`, whiteSpace: R ? 'normal' : 'nowrap', maxWidth: R ? 230 : undefined }}>{c.text}</span>; })}
        </div>
      </div>
    );
  };
  const pathChips = (scene.chips ?? []).filter((c) => c.side === 'path').map((c) => ({ ...c, f: cue(c, Infinity) })).filter((c) => frame >= c.f);
  const docs = (scene.docs ?? []).map((d) => ({ ...d, f: cue(d, Infinity) })).filter((d) => frame >= d.f);
  const mid = { x: (P0.x + P1.x) / 2, y: (P0.y + P1.y) / 2 };
  return (
    <AbsoluteFill style={{ background: '#2B2925', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 50%, #4A463F 0%, #1A1815 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 156, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 50%' }}>
        <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }} width={1} height={1}>
          <line x1={P0.x} y1={P0.y} x2={P1.x} y2={P1.y} stroke="rgba(255,255,255,0.35)" strokeWidth={6} strokeDasharray="18 16" />
          <path d={R ? `M${P1.x - 20} ${P1.y - 26} L${P1.x} ${P1.y} L${P1.x + 20} ${P1.y - 26}` : `M${P1.x - 26} ${P1.y - 20} L${P1.x} ${P1.y} L${P1.x - 26} ${P1.y + 20}`} stroke="rgba(255,255,255,0.5)" strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        </svg>
        {card(scene.src, A, count(scene.src.stock, scene.srcCount), 'src')}
        {card(scene.dst, B, count(scene.dst.stock, scene.dstCount), 'dst')}
        {/* status chips on the route */}
        <div style={{ position: 'absolute', left: R ? mid.x + 70 : mid.x - 260, width: R ? 380 : 520, top: R ? mid.y - 60 : mid.y - 190, display: 'flex', flexDirection: 'column', alignItems: R ? 'flex-start' : 'center', gap: 10 }}>
          {pathChips.map((c, k) => { const p = pop(c.f); const tn = tone(c.tone); return <span key={k} style={{ background: tn.bg, color: tn.fg, border: `3px solid ${C.ink}`, borderRadius: 22, padding: '6px 16px', fontSize: R ? 24 : 26, fontWeight: 860, opacity: Math.min(1, p * 1.5), transform: `scale(${0.6 + 0.4 * Math.min(1, p)})`, whiteSpace: 'nowrap' }}>{c.text}</span>; })}
        </div>
        {/* the carton with its documents */}
        {mv && frame >= mF - 6 ? (
          <div style={{ position: 'absolute', left: box.x - 80, top: box.y - 70, width: 160, opacity: interpolate(frame - mF + 6, [0, 6], [0, 1], clamp) }}>
            <div style={{ height: 120, borderRadius: 8, background: 'linear-gradient(180deg, #D9B98A, #C49D68)', border: '3px solid #8E6B3E', position: 'relative', display: 'flex', alignItems: 'flex-end', justifyContent: 'center', paddingBottom: 12 }}>
              <div style={{ position: 'absolute', left: 64, top: 0, width: 32, height: '100%', background: 'rgba(255,255,255,0.25)' }} />
              <span style={{ position: 'relative', background: '#FFFFFF', borderRadius: 4, padding: '2px 8px', fontSize: 20, fontWeight: 860, color: C.ink, whiteSpace: 'nowrap' }}>{mv.label}</span>
            </div>
            <div style={{ position: 'absolute', ...(R ? { left: 180, top: 0 } : { left: -40, bottom: 140 }), display: 'flex', flexDirection: 'column', gap: 8, alignItems: R ? 'flex-start' : 'center', width: R ? 300 : 240 }}>
              {docs.map((d, k) => { const p = pop(d.f); return <span key={k} style={{ background: '#FFFFFF', color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 8, padding: '5px 12px', fontSize: R ? 22 : 22, fontWeight: 840, opacity: Math.min(1, p * 1.5), transform: `rotate(${k % 2 ? 2 : -2}deg) scale(${0.6 + 0.4 * Math.min(1, p)})`, whiteSpace: 'nowrap', boxShadow: '0 10px 16px -10px rgba(0,0,0,0.7)' }}>📄 {d.text}</span>; })}
            </div>
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------- device for "Why visual merchandising matters"

// One shopfront as an SVG (760 × 560): fascia, display window, open door.
// `neat`: warm light, spotlights, a mannequin in a full look, a rail and a
// folded stack in colour order, a new-season poster. `messy`: dim, garments
// jumbled and tilted, a pile on the floor, an old torn SALE sign.
const RAIL = ['#7E2D3A', '#A33F4F', '#C75B6A', '#E08A97', '#F2B8C0', '#F7D8DC'];
const JUMBLE = ['#3F6FB5', '#E9B949', '#7E2D3A', '#6B8F71', '#C9CBD1', '#E07B39', '#5D6068', '#A99BD3'];
const Front: React.FC<{ name: string; neat: boolean }> = ({ name, neat }) => {
  const garment = (x: number, y: number, col: string, rot = 0, k = 0) => (
    <g key={k} transform={`translate(${x} ${y}) rotate(${rot})`}>
      <path d="M-4 -8 Q0 -16 4 -8" stroke="#5D6068" strokeWidth={3} fill="none" />
      <path d="M-22 0 L-8 -8 L8 -8 L22 0 L18 12 L14 10 L14 110 L-14 110 L-14 10 L-18 12 Z" fill={col} stroke="rgba(0,0,0,0.18)" strokeWidth={2} />
    </g>
  );
  return (
    <svg viewBox="0 0 760 560" width="100%" height="100%" style={{ display: 'block' }}>
      <defs>
        <linearGradient id={`in-${neat ? 'n' : 'm'}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={neat ? '#FFF3DA' : '#9E9B94'} />
          <stop offset="1" stopColor={neat ? '#F1DDB8' : '#7C7972'} />
        </linearGradient>
      </defs>
      {/* wall and fascia */}
      <rect x={0} y={0} width={760} height={560} fill={neat ? '#E9E4DA' : '#BDB8AE'} />
      <rect x={0} y={0} width={760} height={78} fill={C.ink} />
      <text x={380} y={52} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={34} letterSpacing="0.08em" fill={neat ? '#FFFFFF' : '#8E9098'}>{name}</text>
      {/* display window */}
      <rect x={24} y={100} width={450} height={430} fill={`url(#in-${neat ? 'n' : 'm'})`} stroke="#5D6068" strokeWidth={8} />
      {neat ? (
        <>
          {[110, 250, 390].map((x, i) => <path key={i} d={`M${x} 104 L${x - 50} 330 L${x + 50} 330 Z`} fill="rgba(255,236,170,0.35)" />)}
          {/* rail in colour order */}
          <line x1={46} y1={170} x2={196} y2={170} stroke="#5D6068" strokeWidth={5} />
          {RAIL.map((col, i) => garment(58 + i * 26, 182, col, 0, i))}
          {/* mannequin in a full look */}
          <g transform="translate(300 0)">
            <circle cx={0} cy={180} r={26} fill="#E6D2BC" />
            <rect x={-6} y={204} width={12} height={16} fill="#E6D2BC" />
            <path d="M-46 228 L-18 216 L18 216 L46 228 L40 300 L52 470 L-52 470 L-40 300 Z" fill="#7E2D3A" />
            <path d="M-40 222 Q0 300 40 222 L48 236 Q0 330 -48 236 Z" fill="#E9B949" opacity={0.95} />
            <rect x={-30} y={470} width={60} height={14} rx={4} fill="#5D6068" />
            <rect x={-4} y={484} width={8} height={30} fill="#5D6068" />
            <rect x={-40} y={512} width={80} height={10} rx={4} fill="#5D6068" />
          </g>
          {/* folded stack, colour order */}
          {RAIL.slice(0, 5).map((col, i) => <rect key={i} x={386} y={470 - i * 18} width={72} height={16} rx={3} fill={col} stroke="rgba(0,0,0,0.15)" />)}
          <rect x={380} y={488} width={84} height={42} fill="#CDBA9C" />
          <rect x={60} y={360} width={150} height={96} rx={6} fill={C.ink} />
          <text x={135} y={400} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={22} fill={C.lime}>NEW</text>
          <text x={135} y={430} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={700} fontSize={20} fill="#FFFFFF">FESTIVE</text>
        </>
      ) : (
        <>
          {[[60, 160, -14], [96, 176, 9], [140, 150, -4], [190, 184, 18], [236, 160, -22], [300, 176, 6], [340, 150, 26], [400, 170, -12]].map(([x, y, r], i) => garment(x, y, JUMBLE[i % JUMBLE.length], r, i))}
          {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={70 + i * 54 + (i % 2) * 10} y={470 - (i % 3) * 12} width={70} height={22} rx={4} fill={JUMBLE[(i + 3) % JUMBLE.length]} transform={`rotate(${(i % 2 ? 8 : -10)} ${100 + i * 54} 480)`} />)}
          <g transform="rotate(-9 340 360)">
            <rect x={270} y={320} width={170} height={84} fill="#F2E8C8" stroke="#B9A585" strokeWidth={3} />
            <path d="M440 320 L408 320 L440 352 Z" fill="#7C7972" />
            <text x={355} y={372} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={40} fill="#C9A0A0">SALE</text>
          </g>
          <rect x={24} y={100} width={450} height={430} fill="rgba(20,20,24,0.28)" />
        </>
      )}
      {/* door */}
      <rect x={496} y={100} width={240} height={460} fill={neat ? '#F6E7C8' : '#6E6B66'} stroke="#5D6068" strokeWidth={8} />
      <rect x={496} y={100} width={240} height={460} fill="rgba(255,255,255,0.12)" />
      <rect x={606} y={300} width={8} height={70} rx={4} fill="#5D6068" />
    </svg>
  );
};

export const DocWindow: React.FC<{ scene: Extract<Scene, { type: 'docwindow' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const { width } = useVideoConfig();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.04], clamp);
  const n = scene.stores.length;
  const SW = n === 1 ? (R ? 900 : 860) : R ? 520 : 760;
  const SH = (SW * 560) / 760;
  const gap = R ? 12 : 120;
  const totalW = n * SW + (n - 1) * gap;
  const x0 = width / 2 - totalW / 2;
  const top = R ? (n === 1 ? 420 : 560) : n === 1 ? 190 : 200;
  const floorY = top + SH;
  const corridorH = R ? 300 : 160;
  const wk = scene.walkers;
  const wF = wk ? cue(wk, 0) : Infinity;
  const stF = wk?.stopAt ? cue(wk.stopAt, Infinity) : Infinity;
  const SHIRTS = ['#3F6FB5', '#E07B39', '#6B8F71', '#A99BD3', '#E9B949', '#C75B6A', '#4A4D57'];
  const span = width + 200;
  const speed = R ? 5 : 7;
  return (
    <AbsoluteFill style={{ background: '#2B2925', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(180deg, #3A3732 0%, #1E1C19 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 156, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime, zIndex: 3 }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 60%' }}>
        {/* corridor floor */}
        <div style={{ position: 'absolute', left: 0, right: 0, top: floorY, height: corridorH + 400, background: 'linear-gradient(180deg, #D9D4C9, #B9B3A6)' }} />
        {scene.stores.map((st, i) => {
          const fF = st.fix ? cue(st.fix, Infinity) : Infinity;
          const fp = st.state === 'neat' ? 1 : interpolate(frame - fF, [0, 22], [0, 1], clamp);
          return (
            <div key={i} style={{ position: 'absolute', left: x0 + i * (SW + gap), top, width: SW, height: SH, boxShadow: '0 30px 60px -30px rgba(0,0,0,0.8)' }}>
              <div style={{ position: 'absolute', inset: 0, opacity: 1 - fp }}><Front name={st.name} neat={false} /></div>
              <div style={{ position: 'absolute', inset: 0, opacity: fp }}><Front name={st.name} neat /></div>
              {/* callouts on this front */}
              {(scene.callouts ?? []).filter((c) => c.store === i).map((c, k) => {
                const f = cue(c, Infinity);
                if (frame < f) return null;
                const p = spring({ frame: frame - f, fps, config: SPRING.pop });
                const red = c.tone === 'red';
                const right = c.x < 0.5;
                return (
                  <div key={k} style={{ position: 'absolute', left: c.x * SW, top: c.y * SH, zIndex: 4 }}>
                    <div style={{ position: 'absolute', left: -11, top: -11, width: 22, height: 22, borderRadius: 11, background: red ? RED : C.lime, border: `3px solid ${C.ink}`, transform: `scale(${Math.min(1, p)})` }} />
                    <span style={{ position: 'absolute', top: -20, ...(right ? { left: 22 } : { right: 22 }), background: red ? RED : C.lime, color: red ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: 18, padding: R ? '4px 12px' : '5px 14px', fontSize: R ? 22 : 24, fontWeight: 860, whiteSpace: 'nowrap', opacity: Math.min(1, p * 1.5), transform: `scale(${0.6 + 0.4 * Math.min(1, p)})`, transformOrigin: right ? '0 50%' : '100% 50%' }}>{c.text}</span>
                  </div>
                );
              })}
            </div>
          );
        })}
        {/* shoppers in the corridor */}
        {wk ? Array.from({ length: wk.count }, (_, i) => {
          const sF = wF + i * Math.round(fps * 1.1);
          if (frame < sF) return null;
          const tgt = wk.stopAt ? wk.stopAt.store : -1;
          const doorX = tgt >= 0 ? x0 + tgt * (SW + gap) + SW * (616 / 760) : Infinity;
          let x = -60 + (frame - sF) * speed;
          let y = floorY + (R ? 60 : 30) + (i % 3) * (R ? 40 : 26);
          let o = 1;
          // shoppers who reach the store's door after the stop cue turn in
          const reachF = sF + (doorX + 60) / speed;
          const stops = tgt >= 0 && i % 2 === 0 && reachF >= stF;
          if (stops && x >= doorX) {
            const t = frame - reachF;
            x = doorX;
            y -= interpolate(t, [0, 24], [0, R ? 90 : 70], clamp);
            o = interpolate(t, [10, 28], [1, 0], clamp);
          }
          if (x > span || o <= 0) return null;
          const sc = R ? 0.9 : 0.8;
          const bob = Math.sin((frame - sF) / 4) * 3;
          return (
            <div key={i} style={{ position: 'absolute', left: x - 22 * sc, top: y - 120 * sc + bob, opacity: o, transform: `scale(${sc})`, transformOrigin: '50% 100%', zIndex: 2 }}>
              <svg width={44} height={120} viewBox="0 0 44 120"><circle cx={22} cy={16} r={14} fill={['#C99B76', '#A9785A', '#E3BFA0'][i % 3]} /><rect x={6} y={32} width={32} height={50} rx={12} fill={SHIRTS[i % SHIRTS.length]} /><rect x={9} y={80} width={11} height={38} rx={5} fill="#3A3D45" /><rect x={24} y={80} width={11} height={38} rx={5} fill="#3A3D45" /></svg>
            </div>
          );
        }) : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------- device for "Reading and following a planogram"

// The planogram sheet (paper, blueprint lines: bay / version / date header,
// numbered shelves, one block per product with its code and facings) beside
// the real shelf, where each product shows as that many packs. `reads` ring
// parts of the sheet; `fill` puts packs on the empty shelf in the sheet's
// order (top shelf first, left to right); `checks` marks what is on the
// shelf against the sheet; `fix` swaps the shelf to the sheet's layout.
export const DocPlano: React.FC<{ scene: Extract<Scene, { type: 'docplano' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.03], clamp);
  const pop = (f: number) => (frame >= f ? spring({ frame: frame - f, fps, config: SPRING.pop }) : 0);
  const sh = scene.sheet;
  const ns = sh.shelves.length;
  const both = scene.view !== 'sheet';
  // sheet box and shelf box
  const S = R ? { x: 50, y: 330, w: 980, h: both ? 620 : 900 } : { x: both ? 80 : 360, y: 200, w: both ? 860 : 1200, h: 640 };
  const A = R ? { x: 50, y: 990, w: 980, h: 580 } : { x: 1010, y: 200, w: 830, h: 640 };
  const headH = R ? 92 : 96;
  const rowH = (S.h - headH - 30) / ns;
  const maxF = Math.max(...sh.shelves.map((r) => r.items.reduce((a, it) => a + it.facings, 0)));
  const numW = R ? 70 : 76;
  const unitS = (S.w - numW - 40) / maxF;
  const ring = (p: number) => (p > 0 ? <span style={{ position: 'absolute', inset: '-8px -10px', border: `5px solid ${C.lime}`, borderRadius: 14, clipPath: `inset(0 ${100 - p * 100}% 0 0)`, pointerEvents: 'none', boxShadow: '0 0 0 2px rgba(21,23,28,0.4)' }} /> : null);
  const reads = (scene.reads ?? []).map((r) => ({ ...r, f: cue(r, Infinity) }));
  const readP = (target: string, si?: number, ii?: number) => {
    const r = reads.find((x) => x.target === target && (x.shelf ?? 0) === (si ?? 0) && (x.item ?? 0) === (ii ?? 0));
    return r ? { p: interpolate(frame - r.f, [0, 12], [0, 1], clamp), r } : { p: 0, r: null };
  };
  const label = (r: { text: string; f: number } | null, place: React.CSSProperties) => (r && frame >= r.f ? (
    <span style={{ position: 'absolute', ...place, zIndex: 5, background: C.lime, color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 18, padding: '4px 14px', fontSize: R ? 22 : 22, fontWeight: 860, whiteSpace: 'nowrap', transform: `scale(${0.6 + 0.4 * Math.min(1, pop(r.f))})`, opacity: Math.min(1, pop(r.f) * 1.5) }}>{r.text}</span>
  ) : null);
  // the shelf
  const fillF = scene.fill ? cue(scene.fill, Infinity) : -Infinity;
  const step = Math.round((scene.fill?.step ?? 0.35) * fps);
  const chkF = scene.checks ? cue(scene.checks, Infinity) : Infinity;
  const fixF = scene.fix ? cue(scene.fix, Infinity) : Infinity;
  const fixP = interpolate(frame - fixF, [0, 18], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  type PRow = { name: string; facings: number; color: string; mark?: 'ok' | 'swap' | 'facings' | 'missing' }[];
  const planRows: PRow[] = sh.shelves.map((r) => r.items.map((it) => ({ name: it.name, facings: it.facings, color: it.color, mark: 'ok' as const })));
  const actRows: PRow[] = scene.actual ? scene.actual.map((r) => r.items) : planRows;
  const aRowH = (A.h - 40) / ns;
  const unitA = (A.w - 60) / maxF;
  const shelfRow = (rows: PRow[], opacity: number, showMarks: boolean, filling: boolean) => rows.map((row, si) => {
    const base = A.y + 20 + (si + 1) * aRowH - 14;
    let x = A.x + 30;
    let k0 = rows.slice(0, si).reduce((a, r) => a + r.length, 0);
    return (
      <React.Fragment key={si}>
        {row.map((it, ii) => {
          const k = k0 + ii;
          const appear = filling ? interpolate(frame - fillF - k * step, [0, 8], [0, 1], clamp) : 1;
          const w = it.facings * unitA;
          const x0 = x; x += w;
          const packH = Math.min(aRowH - 50, R ? 120 : 130);
          const mk = it.mark ?? 'ok';
          const mp = showMarks ? pop(chkF + k * 4) : 0;
          return (
            <div key={ii} style={{ position: 'absolute', left: x0, top: base - packH - (1 - appear) * 30, width: w, height: packH, opacity: opacity * appear }}>
              {mk === 'missing' ? (
                <div style={{ position: 'absolute', inset: 4, border: '3px dashed rgba(255,255,255,0.35)', borderRadius: 6 }} />
              ) : Array.from({ length: it.facings }, (_, q) => (
                <div key={q} style={{ position: 'absolute', left: q * unitA + 3, bottom: 0, width: unitA - 6, height: packH, borderRadius: 8, background: it.color, border: '2px solid rgba(0,0,0,0.25)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                  <div style={{ width: '100%', background: '#FFFDF5', fontSize: R ? 12 : 13, fontWeight: 840, color: C.ink, textAlign: 'center', lineHeight: 1.05, padding: '3px 1px' }}>{it.name}</div>
                </div>
              ))}
              {mp > 0 ? (
                mk === 'ok' ? (
                  <span style={{ position: 'absolute', right: -6, top: -14, width: 34, height: 34, borderRadius: 17, background: C.lime, border: `3px solid ${C.ink}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 18, fontWeight: 900, transform: `scale(${Math.min(1, mp)})` }}>✓</span>
                ) : (
                  <>
                    <span style={{ position: 'absolute', inset: -6, border: `5px solid ${RED}`, borderRadius: 10, opacity: Math.min(1, mp) }} />
                    <span style={{ position: 'absolute', left: '50%', top: -26, transform: `translateX(-50%) scale(${0.6 + 0.4 * Math.min(1, mp)})`, background: RED, color: '#FFFFFF', border: `3px solid ${C.ink}`, borderRadius: 14, padding: '2px 10px', fontSize: R ? 18 : 18, fontWeight: 860, whiteSpace: 'nowrap', zIndex: 4 }}>{mk === 'swap' ? 'Galat jagah' : mk === 'facings' ? 'Facings galat' : 'Missing'}</span>
                  </>
                )
              ) : null}
            </div>
          );
        })}
      </React.Fragment>
    );
  });
  const flags = (scene.flags ?? []).map((f) => ({ ...f, f: cue(f, Infinity) })).filter((f) => frame >= f.f);
  return (
    <AbsoluteFill style={{ background: '#2B2925', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 50%, #4A463F 0%, #1A1815 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 156, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime, zIndex: 3 }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 50%' }}>
        {/* planogram sheet */}
        <div style={{ position: 'absolute', left: S.x, top: S.y, width: S.w, height: S.h, background: '#F7F8FB', borderRadius: 12, boxShadow: '0 40px 70px -36px rgba(0,0,0,0.9)', backgroundImage: 'linear-gradient(rgba(63,111,181,0.08) 1px, transparent 1px), linear-gradient(90deg, rgba(63,111,181,0.08) 1px, transparent 1px)', backgroundSize: '24px 24px' }}>
          <div style={{ position: 'relative', height: headH, margin: '0 20px', display: 'flex', alignItems: 'center', justifyContent: 'space-between', borderBottom: '3px solid #3F6FB5' }}>
            <span style={{ position: 'relative', fontSize: R ? 30 : 30, fontWeight: 900, color: '#1F3E73', letterSpacing: '0.04em' }}>PLANOGRAM · {sh.bay}{ring(readP('header').p)}</span>
            <span style={{ fontSize: R ? 22 : 22, fontWeight: 760, color: '#3F6FB5', textAlign: 'right', lineHeight: 1.2 }}>{sh.version}<br />{sh.date}</span>
            {label(readP('header').r, { left: 0, top: headH - 10 })}
          </div>
          {sh.shelves.map((row, si) => {
            const y = headH + 10 + si * rowH;
            let x = numW + 20;
            const np = readP('shelfnum', si);
            return (
              <React.Fragment key={si}>
                <div style={{ position: 'absolute', left: 18, top: y + rowH / 2 - 26, width: numW - 10, height: 52, borderRadius: 10, background: '#1F3E73', color: '#FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: R ? 24 : 24, fontWeight: 900 }}>{row.num}{ring(np.p)}</div>
                {label(np.r, { left: 10, top: y + rowH / 2 + 30 })}
                <div style={{ position: 'absolute', left: numW + 16, right: 16, top: y + rowH - 8, height: 4, background: '#3F6FB5', opacity: 0.6 }} />
                {row.items.map((it, ii) => {
                  const w = it.facings * unitS;
                  const x0 = x; x += w;
                  const bp = readP('block', si, ii);
                  return (
                    <div key={ii} style={{ position: 'absolute', left: x0 + 3, top: y + 8, width: w - 6, height: rowH - 22, border: '3px solid #3F6FB5', borderRadius: 8, background: `${it.color}33`, padding: '6px 8px', display: 'flex', flexDirection: 'column', justifyContent: 'space-between', overflow: 'visible' }}>
                      <span style={{ fontSize: R ? 18 : 18, fontWeight: 860, color: '#1F3E73', lineHeight: 1.1 }}>{it.name}</span>
                      <span style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', fontSize: R ? 16 : 16, fontWeight: 760, color: '#3F6FB5' }}><span>{it.code}</span><b style={{ fontSize: R ? 22 : 22, color: '#1F3E73' }}>×{it.facings}</b></span>
                      {ring(bp.p)}
                      {label(bp.r, { left: 0, top: rowH - 16 })}
                    </div>
                  );
                })}
              </React.Fragment>
            );
          })}
        </div>
        {/* the real shelf */}
        {both ? (
          <div style={{ position: 'absolute', left: A.x, top: A.y, width: A.w, height: A.h, borderRadius: 12, background: 'linear-gradient(180deg, #24211D, #34302A)', boxShadow: '0 40px 70px -36px rgba(0,0,0,0.9)' }}>
            {sh.shelves.map((_, si) => <div key={si} style={{ position: 'absolute', left: 10, right: 10, top: 20 + (si + 1) * aRowH - 14, height: 14, borderRadius: 3, background: 'linear-gradient(180deg, #C9CCD2, #8E9198)' }} />)}
            <div style={{ position: 'absolute', left: 18, top: 8, fontSize: R ? 18 : 18, fontWeight: 800, letterSpacing: '0.16em', color: '#8E8A80' }}>ASLI SHELF</div>
          </div>
        ) : null}
        {both ? (
          <>
            {scene.fill && !scene.actual
              ? shelfRow(planRows, 1, false, true)
              : shelfRow(actRows, 1 - fixP, frame >= chkF && frame < fixF + 6, false)}
            {scene.fix ? shelfRow(planRows, fixP, false, false) : null}
          </>
        ) : null}
      </div>
      {/* flags under the title */}
      <div style={{ position: 'absolute', ...(R ? { left: 40, right: 40, top: 1590 } : { left: 0, right: 0, top: 862 }), display: 'flex', justifyContent: 'center', gap: 12, flexWrap: 'wrap', zIndex: 6 }}>
        {flags.slice(-3).map((f, k) => { const p = pop(f.f); return <span key={k} style={{ background: f.tone === 'red' ? RED : f.tone === 'amber' ? '#F2B84B' : C.lime, color: f.tone === 'red' ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: 20, padding: '6px 16px', fontSize: R ? 24 : 24, fontWeight: 860, opacity: Math.min(1, p * 1.5), transform: `scale(${0.6 + 0.4 * Math.min(1, p)})`, whiteSpace: 'nowrap' }}>{f.text}</span>; })}
      </div>
    </AbsoluteFill>
  );
};

export const DocZones: React.FC<{ scene: Extract<Scene, { type: 'doczones' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const R = useLayout().isReel;
  const cue = cueOf(at, fps);
  const push = interpolate(frame, [0, duration], [1, 1.03], clamp);
  const pop = (f: number) => (frame >= f ? spring({ frame: frame - f, fps, config: SPRING.pop }) : 0);
  const fade = (f: number, d = 12) => interpolate(frame - f, [0, d], [0, 1], clamp);
  // the gondola, 0 to 7 ft; bands top to bottom: stretch 5.5-7, eye 4-5.5, touch 2.5-4, stoop 0-2.5
  const G = R ? { x: 60, y: 330, w: 760, h: 1190 } : { x: 400, y: 200, w: 940, h: 640 };
  const ft = G.h / 7;
  const yOf = (f: number) => G.y + G.h - f * ft;
  const bands = [[7, 5.5], [5.5, 4], [4, 2.5], [2.5, 0]];
  const zones = scene.zones.map((z, i) => ({ ...z, f: z.on ? cue(z.on, Infinity) : -Infinity, top: yOf(bands[i][0]), bot: yOf(bands[i][1]) }));
  const spots = (scene.spot ?? []).map((s) => ({ ...s, f: cue(s, Infinity) })).filter((s) => frame >= s.f);
  const spot = spots.length ? spots[spots.length - 1] : null;
  const spotZ = spot && spot.zone >= 0 ? spot.zone : -1;
  const spotP = spot ? fade(spot.f, 10) : 0;
  const items = scene.items ?? [];
  const maxF = Math.max(8, ...[0, 1, 2, 3].map((zi) => items.filter((it) => it.zone === zi || it.move?.zone === zi).reduce((a, it) => a + (it.qty ?? 2), 0)));
  const unit = (G.w - 40) / maxF;
  // slot x per item: in its own zone (before a move) and in the target zone (after)
  const xs: { a: number; b: number }[] = [];
  const used = [0, 0, 0, 0];
  items.forEach((it, k) => { xs[k] = { a: G.x + 20 + used[it.zone] * unit, b: 0 }; used[it.zone] += it.qty ?? 2; });
  items.forEach((it, k) => { if (it.move) { xs[k].b = G.x + 20 + used[it.move.zone] * unit; used[it.move.zone] += it.qty ?? 2; } });
  const tone = (t?: string) => (t === 'red' ? RED : t === 'amber' ? '#F2B84B' : C.lime);
  const flags = (scene.flags ?? []).map((f) => ({ ...f, f: cue(f, Infinity) })).filter((f) => frame >= f.f);
  const people = (scene.people ?? []).map((p) => ({ ...p, f: cue(p, Infinity) }));
  const pX = R ? [880, 990] : [1480, 1640];
  return (
    <AbsoluteFill style={{ background: '#2B2925', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 50%, #4A463F 0%, #1A1815 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 150, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime, zIndex: 3 }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 50%' }}>
        {/* gondola back and floor */}
        <div style={{ position: 'absolute', left: G.x, top: G.y, width: G.w, height: G.h, borderRadius: 10, background: 'linear-gradient(180deg, #ECE8DF, #D9D3C6)', boxShadow: '0 40px 70px -36px rgba(0,0,0,0.9)' }} />
        <div style={{ position: 'absolute', left: G.x - 40, width: G.w + 80 + (R ? 220 : 400), top: G.y + G.h, height: 6, background: '#8E8A80' }} />
        {/* ft ruler */}
        {!R ? Array.from({ length: 8 }, (_, f) => (
          <React.Fragment key={f}>
            <div style={{ position: 'absolute', left: G.x - 30, top: yOf(f) - 1, width: 18, height: 2, background: '#8E8A80' }} />
            <div style={{ position: 'absolute', left: G.x - 78, top: yOf(f) - 13, width: 42, textAlign: 'right', fontSize: 18, fontWeight: 760, color: '#8E8A80' }}>{f} ft</div>
          </React.Fragment>
        )) : null}
        {zones.map((z, i) => {
          const o = z.name ? fade(z.f) : 0;
          const lit = spotZ === i ? spotP : 0;
          const dim = spotZ >= 0 && spotZ !== i ? spotP : 0;
          const col = tone(z.tone);
          return (
            <React.Fragment key={i}>
              <div style={{ position: 'absolute', left: G.x, top: z.top, width: G.w, height: z.bot - z.top, background: col, opacity: 0.1 * o + 0.12 * lit }} />
              <div style={{ position: 'absolute', left: G.x + 8, width: G.w - 16, top: z.bot - 16, height: 14, borderRadius: 3, background: 'linear-gradient(180deg, #C9CCD2, #8E9198)', zIndex: 2 }} />
              {/* zone label: left of the gondola (landscape), inside the band corner (reel) */}
              <div style={{ position: 'absolute', zIndex: 4, ...(R ? { left: G.x + 14, top: z.top + 10 } : { left: 40, width: G.x - 110, top: (z.top + z.bot) / 2 - 40, textAlign: 'right' }), opacity: o * (1 - 0.6 * dim), transform: `scale(${0.8 + 0.2 * Math.min(1, o + lit)})`, transformOrigin: R ? 'left top' : 'right center' }}>
                <div style={{ display: 'inline-block', background: lit > 0.5 ? col : '#15171C', color: lit > 0.5 ? C.ink : col, border: `3px solid ${col}`, borderRadius: 16, padding: R ? '2px 14px' : '4px 14px', fontSize: R ? 26 : 28, fontWeight: 900, whiteSpace: 'nowrap' }}>{z.name}</div>
                {z.sub ? <div style={{ marginTop: 4, fontSize: R ? 20 : 20, fontWeight: 760, color: R ? '#4A463F' : '#CFC9BC', whiteSpace: 'nowrap' }}>{z.sub}</div> : null}
              </div>
              {lit > 0 && z.name ? <div style={{ position: 'absolute', left: G.x - 6, top: z.top - 2, width: G.w + 12, height: z.bot - z.top + 4, border: `5px solid ${col}`, borderRadius: 10, opacity: lit, zIndex: 3 }} /> : null}
            </React.Fragment>
          );
        })}
        {/* products */}
        {items.map((it, k) => {
          const f0 = it.on ? cue(it.on, Infinity) : -Infinity;
          const ap = it.on ? interpolate(frame - f0, [0, 8], [0, 1], clamp) : 1;
          const mf = it.move ? cue(it.move, Infinity) : Infinity;
          const mp = interpolate(frame - mf, [0, 22], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
          const zA = zones[it.zone];
          const zB = it.move ? zones[it.move.zone] : zA;
          const q = it.qty ?? 2;
          const bandH = zA.bot - zA.top;
          const h = Math.min(bandH - 34, (it.kind === 'bag' ? 1.05 : it.kind === 'jar' ? 0.75 : it.kind === 'bottle' ? 1 : 0.9) * (R ? 150 : 108));
          const baseA = zA.bot - 16;
          const baseB = zB.bot - 16;
          const x = xs[k].a + (it.move ? (xs[k].b - xs[k].a) * mp : 0);
          const lift = it.move ? Math.sin(mp * Math.PI) * 60 : 0;
          const y = baseA + (baseB - baseA) * mp - h - lift - (1 - ap) * 30;
          const bad = it.bad ? cue(it.bad, Infinity) : Infinity;
          const bp = frame >= bad && frame < mf ? pop(bad) : 0;
          const dimmed = spotZ >= 0 && spotZ !== (mp > 0.5 && it.move ? it.move.zone : it.zone) ? spotP : 0;
          return (
            <div key={k} style={{ position: 'absolute', left: x, top: y, width: q * unit, height: h, opacity: ap * (1 - 0.55 * dimmed), zIndex: 2 }}>
              {Array.from({ length: q }, (_, j) => (
                <div key={j} style={{ position: 'absolute', left: j * unit + 3, bottom: 0, width: unit - 6, height: h, borderRadius: it.kind === 'bag' ? '18px 18px 8px 8px' : it.kind === 'bottle' ? '22px 22px 6px 6px' : it.kind === 'jar' ? 12 : 6, background: it.color, border: '2px solid rgba(0,0,0,0.28)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                  <div style={{ width: '100%', background: '#FFFDF5', fontSize: R ? 15 : 13, fontWeight: 840, color: C.ink, textAlign: 'center', lineHeight: 1.05, padding: '3px 1px' }}>{it.name}</div>
                </div>
              ))}
              {it.tag ? <span style={{ position: 'absolute', left: '50%', top: -24, transform: `translateX(-50%) scale(${0.6 + 0.4 * Math.min(1, pop(it.on ? f0 + 6 : 0))})`, background: C.ink, color: C.lime, borderRadius: 12, padding: '1px 10px', fontSize: R ? 18 : 16, fontWeight: 860, whiteSpace: 'nowrap' }}>{it.tag}</span> : null}
              {bp > 0 ? (
                <>
                  <span style={{ position: 'absolute', inset: -7, border: `5px solid ${RED}`, borderRadius: 10, opacity: Math.min(1, bp) }} />
                  <span style={{ position: 'absolute', left: '50%', bottom: -40, transform: `translateX(-50%) scale(${0.6 + 0.4 * Math.min(1, bp)})`, background: RED, color: '#FFFFFF', border: `3px solid ${C.ink}`, borderRadius: 14, padding: '2px 12px', fontSize: R ? 20 : 18, fontWeight: 860, whiteSpace: 'nowrap', zIndex: 5 }}>✕ {it.bad?.text}</span>
                </>
              ) : null}
            </div>
          );
        })}
        {/* shoppers for scale, with a dashed eye line across the shelf */}
        {people.map((p, k) => {
          const o = fade(p.f, 14);
          if (o <= 0) return null;
          const tall = p.kind === 'child' ? 3.6 : 5.5;
          const eye = p.kind === 'child' ? 3.1 : 5;
          const cx = pX[k % 2];
          const hr = (R ? 30 : 36) * (p.kind === 'child' ? 0.85 : 1);
          const top = yOf(tall);
          const ey = yOf(eye);
          const col = p.kind === 'child' ? '#F2B84B' : '#9DB4CF';
          const lineP = interpolate(frame - p.f - 8, [0, 16], [0, 1], clamp);
          return (
            <React.Fragment key={k}>
              <div style={{ position: 'absolute', left: G.x, width: (cx - G.x - hr) * lineP, top: ey - 2, borderTop: `4px dashed ${col}`, opacity: o, zIndex: 3, transformOrigin: 'right' , marginLeft: (cx - G.x - hr) * (1 - lineP) }} />
              <div style={{ position: 'absolute', left: cx - hr, top, width: hr * 2, height: hr * 2, borderRadius: hr, background: col, opacity: o }} />
              <div style={{ position: 'absolute', left: cx - hr * 1.25, top: top + hr * 2 + 6, width: hr * 2.5, height: yOf(0) - top - hr * 2 - 6, borderRadius: `${hr}px ${hr}px 8px 8px`, background: col, opacity: o * 0.85 }} />
              <div style={{ position: 'absolute', left: cx - hr * 0.5, top: ey - 4, width: 8, height: 8, borderRadius: 4, background: C.ink, opacity: o }} />
              <span style={{ position: 'absolute', left: R ? cx + (k % 2 ? -60 : 0) : cx, top: yOf(0) + 14 + (R ? k * 30 : 0), transform: 'translateX(-50%)', fontSize: R ? 20 : 20, fontWeight: 820, color: col, whiteSpace: 'nowrap', opacity: o }}>{p.label}</span>
            </React.Fragment>
          );
        })}
      </div>
      <div style={{ position: 'absolute', ...(R ? { left: 40, right: 40, top: 1590 } : { left: 0, right: 0, top: 880 }), display: 'flex', justifyContent: 'center', gap: 12, flexWrap: 'wrap', zIndex: 6 }}>
        {flags.slice(-3).map((f, k) => { const p = pop(f.f); return <span key={k} style={{ background: tone(f.tone), color: f.tone === 'red' ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: 20, padding: '6px 16px', fontSize: 24, fontWeight: 860, opacity: Math.min(1, p * 1.5), transform: `scale(${0.6 + 0.4 * Math.min(1, p)})`, whiteSpace: 'nowrap' }}>{f.text}</span>; })}
      </div>
    </AbsoluteFill>
  );
};
