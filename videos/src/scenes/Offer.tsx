import React from 'react';
import { interpolate } from 'remotion';
import { C, FONT } from '../brand';
import { useLayout } from '../context';
import { Icon, type IconName } from '../components/Icon';
import type { Scene } from '../types';
import { RED, Tick, clamp, useCue } from './Counter';

// Offer devices (course 4, discounts / coupons / offers): what a missed offer
// cost a store, a POS bill that builds as items scan (the free item too), a
// coupon checked by the POS, the sign-vs-POS mismatch fork, the POS log, the
// savings said aloud, and a recap on a perforated coupon.

export const GREEN = '#2F8F4E';
export const SCREEN = '#1E2530';

// Indian digit grouping: 2697 -> 2,697; 150000 -> 1,50,000
export const inr = (n: number, dec = 0) => {
  const neg = n < 0;
  const [int, frac] = Math.abs(n).toFixed(dec).split('.');
  const last3 = int.slice(-3);
  const rest = int.slice(0, -3).replace(/\B(?=(\d{2})+(?!\d))/g, ',');
  return `${neg ? '−' : ''}₹${rest ? `${rest},` : ''}${last3}${frac ? `.${frac}` : ''}`;
};

export const StepBadge: React.FC<{ n: number; text: string; p: number; R: boolean }> = ({ n, text, p, R }) => (
  <div style={{ display: 'flex', alignItems: 'center', gap: 14, alignSelf: 'flex-start', background: C.ink, color: C.surface, borderRadius: 999, padding: '8px 26px 8px 8px', fontSize: R ? 34 : 30, fontWeight: 760, opacity: Math.min(1, p * 1.5), transform: `translateX(${(1 - p) * -24}px)` }}>
    <span style={{ width: R ? 50 : 46, height: R ? 50 : 46, borderRadius: '50%', background: C.lime, color: C.ink, display: 'grid', placeItems: 'center', fontWeight: 850 }}>{n}</span>
    {text}
  </div>
);

export const Chip: React.FC<{ text: string; tone: 'ok' | 'no' | 'warn' | 'ink' | 'lime'; icon?: IconName; p: number; size: number }> = ({ text, tone, icon, p, size }) => {
  const bg = { ok: '#EAF6EE', no: '#FFF1F0', warn: '#FFF4E0', ink: C.ink, lime: C.lime }[tone];
  const bd = { ok: GREEN, no: RED, warn: '#E9A23B', ink: C.ink, lime: C.ink }[tone];
  const fg = tone === 'ink' ? C.surface : C.ink;
  return (
    <div style={{ display: 'inline-flex', alignItems: 'center', gap: 10, alignSelf: 'flex-start', background: bg, color: fg, border: `3px solid ${bd}`, borderRadius: 16, padding: '7px 18px 7px 10px', fontSize: size, fontWeight: 780, opacity: Math.min(1, p * 1.5), transform: `scale(${0.86 + 0.14 * p})`, transformOrigin: 'left center' }}>
      {icon ? <Icon name={icon} size={size * 1.05} strokeWidth={2.6} color={tone === 'ink' ? C.lime : tone === 'no' ? RED : tone === 'ok' ? GREEN : C.ink} /> : null}
      {text}
    </div>
  );
};

// ---------- stakes: a tiny missed offer on a bill grows into the commission's order

export const Stakes: React.FC<{ scene: Extract<Scene, { type: 'stakes' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const billF = cue(scene.bill, 4), gapF = cue(scene.gap), bigF = cue(scene.big), footF = cue(scene.foot);
  const bp = pop(billF, 'soft'), gp = pop(gapF, 'pop'), kp = pop(bigF, 'soft'), fp = pop(footF, 'snappy');
  const missP = frame >= gapF ? 1 : 0;
  const t = interpolate(frame - bigF, [6, 6 + fps * 1.4], [0, 1], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 3) });
  const val = scene.big.from + (scene.big.to - scene.big.from) * t;
  const shown = t >= 1 ? inr(scene.big.to, scene.big.dec ?? 0) : val < 10 ? inr(val, 2) : inr(Math.round(val));
  const bill = (
    <div style={{ width: R ? '100%' : 560, background: C.surface, border: `2px solid ${C.borderStrong}`, borderRadius: 18, padding: R ? '24px 30px 34px' : '26px 32px 36px', boxShadow: '0 30px 60px -40px rgba(21,23,28,0.45)', opacity: Math.min(1, bp * 1.4), transform: `translateY(${(1 - bp) * 30}px) rotate(${(1 - bp) * -2}deg)`, position: 'relative' }}>
      <div style={{ fontSize: R ? 28 : 22, fontWeight: 760, letterSpacing: '0.12em', color: C.muted }}>{scene.bill.title}</div>
      <div style={{ marginTop: 14, display: 'flex', flexDirection: 'column', gap: 10 }}>
        {scene.bill.lines.map((l, i) => {
          const miss = !!l.missing;
          return (
            <div key={i} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: R ? 46 : 34, fontWeight: miss ? 760 : 680, color: miss ? RED : C.ink, border: miss ? `3px dashed ${missP ? RED : 'transparent'}` : 'none', borderRadius: 12, padding: miss ? '4px 12px' : 0, margin: miss ? '0 -12px' : 0, opacity: miss ? missP : 1 }}>
              <span style={{ textDecoration: miss ? 'line-through' : 'none', textDecorationThickness: 3 }}>{l.text}</span>
              <span style={{ fontVariantNumeric: 'tabular-nums' }}>{l.amount}</span>
            </div>
          );
        })}
        <div style={{ borderTop: `3px dashed ${C.borderStrong}`, marginTop: 6, paddingTop: 12, display: 'flex', justifyContent: 'space-between', fontSize: R ? 54 : 40, fontWeight: 840 }}>
          <span>Total</span><span style={{ fontVariantNumeric: 'tabular-nums' }}>{scene.bill.total}</span>
        </div>
      </div>
      {frame >= gapF ? (
        <div style={{ position: 'absolute', right: R ? 24 : -30, bottom: R ? -30 : -28, background: RED, color: C.surface, borderRadius: 999, padding: '10px 24px', fontSize: R ? 38 : 28, fontWeight: 800, transform: `scale(${0.6 + 0.4 * gp}) rotate(-3deg)`, opacity: Math.min(1, gp * 1.6), boxShadow: '0 16px 30px -18px rgba(229,72,77,0.8)' }}>{scene.gap.text}</div>
      ) : null}
    </div>
  );
  const big = frame >= bigF ? (
    <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: R ? 16 : 18, opacity: Math.min(1, kp * 1.5), transform: `translateX(${(1 - kp) * (R ? 0 : 40)}px) translateY(${(1 - kp) * (R ? 30 : 0)}px)` }}>
      <div style={{ fontSize: R ? 34 : 28, fontWeight: 760, letterSpacing: '0.08em', color: C.muted }}>{scene.big.label}</div>
      <div style={{ display: 'flex', alignItems: 'baseline', gap: 18 }}>
        <span style={{ fontSize: R ? 210 : 150, fontWeight: 860, letterSpacing: '-0.04em', lineHeight: 0.95, fontVariantNumeric: 'tabular-nums' }}>{shown}</span>
      </div>
      <div style={{ height: 10, width: `${40 + 60 * t}%`, background: C.lime, borderRadius: 6 }} />
      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 12 }}>
        {(scene.big.parts ?? []).map((x, i) => {
          const f = cue(x, 40 + i * 14);
          return frame >= f ? <Chip key={i} text={x.text} tone="ink" p={pop(f, 'pop')} size={R ? 36 : 28} /> : null;
        })}
      </div>
      {scene.foot && frame >= footF ? <div style={{ fontSize: R ? 30 : 24, fontWeight: 650, color: C.muted, opacity: fp }}>{scene.foot.text}</div> : null}
    </div>
  ) : <div style={{ flex: 1 }} />;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 80 : 70, alignItems: R ? 'stretch' : 'center', padding: R ? '30px 10px 0' : '0 40px' }}>
      {bill}
      {big}
    </div>
  );
};

