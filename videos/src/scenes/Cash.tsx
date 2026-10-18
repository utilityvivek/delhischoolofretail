import React from 'react';
import { Easing, interpolate } from 'remotion';
import { C, FONT } from '../brand';
import { useLayout } from '../context';
import type { Scene } from '../types';
import { Icon } from '../components/Icon';
import { RED, Tick, clamp, useCue } from './Counter';

// Cash at the counter (course 4): the note that vanished into the drawer, the
// five-step rail, the count-up ladder, one transaction at a time and a coin
// recap. Notes and coins are stylised (colour + denomination only, not real
// proportions, no portrait or bank text).

const NOTE: Record<string, string> = { '₹500': '#B9B4A7', '₹200': '#E9B949', '₹100': '#A99BD3', '₹50': '#7CC4D6', '₹20': '#C9D46A', '₹10': '#B07D56' };
const isCoin = (d: string) => !(d in NOTE);
type Cue = { at?: string; delay?: number };

export const NoteChip: React.FC<{ d: string; w: number; style?: React.CSSProperties }> = ({ d, w, style }) => (
  <div style={{ width: w, height: w * 0.5, borderRadius: w * 0.06, background: NOTE[d] ?? '#C9CBD1', border: '2px solid rgba(21,23,28,0.28)', position: 'relative', overflow: 'hidden', flexShrink: 0, boxShadow: '0 8px 18px -10px rgba(21,23,28,0.5)', ...style }}>
    <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: w * 0.16, background: 'rgba(21,23,28,0.12)' }} />
    <div style={{ position: 'absolute', right: w * 0.08, top: '50%', width: w * 0.2, height: w * 0.2, marginTop: -w * 0.1, borderRadius: '50%', border: `${Math.max(2, w * 0.015)}px solid rgba(21,23,28,0.22)` }} />
    <div style={{ position: 'absolute', left: w * 0.22, top: 0, bottom: 0, display: 'flex', alignItems: 'center', fontFamily: FONT, fontWeight: 840, fontSize: w * 0.22, letterSpacing: '-0.03em', color: C.ink }}>{d}</div>
  </div>
);

export const CoinChip: React.FC<{ d: string; size: number; style?: React.CSSProperties }> = ({ d, size, style }) => (
  <div style={{ width: size, height: size, borderRadius: '50%', background: 'radial-gradient(circle at 35% 30%, #F1F2F4, #B8BBC2 70%)', border: `${Math.max(2, size * 0.05)}px solid #8E9098`, display: 'grid', placeItems: 'center', fontFamily: FONT, fontWeight: 840, fontSize: size * 0.32, color: C.ink, flexShrink: 0, boxShadow: '0 8px 16px -10px rgba(21,23,28,0.5)', ...style }}>{d}</div>
);

const Money: React.FC<{ d: string; w: number; style?: React.CSSProperties }> = ({ d, w, style }) => (isCoin(d) ? <CoinChip d={d} size={w * 0.5} style={style} /> : <NoteChip d={d} w={w} style={style} />);

const Speech: React.FC<{ who?: string; text: string; side: 'left' | 'right'; p: number; size: number; tone?: 'plain' | 'ink' }> = ({ who, text, side, p, size, tone = 'plain' }) => (
  <div style={{ alignSelf: side === 'left' ? 'flex-start' : 'flex-end', maxWidth: '92%', opacity: Math.min(1, p * 1.5), transform: `translateY(${(1 - p) * 20}px)` }}>
    {who ? <div style={{ fontSize: size * 0.62, fontWeight: 740, color: C.muted, letterSpacing: '0.06em', marginBottom: 4, textAlign: side }}>{who.toUpperCase()}</div> : null}
    <div style={{ background: tone === 'ink' ? C.ink : C.surface, color: tone === 'ink' ? C.surface : C.ink, border: `3px solid ${C.ink}`, borderRadius: 24, borderTopLeftRadius: side === 'left' ? 6 : 24, borderTopRightRadius: side === 'right' ? 6 : 24, padding: '12px 22px', fontSize: size, fontWeight: 760, lineHeight: 1.2 }}>{text}</div>
  </div>
);

// ---------- notedrop: the note goes straight into the drawer, then a dispute

const SLOTS = ['₹500', '₹200', '₹100', '₹50', '₹20'];

