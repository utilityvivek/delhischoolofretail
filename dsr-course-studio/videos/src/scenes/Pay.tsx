import React from 'react';
import { Easing, interpolate } from 'remotion';
import { C, FONT } from '../brand';
import { useLayout } from '../context';
import type { Scene } from '../types';
import { RED, Tick, clamp, useCue } from './Counter';
import { Icon } from '../components/Icon';

// Payment modes at the counter (course 4): what was paid vs what was keyed,
// the POS tender screen, the card machine, a UPI payment, the closing
// reconciliation and a keypad recap.

const AMBER = '#E9A23B';
const GREEN = '#2F8F4E';
const inr = (n: number) => `₹${Math.round(n).toLocaleString('en-IN')}`;

const ModeIcon: React.FC<{ mode: 'cash' | 'card' | 'upi'; size: number; color?: string }> = ({ mode, size, color = C.ink }) => (
  <svg width={size} height={size} viewBox="0 0 48 48" fill="none" stroke={color} strokeWidth={3.2} strokeLinecap="round" strokeLinejoin="round">
    {mode === 'cash' ? (
      <g><rect x={4} y={12} width={40} height={24} rx={4} /><circle cx={24} cy={24} r={6} /><path d="M10 18 v12 M38 18 v12" /></g>
    ) : mode === 'card' ? (
      <g><rect x={4} y={10} width={40} height={28} rx={5} /><path d="M4 18 h40" /><rect x={10} y={25} width={10} height={7} rx={1.5} /></g>
    ) : (
      <g><rect x={13} y={4} width={22} height={40} rx={5} /><rect x={18} y={13} width={5} height={5} /><rect x={25} y={13} width={5} height={5} /><rect x={18} y={20} width={5} height={5} /><path d="M27 22 h3 v3" /><path d="M21 37 h6" /></g>
    )}
  </svg>
);

// ---------- mismatch

export const Mismatch: React.FC<{ scene: Extract<Scene, { type: 'mismatch' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const paidF = cue(scene.paid, 20), billF = cue(scene.billed, 80);
  const pp = pop(paidF, 'soft'), bp = pop(billF, 'soft');
  const neq = pop(billF + 8, 'pop');
  const phoneW = R ? 380 : 360;
  const phone = (
    <div style={{ opacity: Math.min(1, pp * 1.5), transform: `translateY(${(1 - pp) * 40}px)`, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 12 }}>
      <div style={{ fontSize: R ? 26 : 28, fontWeight: 720, color: C.muted, letterSpacing: '0.04em' }}>CUSTOMER NE DIYA</div>
      <div style={{ width: phoneW, height: phoneW * 1.45, background: C.ink, borderRadius: 44, padding: 14 }}>
        <div style={{ height: '100%', background: '#F3F7EE', borderRadius: 32, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 14 }}>
          <div style={{ width: 110, height: 110, borderRadius: '50%', background: GREEN, display: 'grid', placeItems: 'center' }}>
            <svg width={60} height={60} viewBox="0 0 24 24"><path d="M4 12.5 L10 18 L20 6" fill="none" stroke="#fff" strokeWidth={3.4} strokeLinecap="round" strokeLinejoin="round" /></svg>
          </div>
          <div style={{ fontSize: R ? 56 : 54, fontWeight: 820, letterSpacing: '-0.03em' }}>{scene.paid.amount}</div>
          <div style={{ fontSize: R ? 28 : 28, fontWeight: 720, color: GREEN }}>Paid via {scene.paid.mode}</div>
        </div>
      </div>
    </div>
  );
  const receipt = (
    <div style={{ opacity: frame >= billF ? Math.min(1, bp * 1.5) : 0, transform: `translateY(${(1 - bp) * 40}px)`, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 12 }}>
      <div style={{ fontSize: R ? 26 : 28, fontWeight: 720, color: C.muted, letterSpacing: '0.04em' }}>BILL PAR LIKHA</div>
      <div style={{ width: R ? 400 : 420, background: C.surface, border: `2px solid ${C.borderStrong}`, borderRadius: 10, padding: R ? '24px 26px' : '26px 30px', fontFamily: 'ui-monospace, Menlo, monospace', boxShadow: '0 30px 60px -40px rgba(21,23,28,0.5)' }}>
        <div style={{ textAlign: 'center', fontWeight: 800, fontSize: 26 }}>TAX INVOICE</div>
        <div style={{ textAlign: 'center', fontSize: 20, color: C.muted, marginBottom: 14 }}>Bill #2417 · 14:32</div>
        {[['Items', '3'], ['Total', scene.paid.amount]].map(([k, v]) => (
          <div key={k} style={{ display: 'flex', justifyContent: 'space-between', fontSize: 26, fontWeight: 700, padding: '6px 0', borderBottom: `2px dashed ${C.border}` }}><span>{k}</span><span>{v}</span></div>
        ))}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: 26, fontWeight: 800, marginTop: 12, padding: '8px 10px', borderRadius: 8, border: `4px solid ${RED}`, background: 'rgba(229,72,77,0.12)', color: RED }}>
          <span>Mode</span><span>{scene.billed.mode.toUpperCase()}</span>
        </div>
      </div>
    </div>
  );
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: R ? 24 : 18 }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: R ? 18 : 60, transform: R ? 'scale(0.98)' : undefined }}>
        {phone}
        <div style={{ fontSize: R ? 90 : 120, fontWeight: 820, color: RED, opacity: frame >= billF + 8 ? neq : 0, transform: `scale(${0.6 + 0.4 * neq})` }}>≠</div>
        {receipt}
      </div>
      <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap', justifyContent: 'center' }}>
        {(scene.gaps ?? []).map((g, i) => {
          const f = cue(g);
          const p = pop(f, 'pop');
          return frame >= f ? (
            <span key={i} style={{ background: g.tone === 'red' ? RED : AMBER, color: g.tone === 'red' ? C.surface : C.ink, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '8px 24px', fontSize: R ? 30 : 32, fontWeight: 800, transform: `scale(${0.7 + 0.3 * p})` }}>{g.text}</span>
          ) : null;
        })}
      </div>
    </div>
  );
};