// ---------- billbuild: the POS bill fills as items scan; a skipped free item vs the offer line

const Tee: React.FC<{ c: string; s: number }> = ({ c, s }) => (
  <svg width={s} height={s * 0.86} viewBox="0 0 100 86">
    <path d="M30 4 L14 12 L2 30 L18 40 L24 32 L24 82 L76 82 L76 32 L82 40 L98 30 L86 12 L70 4 Q50 18 30 4 Z" fill={c} stroke="rgba(21,23,28,0.35)" strokeWidth={3} strokeLinejoin="round" />
  </svg>
);
const TEE_C = ['#4B5D7C', '#C9785B', '#8FA89A', '#D9A441'];

export const BillBuild: React.FC<{ scene: Extract<Scene, { type: 'billbuild' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const chainF = cue(scene.chain, 0), stepF = cue(scene.step), skipF = cue(scene.skip), offerF = cue(scene.offer), ringF = cue(scene.ring ?? scene.offer);
  const itemF = scene.items.map((x, i) => cue(x, 30 + i * 30));
  const scanned = scene.items.map((_, i) => frame >= itemF[i]);
  const skipIdx = scene.skip ? scene.skip.item : -1;
  const skipOn = skipIdx >= 0 && frame >= skipF && !scanned[skipIdx];
  const skipFixed = skipIdx >= 0 && frame >= skipF && scanned[skipIdx];
  const offerOn = frame >= offerF;
  const sum = scene.items.reduce((a, x, i) => a + (scanned[i] ? x.price : 0), 0);
  const total = sum - (offerOn ? scene.offer.amount : 0);
  const fs = R ? 40 : 32;
  const chain = scene.chain ? (
    <div style={{ display: 'flex', alignItems: 'stretch', gap: R ? 10 : 14 }}>
      {scene.chain.items.map((x, i) => {
        const f = chainF + Math.round((scene.chain?.gap ?? 0.9) * fps * i);
        const p = frame >= f ? pop(f, 'snappy') : 0;
        const me = i === scene.chain!.items.length - 1;
        return (
          <React.Fragment key={i}>
            {i > 0 ? <div style={{ display: 'grid', placeItems: 'center', opacity: p }}><Icon name="arrow" size={R ? 30 : 34} strokeWidth={3} /></div> : null}
            <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 2, background: me ? C.lime : C.surface, border: `3px solid ${C.ink}`, borderRadius: 18, padding: R ? '10px 14px' : '10px 20px', opacity: Math.min(1, p * 1.5), transform: `translateY(${(1 - p) * 16}px)` }}>
              <span style={{ fontSize: R ? 24 : 22, fontWeight: 760, letterSpacing: '0.08em', color: me ? C.ink : C.muted }}>{x.who}</span>
              <span style={{ fontSize: R ? 32 : 30, fontWeight: 800, lineHeight: 1.1 }}>{x.text}</span>
            </div>
          </React.Fragment>
        );
      })}
    </div>
  ) : null;
  const row = (name: string, amount: string, opts: { p: number; free?: boolean; ring?: number; offer?: boolean; key: string }) => (
    <div key={opts.key} style={{ position: 'relative', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: R ? '10px 18px' : '9px 18px', borderRadius: 12, background: opts.offer ? 'rgba(197,248,42,0.16)' : 'transparent', color: opts.offer ? C.lime : C.surface, fontSize: fs, fontWeight: opts.offer ? 800 : 680, opacity: Math.min(1, opts.p * 1.5), transform: `translateX(${(1 - opts.p) * -30}px)` }}>
      <span style={{ display: 'flex', alignItems: 'center', gap: 12 }}>{name}
        {opts.free && (opts.ring ?? 0) > 0 ? <span style={{ background: C.lime, color: C.ink, borderRadius: 999, padding: '2px 14px', fontSize: fs * 0.7, fontWeight: 850, transform: `scale(${opts.ring})` }}>FREE</span> : null}
      </span>
      <span style={{ fontVariantNumeric: 'tabular-nums' }}>{amount}</span>
      {opts.free && (opts.ring ?? 0) > 0 ? <div style={{ position: 'absolute', inset: -4, border: `4px solid ${C.lime}`, borderRadius: 16, opacity: opts.ring }} /> : null}
    </div>
  );
  const ringP = pop(ringF, 'pop');
  const pos = (
    <div style={{ flex: R ? undefined : 1.25, background: SCREEN, borderRadius: 26, border: `6px solid ${C.ink}`, padding: R ? '18px 14px 20px' : '16px 14px 18px', display: 'flex', flexDirection: 'column', gap: 4, boxShadow: '0 30px 60px -40px rgba(21,23,28,0.6)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', padding: '0 18px 8px', fontSize: R ? 22 : 21, fontWeight: 760, letterSpacing: '0.1em', color: '#8E9AAD', borderBottom: '2px solid #2E3A4D', marginBottom: 6 }}>
        <span>{scene.title ?? 'POS · BILL'}</span><span>{scene.items.filter((_, i) => scanned[i]).length} ITEMS</span>
      </div>
      {scene.items.map((x, i) => (scanned[i] ? row(x.name, inr(x.price), { p: pop(itemF[i], 'snappy'), free: x.free && offerOn, ring: ringP, key: `i${i}` }) : null))}
      {offerOn ? row(scene.offer.name, inr(-scene.offer.amount), { p: pop(offerF, 'snappy'), offer: true, key: 'offer' }) : null}
      {skipOn && !offerOn ? (
        <div style={{ margin: '6px 18px 0', display: 'flex', alignItems: 'center', gap: 10, color: '#FFB3B0', fontSize: fs * 0.78, fontWeight: 760 }}>
          <Icon name="cross" size={fs * 0.8} strokeWidth={3} color="#FFB3B0" />{scene.skip!.noOffer}
        </div>
      ) : null}
      <div style={{ flex: 1 }} />
      <div style={{ borderTop: '2px dashed #3A4558', margin: '8px 0 0', padding: '12px 18px 0', display: 'flex', flexDirection: 'column', gap: 4 }}>
        {offerOn ? <div style={{ display: 'flex', justifyContent: 'space-between', color: '#B9C3D3', fontSize: fs * 0.8, fontWeight: 680 }}><span>Subtotal</span><span style={{ fontVariantNumeric: 'tabular-nums' }}>{inr(sum)}</span></div> : null}
        <div style={{ display: 'flex', justifyContent: 'space-between', color: C.surface, fontSize: fs * 1.3, fontWeight: 840 }}><span>Total</span><span style={{ fontVariantNumeric: 'tabular-nums' }}>{inr(total)}</span></div>
      </div>
    </div>
  );
  const sk = scene.skip;
  const skipP = pop(skipF, 'pop');
  const fixP = skipIdx >= 0 ? pop(itemF[skipIdx], 'snappy') : 0;
  const bag = sk ? (
    <div style={{ flex: R ? undefined : 0.85, display: 'flex', flexDirection: R ? 'row' : 'column', gap: R ? 22 : 16, alignItems: R ? 'center' : 'stretch', opacity: frame >= skipF ? 1 : 0 }}>
      <div style={{ position: 'relative', width: R ? 260 : 300, height: R ? 236 : 250, alignSelf: R ? undefined : 'center', flexShrink: 0 }}>
        {/* paper bag with the tee dropping in (or lifting out once scanned) */}
        <div style={{ position: 'absolute', left: '50%', top: interpolate(skipP, [0, 1], [-30, R ? 34 : 44]) - (skipFixed ? fixP * 120 : 0), transform: 'translateX(-50%) rotate(-8deg)', opacity: skipFixed ? 1 - fixP : 1 }}>
          <Tee c={TEE_C[skipIdx % TEE_C.length]} s={R ? 136 : 140} />
        </div>
        <svg width="100%" height="100%" viewBox="0 0 300 250" style={{ position: 'absolute', inset: 0 }}>
          <path d="M40 110 L260 110 L246 246 L54 246 Z" fill="#D9CBB4" stroke="#BFAF94" strokeWidth={4} />
          <path d="M105 110 Q150 40 195 110" stroke="#8C6A4F" strokeWidth={8} fill="none" />
        </svg>
        {skipOn ? (
          <div style={{ position: 'absolute', right: -6, top: R ? 70 : 90, width: R ? 64 : 72, height: R ? 64 : 72, borderRadius: '50%', background: RED, display: 'grid', placeItems: 'center', transform: `scale(${skipP})`, boxShadow: '0 12px 24px -12px rgba(229,72,77,0.8)' }}><Icon name="cross" size={R ? 36 : 42} strokeWidth={3.4} color={C.surface} /></div>
        ) : null}
        {skipFixed ? (
          <div style={{ position: 'absolute', right: -6, top: R ? 70 : 90, transform: `scale(${fixP})` }}><Tick size={R ? 64 : 72} on={1} /></div>
        ) : null}
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
        <div style={{ fontSize: R ? 36 : 28, fontWeight: 800, color: skipFixed ? GREEN : RED }}>{skipFixed ? sk.fixed : sk.text}</div>
        {!skipFixed ? sk.flags.map((t, i) => <Chip key={i} text={t} tone="no" icon="cross" p={pop(skipF + 12 + i * 10, 'pop')} size={R ? 32 : 26} />) : null}
      </div>
    </div>
  ) : null;
  return (
    <div style={{ width: '100%', height: R ? undefined : 640, fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 20 : 20 }}>
      {chain}
      {scene.step ? <StepBadge n={scene.step.n} text={scene.step.text} p={pop(stepF, 'snappy')} R={R} /> : null}
      <div style={{ flex: 1, display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 22 : 40, minHeight: R ? 520 : 0 }}>
        {pos}
        {bag}
      </div>
    </div>
  );
};

