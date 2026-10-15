import React from 'react';
import { P } from './palette';

// A flat, geometric person drawn around their feet at (0, 0), facing the
// viewer, about 440 units tall. Poses are plain data so scenes can blend them.

export type Look = 'forward' | 'down' | 'left' | 'right';
export type Mouth = 'neutral' | 'smile' | 'talk';
export type Arms = 'down' | 'fold' | 'wave' | 'open' | 'bag';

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
  hair: 'bun' | 'long' | 'short';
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
        d={`M-62 ${shoulderY} Q0 ${shoulderY - 16} 62 ${shoulderY} L58 ${hipY + 10} Q0 ${hipY + 22} -58 ${hipY + 10} Z`}
        fill={style.top}
      />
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
      {/* neck + head */}
      <rect x={-13} y={shoulderY - 34} width={26} height={30} rx={8} fill={style.skin} />
      <g transform={`translate(0 ${headY}) rotate(${headTilt})`}>
        {/* hair behind */}
        {style.hair === 'long' ? <path d="M-54 -6 Q-58 70 -40 86 L40 86 Q58 70 54 -6 Z" fill={P.hair} /> : null}
        <circle cx={0} cy={0} r={50} fill={style.skin} />
        {/* hair on top */}
        {style.hair === 'short' ? (
          <path d="M-50 -6 Q-48 -56 0 -56 Q48 -56 50 -6 Q34 -30 0 -30 Q-30 -30 -50 -6 Z" fill={P.hair} />
        ) : (
          <path d="M-52 2 Q-52 -58 0 -58 Q52 -58 52 2 Q40 -26 6 -34 Q-24 -24 -52 2 Z" fill={P.hair} />
        )}
        {style.hair === 'bun' ? <circle cx={0} cy={-66} r={22} fill={P.hair} /> : null}
        {/* eyes */}
        <ellipse cx={-17 + eyeDX} cy={-4 + eyeDY} rx={5.5} ry={look === 'down' ? 3 : 6.5} fill={P.ink} />
        <ellipse cx={17 + eyeDX} cy={-4 + eyeDY} rx={5.5} ry={look === 'down' ? 3 : 6.5} fill={P.ink} />
        <g transform={`translate(${eyeDX * 0.6} ${eyeDY * 0.6})`}>{mouthEl}</g>
      </g>
    </g>
  );
};

export const ASSOCIATE: PersonStyle = { role: 'associate', skin: P.skin[0], top: P.ink, bottom: P.inkSoft, hair: 'bun' };
export const CUSTOMER: PersonStyle = { role: 'customer', skin: P.skin[2], top: P.customerTop, bottom: P.customerBottom, hair: 'long' };
