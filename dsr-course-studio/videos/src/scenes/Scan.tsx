import React from 'react';
import { Easing, interpolate } from 'remotion';
import { C, FONT } from '../brand';
import { useLayout } from '../context';
import type { Scene } from '../types';
import { RED, Tick, Kicker, clamp, useCue } from './Counter';

// Scanning at the till (course 4): scanner close-up with the POS list,
// look-alike items, a damaged barcode, the trolley's bottom tray, the scan
// path and a barcode recap.

const MONO = 'ui-monospace, Menlo, monospace';
const num = (s: string) => parseFloat(s.replace(/[^\d.]/g, '')) || 0;
const inr = (n: number) => `₹${n.toLocaleString('en-IN')}`;

// bars for a barcode drawn from its digits (looks right, not a real encoding)
const bars = (code: string) => {
  const out: { x: number; w: number }[] = [];
  let x = 0;
  const pat = `101${code}01010${code.split('').reverse().join('')}101`;
  for (let i = 0; i < pat.length; i++) {
    const d = Number(pat[i]) || 0;
    const w = 1 + (d % 3);
    if (i % 2 === 0) out.push({ x, w });
    x += w + 1 + ((d + i) % 2);
  }
  return { out, total: x };
};

const Barcode: React.FC<{ code: string; x: number; y: number; w: number; h: number; color?: string }> = ({ code, x, y, w, h, color = C.ink }) => {
  const { out, total } = bars(code);
  const k = w / total;
  return <g>{out.map((b, i) => <rect key={i} x={x + b.x * k} y={y} width={b.w * k} height={h} fill={color} />)}</g>;
};

// ---------- scanbeam

const PACK: Record<string, { c: string; w: number; h: number }> = {
  chai: { c: '#7FB069', w: 150, h: 110 },
  tooth: { c: '#4C8DF6', w: 220, h: 70 },
  biscuit: { c: '#B07D56', w: 180, h: 100 },
};
const packOf = (name: string) => (/chai/i.test(name) ? PACK.chai : /tooth/i.test(name) ? PACK.tooth : PACK.biscuit);