// ---------- couponcheck: scan the code (no typed amount), the POS checks the terms, the four usual reasons

const Barcode: React.FC<{ w: number; h: number }> = ({ w, h }) => (
  <svg width={w} height={h} viewBox="0 0 100 30" preserveAspectRatio="none">
    {[2, 5, 7, 11, 14, 15, 19, 23, 26, 28, 31, 35, 37, 40, 44, 46, 49, 53, 55, 58, 62, 64, 67, 71, 73, 76, 80, 82, 85, 89, 91, 94, 97].map((x, i) => <rect key={i} x={x} y={0} width={i % 3 === 0 ? 2 : 1.1} height={30} fill={C.ink} />)}
  </svg>
);

export const CouponCheck: React.FC<{ scene: Extract<Scene, { type: 'couponcheck' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const cpF = cue(scene.coupon, 0), scanF = cue(scene.scan), typF = cue(scene.typed), stF = cue(scene.typed?.strike), resF = cue(scene.result), stepF = cue(scene.step), hitF = cue(scene.hit);
  const cp = pop(cpF, 'soft'), rp = pop(resF, 'pop'), tp = pop(typF, 'snappy'), hp = pop(hitF, 'pop');
  const code = scene.coupon.code;
  const typedN = Math.floor(interpolate(frame - scanF, [8, 8 + code.length * 2.5], [0, code.length], clamp));
  const beam = interpolate(frame - scanF, [0, 14], [0, 1], clamp);
  const strike = interpolate(frame - stF, [0, 10], [0, 1], clamp);
  const fs = R ? 36 : 30;
  const phoneW = R ? 330 : 340;
  const phone = (
    <div style={{ width: phoneW, flexShrink: 0, background: C.ink, borderRadius: 44, padding: 14, opacity: Math.min(1, cp * 1.4), transform: `translateY(${(1 - cp) * 40}px) rotate(${(1 - cp) * -4}deg)`, boxShadow: '0 30px 60px -36px rgba(21,23,28,0.6)' }}>
      <div style={{ background: '#F1F2F4', borderRadius: 32, padding: '18px 16px 22px', display: 'flex', flexDirection: 'column', gap: 12, position: 'relative', overflow: 'hidden' }}>
        <div style={{ fontSize: 18, fontWeight: 760, letterSpacing: '0.1em', color: C.muted }}>STORE APP · COUPON</div>
        <div style={{ background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 18, padding: '14px 16px', position: 'relative' }}>
          {/* ticket notches */}
          <div style={{ position: 'absolute', left: -14, top: '46%', width: 24, height: 24, borderRadius: '50%', background: '#F1F2F4', borderRight: `3px solid ${C.ink}` }} />
          <div style={{ position: 'absolute', right: -14, top: '46%', width: 24, height: 24, borderRadius: '50%', background: '#F1F2F4', borderLeft: `3px solid ${C.ink}` }} />
          <div style={{ fontSize: 50, fontWeight: 860, letterSpacing: '-0.03em', lineHeight: 1 }}>{scene.coupon.value}</div>
          <div style={{ height: 6, width: 70, background: C.lime, borderRadius: 3, margin: '8px 0 10px' }} />
          {scene.coupon.terms.map((t, i) => {
            const hot = scene.coupon.hot === i && frame >= hitF;
            return <div key={i} style={{ fontSize: 22, fontWeight: hot ? 800 : 650, color: hot ? RED : C.inkSoft, lineHeight: 1.35, background: hot ? '#FFF1F0' : 'transparent', borderRadius: 6, margin: '0 -4px', padding: '0 4px' }}>{t}</div>;
          })}
          <div style={{ borderTop: `3px dashed ${C.borderStrong}`, margin: '12px 0 10px' }} />
          <div style={{ position: 'relative' }}>
            <Barcode w={phoneW - 92} h={56} />
            {beam > 0 && beam < 1 ? <div style={{ position: 'absolute', left: 0, right: 0, top: `${beam * 100}%`, height: 4, background: RED, boxShadow: '0 0 12px 3px rgba(229,72,77,0.6)' }} /> : null}
          </div>
          <div style={{ textAlign: 'center', fontSize: 20, fontWeight: 760, letterSpacing: '0.2em', marginTop: 4 }}>{code}</div>
        </div>
      </div>
    </div>
  );
  const panel = (
    <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: R ? 14 : 16 }}>
      {scene.step ? <StepBadge n={scene.step.n} text={scene.step.text} p={pop(stepF, 'snappy')} R={R} /> : null}
      <div style={{ background: SCREEN, border: `6px solid ${C.ink}`, borderRadius: 24, padding: R ? '16px 20px' : '18px 24px', display: 'flex', flexDirection: 'column', gap: 12, color: C.surface }}>
        <div style={{ fontSize: R ? 20 : 20, fontWeight: 760, letterSpacing: '0.1em', color: '#8E9AAD' }}>POS · COUPON</div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
          <span style={{ fontSize: fs * 0.8, color: '#B9C3D3', fontWeight: 680, flexShrink: 0 }}>Code</span>
          <div style={{ flex: 1, background: '#0F141C', border: `2px solid ${frame >= scanF ? C.lime : '#3A4558'}`, borderRadius: 12, padding: '8px 16px', fontSize: fs, fontWeight: 800, letterSpacing: '0.16em', minHeight: fs * 1.4 }}>
            {code.slice(0, typedN)}{frame >= scanF && typedN < code.length && Math.floor(frame / 8) % 2 === 0 ? '|' : ''}
          </div>
          {frame >= scanF ? <Icon name="search" size={fs} strokeWidth={2.6} color={C.lime} /> : null}
        </div>
        {scene.typed && frame >= typF ? (
          <div style={{ display: 'flex', alignItems: 'center', gap: 14, opacity: Math.min(1, tp * 1.5) }}>
            <span style={{ fontSize: fs * 0.8, color: '#B9C3D3', fontWeight: 680, flexShrink: 0 }}>Discount</span>
            <div style={{ position: 'relative', flex: 1, background: '#0F141C', border: `2px solid ${strike > 0 ? RED : '#3A4558'}`, borderRadius: 12, padding: '8px 16px', fontSize: fs, fontWeight: 800, color: strike > 0 ? '#FFB3B0' : C.surface }}>
              {scene.typed.text}
              <div style={{ position: 'absolute', left: 10, top: '50%', height: 4, width: `${strike * 90}%`, background: RED, borderRadius: 2 }} />
            </div>
            {strike > 0 ? <span style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: fs * 0.72, fontWeight: 800, color: '#FFB3B0', flexShrink: 0, opacity: strike }}><Icon name="lock" size={fs * 0.8} strokeWidth={2.6} color="#FFB3B0" />{scene.typed.note}</span> : null}
          </div>
        ) : null}
        {frame >= resF ? (
          <div style={{ display: 'flex', alignItems: 'center', gap: 14, background: '#3A1F24', border: `3px solid ${RED}`, borderRadius: 14, padding: '10px 16px', transform: `scale(${0.9 + 0.1 * rp})`, opacity: Math.min(1, rp * 1.5), transformOrigin: 'left center' }}>
            <span style={{ width: 40, height: 40, borderRadius: '50%', background: RED, display: 'grid', placeItems: 'center', flexShrink: 0 }}><Icon name="cross" size={24} strokeWidth={3.2} color={C.surface} /></span>
            <div style={{ display: 'flex', flexDirection: 'column' }}>
              <span style={{ fontSize: fs * 0.9, fontWeight: 820 }}>{scene.result.text}</span>
              <span style={{ fontSize: fs * 0.72, fontWeight: 680, color: '#FFB3B0' }}>{scene.result.reason}</span>
            </div>
          </div>
        ) : null}
      </div>
    </div>
  );
  const reasons = (
    <div style={{ display: 'grid', gridTemplateColumns: R ? '1fr 1fr' : 'repeat(4, 1fr)', gap: R ? 12 : 14 }}>
      {scene.reasons.map((x, i) => {
        const f = cue(x, 60 + i * 20);
        const p = frame >= f ? pop(f, 'pop') : 0;
        const hit = scene.hitIndex === i && frame >= hitF;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 12, background: hit ? '#FFF1F0' : C.surface, border: `3px solid ${hit ? RED : C.ink}`, borderRadius: 18, padding: R ? '14px 16px' : '12px 16px', fontSize: R ? 33 : 27, fontWeight: 780, lineHeight: 1.15, opacity: Math.min(1, p * 1.5), transform: `translateY(${(1 - p) * 18}px) scale(${hit ? 1 + 0.05 * hp : 1})` }}>
            <span style={{ width: 44, height: 44, borderRadius: 12, background: hit ? RED : C.lime, display: 'grid', placeItems: 'center', flexShrink: 0 }}><Icon name={x.icon as IconName} size={26} strokeWidth={2.6} color={hit ? C.surface : C.ink} /></span>
            {x.text}
          </div>
        );
      })}
    </div>
  );
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 22 : 26 }}>
      <div style={{ display: 'flex', gap: R ? 22 : 50, alignItems: R ? 'flex-start' : 'center', flexDirection: R ? 'column' : 'row' }}>
        {R ? (
          <div style={{ display: 'flex', gap: 22, alignItems: 'flex-start', width: '100%' }}>
            {phone}
            <div style={{ flex: 1 }}>{panel}</div>
          </div>
        ) : (
          <>
            {phone}
            {panel}
          </>
        )}
      </div>
      {reasons}
    </div>
  );
};

