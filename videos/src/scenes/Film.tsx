import React from 'react';
import { Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { Icon } from '../components/Icon';
import { KineticText } from '../components/KineticText';
import { useLayout, useScene } from '../context';
import { BrandPoster, Bubble, FLOOR, Room, WallClock } from '../illustrations/Fixtures';
import { Person, RichPeople, type Arms, type PersonPose } from '../illustrations/Person';
import { CAST, managerLook } from '../illustrations/cast';
import { P } from '../illustrations/palette';
import { blinkAt, ease, gazeAt, hash, lipsAt, smooth, speaking, voiceTime } from '../illustrations/alive';
import type { FilmCue, FilmItem, Scene } from '../types';
import { Store } from './Huddle';
import { DiaryPage } from './FirstWeek';
import { ExitWay, ShopBack, ShopTable, StockRoom } from './StoreSets';
import { ExitSign, FireCU, LadderProps, LiftCU, RestCU, Somebody, StockDoor, WetFloor } from './SafetySets';
import { CertCU, Hospital, JarCU, SalaryMsgCU, SlipCU, SumCU } from './PaySets';
import { BagsCU, BillCU, CashCU, LoginCU, MrpCU, PackingCU, ReturnCU, Road, TillCounter, UpiCU } from './CounterSets';
import { BayCU, CrateCU, DailyBay, FifoCU, PackCU, PriceCU } from './ShelfSets';
import { CartonRoom, DiaryCU, LabelCU, Mart, MartTable, MIRROR, PosCU, RosterCU, ShelfCU, TagCU } from './FullSets';

// A short acted film inside the lesson card. Actors, camera and props all follow cue lists
// (`at` a line, `w` a word), so a whole story beat is written in lesson.json without new code.
// Sets: street (outside the store), staff (staff room with lockers), home, floor (the store).

type S = Extract<Scene, { type: 'film' }>;
type ActorT = S['actors'][number];
type Fx = (name: string, start?: number) => number;
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// ---------- sets
const Street: React.FC<{ fx: Fx }> = ({ fx }) => {
  const open = fx('door'), mins = fx('clock', 60), X = 830, W = 1160, dx = 1240, dw = 330, top = FLOOR - 620;
  return (
    <g>
      <Room width={2300} wall="#F3F0E9" floor="#E3DFD6" />
      <rect x={-400} y={52} width={3100} height={16} fill="#E4DFD4" />
      {[120, 2060].map((x) => <g key={x}><rect x={x} y={68} width={84} height={FLOOR - 82} fill="#E9E4D9" /><rect x={x + 60} y={68} width={24} height={FLOOR - 82} fill="#DDD7CA" /></g>)}
      <BrandPoster x={300} y={FLOOR - 560} w={176} />
      <WallClock x={660} y={FLOOR - 500} r={84} time={`${Math.floor(9 + mins / 60)}:${(mins % 60).toFixed(2)}`} />
      {/* planter */}
      <g>{[[-34, -150, -22], [0, -186, 0], [36, -146, 24]].map(([lx, ly, r], i) => <g key={i} transform={`translate(${740 + lx} ${FLOOR + ly}) rotate(${r})`}><path d="M0 62 C-34 24 -26 -30 0 -56 C26 -30 34 24 0 62 Z" fill={i === 1 ? '#8FA89A' : '#6E8B7A'} /><path d="M0 54 V-32" stroke="#A9BFB2" strokeWidth={3} /></g>)}<path d={`M694 ${FLOOR - 92} h92 l-12 98 h-68 Z`} fill="#C9785B" /></g>
      {/* shop front */}
      <rect x={X} y={top - 112} width={W} height={112} rx={10} fill={P.ink} />
      <rect x={X + 34} y={top - 74} width={34} height={34} rx={9} fill={P.lime} />
      <text x={X + 88} y={top - 43} fontFamily={FONT} fontWeight={720} fontSize={42} letterSpacing={-1} fill={P.surface}>Fashion · Home · Daily needs</text>
      <rect x={X} y={top} width={W} height={606} fill={P.glass} />
      {[[X + 60, '#C9785B', '#4B5D7C'], [X + 220, '#8FA89A', '#E6DCCB'], [X + 900, '#D9A441', '#3A4862'], [X + 1040, '#4B5D7C', '#D8D0C2']].map(([x, a, b], i) => (
        <g key={i} transform={`translate(${x} ${FLOOR - 40})`}>
          <rect x={-30} y={0} width={120} height={20} rx={4} fill="#D9CBB4" /><path d="M30 0 V-330" stroke={P.steel} strokeWidth={7} /><circle cx={30} cy={-356} r={19} fill="#E9DFD0" />
          <path d="M-12 -318 Q30 -338 72 -318 L62 -190 L-2 -190 Z" fill={a as string} /><path d="M-2 -190 L62 -190 L70 -40 L36 -40 L30 -150 L24 -40 L-10 -40 Z" fill={b as string} />
        </g>
      ))}
      <path d={`M${X + 330} ${top + 30} l70 0 l-170 560 l-70 0 Z M${X + 1120} ${top + 30} l30 0 l-120 560 l-60 0 Z`} fill="#FFFFFF" opacity={0.35} />
      {/* doorway: the store inside, then two sliding panels */}
      <rect x={dx} y={top + 40} width={dw} height={566} fill="#FBF6EA" />
      <g opacity={0.9}><rect x={dx + 40} y={top + 180} width={250} height={8} fill={P.steel} />{[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M${dx + 60 + i * 38} ${top + 190} l15 14 v150 h-30 v-150 Z`} fill={[P.denim[1], P.garment[5], P.garment[0], P.denim[0], '#8FA89A', P.denim[3]][i]} opacity={0.75} />)}<rect x={dx} y={FLOOR - 70} width={dw} height={56} fill="#EBE3D2" /></g>
      {[0, 1].map((i) => { const w = dw / 2, x = i ? dx + w + open * (w - 24) : dx - open * (w - 24); return (
        <g key={i}><rect x={x} y={top + 40} width={w} height={566} fill="#DCE5E9" opacity={0.78} /><path d={`M${x + 34} ${top + 80} l40 0 l-30 220 l-34 0 Z`} fill="#fff" opacity={0.5} /><rect x={x} y={top + 40} width={w} height={566} fill="none" stroke={P.inkSoft} strokeWidth={8} /><rect x={i ? x + 16 : x + w - 26} y={top + 300} width={10} height={90} rx={5} fill={P.inkSoft} /></g>
      ); })}
      <rect x={X} y={top} width={W} height={606} fill="none" stroke={P.inkSoft} strokeWidth={10} />
      <rect x={dx - 90} y={top} width={12} height={606} fill={P.inkSoft} /><rect x={dx + dw + 78} y={top} width={12} height={606} fill={P.inkSoft} />
      <rect x={dx - 20} y={FLOOR + 6} width={dw + 40} height={26} rx={8} fill="#C9C3B6" />
    </g>
  );
};

const LX = 900, LW = 124, LT = FLOOR - 640;
const Staff: React.FC<{ fx: Fx }> = ({ fx }) => {
  const o = fx('locker'), phone = fx('phonein'), second = fx('newname'); // newname: a second name goes up on locker 02
  return (
    <g>
      <Room width={1900} wall="#EEF1F2" floor="#DDE0E0" />
      <BrandPoster x={300} y={FLOOR - 590} w={160} />
      <g><rect x={560} y={FLOOR - 600} width={220} height={150} rx={10} fill="#D9CBB4" /><rect x={572} y={FLOOR - 588} width={196} height={126} rx={5} fill="#F7F2E8" />{[0, 1, 2].map((i) => <rect key={i} x={586 + i * 62} y={FLOOR - 574 + (i % 2) * 8} width={50} height={66} rx={3} fill={['#FFFFFF', P.lime, '#FFFFFF'][i]} transform={`rotate(${[-3, 2, 4][i]} ${611 + i * 62} ${FLOOR - 540})`} />)}<text x={670} y={FLOOR - 474} textAnchor="middle" fontFamily={FONT} fontWeight={680} fontSize={22} fill={P.inkSoft}>Staff room</text></g>
      {/* lockers */}
      <rect x={LX - 12} y={LT - 14} width={LW * 5 + 24} height={628} rx={10} fill="#8A96A3" />
      {Array.from({ length: 10 }, (_, i) => {
        const cx = LX + (i % 5) * LW, cy = LT + Math.floor(i / 5) * 304, mine = i === 0;
        return (
          <g key={i}>
            <rect x={cx + 5} y={cy + 4} width={LW - 10} height={292} rx={6} fill={mine ? '#3A424C' : '#B8C2CC'} />
            {mine ? <g><rect x={cx + 5} y={cy + 196} width={LW - 10} height={9} fill="#5F6B78" /><g opacity={phone} transform={`translate(${cx + 58} ${cy + 164})`}><rect x={-19} y={-34} width={38} height={66} rx={7} fill={P.ink} /><rect x={-15} y={-28} width={30} height={52} rx={3} fill="#4B5D7C" /></g></g> : (
              <g>{[0, 1, 2].map((k) => <rect key={k} x={cx + 34} y={cy + 30 + k * 14} width={LW - 68} height={5} rx={2.5} fill="#98A4B0" />)}<rect x={cx + 40} y={cy + 88} width={44} height={26} rx={5} fill={P.surface} /><text x={cx + 62} y={cy + 108} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={20} fill={P.inkSoft}>{String(i + 1).padStart(2, '0')}</text>{i === 1 && second > 0.01 ? <g><rect x={cx + 5} y={cy + 4} width={LW - 10} height={292} rx={6} fill="#C5F82A" stroke="#7C8894" strokeWidth={3} opacity={Math.min(1, second * 3)} /><rect x={cx + 14} y={cy + 78} width={LW - 28} height={50} rx={6} fill={P.surface} opacity={Math.min(1, second * 3)} /><text x={cx + LW / 2} y={cy + 112} textAnchor="middle" fontFamily="Caveat" fontWeight={700} fontSize={32} fill={P.ink} style={{ clipPath: `inset(-40% ${(1 - Math.max(0, second * 1.5 - 0.5)) * 104 - 4}% -40% -4%)` }}>Nikhil</text><circle cx={cx + 21} cy={cy + 164} r={7} fill={P.ink} /></g> : null}<circle cx={cx + LW - 24} cy={cy + 160} r={7} fill="#6F7C89" /></g>
            )}
          </g>
        );
      })}
      {(() => { // Rohit's door, hinged on its right edge
        const w = LW - 10, hx = LX + 5 + w, k = Math.cos(o * 2.0), x0 = hx - w * k, sk = Math.sin(o * 2.0) * 26;
        return <g><path d={`M${hx} ${LT + 4} L${x0} ${LT + 4 - sk} L${x0} ${LT + 296 + sk} L${hx} ${LT + 296} Z`} fill={k < 0 ? '#9FABB7' : '#C5F82A'} stroke="#7C8894" strokeWidth={3} strokeLinejoin="round" />{k > 0.25 ? <g transform={`translate(${x0} 0) scale(${k} 1)`}><rect x={22} y={LT + 78} width={w - 44} height={50} rx={6} fill={P.surface} /><text x={w / 2} y={LT + 112} textAnchor="middle" fontFamily="Caveat" fontWeight={700} fontSize={32} fill={P.ink}>Rohit</text><circle cx={16} cy={LT + 164} r={7} fill={P.ink} /></g> : null}</g>;
      })()}
      {/* bench */}
      <rect x={1570} y={FLOOR - 120} width={260} height={24} rx={8} fill="#D9CBB4" /><path d={`M1600 ${FLOOR - 96} V${FLOOR} M1800 ${FLOOR - 96} V${FLOOR}`} stroke={P.inkSoft} strokeWidth={10} />
    </g>
  );
};

const Home: React.FC = () => (
  <g>
    <Room width={1700} wall="#F8F0E4" floor="#E7DAC5" />
    <rect x={230} y={FLOOR - 590} width={270} height={576} rx={8} fill="#A98660" /><rect x={250} y={FLOOR - 570} width={230} height={556} rx={5} fill="#C19E76" />{[0, 1].map((i) => <rect key={i} x={280} y={FLOOR - 536 + i * 262} width={170} height={222} rx={6} fill="none" stroke="#A98660" strokeWidth={6} />)}<circle cx={458} cy={FLOOR - 290} r={12} fill="#D9A441" />
    <g><rect x={650} y={FLOOR - 560} width={150} height={120} rx={6} fill="#8C6A4F" /><rect x={662} y={FLOOR - 548} width={126} height={96} fill="#F4EFE6" /><circle cx={702} cy={FLOOR - 508} r={14} fill="#C68A63" /><circle cx={746} cy={FLOOR - 508} r={14} fill="#9C6545" /><path d={`M680 ${FLOOR - 456} q22 -44 44 0 M724 ${FLOOR - 456} q22 -44 44 0`} fill="#8FA89A" /></g>
    <g><rect x={1130} y={FLOOR - 250} width={330} height={18} rx={6} fill="#8C6A4F" /><path d={`M1150 ${FLOOR - 232} V${FLOOR} M1440 ${FLOOR - 232} V${FLOOR}`} stroke="#8C6A4F" strokeWidth={12} /><rect x={1160} y={FLOOR - 110} width={270} height={12} fill="#8C6A4F" /><path d={`M1190 ${FLOOR - 252} q0 -70 34 -70 q34 0 34 70 Z`} fill="#C9785B" /><path d={`M1224 ${FLOOR - 320} q-30 -60 -44 -84 M1224 ${FLOOR - 320} q6 -60 20 -96 M1224 ${FLOOR - 320} q36 -40 54 -60`} stroke="#6E8B7A" strokeWidth={9} fill="none" strokeLinecap="round" /></g>
  </g>
);
const Shop: React.FC = () => <Store easel={false} />;

// ---------- overlay parts
const Pill: React.FC<{ children: React.ReactNode; p: number; tone?: 'ink' | 'lime' | 'white'; size?: number }> = ({ children, p, tone = 'white', size = 32 }) => (
  <div style={{ display: 'flex', alignItems: 'center', gap: 14, background: tone === 'ink' ? C.ink : tone === 'lime' ? C.lime : C.surface, color: tone === 'ink' ? C.surface : C.ink, borderRadius: 22, padding: `${size * 0.3}px ${size * 0.72}px ${size * 0.38}px`, fontFamily: FONT, fontSize: size, fontWeight: 690, letterSpacing: '-0.02em', whiteSpace: 'nowrap', boxShadow: '0 18px 36px -20px rgba(21,23,28,0.5)', border: tone === 'white' ? `2px solid ${C.border}` : 'none', opacity: Math.min(1, p * 1.5), transform: `translateY(${(1 - p) * 24}px) scale(${0.9 + 0.1 * p})` }}>{children}</div>
);

/** Someone standing in the doorway, seen only as a shadow across the floor. */
const ShadowFall: React.FC<{ v: number }> = ({ v }) => (v > 0.01 ? <g opacity={0.42 * v} fill="#15171C"><path d={`M2100 ${FLOOR + 30} L2100 ${FLOOR + 150} L${1500 - 520 * v} ${FLOOR + 132} L${1500 - 520 * v} ${FLOOR + 58} Z`} /><ellipse cx={1440 - 520 * v} cy={FLOOR + 95} rx={96} ry={42} /></g> : null);

export const Film: React.FC<{ scene: S }> = ({ scene }) => <RichPeople.Provider value={useScene().lesson.people === 'detailed'}><FilmScene scene={scene} /></RichPeople.Provider>;

const FilmScene: React.FC<{ scene: S }> = ({ scene }) => {
  const { frame, fps, at, startF, lesson, duration } = useScene();
  const { isReel } = useLayout(), rich = lesson.people === 'detailed';
  const wide = !!lesson.full && !isReel, W = wide ? 1920 : isReel ? 940 : 1560, H = wide ? 1080 : isReel ? 940 : 650; // wide: the film is the whole frame
  const T = voiceTime(startF + frame, fps);
  const cueF = (c: FilmCue) => at(c.at, 0) + Math.round((c.delay ?? 0) * fps);
  const secs = (c: FilmCue) => voiceTime(startF + cueF(c), fps);
  const pop = (c: FilmCue, cfg: (typeof SPRING)[keyof typeof SPRING] = SPRING.snappy) => (frame < cueF(c) ? 0 : spring({ frame: frame - cueF(c), fps, config: cfg }));

  // props that move: each name holds a list of cues with target values
  const fx: Fx = (name, start = 0) => {
    let v = start;
    for (const k of (scene.fx?.[name] ?? []).map((q) => ({ ...q, t: secs(q) })).sort((a, b) => a.t - b.t)) if (T >= k.t) v += (k.v - v) * ((k.dur ?? 0.6) < 0.02 ? 1 : ease((T - k.t) / Math.max(0.01, k.dur ?? 0.6)));
    return v;
  };

  // ---------- actors
  const actors = scene.actors.map((a) => ({ ...a, keys: (a.keys ?? []).map((k) => ({ ...k, t: secs(k) })).sort((p, q) => p.t - q.t) }));
  type A = (typeof actors)[number];
  const place = (a: A, t: number) => {
    let x = a.x, x0 = a.x, walk: number | undefined, dir = 0, amt = 0, gait = 0, stride = 0;
    for (const k of a.keys) {
      if (k.x === undefined) continue;
      const d = k.dur ?? Math.max(0.5, Math.abs(k.x - x0) / 300), p = d < 0.02 ? (t >= k.t ? 1 : 0) : (t - k.t) / d; // a jump lands on the very frame of the cut
      if (p > 0) { x = x0 + (k.x - x0) * Easing.inOut(Easing.quad)(Math.min(1, p)); dir = p < 1 ? Math.sign(k.x - x0) : 0; walk = p < 1 && Math.abs(k.x - x0) > 8 ? (Math.abs(x - x0) / 236) * Math.PI * 2 : undefined;
        if (rich && walk !== undefined) { const v = Math.abs(k.x - x0) / d; gait = Math.max(0, Math.min(1, (v - 345) / 65)); stride = Math.max(150, Math.min(250, 140 + v * 0.32)) * (1 - gait) + 430 * gait; walk = (Math.abs(x - x0) / stride + 0.28) * Math.PI * 2; amt = ease(Math.min(1, Math.min(Math.abs(x - x0), Math.abs(k.x - x)) / 46)); } }
      x0 = k.x;
    }
    return { x, walk, dir, amt, gait, stride };
  };
  // size and ground can move too: someone coming straight at the camera
  const depth = (a: A, t: number) => {
    let k = a.k ?? 1, y = a.y ?? 12, going = false;
    for (const q of a.keys) { if (q.k === undefined && q.y === undefined) continue; const p = (q.dur ?? 0.8) < 0.02 ? (t >= q.t ? 1 : 0) : (t - q.t) / (q.dur ?? 0.8), e = p <= 0 ? 0 : Easing.in(Easing.quad)(Math.min(1, p)); k += ((q.k ?? k) - k) * e; y += ((q.y ?? y) - y) * e; if (q.k !== undefined && p > 0 && p < 1) going = true; }
    return { k, y, going };
  };
  const value = (a: A, key: 'turn' | 'happy' | 'brow' | 'nod' | 'down' | 'shake', t: number, d: number) => { let v = (a as Partial<Record<typeof key, number>>)[key] ?? d; for (const k of a.keys) if (k.t <= t && k[key] !== undefined) v = k[key]!; return v; };
  const pose = (a: A): PersonPose => {
    const seed = hash(a.id), who = a.as ?? a.id, ln = speaking(lesson, who, T), lip = lipsAt(ln, who, T), pl = place(a, T); if (depth(a, T).going) pl.walk = T * 13;
    const list: { t: number; arms: Arms }[] = [{ t: -99, arms: a.arms ?? 'down' }, ...a.keys.filter((k) => k.arms).map((k) => ({ t: k.t, arms: k.arms! }))];
    let i = 0; while (i + 1 < list.length && list[i + 1].t <= T) i++;
    let item: FilmItem | '' | undefined = a.item; for (const k of a.keys) if (k.t <= T && k.item !== undefined) item = k.item;
    const turn = smooth((u) => { const q = place(a, u); return q.dir ? q.dir * 0.85 : value(a, 'turn', u, 0); }, T, 0.34);
    return {
      alive: true, mouth: lip ? 'talk' : 'neutral', open: lip?.open, wide: lip?.wide, happy: smooth((u) => value(a, 'happy', u, 0.35), T, 0.4),
      brow: smooth((u) => value(a, 'brow', u, 0), T, 0.3), nod: smooth((u) => value(a, 'nod', u, 0), T, 0.3) + 0.9 * Math.sin(T * 1.2 + seed * 7),
      down: smooth((u) => value(a, 'down', u, 0), T, 0.24), shake: smooth((u) => value(a, 'shake', u, 0), T, 0.5), ...(rich ? { talkAmt: smooth((u) => (speaking(lesson, who, u) ? 1 : 0), T, 0.7) } : {}), arms: list[i].arms, ...(i > 0 ? { from: list[i - 1].arms, t: ease((T - list[i].t) / 0.42) } : {}), item: item || undefined,
      talkPhase: frame * 0.9 + seed * 20, walk: pl.walk, ...(rich && pl.walk !== undefined ? { dir: pl.dir, walkAmt: pl.dir ? pl.amt : 1, gait: pl.gait, stride: pl.stride || 205 } : {}), turn, gaze: gazeAt(T, seed), blink: blinkAt(T, seed), breathe: T * 1.9 + seed * 6,
      tilt: 1.5 * Math.sin(T * 0.55 + seed * 9), lean: pl.walk === undefined ? 0.5 * Math.sin(T * 0.75 + seed * 7) : 0,
    };
  };
  const style = (a: ActorT) => { let look = a.look ?? a.id; for (const k of a.keys ?? []) if (k.look && secs(k) <= T) look = k.look; return a.manager ? managerLook(CAST[look]) : CAST[look]; };
  const groundOf = (a: ActorT) => FLOOR + ((a as A).keys?.some((q) => q.y !== undefined) ? depth(a as A, T).y : a.y ?? 12);
  const draw = (a: A) => {
    const { x } = place(a, T), y = groundOf(a), born = a.show ? T - secs(a.show) : 9; // `show`: comes in through a doorway, small and then full size
    if (born <= 0) return null;
    const grow = 0.86 + 0.14 * ease(born / 1.1);
    return <g key={a.id} opacity={Math.min(1, born / 0.3)} transform={born < 1.1 ? `translate(${x} ${y - 26 * (1 - ease(born / 1.1))}) scale(${grow}) translate(${-x} ${-y})` : undefined}><ellipse cx={x} cy={y + 2} rx={70} ry={9} fill={P.ink} opacity={0.09} /><Person style={style(a)} x={x} y={y} scale={depth(a, T).k} pose={pose(a)} /></g>;
  };
  const ordered = [...actors].sort((a, b) => groundOf(a) - groundOf(b));

  // ---------- camera: cuts, or eased moves when `dur` is given; always a slow push
  const cams = scene.cams.map((c) => ({ ...c, f: cueF(c) })).sort((a, b) => a.f - b.f);
  let n = 0; while (n + 1 < cams.length && cams[n + 1].f <= frame) n++;
  const cam = cams[n], next = cams[n + 1]?.f ?? duration, drift = Math.min(1, Math.max(0, (frame - Math.max(0, cam.f)) / Math.max(1, next - cam.f)));
  let { cx, cy, vh } = cam;
  if (cam.dur && n > 0) { const p = ease((frame - cam.f) / (cam.dur * fps)), q = cams[n - 1]; cx = q.cx + (cx - q.cx) * p; cy = q.cy + (cy - q.cy) * p; vh = q.vh * 0.965 + (vh - q.vh * 0.965) * p; }
  vh *= (isReel ? 1.32 : 1) * (1 - 0.035 * drift);
  const vw = (vh * W) / H, vb = `${cx - vw / 2} ${cy - vh / 2} ${vw} ${vh}`, focus = cam.focus, set = cam.set ?? scene.set, tone = cam.tone ?? 'day';
  const setEl: React.ReactNode = set === 'street' ? <Street fx={fx} /> : set === 'staff' ? <Staff fx={fx} /> : set === 'home' ? <Home /> : set === 'shop' ? <ShopBack fx={fx} /> : set === 'stock' ? <StockRoom fx={fx} /> : set === 'exit' ? <ExitWay fx={fx} frame={frame} />
    : set === 'mart' || set === 'kurtas' ? <Mart fx={fx} frame={frame} kurtas={set === 'kurtas'} /> : set === 'aisle' ? <Mart fx={fx} frame={frame} kurtas bay={<DailyBay fx={fx} />} /> : set === 'till' ? <Mart fx={fx} frame={frame} kurtas till={false} bay={<DailyBay fx={(n) => (n === 'fill' || n === 'front' ? 1 : 0)} />} /> : set === 'road' ? <Road fx={fx} frame={frame} />
    : set === 'safestore' ? <g><Mart fx={fx} frame={frame} kurtas bay={<DailyBay fx={(n) => (n === 'fill' || n === 'front' ? 1 : 0)} />} right={<StockDoor fx={fx} />} /><ExitSign /></g> : set === 'stockroom' || set === 'ladder' ? <CartonRoom fx={fx} /> : set === 'lift' ? <LiftCU fx={fx} frame={frame} /> : set === 'rest' ? <RestCU fx={fx} /> : set === 'fire' ? <FireCU fx={fx} frame={frame} />
    : set === 'sum' ? <SumCU fx={fx} /> : set === 'salary' ? <SalaryMsgCU fx={fx} /> : set === 'slip' ? <SlipCU fx={fx} /> : set === 'jar' ? <JarCU fx={fx} /> : set === 'hospital' ? <Hospital fx={fx} /> : set === 'certificate' ? <CertCU fx={fx} />
    : set === 'packing' ? <PackingCU fx={fx} /> : set === 'mrp' ? <MrpCU fx={fx} /> : set === 'upi' ? <UpiCU fx={fx} frame={frame} /> : set === 'cash' ? <CashCU fx={fx} /> : set === 'bill' ? <BillCU fx={fx} /> : set === 'return' ? <ReturnCU fx={fx} /> : set === 'login' ? <LoginCU fx={fx} /> : set === 'bags' ? <BagsCU fx={fx} />
    : set === 'label' ? <LabelCU fx={fx} /> : set === 'pack' ? <PackCU fx={fx} /> : set === 'fifo' ? <FifoCU fx={fx} /> : set === 'bay' ? <BayCU fx={fx} /> : set === 'price' ? <PriceCU fx={fx} /> : set === 'crate' ? <CrateCU fx={fx} /> : set === 'cartons' ? <CartonRoom fx={fx} /> : set === 'tag' ? <TagCU fx={fx} frame={frame} /> : set === 'pos' ? <PosCU fx={fx} frame={frame} /> : set === 'shelf' ? <ShelfCU fx={fx} /> : set === 'roster' ? <RosterCU fx={fx} />
    : set === 'diary' ? <DiaryCU frame={frame} pages={(scene.pages ?? []).map((p) => ({ ...p, f: cueF(p), mark: p.mark && cueF(p.mark), strike: p.strike && cueF(p.strike), live: p.live?.map(cueF) }))} /> : <Shop />;
  const flat = ['tag', 'pos', 'shelf', 'roster', 'diary', 'label', 'pack', 'fifo', 'bay', 'price', 'crate', 'packing', 'mrp', 'upi', 'cash', 'bill', 'return', 'login', 'bags', 'lift', 'rest', 'fire', 'sum', 'salary', 'slip', 'jar', 'certificate'].includes(set); // close-ups: no people in the shot
  const here = ordered.filter((a) => !flat && (!a.in || a.in.includes(set)) && (!a.only || a.only.includes(tone)));
  const FILTER: Record<string, string | undefined> = { night: 'brightness(0.92) saturate(0.95)', dim: 'brightness(0.66) saturate(0.82)', flash: 'sepia(0.42) saturate(0.8) brightness(1.05)', evening: 'saturate(1.06)', cctv: 'grayscale(1) contrast(1.22) brightness(0.86)' };
  const full: React.CSSProperties = { position: 'absolute', inset: 0 };

  const over = (scene.over ?? []).filter((o) => frame >= cueF(o) && (!o.off || frame < cueF(o.off) + 8));
  const out = (o: { off?: FilmCue }) => (o.off ? 1 - interpolate(frame - cueF(o.off), [0, 8], [0, 1], clamp) : 1);
  const bubbles = over.filter((o) => o.kind === 'bubble');
  const cutP = n > 0 && !cam.dur ? interpolate(frame - cam.f, [0, 8], [1.025, 1], { ...clamp, easing: Easing.out(Easing.cubic) }) : 1;

  return (
    <div style={wide ? { position: 'absolute', inset: 0, overflow: 'hidden', background: '#F6F1E8' } : { position: 'relative', width: W, height: H, overflow: 'hidden', background: P.wall, borderRadius: 32, border: `2px solid ${C.borderStrong}`, boxShadow: '0 40px 80px -48px rgba(21,23,28,0.35)' }}>
      <div style={{ ...full, transform: `scale(${cutP})`, filter: FILTER[tone] }}>
        <svg width={W} height={H} viewBox={vb} style={{ ...full, filter: focus ? 'blur(6px)' : undefined, transform: focus ? 'scale(1.02)' : undefined }}>
          {setEl}
          <defs><clipPath id="mirror"><rect x={MIRROR.x} y={MIRROR.y} width={MIRROR.w} height={MIRROR.h} rx={8} /></clipPath></defs>
          {here.filter((a) => a.mirror).map((a) => <g key={a.id} clipPath="url(#mirror)"><g opacity={0.86}>{draw(a)}</g></g>)}
          {here.filter((a) => a.behind && !a.mirror && (!focus || !focus.includes(a.id))).map(draw)}
          {set === 'shop' ? <ShopTable fx={fx} frame={frame} /> : set === 'mart' || set === 'kurtas' ? <MartTable fx={fx} /> : set === 'till' ? <TillCounter fx={fx} frame={frame} /> : set === 'ladder' ? <LadderProps fx={fx} frame={frame} /> : set === 'safestore' ? <Somebody fx={fx} /> : null}
          {here.filter((a) => !a.behind && !a.mirror && (!focus || !focus.includes(a.id))).map(draw)}
          {set === 'safestore' ? <WetFloor fx={fx} /> : set === 'stockroom' ? <ShadowFall v={fx('shadow')} /> : null}
        </svg>
        {over.filter((o) => o.kind === 'list').map((o, i) => <div key={i} style={{ ...full, opacity: out(o), background: isReel ? 'linear-gradient(180deg, #F6F6F2 0%, #F6F6F2 40%, rgba(246,246,242,0) 60%)' : `linear-gradient(${o.side === 'right' ? 270 : 90}deg, #F6F6F2 0%, rgba(246,246,242,0.96) 50%, rgba(246,246,242,0) 70%)` }} />)}
        {focus ? <svg width={W} height={H} viewBox={vb} style={full}>{here.filter((a) => focus.includes(a.id)).map(draw)}</svg> : null}
        <svg width={W} height={H} viewBox={vb} style={full}>
          {bubbles.map((o, i) => { const a = actors.find((q) => q.id === o.who); if (!a) return null; const { x } = place(a, T), y = groundOf(a) - 462 * (a.k ?? 1); return <g key={i} opacity={out(o)}><Bubble x={x} y={y} text={o.text!} p={pop(o, SPRING.pop)} dark={!o.think} side={o.side ?? 'right'} maxW={o.maxW ?? 520} minY={cy - vh / 2 + 14} minX={cx - vw / 2 + 14} maxX={cx + vw / 2 - 14} /></g>; })}
        </svg>
      </div>
      {tone === 'night' ? <div style={{ ...full, background: 'radial-gradient(ellipse 70% 85% at 50% 46%, #C3CEF2 0%, #8D9DD2 100%)', mixBlendMode: 'multiply' }} /> : null}
      {tone === 'evening' ? <div style={{ ...full, background: 'linear-gradient(180deg, #FFD9AE 0%, #FFE7CB 45%, #F3C9A0 100%)', mixBlendMode: 'multiply', opacity: 0.42 }} /> : null}
      {tone === 'alarm' ? <div style={{ ...full, background: 'radial-gradient(ellipse 80% 90% at 50% 40%, rgba(194,65,43,0.05) 30%, rgba(194,65,43,0.62) 100%)', opacity: 0.45 + 0.55 * Math.abs(Math.sin(frame / 9)) }} /> : null}
      {tone === 'dim' ? <div style={{ ...full, background: 'radial-gradient(ellipse 34% 58% at 50% 52%, rgba(255,240,200,0.42) 0%, rgba(20,22,30,0.06) 62%, rgba(12,14,22,0.55) 100%)' }} /> : null}
      {tone === 'flash' ? <div style={{ ...full, background: 'radial-gradient(ellipse 72% 78% at 50% 50%, rgba(255,250,236,0) 52%, rgba(255,250,236,0.94) 100%)' }} /> : null}
      {tone === 'cctv' ? (
        <div style={{ ...full, fontFamily: FONT, color: '#fff', fontWeight: 640, fontSize: 32, letterSpacing: '0.02em' }}>
          <div style={{ ...full, background: 'repeating-linear-gradient(180deg, rgba(0,0,0,0.2) 0 2px, rgba(0,0,0,0) 2px 5px)' }} />
          <div style={{ ...full, background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)' }} />
          <div style={{ position: 'absolute', left: 0, right: 0, top: (frame * 9) % (H + 160) - 160, height: 90, background: 'linear-gradient(180deg, rgba(255,255,255,0), rgba(255,255,255,0.08), rgba(255,255,255,0))' }} />
          <div style={{ position: 'absolute', left: 40, top: 30, display: 'flex', alignItems: 'center', gap: 14 }}><span style={{ width: 22, height: 22, borderRadius: 11, background: '#E5392B', opacity: frame % 30 < 18 ? 1 : 0.15 }} />CAM 2</div>
          <div style={{ position: 'absolute', right: 40, top: 30 }}>{cam.stamp}</div>
          {[[34, 26, 0], [W - 38, 26, 90], [W - 38, H - 30, 180], [34, H - 30, 270]].map(([x, y, r], i) => <svg key={i} width={60} height={60} viewBox="0 0 60 60" style={{ position: 'absolute', left: x - 18, top: y - 18, transform: `rotate(${r}deg)`, opacity: 0.8 }}><path d="M4 26 V4 H26" stroke="#fff" strokeWidth={5} fill="none" /></svg>)}
        </div>
      ) : null}
      {over.map((o, i) => {
        const p = pop(o), op = out(o);
        if (o.kind === 'label') return <div key={i} style={{ position: 'absolute', ...(wide ? { right: 44, top: 36 } : { left: 22, top: 22 }), opacity: op }}><Pill p={p} tone="ink" size={wide ? 38 : 30}>{o.text}</Pill></div>;
        if (o.kind === 'name') return <div key={i} style={{ position: 'absolute', left: o.x !== undefined ? `${o.x}%` : 32, bottom: wide ? 96 : 30, opacity: op }}><Pill p={p} tone="lime" size={wide ? 42 : 34}>{o.text}</Pill></div>;
        if (o.kind === 'clock') return <div key={i} style={{ position: 'absolute', ...(o.side === 'left' ? { left: wide ? 64 : 30, bottom: wide ? 92 : 28 } : { right: wide ? 44 : 30, top: wide ? 36 : 26 }), opacity: op }}><Pill p={p} size={56}><Icon name="clock" size={52} strokeWidth={2.2} />{o.text}</Pill></div>;
        if (o.kind === 'stamp') { const s = frame < cueF(o) ? 0 : interpolate(frame - cueF(o), [0, 6], [2.1, 1], { ...clamp, easing: Easing.in(Easing.cubic) }); return <div key={i} style={{ position: 'absolute', left: `${o.x ?? 50}%`, top: `${o.y ?? 30}%`, opacity: op * interpolate(frame - cueF(o), [0, 4], [0, 1], clamp), transform: `translate(-50%,-50%) rotate(-9deg) scale(${s})`, fontFamily: FONT, fontWeight: 800, fontSize: 96, letterSpacing: '0.02em', color: '#C2412B', border: '9px solid #C2412B', borderRadius: 20, padding: '2px 34px 10px', background: 'rgba(255,255,255,0.82)' }}>{o.text}</div>; }
        if (o.kind === 'chips') return <div key={i} style={{ position: 'absolute', left: 0, right: 0, bottom: 26, display: 'flex', justifyContent: 'center', gap: 18, opacity: op }}>{(o.items ?? []).map((it, j) => { const q = pop(it); return <div key={j} style={{ visibility: q ? 'visible' : 'hidden' }}><Pill p={q}><span style={{ width: 50, height: 50, borderRadius: 15, background: it.no ? '#F8DAD3' : C.lime, display: 'grid', placeItems: 'center', marginLeft: -10 }}><Icon name={it.icon ?? 'check'} size={32} strokeWidth={2.2} progress={q} color={it.no ? '#B5351F' : C.ink} /></span>{it.text}</Pill></div>; })}</div>;
        if (o.kind === 'list') return (
          <div key={i} style={{ position: 'absolute', opacity: op, ...(isReel ? { left: 44, right: 44, top: 34 } : { top: 0, bottom: 0, width: 750, display: 'flex', flexDirection: 'column', justifyContent: 'center', ...(o.side === 'right' ? { right: 30 } : { left: 70 }) }) }}>
            {o.text ? <KineticText text={o.text} highlight={o.hl} size={isReel ? 56 : 66} delay={cueF(o) + 4} stagger={3} /> : null}
            <div style={{ display: 'flex', flexDirection: 'column', gap: 22, marginTop: o.text ? 34 : 0 }}>
              {(o.items ?? []).map((it, j) => { const q = pop(it), live = frame >= cueF(it) && (j === (o.items ?? []).length - 1 || frame < cueF((o.items ?? [])[j + 1])); return (
                <div key={j} style={{ display: 'flex', alignItems: 'center', gap: 24, opacity: q, transform: `translateX(${(1 - q) * 40}px)` }}>
                  <div style={{ width: 76, height: 76, borderRadius: 24, background: live ? C.lime : C.ink, color: live ? C.ink : C.surface, display: 'grid', placeItems: 'center', flexShrink: 0, fontFamily: FONT, fontWeight: 780, fontSize: 42 }}>{it.icon ? <Icon name={it.icon} size={42} strokeWidth={2.3} progress={q} color={live ? C.ink : C.surface} /> : j + 1}</div>
                  <span style={{ fontFamily: FONT, fontSize: isReel ? 42 : 48, lineHeight: 1.12, fontWeight: 690, letterSpacing: '-0.03em', color: C.ink }}>{it.text}</span>
                </div>
              ); })}
            </div>
          </div>
        );
        if (o.kind === 'diary') return <div key={i} style={{ position: 'absolute', right: 44, top: 34, opacity: Math.min(op, p * 1.5), transform: `translateY(${(1 - p) * 60}px) rotate(${2 - 0.5 * p}deg)` }}><DiaryPage width={o.wide ? 940 : 640} height={572} size={o.wide ? 42 : 46} title={o.text} rows={(o.items ?? []).map((it) => ({ text: it.text, p: interpolate(frame - cueF(it), [0, 16], [0, 1], clamp) }))} /></div>;
        if (o.kind === 'term') { // the only words on screen: a difficult term and what it stands for
          const q = pop(o, SPRING.soft);
          return (
            <div key={i} style={{ position: 'absolute', ...(o.side === 'right' ? { right: 64 } : { left: 64 }), ...(o.y !== undefined ? { top: `${o.y}%` } : { bottom: 92 }), opacity: Math.min(op, q * 1.6), transform: `translateX(${(1 - q) * (o.side === 'right' ? 70 : -70)}px)`, background: C.ink, borderRadius: 30, padding: '20px 44px 28px 40px', borderLeft: `16px solid ${C.lime}`, boxShadow: '0 34px 60px -30px rgba(21,23,28,0.65)', fontFamily: FONT }}>
              <div style={{ color: C.lime, fontWeight: 800, fontSize: 104, letterSpacing: '-0.035em', lineHeight: 1.02 }}>{o.text}</div>
              {o.sub ? <div style={{ color: C.surface, fontWeight: 640, fontSize: 48, letterSpacing: '-0.02em', marginTop: 6 }}>{o.sub}</div> : null}
            </div>
          );
        }
        if (o.kind === 'call') { // a phone in the customer's hand
          const q = pop(o, SPRING.soft), miss = !!o.swap && frame >= cueF(o.swap), t = (frame - cueF(o)) / fps, buzz = !miss && t % 2 < 1.15 ? 1 : 0;
          return (
            <svg key={i} width={W} height={H} viewBox="0 0 1920 1080" style={{ ...full, opacity: Math.min(op, q * 1.8), transform: `translate(${buzz * 5 * Math.sin(frame * 2.6)}px, ${(1 - q) * 420}px) rotate(${buzz * 0.7 * Math.sin(frame * 2.1)}deg)` }}>
              <path d="M1180 1120 Q1330 980 1304 760 Q1290 690 1240 700 L1180 760 Z M700 1120 Q600 960 640 800 Q660 742 700 756 L760 900 Z" fill="#9C6545" /><path d="M640 1120 H1290 L1250 1000 H690 Z" fill="#B4677A" />
              <rect x={694} y={66} width={532} height={994} rx={76} fill="rgba(21,23,28,0.25)" /><rect x={690} y={50} width={532} height={994} rx={76} fill="#1B1D23" /><rect x={712} y={72} width={488} height={950} rx={58} fill={miss ? '#F2F2EE' : '#24304E'} /><rect x={880} y={92} width={152} height={30} rx={15} fill="#0E1014" />
              <text x={956} y={214} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={38} fill={miss ? '#C2412B' : '#C8D2EE'}>{miss ? o.swap!.text : o.sub}</text>
              <circle cx={956} cy={420} r={128 + (miss ? 0 : 16 * ((t * 1.1) % 1))} fill={miss ? 'none' : '#5D6FA6'} opacity={0.45 * (1 - ((t * 1.1) % 1))} /><circle cx={956} cy={420} r={128} fill="#E9DFC9" /><clipPath id="papa"><circle cx={956} cy={420} r={128} /></clipPath><g clipPath="url(#papa)"><Person style={CAST.sharmaji} x={956} y={1130} scale={1.86} pose={{ alive: true, mouth: 'neutral', happy: 0.9, arms: 'down' }} /></g>
              <text x={956} y={662} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={112} letterSpacing={-4} fill={miss ? C.ink : '#fff'}>{o.text}</text>
              {miss ? <g><rect x={776} y={792} width={360} height={98} rx={49} fill={C.ink} opacity={0.1} /><text x={956} y={856} textAnchor="middle" fontFamily={FONT} fontWeight={680} fontSize={40} fill={C.ink}>Call back</text></g> : <g>{[[832, '#E5533B', 135], [1080, '#35B265', 0]].map(([x, col, r]) => <g key={x as number} transform={`translate(${x} 858)`}><circle r={66} fill={col as string} /><g transform={`rotate(${r})`}><path d="M-26 -22 q-6 8 0 20 q12 24 34 34 q12 5 19 -2 l6 -8 q3 -5 -2 -9 l-13 -9 q-5 -3 -9 1 l-5 5 q-12 -7 -18 -18 l5 -5 q4 -4 1 -9 l-8 -13 q-4 -5 -9 -2 Z" fill="#fff" /></g></g>)}</g>}
            </svg>
          );
        }
        if (o.kind === 'timer') { // seconds passing, on a ring
          const q = pop(o), a0 = o.n0 ?? 0, a1 = o.n1 ?? 3, k = interpolate(frame - cueF(o), [0, (o.dur ?? a1 - a0) * fps], [0, 1], clamp), val = a0 + (a1 - a0) * k, R = 92, L = 2 * Math.PI * R;
          return (
            <div key={i} style={{ position: 'absolute', ...(o.x !== undefined ? { left: `${o.x}%` } : { right: 60 }), top: o.y !== undefined ? `${o.y}%` : 48, width: 240, height: 240, borderRadius: 120, background: C.surface, boxShadow: '0 30px 60px -28px rgba(21,23,28,0.55)', opacity: Math.min(op, q * 1.5), transform: `scale(${0.7 + 0.3 * q})`, display: 'grid', placeItems: 'center' }}>
              <svg width={240} height={240} style={{ position: 'absolute', inset: 0, transform: 'rotate(-90deg)' }}><circle cx={120} cy={120} r={R} fill="none" stroke="#E7E7E1" strokeWidth={20} /><circle cx={120} cy={120} r={R} fill="none" stroke={C.lime} strokeWidth={20} strokeLinecap="round" strokeDasharray={L} strokeDashoffset={L * (1 - k)} /></svg>
              <div style={{ textAlign: 'center', fontFamily: FONT, color: C.ink, lineHeight: 0.9 }}><div style={{ fontWeight: 820, fontSize: 92, letterSpacing: '-0.05em' }}>{Math.min(a1, Math.floor(val + 0.02))}</div><div style={{ fontWeight: 660, fontSize: 28, marginTop: 8 }}>second</div></div>
            </div>
          );
        }
        if (o.kind === 'three') return <div key={i} style={{ position: 'absolute', left: 0, right: 0, bottom: 96, display: 'flex', justifyContent: 'center', gap: 30, opacity: op }}>{(o.items ?? []).map((it, j) => { // three calm words to keep
          const q = pop(it, SPRING.soft);
          return <div key={j} style={{ opacity: Math.min(1, q * 1.4), transform: `translateY(${(1 - q) * 40}px)`, background: C.surface, borderRadius: 34, padding: '20px 44px 28px 30px', display: 'flex', alignItems: 'center', gap: 24, fontFamily: FONT, fontWeight: 760, fontSize: 60, letterSpacing: '-0.035em', color: C.ink, whiteSpace: 'nowrap', boxShadow: '0 30px 56px -30px rgba(21,23,28,0.5)' }}><span style={{ width: 84, height: 84, borderRadius: 26, background: C.lime, display: 'grid', placeItems: 'center' }}><Icon name={it.icon ?? 'check'} size={50} strokeWidth={2.4} progress={q} /></span>{it.text}</div>;
        })}</div>;
        if (o.kind === 'lids') { // opening our eyes as somebody else
          const h = interpolate(frame - cueF(o), [0, 5, 9, 14, 18, 30], [50, 50, 30, 47, 30, 0], clamp);
          return <React.Fragment key={i}>{[0, 1].map((j) => <div key={j} style={{ position: 'absolute', left: '-12%', right: '-12%', height: `${h + (h > 0 ? 9 : 0)}%`, ...(j ? { bottom: 0, borderRadius: '50% 50% 0 0 / 34% 34% 0 0' } : { top: 0, borderRadius: '0 0 50% 50% / 0 0 34% 34%' }), background: '#0E1014', filter: 'blur(6px)', opacity: h > 0.2 ? 1 : 0 }} />)}</React.Fragment>;
        }
        if (o.kind === 'say') { // the one line worth learning by heart
          const q = pop(o, SPRING.soft);
          return <div key={i} style={{ position: 'absolute', left: 0, right: 0, bottom: 88, display: 'flex', justifyContent: 'center', opacity: Math.min(op, q * 1.6), transform: `translateY(${(1 - q) * 60}px)` }}><div style={{ background: C.lime, color: C.ink, borderRadius: 34, padding: '22px 54px 32px', fontFamily: FONT, textAlign: 'center', boxShadow: '0 36px 64px -32px rgba(21,23,28,0.6)' }}>{(o.items ?? []).map((it, j) => { const r = pop(it); return <div key={j} style={{ fontWeight: 780, fontSize: j ? 78 : 62, letterSpacing: '-0.035em', lineHeight: 1.12, opacity: r, transform: `translateY(${(1 - r) * 18}px)`, whiteSpace: 'nowrap' }}>{it.text}</div>; })}</div></div>;
        }
        if (o.kind === 'never') return <React.Fragment key={i}>{(o.items ?? []).map((it, j) => { // an answer that nearly slipped out, struck through
          const q = pop(it, SPRING.pop), st = it.drop ? interpolate(frame - cueF(it.drop), [0, 9], [0, 1], clamp) : 0;
          return <div key={j} style={{ position: 'absolute', left: `${it.x ?? 50}%`, top: `${it.y ?? 14}%`, transform: `translate(-50%, 0) rotate(${[-2, 1.5, -1.5][j % 3]}deg) scale(${0.7 + 0.3 * q})`, opacity: op * Math.min(1, q * 1.5) }}><div style={{ position: 'relative', background: C.surface, border: `3px dashed ${C.borderStrong}`, borderRadius: 40, padding: '18px 50px 30px', fontFamily: FONT, fontWeight: 720, fontSize: 68, letterSpacing: '-0.03em', color: st > 0.5 ? C.muted : C.ink, whiteSpace: 'nowrap', boxShadow: '0 26px 48px -28px rgba(21,23,28,0.5)' }}>{it.text}<div style={{ position: 'absolute', left: 26, top: '52%', width: `calc((100% - 52px) * ${st})`, height: 11, borderRadius: 6, background: '#D4442C', transform: 'rotate(-1.4deg)', transformOrigin: '0 50%', opacity: st > 0 ? 1 : 0 }} /></div></div>;
        })}</React.Fragment>;
        if (o.kind === 'jargon') return <React.Fragment key={i}>{(o.items ?? []).map((it, j) => { // words flying past: heard, not understood; or, later, understood
          const q = pop(it, SPRING.pop), lost = it.swap && frame >= cueF(it.swap), z = lost ? interpolate(frame - cueF(it.swap!), [0, 8], [1.25, 1], clamp) : 1;
          return <div key={j} style={{ position: 'absolute', left: `${it.x}%`, top: `${it.y}%`, opacity: op * Math.min(1, q * 1.5), transform: `translate(-50%, -50%) rotate(${[-5, 4, -3][j % 3]}deg) scale(${(0.5 + 0.5 * q) * z}) translateY(${4 * Math.sin(frame / 11 + j * 2)}px)`, background: lost ? 'rgba(255,255,255,0.92)' : it.no ? C.ink : C.lime, color: lost ? '#C2412B' : it.no ? C.surface : C.ink, borderRadius: 30, padding: '10px 42px 20px', fontFamily: FONT, fontWeight: 800, fontSize: 92, letterSpacing: '-0.04em', boxShadow: '0 30px 50px -30px rgba(21,23,28,0.6)', display: 'flex', alignItems: 'center', gap: 22 }}>{it.icon && !it.no ? <Icon name={it.icon} size={70} strokeWidth={2.6} progress={q} /> : null}{lost ? it.swap!.text : it.text}</div>;
        })}</React.Fragment>;
        if (o.kind === 'slip') { // the note from the shirt pocket: folded, or opening to its handwriting
          const q = pop(o, SPRING.soft), open = o.closed ? 0 : interpolate(frame - cueF(o), [8, 24], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
          return (
            <div key={i} style={{ position: 'absolute', left: `${o.x ?? 50}%`, top: '50%', width: 520, opacity: op * Math.min(1, q * 1.6), transform: `translate(-50%, -50%) translateY(${(1 - q) * 140}px) rotate(${-3 + (1 - q) * 9 + 0.5 * Math.sin(frame / 28)}deg)`, filter: 'drop-shadow(0 34px 40px rgba(21,23,28,0.38))' }}>
              <div style={{ background: 'linear-gradient(180deg, #FBF1CD, #F6E7B4)', height: 196, borderRadius: '6px 6px 0 0', display: 'flex', alignItems: 'flex-end', justifyContent: 'center', paddingBottom: 8, borderBottom: '2px solid rgba(150,120,50,0.25)' }}>
                {o.closed ? <span style={{ fontFamily: FONT, fontWeight: 800, fontSize: 120, lineHeight: 1.2, color: C.ink }}>?</span> : <span style={{ fontFamily: 'Caveat', fontWeight: 700, fontSize: 92, color: '#23406E', clipPath: `inset(-10% ${100 - 108 * interpolate(frame - cueF((o.items ?? [])[0] ?? o), [0, 14], [0, 1], clamp)}% -20% -5%)` }}>{o.items?.[0]?.text}</span>}
              </div>
              <div style={{ height: 196 * open, overflow: 'hidden', background: 'linear-gradient(180deg, #F3E2A8, #FBF1CD 40%)', borderRadius: '0 0 6px 6px', display: 'flex', justifyContent: 'center' }}><span style={{ fontFamily: 'Caveat', fontWeight: 700, fontSize: 92, color: '#23406E', marginTop: 24, clipPath: `inset(-10% ${100 - 108 * interpolate(frame - cueF((o.items ?? [])[1] ?? o), [0, 16], [0, 1], clamp)}% -20% -5%)` }}>{o.items?.[1]?.text}</span></div>
            </div>
          );
        }
        if (o.kind === 'words') return <React.Fragment key={i}>{(o.items ?? []).map((it, j) => { const q = pop(it, SPRING.pop), fall = o.off ? 0 : 0, drop = it.drop ? interpolate(frame - cueF(it.drop), [0, 22], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) }) : fall; return <div key={j} style={{ position: 'absolute', left: `${it.x}%`, top: `${it.y}%`, transform: `translate(-50%, ${drop * 420}px) rotate(${drop * (j % 2 ? 24 : -20)}deg)`, opacity: op * (1 - drop) }}><Pill p={q} size={34} tone={j % 3 === 0 ? 'ink' : 'white'}>{it.text}</Pill></div>; })}</React.Fragment>;
        return null;
      })}
    </div>
  );
};