// ---------- tender

export const Tender: React.FC<{ scene: Extract<Scene, { type: 'tender' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const ruleF = cue(scene.rule), splitF = cue(scene.split), askF = cue(scene.ask);
  const splitOn = frame >= splitF;
  const splitModes = (scene.split?.parts ?? []).map(([m]) => m.toLowerCase());
  const W = R ? 940 : 1060;
  const screen = (
    <div style={{ width: W, background: C.ink, borderRadius: 28, padding: 16, flexShrink: 0, boxShadow: '0 40px 70px -40px rgba(21,23,28,0.6)' }}>
      <div style={{ background: '#1F2633', borderRadius: 16, color: C.surface, padding: R ? '22px 26px' : '26px 32px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline' }}>
          <span style={{ fontSize: 26, fontWeight: 720, color: '#8E9AAD', letterSpacing: '0.1em' }}>PAYMENT</span>
          <span style={{ fontSize: R ? 64 : 70, fontWeight: 820, letterSpacing: '-0.03em' }}><span style={{ fontSize: 28, color: '#8E9AAD', fontWeight: 700, marginRight: 14 }}>Total</span>{scene.total}</span>
        </div>
        <div style={{ display: 'flex', gap: R ? 16 : 22, marginTop: 22 }}>
          {scene.modes.map((m, i) => {
            const f = cue(m, 20 + i * 12);
            const p = pop(f, 'pop');
            const on = splitOn && splitModes.includes(m.label.toLowerCase());
            return (
              <div key={i} style={{ flex: 1, height: R ? 170 : 180, borderRadius: 22, background: on ? C.lime : '#2B3445', border: `4px solid ${on ? C.ink : '#3E4A5E'}`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 10, opacity: frame >= f ? Math.min(1, p * 1.5) : 0.15, transform: `scale(${frame >= f ? 0.85 + 0.15 * p : 0.9})`, color: on ? C.ink : C.surface }}>
                <ModeIcon mode={m.mode} size={R ? 64 : 70} color={on ? C.ink : C.lime} />
                <span style={{ fontSize: R ? 38 : 40, fontWeight: 800 }}>{m.label}</span>
              </div>
            );
          })}
        </div>
        {scene.split ? (
          <div style={{ marginTop: 18, height: R ? 64 : 66, display: 'flex', alignItems: 'center', gap: 14, fontSize: R ? 30 : 32, fontWeight: 760, opacity: splitOn ? pop(splitF, 'snappy') : 0 }}>
            <span style={{ fontSize: 22, fontWeight: 720, color: '#8E9AAD', letterSpacing: '0.08em' }}>SPLIT</span>
            {scene.split.parts.map(([m, a], i) => (
              <React.Fragment key={i}>
                {i > 0 ? <span style={{ color: '#8E9AAD' }}>+</span> : null}
                <span style={{ background: 'rgba(197,248,42,0.15)', border: `2px solid ${C.lime}`, borderRadius: 12, padding: '4px 14px' }}>{m} {a}</span>
              </React.Fragment>
            ))}
            <span style={{ color: '#8E9AAD' }}>=</span>
            <span>{scene.total}</span>
            <Tick size={38} on={1} />
          </div>
        ) : null}
      </div>
    </div>
  );
  const rp = pop(ruleF, 'pop'), ap = pop(askF, 'soft');
  const side = (
    <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 24, alignItems: R ? 'stretch' : 'flex-start' }}>
      {scene.rule && frame >= ruleF ? (
        <div style={{ alignSelf: 'flex-start', display: 'flex', alignItems: 'center', gap: 12, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 26px 10px 12px', fontSize: R ? 34 : 36, fontWeight: 800, transform: `scale(${0.7 + 0.3 * rp})`, transformOrigin: 'left center' }}>
          <Tick size={42} on={rp} />{scene.rule.text}
        </div>
      ) : null}
      {scene.ask && frame >= askF ? (
        <div style={{ position: 'relative', background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 28, padding: R ? '20px 26px' : '24px 30px', fontSize: R ? 36 : 38, fontWeight: 760, lineHeight: 1.25, letterSpacing: '-0.015em', opacity: Math.min(1, ap * 1.5), transform: `translateY(${(1 - ap) * 24}px)` }}>
          <div style={{ fontSize: 22, fontWeight: 720, color: C.muted, letterSpacing: '0.08em', marginBottom: 6 }}>SHURUAAT AMOUNT SE</div>
          “{scene.ask.text}”
        </div>
      ) : null}
    </div>
  );
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'stretch' : 'center', gap: R ? 26 : 44 }}>
      {screen}
      {side}
    </div>
  );
};

