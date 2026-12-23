import React from 'react';
import { interpolate } from 'remotion';
import { C, FONT } from '../brand';
import { useLayout } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';
import { RED, clamp, useCue } from './Counter';
import { SCREEN, StepBadge, inr } from './Offer';

// Void devices (course 4, voids and cancellations): a POS bill where a line is
// voided with a reason (struck, not deleted, so it stays on the record) and the
// bill's timeline with the payment gate (before it the cashier corrects, after
// it the supervisor and store policy decide).

// ---------- voidpos: select the line, pick the reason, line struck VOID, total recounts

export const VoidPos: React.FC<{ scene: Extract<Scene, { type: 'voidpos' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const fs = R ? 36 : 38;
  const posP = pop(cue({}, 0), 'soft');
  const flagF = cue(scene.flag), sayF = cue(scene.say), noteF = cue(scene.note), dispF = cue(scene.display);
  const vs = scene.voids.map((v) => ({ ...v, selF: cue(v.select), doneF: cue(v.done) }));
  const voidOf = (i: number) => vs.find((v) => v.item === i);
  const live = (f: number) => scene.items.reduce((a, x, i) => {
    const v = voidOf(i);
    return a + (v && f >= v.doneF ? 0 : x.price);
  }, 0);
  // total counts down over 14 frames after each void lands
  const lastDone = vs.filter((v) => frame >= v.doneF).map((v) => v.doneF).sort((a, b) => b - a)[0];
  const shownTotal = lastDone === undefined ? live(frame) : Math.round(interpolate(frame - lastDone, [0, 14], [live(lastDone - 1), live(frame)], clamp));
  const step = (scene.steps ?? []).filter((s) => frame >= cue(s)).at(-1);
  const stepF = step ? cue(step) : Infinity;
  const menuV = vs.find((v) => frame >= v.selF + 6 && frame < v.doneF);

  const rows = scene.items.map((x, i) => {
    const v = voidOf(i);
    const sel = v && frame >= v.selF && frame < v.doneF;
    const done = v && frame >= v.doneF;
    const sp = done ? interpolate(frame - v!.doneF, [0, 10], [0, 1], clamp) : 0;
    const vp = done ? pop(v!.doneF, 'pop') : 0;
    const flagOn = scene.flag?.item === i && frame >= flagF && !done;
    return (
      <div key={i} style={{ position: 'relative', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: R ? '8px 18px' : '10px 18px', marginBottom: done ? (R ? 16 : 20) : 0, borderRadius: 12, background: sel ? 'rgba(197,248,42,0.14)' : 'transparent', color: done ? '#7E8899' : C.surface, fontSize: fs, fontWeight: 680 }}>
        {sel ? <div style={{ position: 'absolute', inset: -3, border: `4px solid ${C.lime}`, borderRadius: 14, opacity: pop(v!.selF, 'snappy') }} /> : null}
        <span style={{ display: 'flex', alignItems: 'center', gap: 12, position: 'relative' }}>
          <span>{x.name}</span>
          {flagOn ? <span style={{ background: RED, color: C.surface, borderRadius: 999, padding: '2px 14px', fontSize: fs * 0.62, fontWeight: 820, transform: `scale(${pop(flagF, 'pop')})` }}>{scene.flag!.text}</span> : null}
          {done ? <span style={{ background: RED, color: C.surface, borderRadius: 8, padding: '1px 12px', fontSize: fs * 0.6, fontWeight: 850, letterSpacing: '0.08em', transform: `scale(${vp})` }}>VOID</span> : null}
          {done ? <div style={{ position: 'absolute', left: 0, top: '50%', height: 4, width: `${sp * 100}%`, background: '#FFB3B0', borderRadius: 2 }} /> : null}
        </span>
        <span style={{ fontVariantNumeric: 'tabular-nums', textDecoration: done ? 'line-through' : 'none' }}>{inr(x.price)}</span>
        {done ? <div style={{ position: 'absolute', left: 18, bottom: R ? -20 : -17, fontSize: fs * 0.52, fontWeight: 700, color: '#AFC0D6', opacity: vp }}>Reason: {scene.reasons[v!.reason]}</div> : null}
      </div>
    );
  });

  const menu = menuV ? (() => {
    const mp = pop(menuV.selF + 6, 'snappy');
    const pickF = menuV.selF + Math.round((menuV.doneF - menuV.selF) * 0.6);
    return (
      <div style={{ position: 'absolute', right: R ? 20 : 22, bottom: R ? 96 : 84, width: R ? 560 : 430, background: C.surface, color: C.ink, borderRadius: 18, border: `4px solid ${C.ink}`, padding: '12px 14px', boxShadow: '0 24px 40px -20px rgba(0,0,0,0.7)', opacity: Math.min(1, mp * 1.5), transform: `translateY(${(1 - mp) * 20}px)`, display: 'flex', flexDirection: 'column', gap: 6 }}>
        <div style={{ fontSize: fs * 0.6, fontWeight: 800, letterSpacing: '0.12em', color: C.muted }}>VOID · REASON CHUNIYE</div>
        {scene.reasons.map((r, k) => {
          const hit = k === menuV.reason && frame >= pickF;
          return (
            <div key={k} style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: fs * 0.74, fontWeight: hit ? 820 : 680, background: hit ? C.lime : 'transparent', borderRadius: 10, padding: '4px 10px' }}>
              <span style={{ width: fs * 0.5, height: fs * 0.5, borderRadius: '50%', border: `3px solid ${C.ink}`, background: hit ? C.ink : 'transparent' }} />{r}
            </div>
          );
        })}
      </div>
    );
  })() : null;

  const pos = (
    <div style={{ position: 'relative', flex: R ? undefined : 1.3, minHeight: R ? 470 : 0, background: SCREEN, borderRadius: 26, border: `6px solid ${C.ink}`, padding: '16px 14px 18px', display: 'flex', flexDirection: 'column', gap: R ? 14 : 12, boxShadow: '0 30px 60px -40px rgba(21,23,28,0.6)', opacity: Math.min(1, posP * 1.4), transform: `translateY(${(1 - posP) * 24}px)` }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', padding: '0 18px 8px', fontSize: R ? 22 : 21, fontWeight: 760, letterSpacing: '0.1em', color: '#8E9AAD', borderBottom: '2px solid #2E3A4D' }}>
        <span>{scene.title ?? 'POS · BILL'}</span><span>PAYMENT: BAAKI</span>
      </div>
      {rows}
      <div style={{ flex: 1 }} />
      <div style={{ borderTop: '2px dashed #3A4558', padding: '12px 18px 0', display: 'flex', justifyContent: 'space-between', color: C.surface, fontSize: fs * 1.3, fontWeight: 840 }}>
        <span>Total</span><span style={{ fontVariantNumeric: 'tabular-nums', color: lastDone !== undefined ? C.lime : C.surface }}>{inr(shownTotal)}</span>
      </div>
      {menu}
    </div>
  );

  const sayP = pop(sayF, 'soft'), noteP = pop(noteF, 'snappy'), dispP = pop(dispF, 'soft');
  const side = (
    <div style={{ flex: R ? undefined : 0.9, display: 'flex', flexDirection: 'column', gap: R ? 14 : 22 }}>
      {scene.say && frame >= sayF ? (
        <div style={{ position: 'relative', background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 22, padding: R ? '16px 24px' : '16px 22px', opacity: Math.min(1, sayP * 1.5), transform: `translateY(${(1 - sayP) * 18}px)` }}>
          <div style={{ fontSize: R ? 22 : 20, fontWeight: 780, letterSpacing: '0.1em', color: C.muted }}>{scene.say.who}</div>
          <div style={{ fontSize: R ? 32 : 34, fontWeight: 720, lineHeight: 1.22, marginTop: 4 }}>“{scene.say.text}”</div>
        </div>
      ) : null}
      {scene.note && frame >= noteF ? (
        <div style={{ display: 'flex', gap: 14, alignItems: 'flex-start', background: '#FFF4E0', border: '3px solid #E9A23B', borderRadius: 18, padding: '12px 18px', opacity: Math.min(1, noteP * 1.5), transform: `scale(${0.9 + 0.1 * noteP})`, transformOrigin: 'left center' }}>
          <Icon name="lock" size={R ? 40 : 34} strokeWidth={2.6} />
          <div>
            <div style={{ fontSize: R ? 30 : 31, fontWeight: 800, lineHeight: 1.18 }}>{scene.note.text}</div>
            {scene.note.sub ? <div style={{ fontSize: R ? 24 : 25, fontWeight: 650, color: C.inkSoft, marginTop: 4 }}>{scene.note.sub}</div> : null}
          </div>
        </div>
      ) : null}
      {scene.display && frame >= dispF ? (
        <div style={{ alignSelf: R ? 'stretch' : 'flex-start', display: 'flex', alignItems: 'center', gap: 18, background: C.ink, borderRadius: 18, padding: '12px 22px', border: `4px solid ${C.lime}`, opacity: Math.min(1, dispP * 1.5), transform: `translateY(${(1 - dispP) * 18}px)` }}>
          <Icon name="eye" size={R ? 40 : 34} strokeWidth={2.4} color={C.lime} />
          <div>
            <div style={{ fontSize: R ? 22 : 19, fontWeight: 760, letterSpacing: '0.1em', color: '#AFC0D6' }}>{scene.display.label}</div>
            <div style={{ fontSize: R ? 44 : 50, fontWeight: 850, color: C.lime, fontVariantNumeric: 'tabular-nums' }}>{inr(shownTotal)}</div>
          </div>
        </div>
      ) : null}
    </div>
  );

  return (
    <div style={{ width: '100%', height: R ? undefined : 640, fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: 20 }}>
      <div style={{ minHeight: R ? 66 : 62, display: 'flex' }}>{step ? <StepBadge key={step.num} n={step.num} text={step.text} p={pop(stepF, 'snappy')} R={R} /> : null}</div>
      <div style={{ flex: 1, display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 22 : 36 }}>
        {pos}
        {side}
      </div>
    </div>
  );
};