export const ScanBeam: React.FC<{ scene: Extract<Scene, { type: 'scanbeam' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const fs = scene.scans.map((s, i) => cue(s, 30 + i * 30));
  const fixF = cue(scene.fix);
  const fixed = frame >= fixF;
  // which scan is crossing the glass now
  // a duplicate scan is the same item beeping again, so it does not cross the glass on its own
  const cur = fs.reduce((a, f, i) => (!scene.scans[i].dup && frame >= f - 12 ? i : a), -1);
  const t = cur >= 0 ? interpolate(frame - fs[cur], [-12, 18], [0, 1], clamp) : 0;
  const s0 = cur >= 0 ? scene.scans[cur] : null;
  const bi = fs.reduce((a, f, i) => (scene.scans[i].beep !== false && frame >= f ? i : a), -1);
  const beeped = bi >= 0 && frame < fs[bi] + 22;
  const beepP = beeped ? interpolate(frame - fs[bi], [0, 16], [0, 1], clamp) : 0;
  const missF = scene.scans.map((s, i) => (s.beep === false ? fs[i] : Infinity));
  const missOn = scene.scans.some((s, i) => s.beep === false && frame >= fs[i] && frame < (fs[i + 1] ?? Infinity));

  const art = (
    <svg viewBox="0 0 600 520" style={{ width: '100%', height: '100%', display: 'block' }}>
      <rect x={10} y={110} width={580} height={400} rx={26} fill="#ECE7DD" stroke="#CFC6B5" strokeWidth={4} />
      {/* tower at the back */}
      <rect x={220} y={30} width={160} height={110} rx={18} fill="#3A3D45" />
      <rect x={244} y={50} width={112} height={60} rx={10} fill={RED} opacity={0.5 + 0.3 * Math.sin(frame / 5)} />
      {/* glass */}
      <rect x={150} y={230} width={300} height={170} rx={16} fill="#24262B" />
      {[[-1, -1], [1, -1], [0, 1]].map(([a, b], i) => <line key={i} x1={300 - 120 * a} y1={315 - 60 * b} x2={300 + 120 * a} y2={315 + 60 * b} stroke={RED} strokeWidth={3} opacity={0.75} />)}
      <line x1={180} y1={315} x2={420} y2={315} stroke={RED} strokeWidth={3} opacity={0.75} />
      {/* item crossing */}
      {s0 && t > 0 && t < 1 ? (() => {
        const pk = packOf(s0.name);
        const cx = interpolate(t, [0, 1], [-120, 720]);
        return (
          <g transform={`translate(${cx} 315)`}>
            <rect x={-pk.w / 2} y={-pk.h / 2} width={pk.w} height={pk.h} rx={10} fill={pk.c} stroke="rgba(21,23,28,0.3)" strokeWidth={3} />
            <rect x={-pk.w / 2 + 14} y={-pk.h / 2 + 12} width={pk.w * 0.5} height={14} rx={4} fill="rgba(255,255,255,0.75)" />
            <rect x={pk.w / 2 - 74} y={pk.h / 2 - 44} width={60} height={34} rx={3} fill={C.surface} />
            <Barcode code="8901234567890" x={pk.w / 2 - 70} y={pk.h / 2 - 41} w={52} h={28} />
          </g>
        );
      })() : null}
      {/* beep */}
      {beepP > 0 && beepP < 1 ? [0, 1, 2].map((i) => (
        <circle key={i} cx={300} cy={85} r={70 + i * 34 + beepP * 40} fill="none" stroke={C.lime} strokeWidth={8 - i * 2} opacity={(1 - beepP) * (1 - i * 0.25)} />
      )) : null}
      {beeped ? (
        <g transform="translate(300 85)"><rect x={-74} y={-30} width={148} height={60} rx={30} fill={C.lime} stroke={C.ink} strokeWidth={3} /><text y={12} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={32} fill={C.ink}>BEEP</text></g>
      ) : null}
      {s0 && s0.beep === false && frame >= fs[cur] && frame < fs[cur] + 40 ? (
        <g transform="translate(300 85)"><rect x={-110} y={-30} width={220} height={60} rx={30} fill="#5A5C66" /><text y={11} textAnchor="middle" fontFamily={FONT} fontWeight={780} fontSize={28} fill={C.surface}>Beep nahi ✕</text></g>
      ) : null}
    </svg>
  );

  // rows: every beeped scan
  const rows = scene.scans.map((s, i) => ({ s, i })).filter(({ s, i }) => s.beep !== false && frame >= fs[i]);
  const total = rows.reduce((a, { s }) => a + (s.dup && fixed ? 0 : num(s.price)), 0);
  const H = R ? 470 : 560;
  const screen = (
    <div style={{ width: R ? 940 : 820, height: H, background: C.ink, borderRadius: 26, padding: 16, flexShrink: 0, boxShadow: '0 40px 70px -40px rgba(21,23,28,0.6)' }}>
      <div style={{ position: 'relative', height: '100%', background: '#1F2633', borderRadius: 14, overflow: 'hidden', color: C.surface, display: 'flex', flexDirection: 'column' }}>
        <div style={{ height: 58, display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 24px', background: '#2B3445', fontSize: 26, fontWeight: 720 }}>
          <span style={{ display: 'flex', alignItems: 'center', gap: 12 }}><span style={{ width: 22, height: 22, borderRadius: 6, background: C.lime }} />{scene.counter}</span>
          <span style={{ color: '#B9C3D3' }}>Total {inr(total)}</span>
        </div>
        <div style={{ display: 'flex', padding: '12px 24px 6px', fontSize: 20, fontWeight: 720, color: '#8E9AAD', letterSpacing: '0.08em' }}>
          {['ITEM', 'QTY', 'PRICE'].map((h, j) => {
            const ck = scene.checks?.[j];
            const on = ck && frame >= cue(ck);
            return <span key={h} style={{ flex: j === 0 ? 1 : undefined, width: j === 0 ? undefined : j === 1 ? 110 : 130, textAlign: j === 0 ? 'left' : 'right', color: on ? C.lime : undefined }}>{h}</span>;
          })}
        </div>
        <div style={{ flex: 1, padding: '0 24px' }}>
          {rows.map(({ s, i }) => {
            const p = pop(fs[i], 'snappy');
            const bad = s.dup && !fixed;
            const gone = s.dup && fixed ? interpolate(frame - fixF, [0, 14], [1, 0], clamp) : 1;
            const qty1 = !s.dup && fixed && scene.scans.some((x) => x.dup && x.name === s.name);
            return (
              <div key={i} style={{ position: 'relative', display: 'flex', alignItems: 'center', height: (R ? 62 : 66) * gone, overflow: 'hidden', borderBottom: '2px solid rgba(255,255,255,0.1)', fontSize: R ? 31 : 32, fontWeight: 700, background: bad ? 'rgba(229,72,77,0.25)' : 'transparent', transform: `translateX(${(1 - p) * 30}px)`, opacity: Math.min(1, p * 2) * gone }}>
                <span style={{ flex: 1 }}>{s.name}</span>
                <span style={{ width: 110, textAlign: 'right' }}>{qty1 ? <span style={{ background: C.lime, color: C.ink, borderRadius: 999, padding: '2px 12px', fontWeight: 820 }}>1 ✓</span> : 1}</span>
                <span style={{ width: 130, textAlign: 'right' }}>{s.price}</span>
                {bad ? <span style={{ position: 'absolute', right: 140, background: RED, color: C.surface, borderRadius: 999, padding: '2px 14px', fontSize: 22, fontWeight: 800 }}>Do baar?</span> : null}
                {s.dup && fixed ? <div style={{ position: 'absolute', left: 0, right: 0, top: '50%', height: 4, background: RED }} /> : null}
              </div>
            );
          })}
          {missOn ? (
            <div style={{ display: 'flex', alignItems: 'center', gap: 12, height: 60, fontSize: R ? 28 : 30, fontWeight: 720, color: '#F0C24B' }}>
              <span style={{ width: 34, height: 34, borderRadius: '50%', border: '3px solid #F0C24B', display: 'grid', placeItems: 'center', fontWeight: 850 }}>?</span>
              Item add hua?
            </div>
          ) : null}
        </div>
        {scene.checks ? (
          <div style={{ display: 'flex', gap: 12, padding: '12px 20px', background: '#2B3445' }}>
            <span style={{ fontSize: 24, fontWeight: 700, color: '#B9C3D3', alignSelf: 'center' }}>Screen dekhiye:</span>
            {scene.checks.map((c, j) => {
              const f = cue(c);
              const p = frame >= f ? pop(f, 'snappy') : 0;
              return (
                <span key={j} style={{ display: 'flex', alignItems: 'center', gap: 8, borderRadius: 999, padding: '6px 16px 6px 8px', background: p > 0 ? C.lime : 'rgba(255,255,255,0.08)', color: p > 0 ? C.ink : '#8E9AAD', fontSize: 24, fontWeight: 780 }}>
                  <Tick size={30} on={p} />{c.text}
                </span>
              );
            })}
          </div>
        ) : null}
      </div>
    </div>
  );
  void missF; void fps;
  return (
    <div style={{ width: '100%', fontFamily: FONT, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'center', gap: R ? 18 : 40 }}>
      <div style={{ width: R ? 560 : 720, height: (R ? 560 : 720) * (520 / 600), flexShrink: 0 }}>{art}</div>
      {screen}
    </div>
  );
};

// ---------- skusplit

const Cup: React.FC<{ color: string; label: string }> = ({ color, label }) => (
  <svg viewBox="0 0 180 190" style={{ width: '100%', height: '100%' }}>
    <ellipse cx={90} cy={30} rx={74} ry={18} fill={color} stroke={C.ink} strokeWidth={4} />
    <path d="M18 34 L34 168 Q90 184 146 168 L162 34 Q90 54 18 34 Z" fill="#FBFAF6" stroke={C.ink} strokeWidth={4} />
    <path d="M28 86 Q90 102 152 86 L146 128 Q90 142 34 128 Z" fill={color} />
    <text x={90} y={120} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={20} fill={C.ink}>{label}</text>
  </svg>
);

export const SkuSplit: React.FC<{ scene: Extract<Scene, { type: 'skusplit' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const sameF = cue(scene.same), diffF = cue(scene.diff), qtyF = cue(scene.qty), wrongF = cue(scene.wrong), rightF = cue(scene.right), stockF = cue(scene.stock);
  const price = num(scene.price);
  const groups: { name: string; n: number }[] = [];
  scene.items.forEach((it) => { const g = groups.find((x) => x.name === it.name); if (g) g.n++; else groups.push({ name: it.name, n: 1 }); });
  const all = scene.items.length;
  const card = (kind: 'wrong' | 'right', f: number) => {
    const p = pop(f, 'soft');
    if (frame < f) return <div style={{ flex: 1 }} />;
    const ok = kind === 'right';
    const lines = ok ? groups.map((g) => ({ t: `${g.name} yogurt`, n: g.n })) : [{ t: `${scene.items[0].name} yogurt`, n: all }];
    const st = frame >= stockF;
    return (
      <div style={{ flex: 1, background: C.surface, border: `3px solid ${ok ? C.ink : RED}`, borderRadius: 24, padding: R ? '16px 22px' : '18px 26px', opacity: Math.min(1, p * 1.5), transform: `translateY(${(1 - p) * 30}px)` }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginBottom: 8 }}>
          <span style={{ background: ok ? C.lime : RED, color: ok ? C.ink : C.surface, borderRadius: 999, padding: '4px 16px', fontSize: R ? 24 : 26, fontWeight: 820 }}>{ok ? '✓ Sahi' : '✕ Galat'}</span>
          <span style={{ fontSize: R ? 24 : 26, fontWeight: 680, color: C.muted }}>{ok ? 'Har item alag scan' : `1 scan × ${all}`}</span>
        </div>
        {lines.map((ln, i) => (
          <div key={i} style={{ display: 'flex', fontSize: R ? 30 : 32, fontWeight: 720, padding: '6px 0', borderBottom: `2px dashed ${C.border}` }}>
            <span style={{ flex: 1 }}>{ln.t}</span><span style={{ width: 80, textAlign: 'right', color: C.muted }}>× {ln.n}</span><span style={{ width: 120, textAlign: 'right' }}>{inr(price * ln.n)}</span>
          </div>
        ))}
        <div style={{ marginTop: 10, display: 'flex', alignItems: 'center', gap: 10, fontSize: R ? 26 : 28, fontWeight: 760, color: ok ? '#2F6B1E' : RED, opacity: st ? 1 : 0, transform: `scale(${st ? 0.9 + 0.1 * pop(stockF, 'snappy') : 0.9})`, transformOrigin: 'left center' }}>
          {ok ? <Tick size={34} on={1} /> : <span style={{ width: 34, height: 34, borderRadius: '50%', background: RED, color: C.surface, display: 'grid', placeItems: 'center', fontWeight: 850, fontSize: 22 }}>✕</span>}
          {ok ? 'Stock record sahi' : `Stock: ${groups.map((g) => g.name).join(' aur ')} dono galat`}
        </div>
      </div>
    );
  };
  const qp = pop(qtyF, 'snappy');
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', alignItems: 'stretch', gap: R ? 18 : 16 }}>
      <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'flex-end', gap: R ? 30 : 40 }}>
        {scene.items.map((it, i) => {
          const ip = pop(4 + i * 5, 'soft');
          const sp = pop(sameF + i * 3, 'snappy');
          const dOn = frame >= diffF;
          const differs = scene.items.some((x) => x.name !== it.name);
          return (
            <React.Fragment key={i}>
              {i > 0 && dOn && it.name !== scene.items[i - 1].name ? <span style={{ fontSize: R ? 72 : 80, fontWeight: 820, color: RED, alignSelf: 'center', opacity: pop(diffF, 'snappy') }}>≠</span> : null}
              <div style={{ width: R ? 240 : 200, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8, opacity: Math.min(1, ip * 1.5), transform: `translateY(${(1 - ip) * 40}px)` }}>
                <div style={{ width: R ? 200 : 170, height: R ? 210 : 180 }}><Cup color={it.color} label={it.name} /></div>
                <div style={{ fontFamily: MONO, fontSize: R ? 24 : 22, fontWeight: 700, padding: '2px 10px', borderRadius: 8, background: dOn && differs ? (it.name === scene.items[0].name ? 'rgba(231,163,180,0.35)' : 'rgba(240,194,75,0.4)') : 'transparent', border: `2px solid ${dOn && differs ? C.ink : 'transparent'}` }}>{it.code}</div>
                <div style={{ background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 10, padding: '2px 16px', fontSize: R ? 32 : 30, fontWeight: 820, opacity: frame >= sameF ? 1 : 0, transform: `scale(${0.7 + 0.3 * sp})` }}>{scene.price}</div>
              </div>
            </React.Fragment>
          );
        })}
      </div>
      {scene.qty ? (
        <div style={{ alignSelf: 'center', display: 'flex', alignItems: 'center', gap: 14, background: C.ink, color: C.surface, borderRadius: 999, padding: '8px 24px 8px 10px', fontSize: R ? 28 : 30, fontWeight: 740, opacity: frame >= qtyF ? 1 : 0, transform: `scale(${0.8 + 0.2 * qp})` }}>
          <span style={{ background: C.lime, color: C.ink, borderRadius: 999, padding: '2px 14px', fontWeight: 840 }}>Qty ×</span>{scene.qty.text}
        </div>
      ) : null}
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 14 : 28 }}>
        {card('wrong', wrongF)}
        {card('right', rightF)}
      </div>
    </div>
  );
};