export const NoteDrop: React.FC<{ scene: Extract<Scene, { type: 'notedrop' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const noteF = cue(scene.note, 20), dropF = cue(scene.drop, 60), chF = cue(scene.change, 90);
  const claimF = cue(scene.claim), replyF = cue(scene.reply), doubtF = cue(scene.doubt), mgrF = cue(scene.manager), ruleF = cue(scene.rule);
  const VBW = 900, VBH = 600;
  const slotW = (VBW - 60 - 4 * 14) / 5;
  const target = SLOTS.indexOf(scene.note.d);
  const tx = 30 + target * (slotW + 14) + slotW / 2;
  // note path: appears on the counter strip, then slides into its slot
  const appear = interpolate(frame - noteF, [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const drop = interpolate(frame - dropF, [0, 18], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const nx = interpolate(drop, [0, 1], [VBW / 2, tx]);
  const ny = interpolate(drop, [0, 1], [70, 250]);
  const nw = interpolate(drop, [0, 1], [230, slotW - 26]);
  const doubt = frame >= doubtF;
  const pulse = 0.5 + 0.5 * Math.sin(frame / 4);
  const chP = interpolate(frame - chF, [0, 22], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const drawer = (
    <svg viewBox={`0 0 ${VBW} ${VBH}`} style={{ width: '100%', height: '100%', display: 'block' }}>
      {/* counter strip, customer side */}
      <rect x={6} y={6} width={VBW - 12} height={130} rx={22} fill="#E9DCC8" stroke="#CDBA9C" strokeWidth={3} />
      <text x={30} y={40} fontFamily={FONT} fontSize={20} fontWeight={720} letterSpacing={3} fill={C.muted}>COUNTER</text>
      <g transform={`translate(${VBW - 200} 34)`}>
        <rect x={0} y={0} width={176} height={72} rx={14} fill={C.ink} />
        <text x={88} y={28} textAnchor="middle" fontFamily={FONT} fontSize={18} fontWeight={720} letterSpacing={2} fill="#8E9AAD">BILL</text>
        <text x={88} y={60} textAnchor="middle" fontFamily={FONT} fontSize={32} fontWeight={820} fill={C.surface}>{scene.bill}</text>
      </g>
      {/* open drawer */}
      <rect x={6} y={150} width={VBW - 12} height={VBH - 156} rx={26} fill="#3A3D45" />
      {SLOTS.map((d, i) => {
        const x = 30 + i * (slotW + 14), y = 170, h = 270;
        const extra = i === target && drop >= 1 ? 1 : 0;
        const ring = doubt && (i === 0 || i === 1);
        return (
          <g key={d}>
            <rect x={x} y={y} width={slotW} height={h} rx={12} fill="#2B2E35" />
            {Array.from({ length: 4 + extra }, (_, q) => <rect key={q} x={x + 8 + q * 2} y={y + 14 + q * 3} width={slotW - 26} height={h - 70} rx={6} fill={NOTE[d]} stroke="rgba(21,23,28,0.25)" strokeWidth={2} />)}
            <text x={x + slotW / 2} y={y + 64} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={30} fill={C.ink}>{d}</text>
            <rect x={x} y={y + 186} width={slotW} height={12} rx={4} fill="#9A9CA3" />
            {ring ? (
              <g>
                <rect x={x - 6} y={y - 6} width={slotW + 12} height={h + 12} rx={16} fill="none" stroke={RED} strokeWidth={6} strokeDasharray="14 9" opacity={0.6 + 0.4 * pulse} />
                <circle cx={x + slotW / 2} cy={y + h - 30} r={30} fill={RED} />
                <text x={x + slotW / 2} y={y + h - 18} textAnchor="middle" fontFamily={FONT} fontWeight={850} fontSize={36} fill={C.surface}>?</text>
              </g>
            ) : null}
          </g>
        );
      })}
      {[0, 1, 2, 3].map((i) => (
        <g key={i}>
          <circle cx={110 + i * 120} cy={510} r={44} fill="#2B2E35" />
          <circle cx={110 + i * 120} cy={510} r={30} fill={i % 2 ? '#C9B27A' : '#C9CBD1'} />
        </g>
      ))}
      {/* the incoming note */}
      {appear > 0 && !(drop >= 1) ? (
        <g opacity={appear} transform={`translate(${nx - nw / 2} ${ny - nw * 0.23 - (1 - appear) * 40})`}>
          <rect x={0} y={0} width={nw} height={nw * 0.46} rx={10} fill={NOTE[scene.note.d]} stroke="rgba(21,23,28,0.35)" strokeWidth={3} />
          <rect x={0} y={0} width={nw * 0.16} height={nw * 0.46} rx={10} fill="rgba(21,23,28,0.12)" />
          <text x={nw * 0.22} y={nw * 0.31} fontFamily={FONT} fontWeight={840} fontSize={nw * 0.22} fill={C.ink}>{scene.note.d}</text>
        </g>
      ) : null}
      {/* change going back */}
      {chP > 0 ? (
        <g opacity={chP < 1 ? 1 : 1} transform={`translate(${200} ${interpolate(chP, [0, 1], [300, 72])})`}>
          {scene.change.items.map((d, j) => (isCoin(d) ? (
            <g key={j} transform={`translate(${j * 130 + 70} 0)`}><circle r={30} fill="#C9CBD1" stroke="#8E9098" strokeWidth={4} /><text y={10} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={24} fill={C.ink}>{d}</text></g>
          ) : (
            <g key={j} transform={`translate(${j * 130} -28)`}><rect width={120} height={56} rx={6} fill={NOTE[d]} stroke="rgba(21,23,28,0.3)" strokeWidth={2} /><text x={60} y={38} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={26} fill={C.ink}>{d}</text></g>
          )))}
          {chP >= 1 ? (
            <g transform={`translate(${scene.change.items.length * 130 + 20} -24)`}>
              <rect width={170} height={48} rx={24} fill={C.ink} />
              <text x={85} y={33} textAnchor="middle" fontFamily={FONT} fontWeight={760} fontSize={24} fill={C.surface}>{scene.change.text}</text>
            </g>
          ) : null}
        </g>
      ) : null}
    </svg>
  );
  const fs = R ? 32 : 34;
  const lostP = pop(doubtF, 'pop');
  const side = (
    <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: R ? 14 : 18, justifyContent: 'center' }}>
      {frame >= claimF ? <Speech who={scene.claim.who} text={scene.claim.text} side="left" p={pop(claimF, 'soft')} size={fs} /> : null}
      {frame >= replyF ? <Speech who={scene.reply.who} text={scene.reply.text} side="right" p={pop(replyF, 'soft')} size={fs} tone="ink" /> : null}
      {doubt ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, background: '#FBEDEC', border: `3px solid ${RED}`, borderRadius: 18, padding: '10px 18px', fontSize: R ? 28 : 30, fontWeight: 780, color: '#8A2B2E', opacity: Math.min(1, lostP * 1.5), transform: `scale(${0.85 + 0.15 * lostP})`, transformOrigin: 'left center' }}>
          <span style={{ width: 38, height: 38, borderRadius: '50%', background: RED, color: C.surface, display: 'grid', placeItems: 'center', fontWeight: 850, flexShrink: 0 }}>?</span>{scene.doubt.text}
        </div>
      ) : null}
      {scene.manager && frame >= mgrF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, alignSelf: 'flex-start', background: C.ink, color: C.surface, borderRadius: 999, padding: '8px 22px 8px 10px', fontSize: R ? 26 : 28, fontWeight: 740, transform: `scale(${0.85 + 0.15 * pop(mgrF, 'snappy')})`, transformOrigin: 'left center' }}>
          <span style={{ width: 36, height: 36, borderRadius: '50%', background: C.lime, display: 'grid', placeItems: 'center' }}><Icon name="clock" size={22} strokeWidth={2.6} /></span>{scene.manager.text}
        </div>
      ) : null}
    </div>
  );
  const rp = pop(ruleF, 'pop');
  const rule = scene.rule && frame >= ruleF ? (
    <div style={{ position: 'absolute', left: '50%', top: '50%', transform: `translate(-50%, -50%) scale(${0.8 + 0.2 * rp})`, opacity: Math.min(1, rp * 1.5), display: 'flex', alignItems: 'center', gap: 16, background: C.lime, border: `4px solid ${C.ink}`, borderRadius: 999, padding: '14px 34px 14px 16px', fontSize: R ? 40 : 52, fontWeight: 840, letterSpacing: '-0.02em', whiteSpace: 'nowrap', boxShadow: '0 30px 60px -30px rgba(21,23,28,0.6)' }}>
      <Tick size={R ? 50 : 60} on={rp} />{scene.rule.text}
    </div>
  ) : null;
  const dim = scene.rule && frame >= ruleF ? 0.25 : 1;
  return (
    <div style={{ position: 'relative', width: '100%', fontFamily: FONT, color: C.ink }}>
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'stretch' : 'center', gap: R ? 18 : 44, opacity: dim }}>
        <div style={{ width: R ? 940 : 900, height: (R ? 940 : 900) * (VBH / VBW), flexShrink: 0 }}>{drawer}</div>
        {side}
      </div>
      {rule}
    </div>
  );
};

