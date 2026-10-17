import React from 'react';
import { interpolate } from 'remotion';
import { C, FONT } from '../brand';
import { useLayout } from '../context';
import type { Scene } from '../types';
import { Icon } from '../components/Icon';
import { RED, Tick, clamp, useCue } from './Counter';

// Confirming UPI before billing (course 4): customer's screen vs the store's
// device, the store-side check, the PIN rule, a pending payment on hold and a
// stamp recap.

const AMBER = '#E9A23B';
const GREEN = '#2F8F4E';

const Check: React.FC<{ size: number; color?: string }> = ({ size, color = '#fff' }) => (
  <svg width={size} height={size} viewBox="0 0 24 24"><path d="M4 12.5 L10 18 L20 6" fill="none" stroke={color} strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" /></svg>
);

const Soundbox: React.FC<{ size: number; on: boolean; loud: boolean; frame: number }> = ({ size, on, loud, frame }) => (
  <svg width={size} height={size * 0.85} viewBox="0 0 200 170">
    <rect x={10} y={30} width={140} height={130} rx={32} fill="#3A3D45" />
    {Array.from({ length: 4 }, (_, r) => Array.from({ length: 4 }, (_, c) => <circle key={`${r}${c}`} cx={45 + c * 24} cy={62 + r * 24} r={5} fill="#8E9098" />))}
    <circle cx={128} cy={48} r={8} fill={on ? C.lime : '#24262B'} />
    {loud ? [0, 1, 2].map((i) => <path key={i} d={`M${160 + i * 12} ${74 - i * 10} Q${174 + i * 16} 96 ${160 + i * 12} ${118 + i * 10}`} fill="none" stroke={C.ink} strokeWidth={6} strokeLinecap="round" opacity={0.35 + 0.65 * Math.max(0, Math.sin(frame / 5 - i))} />) : null}
  </svg>
);

// ---------- twoscreens

export const TwoScreens: React.FC<{ scene: Extract<Scene, { type: 'twoscreens' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const ruleF = cue(scene.rule), npF = cue(scene.notProof, 60), storeF = cue(scene.store);
  const lastTrap = scene.traps.length ? cue(scene.traps[scene.traps.length - 1]) : Infinity;
  const k = pop(2, 'soft');
  const PW = R ? 270 : 300;
  const np = pop(npF, 'pop');
  const phone = (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10 }}>
      <span style={{ fontSize: R ? 22 : 24, fontWeight: 740, color: C.muted, letterSpacing: '0.06em' }}>CUSTOMER KA SCREEN</span>
      <div style={{ position: 'relative', width: PW, height: PW * 1.85, background: C.ink, borderRadius: 42, padding: 13, opacity: Math.min(1, k * 1.5) }}>
        <div style={{ height: '100%', background: '#E6F4E8', borderRadius: 30, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 14 }}>
          <div style={{ width: 96, height: 96, borderRadius: '50%', background: GREEN, display: 'grid', placeItems: 'center' }}><Check size={54} /></div>
          <div style={{ fontSize: R ? 44 : 50, fontWeight: 820, letterSpacing: '-0.03em' }}>{scene.amount}</div>
          <div style={{ fontSize: R ? 24 : 26, fontWeight: 760, color: GREEN }}>Payment Successful</div>
        </div>
        {frame >= lastTrap ? [0, 1, 2].map((i) => <div key={i} style={{ position: 'absolute', right: -36 - i * 20, top: '40%', width: 20 + i * 16, height: 60 + i * 30, marginTop: -(30 + i * 15), borderRadius: '0 60px 60px 0', borderRight: `6px solid ${AMBER}`, opacity: 0.35 + 0.65 * Math.max(0, Math.sin(frame / 5 - i)) }} />) : null}
        {frame >= npF ? (
          <div style={{ position: 'absolute', left: '50%', top: '60%', transform: `translate(-50%, -50%) rotate(-14deg) scale(${1.5 - 0.5 * np})`, opacity: Math.min(1, np * 1.5), border: `6px solid ${RED}`, color: RED, background: 'rgba(255,255,255,0.88)', borderRadius: 14, padding: '6px 18px', fontSize: R ? 38 : 42, fontWeight: 850, letterSpacing: '0.06em', whiteSpace: 'nowrap' }}>PROOF NAHI</div>
        ) : null}
      </div>
    </div>
  );
  const traps = (
    <div style={{ display: 'flex', flexDirection: 'column', gap: R ? 10 : 14, minWidth: R ? 0 : 380 }}>
      {scene.traps.map((t, i) => {
        const f = cue(t, 80 + i * 30);
        const p = pop(f, 'snappy');
        return frame >= f ? (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 12, background: '#FBEDEC', border: `3px solid ${RED}`, borderRadius: 16, padding: R ? '10px 14px' : '12px 18px', fontSize: R ? 26 : 30, fontWeight: 760, color: '#8A2B2E', opacity: Math.min(1, p * 1.5), transform: `translateX(${(1 - p) * 24}px)` }}>
            <span style={{ width: 34, height: 34, borderRadius: '50%', background: RED, color: C.surface, display: 'grid', placeItems: 'center', fontWeight: 850, fontSize: 22, flexShrink: 0 }}>!</span>{t.text}
          </div>
        ) : null;
      })}
    </div>
  );
  const sp = pop(storeF, 'soft');
  const store = (
    <div style={{ display: 'flex', flexDirection: R ? 'row' : 'column', alignItems: 'center', gap: R ? 16 : 14, opacity: frame >= storeF ? Math.min(1, sp * 1.5) : 0.25 }}>
      {!R ? <span style={{ fontSize: 24, fontWeight: 740, color: C.muted, letterSpacing: '0.06em' }}>STORE KA DEVICE</span> : null}
      <Soundbox size={R ? 150 : 200} on={false} loud={false} frame={frame} />
      <div style={{ background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 18, padding: R ? '12px 18px' : '14px 22px', fontSize: R ? 26 : 30, fontWeight: 760, maxWidth: R ? 520 : 360, textAlign: R ? 'left' : 'center' }}>{scene.store.text}</div>
    </div>
  );
  const rp = pop(ruleF, 'pop');
  const rule = scene.rule ? (
    <div style={{ alignSelf: 'center', display: 'flex', alignItems: 'center', gap: 12, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '8px 26px 8px 10px', fontSize: R ? 30 : 34, fontWeight: 820, opacity: frame >= ruleF ? 1 : 0, transform: `scale(${frame >= ruleF ? 0.8 + 0.2 * rp : 0.8})` }}><Tick size={40} on={rp} />{scene.rule.text}</div>
  ) : null;
  return R ? (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: 16 }}>
      {rule}
      <div style={{ display: 'flex', alignItems: 'center', gap: 24 }}>{phone}{traps}</div>
      {store}
    </div>
  ) : (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: 14 }}>
      {rule}
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 56 }}>{phone}{traps}{store}</div>
    </div>
  );
};