// ---------- barcodefix

export const BarcodeFix: React.FC<{ scene: Extract<Scene, { type: 'barcodefix' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const failF = cue(scene.fail, 20), typeF = cue(scene.type_, 120), foundF = cue(scene.found, 200), fbF = cue(scene.fallback);
  const sweep = frame < failF ? interpolate(frame, [0, Math.max(1, failF)], [0, 1], clamp) : 1;
  const typed = Math.floor(interpolate(frame, [typeF + 6, Math.min(foundF - 4, typeF + 6 + scene.code.length * 4)], [0, scene.code.length], clamp));
  const fp = pop(failF, 'pop');
  const hl = frame >= typeF ? pop(typeF, 'snappy') : 0;
  const digits = `${scene.code[0]}  ${scene.code.slice(1, 7)}  ${scene.code.slice(7)}`;
  const label = (
    <svg viewBox="0 0 620 440" style={{ width: '100%', height: '100%', display: 'block' }}>
      <g transform="rotate(-3 310 220)">
        <path d="M40 60 L560 44 L586 380 L64 400 Z" fill={C.surface} stroke={C.borderStrong} strokeWidth={3} />
        <g clipPath="url(#bfc)">
          <Barcode code={scene.code} x={96} y={80} w={430} h={220} />
        </g>
        <defs><clipPath id="bfc"><path d="M40 60 L560 44 L586 380 L64 400 Z" /></clipPath></defs>
        {/* crease and torn patch */}
        <path d="M250 50 Q280 200 236 396" stroke="#B9BBC2" strokeWidth={10} fill="none" opacity={0.9} />
        <path d="M250 50 Q280 200 236 396" stroke={C.surface} strokeWidth={4} fill="none" />
        <path d="M380 120 L470 104 L486 190 L402 214 Z" fill="#E8E4DA" opacity={0.95} />
        <text x={315} y={360} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={40} letterSpacing={4} fill={C.ink}>{digits}</text>
        {hl > 0 ? <rect x={80} y={318} width={470} height={58} rx={10} fill="rgba(197,248,42,0.35)" stroke={C.ink} strokeWidth={4} opacity={hl} /> : null}
      </g>
      {frame < failF + 30 ? <line x1={40 + sweep * 0} y1={80 + sweep * 240} x2={590} y2={64 + sweep * 240} stroke={RED} strokeWidth={6} opacity={0.8} /> : null}
      {frame >= failF ? (
        <g transform={`translate(310 210) scale(${0.7 + 0.3 * fp})`} opacity={frame < typeF ? 1 : 0.0}>
          <rect x={-170} y={-38} width={340} height={76} rx={38} fill={RED} stroke={C.ink} strokeWidth={3} />
          <text y={13} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={34} fill={C.surface}>✕ Scan nahi hua</text>
        </g>
      ) : null}
    </svg>
  );
  const donts = scene.donts.map((d, i) => {
    const f = cue(d, 40 + i * 30);
    const p = pop(f, 'snappy');
    const st = interpolate(frame - f, [8, 18], [0, 1], clamp);
    return frame >= f ? (
      <div key={i} style={{ flex: R ? 1 : undefined, position: 'relative', display: 'flex', alignItems: 'center', gap: 12, background: '#FBEDEC', border: `2px solid ${RED}`, borderRadius: 16, padding: R ? '12px 16px' : '14px 20px', fontSize: R ? 28 : 32, fontWeight: 720, color: '#8A2B2E', opacity: Math.min(1, p * 2), transform: `translateX(${(1 - p) * 20}px)` }}>
        <span style={{ width: 36, height: 36, borderRadius: '50%', background: RED, color: C.surface, display: 'grid', placeItems: 'center', fontSize: 22, fontWeight: 850, flexShrink: 0 }}>✕</span>
        <span style={{ position: 'relative' }}>{d.text}<span style={{ position: 'absolute', left: 0, top: '54%', height: 4, width: `${st * 100}%`, background: RED }} /></span>
      </div>
    ) : null;
  });
  const fdp = pop(foundF, 'snappy'), fbp = pop(fbF, 'snappy');
  const field = frame >= typeF ? (
    <div style={{ background: '#1F2633', color: C.surface, borderRadius: 18, padding: R ? '14px 18px' : '16px 22px' }}>
      <div style={{ fontSize: 20, fontWeight: 720, color: '#8E9AAD', letterSpacing: '0.08em' }}>BARCODE NUMBER</div>
      <div style={{ fontFamily: MONO, fontSize: R ? 40 : 44, fontWeight: 700, letterSpacing: '0.06em', marginTop: 4 }}>{scene.code.slice(0, typed)}{typed < scene.code.length && Math.floor(frame / 8) % 2 ? '|' : ''}</div>
      {frame >= foundF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginTop: 10, fontSize: R ? 28 : 30, fontWeight: 760, color: C.lime, opacity: fdp }}>
          <Tick size={34} on={fdp} />Item mila: {scene.found.text}
        </div>
      ) : null}
    </div>
  ) : null;
  const fb = scene.fallback && frame >= fbF ? (
    <div style={{ display: 'flex', alignItems: 'center', gap: 12, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 22px', fontSize: R ? 27 : 29, fontWeight: 760, alignSelf: 'flex-start', opacity: fbp, transform: `scale(${0.85 + 0.15 * fbp})`, transformOrigin: 'left center' }}>↳ {scene.fallback.text}</div>
  ) : null;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'stretch' : 'center', gap: R ? 18 : 44 }}>
      <div style={{ width: R ? 760 : 760, height: (R ? 760 : 760) * (440 / 620), flexShrink: 0, alignSelf: 'center' }}>{label}</div>
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: R ? 14 : 18 }}>
        <div style={{ display: 'flex', flexDirection: R ? 'row' : 'column', gap: R ? 12 : 14 }}>{donts}</div>
        {field}
        {fb}
      </div>
    </div>
  );
};