// ---------- steprail: five steps, the first three shown on the counter

const Rail: React.FC<{ labels: string[]; lit: number[]; size: number; compact?: boolean }> = ({ labels, lit, size, compact }) => (
  <div style={{ display: 'flex', alignItems: 'center', gap: 0 }}>
    {labels.map((l, i) => {
      const on = lit[i] ?? 0;
      return (
        <React.Fragment key={i}>
          {i > 0 ? <div style={{ flex: 1, minWidth: compact ? 10 : 18, height: 4, background: on > 0 ? C.ink : C.borderStrong }} /> : null}
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, background: on > 0 ? C.lime : C.surface, border: `3px solid ${on > 0 ? C.ink : C.borderStrong}`, borderRadius: 999, padding: compact ? '4px 12px 4px 4px' : '6px 18px 6px 6px', transform: `scale(${0.92 + 0.08 * Math.min(1, on)})`, opacity: on > 0 ? 1 : 0.6 }}>
            <span style={{ width: size * 1.25, height: size * 1.25, borderRadius: '50%', background: on > 0 ? C.ink : C.sunken, color: on > 0 ? C.lime : C.muted, display: 'grid', placeItems: 'center', fontSize: size * 0.8, fontWeight: 820 }}>{i + 1}</span>
            <span style={{ fontSize: size, fontWeight: 780, whiteSpace: 'nowrap' }}>{l}</span>
          </div>
        </React.Fragment>
      );
    })}
  </div>
);