// ---------- merchantcheck

export const MerchantCheck: React.FC<{ scene: Extract<Scene, { type: 'merchantcheck' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const devIcon = (t: string) => (/sound/i.test(t) ? 'volume' : /pos/i.test(t) ? 'store' : 'phone') as 'volume' | 'store' | 'phone';
  const cf = scene.checks.map((c, i) => cue(c, 80 + i * 20));
  const firstCheck = cf[0];
  const noneF = cue(scene.none);
  const cardP = pop(firstCheck - 10, 'soft');
  const ring = (i: number) => (frame >= cf[i] ? { border: `4px solid ${C.ink}`, background: 'rgba(197,248,42,0.35)' } : { border: '4px solid transparent' });
  const devices = (
    <div style={{ display: 'flex', alignItems: 'center', gap: 14, flexWrap: 'wrap', justifyContent: 'center' }}>
      <span style={{ fontSize: R ? 26 : 28, fontWeight: 740, color: C.muted }}>Pakka proof, store ka apna:</span>
      {scene.devices.map((d, i) => {
        const f = cue(d, 10 + i * 12);
        const p = pop(f, 'pop');
        const on = frame >= f;
        // A hint device (the soundbox) is drawn as a dashed, muted chip so it never reads as proof.
        return (
          <span key={i} style={{ display: 'flex', alignItems: 'center', gap: 10, background: d.hint ? 'transparent' : on ? C.ink : C.sunken, color: d.hint ? (on ? C.muted : C.mutedSoft) : on ? C.surface : C.mutedSoft, border: d.hint ? `3px dashed ${on ? C.borderStrong : C.border}` : '3px solid transparent', borderRadius: 999, padding: '5px 20px 5px 12px', marginLeft: d.hint ? 10 : 0, fontSize: d.hint ? (R ? 24 : 26) : R ? 28 : 30, fontWeight: d.hint ? 720 : 780, transform: `scale(${on ? 0.85 + 0.15 * p : 0.95})` }}>
            <Icon name={devIcon(d.text)} size={d.hint ? 26 : 30} strokeWidth={2.4} color={d.hint ? C.mutedSoft : on ? C.lime : C.mutedSoft} />{d.text}
          </span>
        );
      })}
    </div>
  );
  const card = (
    <div style={{ width: R ? 900 : 760, background: '#1F2633', color: C.surface, borderRadius: 26, padding: R ? '22px 26px' : '26px 32px', opacity: frame >= firstCheck - 10 ? Math.min(1, cardP * 1.5) : 0.2, transform: `translateY(${(1 - cardP) * 24}px)`, boxShadow: '0 40px 70px -40px rgba(21,23,28,0.6)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 22, fontWeight: 720, color: '#8E9AAD', letterSpacing: '0.08em' }}><span>MERCHANT APP · STORE</span><span>NAYA PAYMENT</span></div>
      <div style={{ display: 'flex', alignItems: 'center', gap: 18, marginTop: 16 }}>
        <div style={{ ...ring(0), borderRadius: 16, padding: '4px 14px', fontSize: R ? 66 : 72, fontWeight: 840, letterSpacing: '-0.03em' }}>{scene.amount}</div>
        <div style={{ ...ring(1), borderRadius: 16, padding: 6 }}><span style={{ display: 'inline-block', background: GREEN, borderRadius: 999, padding: '6px 18px', fontSize: R ? 28 : 30, fontWeight: 820 }}>SUCCESS</span></div>
      </div>
      <div style={{ display: 'flex', alignItems: 'center', gap: 14, marginTop: 14, fontSize: R ? 28 : 30, fontWeight: 700, color: '#B9C3D3' }}>
        <span>Received via UPI</span>
        <span style={{ ...ring(2), borderRadius: 12, padding: '2px 12px', color: C.surface }}>{scene.time}</span>
      </div>
    </div>
  );
  const checks = (
    <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: R ? 8 : 12 }}>
      {scene.checks.map((c, i) => {
        const p = pop(cf[i], 'snappy');
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14, padding: R ? '8px 0' : '12px 0', borderBottom: `2px solid ${C.border}`, opacity: frame >= cf[i] ? 1 : 0.3 }}>
            <Tick size={R ? 40 : 44} on={frame >= cf[i] ? p : 0} />
            <span style={{ width: R ? 140 : 150, fontSize: R ? 26 : 28, fontWeight: 740, color: C.muted }}>{c.k}</span>
            <span style={{ fontSize: R ? 32 : 34, fontWeight: 780 }}>{c.v}</span>
          </div>
        );
      })}
    </div>
  );
  const nP = pop(noneF, 'pop');
  const none = scene.none && frame >= noneF ? (
    <div style={{ alignSelf: 'center', display: 'flex', alignItems: 'center', gap: 14, background: RED, color: C.surface, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '8px 26px 8px 10px', fontSize: R ? 30 : 32, fontWeight: 800, transform: `scale(${0.75 + 0.25 * nP})` }}>
      <span style={{ width: 44, height: 44, borderRadius: '50%', background: C.surface, display: 'grid', placeItems: 'center' }}><Icon name="cross" size={24} strokeWidth={3} color={RED} /></span>{scene.none.text}
    </div>
  ) : <div style={{ height: R ? 60 : 62 }} />;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 20 : 22 }}>
      {devices}
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'stretch' : 'center', gap: R ? 16 : 44 }}>{card}{checks}</div>
      {none}
    </div>
  );
};