// ---------- trolleyscan

export const TrolleyScan: React.FC<{ scene: Extract<Scene, { type: 'trolleyscan' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const swF = cue(scene.sweep, 20), missF = cue(scene.miss, 90), askF = cue(scene.ask), doneF = cue(scene.done);
  const sy = interpolate(frame, [swF, missF], [40, 430], { ...clamp, easing: Easing.inOut(Easing.quad) });
  const basket = [
    { x: 150, y: 100, w: 90, h: 120, c: '#E9B949' },
    { x: 250, y: 120, w: 80, h: 100, c: '#9DB4CF' },
    { x: 340, y: 140, w: 120, h: 80, c: '#B9D3C2' },
    { x: 470, y: 110, w: 60, h: 110, c: '#C9785B' },
  ];
  const done = frame >= doneF;
  const missOn = frame >= missF;
  const mp = pop(missF, 'pop'), ap = pop(askF, 'soft'), dp = pop(doneF, 'snappy');
  const art = (
    <svg viewBox="0 0 700 540" style={{ width: '100%', height: '100%', display: 'block' }}>
      <rect x={0} y={500} width={700} height={40} fill="#E4E7E1" />
      {basket.map((b, i) => (
        <g key={i}>
          <rect x={b.x} y={b.y} width={b.w} height={b.h} rx={8} fill={b.c} stroke="rgba(21,23,28,0.25)" strokeWidth={2} />
          {sy > b.y + b.h / 2 ? <g transform={`translate(${b.x + b.w - 6} ${b.y + 8})`}><circle r={18} fill={C.lime} stroke={C.ink} strokeWidth={3} /><path d="M-8 0 L-2 6 L9 -6" fill="none" stroke={C.ink} strokeWidth={4} strokeLinecap="round" /></g> : null}
        </g>
      ))}
      {/* lower tray: water pack + atta */}
      <rect x={190} y={360} width={150} height={86} rx={12} fill="#CFE6F2" stroke="#8FB7CC" strokeWidth={3} />
      {[0, 1, 2].map((i) => <rect key={i} x={202 + i * 46} y={344} width={30} height={20} rx={6} fill="#4C8DF6" />)}
      <path d="M370 446 L376 356 Q426 336 478 356 L484 446 Z" fill="#EFE2C2" stroke="#C9B27A" strokeWidth={3} />
      <rect x={384} y={380} width={88} height={30} rx={4} fill="#C9785B" />
      <text x={428} y={403} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={20} fill={C.surface}>ATTA</text>
      {/* trolley frame */}
      <g stroke="#7E8189" strokeWidth={12} strokeLinecap="round" strokeLinejoin="round" fill="none">
        <path d="M40 60 L100 60 L150 450 L560 450 L610 90 L120 90" />
        <path d="M130 230 L590 230 M250 90 L240 450 M380 90 L376 450 M500 90 L496 450" strokeWidth={6} />
      </g>
      <circle cx={190} cy={500} r={28} fill={C.inkSoft} />
      <circle cx={520} cy={500} r={28} fill={C.inkSoft} />
      {/* scan line */}
      {frame >= swF && frame < missF + 10 ? <g><rect x={20} y={sy - 3} width={660} height={6} rx={3} fill={RED} opacity={0.85} /><rect x={20} y={sy - 18} width={660} height={36} fill={RED} opacity={0.12} /></g> : null}
      {missOn ? <ellipse cx={337} cy={400} rx={200} ry={84} fill="none" stroke={done ? C.lime : RED} strokeWidth={10} strokeDasharray="24 14" opacity={Math.min(1, mp)} /> : null}
    </svg>
  );
  const tag = missOn ? (
    <div style={{ position: 'absolute', left: '50%', bottom: R ? 6 : 10, transform: `translateX(-50%) scale(${0.7 + 0.3 * (done ? dp : mp)})`, background: done ? C.lime : RED, color: done ? C.ink : C.surface, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '8px 24px', fontSize: R ? 30 : 32, fontWeight: 800, whiteSpace: 'nowrap' }}>{done ? '✓ Bill ho gaya' : `✕ ${scene.miss.text}`}</div>
  ) : null;
  const ask = scene.ask && frame >= askF ? (
    <div style={{ position: 'relative', background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 28, padding: R ? '22px 26px' : '28px 32px', boxShadow: '0 30px 60px -36px rgba(21,23,28,0.55)', opacity: Math.min(1, ap * 1.5), transform: `translateY(${(1 - ap) * 30}px)` }}>
      <div style={{ fontSize: R ? 24 : 26, fontWeight: 720, color: C.muted, letterSpacing: '0.06em', marginBottom: 8 }}>VINAMRATA SE POOCHIYE</div>
      <div style={{ fontSize: R ? 40 : 44, fontWeight: 780, letterSpacing: '-0.02em', lineHeight: 1.2 }}>“{scene.ask.text}”</div>
    </div>
  ) : null;
  void fps;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'center', gap: R ? 20 : 50 }}>
      <div style={{ position: 'relative', width: R ? 780 : 760, height: (R ? 780 : 760) * (540 / 700), flexShrink: 0 }}>
        {art}
        {tag}
      </div>
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 20, width: R ? '100%' : undefined }}>
        <Kicker text="Poora order dekhiye" p={pop(4, 'snappy')} size={R ? 30 : 32} />
        {ask}
      </div>
    </div>
  );
};

