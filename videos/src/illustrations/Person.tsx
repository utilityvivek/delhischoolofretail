import React from 'react';
import { P } from './palette';

// A flat, geometric person drawn around their feet at (0, 0), facing the
// viewer, about 440 units tall. Poses are plain data so scenes can blend them.

export type Look = 'forward' | 'down' | 'left' | 'right';
export type Mouth = 'neutral' | 'smile' | 'talk';
export type Arms = 'down' | 'fold' | 'wave' | 'open' | 'bag' | 'bill';

export type PersonPose = {
  look?: Look;
  mouth?: Mouth;
  arms?: Arms;
  walk?: number; // walk-cycle phase in radians; undefined = standing
  talkPhase?: number; // drives the mouth while talking
};

export type PersonStyle = {
  role: 'associate' | 'customer';
  skin: string;
  top: string;
  bottom: string;
  hair: 'bun' | 'long' | 'short' | 'ponytail' | 'curly' | 'side';
  hairColor?: string;
  beard?: boolean;
  glasses?: boolean;
  kurta?: boolean; // long top that falls below the hips
  collar?: boolean; // shirt collar
};

const Limb: React.FC<{ x: number; y: number; angle: number; len: number; w: number; color: string; elbow?: number; hand?: string }> = ({
  x, y, angle, len, w, color, elbow = 0, hand,
}) => {
  // two-segment limb: upper from (x,y) at `angle`, lower bent by `elbow`
  const a1 = (angle * Math.PI) / 180;
  const half = len / 2;
  const ex = x + Math.sin(a1) * half, ey = y + Math.cos(a1) * half;
  const a2 = a1 + (elbow * Math.PI) / 180;
  const hx = ex + Math.sin(a2) * half, hy = ey + Math.cos(a2) * half;
  return (
    <g>
      <path d={`M${x} ${y} L${ex} ${ey} L${hx} ${hy}`} stroke={color} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      {hand ? <circle cx={hx} cy={hy} r={w * 0.55} fill={hand} /> : null}
    </g>
  );
};