// ---------- voidtime: the bill's stages with a payment gate; before it vs after it

export const VoidTime: React.FC<{ scene: Extract<Scene, { type: 'voidtime' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.stages.length;
  const railP = pop(cue({}, 0), 'soft');
  // token position: eases from mark to mark
  const marks = scene.marks.map((m) => ({ pos: m.pos, f: cue(m, 0) }));
  let pos = marks[0]?.pos ?? 0;
  marks.forEach((m, k) => {
    if (k === 0 || frame < m.f) return;
    const prev = marks[k - 1].pos;
    pos = interpolate(frame - m.f, [0, 22], [prev, m.pos], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 3) });
  });
  const W = R ? 960 : 1560;
  const pad = R ? 70 : 110;
  const xOf = (p: number) => pad + ((W - 2 * pad) * p) / (n - 1);
  const gateX = (xOf(scene.gate - 1) + xOf(scene.gate)) / 2 + (xOf(scene.gate) - xOf(scene.gate - 1)) * 0.28;
  const node = R ? 84 : 92;
  const past = pos >= scene.gate - 0.05;
  const rail = (
    <div style={{ position: 'relative', width: W, height: R ? 210 : 196, alignSelf: 'center', opacity: Math.min(1, railP * 1.4) }}>
      <div style={{ position: 'absolute', left: xOf(0), width: gateX - xOf(0), top: node / 2 - 5, height: 10, background: C.lime, borderRadius: 5 }} />
      <div style={{ position: 'absolute', left: gateX, width: xOf(n - 1) - gateX, top: node / 2 - 5, height: 10, background: C.ink, borderRadius: 5 }} />
      {scene.stages.map((s, i) => (
        <div key={i} style={{ position: 'absolute', left: xOf(i) - 110, width: 220, top: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10 }}>
          <div style={{ width: node, height: node, borderRadius: '50%', background: i < scene.gate ? C.surface : C.ink, border: `5px solid ${C.ink}`, display: 'grid', placeItems: 'center' }}>
            <Icon name={s.icon} size={node * 0.5} strokeWidth={2.6} color={i < scene.gate ? C.ink : C.lime} />
          </div>
          <div style={{ fontSize: R ? 30 : 30, fontWeight: 800, textAlign: 'center' }}>{s.label}</div>
        </div>
      ))}
      {/* the gate */}
      <div style={{ position: 'absolute', left: gateX - 7, top: -14, width: 14, height: node + 28, background: RED, borderRadius: 7 }} />
      <div style={{ position: 'absolute', left: gateX - 26, top: -54, width: 52, height: 52, borderRadius: '50%', background: RED, display: 'grid', placeItems: 'center' }}><Icon name="lock" size={30} strokeWidth={2.8} color={C.surface} /></div>
      {/* the bill token */}
      <div style={{ position: 'absolute', left: xOf(pos) - 46, top: R ? 150 : 140, width: 92, display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
        <svg width={28} height={16} viewBox="0 0 28 16"><path d="M14 0 L28 16 L0 16 Z" fill={past ? C.ink : C.lime} stroke={C.ink} strokeWidth={2} /></svg>
        <div style={{ background: past ? C.ink : C.lime, color: past ? C.lime : C.ink, border: `3px solid ${C.ink}`, borderRadius: 10, padding: '2px 12px', fontSize: R ? 24 : 22, fontWeight: 850, letterSpacing: '0.08em' }}>BILL</div>
      </div>
    </div>
  );
  const card = (side: 'before' | 'after') => {
    const c = scene[side];
    const f = cue(c, side === 'before' ? 0 : Infinity);
    if (frame < f) return <div style={{ flex: 1 }} />;
    const p = pop(f, 'soft');
    const ink = side === 'after';
    return (
      <div style={{ flex: R ? '0 0 auto' : 1, background: C.surface, border: `4px solid ${C.ink}`, borderRadius: 24, overflow: 'hidden', opacity: Math.min(1, p * 1.5), transform: `translateY(${(1 - p) * 26}px)` }}>
        <div style={{ background: ink ? C.ink : C.lime, color: ink ? C.surface : C.ink, padding: R ? '12px 24px' : '12px 26px', fontSize: R ? 36 : 32, fontWeight: 840, display: 'flex', alignItems: 'center', gap: 12 }}>
          <Icon name={ink ? 'lock' : 'check'} size={R ? 36 : 32} strokeWidth={3} color={ink ? C.lime : C.ink} />{c.title}
        </div>
        <div style={{ padding: R ? '14px 22px 18px' : '18px 26px 22px', display: 'flex', flexDirection: 'column', gap: R ? 12 : 18 }}>
          {c.rows.map((r, i) => {
            const rf = cue(r, f + 10 + i * 8);
            if (frame < rf) return null;
            const rp = pop(rf, 'snappy');
            return (
              <div key={i} style={{ display: 'flex', gap: 14, alignItems: 'center', opacity: Math.min(1, rp * 1.5), transform: `translateX(${(1 - rp) * -20}px)` }}>
                <div style={{ width: R ? 54 : 48, height: R ? 54 : 48, flexShrink: 0, borderRadius: 14, background: ink ? '#EEF0F3' : 'rgba(197,248,42,0.35)', display: 'grid', placeItems: 'center' }}><Icon name={r.icon} size={R ? 32 : 28} strokeWidth={2.6} /></div>
                <div>
                  <div style={{ fontSize: R ? 32 : 37, fontWeight: 780, lineHeight: 1.15 }}>{r.text}</div>
                  {r.sub ? <div style={{ fontSize: R ? 24 : 27, fontWeight: 620, color: C.inkSoft }}>{r.sub}</div> : null}
                </div>
              </div>
            );
          })}
        </div>
      </div>
    );
  };
  return (
    <div style={{ width: '100%', height: R ? undefined : 660, fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 26 : 26, paddingTop: R ? 40 : 50 }}>
      {rail}
      <div style={{ flex: 1, display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 22 : 34 }}>
        {card('before')}
        {card('after')}
      </div>
    </div>
  );
};