// ---------- scanpath

type Pt = [number, number];
const along = (pts: Pt[], t: number): Pt => {
  const seg = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]));
  const tot = seg.reduce((a, b) => a + b, 0);
  let d = Math.max(0, Math.min(1, t)) * tot;
  for (let i = 0; i < seg.length; i++) {
    if (d <= seg[i]) { const k = seg[i] ? d / seg[i] : 0; return [pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k]; }
    d -= seg[i];
  }
  return pts[pts.length - 1];
};

export const ScanPath: React.FC<{ scene: Extract<Scene, { type: 'scanpath' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const badF = cue(scene.bad, 20), goodF = cue(scene.good, 120), wipeF = cue(scene.wipe);
  const lane = (kind: 'bad' | 'good', f: number) => {
    const bad = kind === 'bad';
    const sc = bad ? scene.bad : scene.good;
    const pts: Pt[] = bad
      ? [[90, 110], [470, 110], [470, 40], [300, 40], [300, 110], [470, 110], [470, 180], [430, 180], [470, 110], [820, 110]]
      : [[90, 110], [820, 110]];
    const dur = (bad ? 3.2 : 1.6) * fps;
    const t = interpolate(frame - f, [0, dur], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
    const [x, y] = along(pts, t);
    const on = frame >= f;
    const tone = bad ? RED : '#3E8F2A';
    const p = pop(f - 6, 'soft');
    const path = `M${pts.map((q) => q.join(' ')).join(' L')}`;
    return (
      <div style={{ position: 'relative', background: C.surface, border: `3px solid ${on ? (bad ? RED : C.ink) : C.borderStrong}`, borderRadius: 24, padding: R ? '10px 14px' : '12px 18px', opacity: on ? 1 : 0.35, transform: `translateY(${(1 - p) * 20}px)` }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginBottom: 4 }}>
          <span style={{ background: bad ? RED : C.lime, color: bad ? C.surface : C.ink, borderRadius: 999, padding: '3px 16px', fontSize: R ? 26 : 28, fontWeight: 820 }}>{bad ? '✕' : '✓'} {sc.label}</span>
          {sc.notes.map((n, i) => (on && t > (i + 1) / (sc.notes.length + 1) ? <span key={i} style={{ fontSize: R ? 22 : 24, fontWeight: 700, color: bad ? '#8A2B2E' : C.inkSoft, background: bad ? '#FBEDEC' : 'rgba(197,248,42,0.3)', borderRadius: 999, padding: '3px 12px' }}>{n}</span> : null))}
        </div>
        <svg viewBox="0 0 900 200" style={{ width: '100%', display: 'block' }}>
          <rect x={20} y={70} width={380} height={80} rx={10} fill="#2F3238" />
          {Array.from({ length: 14 }, (_, i) => <rect key={i} x={30 + i * 27} y={74} width={3} height={72} fill="#4A4D55" />)}
          <text x={210} y={182} textAnchor="middle" fontFamily={FONT} fontWeight={720} fontSize={22} fill={C.muted}>BELT</text>
          <rect x={420} y={60} width={100} height={100} rx={12} fill="#24262B" />
          <line x1={440} y1={110} x2={500} y2={110} stroke={RED} strokeWidth={3} />
          <line x1={470} y1={80} x2={470} y2={140} stroke={RED} strokeWidth={3} />
          <text x={470} y={185} textAnchor="middle" fontFamily={FONT} fontWeight={720} fontSize={22} fill={C.muted}>SCANNER</text>
          <rect x={560} y={60} width={320} height={100} rx={12} fill="#EFE6D3" stroke="#BFAF94" strokeWidth={2} />
          <text x={720} y={185} textAnchor="middle" fontFamily={FONT} fontWeight={720} fontSize={22} fill={C.muted}>BAGGING</text>
          {on ? <path d={path} fill="none" stroke={tone} strokeWidth={5} strokeDasharray="12 9" strokeLinecap="round" strokeLinejoin="round" opacity={0.85} pathLength={1} /> : null}
          {on ? (
            <g transform={`translate(${x} ${y})`}>
              <rect x={-30} y={-24} width={60} height={48} rx={8} fill="#E9B949" stroke={C.ink} strokeWidth={3} />
              <rect x={bad && t < 0.62 ? -26 : 12} y={-14} width={14} height={28} fill={C.surface} />
              {Array.from({ length: 4 }, (_, i) => <rect key={i} x={(bad && t < 0.62 ? -24 : 14) + i * 3} y={-12} width={1.6} height={24} fill={C.ink} />)}
              {bad && t > 0.3 && t < 0.62 ? <text x={0} y={-34} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={30} fill={RED}>?</text> : null}
            </g>
          ) : null}
        </svg>
      </div>
    );
  };
  const wp = interpolate(frame - wipeF, [0, 26], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
  const wipeOn = scene.wipe && frame >= wipeF;
  const wpop = pop(wipeF, 'soft');
  const wipe = wipeOn ? (
    <div style={{ width: R ? '100%' : 420, display: 'flex', flexDirection: R ? 'row' : 'column', alignItems: 'center', gap: 16, background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 24, padding: R ? '14px 20px' : '22px', opacity: Math.min(1, wpop * 1.5), transform: `translateY(${(1 - wpop) * 30}px)` }}>
      <svg viewBox="0 0 260 180" style={{ width: R ? 230 : 300, flexShrink: 0 }}>
        <rect x={10} y={10} width={240} height={160} rx={18} fill="#24262B" />
        <line x1={40} y1={90} x2={220} y2={90} stroke={RED} strokeWidth={3} />
        <line x1={130} y1={30} x2={130} y2={150} stroke={RED} strokeWidth={3} />
        {[[60, 50, 22], [170, 60, 18], [110, 120, 26], [200, 130, 16], [80, 140, 14]].map(([cx, cy, r], i) => (
          <circle key={i} cx={cx} cy={cy} r={r} fill="#C9B79A" opacity={0.75 * (cx > 10 + wp * 260 ? 1 : 0)} />
        ))}
        <rect x={-50 + wp * 280} y={4} width={44} height={172} rx={12} fill={C.lime} stroke={C.ink} strokeWidth={3} opacity={wp > 0 && wp < 1 ? 1 : 0} />
      </svg>
      <div style={{ fontSize: R ? 30 : 32, fontWeight: 760, lineHeight: 1.2 }}>
        <div style={{ fontSize: R ? 22 : 22, fontWeight: 720, color: C.muted, letterSpacing: '0.08em' }}>SCANNER GLASS</div>
        {scene.wipe!.text}
      </div>
    </div>
  ) : null;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'stretch' : 'center', gap: R ? 16 : 34 }}>
      <div style={{ flex: R ? undefined : 'none', width: R ? undefined : 1040, display: 'flex', flexDirection: 'column', gap: R ? 14 : 16 }}>
        {lane('bad', badF)}
        {lane('good', goodF)}
      </div>
      {wipe ?? (!R ? <div style={{ width: 420 }} /> : null)}
    </div>
  );
};