// ---------- pinflow

export const PinFlow: React.FC<{ scene: Extract<Scene, { type: 'pinflow' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const inF = cue(scene.inn, 20), outF = cue(scene.out, 60), reqF = cue(scene.request, 120), decF = cue(scene.decline, 180);
  const lane = (kind: 'in' | 'out', f: number) => {
    const p = pop(f, 'soft');
    const on = frame >= f;
    const inn = kind === 'in';
    const flow = interpolate((frame - f) % 45, [0, 45], [0, 1]);
    return (
      <div style={{ display: 'flex', alignItems: 'center', gap: 16, background: C.surface, border: `3px solid ${on ? (inn ? C.ink : RED) : C.borderStrong}`, borderRadius: 22, padding: R ? '14px 18px' : '16px 22px', opacity: on ? Math.min(1, p * 1.5) : 0.25, transform: `translateX(${(1 - p) * -24}px)` }}>
        <div style={{ width: 70, height: 70, borderRadius: 16, background: inn ? C.lime : '#FBEDEC', border: `3px solid ${inn ? C.ink : RED}`, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
          <Icon name={inn ? 'rupee' : 'lock'} size={40} strokeWidth={2.6} color={inn ? C.ink : RED} />
        </div>
        <div style={{ flex: 1 }}>
          <div style={{ fontSize: R ? 32 : 36, fontWeight: 820 }}>{inn ? 'Paisa lena' : 'UPI PIN / fingerprint se approve'}</div>
          <div style={{ fontSize: R ? 26 : 28, fontWeight: 700, color: inn ? GREEN : RED }}>{inn ? 'PIN ya approval ki zaroorat nahi' : 'Paisa jaata hai, aata nahi'}</div>
        </div>
        <div style={{ position: 'relative', width: R ? 130 : 170, height: 40 }}>
          <div style={{ position: 'absolute', left: 0, right: 0, top: 18, height: 4, background: inn ? GREEN : RED, opacity: 0.4 }} />
          {on ? <div style={{ position: 'absolute', top: 6, left: `${(inn ? 1 - flow : flow) * 80}%`, width: 28, height: 28, borderRadius: '50%', background: inn ? GREEN : RED, color: C.surface, display: 'grid', placeItems: 'center', fontSize: 18, fontWeight: 850 }}>₹</div> : null}
          <div style={{ position: 'absolute', [inn ? 'left' : 'right']: -6, top: 4, fontSize: 30, fontWeight: 850, color: inn ? GREEN : RED }}>{inn ? '◀' : '▶'}</div>
        </div>
      </div>
    );
  };
  const rp = pop(reqF, 'soft'), dp = pop(decF, 'pop');
  const st = interpolate(frame - decF, [0, 12], [0, 1], clamp);
  const phone = (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10, opacity: frame >= reqF ? Math.min(1, rp * 1.5) : 0.2, transform: `translateY(${(1 - rp) * 30}px)` }}>
      <span style={{ fontSize: R ? 22 : 24, fontWeight: 740, color: C.muted, letterSpacing: '0.06em' }}>STORE KA PHONE</span>
      <div style={{ width: R ? 300 : 330, height: R ? 420 : 480, background: C.ink, borderRadius: 40, padding: 13 }}>
        <div style={{ position: 'relative', height: '100%', background: '#2B3445', borderRadius: 28, display: 'flex', alignItems: 'center', justifyContent: 'center', padding: 16 }}>
          <div style={{ width: '100%', background: C.surface, borderRadius: 20, padding: '20px 18px', textAlign: 'center' }}>
            <div style={{ fontSize: 22, fontWeight: 740, color: C.muted, letterSpacing: '0.06em' }}>APPROVE REQUEST</div>
            <div style={{ fontSize: R ? 26 : 28, fontWeight: 760, marginTop: 8 }}>Approve karke pay karein</div>
            <div style={{ fontSize: R ? 50 : 54, fontWeight: 840, letterSpacing: '-0.03em' }}>{scene.request.amount}</div>
            {scene.request.note ? <div style={{ fontSize: R ? 20 : 22, fontWeight: 700, color: C.muted, background: C.sunken, borderRadius: 10, padding: '4px 8px' }}>Note: “{scene.request.note}”</div> : null}
            <div style={{ display: 'flex', gap: 10, marginTop: 14 }}>
              <div style={{ position: 'relative', flex: 1, background: frame >= decF ? '#FBEDEC' : GREEN, color: frame >= decF ? RED : C.surface, border: `3px solid ${frame >= decF ? RED : GREEN}`, borderRadius: 14, padding: '10px 0', fontSize: 26, fontWeight: 800 }}>
                Approve
                {frame >= decF ? <div style={{ position: 'absolute', left: 8, right: 8, top: '50%', height: 4, background: RED, transform: `scaleX(${st})`, transformOrigin: 'left' }} /> : null}
              </div>
              <div style={{ flex: 1, background: frame >= decF ? C.lime : C.sunken, border: `3px solid ${C.ink}`, borderRadius: 14, padding: '10px 0', fontSize: 26, fontWeight: 800 }}>Decline</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
  const chip = frame >= decF ? (
    <div style={{ alignSelf: R ? 'center' : 'flex-start', display: 'flex', alignItems: 'center', gap: 12, background: C.ink, color: C.surface, borderRadius: 999, padding: '8px 24px 8px 10px', fontSize: R ? 28 : 30, fontWeight: 780, transform: `scale(${0.8 + 0.2 * dp})` }}>
      <span style={{ width: 40, height: 40, borderRadius: '50%', background: RED, display: 'grid', placeItems: 'center' }}><Icon name="cross" size={24} strokeWidth={3} color={C.surface} /></span>{scene.decline.text}
    </div>
  ) : null;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'center', gap: R ? 18 : 56 }}>
      <div style={{ flex: R ? undefined : 1, width: R ? '100%' : undefined, display: 'flex', flexDirection: 'column', gap: R ? 14 : 20 }}>
        {lane('in', inF)}
        {lane('out', outF)}
        {!R ? chip : null}
      </div>
      {phone}
      {R ? chip : null}
    </div>
  );
};