// ---------- forkpath: the sign says one thing, the POS another; two blocked roads and the supervisor road

export const ForkPath: React.FC<{ scene: Extract<Scene, { type: 'forkpath' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const sF = cue(scene.sign, 0), pF = cue(scene.pos, 10), nF = cue(scene.neq, 24);
  const sp = pop(sF, 'soft'), pp = pop(pF, 'soft'), np = pop(nF, 'pop');
  const sign = (
    <div style={{ width: R ? 380 : 380, background: C.surface, border: `4px solid ${C.ink}`, borderRadius: 18, overflow: 'hidden', opacity: Math.min(1, sp * 1.5), transform: `translateY(${(1 - sp) * 24}px)` }}>
      <div style={{ background: C.ink, color: C.surface, textAlign: 'center', fontSize: 24, fontWeight: 760, letterSpacing: '0.24em', padding: '6px 0' }}>{scene.sign.kicker}</div>
      <div style={{ textAlign: 'center', padding: R ? '14px 10px 16px' : '16px 10px 18px' }}>
        <div style={{ fontSize: R ? 58 : 58, fontWeight: 860, letterSpacing: '-0.02em', lineHeight: 1 }}>{scene.sign.text}</div>
        <div style={{ height: 6, width: 120, background: C.lime, borderRadius: 3, margin: '10px auto 8px' }} />
        <div style={{ fontSize: 24, fontWeight: 650, color: C.inkSoft }}>{scene.sign.sub}</div>
      </div>
    </div>
  );
  const pos = (
    <div style={{ width: R ? 380 : 380, background: SCREEN, border: `6px solid ${C.ink}`, borderRadius: 20, padding: '14px 20px', color: C.surface, display: 'flex', flexDirection: 'column', gap: 6, opacity: Math.min(1, pp * 1.5), transform: `translateY(${(1 - pp) * 24}px)` }}>
      <div style={{ fontSize: 18, fontWeight: 760, letterSpacing: '0.1em', color: '#8E9AAD' }}>POS · BILL</div>
      {scene.pos.lines.map((l, i) => <div key={i} style={{ fontSize: 29, fontWeight: 680, color: '#B9C3D3' }}>{l}</div>)}
      <div style={{ display: 'flex', alignItems: 'center', gap: 8, fontSize: 30, fontWeight: 800, color: '#FFB3B0' }}><Icon name="cross" size={26} strokeWidth={3} color="#FFB3B0" />{scene.pos.miss}</div>
    </div>
  );
  const neq = (
    <div style={{ width: 70, height: 70, borderRadius: '50%', background: RED, color: C.surface, display: 'grid', placeItems: 'center', fontSize: 50, fontWeight: 860, transform: `scale(${np})`, flexShrink: 0, alignSelf: 'center' }}>≠</div>
  );
  const pair = R ? (
    <div style={{ display: 'flex', gap: 16, alignItems: 'center', justifyContent: 'center' }}>{sign}{neq}{pos}</div>
  ) : (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 12, alignItems: 'center', width: 400, flexShrink: 0 }}>{sign}{neq}{pos}</div>
  );
  const laneH = R ? 100 : 96;
  const lanes = (
    <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: R ? 14 : 14, position: 'relative', paddingLeft: R ? 40 : 56 }}>
      {/* spine */}
      <div style={{ position: 'absolute', left: R ? 12 : 20, top: laneH / 2, width: 6, height: `calc(${(scene.paths.length - 1) * (laneH + 14)}px)`, background: C.ink, borderRadius: 3, opacity: frame >= cue(scene.paths[0], 40) ? 1 : 0 }} />
      {scene.paths.map((x, i) => {
        const f = cue(x, 40 + i * 30);
        const p = frame >= f ? pop(f, 'snappy') : 0;
        const ok = !!x.ok;
        const grow = interpolate(frame - f, [0, 12], [0, 1], clamp);
        return (
          <div key={i} style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
            <div style={{ height: laneH, display: 'flex', alignItems: 'center', gap: 0, position: 'relative', opacity: frame >= f ? 1 : 0 }}>
              <div style={{ position: 'absolute', left: R ? -28 : -36, width: R ? 28 : 36, height: 6, background: C.ink, top: laneH / 2 - 3 }} />
              <div style={{ width: `${grow * (R ? 40 : 60)}px`, height: 8, background: ok ? C.lime : C.borderStrong, borderRadius: 4, border: ok ? `2px solid ${C.ink}` : 'none' }} />
              <div style={{ display: 'flex', alignItems: 'center', gap: 14, background: ok ? C.lime : '#FFF1F0', border: `3px solid ${ok ? C.ink : RED}`, borderRadius: 18, padding: '12px 24px 12px 12px', fontSize: R ? 40 : 40, fontWeight: 800, transform: `scale(${0.88 + 0.12 * p})`, transformOrigin: 'left center' }}>
                <span style={{ width: 54, height: 54, borderRadius: '50%', background: ok ? C.ink : RED, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
                  <Icon name={ok ? 'user' : x.lock ? 'lock' : 'cross'} size={30} strokeWidth={2.8} color={ok ? C.lime : C.surface} />
                </span>
                <span style={{ textDecoration: ok ? 'none' : 'line-through', textDecorationThickness: 3, textDecorationColor: RED }}>{x.text}</span>
              </div>
              {!ok ? (
                // barrier
                <div style={{ marginLeft: 16, width: R ? 70 : 90, height: 26, borderRadius: 6, background: `repeating-linear-gradient(-45deg, ${RED} 0 12px, ${C.surface} 12px 24px)`, border: `3px solid ${RED}`, transform: `scaleX(${p})`, transformOrigin: 'left center' }} />
              ) : null}
              {!ok && x.sub ? <span style={{ marginLeft: 14, fontSize: R ? 28 : 28, fontWeight: 700, color: '#8A2B2E', opacity: p }}>{x.sub}</span> : null}
            </div>
          </div>
        );
      })}
      <div style={{ display: 'flex', flexWrap: 'wrap', flexDirection: R ? 'column' : 'row', gap: 12, paddingLeft: R ? 0 : 60 }}>
        {(scene.after ?? []).map((x, i) => {
          const f = cue(x, 140 + i * 24);
          return frame >= f ? (
            <React.Fragment key={i}>
              {i > 0 && !R && x.tone !== 'warn' ? <span style={{ alignSelf: 'center', opacity: pop(f, 'snappy') }}><Icon name="arrow" size={28} strokeWidth={3} /></span> : null}
              <Chip text={x.text} tone={x.tone === 'warn' ? 'warn' : 'ink'} icon={x.icon as IconName | undefined} p={pop(f, 'pop')} size={R ? 33 : 32} />
            </React.Fragment>
          ) : null;
        })}
      </div>
    </div>
  );
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 30 : 60, alignItems: R ? 'stretch' : 'center' }}>
      {pair}
      {lanes}
    </div>
  );
};

