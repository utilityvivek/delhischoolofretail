import React from 'react';
import { Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { Icon, type IconName } from '../components/Icon';
import { KineticText } from '../components/KineticText';
import { useLayout, useScene } from '../context';
import { Illustration } from '../illustrations/Illustration';
import { BrandPoster, Cubbies, Entrance, FLOOR, Rack, Room } from '../illustrations/Fixtures';
import { Person, type Arms, type PersonPose } from '../illustrations/Person';
import { CAST, managerLook } from '../illustrations/cast';
import { P } from '../illustrations/palette';
import { blinkAt, ease, gazeAt, hash, lipsAt, smooth, speaking, voiceTime } from '../illustrations/alive';
import type { HuddleShot, Scene } from '../types';

// Team Q&A on the shop floor. One scene with its own cuts: a wide of the huddle, close-ups
// of whoever is asking or answering (the rest of the team stays in soft focus behind them)
// and short demonstrations. Everyone keeps listening, blinking and reacting between lines.

type Spot = { x: number; y: number; k: number };
const TRAINER: Spot = { x: 600, y: FLOOR + 10, k: 1.05 };
const TEAM: Spot[] = [{ x: 905, y: FLOOR + 22, k: 1.02 }, { x: 1075, y: FLOOR - 6, k: 0.98 }, { x: 1245, y: FLOOR + 22, k: 1.02 }, { x: 1415, y: FLOOR - 6, k: 0.98 }];
const headY = (s: Spot) => s.y - 392 * s.k;

const Easel: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <path d={`M${x + 30} ${FLOOR - 250} L${x - 14} ${FLOOR + 4} M${x + 170} ${FLOOR - 250} L${x + 214} ${FLOOR + 4} M${x + 100} ${FLOOR - 250} L${x + 100} ${FLOOR - 24}`} stroke={P.wood} strokeWidth={12} strokeLinecap="round" />
    <rect x={x - 8} y={FLOOR - 530} width={216} height={296} rx={12} fill={P.inkSoft} />
    <rect x={x + 4} y={FLOOR - 518} width={192} height={272} rx={6} fill="#FFFFFF" />
    <rect x={x + 4} y={FLOOR - 518} width={192} height={52} rx={6} fill={P.lime} />
    <text x={x + 100} y={FLOOR - 483} textAnchor="middle" fontFamily={FONT} fontWeight={760} fontSize={25} fill={P.ink}>Pehle 10 second</text>
    {['Nazar', 'Smile', 'Welcome'].map((t, i) => (
      <g key={t}>
        <path d={`M${x + 24} ${FLOOR - 418 + i * 60} l9 10 l17 -22`} stroke="#2F8F4E" strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        <text x={x + 66} y={FLOOR - 406 + i * 60} fontFamily="Caveat" fontWeight={700} fontSize={42} fill={P.ink}>{t}</text>
      </g>
    ))}
  </g>
);

export const Store: React.FC<{ easel?: boolean }> = ({ easel = true }) => (
  <g>
    <Room width={2000} />
    <Entrance x={-70} />
    <rect x={-400} y={FLOOR - 640} width={3000} height={10} fill={P.floorLine} opacity={0.55} />
    <BrandPoster x={708} y={FLOOR - 590} w={150} />
    <Cubbies x={925} y={FLOOR - 556} width={368} rows={3} />
    <Rack x={1370} width={420} />
    {easel ? <Easel x={300} /> : null}
    {/* daylight from the entrance */}
    <path d={`M190 ${FLOOR} L470 ${FLOOR + 260} L-60 ${FLOOR + 260} L-70 ${FLOOR} Z`} fill="#FFFFFF" opacity={0.45} />
  </g>
);

const Chip: React.FC<{ icon: IconName; text: string; p: number; size?: number }> = ({ icon, text, p, size = 32 }) => (
  <div style={{ display: 'flex', alignItems: 'center', gap: size * 0.42, background: C.surface, borderRadius: size * 0.7, padding: `${size * 0.28}px ${size * 0.72}px ${size * 0.28}px ${size * 0.3}px`, boxShadow: '0 18px 36px -20px rgba(21,23,28,0.5)', border: `2px solid ${C.border}`, opacity: Math.min(1, p * 1.5), transform: `translateY(${(1 - p) * 26}px) scale(${0.9 + 0.1 * p})` }}>
    <div style={{ width: size * 1.5, height: size * 1.5, borderRadius: size * 0.46, background: C.lime, display: 'grid', placeItems: 'center' }}><Icon name={icon} size={size} strokeWidth={2.1} progress={p} /></div>
    <span style={{ fontFamily: FONT, fontSize: size, fontWeight: 700, letterSpacing: '-0.02em', color: C.ink, whiteSpace: 'nowrap' }}>{text}</span>
  </div>
);