// ---------- pendinghold

export const PendingHold: React.FC<{ scene: Extract<Scene, { type: 'pendinghold' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const holdF = cue(scene.hold, 30), sayF = cue(scene.say), checkF = cue(scene.check), dblF = cue(scene.double), mgrF = cue(scene.manager);
  const hp = pop(holdF, 'pop');
  const k = pop(2, 'soft');
  const spin = (frame / 30) * 180;
  const bill = (
    <div style={{ position: 'relative', width: R ? 460 : 520, background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 24, padding: R ? '22px 26px' : '26px 30px', opacity: Math.min(1, k * 1.5), flexShrink: 0 }}>
      <div style={{ fontSize: 22, fontWeight: 740, color: C.muted, letterSpacing: '0.08em' }}>POS · BILL #2431</div>
      <div style={{ fontSize: R ? 60 : 66, fontWeight: 840, letterSpacing: '-0.03em', marginTop: 4 }}>{scene.amount}</div>
      <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginTop: 12, background: '#FFF1D6', border: `3px solid ${AMBER}`, borderRadius: 999, padding: '6px 18px 6px 8px', alignSelf: 'flex-start', width: 'fit-content', fontSize: R ? 28 : 30, fontWeight: 800 }}>
        <span style={{ width: 36, height: 36, display: 'grid', placeItems: 'center', transform: `rotate(${spin}deg)` }}>
          <svg width={30} height={30} viewBox="0 0 24 24"><path d="M6 3 h12 M6 21 h12 M7 3 c0 6 10 6 10 9 s-10 3 -10 9 M17 3 c0 6 -10 6 -10 9 s10 3 10 9" fill="none" stroke={C.ink} strokeWidth={2} strokeLinecap="round" /></svg>
        </span>
        UPI: PENDING
      </div>
      <div style={{ marginTop: 18, borderRadius: 14, padding: '12px 0', textAlign: 'center', fontSize: R ? 28 : 30, fontWeight: 800, background: frame >= holdF ? C.sunken : C.ink, color: frame >= holdF ? C.mutedSoft : C.surface, textDecoration: frame >= holdF ? 'line-through' : 'none' }}>Bill close</div>
      {frame >= holdF ? (
        <div style={{ position: 'absolute', right: -18, top: 22, transform: `rotate(10deg) scale(${1.6 - 0.6 * hp})`, opacity: Math.min(1, hp * 1.5), border: `6px solid ${AMBER}`, color: '#9A5B05', background: 'rgba(255,255,255,0.9)', borderRadius: 14, padding: '4px 18px', fontSize: R ? 44 : 50, fontWeight: 860, letterSpacing: '0.08em' }}>HOLD</div>
      ) : null}
    </div>
  );
  const sp = pop(sayF, 'soft');
  const say = frame >= sayF ? (
    <div style={{ background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 26, padding: R ? '16px 22px' : '20px 26px', fontSize: R ? 32 : 34, fontWeight: 760, lineHeight: 1.25, opacity: Math.min(1, sp * 1.5), transform: `translateY(${(1 - sp) * 20}px)` }}>
      <div style={{ fontSize: 22, fontWeight: 720, color: C.muted, letterSpacing: '0.08em', marginBottom: 4 }}>VINAMRATA SE</div>“{scene.say.text}”
    </div>
  ) : null;
  const cp = pop(checkF, 'snappy');
  const check = frame >= checkF ? (
    <div style={{ display: 'flex', alignItems: 'center', gap: 12, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '8px 22px 8px 10px', fontSize: R ? 28 : 30, fontWeight: 800, alignSelf: 'flex-start', transform: `scale(${0.85 + 0.15 * cp})`, transformOrigin: 'left center' }}><Tick size={38} on={cp} />{scene.check.text}</div>
  ) : null;
  const dp = pop(dblF, 'soft');
  const dbl = frame >= dblF ? (
    <div style={{ display: 'flex', alignItems: 'center', gap: 16, background: '#FBEDEC', border: `3px solid ${RED}`, borderRadius: 20, padding: R ? '10px 16px' : '12px 20px', opacity: Math.min(1, dp * 1.5) }}>
      <div style={{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: R ? 24 : 26, fontWeight: 700, lineHeight: 1.5 }}>
        <div>CUSTOMER KA BANK</div>
        <div>− {scene.amount}  UPI</div>
        <div style={{ color: RED }}>− {scene.amount}  UPI</div>
      </div>
      <div style={{ fontSize: R ? 28 : 30, fontWeight: 800, color: '#8A2B2E' }}>Do baar kat sakta hai</div>
    </div>
  ) : null;
  const mp = pop(mgrF, 'snappy');
  const mgr = scene.manager && frame >= mgrF ? (
    <div style={{ display: 'flex', alignItems: 'center', gap: 10, background: C.ink, color: C.surface, borderRadius: 999, padding: '8px 22px 8px 10px', fontSize: R ? 26 : 28, fontWeight: 760, alignSelf: 'flex-start', transform: `scale(${0.85 + 0.15 * mp})`, transformOrigin: 'left center' }}><span style={{ width: 36, height: 36, borderRadius: '50%', background: C.lime, display: 'grid', placeItems: 'center' }}><Icon name="user" size={22} strokeWidth={2.6} /></span>{scene.manager.text}</div>
  ) : null;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'center' : 'center', gap: R ? 18 : 50 }}>
      {bill}
      <div style={{ flex: 1, width: R ? '100%' : undefined, display: 'flex', flexDirection: 'column', gap: R ? 12 : 18 }}>
        {say}
        {check}
        {dbl}
        {mgr}
      </div>
    </div>
  );
};