export const StepRail: React.FC<{ scene: Extract<Scene, { type: 'steprail' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const stepF = scene.steps.map((s) => cue(s));
  const lit = stepF.map((f) => (frame >= f ? pop(f, 'snappy') : 0));
  const sayF = scene.say.map((s, i) => cue(s, 20 + i * 40));
  const noteF = cue(scene.note), ndF = cue(scene.notDrawer), viewF = cue(scene.view), posF = cue(scene.pos), chF = cue(scene.pos.change);
  const panel = (title: string, on: boolean, child: React.ReactNode, n: number) => (
    <div style={{ flex: 1, background: C.surface, border: `3px solid ${on ? C.ink : C.border}`, borderRadius: 24, padding: R ? '14px 18px' : '18px 22px', display: 'flex', flexDirection: 'column', gap: 12, opacity: on ? 1 : 0.4, minHeight: R ? 0 : 400 }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: R ? 22 : 26, fontWeight: 760, letterSpacing: '0.08em', color: C.muted }}>
        <span style={{ width: R ? 30 : 36, height: R ? 30 : 36, borderRadius: '50%', background: on ? C.ink : C.sunken, color: on ? C.lime : C.muted, display: 'grid', placeItems: 'center', fontSize: 18, fontWeight: 820 }}>{n}</span>{title.toUpperCase()}
      </div>
      {child}
    </div>
  );
  const fs = R ? 30 : 40;
  const sayPanel = (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
      {scene.say.map((s, i) => (frame >= sayF[i] ? <Speech key={i} text={s.text} side={i % 2 ? 'right' : 'left'} p={pop(sayF[i], 'soft')} size={fs} tone={i % 2 ? 'ink' : 'plain'} /> : null))}
      {frame >= sayF[sayF.length - 1] ? <NoteChip d={scene.note.d} w={R ? 150 : 200} style={{ alignSelf: 'flex-end', transform: `rotate(-6deg) translateX(${frame >= noteF ? interpolate(frame - noteF, [0, 14], [0, 140], clamp) : 0}px)`, opacity: frame >= noteF ? interpolate(frame - noteF, [0, 14], [1, 0], clamp) : 1 }} /> : null}
    </div>
  );
  const np = interpolate(frame - noteF, [0, 16], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const vp = pop(viewF, 'pop'), dp = pop(ndF, 'pop');
  const trayPanel = (
    <div style={{ display: 'flex', flexDirection: R ? 'row' : 'column', gap: 14, alignItems: R ? 'center' : 'stretch' }}>
      <div style={{ position: 'relative', flex: R ? 1 : undefined, height: R ? 150 : 200, borderRadius: 18, border: `4px dashed ${frame >= noteF ? C.ink : C.borderStrong}`, background: frame >= noteF ? 'rgba(197,248,42,0.22)' : C.sunken, display: 'grid', placeItems: 'center', paddingTop: 26 }}>
        <span style={{ position: 'absolute', left: 14, top: 8, fontSize: 20, fontWeight: 740, letterSpacing: '0.06em', color: C.muted }}>APNI TARAF · CHANGE TRAY</span>
        {np > 0 ? <NoteChip d={scene.note.d} w={R ? 190 : 250} style={{ transform: `translateX(${(1 - np) * -120}px) rotate(${-4 + 4 * np}deg)`, opacity: Math.min(1, np * 2) }} /> : null}
      </div>
      <div style={{ position: 'relative', flex: R ? 1 : undefined, height: R ? 110 : 120, borderRadius: 18, background: '#3A3D45', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10 }}>
        {[0, 1, 2, 3, 4].map((i) => <div key={i} style={{ width: R ? 38 : 44, height: R ? 60 : 70, borderRadius: 6, background: '#2B2E35' }} />)}
        <span style={{ position: 'absolute', left: 14, top: 6, fontSize: 18, fontWeight: 740, letterSpacing: '0.06em', color: '#9A9CA3' }}>DRAWER</span>
        {frame >= ndF ? (
          <div style={{ position: 'absolute', inset: 0, display: 'grid', placeItems: 'center', opacity: Math.min(1, dp * 1.5) }}>
            <span style={{ display: 'flex', alignItems: 'center', gap: 10, background: RED, color: C.surface, borderRadius: 999, padding: '6px 18px 6px 8px', fontSize: R ? 24 : 26, fontWeight: 800, transform: `scale(${0.8 + 0.2 * dp})` }}>
              <span style={{ width: 32, height: 32, borderRadius: '50%', background: C.surface, display: 'grid', placeItems: 'center' }}><Icon name="cross" size={18} strokeWidth={3} color={RED} /></span>{scene.notDrawer!.text}
            </span>
          </div>
        ) : null}
      </div>
      {scene.view && frame >= viewF && !R ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: 30, fontWeight: 760, opacity: Math.min(1, vp * 1.5) }}><Icon name="eye" size={34} strokeWidth={2.4} />{scene.view.text}</div>
      ) : null}
    </div>
  );
  const typed = Math.round(interpolate(frame - posF, [0, 18], [0, scene.pos.tender.length], clamp));
  const cp = pop(chF, 'pop');
  const posPanel = (
    <div style={{ background: '#1F2633', color: C.surface, borderRadius: 18, padding: R ? '14px 20px' : '24px 26px', fontFamily: 'ui-monospace, Menlo, monospace', display: 'flex', flexDirection: 'column', gap: R ? 8 : 18 }}>
      {[['BILL', scene.pos.bill, true], ['CASH TENDER', frame >= posF ? scene.pos.tender.slice(0, typed) + (typed < scene.pos.tender.length && frame % 16 < 8 ? '▌' : '') : '', frame >= posF]].map(([k, v, on], i) => (
        <div key={i} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', fontSize: R ? 26 : 36, fontWeight: 700, opacity: on ? 1 : 0.35, borderBottom: '2px dashed #3A4558', paddingBottom: 6 }}>
          <span style={{ color: '#8E9AAD', fontSize: R ? 20 : 24 }}>{k as string}</span><span>{v as string}</span>
        </div>
      ))}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: R ? 34 : 50, fontWeight: 800, background: frame >= chF ? C.lime : 'transparent', color: frame >= chF ? C.ink : '#4A5568', borderRadius: 12, padding: '6px 12px', transform: `scale(${frame >= chF ? 0.9 + 0.1 * cp : 1})` }}>
        <span style={{ fontSize: R ? 22 : 26 }}>CHANGE</span><span>{frame >= chF ? scene.pos.change.text : '—'}</span>
      </div>
    </div>
  );
  const on1 = frame >= stepF[0], on2 = frame >= stepF[1], on3 = frame >= stepF[2];
  const panels = [panel(scene.steps[0].label, on1, sayPanel, 1), panel(scene.steps[1].label, on2, trayPanel, 2), panel(scene.steps[2].label, on3, posPanel, 3)];
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 16 : 22 }}>
      <Rail labels={scene.steps.map((s) => s.label)} lit={lit} size={R ? 22 : 34} compact={R} />
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 12 : 22, alignItems: 'stretch' }}>{panels}</div>
    </div>
  );
};