export const Huddle: React.FC<{ scene: Extract<Scene, { type: 'huddle' }> }> = ({ scene }) => {
  const { frame, fps, at, startF, lesson } = useScene();
  const { isReel } = useLayout();
  const W = isReel ? 940 : 1560, H = isReel ? 940 : 650;
  const T = voiceTime(startF + frame, fps);
  const cue = (c: { at?: string; delay?: number }) => at(c.at, 0) + Math.round((c.delay ?? 0) * fps);
  const secs = (c: { at?: string; delay?: number }) => voiceTime(startF + cue(c), fps);

  const spots: Record<string, Spot> = { [scene.trainer.id]: TRAINER };
  scene.team.forEach((m, i) => { spots[m.id] = TEAM[i]; });
  const everyone = [scene.trainer.id, ...scene.team.map((m) => m.id)];
  const boss = scene.trainer.id;

  // ---------- acting: one pose per person at time t
  const acts = everyone.reduce<Record<string, { t: number; arms: Arms }[]>>((all, id, i) => {
    const rest: Arms = id === boss || i % 2 === 0 ? 'clasp' : 'down';
    const list: { t: number; arms: Arms }[] = [{ t: -99, arms: rest }];
    lesson.lines.forEach((l) => {
      if (l.who === id && l.gest) list.push({ t: l.start - 0.12, arms: l.gest }, { t: l.end + 0.15, arms: rest });
    });
    (scene.acts ?? []).forEach((a) => { if (a.who === id) list.push({ t: secs(a), arms: a.arms }); });
    all[id] = list.sort((a, b) => a.t - b.t);
    return all;
  }, {});
  const moods = (scene.moods ?? []).map((m) => ({ ...m, t: secs(m) }));
  const moodOf = (id: string, t: number) => {
    let h = id === boss ? 0.5 : 0.3;
    for (const m of moods) if ((m.who === id || m.who === 'all') && t >= m.t && t < m.t + m.hold) h = m.happy;
    return h;
  };
  const talkerAt = (t: number) => { let who = boss; for (const l of lesson.lines) if (l.who && spots[l.who] && l.start - 0.15 <= t) who = l.who; return who; };
  const turnOf = (id: string, t: number) => {
    const me = spots[id].x, who = talkerAt(t);
    if (id === boss) {
      const line = speaking(lesson, id, t), to = line?.to && spots[line.to] ? line.to : who !== boss ? who : undefined;
      return to ? 0.42 + (spots[to].x - 900) / 1100 : 0.62 + 0.3 * Math.sin(t * 1.25);
    }
    if (who === id || who === boss) return -0.62 - (me - 900) / 2600;
    return spots[who].x < me ? -0.7 : 0.6;
  };
  const pose = (id: string): PersonPose => {
    const seed = hash(id), line = speaking(lesson, id, T), lip = lipsAt(line, id, T), late = seed * 0.16;
    const list = acts[id]; let i = 0; while (i + 1 < list.length && list[i + 1].t <= T) i++;
    const happy = smooth((u) => moodOf(id, u - late), T, 0.4);
    // the person being answered nods along; the others nod now and then
    let nod = 0;
    for (const l of lesson.lines) {
      if (l.who !== boss || id === boss || l.start < 0) continue;
      const amp = l.to === id ? 7 : 3.2;
      for (const f of l.to === id ? [0.42, 0.78, 1.03] : [0.62, 1.05]) { const d = T - (l.start + (l.end - l.start) * f) - late; if (d > 0 && d < 0.75) nod += amp * Math.sin((d / 0.75) * Math.PI * 2) ** 2 * (1 - d); }
    }
    const laugh = moods.reduce((a, m) => { const d = T - m.t - late; return (m.who === 'all' || m.who === id) && m.happy === 1 && d > 0 && d < 1.3 ? a + Math.sin(d * 15) * (1.3 - d) : a; }, 0);
    return {
      alive: true, mouth: lip ? 'talk' : 'neutral', open: lip?.open, wide: lip?.wide, happy, nod: nod + 1.6 * laugh,
      arms: list[i].arms, ...(i > 0 ? { from: list[i - 1].arms, t: ease((T - list[i].t) / 0.42) } : {}),
      talkPhase: frame * 0.9 + seed * 20, turn: smooth((u) => turnOf(id, u - late), T, 0.38), gaze: gazeAt(T, seed), blink: blinkAt(T, seed),
      brow: (happy < 0.2 ? -2.5 : 0) + (!lip && talkerAt(T) !== boss && id === boss ? 2 : 0), breathe: T * 1.9 + seed * 6,
      tilt: 1.6 * Math.sin(T * 0.55 + seed * 9), lean: 0.55 * Math.sin(T * 0.75 + seed * 7) + (lip ? 0.5 : 0),
    };
  };
  const person = (id: string) => {
    const s = spots[id], st = id === boss ? managerLook(CAST[id]) : CAST[id];
    return <Person key={id} style={st} x={s.x} y={s.y} scale={s.k} pose={pose(id)} />;
  };
  const order = [...everyone].sort((a, b) => spots[a].y - spots[b].y);

  // ---------- cuts
  const shots = scene.shots.map((s) => ({ s, f: cue(s) })).sort((a, b) => a.f - b.f);
  let n = 0; while (n + 1 < shots.length && shots[n + 1].f <= frame) n++;
  const WIPE = 10;

  const view = (s: HuddleShot, f0: number, f1: number) => {
    const push = Math.min(1, Math.max(0, (frame - f0) / Math.max(1, f1 - f0)));
    let vh: number, cx: number, top: number;
    if (s.kind === 'cu') {
      const sp = spots[s.who!], fx = isReel ? 0.5 : s.q ? 0.76 : s.a ? 0.24 : 0.5;
      vh = (isReel ? 520 : 372) * (1 - 0.05 * push); const vw = (vh * W) / H;
      cx = sp.x - (fx - 0.5) * vw; top = headY(sp) - (isReel ? 0.62 : 0.4) * vh;
    } else if (s.kind === 'group') { vh = 500 * (1 - 0.03 * push); cx = 1130; top = headY(TEAM[1]) - 0.36 * vh; }
    else { vh = (s.high ? 940 : 690) * (1 - 0.035 * push); cx = isReel ? 1010 : 905; top = FLOOR + (s.high ? 118 : 96) - vh; }
    const vw = (vh * W) / H;
    return `${cx - vw / 2} ${top} ${vw} ${vh}`;
  };

  const Shot = (s: HuddleShot, f0: number, f1: number) => {
    if (s.kind === 'demo') {
      return (
        <>
          <Illustration bare visual={{ ...s.visual!, label: s.label }} width={W} height={H} delay={f0} />
          {s.chips ? (
            <div style={{ position: 'absolute', left: 0, right: 0, bottom: 24, display: 'flex', gap: 16, justifyContent: 'center', flexWrap: 'wrap' }}>
              {s.chips.map((c, i) => <Chip key={i} icon={c.icon} text={c.text} p={frame < cue(c) ? 0 : spring({ frame: frame - cue(c), fps, config: SPRING.snappy })} />)}
            </div>
          ) : null}
        </>
      );
    }
    const vb = view(s, f0, f1), close = s.kind === 'cu';
    const settle = interpolate(frame - f0, [0, 9], [1.03, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
    const chip = spring({ frame: frame - f0 - 3, fps, config: SPRING.snappy });
    const panel: React.CSSProperties = isReel
      ? { position: 'absolute', left: 48, right: 48, top: 40 }
      : { position: 'absolute', top: 0, bottom: 0, width: 800, display: 'flex', flexDirection: 'column', justifyContent: 'center', ...(s.q ? { left: 76 } : { right: 40 }) };
    const pill: React.CSSProperties = { alignSelf: 'flex-start', width: 'fit-content', fontFamily: FONT, fontSize: 32, fontWeight: 680, borderRadius: 999, padding: '9px 24px 11px', marginBottom: 26, opacity: chip, transform: `translateX(${(1 - chip) * -26}px)` };
    const fade = isReel ? 'linear-gradient(180deg, #F6F6F2 0%, #F6F6F2 34%, rgba(246,246,242,0) 52%)' : `linear-gradient(${s.q ? 90 : 270}deg, #F6F6F2 0%, rgba(246,246,242,0.97) 50%, rgba(246,246,242,0) 68%)`;
    const name = s.who ? lesson.lines.find((l) => l.who === s.who)?.name : undefined;
    return (
      <>
        <div style={{ position: 'absolute', inset: 0, transform: `scale(${settle})` }}>
          <svg width={W} height={H} viewBox={vb} style={{ position: 'absolute', inset: 0, filter: close ? 'blur(7px)' : undefined, transform: close ? 'scale(1.03)' : undefined }}>
            <Store />
            {order.filter((id) => !close || id !== s.who).map(person)}
          </svg>
          {close ? <div style={{ position: 'absolute', inset: 0, background: 'rgba(246,246,242,0.16)' }} /> : null}
          {s.q || s.a ? <div style={{ position: 'absolute', inset: 0, background: fade }} /> : null}
          {close ? <svg width={W} height={H} viewBox={vb} style={{ position: 'absolute', inset: 0 }}>{person(s.who!)}</svg> : null}
        </div>
        {s.q ? (
          <div style={panel}>
            <div style={{ ...pill, background: C.ink, color: C.surface }}><span style={{ color: C.lime }}>Sawaal {s.q.n}</span>&nbsp;&nbsp;{name}</div>
            <KineticText text={s.q.text} highlight={s.q.hl} size={isReel ? 64 : 78} delay={f0 + 6} stagger={3} />
          </div>
        ) : null}
        {s.a ? (
          <div style={panel}>
            <div style={{ ...pill, background: C.lime, color: C.ink }}>{name} · {scene.trainer.role}</div>
            <KineticText text={s.a.head} highlight={s.a.hl} size={isReel ? 60 : 72} delay={f0 + 5} stagger={3} />
            {s.a.items.length ? (
              <div style={{ display: 'flex', flexDirection: 'column', gap: 18, marginTop: 34 }}>
                {s.a.items.map((it, i) => {
                  const p = frame < cue(it) ? 0 : spring({ frame: frame - cue(it), fps, config: SPRING.snappy }), no = it.icon === 'cross';
                  return (
                    <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 22, opacity: p, transform: `translateX(${(1 - p) * 36}px)` }}>
                      <div style={{ width: 68, height: 68, borderRadius: 20, background: no ? '#F8DAD3' : C.lime, display: 'grid', placeItems: 'center', flexShrink: 0 }}><Icon name={it.icon} size={40} strokeWidth={2.3} progress={p} color={no ? '#B5351F' : C.ink} /></div>
                      <span style={{ fontFamily: FONT, fontSize: 46, fontWeight: 680, letterSpacing: '-0.025em', color: C.ink }}>{it.text}</span>
                    </div>
                  );
                })}
              </div>
            ) : null}
          </div>
        ) : null}
        {s.title ? (
          <div style={{ position: 'absolute', left: 0, right: 0, top: 22, display: 'flex', justifyContent: 'center' }}>
            <KineticText text={s.title} highlight="sawaal" size={isReel ? 76 : 88} delay={f0 + 12} stagger={4} align="center" />
          </div>
        ) : null}
        {s.words ? (
          <div style={{ position: 'absolute', left: 0, right: 0, top: 34, display: 'flex', gap: 26, justifyContent: 'center' }}>
            {s.words.map((w, i) => <Chip key={i} icon={w.icon} text={w.text} size={isReel ? 38 : 52} p={frame < cue(w) ? 0 : spring({ frame: frame - cue(w), fps, config: SPRING.pop })} />)}
          </div>
        ) : null}
        {s.label ? <div style={{ position: 'absolute', left: 22, top: 22, fontFamily: FONT, fontSize: 30, fontWeight: 650, background: C.ink, color: C.surface, borderRadius: 999, padding: '8px 22px', opacity: chip }}>{s.label}</div> : null}
      </>
    );
  };

  const end = (i: number) => shots[i + 1]?.f ?? shots[i].f + 200;
  const cur = shots[n], prev = shots[n - 1];
  // demonstrations wipe in and out behind a lime edge; conversation cuts are straight
  const wiping = prev && (cur.s.kind === 'demo' || prev.s.kind === 'demo') && !(cur.s.kind === 'demo' && prev.s.kind === 'demo' && !cur.s.label) && frame - cur.f < WIPE;
  const w = wiping ? Easing.inOut(Easing.cubic)((frame - cur.f + 1) / WIPE) : 1;
  return (
    <div style={{ position: 'relative', width: W, height: H, overflow: 'hidden', background: P.wall, borderRadius: 32, border: `2px solid ${C.borderStrong}`, boxShadow: '0 40px 80px -48px rgba(21,23,28,0.35)' }}>
      {wiping ? <div style={{ position: 'absolute', inset: 0 }}>{Shot(prev.s, prev.f, end(n - 1))}</div> : null}
      <div style={{ position: 'absolute', inset: 0, clipPath: wiping ? `inset(0 ${(1 - w) * 100}% 0 0)` : undefined }}>{Shot(cur.s, cur.f, end(n))}</div>
      {wiping ? <div style={{ position: 'absolute', top: 0, bottom: 0, left: `calc(${w * 100}% - 12px)`, width: 24, background: C.lime }} /> : null}
    </div>
  );
};