// ---------- auditlog: every offer, coupon and manual discount is logged against the cashier's login

export const AuditLog: React.FC<{ scene: Extract<Scene, { type: 'auditlog' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const hF = cue({}, 0), ruleF = cue(scene.rule), shF = cue(scene.shield);
  const hp = pop(hF, 'soft'), rp = pop(ruleF, 'snappy'), sp = pop(shF, 'pop');
  const fs = R ? 32 : 30;
  const log = (
    <div style={{ flex: R ? undefined : 1.3, background: '#11151C', border: `6px solid ${C.ink}`, borderRadius: 24, padding: R ? '18px 20px 22px' : '20px 24px 24px', color: '#D5DCE7', opacity: Math.min(1, hp * 1.5), transform: `translateY(${(1 - hp) * 30}px)`, fontVariantNumeric: 'tabular-nums' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: R ? 22 : 22, fontWeight: 760, letterSpacing: '0.1em', color: '#8E9AAD', paddingBottom: 10, borderBottom: '2px solid #263042', marginBottom: 10 }}>
        <span>{scene.title}</span>
        <span style={{ display: 'flex', alignItems: 'center', gap: 8, color: C.lime }}><Icon name="user" size={22} strokeWidth={2.6} color={C.lime} />{scene.login}</span>
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: R ? 12 : 12 }}>
        {scene.rows.map((r, i) => {
          const f = cue(r, 20 + i * 30);
          if (frame < f) return null;
          const p = pop(f, 'snappy');
          const typed = Math.floor(interpolate(frame - f, [0, 14], [0, r.text.length], clamp));
          const tone = r.tone ?? 'info';
          const col = tone === 'ok' ? C.lime : tone === 'lock' ? '#FFC46B' : tone === 'no' ? '#FFB3B0' : '#B9C3D3';
          return (
            <div key={i} style={{ display: 'flex', alignItems: R ? 'flex-start' : 'center', gap: 14, fontSize: fs, fontWeight: 680, opacity: Math.min(1, p * 1.5), flexDirection: R ? 'column' : 'row' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 14, flex: 1 }}>
                <span style={{ color: '#6E7B90', fontWeight: 760, flexShrink: 0 }}>{r.time}</span>
                <span style={{ color: C.surface }}>{r.text.slice(0, typed)}</span>
              </div>
              {r.tag ? <span style={{ display: 'flex', alignItems: 'center', gap: 8, border: `2px solid ${col}`, color: col, borderRadius: 999, padding: '3px 14px', fontSize: fs * 0.8, fontWeight: 800, flexShrink: 0, marginLeft: R ? 76 : 0, opacity: typed >= r.text.length ? 1 : 0 }}>
                {tone === 'lock' ? <Icon name="lock" size={fs * 0.8} strokeWidth={2.6} color={col} /> : null}{r.tag}
              </span> : null}
            </div>
          );
        })}
      </div>
    </div>
  );
  const side = (
    <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: R ? 16 : 22 }}>
      {scene.rule && frame >= ruleF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 18, background: C.surface, border: `4px solid ${C.ink}`, borderRadius: 22, padding: R ? '16px 20px' : '20px 24px', transform: `scale(${0.9 + 0.1 * rp})`, opacity: Math.min(1, rp * 1.5), transformOrigin: 'left center' }}>
          <span style={{ width: 64, height: 64, borderRadius: 18, background: '#FFF4E0', border: '3px solid #E9A23B', display: 'grid', placeItems: 'center', flexShrink: 0 }}><Icon name="lock" size={36} strokeWidth={2.6} /></span>
          <span style={{ fontSize: R ? 40 : 36, fontWeight: 800, lineHeight: 1.18 }}>{scene.rule.text}</span>
        </div>
      ) : null}
      {scene.shield && frame >= shF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 18, background: C.lime, border: `4px solid ${C.ink}`, borderRadius: 22, padding: R ? '16px 20px' : '20px 24px', transform: `scale(${0.85 + 0.15 * sp})`, opacity: Math.min(1, sp * 1.5), transformOrigin: 'left center' }}>
          <span style={{ width: 64, height: 64, borderRadius: 18, background: C.ink, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
            <svg width={36} height={36} viewBox="0 0 24 24"><path d="M12 3l7 3v5.5c0 4.5-3 8-7 9.5c-4-1.5-7-5-7-9.5V6l7-3Z" fill="none" stroke={C.lime} strokeWidth={2.4} strokeLinejoin="round" /><path d="M8.5 12l2.4 2.4L15.8 9.6" fill="none" stroke={C.lime} strokeWidth={2.4} strokeLinecap="round" strokeLinejoin="round" /></svg>
          </span>
          <span style={{ fontSize: R ? 40 : 36, fontWeight: 820, lineHeight: 1.18 }}>{scene.shield.text}</span>
        </div>
      ) : null}
    </div>
  );
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 24 : 50, alignItems: R ? 'stretch' : 'center' }}>
      {log}
      {side}
    </div>
  );
};