// ---------- countup: from the bill up to the note, change in order, then the drawer closes

export const CountUp: React.FC<{ scene: Extract<Scene, { type: 'countup' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const hopF = scene.hops.map((h, i) => cue(h, 30 + i * 40));
  const matchF = cue(scene.match), orderF = cue(scene.order), askF = cue(scene.ask), closeF = cue(scene.close), startF = cue(scene.start, 4);
  const stops = [scene.bill, ...scene.hops.map((h) => h.to)];
  const done = hopF.filter((f) => frame >= f).length;
  const cur = stops[done];
  const W = R ? 940 : 1560;
  const gap = (W - 120) / (stops.length - 1);
  const sx = (i: number) => 60 + i * gap;
  const lineY = R ? 170 : 150;
  // current marker glides to the latest stop
  const lastF = done > 0 ? hopF[done - 1] : startF;
  const glide = interpolate(frame - lastF, [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const mx = done > 0 ? sx(done - 1) + (sx(done) - sx(done - 1)) * glide : sx(0);
  const line = (
    <div style={{ position: 'relative', width: W, height: R ? 280 : 230, alignSelf: 'center' }}>
      <div style={{ position: 'absolute', left: 60, right: 60, top: lineY, height: 6, borderRadius: 3, background: C.borderStrong }} />
      <div style={{ position: 'absolute', left: 60, width: Math.max(0, mx - 60), top: lineY, height: 6, borderRadius: 3, background: C.ink }} />
      {stops.map((v, i) => {
        const on = i <= done;
        return (
          <div key={i} style={{ position: 'absolute', left: sx(i) - 60, width: 120, top: lineY - 10, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8 }}>
            <div style={{ width: 26, height: 26, borderRadius: '50%', background: on ? C.lime : C.surface, border: `4px solid ${on ? C.ink : C.borderStrong}` }} />
            <div style={{ fontSize: R ? 40 : 46, fontWeight: 820, letterSpacing: '-0.02em', color: on ? C.ink : C.mutedSoft }}>{v}</div>
          </div>
        );
      })}
      {scene.hops.map((h, i) => {
        if (frame < hopF[i]) return null;
        const p = interpolate(frame - hopF[i], [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
        const x1 = sx(i), x2 = sx(i + 1), w = x2 - x1;
        return (
          <React.Fragment key={i}>
            <svg style={{ position: 'absolute', left: x1, top: lineY - 70, overflow: 'visible' }} width={w} height={70}>
              <path d={`M0 66 Q${w / 2} -20 ${w} 66`} fill="none" stroke={C.ink} strokeWidth={4} strokeDasharray="8 7" pathLength={1} strokeDashoffset={0} opacity={p} />
            </svg>
            <div style={{ position: 'absolute', left: x1 + w / 2, top: lineY - (R ? 120 : 130), transform: `translate(-50%, ${(1 - p) * 20}px)`, opacity: p, display: 'flex', alignItems: 'center', gap: 6, background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '4px 14px', fontSize: R ? 28 : 32, fontWeight: 800, whiteSpace: 'nowrap' }}>+ {h.d}{h.coin ? <span style={{ fontSize: R ? 18 : 20, color: C.muted, fontWeight: 700 }}>sikka</span> : null}</div>
          </React.Fragment>
        );
      })}
      <div style={{ position: 'absolute', left: mx, top: R ? 0 : 0, transform: 'translateX(-50%)', background: C.ink, color: C.lime, borderRadius: 16, padding: '4px 20px', fontSize: R ? 48 : 52, fontWeight: 840, letterSpacing: '-0.02em', fontVariantNumeric: 'tabular-nums' }}>{cur}</div>
    </div>
  );
  // change laid out in order, coins first
  const pile = (
    <div style={{ display: 'flex', alignItems: 'center', gap: R ? 10 : 14, flexWrap: 'wrap', minHeight: R ? 90 : 100 }}>
      {scene.hops.map((h, i) => {
        if (frame < hopF[i]) return null;
        const p = pop(hopF[i] + 4, 'pop');
        return <Money key={i} d={h.d} w={R ? 190 : 190} style={{ transform: `translateY(${(1 - p) * -30}px) scale(${0.8 + 0.2 * p})`, opacity: Math.min(1, p * 1.5) }} />;
      })}
    </div>
  );
  const mp = pop(matchF, 'pop');
  const total = scene.paid - scene.bill;
  const match = scene.match && frame >= matchF ? (
    <div style={{ display: 'flex', alignItems: 'center', gap: 12, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '6px 22px 6px 8px', fontSize: R ? 32 : 34, fontWeight: 800, alignSelf: 'flex-start', transform: `scale(${0.85 + 0.15 * mp})`, transformOrigin: 'left center' }}><Tick size={38} on={mp} />{scene.match.text}</div>
  ) : null;
  const op = pop(orderF, 'snappy');
  const order = scene.order && frame >= orderF ? (
    <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: R ? 30 : 30, fontWeight: 780, opacity: Math.min(1, op * 1.5) }}>
      {scene.order.items.map((t, i) => (
        <React.Fragment key={i}>
          {i > 0 ? <Icon name="arrow" size={26} strokeWidth={2.6} /> : null}
          <span style={{ background: C.sunken, border: `2px solid ${C.borderStrong}`, borderRadius: 12, padding: '4px 14px', opacity: frame >= orderF + i * 10 ? 1 : 0.3 }}>{i + 1}. {t}</span>
        </React.Fragment>
      ))}
    </div>
  ) : null;
  const ask = scene.ask && frame >= askF ? <Speech text={scene.ask.text} side="left" p={pop(askF, 'soft')} size={R ? 32 : 34} /> : null;
  // the customer's note on the tray, then into the drawer
  const cl = interpolate(frame - closeF, [0, 18], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const shut = interpolate(frame - closeF - 18, [0, 12], [0, 1], clamp);
  const kp = pop(closeF + 30, 'pop');
  const noteBox = (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 10, alignItems: 'center', width: R ? 940 : 360, flexShrink: 0 }}>
      <span style={{ fontSize: R ? 20 : 22, fontWeight: 740, letterSpacing: '0.06em', color: C.muted }}>CUSTOMER KA NOTE</span>
      <div style={{ position: 'relative', width: '100%', height: R ? 140 : 150, borderRadius: 18, border: `4px dashed ${cl > 0 ? C.borderStrong : C.ink}`, background: cl > 0 ? C.sunken : 'rgba(197,248,42,0.22)', display: 'grid', placeItems: 'center' }}>
        {cl < 1 ? <NoteChip d={scene.note} w={R ? 200 : 210} style={{ transform: `translateY(${cl * (R ? 150 : 160)}px) scale(${1 - 0.4 * cl})`, opacity: 1 - cl * 0.6 }} /> : null}
      </div>
      <div style={{ position: 'relative', width: '100%', height: R ? 70 : 76, borderRadius: 14, background: '#3A3D45', overflow: 'hidden', display: 'grid', placeItems: 'center' }}>
        <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: `${shut * 100}%`, background: '#5B5E66', borderBottom: shut > 0 ? '4px solid #2B2E35' : 'none' }} />
        <span style={{ position: 'relative', fontSize: 20, fontWeight: 760, letterSpacing: '0.06em', color: '#C9CBD1' }}>{shut >= 1 ? 'DRAWER BAND' : 'DRAWER'}</span>
      </div>
      {scene.close && frame >= closeF + 30 ? <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: R ? 26 : 28, fontWeight: 800, opacity: Math.min(1, kp * 1.5) }}><Tick size={34} on={kp} />{scene.close.text}</div> : null}
    </div>
  );
  const railLit = (scene.rail?.labels ?? []).map((_, i) => (i < (scene.rail?.active ?? 0) ? 1 : i === scene.rail?.active ? 1 : i === (scene.rail?.active ?? 0) + 1 && frame >= closeF ? pop(closeF, 'snappy') : 0));
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 14 : 16 }}>
      {scene.rail ? <Rail labels={scene.rail.labels} lit={railLit} size={R ? 22 : 26} compact /> : null}
      {line}
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 14 : 36, alignItems: R ? 'stretch' : 'flex-start' }}>
        <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 12 }}>
          <span style={{ fontSize: R ? 24 : 24, fontWeight: 740, letterSpacing: '0.06em', color: C.muted }}>CHANGE · {`₹${total}`}</span>
          {pile}
          {R ? <>{match}{order}</> : <div style={{ display: 'flex', alignItems: 'center', gap: 24, flexWrap: 'wrap' }}>{match}{order}</div>}
          {ask}
        </div>
        {noteBox}
      </div>
    </div>
  );
};