// ---------- stamprecap

export const StampRecap: React.FC<{ scene: Extract<Scene, { type: 'stamprecap' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const fs = scene.items.map((it, i) => cue(it, 20 + i * 30));
  const sealF = cue(scene.seal, 200);
  const sp = pop(sealF, 'pop');
  const shake = frame >= sealF && frame < sealF + 8 ? Math.sin((frame - sealF) * 2.4) * 4 : 0;
  const k = pop(0, 'soft');
  return (
    <div style={{ position: 'relative', width: R ? 880 : 1100, fontFamily: FONT, color: C.ink, background: '#FFFDF7', border: `2px solid ${C.borderStrong}`, borderRadius: 18, padding: R ? '34px 36px' : '36px 48px', boxShadow: '0 40px 80px -46px rgba(21,23,28,0.5)', opacity: Math.min(1, k * 1.5), transform: `translate(${shake}px, ${(1 - k) * 40}px)` }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', borderBottom: `3px dashed ${C.borderStrong}`, paddingBottom: 14 }}>
        <span style={{ fontSize: R ? 28 : 30, fontWeight: 760, letterSpacing: '0.12em', color: C.muted }}>UPI · BILL CLOSE SE PEHLE</span>
        <span style={{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: 24, fontWeight: 700, color: C.muted }}>YAAD RAKHIYE</span>
      </div>
      {scene.items.map((it, i) => {
        const p = frame >= fs[i] ? pop(fs[i], 'snappy') : 0;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 18, padding: R ? '16px 0' : '16px 0', borderBottom: `2px dashed ${C.border}`, opacity: frame >= fs[i] ? 1 : 0.25 }}>
            <Tick size={R ? 46 : 48} on={p} />
            <span style={{ fontSize: R ? 40 : 42, fontWeight: 780, letterSpacing: '-0.02em' }}>{it.text}</span>
          </div>
        );
      })}
      {frame >= sealF ? (
        <div style={{ position: 'absolute', right: R ? 30 : 60, bottom: R ? -150 : -24, width: R ? 250 : 270, height: R ? 250 : 270, borderRadius: '50%', border: `10px solid ${C.ink}`, background: C.lime, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', transform: `rotate(-14deg) scale(${1.8 - 0.8 * sp})`, opacity: Math.min(1, sp * 2), boxShadow: '0 20px 40px -20px rgba(21,23,28,0.5)' }}>
          <Check size={74} color={C.ink} />
          <span style={{ fontSize: R ? 30 : 32, fontWeight: 860, letterSpacing: '0.02em', textTransform: 'uppercase' }}>{scene.stamp}</span>
        </div>
      ) : null}
    </div>
  );
};