export const Person: React.FC<{ style: PersonStyle; pose: PersonPose; x: number; y: number; scale?: number; flip?: boolean }> = ({
  style, pose, x, y, scale = 1, flip = false,
}) => {
  const { look = 'forward', mouth = 'neutral', arms = 'down', walk, talkPhase = 0 } = pose;
  const walking = walk !== undefined;
  const swing = walking ? Math.sin(walk!) : 0;
  const bob = walking ? Math.abs(Math.cos(walk!)) * 6 : 0;

  const hipY = -175, shoulderY = -330, headY = -392;
  const legA = swing * 20;

  // arms
  let lArm = { angle: 8, elbow: -4 }, rArm = { angle: -8, elbow: 4 };
  if (walking) { lArm = { angle: 8 - swing * 16, elbow: -8 }; rArm = { angle: -8 + swing * 16, elbow: 8 }; }
  if (arms === 'fold') { lArm = { angle: 30, elbow: 70 }; rArm = { angle: -30, elbow: -70 }; }
  if (arms === 'open') { lArm = { angle: 30, elbow: 40 }; rArm = { angle: -40, elbow: -30 }; }
  if (arms === 'wave') { rArm = { angle: -150, elbow: -20 + Math.sin(talkPhase * 0.7) * 14 }; }
  if (arms === 'bag') { lArm = { angle: 4, elbow: 0 }; }
  if (arms === 'bill') { rArm = { angle: 30, elbow: 130 }; }

  const headTilt = look === 'down' ? 10 : look === 'left' ? -5 : look === 'right' ? 5 : 0;
  const eyeDX = look === 'left' ? -9 : look === 'right' ? 9 : 0;
  const eyeDY = look === 'down' ? 9 : 0;

  const mouthEl =
    mouth === 'talk' ? (
      <ellipse cx={0} cy={18} rx={11} ry={3 + Math.abs(Math.sin(talkPhase)) * 7} fill={P.ink} />
    ) : mouth === 'smile' ? (
      <path d="M-15 12 Q0 28 15 12" stroke={P.ink} strokeWidth={5} strokeLinecap="round" fill="none" />
    ) : (
      <path d={look === 'down' ? 'M-9 22 L9 22' : 'M-10 18 Q0 21 10 18'} stroke={P.ink} strokeWidth={5} strokeLinecap="round" fill="none" />
    );

  const isAssoc = style.role === 'associate';
  const hc = style.hairColor ?? P.hair;

  return (
    <g transform={`translate(${x} ${y - bob}) scale(${flip ? -scale : scale} ${scale})`}>
      {/* soft floor shadow */}
      <ellipse cx={0} cy={bob + 4} rx={78} ry={12} fill="rgba(21,23,28,0.08)" />
      {/* legs */}
      <Limb x={-22} y={hipY} angle={legA} len={175} w={40} color={style.bottom} elbow={walking ? Math.max(0, -swing) * 18 : 0} />
      <Limb x={22} y={hipY} angle={-legA} len={175} w={40} color={style.bottom} elbow={walking ? Math.max(0, swing) * 18 : 0} />
      {/* shoes */}
      <g>
        <ellipse cx={-22 + Math.sin((legA * Math.PI) / 180) * 175} cy={-4 + (1 - Math.cos((legA * Math.PI) / 180)) * 175} rx={26} ry={11} fill={P.ink} />
        <ellipse cx={22 + Math.sin((-legA * Math.PI) / 180) * 175} cy={-4 + (1 - Math.cos((legA * Math.PI) / 180)) * 175} rx={26} ry={11} fill={P.ink} />
      </g>
      {/* back arm (left) */}
      <Limb x={-56} y={shoulderY + 14} angle={lArm.angle} len={165} w={30} color={style.top} elbow={lArm.elbow} hand={style.skin} />
      {/* handbag on the left arm */}
      {arms === 'bag' ? (
        <g transform={`translate(-60 ${shoulderY + 140})`}>
          <path d="M-18 0 Q0 -40 18 0" stroke={P.bag} strokeWidth={6} fill="none" />
          <rect x={-34} y={-2} width={68} height={56} rx={12} fill={P.bag} />
        </g>
      ) : null}
      {/* torso */}
      <path
        d={style.kurta
          ? `M-62 ${shoulderY} Q0 ${shoulderY - 16} 62 ${shoulderY} L72 ${hipY + 80} Q0 ${hipY + 92} -72 ${hipY + 80} Z`
          : `M-62 ${shoulderY} Q0 ${shoulderY - 16} 62 ${shoulderY} L58 ${hipY + 10} Q0 ${hipY + 22} -58 ${hipY + 10} Z`}
        fill={style.top}
      />
      {style.collar ? (
        <path d={`M-30 ${shoulderY - 8} L0 ${shoulderY + 34} L30 ${shoulderY - 8} M0 ${shoulderY + 34} L0 ${hipY + 10}`} stroke={P.surface} strokeOpacity={0.8} strokeWidth={5} strokeLinejoin="round" fill="none" />
      ) : null}
      {isAssoc ? (
        <g>
          {/* lanyard and name badge: the lime accent */}
          <path d={`M-26 ${shoulderY - 4} L-6 ${shoulderY + 78} M26 ${shoulderY - 4} L6 ${shoulderY + 78}`} stroke={P.lime} strokeWidth={6} strokeLinecap="round" />
          <rect x={-24} y={shoulderY + 76} width={48} height={60} rx={8} fill={P.surface} />
          <rect x={-24} y={shoulderY + 76} width={48} height={14} rx={6} fill={P.lime} />
          <rect x={-14} y={shoulderY + 100} width={28} height={5} rx={2} fill={P.inkSoft} />
          <rect x={-14} y={shoulderY + 112} width={20} height={5} rx={2} fill={P.mutedSoft} />
        </g>
      ) : (
        <path d={`M-20 ${shoulderY - 6} Q0 ${shoulderY + 26} 20 ${shoulderY - 6}`} stroke={P.ink} strokeOpacity={0.15} strokeWidth={5} fill="none" />
      )}
      {/* front arm (right) */}
      <Limb x={56} y={shoulderY + 14} angle={rArm.angle} len={165} w={30} color={style.top} elbow={rArm.elbow} hand={style.skin} />
      {/* a bill held up in the front hand */}
      {arms === 'bill' ? (
        <g transform={`translate(122 ${shoulderY - 6}) rotate(8)`}>
          <rect x={-8} y={-88} width={58} height={92} rx={4} fill={P.surface} stroke={P.borderStrong} strokeWidth={2} />
          {[0, 1, 2, 3, 4].map((i) => <rect key={i} x={0} y={-76 + i * 14} width={i === 3 ? 40 : 30 - (i % 2) * 8} height={5} rx={2} fill={i === 3 ? '#D9534F' : P.mutedSoft} />)}
          <circle cx={4} cy={0} r={16} fill={style.skin} />
        </g>
      ) : null}
      {/* neck + head */}
      <rect x={-13} y={shoulderY - 34} width={26} height={30} rx={8} fill={style.skin} />
      <g transform={`translate(0 ${headY}) rotate(${headTilt})`}>
        {/* hair behind */}
        {style.hair === 'long' ? <path d="M-54 -6 Q-58 70 -40 86 L40 86 Q58 70 54 -6 Z" fill={hc} /> : null}
        {style.hair === 'ponytail' ? <ellipse cx={52} cy={20} rx={16} ry={44} transform="rotate(-18 52 20)" fill={hc} /> : null}
        <circle cx={0} cy={0} r={50} fill={style.skin} />
        {/* hair on top */}
        {style.hair === 'short' ? (
          <path d="M-50 -6 Q-48 -56 0 -56 Q48 -56 50 -6 Q34 -30 0 -30 Q-30 -30 -50 -6 Z" fill={hc} />
        ) : style.hair === 'side' ? (
          <path d="M-50 -2 Q-52 -58 2 -58 Q50 -56 51 -8 Q40 -34 -6 -36 Q-30 -30 -50 -2 Z M-6 -36 Q-20 -44 -22 -56" fill={hc} />
        ) : style.hair === 'curly' ? (
          <g fill={hc}>
            {[[-44, -16], [-36, -40], [-14, -54], [12, -56], [34, -44], [46, -20], [-50, 8], [50, 6]].map(([cx, cy], i) => (
              <circle key={i} cx={cx} cy={cy} r={20} />
            ))}
          </g>
        ) : (
          <path d="M-52 2 Q-52 -58 0 -58 Q52 -58 52 2 Q40 -26 6 -34 Q-24 -24 -52 2 Z" fill={hc} />
        )}
        {style.hair === 'bun' ? <circle cx={0} cy={-66} r={22} fill={hc} /> : null}
        {style.beard ? <path d="M-44 4 Q-44 52 0 54 Q44 52 44 4 Q34 30 0 32 Q-34 30 -44 4 Z" fill={hc} /> : null}
        {/* eyes */}
        <ellipse cx={-17 + eyeDX} cy={-4 + eyeDY} rx={5.5} ry={look === 'down' ? 3 : 6.5} fill={P.ink} />
        <ellipse cx={17 + eyeDX} cy={-4 + eyeDY} rx={5.5} ry={look === 'down' ? 3 : 6.5} fill={P.ink} />
        {style.glasses ? (
          <g stroke={P.ink} strokeWidth={4} fill="none">
            <circle cx={-17} cy={-4} r={14} />
            <circle cx={17} cy={-4} r={14} />
            <path d="M-3 -6 L3 -6" />
          </g>
        ) : null}
        <g transform={`translate(${eyeDX * 0.6} ${eyeDY * 0.6})`}>{mouthEl}</g>
      </g>
    </g>
  );
};