// ---------- onedeal: one transaction at a time

export const OneDeal: React.FC<{ scene: Extract<Scene, { type: 'onedeal' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const inF = scene.intrude.map((x, i) => cue(x, 20 + i * 40));
  const holdF = cue(scene.hold), closeF = cue(scene.close), nextF = cue(scene.next), rsF = cue(scene.restart), mgrF = cue(scene.manager);
  const closed = frame >= closeF;
  const moved = frame >= nextF;
  const shake = frame >= inF[0] && frame < holdF ? Math.sin(frame * 1.7) * 3 : 0;
  const cp = pop(closeF, 'pop');
  const card = (title: string, rows: string[], state: 'open' | 'done' | 'new', p = 1) => (
    <div style={{ width: R ? 940 : 560, background: C.surface, border: `3px solid ${state === 'done' ? C.ink : state === 'new' ? C.ink : C.borderStrong}`, borderRadius: 22, padding: R ? '16px 18px' : '20px 24px', position: 'relative', opacity: Math.min(1, p * 1.5), boxShadow: '0 30px 60px -44px rgba(21,23,28,0.6)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: R ? 22 : 26, fontWeight: 760, letterSpacing: '0.06em', color: C.muted, marginBottom: 8 }}>
        <span>{title.toUpperCase()}</span>
        {state === 'open' ? <span style={{ width: 14, height: 14, borderRadius: '50%', background: '#E9A23B' }} /> : null}
      </div>
      {rows.map((r, i) => <div key={i} style={{ fontSize: R ? 36 : 38, fontWeight: 760, padding: '6px 0', borderBottom: i < rows.length - 1 ? `2px dashed ${C.border}` : 'none' }}>{r}</div>)}
      {state === 'done' ? (
        <div style={{ position: 'absolute', right: -14, top: -18, transform: `rotate(8deg) scale(${1.5 - 0.5 * cp})`, opacity: Math.min(1, cp * 1.5), background: C.lime, border: `4px solid ${C.ink}`, borderRadius: 14, padding: '4px 14px', fontSize: R ? 24 : 26, fontWeight: 850, letterSpacing: '0.04em', whiteSpace: 'nowrap' }}>{scene.close.text}</div>
      ) : null}
    </div>
  );
  const hp = pop(holdF, 'pop');
  const requests = (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 12, alignItems: R ? 'stretch' : 'flex-start' }}>
      {scene.intrude.map((x, i) => {
        if (frame < inF[i]) return null;
        const p = pop(inF[i], 'soft');
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 10, background: '#FFF4E0', border: '3px solid #E9A23B', borderRadius: 18, padding: '12px 20px', fontSize: R ? 32 : 34, fontWeight: 760, opacity: Math.min(1, p * 1.5), transform: `translateX(${(1 - p) * 40 + (moved ? 0 : shake)}px)` }}>
            <Icon name="chat" size={32} strokeWidth={2.4} />“{x.text}”
          </div>
        );
      })}
      {frame >= holdF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, background: C.ink, color: C.surface, borderRadius: 999, padding: '8px 24px 8px 10px', fontSize: R ? 30 : 32, fontWeight: 780, alignSelf: 'flex-start', transform: `scale(${0.85 + 0.15 * hp})`, transformOrigin: 'left center' }}>
          <span style={{ width: 38, height: 38, borderRadius: '50%', background: C.lime, display: 'grid', placeItems: 'center' }}><Icon name="hands" size={24} strokeWidth={2.4} /></span>{scene.hold.text}
        </div>
      ) : null}
    </div>
  );
  const np = pop(nextF, 'soft');
  const rp = pop(rsF, 'snappy'), mp = pop(mgrF, 'snappy');
  const chips = (
    <div style={{ display: 'flex', gap: 14, flexWrap: 'wrap', justifyContent: R ? 'flex-start' : 'center' }}>
      {scene.restart && frame >= rsF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 10, background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '8px 22px 8px 10px', fontSize: R ? 30 : 32, fontWeight: 780, transform: `scale(${0.85 + 0.15 * rp})` }}>
          <span style={{ width: 36, height: 36, borderRadius: '50%', background: C.sunken, display: 'grid', placeItems: 'center', fontSize: 24, fontWeight: 850 }}>↺</span>{scene.restart.text}
        </div>
      ) : null}
      {scene.manager && frame >= mgrF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 10, background: C.ink, color: C.surface, borderRadius: 999, padding: '8px 22px 8px 10px', fontSize: R ? 30 : 32, fontWeight: 780, transform: `scale(${0.85 + 0.15 * mp})` }}>
          <span style={{ width: 36, height: 36, borderRadius: '50%', background: C.lime, display: 'grid', placeItems: 'center' }}><Icon name="user" size={22} strokeWidth={2.6} /></span>{scene.manager.text}
        </div>
      ) : null}
    </div>
  );
  const next = moved ? card(scene.next.text, scene.intrude.map((x) => x.text), 'new', np) : null;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 16 : 24 }}>
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 16 : 40, alignItems: R ? 'stretch' : 'center', justifyContent: 'center' }}>
        <div style={{ transform: `translateX(${moved ? 0 : shake}px)` }}>{card(scene.deal.title, scene.deal.rows, closed ? 'done' : 'open')}</div>
        {!moved ? requests : (
          <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'center', gap: 18 }}>
            <div style={{ transform: R ? 'rotate(90deg)' : 'none' }}><Icon name="arrow" size={R ? 44 : 48} strokeWidth={2.6} /></div>
            {next}
          </div>
        )}
      </div>
      {chips}
    </div>
  );
};