// ---------- cardterminal

export const CardTerminal: React.FC<{ scene: Extract<Scene, { type: 'cardterminal' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const enterF = cue(scene.enter, 20), cardF = cue(scene.card, 60), pinF = cue(scene.pin, 100), neverF = cue(scene.never), okF = cue(scene.approved, 160), decF = cue(scene.decline);
  const typed = Math.floor(interpolate(frame, [enterF, enterF + 18], [0, scene.amount.length], clamp));
  const cardIn = interpolate(frame - cardF, [0, 16], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const cardOut = interpolate(frame - pinF, [0, 10], [0, 1], clamp);
  const turn = interpolate(frame - pinF, [0, 16], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const dots = Math.floor(interpolate(frame, [pinF + 16, pinF + 16 + 2 * fps], [0, 4], clamp));
  const ok = frame >= okF;
  const slip = interpolate(frame - okF, [4, 40], [0, 1], clamp);
  const state = ok ? 'ok' : frame >= pinF ? 'pin' : frame >= cardF ? 'tap' : 'amount';
  const machine = (
    <div style={{ position: 'relative', width: 380, height: 640, transform: `perspective(1200px) rotateY(${-28 * turn}deg) translateX(${40 * turn}px)` }}>
      {/* charge slip */}
      {slip > 0 ? (
        <div style={{ position: 'absolute', left: 90, width: 200, top: -150 * slip + 30, height: 150 * slip, background: C.surface, border: `2px solid ${C.borderStrong}`, borderBottom: 'none', overflow: 'hidden', padding: '12px 14px', fontFamily: 'ui-monospace, Menlo, monospace', fontSize: 16, fontWeight: 700 }}>
          <div>CHARGE SLIP</div><div style={{ color: C.muted }}>SALE {scene.amount}</div><div style={{ color: GREEN }}>APPROVED</div><div style={{ color: C.muted }}>Customer copy</div>
        </div>
      ) : null}
      <div style={{ position: 'absolute', inset: 0, background: '#3A3D45', borderRadius: 46, boxShadow: '0 40px 70px -36px rgba(21,23,28,0.6)' }} />
      <div style={{ position: 'absolute', left: 90, right: 90, top: 22, height: 10, borderRadius: 5, background: '#15171C' }} />
      <div style={{ position: 'absolute', left: 34, right: 34, top: 52, height: 230, borderRadius: 20, background: ok ? '#DFF5E5' : '#CFE0F2', padding: 18, display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center', textAlign: 'center', color: C.ink }}>
        {state === 'amount' ? (
          <><div style={{ fontSize: 22, fontWeight: 720, color: C.inkSoft }}>SALE · AMOUNT</div><div style={{ fontSize: 54, fontWeight: 820, letterSpacing: '-0.02em' }}>{scene.amount.slice(0, typed)}{typed < scene.amount.length && Math.floor(frame / 8) % 2 ? '|' : ''}</div></>
        ) : state === 'tap' ? (
          <><div style={{ fontSize: 40, fontWeight: 820 }}>{scene.amount}</div><div style={{ fontSize: 24, fontWeight: 720, color: C.inkSoft, marginTop: 6 }}>Tap · Insert · Swipe</div>
            <svg width={80} height={50} viewBox="0 0 80 50" style={{ marginTop: 8 }}>{[0, 1, 2].map((i) => <path key={i} d={`M${20 + i * 14} 8 Q${32 + i * 14} 25 ${20 + i * 14} 42`} fill="none" stroke={C.ink} strokeWidth={4} strokeLinecap="round" opacity={0.3 + 0.7 * Math.max(0, Math.sin(frame / 5 - i))} />)}</svg></>
        ) : state === 'pin' ? (
          <><div style={{ fontSize: 26, fontWeight: 760 }}>Enter PIN</div><div style={{ fontSize: 60, fontWeight: 820, letterSpacing: '0.2em', marginTop: 6 }}>{'●'.repeat(dots)}<span style={{ color: '#9DB4CF' }}>{'○'.repeat(4 - dots)}</span></div></>
        ) : (
          <><div style={{ width: 80, height: 80, borderRadius: '50%', background: GREEN, display: 'grid', placeItems: 'center' }}><svg width={46} height={46} viewBox="0 0 24 24"><path d="M4 12.5 L10 18 L20 6" fill="none" stroke="#fff" strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" /></svg></div><div style={{ fontSize: 36, fontWeight: 820, color: GREEN, marginTop: 8 }}>APPROVED</div></>
        )}
      </div>
      <div style={{ position: 'absolute', left: 44, right: 44, top: 310, display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 14 }}>
        {Array.from({ length: 12 }, (_, i) => {
          const pressed = state === 'pin' && dots > 0 && i === [1, 4, 7, 10][dots - 1] && Math.floor(frame / 6) % 2 === 0;
          return <div key={i} style={{ height: 56, borderRadius: 12, background: i === 9 ? RED : i === 11 ? GREEN : pressed ? C.lime : '#D6D6CF', transform: pressed ? 'translateY(3px)' : undefined }} />;
        })}
      </div>
      {/* card approaching */}
      {cardIn > 0 && cardOut < 1 ? (
        <div style={{ position: 'absolute', top: 110, left: 380 + (1 - cardIn) * 260 - 120, width: 220, height: 140, borderRadius: 18, background: 'linear-gradient(135deg, #4B5D7C, #2F3A4A)', border: '3px solid #15171C', opacity: 1 - cardOut, transform: 'rotate(-8deg)', boxShadow: '0 20px 30px -16px rgba(21,23,28,0.6)' }}>
          <div style={{ position: 'absolute', left: 22, top: 44, width: 40, height: 30, borderRadius: 6, background: '#E9C46A' }} />
          <div style={{ position: 'absolute', left: 22, bottom: 20, width: 120, height: 10, borderRadius: 5, background: 'rgba(255,255,255,0.5)' }} />
        </div>
      ) : null}
    </div>
  );
  const chip = (f: number, text: React.ReactNode, tone: 'ink' | 'lime' | 'red' | 'amber', key: string) => {
    const p = pop(f, 'snappy');
    if (frame < f) return null;
    const bg = tone === 'lime' ? C.lime : tone === 'red' ? '#FBEDEC' : tone === 'amber' ? '#FFF1D6' : C.surface;
    const bd = tone === 'red' ? RED : tone === 'amber' ? AMBER : C.ink;
    return <div key={key} style={{ display: 'flex', alignItems: 'center', gap: 14, background: bg, border: `3px solid ${bd}`, borderRadius: 20, padding: R ? '12px 18px' : '14px 22px', fontSize: R ? 30 : 34, fontWeight: 760, opacity: Math.min(1, p * 1.5), transform: `translateX(${(1 - p) * 30}px)` }}>{text}</div>;
  };
  const nst = interpolate(frame - neverF, [10, 20], [0, 1], clamp);
  const side = (
    <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: R ? 12 : 18 }}>
      {chip(cardF, <><Icon name="eye" size={38} strokeWidth={2.4} />{scene.card.text}</>, 'ink', 'c')}
      {chip(pinF + 10, <><Tick size={38} on={1} />{scene.pin.text}</>, 'lime', 'p')}
      {scene.never ? chip(neverF, <><span style={{ position: 'relative', color: '#8A2B2E' }}>{scene.never.text}<span style={{ position: 'absolute', left: 0, top: '54%', height: 5, width: `${nst * 100}%`, background: RED }} /></span><span style={{ marginLeft: 'auto', background: RED, color: C.surface, borderRadius: 999, padding: '2px 14px', fontSize: R ? 24 : 26, fontWeight: 820 }}>Kabhi nahi</span></>, 'red', 'n') : null}
      {chip(okF + 6, <><Tick size={38} on={1} />Approved + slip, tab bill close</>, 'ink', 'o')}
      {scene.decline ? chip(decF, <><span style={{ width: 38, height: 38, borderRadius: '50%', background: AMBER, display: 'grid', placeItems: 'center', fontWeight: 850, flexShrink: 0 }}>!</span>{scene.decline.text}</>, 'amber', 'd') : null}
    </div>
  );
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'center', gap: R ? 10 : 70 }}>
      <div style={{ width: R ? 380 * 0.62 + 120 : 380 * 0.8 + 200, height: R ? 640 * 0.62 + 100 : 640, display: 'flex', justifyContent: 'center', alignItems: 'flex-end', flexShrink: 0 }}>
        <div style={{ transform: `scale(${R ? 0.62 : 0.8})`, transformOrigin: 'center bottom' }}>{machine}</div>
      </div>
      {side}
    </div>
  );
};