// ---------- savingsay: the saving said before payment; customer display and receipt both show the offer line

export const SavingSay: React.FC<{ scene: Extract<Scene, { type: 'savingsay' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const stepF = cue(scene.step), sayF = cue(scene.say, 10), scF = cue(scene.screen, 0), rcF = cue(scene.receipt, 30), ringF = cue(scene.ring), paidF = cue(scene.paid);
  const sp = pop(sayF, 'soft'), cp = pop(scF, 'soft'), rp = pop(rcF, 'soft'), gp = pop(ringF, 'pop'), pp = pop(paidF, 'pop');
  const display = (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: Math.min(1, cp * 1.5), transform: `translateY(${(1 - cp) * 30}px)` }}>
      <div style={{ width: R ? 470 : 470, background: C.ink, borderRadius: 26, padding: 12 }}>
        <div style={{ background: SCREEN, borderRadius: 16, padding: R ? '18px 22px' : '20px 26px', display: 'flex', flexDirection: 'column', gap: 8, color: C.surface }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span style={{ fontSize: 18, fontWeight: 760, letterSpacing: '0.12em', color: '#8E9AAD' }}>CUSTOMER DISPLAY</span>
            {scene.paid && frame >= paidF ? <span style={{ display: 'flex', alignItems: 'center', gap: 6, background: '#2F8F4E', color: C.surface, borderRadius: 999, padding: '3px 12px', fontSize: 18, fontWeight: 820, transform: `scale(${0.7 + 0.3 * pp})`, opacity: Math.min(1, pp * 1.5) }}><Icon name="check" size={18} strokeWidth={3} color={C.surface} />{scene.paid.text}</span> : null}
          </div>
          {scene.screen.lines.map((l, i) => (
            <div key={i} style={{ display: 'flex', justifyContent: 'space-between', fontSize: R ? 26 : 26, fontWeight: 680, color: '#B9C3D3' }}><span>{l.text}</span><span style={{ fontVariantNumeric: 'tabular-nums' }}>{l.amount}</span></div>
          ))}
          <div style={{ borderTop: '2px solid #3A4558', marginTop: 4, paddingTop: 8, display: 'flex', justifyContent: 'space-between', fontSize: R ? 40 : 42, fontWeight: 840 }}><span>Total</span><span style={{ fontVariantNumeric: 'tabular-nums' }}>{scene.screen.total}</span></div>
          <div style={{ alignSelf: 'stretch', textAlign: 'center', background: C.lime, color: C.ink, borderRadius: 999, padding: '6px 0', fontSize: R ? 30 : 30, fontWeight: 840 }}>{scene.screen.save}</div>
        </div>
      </div>
      <div style={{ width: 18, height: 50, background: '#9A9CA3' }} />
      <div style={{ width: 120, height: 12, borderRadius: 6, background: '#9A9CA3' }} />
    </div>
  );
  const receipt = (
    <div style={{ width: R ? 440 : 400, background: C.surface, border: `2px solid ${C.borderStrong}`, borderRadius: 10, padding: R ? '18px 22px 26px' : '20px 24px 28px', boxShadow: '0 30px 60px -40px rgba(21,23,28,0.45)', opacity: Math.min(1, rp * 1.5), transform: `translateY(${(1 - rp) * 40}px) rotate(${2 - rp * 4}deg)`, fontVariantNumeric: 'tabular-nums' }}>
      <div style={{ textAlign: 'center', fontSize: 20, fontWeight: 760, letterSpacing: '0.16em', color: C.muted, marginBottom: 10 }}>RECEIPT</div>
      {scene.receipt.lines.map((l, i) => {
        const off = !!l.offer;
        return (
          <div key={i} style={{ position: 'relative', display: 'flex', justifyContent: 'space-between', fontSize: R ? 29 : 25, fontWeight: off ? 800 : 650, color: C.ink, padding: '3px 0' }}>
            <span>{l.text}</span><span>{l.amount}</span>
            {off && gp > 0 ? <div style={{ position: 'absolute', inset: '-6px -12px', border: `4px solid ${C.ink}`, borderRadius: 999, background: 'rgba(197,248,42,0.35)', zIndex: -1, transform: `scale(${0.9 + 0.1 * gp})`, opacity: gp }} /> : null}
          </div>
        );
      })}
      <div style={{ borderTop: `3px dashed ${C.borderStrong}`, marginTop: 8, paddingTop: 8, display: 'flex', justifyContent: 'space-between', fontSize: R ? 32 : 32, fontWeight: 840 }}><span>Total</span><span>{scene.receipt.total}</span></div>
      <div style={{ textAlign: 'center', marginTop: 10, fontSize: R ? 25 : 25, fontWeight: 800, background: C.sunken, borderRadius: 10, padding: '6px 0' }}>{scene.receipt.save}</div>
    </div>
  );
  const quote = frame >= sayF ? (
    <div style={{ opacity: Math.min(1, sp * 1.5), transform: `translateY(${(1 - sp) * 20}px)` }}>
      <div style={{ fontSize: R ? 24 : 24, fontWeight: 760, letterSpacing: '0.08em', color: C.muted, marginBottom: 6 }}>{scene.say.who}</div>
      <div style={{ background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 24, borderTopLeftRadius: 6, padding: R ? '18px 24px' : '18px 24px', fontSize: R ? 44 : 38, fontWeight: 780, lineHeight: 1.25 }}>“{scene.say.text}”</div>
    </div>
  ) : <div />;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 22 : 26 }}>
      {scene.step ? <StepBadge n={scene.step.n} text={scene.step.text} p={pop(stepF, 'snappy')} R={R} /> : null}
      {R ? (
        <>
          {quote}
          <div style={{ display: 'flex', gap: 18, alignItems: 'flex-start', justifyContent: 'center' }}>
            {display}
            {receipt}
          </div>
        </>
      ) : (
        <div style={{ display: 'flex', gap: 44, alignItems: 'center' }}>
          <div style={{ flex: 1 }}>{quote}</div>
          {display}
          {receipt}
        </div>
      )}
    </div>
  );
};