// ---------- coinrecap: the steps as coins landing in a row

export const CoinRecap: React.FC<{ scene: Extract<Scene, { type: 'coinrecap' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const fs = scene.coins.map((c, i) => cue(c, 10 + i * 16));
  const lineF = cue(scene.line, 120);
  const size = R ? 250 : 270;
  const coin = (c: { text: string }, i: number) => {
    const f = fs[i];
    const p = frame >= f ? pop(f, 'pop') : 0;
    const y = interpolate(frame - f, [0, 12], [-260, 0], { ...clamp, easing: Easing.in(Easing.quad) });
    const bounce = frame >= f + 12 ? Math.sin(Math.min(1, (frame - f - 12) / 10) * Math.PI) * -14 : 0;
    return (
      <div key={i} style={{ width: size, height: size, borderRadius: '50%', flexShrink: 0, background: frame >= f ? 'radial-gradient(circle at 35% 30%, #F4F5F2, #C7C9BF 72%)' : 'transparent', border: `${frame >= f ? 8 : 4}px ${frame >= f ? 'solid' : 'dashed'} ${frame >= f ? C.ink : C.borderStrong}`, boxShadow: frame >= f ? 'inset 0 0 0 10px rgba(255,255,255,0.5), 0 24px 40px -24px rgba(21,23,28,0.6)' : 'none', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 6, transform: `translateY(${frame >= f ? y + bounce : 0}px)`, opacity: frame >= f ? Math.min(1, p * 2) : 0.5 }}>
        <span style={{ width: 52, height: 52, borderRadius: '50%', background: frame >= f ? C.ink : C.sunken, color: frame >= f ? C.lime : C.muted, display: 'grid', placeItems: 'center', fontSize: 30, fontWeight: 840 }}>{i + 1}</span>
        <span style={{ fontSize: R ? 40 : 42, fontWeight: 840, letterSpacing: '-0.03em', opacity: frame >= f ? 1 : 0 }}>{c.text}</span>
      </div>
    );
  };
  const lp = pop(lineF, 'pop');
  const banner = frame >= lineF ? (
    <div style={{ alignSelf: 'center', display: 'flex', alignItems: 'center', gap: 16, background: C.lime, border: `4px solid ${C.ink}`, borderRadius: 999, padding: R ? '12px 28px 12px 14px' : '14px 34px 14px 16px', fontSize: R ? 38 : 48, fontWeight: 840, letterSpacing: '-0.02em', whiteSpace: 'nowrap', opacity: Math.min(1, lp * 1.5), transform: `scale(${0.85 + 0.15 * lp})` }}>
      <Tick size={R ? 48 : 56} on={lp} />{scene.line.text}
    </div>
  ) : <div style={{ height: R ? 76 : 88 }} />;
  return R ? (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: 26, alignItems: 'center' }}>
      <div style={{ display: 'flex', gap: 20 }}>{scene.coins.slice(0, 3).map((c, i) => coin(c, i))}</div>
      <div style={{ display: 'flex', gap: 20 }}>{scene.coins.slice(3).map((c, i) => coin(c, i + 3))}</div>
      {banner}
    </div>
  ) : (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: 44, alignItems: 'center' }}>
      <div style={{ display: 'flex', gap: 24 }}>{scene.coins.map((c, i) => coin(c, i))}</div>
      {banner}
    </div>
  );
};
