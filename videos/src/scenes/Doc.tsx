import React from 'react';
import { AbsoluteFill, Easing, Freeze, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT, OUTRO_S, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Illustration } from '../illustrations/Illustration';
import { bodyStartFrame } from '../timeline';
import type { Line, Scene } from '../types';
import { Icon } from '../components/Icon';
import { RED } from './Report';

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
        <div style={{ position: 'absolute', left: pad, bottom: (height - imgBottom) + (R ? 760 : 150), display: 'flex', alignItems: 'stretch', gap: 0, opacity: Math.min(1, ltP * 1.5), transform: `translateX(${(1 - ltP) * -30}px)` }}>
          <div style={{ width: 8, background: C.lime, borderRadius: 2 }} />
          <div style={{ background: 'rgba(14,15,18,0.78)', padding: R ? '14px 24px' : '12px 22px', fontFamily: FONT }}>
            <div style={{ fontSize: R ? 40 : 38, fontWeight: 760, color: C.surface, letterSpacing: '-0.02em', lineHeight: 1.1 }}>{scene.lowerThird.name}</div>
            <div style={{ fontSize: R ? 26 : 24, fontWeight: 600, color: 'rgba(255,255,255,0.72)', marginTop: 2 }}>{scene.lowerThird.role}</div>
          </div>
        </div>
      ) : null}
      {scene.meter ? <Meter meter={scene.meter} top={R ? 1150 : imgBottom - 330} right={R ? pad : width - pad - 460} /> : null}
      {scene.talk ? <TalkBars talk={scene.talk} left={pad} top={R ? 1150 : imgBottom - 300} /> : null}
      {scene.notes ? <Notes notes={scene.notes} right={pad} top={R ? 1060 : imgTop + 60} /> : null}
      {scene.options ? <Options options={scene.options} left={pad} top={R ? 990 : imgBottom - 450} /> : null}
      {scene.levels ? <Levels levels={scene.levels} left={pad} top={R ? 1070 : imgBottom - 300} /> : null}
      {scene.freeze && frozen ? <Callouts callouts={scene.freeze.callouts} f0={freezeF} /> : null}
      {scene.tracker ? <Tracker tracker={scene.tracker} top={imgTop + (R ? 236 : 30)} right={pad} /> : null}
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
const Tracker: React.FC<{ tracker: { labels: string[]; active: number }; top: number; right: number }> = ({ tracker, top, right }) => {
  const { frame } = useScene();
  const R = useLayout().isReel;
  const o = interpolate(frame, [4, 14], [0, 1], clamp);
  const d = R ? 34 : 28;
  return (
    <div style={{ position: 'absolute', top, ...(R ? { left: '50%', transform: 'translateX(-50%)' } : { right }), opacity: o, display: 'flex', alignItems: 'center', gap: R ? 12 : 10, background: 'rgba(14,15,18,0.72)', borderRadius: 999, padding: R ? '10px 20px' : '8px 18px', fontFamily: FONT, whiteSpace: 'nowrap' }}>
      {tracker.labels.map((l, i) => {
        const done = i < tracker.active, cur = i === tracker.active;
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
      <div style={{ position: 'absolute', right: 18, top: 10, fontSize: L.isReel ? 34 : 30, fontWeight: 800, color: cur > 0.6 ? RED : C.surface, fontVariantNumeric: 'tabular-nums' }}>{Math.round(cur * 100)}</div>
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

  if (!chapter && R) {
    // reel reveal: a vertical list
    return (
      <AbsoluteFill style={{ background: NIGHT, alignItems: 'center', justifyContent: 'center', fontFamily: FONT }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 0, marginTop: -160, width: 760 }}>
          {scene.kicker ? <div style={{ fontSize: 30, fontWeight: 760, letterSpacing: '0.24em', textTransform: 'uppercase', color: C.lime, opacity: p, marginBottom: 40 }}>{scene.kicker}</div> : null}
          {scene.steps.map((st, i) => (
            <div key={i}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 34 }}>
                {node(i, 112, 50)}
                <span style={{ fontSize: 80, fontWeight: 780, letterSpacing: '-0.035em', color: lit(i) ? C.surface : 'rgba(255,255,255,0.25)' }}>{st}</span>
              </div>
              {i < n - 1 ? <div style={{ marginLeft: 54, width: 4, height: 54, background: 'rgba(255,255,255,0.18)', position: 'relative' }}><div style={{ position: 'absolute', left: 0, top: 0, width: 4, height: `${seg(i) * 100}%`, background: C.lime }} /></div> : null}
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

// Plain documentary subtitles: white on a soft dark band, two lines max.
export const DocSubtitles: React.FC<{ lines: Line[] }> = ({ lines }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const L = useLayout();
  const t = (frame - bodyStartFrame(fps)) / fps;
  const line = lines.find((l) => t >= l.start - 0.05 && t < l.end + 0.25);
  if (!line) return null;
  // split long lines into ~2-line chunks by sentence/clause, shown in turn
  const words = line.text.split(' ');
  const per = L.isReel ? 9 : 14;
  const parts: string[] = [];
  for (let i = 0; i < words.length; i += per) parts.push(words.slice(i, i + per).join(' '));
  const dur = Math.max(0.01, line.end - line.start);
  const idx = Math.min(parts.length - 1, Math.floor(((t - line.start) / dur) * parts.length));
  const bar = barH(width, height);
  return (
    <div style={{ position: 'absolute', left: 0, right: 0, bottom: bar ? bar + 34 : height - L.captionsY - 120, display: 'flex', justifyContent: 'center', padding: '0 80px' }}>
      <div style={{ maxWidth: L.isReel ? 920 : 1400, textAlign: 'center', fontFamily: FONT, fontSize: L.isReel ? 46 : 42, fontWeight: 620, lineHeight: 1.3, color: C.surface, background: 'rgba(0,0,0,0.55)', padding: '8px 22px', borderRadius: 8, textShadow: '0 2px 6px rgba(0,0,0,0.5)' }}>
        {parts[Math.max(0, idx)]}
      </div>
    </div>
  );
};