// ---------- barcoderecap

export const BarcodeRecap: React.FC<{ scene: Extract<Scene, { type: 'barcoderecap' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const fs = scene.items.map((it, i) => cue(it, 20 + i * 30));
  const swF = cue(scene.sweep, 200);
  const sw = interpolate(frame - swF, [0, 22], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
  const ok = frame >= swF + 22;
  const bp = pop(swF + 22, 'pop');
  const k = pop(0, 'soft');
  const W = R ? 900 : 1320;
  return (
    <div style={{ position: 'relative', width: W, fontFamily: FONT, color: C.ink, background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 32, padding: R ? '40px 40px 34px' : '40px 56px 34px', boxShadow: '0 40px 80px -46px rgba(21,23,28,0.5)', opacity: Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 40}px)` }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 18 }}>
        <span style={{ fontSize: R ? 28 : 28, fontWeight: 760, letterSpacing: '0.14em', color: C.muted }}>YAAD RAKHIYE</span>
        <span style={{ background: ok ? C.lime : C.sunken, border: `3px solid ${ok ? C.ink : C.borderStrong}`, borderRadius: 999, padding: '6px 22px', fontSize: R ? 30 : 32, fontWeight: 820, transform: `scale(${ok ? 0.85 + 0.15 * bp : 1})`, color: ok ? C.ink : C.mutedSoft }}>{ok ? `✓ ${scene.badge}` : scene.badge}</span>
      </div>
      <div style={{ position: 'relative', height: R ? 200 : 210 }}>
        <svg viewBox="0 0 1000 200" preserveAspectRatio="none" style={{ width: '100%', height: '100%', display: 'block' }}>
          <Barcode code="8901234567890" x={0} y={0} w={1000} h={200} />
        </svg>
        {frame >= swF && sw < 1 ? <div style={{ position: 'absolute', top: -10, bottom: -10, left: `${sw * 100}%`, width: 8, marginLeft: -4, background: RED, boxShadow: `0 0 24px 8px rgba(229,72,77,0.5)` }} /> : null}
        {ok ? <div style={{ position: 'absolute', inset: 0, background: 'rgba(197,248,42,0.25)', opacity: 1 - Math.min(1, (frame - swF - 22) / 30) * 0.6 }} /> : null}
      </div>
      <div style={{ display: 'grid', gridTemplateColumns: R ? '1fr 1fr' : 'repeat(4, 1fr)', gap: R ? '14px 18px' : 18, marginTop: 20 }}>
        {scene.items.map((it, i) => {
          const p = frame >= fs[i] ? pop(fs[i], 'snappy') : 0;
          return (
            <div key={i} style={{ borderTop: `4px solid ${p > 0 ? C.ink : C.border}`, paddingTop: 10, opacity: p > 0 ? 1 : 0.25, transform: `translateY(${(1 - p) * 16}px)` }}>
              <div style={{ fontFamily: MONO, fontSize: R ? 22 : 22, fontWeight: 700, color: C.muted }}>{String(i + 1).padStart(2, '0')}</div>
              <div style={{ fontSize: R ? 34 : 34, fontWeight: 780, letterSpacing: '-0.02em', lineHeight: 1.15 }}>{it.text}</div>
            </div>
          );
        })}
      </div>
      {scene.foot ? <div style={{ marginTop: 22, fontSize: R ? 32 : 34, fontWeight: 720, color: C.inkSoft, opacity: ok ? bp : 0 }}>{scene.foot}</div> : null}
    </div>
  );
};