// ---------- couponrecap: the recap on a perforated coupon; each stub ticks, then a stamp

export const CouponRecap: React.FC<{ scene: Extract<Scene, { type: 'couponrecap' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const enter = pop(cue({}, 0), 'soft');
  const stF = cue(scene.stamp), stp = pop(stF, 'pop');
  const n = scene.stubs.length;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'grid', placeItems: 'center' }}>
      <div style={{ position: 'relative', width: R ? 860 : 1500, display: 'flex', flexDirection: R ? 'column' : 'row', background: C.surface, border: `5px solid ${C.ink}`, borderRadius: 30, opacity: Math.min(1, enter * 1.4), transform: `translateY(${(1 - enter) * 40}px) rotate(${(1 - enter) * -2}deg)`, boxShadow: '0 40px 80px -50px rgba(21,23,28,0.5)' }}>
        {/* header stub */}
        <div style={{ background: C.ink, color: C.surface, borderRadius: R ? '24px 24px 0 0' : '24px 0 0 24px', padding: R ? '22px 30px' : '30px 26px', display: 'flex', flexDirection: R ? 'row' : 'column', justifyContent: 'space-between', alignItems: R ? 'center' : 'flex-start', width: R ? undefined : 230, flexShrink: 0 }}>
          <div>
            <div style={{ fontSize: 22, fontWeight: 760, letterSpacing: '0.16em', color: C.lime }}>{scene.kicker}</div>
            <div style={{ fontSize: R ? 54 : 48, fontWeight: 850, lineHeight: 1.02, marginTop: 6 }}>{scene.title}</div>
          </div>
          <Icon name="tag" size={R ? 54 : 60} strokeWidth={2.2} color={C.lime} />
        </div>
        {scene.stubs.map((s, i) => {
          const f = cue(s, 30 + i * 30);
          const p = frame >= f ? pop(f, 'snappy') : 0;
          const on = frame >= f;
          return (
            <div key={i} style={{ flex: 1, position: 'relative', display: 'flex', flexDirection: R ? 'row' : 'column', alignItems: R ? 'center' : 'flex-start', gap: R ? 26 : 14, padding: R ? '28px 34px' : '34px 28px', background: on ? `rgba(197,248,42,${0.22 * Math.min(1, p)})` : 'transparent', borderLeft: !R ? `4px dashed ${C.borderStrong}` : 'none', borderTop: R ? `4px dashed ${C.borderStrong}` : 'none', borderRadius: !R && i === n - 1 ? '0 24px 24px 0' : R && i === n - 1 ? '0 0 24px 24px' : 0 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
                <span style={{ fontSize: R ? 40 : 44, fontWeight: 860, color: on ? C.ink : C.mutedSoft, fontVariantNumeric: 'tabular-nums' }}>{String(i + 1).padStart(2, '0')}</span>
                <Tick size={R ? 44 : 44} on={p} />
              </div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 4, opacity: 0.35 + 0.65 * Math.min(1, p * 1.5) }}>
                <span style={{ fontSize: R ? 48 : 36, fontWeight: 820, lineHeight: 1.12 }}>{s.text}</span>
                {s.sub ? <span style={{ fontSize: R ? 32 : 26, fontWeight: 650, color: C.inkSoft, lineHeight: 1.2 }}>{s.sub}</span> : null}
              </div>
              {/* scissor notch on the perforation */}
              {i > 0 ? <div style={{ position: 'absolute', ...(R ? { top: -16, left: -16 } : { left: -16, top: -16 }), width: 28, height: 28, borderRadius: '50%', background: C.paper, border: `5px solid ${C.ink}` }} /> : null}
            </div>
          );
        })}
        {scene.stamp && frame >= stF ? (
          <div style={{ position: 'absolute', right: R ? 30 : 40, bottom: R ? -54 : -60, background: C.lime, border: `5px solid ${C.ink}`, borderRadius: 18, padding: '10px 26px', fontSize: R ? 38 : 38, fontWeight: 860, letterSpacing: '0.04em', transform: `rotate(-6deg) scale(${1.6 - 0.6 * stp})`, opacity: Math.min(1, stp * 1.6), boxShadow: '0 20px 40px -24px rgba(21,23,28,0.6)' }}>{scene.stamp.text}</div>
        ) : null}
      </div>
    </div>
  );
};
