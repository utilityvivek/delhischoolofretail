import React from 'react';
import { C, FONT } from '../brand';
import { useLayout } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';
import { RED, Tick, useCue } from './Counter';

// Return / exchange device (course 4): the original bill is found in the POS
// and stamped RETURN, then the refund goes back the way the money came.

const GREEN = '#2F8F4E';

export const RefundRoute: React.FC<{ scene: Extract<Scene, { type: 'refundroute' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const billF = cue(scene.bill, 0), posF = cue(scene.pos), noteF = cue(scene.note);
  const bp = pop(billF, 'soft'), sp = pop(posF, 'pop'), np = pop(noteF, 'snappy');
  const fs = R ? 30 : 28;
  const bill = (
    <div style={{ position: 'relative', width: R ? '100%' : 600, flexShrink: 0, background: C.surface, border: `2px solid ${C.borderStrong}`, borderRadius: 18, padding: R ? '20px 26px 24px' : '22px 28px 26px', boxShadow: '0 30px 60px -40px rgba(21,23,28,0.45)', opacity: Math.min(1, bp * 1.4), transform: `translateY(${(1 - bp) * 30}px)`, fontVariantNumeric: 'tabular-nums' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: R ? 24 : 22, fontWeight: 760, letterSpacing: '0.1em', color: C.muted }}>
        <span>{scene.bill.title}</span><span>{scene.bill.date}</span>
      </div>
      <div style={{ marginTop: 12, display: 'flex', flexDirection: 'column', gap: 6 }}>
        {scene.bill.lines.map((l, i) => (
          <div key={i} style={{ display: 'flex', justifyContent: 'space-between', fontSize: fs + 10, fontWeight: l.hot ? 800 : 660, background: l.hot && frame >= posF ? 'rgba(197,248,42,0.35)' : 'transparent', borderRadius: 8, margin: '0 -8px', padding: '2px 8px' }}>
            <span>{l.text}</span><span>{l.amount}</span>
          </div>
        ))}
      </div>
      <div style={{ borderTop: `3px dashed ${C.borderStrong}`, marginTop: 10, paddingTop: 10, display: 'flex', justifyContent: 'space-between', fontSize: fs + 12, fontWeight: 840 }}>
        <span>Paid · {scene.bill.mode}</span><span>{scene.bill.total}</span>
      </div>
      {scene.pos && frame >= posF ? (
        <div style={{ position: 'absolute', right: R ? 20 : -26, top: R ? -26 : -30, background: C.lime, border: `4px solid ${C.ink}`, borderRadius: 14, padding: '8px 18px', fontSize: R ? 28 : 26, fontWeight: 860, transform: `rotate(-5deg) scale(${1.5 - 0.5 * sp})`, opacity: Math.min(1, sp * 1.6) }}>{scene.pos.text}</div>
      ) : null}
    </div>
  );
  const routes = (
    <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: R ? 12 : 14 }}>
      {scene.title ? <div style={{ fontSize: R ? 26 : 24, fontWeight: 760, letterSpacing: '0.08em', color: C.muted }}>{scene.title}</div> : null}
      {scene.routes.map((r, i) => {
        const f = cue(r, 30 + i * 20);
        const p = frame >= f ? pop(f, 'snappy') : 0;
        const ok = r.ok !== false;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 16, background: ok ? C.surface : '#FFF1F0', border: `3px solid ${ok ? C.ink : RED}`, borderRadius: 18, padding: R ? '12px 18px' : '12px 20px', opacity: Math.min(1, p * 1.5), transform: `translateX(${(1 - p) * 30}px)` }}>
            <span style={{ minWidth: R ? 120 : 130, fontSize: fs + 6, fontWeight: 820 }}>{r.from}</span>
            <Icon name="arrow" size={fs + 6} strokeWidth={3} color={ok ? C.ink : RED} />
            <span style={{ flex: 1, fontSize: fs + 6, fontWeight: 820, textDecoration: ok ? 'none' : 'line-through', textDecorationColor: RED, textDecorationThickness: 4 }}>{r.to}</span>
            {r.sub ? <span style={{ fontSize: fs - 4, fontWeight: 700, color: ok ? C.inkSoft : '#8A2B2E' }}>{r.sub}</span> : null}
            {ok ? <Tick size={R ? 40 : 40} on={p} /> : <span style={{ width: 40, height: 40, borderRadius: '50%', background: RED, display: 'grid', placeItems: 'center', flexShrink: 0 }}><Icon name="cross" size={22} strokeWidth={3.2} color={C.surface} /></span>}
          </div>
        );
      })}
      {scene.note && frame >= noteF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, alignSelf: 'flex-start', background: '#FFF4E0', border: '3px solid #E9A23B', borderRadius: 16, padding: '8px 20px 8px 10px', fontSize: fs, fontWeight: 780, transform: `scale(${0.85 + 0.15 * np})`, transformOrigin: 'left center', color: C.ink }}>
          <Icon name="store" size={fs + 2} strokeWidth={2.4} color={GREEN} />{scene.note.text}
        </div>
      ) : null}
    </div>
  );
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 40 : 60, alignItems: R ? 'stretch' : 'center', paddingTop: R ? 30 : 0 }}>
      {bill}
      {routes}
    </div>
  );
};
