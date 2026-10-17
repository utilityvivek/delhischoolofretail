import React from 'react';
import { AbsoluteFill, Easing, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT, OUTRO_S, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Illustration } from '../illustrations/Illustration';
import { bodyStartFrame } from '../timeline';
import type { Line, Scene } from '../types';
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
  const t = interpolate(frame, [0, duration], [0, 1], clamp);
  const [s0, s1] = scene.push ?? [1, 1.05];
  const [x0, x1] = scene.pan ?? [0, 0];
  const scale = interpolate(t, [0, 1], [s0, s1], { easing: Easing.inOut(Easing.sin) });
  const tx = interpolate(t, [0, 1], [x0, x1], { easing: Easing.inOut(Easing.sin) });
  const filter = scene.grade === 'mono' ? 'saturate(0.15) contrast(1.08) brightness(0.92)' : scene.grade === 'warm' ? 'saturate(1.05) sepia(0.12) contrast(1.04)' : 'saturate(0.92) contrast(1.05)';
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
      <div style={{ position: 'absolute', inset: 0, transform: `translateX(${tx}px) scale(${scale})`, filter }}>
        <Illustration visual={framed} width={width} height={height} bare />
      </div>
      {scene.tag ? (
        <div style={{ position: 'absolute', right: pad, top: imgTop + (R ? 236 : 30), fontFamily: FONT, fontSize: R ? 26 : 22, fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.92)', background: 'rgba(14,15,18,0.55)', borderRadius: 6, padding: '6px 12px' }}>{scene.tag}</div>
      ) : null}
      {scene.stamp && frame >= stampF ? (() => {
        const chars = Math.floor(interpolate(frame - stampF, [0, 22], [0, scene.stamp.text.length], clamp));
        return (
          <div style={{ position: 'absolute', left: pad, top: imgTop + (R ? 236 : 30), fontFamily: FONT, fontSize: R ? 30 : 28, fontWeight: 650, letterSpacing: '0.04em', color: C.surface, background: 'rgba(14,15,18,0.72)', borderRadius: 8, padding: '8px 16px', display: 'flex', alignItems: 'center', gap: 12 }}>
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
    </AbsoluteFill>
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