// ---------- upipay

export const UpiPay: React.FC<{ scene: Extract<Scene, { type: 'upipay' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const scanF = cue(scene.scan, 20), checkF = cue(scene.check, 60), pinF = cue(scene.pin, 100), handF = cue(scene.hands), recF = cue(scene.received, 160);
  const st = frame >= recF ? 'paid' : frame >= pinF ? 'pin' : frame >= checkF ? 'check' : frame >= scanF ? 'scan' : 'idle';
  const dots = Math.floor(interpolate(frame, [pinF + 4, pinF + 40], [0, 6], clamp));
  const qr = (s: number) => (
    <svg width={s} height={s} viewBox="0 0 70 70">
      {Array.from({ length: 7 }, (_, r) => Array.from({ length: 7 }, (_, c) => ((r * 5 + c * 3) % 7 < 4 || (r < 2 && c < 2) || (r > 4 && c < 2) || (r < 2 && c > 4) ? <rect key={`${r}${c}`} x={c * 10} y={r * 10} width={9} height={9} fill={C.ink} /> : null)))}
    </svg>
  );
  const sp = pop(4, 'soft');
  const standee = (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10, opacity: sp }}>
      <div style={{ width: R ? 220 : 250, background: C.surface, border: `4px solid ${C.ink}`, borderRadius: 18, overflow: 'hidden', textAlign: 'center' }}>
        <div style={{ background: C.ink, color: C.lime, fontSize: 30, fontWeight: 820, padding: '8px 0' }}>UPI</div>
        <div style={{ padding: 18 }}>{qr(R ? 150 : 170)}</div>
        <div style={{ fontSize: 22, fontWeight: 760, paddingBottom: 12 }}>{scene.store}</div>
      </div>
      <div style={{ width: R ? 260 : 290, height: 18, borderRadius: 9, background: '#9A9CA3' }} />
      <span style={{ fontSize: R ? 24 : 26, fontWeight: 720, color: C.muted }}>STORE KA QR</span>
    </div>
  );
  const scanLine = interpolate((frame - scanF) % 40, [0, 40], [0, 1]);
  const phoneW = R ? 300 : 330;
  const phone = (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10 }}>
      <div style={{ width: phoneW, height: phoneW * 1.9, background: C.ink, borderRadius: 46, padding: 14 }}>
        <div style={{ position: 'relative', height: '100%', background: st === 'scan' || st === 'idle' ? '#2B3445' : '#F6F8F4', borderRadius: 34, overflow: 'hidden', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 16, padding: 20 }}>
          {st === 'idle' || st === 'scan' ? (
            <div style={{ position: 'relative', width: 200, height: 200, opacity: st === 'scan' ? 1 : 0.3 }}>
              {[[0, 0], [1, 0], [0, 1], [1, 1]].map(([x, y], i) => <div key={i} style={{ position: 'absolute', left: x ? undefined : 0, right: x ? 0 : undefined, top: y ? undefined : 0, bottom: y ? 0 : undefined, width: 46, height: 46, borderColor: C.lime, borderStyle: 'solid', borderWidth: `${y ? 0 : 6}px ${x ? 6 : 0}px ${y ? 6 : 0}px ${x ? 0 : 6}px` }} />)}
              <div style={{ position: 'absolute', inset: 30, background: C.surface, borderRadius: 6, display: 'grid', placeItems: 'center' }}>{qr(120)}</div>
              {st === 'scan' ? <div style={{ position: 'absolute', left: 10, right: 10, top: 10 + scanLine * 180, height: 4, background: RED, boxShadow: '0 0 12px rgba(229,72,77,0.8)' }} /> : null}
            </div>
          ) : st === 'check' ? (
            <>
              <div style={{ fontSize: 22, fontWeight: 720, color: C.muted }}>PAYING TO</div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: 30, fontWeight: 800 }}>{scene.store}<Tick size={34} on={pop(checkF, 'snappy')} /></div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: 60, fontWeight: 820, letterSpacing: '-0.03em' }}>{scene.amount}<Tick size={38} on={pop(checkF + 10, 'snappy')} /></div>
            </>
          ) : st === 'pin' ? (
            <>
              <div style={{ fontSize: 26, fontWeight: 780 }}>Enter UPI PIN</div>
              <div style={{ fontSize: 44, fontWeight: 820, letterSpacing: '0.18em' }}>{'●'.repeat(dots)}<span style={{ color: '#C9CBD1' }}>{'○'.repeat(6 - dots)}</span></div>
              <div style={{ background: C.lime, border: `2px solid ${C.ink}`, borderRadius: 999, padding: '4px 16px', fontSize: 22, fontWeight: 800 }}>Customer khud</div>
            </>
          ) : (
            <>
              <div style={{ width: 100, height: 100, borderRadius: '50%', background: GREEN, display: 'grid', placeItems: 'center' }}><svg width={56} height={56} viewBox="0 0 24 24"><path d="M4 12.5 L10 18 L20 6" fill="none" stroke="#fff" strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" /></svg></div>
              <div style={{ fontSize: 48, fontWeight: 820 }}>{scene.amount}</div>
              <div style={{ fontSize: 26, fontWeight: 760, color: GREEN }}>Paid</div>
            </>
          )}
        </div>
      </div>
      <span style={{ fontSize: R ? 24 : 26, fontWeight: 720, color: C.muted }}>CUSTOMER KA PHONE</span>
    </div>
  );
  const rp = pop(recF, 'pop');
  const store = (
    <div style={{ display: 'flex', flexDirection: R ? 'row' : 'column', alignItems: 'center', gap: 16, opacity: frame >= recF ? 1 : 0.3 }}>
      <svg width={R ? 170 : 190} height={R ? 150 : 170} viewBox="0 0 200 180">
        <rect x={20} y={40} width={130} height={120} rx={30} fill="#3A3D45" />
        {Array.from({ length: 4 }, (_, r) => Array.from({ length: 4 }, (_, c) => <circle key={`${r}${c}`} cx={50 + c * 22} cy={70 + r * 22} r={5} fill="#8E9098" />))}
        <circle cx={132} cy={56} r={8} fill={frame >= recF ? C.lime : '#24262B'} />
        {frame >= recF ? [0, 1, 2].map((i) => <path key={i} d={`M${162 + i * 12} ${80 - i * 10} Q${176 + i * 16} 100 ${162 + i * 12} ${120 + i * 10}`} fill="none" stroke={C.ink} strokeWidth={6} strokeLinecap="round" opacity={0.35 + 0.65 * Math.max(0, Math.sin(frame / 5 - i))} />) : null}
      </svg>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 10, alignItems: R ? 'flex-start' : 'center' }}>
        <div style={{ background: C.ink, color: C.surface, borderRadius: 16, padding: '10px 18px', fontSize: R ? 28 : 30, fontWeight: 760, transform: `scale(${frame >= recF ? 0.85 + 0.15 * rp : 1})` }}>“{scene.amount} received”</div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 10, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '6px 18px', fontSize: R ? 26 : 28, fontWeight: 800, opacity: frame >= recF + 10 ? 1 : 0 }}><Tick size={32} on={1} />POS: UPI received</div>
      </div>
    </div>
  );
  const hp = pop(handF, 'snappy');
  const hands = scene.hands && frame >= handF ? (
    <div style={{ alignSelf: 'center', display: 'flex', alignItems: 'center', gap: 12, background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '8px 24px 8px 10px', fontSize: R ? 28 : 30, fontWeight: 760, opacity: hp, transform: `scale(${0.85 + 0.15 * hp})` }}>
      <span style={{ width: 44, height: 44, borderRadius: '50%', background: RED, display: 'grid', placeItems: 'center' }}><Icon name="hands" size={28} strokeWidth={2.4} color={C.surface} /></span>{scene.hands.text}
    </div>
  ) : null;
  const arrow = (on: boolean) => <div style={{ fontSize: R ? 50 : 60, fontWeight: 800, color: on ? C.ink : C.borderStrong }}>→</div>;
  return R ? (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14 }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>{standee}{arrow(frame >= scanF)}{phone}</div>
      {store}
      {hands}
    </div>
  ) : (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 16 }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 34 }}>{standee}{arrow(frame >= scanF)}{phone}{arrow(frame >= recF)}{store}</div>
      {hands}
    </div>
  );
};

