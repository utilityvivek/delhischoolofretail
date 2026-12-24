import React from 'react';
import { AbsoluteFill, Easing, Img, spring, staticFile } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { Icon } from '../components/Icon';
import { useScene } from '../context';
import { blinkAt, ease, hash, lipsAt, smooth, speaking, voiceTime } from '../illustrations/alive';
import type { Scene, ShotCue, ShotInfo, ShotItem } from '../types';

// 3D lessons. Every shot was photographed as parts (scripts/three-d/kit/camera.py): the set, each person's body, head, mouths, eyes and
// gestures, and the things that move. Here the parts are laid over each other; the voice picks the mouths and cues move everything else.
type S = Extract<Scene, { type: 'shots' }>;
const mix = (a: number, b: number, k: number) => a + (b - a) * k, c01 = (v: number) => Math.max(0, Math.min(1, v)), glide = Easing.inOut(Easing.cubic), out = Easing.out(Easing.cubic);
const OPS = [0.14, 0.28, 0.45, 0.66, 0.92];

export const Shots: React.FC<{ scene: S }> = ({ scene }) => {
  const { frame, fps, at, startF, lesson, duration } = useScene(), T = voiceTime(startF + frame, fps);
  const cueF = (c: ShotCue) => at(c.at, 0) + Math.round((c.delay ?? 0) * fps), secs = (c: ShotCue) => voiceTime(startF + cueF(c), fps);
  const starts = scene.shots.map((s, i) => (i === 0 ? 0 : cueF(s)));
  let n = 0; while (n + 1 < starts.length && frame >= starts[n + 1]) n++;
  const shot = scene.shots[n], info: ShotInfo | undefined = lesson.shots3d?.[shot.shot], a = starts[n], b = starts[n + 1] ?? duration, k = (frame - a) / Math.max(1, b - a), t0 = voiceTime(startF + a, fps);
  if (!info) return null;
  const src = (f: string) => staticFile(`lessons/${lesson.slug}/3d/${shot.shot}/${f}.webp`), z = mix(...(shot.z ?? [1, 1.05]), glide(k)), px = shot.pan ? mix(shot.pan[0], shot.pan[2], glide(k)) : 0, py = shot.pan ? mix(shot.pan[1], shot.pan[3], glide(k)) : 0;
  // things in front grow a little more than the set behind them, so the picture has depth
  // a strong close-up grows as one flat picture: otherwise hands and the things on a table drift apart
  const flat = Math.max(...(shot.z ?? [1])) > 1.1 && !(shot.items ?? []).some((q) => q.k === 'who' && q.seqs?.some((g) => g.loop)) && !shot.shot.startsWith('card') && !shot.shot.startsWith('lap');
  const plane = (dd: number, d = flat && dd <= 1 ? 1 : dd): React.CSSProperties => ({ position: 'absolute', inset: 0, transformOrigin: shot.o ?? '50% 45%', transform: `translate(${(px * d).toFixed(2)}px, ${(py * d).toFixed(2)}px) scale(${(1 + (z - 1) * d).toFixed(5)})` });
  const part = (f: string, style?: React.CSSProperties) => { const q = info.rects[f]; return <Img key={f} src={src(f)} style={q ? { position: 'absolute', left: q[0] * 1920, top: q[1] * 1920, width: (q[2] - q[0]) * 1920, height: (q[3] - q[1]) * 1920, ...style } : { position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, ...style }} />; };
  const last = <Q extends ShotCue>(list: Q[] | undefined, t = T) => { let r: Q | undefined; for (const q of list ?? []) if (secs(q) <= t + 0.001) r = q; return r; };
  const track = (keys: (ShotCue & { to: number; dur?: number })[] | undefined, start = 0) => { let v = start; for (const q of keys ?? []) { const s = secs(q); if (T >= s) v = mix(v, q.to, ease((T - s) / Math.max(0.01, q.dur ?? 0.5))); } return v; };

  const item = (it: ShotItem, i: number) => {
    if (it.k === 'state') { // something in the set changed: a tick, a screen, a light
      if (T < secs(it.on) || (it.off && T >= secs(it.off))) return null;
      const w = it.wipe ? out(c01((T - secs(it.on)) / it.wipe)) : 1; return <div key={i} style={plane(0.6)}>{part(it.n, w < 1 ? { clipPath: `inset(0 ${(1 - w) * 100}% 0 0)` } : undefined)}</div>;
    }
    if (it.k === 'paper') { // a drawn page laid onto a sheet that was photographed blank; its corners are in shot.json, so it lies in the same perspective and keeps the paper's light
      if (T < secs(it.on) || (it.off && T >= secs(it.off))) return null; const q = info.pts?.[it.pt ?? 'sheet'] as number[] | undefined; if (!q) return null; const [w, h] = it.size ?? [1000, 1040];
      const [x0, y0, x1, y1, x2, y2, x3, y3] = q.map((v) => v * 1920), sx = x0 - x1 + x2 - x3, sy = y0 - y1 + y2 - y3, dx1 = x1 - x2, dy1 = y1 - y2, dx2 = x3 - x2, dy2 = y3 - y2, den = dx1 * dy2 - dx2 * dy1, g = (sx * dy2 - dx2 * sy) / den, k2 = (dx1 * sy - sx * dy1) / den;
      const m = [(x1 - x0 + g * x1) / w, (y1 - y0 + g * y1) / w, 0, g / w, (x3 - x0 + k2 * x3) / h, (y3 - y0 + k2 * y3) / h, 0, k2 / h, 0, 0, 1, 0, x0, y0, 0, 1];
      return <div key={i} style={{ ...plane(0.6), mixBlendMode: 'multiply' }}><Img src={src(it.n)} style={{ position: 'absolute', left: 0, top: 0, width: w, height: h, transformOrigin: '0 0', transform: `matrix3d(${m.map((v) => v.toFixed(9)).join(',')})` }} /></div>;
    }
    if (it.k === 'rain') { // rain outside a window or over a street; box: left, top, right, bottom, in fractions of the width
      const [l, u, r, d] = it.box ?? [0, 0, 1, 0.5625], W = (r - l) * 1920, H = (d - u) * 1920, N = it.count ?? 70;
      return <div key={i} style={plane(0.6)}><div style={{ position: 'absolute', left: l * 1920, top: u * 1920, width: W, height: H, overflow: 'hidden' }}>{Array.from({ length: N }, (_, q) => { const h = hash(`r${q}`), g = hash(`s${q}`), len = 46 + 70 * g, y = (((T * (1.15 + 0.5 * g) + h * 7) % 1) + 1) % 1; return <div key={q} style={{ position: 'absolute', left: ((h * 13.7 + q * 0.618) % 1) * (W + 60) - 30, top: y * (H + 2 * len) - len, width: 1.6 + 1.6 * g, height: len, borderRadius: 3, background: 'linear-gradient(rgba(226,236,248,0), rgba(226,236,248,.62))', transform: 'rotate(7deg)' }} />; })}</div></div>;
    }
    if (it.k === 'rec') { // the picture as a phone records it: corner marks, a red dot, the seconds
      if (T < secs(it.on) || (it.off && T >= secs(it.off))) return null; const v = (it.from ?? 0) + T - secs(it.on), mm = Math.floor(v / 60), ss = Math.floor(v % 60), m: React.CSSProperties = { position: 'absolute', width: 90, height: 90, borderColor: 'rgba(255,255,255,.92)', borderStyle: 'solid', borderWidth: 0 };
      return <div key={i} style={{ position: 'absolute', inset: 0 }}><div style={{ position: 'absolute', inset: 0, boxShadow: 'inset 0 0 0 26px #0D0F13, inset 0 0 160px rgba(13,15,19,.55)' }} /><div style={{ ...m, right: 70, top: 70, borderTopWidth: 9, borderRightWidth: 9 }} /><div style={{ ...m, left: 70, bottom: 70, borderBottomWidth: 9, borderLeftWidth: 9 }} /><div style={{ ...m, right: 70, bottom: 70, borderBottomWidth: 9, borderRightWidth: 9 }} /><div style={{ position: 'absolute', right: 190, top: 72, display: 'flex', alignItems: 'center', gap: 18, background: '#0D0F13', color: '#fff', borderRadius: 18, padding: '10px 28px', fontFamily: FONT, fontSize: 46, fontWeight: 800, fontVariantNumeric: 'tabular-nums' }}><i style={{ width: 28, height: 28, borderRadius: 14, background: '#D9452F', opacity: Math.floor(T * 1.6) % 2 ? 0.25 : 1 }} />{`${String(mm).padStart(2, '0')}:${String(ss).padStart(2, '0')}`}</div></div>;
    }
    if (it.k === 'num') { // counting things on the counter, out loud
      const s = cueF(it.on), q = info.pts?.[it.pt]; if (frame < s || !q || (it.off && frame >= cueF(it.off))) return null; const p = spring({ frame: frame - s, fps, config: SPRING.snappy });
      return <div key={i} style={plane(0.6)}><div style={{ position: 'absolute', left: q[0] * 1920 - 46, top: q[1] * 1920 - 46, width: 92, height: 92, borderRadius: 46, background: C.lime, color: C.ink, fontSize: 60, fontWeight: 800, textAlign: 'center', lineHeight: '86px', transform: `scale(${p})`, boxShadow: '0 14px 26px -12px rgba(21,23,28,0.55)' }}>{it.text}</div></div>;
    }
    if (it.k === 'seq') { const v = track(it.keys), N = info.seqs?.[it.n] ?? 0, f = Math.round(v * N); if (!f && !it.layer) return null; const m = it.away ? glide(c01((T - secs(it.away)) / 0.7)) : 0; if (m >= 1) return null; return <div key={i} style={{ ...plane(0.6), ...(m ? { translate: `${m * 1500}px ${m * 420}px` } : {}) }}>{part(`${it.n}${String(f).padStart(2, '0')}`)}</div>; }
    if (it.k === 'thing') { // a hand, a phone: slides, tilts, comes and goes
      let x = it.x ?? 0, y = it.y ?? 0, r = it.r ?? 0; for (const q of it.keys ?? []) { const s = secs(q); if (T >= s) { const e = (q.spring ? out : glide)(c01((T - s) / Math.max(0.01, q.dur ?? 0.6))); x = mix(x, q.x ?? x, e); y = mix(y, q.y ?? y, e); r = mix(r, q.r ?? r, e); } }
      const st = last(it.states), sway = it.still ? 0 : 1, f = st?.n ? `${it.n}-${st.n}` : it.n, q = info.rects[it.n];
      return <div key={i} style={{ ...plane(it.d ?? 1.25), ...(it.under ? {} : {}) }}><div style={{ position: 'absolute', inset: 0, transformOrigin: q ? `${(q[0] + q[2]) * 960}px ${(q[1] + q[3]) * 960}px` : '50% 50%', transform: `translate(${(x + sway * 1.6 * Math.sin(T * 1.9)).toFixed(2)}px, ${(y + sway * 2 * Math.sin(T * 1.3 + 1)).toFixed(2)}px) rotate(${(r + sway * 0.12 * Math.sin(T * 1.1)).toFixed(3)}deg)` }}>{part(f)}</div></div>;
    }
    const p = info.people[it.n], who = it.as ?? it.n, seed = hash(it.n); if (!p) return null; // a person
    const mood = last(it.moods)?.m ?? p.moods[0], lip = p.talks ? lipsAt(speaking(lesson, who, T), who, T) : null, talk = smooth((u) => (speaking(lesson, who, u) ? 1 : 0), T, 0.7);
    let mouth = `${it.n}-${mood}-m0`; if (lip && (lip.open ?? 0) >= 0.07) { let j = 0; OPS.forEach((o, q) => { if (Math.abs(o - lip.open) < Math.abs(OPS[j] - lip.open)) j = q; }); mouth = `${it.n}-m${j + 1}${lip.wide < -0.12 ? 'o' : 'e'}`; }
    const bl = blinkAt(T, seed), e = bl > 0.75 ? 2 : bl > 0.25 ? 1 : 0; let body = `${it.n}-body`, bob = 0;
    for (const g of it.seqs ?? []) { const s = secs(g); if (T < s) continue; const N = info.seqs?.[`${it.n}-${g.n}`] ?? 0; if (g.loop && N) { const c = (T - s) * g.loop; body = `${it.n}-${g.n}${String(1 + (Math.floor(c * N) % N)).padStart(2, '0')}`; bob = 13 * Math.abs(Math.sin(2 * Math.PI * c)); continue; } const v = ease((T - s) / (g.dur ?? 0.55)), back = g.back ? ease((T - secs(g.back)) / (g.dur ?? 0.55)) : 0, f = Math.round(N * Math.max(0, v - (T >= (g.back ? secs(g.back) : 1e9) ? back : 0))); body = f > 0 ? `${it.n}-${g.n}${String(f).padStart(2, '0')}` : `${it.n}-body`; }
    const rot = 0.5 * Math.sin(T * 0.62 + seed * 9) + 0.42 * talk * Math.sin(T * 2.1 + seed * 5), dy = 1.1 * Math.sin(T * 1.3 + seed * 6) + 1.5 * talk * Math.sin(T * 2.7 + seed * 3); // calm heads (owner rule)
    return <div key={i} style={{ ...plane(1), ...(bob ? { translate: `0 ${(-bob).toFixed(1)}px` } : {}) }}><div style={{ position: 'absolute', inset: 0, transformOrigin: '50% 100%', transform: `scaleY(${(1 + 0.002 * Math.sin(T * 1.7 + seed * 6)).toFixed(5)})` }}>{part(body)}</div><div style={{ position: 'absolute', inset: 0, transformOrigin: `${p.pivot[0] * 1920}px ${p.pivot[1] * 1920}px`, transform: `translateY(${dy.toFixed(2)}px) rotate(${rot.toFixed(3)}deg)` }}>{part(`${it.n}-head`)}{part(`${it.n}-${mood}-e${e}`)}{part(mouth)}</div></div>;
  };
  const tone = shot.tone, dip = Math.min(1, (frame - a + 1) / 5);
  return (
    <AbsoluteFill style={{ background: C.ink, overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, opacity: shot.fade ? dip : 1, filter: tone === 'flash' ? 'saturate(.62) sepia(.22) brightness(1.06)' : tone === 'dim' ? 'saturate(.86) brightness(.86)' : undefined }}>
        <div style={plane(0.6)}>{part('bg')}</div>
        {shot.items?.map(item)}
      </div>
      <div style={{ position: 'absolute', inset: 0, background: tone === 'flash' ? 'radial-gradient(120% 105% at 50% 46%, transparent 48%, rgba(255,246,228,.55) 100%)' : 'radial-gradient(120% 105% at 50% 46%, transparent 64%, rgba(20,14,8,.26) 100%)' }} />
      {(shot.over ?? []).map((o, i) => {
        const s = cueF(o), e = o.off ? cueF(o.off) : b; if (frame < s || frame >= e) return null;
        const p = spring({ frame: frame - s, fps, config: SPRING.soft }), op = Math.min(1, p * 1.6, (e - frame) / 5);
        if (o.kind === 'term') return <div key={i} style={{ position: 'absolute', ...(o.side === 'right' ? { right: 64 } : { left: 64 }), bottom: 92, opacity: op, transform: `translateX(${(1 - p) * (o.side === 'right' ? 70 : -70)}px)`, background: C.ink, borderRadius: 30, padding: '20px 44px 28px 40px', borderLeft: `16px solid ${C.lime}`, boxShadow: '0 34px 60px -30px rgba(21,23,28,0.65)' }}><div style={{ color: C.lime, fontWeight: 800, fontSize: 104, letterSpacing: '-0.035em', lineHeight: 1.02 }}>{o.text}</div>{o.sub ? <div style={{ color: C.surface, fontWeight: 640, fontSize: 48, letterSpacing: '-0.02em', marginTop: 6 }}>{o.sub}</div> : null}</div>;
        if (o.kind === 'count') { const v = Math.max(1, Math.min(o.total ?? 9, 1 + Math.floor((frame - s) / ((o.every ?? 0.2) * fps)))); return <div key={i} style={{ position: 'absolute', right: 84, top: 92, opacity: op, transform: `translateY(${(1 - p) * -40}px)`, background: C.surface, borderRadius: 34, padding: '18px 46px 26px', boxShadow: '0 34px 60px -30px rgba(21,23,28,0.6)', textAlign: 'center' }}><div style={{ fontSize: 170, fontWeight: 800, letterSpacing: '-0.05em', lineHeight: 1, color: C.ink, fontVariantNumeric: 'tabular-nums' }}>{v}</div><div style={{ fontSize: 44, fontWeight: 660, letterSpacing: '-0.02em', color: C.inkSoft }}>{o.text}</div></div>; }
        return <div key={i} style={{ position: 'absolute', ...(o.side === 'left' ? { left: 64, bottom: 100 } : { right: 44, top: 36 }), opacity: op, transform: `scale(${0.9 + 0.1 * p})`, display: 'flex', alignItems: 'center', gap: 14, background: C.surface, color: C.ink, borderRadius: 22, padding: '16px 40px 20px', fontSize: 56, fontWeight: 690, letterSpacing: '-0.02em', boxShadow: '0 18px 36px -20px rgba(21,23,28,0.5)' }}>{o.kind === 'clock' ? <Icon name="clock" size={52} strokeWidth={2.2} /> : null}{o.text}</div>;
      })}
    </AbsoluteFill>
  );
};