// ---------- reconcile

export const Reconcile: React.FC<{ scene: Extract<Scene, { type: 'reconcile' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const modesF = cue(scene.modes, 10), wrongF = cue(scene.wrong), fixF = cue(scene.fix), matchF = cue(scene.match);
  const fx = interpolate(frame - fixF, [0, 24], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const fixed = frame >= fixF;
  const selected = fixed ? 'UPI' : 'Cash';
  const mp = pop(modesF, 'soft');
  const strip = (
    <div style={{ display: 'flex', alignItems: 'center', gap: R ? 12 : 18, flexWrap: 'wrap', opacity: Math.min(1, mp * 1.5), transform: `translateY(${(1 - mp) * 20}px)` }}>
      <span style={{ fontSize: R ? 28 : 30, fontWeight: 760 }}>Bill {scene.amount} · aaya UPI se · POS mode:</span>
      {['Cash', 'Card', 'UPI'].map((m) => {
        const on = m === selected;
        const bad = on && !fixed;
        return (
          <span key={m} style={{ display: 'flex', alignItems: 'center', gap: 8, borderRadius: 14, padding: '8px 18px', fontSize: R ? 28 : 30, fontWeight: 800, background: on ? (bad ? '#FBEDEC' : C.lime) : C.surface, border: `3px solid ${on ? (bad ? RED : C.ink) : C.borderStrong}`, color: bad ? RED : C.ink, transform: on && fixed ? `scale(${0.9 + 0.1 * pop(fixF, 'pop')})` : undefined }}>
            <ModeIcon mode={m.toLowerCase() as 'cash' | 'card' | 'upi'} size={30} color={bad ? RED : C.ink} />{m}{bad ? ' ✕' : on ? ' ✓' : ''}
          </span>
        );
      })}
    </div>
  );
  const cols = R ? '1.5fr 1fr 1fr 0.9fr' : '2fr 1fr 1fr 1fr';
  const head = (
    <div style={{ display: 'grid', gridTemplateColumns: cols, gap: 12, padding: R ? '10px 18px' : '12px 26px', background: C.ink, color: C.surface, borderRadius: '18px 18px 0 0', fontSize: R ? 20 : 22, fontWeight: 760, letterSpacing: '0.08em' }}>
      <span>CLOSING</span><span style={{ textAlign: 'right' }}>POS KEHTA HAI</span><span style={{ textAlign: 'right' }}>ASLI</span><span style={{ textAlign: 'right' }}>FARQ</span>
    </div>
  );
  const rows = scene.rows.map((r, i) => {
    const f = cue(r, 30 + i * 20);
    const p = pop(f, 'snappy');
    const pos = r.fixedPos !== undefined ? r.pos + (r.fixedPos - r.pos) * fx : r.pos;
    const diff = r.actual - pos;
    const showDiff = frame >= wrongF || fixed;
    const okRow = Math.abs(diff) < 1;
    const tone = okRow ? GREEN : diff < 0 ? RED : AMBER;
    return (
      <div key={i} style={{ display: 'grid', gridTemplateColumns: cols, gap: 12, alignItems: 'center', padding: R ? '16px 18px' : '18px 26px', borderTop: `2px solid ${C.border}`, background: showDiff && !okRow ? (diff < 0 ? 'rgba(229,72,77,0.08)' : 'rgba(233,162,59,0.12)') : C.surface, opacity: frame >= f ? Math.min(1, p * 1.5) : 0.2, fontSize: R ? 28 : 32, fontWeight: 720 }}>
        <span style={{ display: 'flex', alignItems: 'center', gap: 12 }}><ModeIcon mode={(['cash', 'card', 'upi'] as const)[i] ?? 'cash'} size={R ? 34 : 38} />{r.label}</span>
        <span style={{ textAlign: 'right', fontVariantNumeric: 'tabular-nums' }}>{inr(pos)}</span>
        <span style={{ textAlign: 'right', fontVariantNumeric: 'tabular-nums' }}>{inr(r.actual)}</span>
        <span style={{ textAlign: 'right', fontWeight: 820, color: showDiff ? tone : C.mutedSoft }}>{!showDiff ? '…' : okRow ? '✓ 0' : `${diff > 0 ? '+' : '−'}${inr(Math.abs(diff))}`}</span>
      </div>
    );
  });
  const mtp = pop(matchF, 'pop');
  return (
    <div style={{ width: R ? 940 : 1400, fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 18 : 22 }}>
      {strip}
      <div style={{ border: `3px solid ${C.ink}`, borderRadius: 20, overflow: 'hidden', background: C.surface }}>
        {head}
        {rows}
      </div>
      {scene.match && frame >= matchF ? (
        <div style={{ alignSelf: 'center', display: 'flex', alignItems: 'center', gap: 14, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 28px 10px 12px', fontSize: R ? 34 : 38, fontWeight: 820, transform: `scale(${0.75 + 0.25 * mtp})` }}><Tick size={44} on={mtp} />{scene.match.text}</div>
      ) : null}
    </div>
  );
};

// ---------- keyrecap

export const KeyRecap: React.FC<{ scene: Extract<Scene, { type: 'keyrecap' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const fs = scene.keys.map((k, i) => cue(k, 20 + i * 30));
  const enterF = cue(scene.enter, 200);
  const done = frame >= enterF;
  const k0 = pop(0, 'soft');
  const key = (f: number, label: React.ReactNode, wide = false, idx = 0) => {
    const on = frame >= f;
    const press = on ? interpolate(frame - f, [0, 4, 10], [0, 1, 0], clamp) : 0;
    return (
      <div key={idx} style={{ gridColumn: wide ? '1 / -1' : undefined, height: wide ? (R ? 110 : 100) : R ? 150 : 128, borderRadius: 24, background: on ? (wide ? C.ink : C.lime) : C.surface, color: on && wide ? C.lime : C.ink, border: `3px solid ${C.ink}`, boxShadow: `0 ${10 - 7 * press}px 0 ${C.ink}`, transform: `translateY(${7 * press}px)`, display: 'flex', alignItems: 'center', gap: 16, padding: '0 26px', fontSize: wide ? (R ? 40 : 42) : R ? 36 : 38, fontWeight: 800, letterSpacing: '-0.02em', justifyContent: wide ? 'center' : 'flex-start' }}>
        {label}
      </div>
    );
  };
  return (
    <div style={{ width: R ? 920 : 1180, fontFamily: FONT, color: C.ink, background: C.sunken, border: `3px solid ${C.ink}`, borderRadius: 34, padding: R ? 26 : 30, opacity: Math.min(1, k0 * 1.5), transform: `translateY(${(1 - k0) * 40}px)` }}>
      <div style={{ background: '#1F2633', color: done ? C.lime : C.surface, borderRadius: 18, padding: R ? '18px 24px' : '18px 28px', marginBottom: 20, display: 'flex', alignItems: 'center', justifyContent: 'space-between', fontSize: R ? 36 : 38, fontWeight: 800 }}>
        <span>{done ? `✓ ${scene.enter.text}` : 'Yaad rakhiye'}</span>
        <span style={{ fontSize: 22, fontWeight: 720, color: '#8E9AAD', letterSpacing: '0.1em' }}>POS</span>
      </div>
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: R ? 18 : 20 }}>
        {scene.keys.map((k, i) => key(fs[i], <><span style={{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: R ? 26 : 26, color: frame >= fs[i] ? C.ink : C.mutedSoft }}>{i + 1}</span>{k.text}</>, false, i))}
        {key(enterF, 'ENTER ↵', true, 99)}
      </div>
    </div>
  );
};
