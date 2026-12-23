import React from 'react';
import { staticFile } from 'remotion';
import { P } from './palette';
import { AirFryerShape } from '../components/AirFryer';

// Store fixtures for organised-retail scenes. All drawn on the floor line
// (y = floor) in world units; no brand names or logos.

export const FLOOR = 820;

export const Room: React.FC<{ width: number; wall?: string; floor?: string }> = ({ width, wall = P.wall, floor = P.floor }) => (
  <g>
    <rect x={-400} y={-200} width={width + 800} height={FLOOR + 200} fill={wall} />
    {/* skirting and floor */}
    <rect x={-400} y={FLOOR - 14} width={width + 800} height={14} fill={P.floorLine} />
    <rect x={-400} y={FLOOR} width={width + 800} height={400} fill={floor} />
    {Array.from({ length: Math.ceil((width + 800) / 160) }, (_, i) => (
      <line key={i} x1={-400 + i * 160} y1={FLOOR} x2={-400 + i * 160 - 60} y2={FLOOR + 400} stroke={P.floorLine} strokeWidth={2} />
    ))}
  </g>
);

// Garment rack with hangers and a hanging shelf price tag (the brand motif).
export const Rack: React.FC<{ x: number; width?: number; tagText?: string }> = ({ x, width = 420, tagText }) => {
  const top = FLOOR - 520;
  const colors = [P.denim[1], P.garment[0], P.garment[4], P.denim[0], P.garment[1], P.garment[3], P.denim[3], P.garment[0]];
  const n = Math.floor((width - 60) / 44);
  return (
    <g>
      <line x1={x} y1={top} x2={x} y2={FLOOR - 6} stroke={P.steel} strokeWidth={10} strokeLinecap="round" />
      <line x1={x + width} y1={top} x2={x + width} y2={FLOOR - 6} stroke={P.steel} strokeWidth={10} strokeLinecap="round" />
      <line x1={x - 20} y1={top} x2={x + width + 20} y2={top} stroke={P.steel} strokeWidth={10} strokeLinecap="round" />
      <line x1={x - 40} y1={FLOOR - 6} x2={x + 40} y2={FLOOR - 6} stroke={P.steel} strokeWidth={10} strokeLinecap="round" />
      <line x1={x + width - 40} y1={FLOOR - 6} x2={x + width + 40} y2={FLOOR - 6} stroke={P.steel} strokeWidth={10} strokeLinecap="round" />
      {Array.from({ length: n }, (_, i) => {
        const cx = x + 40 + i * 44;
        const c = colors[i % colors.length];
        return (
          <g key={i}>
            <path d={`M${cx} ${top - 6} q0 18 0 22`} stroke={P.steel} strokeWidth={4} fill="none" />
            <path d={`M${cx - 30} ${top + 34} L${cx} ${top + 18} L${cx + 30} ${top + 34} L${cx + 26} ${top + 250} L${cx - 26} ${top + 250} Z`} fill={c} stroke="rgba(21,23,28,0.12)" strokeWidth={2} />
          </g>
        );
      })}
      {/* shelf price tag hanging from the rail */}
      <g transform={`translate(${x + width - 70} ${top + 6})`}>
        <line x1={0} y1={0} x2={0} y2={26} stroke={P.mutedSoft} strokeWidth={3} />
        <rect x={-46} y={26} width={92} height={66} rx={10} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
        <rect x={-46} y={26} width={92} height={18} rx={8} fill={P.lime} />
        <circle cx={-32} cy={35} r={4.5} fill={P.paper} />
        {tagText ? (
          <text x={0} y={78} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={750} fontSize={22} fill={P.ink}>{tagText}</text>
        ) : (
          <g>
            <rect x={-30} y={56} width={60} height={8} rx={3} fill={P.inkSoft} />
            <rect x={-30} y={72} width={38} height={8} rx={3} fill={P.mutedSoft} />
          </g>
        )}
      </g>
    </g>
  );
};

// Display/folding table with stacks of folded denim. `taken` lifts the top
// piece into the associate's hands (0..1).
export const FoldTable: React.FC<{ x: number; width?: number; folding?: number }> = ({ x, width = 360, folding = 0 }) => {
  const top = FLOOR - 230;
  const stacks = [0, 1, 2];
  return (
    <g>
      <rect x={x} y={top} width={width} height={22} rx={6} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x + 18} y={top + 22} width={14} height={208} fill={P.inkSoft} />
      <rect x={x + width - 32} y={top + 22} width={14} height={208} fill={P.inkSoft} />
      {stacks.map((s) => (
        <g key={s}>
          {Array.from({ length: 4 - (s % 2) }, (_, k) => (
            <rect key={k} x={x + 30 + s * 110} y={top - 22 - k * 22} width={90} height={22} rx={5} fill={P.denim[(s + k) % 4]} stroke="rgba(21,23,28,0.15)" strokeWidth={2} />
          ))}
        </g>
      ))}
      {/* the piece being folded, rocking a little */}
      {folding > 0 ? (
        <rect x={x + width / 2 - 55} y={top - 34 - Math.abs(Math.sin(folding)) * 22} width={110} height={24} rx={6} fill={P.denim[1]}
          transform={`rotate(${Math.sin(folding) * 8} ${x + width / 2} ${top - 20})`} />
      ) : null}
    </g>
  );
};

// Glass entrance on the store's front wall.
export const Entrance: React.FC<{ x: number; width?: number }> = ({ x, width = 260 }) => {
  const top = FLOOR - 600;
  return (
    <g>
      <rect x={x} y={top} width={width} height={600 - 14} fill={P.glass} />
      <line x1={x + 40} y1={top + 40} x2={x + 120} y2={top + 200} stroke={P.glassLine} strokeWidth={10} strokeLinecap="round" />
      <line x1={x + 70} y1={top + 40} x2={x + 130} y2={top + 160} stroke={P.glassLine} strokeWidth={5} strokeLinecap="round" />
      <rect x={x} y={top} width={width} height={600 - 14} fill="none" stroke={P.inkSoft} strokeWidth={10} />
      <line x1={x + width / 2} y1={top} x2={x + width / 2} y2={FLOOR - 14} stroke={P.inkSoft} strokeWidth={6} />
      {/* security gates either side of the door */}
      <rect x={x + 18} y={FLOOR - 190} width={14} height={180} rx={7} fill={P.mutedSoft} />
      <rect x={x + width - 32} y={FLOOR - 190} width={14} height={180} rx={7} fill={P.mutedSoft} />
    </g>
  );
};

// A mall storefront: fascia band (no brand name), glass windows with
// garments inside, open door in the middle.
export const Storefront: React.FC<{ x: number; width?: number; label?: string; highlight?: boolean }> = ({ x, width = 640, label, highlight }) => {
  const top = FLOOR - 640;
  return (
    <g>
      <rect x={x} y={top} width={width} height={90} rx={8} fill={P.ink} />
      <rect x={x + 30} y={top + 34} width={22} height={22} rx={6} fill={highlight ? P.lime : P.mutedSoft} />
      {label ? (
        <text x={x + 70} y={top + 56} fontFamily="Bricolage Grotesque" fontWeight={650} fontSize={30} fill={P.surface}>{label}</text>
      ) : null}
      <rect x={x} y={top + 90} width={width} height={550 - 14} fill={P.glass} />
      {[0.12, 0.26, 0.74, 0.88].map((f, i) => (
        <path key={i} d={`M${x + width * f - 32} ${top + 210} L${x + width * f} ${top + 190} L${x + width * f + 32} ${top + 210} L${x + width * f + 28} ${top + 420} L${x + width * f - 28} ${top + 420} Z`}
          fill={[P.denim[1], P.garment[0], P.garment[4], P.denim[3]][i]} opacity={0.9} />
      ))}
      <line x1={x + 50} y1={top + 120} x2={x + 140} y2={top + 300} stroke={P.glassLine} strokeWidth={10} strokeLinecap="round" />
      {/* door */}
      <rect x={x + width / 2 - 90} y={top + 160} width={180} height={480 - 14} fill={P.wall} opacity={0.7} />
      <rect x={x} y={top + 90} width={width} height={550 - 14} fill="none" stroke={P.inkSoft} strokeWidth={8} />
      <rect x={x + width / 2 - 90} y={top + 160} width={180} height={480 - 14} fill="none" stroke={P.inkSoft} strokeWidth={6} />
    </g>
  );
};

// Speech bubble anchored to a point (the speaker's head).
export const Bubble: React.FC<{ x: number; y: number; text: string; dark?: boolean; p: number; maxW?: number; side?: 'left' | 'right'; minY?: number; minX?: number; maxX?: number }> = ({
  x, y, text, dark = true, p, maxW = 560, side = 'right', minY = -Infinity, minX = -Infinity, maxX = Infinity,
}) => {
  // naive wrap: ~22 px per char at 40px font
  const words = text.split(' ');
  const lines: string[] = [];
  let cur = '';
  for (const w of words) {
    if ((cur + ' ' + w).trim().length * 21 > maxW && cur) { lines.push(cur); cur = w; } else cur = (cur + ' ' + w).trim();
  }
  if (cur) lines.push(cur);
  const w = Math.min(maxW, Math.max(...lines.map((l) => l.length)) * 21) + 56;
  const h = lines.length * 50 + 40;
  // keep it inside the visible frame horizontally too
  // keep the bubble inside the visible frame (minY = top of the view); if there
  // is no room above the speaker, sit beside their head instead
  const naturalBy = y - h - 30;
  const by = Math.max(minY, naturalBy);
  const beside = by > naturalBy + 1;
  let bx = side === 'right' ? x + 30 : x - 30 - w;
  if (beside) bx = side === 'right' ? Math.max(bx, x + 80) : Math.min(bx, x - 80 - w);
  bx = Math.max(minX, Math.min(maxX - w, bx));
  // pointer: down to the head when above it, sideways when beside it
  const headY = y + 70;
  const pointer = beside
    ? (bx > x
        ? `M${bx + 2} ${Math.min(by + h - 24, headY - 22)} L${x + 58} ${headY} L${bx + 2} ${Math.min(by + h - 4, headY + 18)} Z`
        : `M${bx + w - 2} ${Math.min(by + h - 24, headY - 22)} L${x - 58} ${headY} L${bx + w - 2} ${Math.min(by + h - 4, headY + 18)} Z`)
    : `M${Math.max(bx + 24, Math.min(bx + w - 84, x - 30))} ${by + h - 2} L${x} ${y - 6} L${Math.max(bx + 84, Math.min(bx + w - 24, x + 30))} ${by + h - 2} Z`;
  const s = 0.6 + 0.4 * p;
  return (
    <g opacity={Math.min(1, p * 1.6)} transform={`translate(${x} ${y}) scale(${s}) translate(${-x} ${-y})`}>
      <rect x={bx} y={by} width={w} height={h} rx={28} fill={dark ? P.ink : P.surface} stroke={dark ? 'none' : P.borderStrong} strokeWidth={3} />
      <path d={pointer}
        fill={dark ? P.ink : P.surface} />
      {lines.map((l, i) => (
        <text key={i} x={bx + 28} y={by + 62 + i * 50} fontFamily="Bricolage Grotesque" fontWeight={620} fontSize={38} fill={dark ? P.surface : P.ink}>{l}</text>
      ))}
    </g>
  );
};

// ---------- footwear store

const SHOE_COLORS = [P.ink, '#8C6A4F', P.surface, P.denim[0], '#C9785B', '#B9BBC2', P.garment[0], '#5A5C66'];

// Wall shelves lined with single shoes, plus one price tag.
export const ShoeWall: React.FC<{ x: number; width?: number }> = ({ x, width = 600 }) => {
  const rows = 4, top = FLOOR - 600;
  const per = Math.floor(width / 110);
  return (
    <g>
      <rect x={x - 20} y={top - 30} width={width + 40} height={590} rx={10} fill="#E9E1D3" />
      {Array.from({ length: rows }, (_, r) => {
        const y = top + 40 + r * 130;
        return (
          <g key={r}>
            <rect x={x} y={y + 50} width={width} height={10} rx={3} fill={P.surface} stroke={P.borderStrong} strokeWidth={2} />
            {Array.from({ length: per }, (_, i) => {
              const sx = x + 25 + i * 110, c = SHOE_COLORS[(r * 3 + i) % SHOE_COLORS.length];
              return (
                <g key={i}>
                  <path d={`M${sx} ${y + 50} L${sx} ${y + 22} Q${sx + 4} ${y + 10} ${sx + 22} ${y + 14} L${sx + 40} ${y + 26} Q${sx + 72} ${y + 30} ${sx + 76} ${y + 44} L${sx + 76} ${y + 50} Z`} fill={c} stroke="rgba(21,23,28,0.18)" strokeWidth={2} />
                  <rect x={sx} y={y + 45} width={76} height={6} rx={3} fill="rgba(21,23,28,0.25)" />
                </g>
              );
            })}
          </g>
        );
      })}
      <g transform={`translate(${x + width - 60} ${top + 110})`}>
        <rect x={-40} y={0} width={80} height={56} rx={9} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
        <rect x={-40} y={0} width={80} height={16} rx={7} fill={P.lime} />
        <rect x={-26} y={28} width={52} height={7} rx={3} fill={P.inkSoft} />
        <rect x={-26} y={40} width={32} height={7} rx={3} fill={P.mutedSoft} />
      </g>
    </g>
  );
};

// Try-on bench with a floor mirror.
export const TrialBench: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <rect x={x} y={FLOOR - 120} width={300} height={34} rx={12} fill="#8C6A4F" />
    <rect x={x + 24} y={FLOOR - 90} width={16} height={84} fill={P.inkSoft} />
    <rect x={x + 260} y={FLOOR - 90} width={16} height={84} fill={P.inkSoft} />
    <g transform={`translate(${x + 330} 0)`}>
      <rect x={0} y={FLOOR - 230} width={90} height={224} rx={12} fill={P.glass} stroke={P.inkSoft} strokeWidth={6} />
      <line x1={18} y1={FLOOR - 200} x2={50} y2={FLOOR - 140} stroke={P.glassLine} strokeWidth={8} strokeLinecap="round" />
    </g>
  </g>
);

// ---------- supermarket

const PACK = ['#C9785B', '#D9A441', '#8FA89A', P.denim[1], '#E2D6C3', P.surface, '#B9BBC2', '#6E80A0'];

// Gondola shelving filled with boxes, jars and bottles.
export const Gondola: React.FC<{ x: number; width?: number; seed?: number }> = ({ x, width = 520, seed = 0 }) => {
  const top = FLOOR - 470, shelves = 4;
  return (
    <g>
      <rect x={x} y={top} width={width} height={470 - 10} rx={8} fill="#DFE3E1" />
      <rect x={x} y={top} width={width} height={34} rx={8} fill={P.ink} />
      <rect x={x + 18} y={top + 12} width={16} height={10} rx={3} fill={P.lime} />
      {Array.from({ length: shelves }, (_, r) => {
        const y = top + 120 + r * 100;
        let cx = x + 16, k = 0;
        const items: React.ReactNode[] = [];
        while (cx < x + width - 40) {
          const t = (r * 7 + k * 3 + seed) % 3, c = PACK[(r * 5 + k + seed) % PACK.length];
          const w = t === 0 ? 48 : t === 1 ? 34 : 40, h = t === 0 ? 70 : t === 1 ? 78 : 52;
          items.push(t === 1
            ? <g key={k}><rect x={cx + 9} y={y - h} width={16} height={14} rx={4} fill={P.inkSoft} /><rect x={cx} y={y - h + 12} width={w} height={h - 12} rx={10} fill={c} stroke="rgba(21,23,28,0.15)" strokeWidth={2} /></g>
            : <rect key={k} x={cx} y={y - h} width={w} height={h} rx={t === 2 ? 14 : 4} fill={c} stroke="rgba(21,23,28,0.15)" strokeWidth={2} />);
          cx += w + 8; k++;
        }
        return (
          <g key={r}>
            {items}
            <rect x={x} y={y} width={width} height={12} rx={3} fill={P.surface} stroke={P.borderStrong} strokeWidth={2} />
          </g>
        );
      })}
    </g>
  );
};

export const Trolley: React.FC<{ x: number }> = ({ x }) => (
  <g stroke={P.steel} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" fill="none">
    <path d={`M${x} ${FLOOR - 230} L${x + 30} ${FLOOR - 230} L${x + 60} ${FLOOR - 70} L${x + 240} ${FLOOR - 70} L${x + 270} ${FLOOR - 200} L${x + 40} ${FLOOR - 200}`} />
    <path d={`M${x + 50} ${FLOOR - 150} L${x + 255} ${FLOOR - 150} M${x + 110} ${FLOOR - 200} L${x + 100} ${FLOOR - 70} M${x + 180} ${FLOOR - 200} L${x + 175} ${FLOOR - 70}`} strokeWidth={5} />
    <circle cx={x + 80} cy={FLOOR - 26} r={18} fill={P.inkSoft} stroke="none" />
    <circle cx={x + 225} cy={FLOOR - 26} r={18} fill={P.inkSoft} stroke="none" />
  </g>
);

// ---------- electronics store

export const TvWall: React.FC<{ x: number; width?: number }> = ({ x, width = 620 }) => {
  const top = FLOOR - 640;
  const tv = (tx: number, ty: number, w: number, h: number, i: number) => (
    <g key={i}>
      <rect x={tx} y={ty} width={w} height={h} rx={10} fill={P.ink} />
      <rect x={tx + 10} y={ty + 10} width={w - 20} height={h - 20} rx={4} fill={['#2F3A4A', '#3A4862', '#2B3340'][i % 3]} />
      <path d={`M${tx + 30} ${ty + h - 30} L${tx + w * 0.4} ${ty + h * 0.45} L${tx + w * 0.6} ${ty + h * 0.62} L${tx + w - 30} ${ty + 30}`} stroke={i === 0 ? P.lime : '#6E80A0'} strokeWidth={6} fill="none" strokeLinecap="round" />
    </g>
  );
  return (
    <g>
      <rect x={x - 20} y={top - 20} width={width + 40} height={420} rx={14} fill="#E4E7EC" />
      {tv(x, top, width * 0.58, 230, 0)}
      {tv(x + width * 0.62, top, width * 0.38, 110, 1)}
      {tv(x + width * 0.62, top + 120, width * 0.38, 110, 2)}
      {tv(x + 20, top + 250, width * 0.45, 130, 1)}
      {tv(x + width * 0.52, top + 250, width * 0.45, 130, 2)}
    </g>
  );
};

// Demo table with phones and a laptop on stands.
export const DemoTable: React.FC<{ x: number; width?: number }> = ({ x, width = 400 }) => {
  const top = FLOOR - 240;
  return (
    <g>
      <rect x={x} y={top} width={width} height={240 - 6} rx={14} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x} y={top} width={width} height={18} rx={8} fill="#E4E7EC" />
      {[0, 1, 2].map((i) => (
        <g key={i} transform={`translate(${x + 40 + i * 70} ${top - 80})`}>
          <rect x={0} y={0} width={44} height={80} rx={8} fill={P.ink} />
          <rect x={4} y={6} width={36} height={64} rx={4} fill={['#3A4862', '#4B5D7C', '#2F3A4A'][i]} />
        </g>
      ))}
      <g transform={`translate(${x + width - 150} ${top - 70})`}>
        <rect x={0} y={0} width={120} height={70} rx={6} fill={P.ink} />
        <rect x={6} y={6} width={108} height={58} rx={3} fill="#3A4862" />
        <rect x={-14} y={68} width={148} height={10} rx={4} fill={P.steel} />
      </g>
      <g transform={`translate(${x + 70} ${top + 60})`}>
        <rect x={-40} y={0} width={80} height={56} rx={9} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
        <rect x={-40} y={0} width={80} height={16} rx={7} fill={P.lime} />
        <rect x={-26} y={28} width={52} height={7} rx={3} fill={P.inkSoft} />
      </g>
    </g>
  );
};

// ---------- trial rooms

// A row of curtained trial rooms with numbered plates. `open` = index of the
// cubicle whose curtain is drawn back (-1 = all closed).
export const TrialRooms: React.FC<{ x: number; count?: number; open?: number }> = ({ x, count = 3, open = -1 }) => {
  const w = 240, top = FLOOR - 560, h = 560;
  return (
    <g>
      <rect x={x - 12} y={top - 60} width={count * w + 24} height={60} rx={10} fill={P.ink} />
      <rect x={x + 18} y={top - 38} width={26} height={16} rx={4} fill={P.lime} />
      <text x={x + 60} y={top - 21} fontFamily="Bricolage Grotesque" fontWeight={700} fontSize={30} fill={P.surface}>TRIAL ROOM</text>
      {Array.from({ length: count }, (_, i) => {
        const cx = x + i * w;
        const isOpen = i === open;
        const curtainW = isOpen ? 60 : w - 28;
        return (
          <g key={i}>
            <rect x={cx} y={top} width={w} height={h - 6} fill="#E7E2D9" />
            <rect x={cx} y={top} width={10} height={h - 6} fill="#D6D0C4" />
            <rect x={cx + w - 10} y={top} width={10} height={h - 6} fill="#D6D0C4" />
            {isOpen ? <rect x={cx + 70} y={top + 40} width={110} height={300} rx={14} fill={P.glass} stroke={P.inkSoft} strokeWidth={5} /> : null}
            <line x1={cx + 10} y1={top + 26} x2={cx + w - 10} y2={top + 26} stroke={P.steel} strokeWidth={8} strokeLinecap="round" />
            <rect x={cx + 14} y={top + 30} width={curtainW} height={h - 70} rx={6} fill={P.denim[2]} />
            {Array.from({ length: Math.floor(curtainW / 30) }, (_, k) => (
              <line key={k} x1={cx + 34 + k * 30} y1={top + 40} x2={cx + 34 + k * 30} y2={top + h - 50} stroke="rgba(255,255,255,0.08)" strokeWidth={6} />
            ))}
            <rect x={cx + w / 2 - 22} y={top + 44} width={44} height={44} rx={10} fill={P.surface} opacity={isOpen ? 0 : 1} />
            <text x={cx + w / 2} y={top + 76} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={750} fontSize={28} fill={P.ink} opacity={isOpen ? 0 : 1}>{i + 1}</text>
          </g>
        );
      })}
    </g>
  );
};

// ---------- luggage store

const CASE_COLORS = ['#4B5D7C', P.ink, '#C9785B', '#8FA89A', '#B9BBC2', '#D9A441', '#6E80A0', '#5A5C66'];

// One upright hard-shell suitcase standing on `y` (its base line).
const Suitcase: React.FC<{ x: number; y: number; w: number; h: number; color: string; handle?: number }> = ({ x, y, w, h, color, handle = 0 }) => (
  <g>
    {handle > 0 ? (
      <g stroke={P.steel} strokeWidth={6} strokeLinecap="round" fill="none">
        <path d={`M${x + w * 0.35} ${y - h} L${x + w * 0.35} ${y - h - handle} L${x + w * 0.65} ${y - h - handle} L${x + w * 0.65} ${y - h}`} />
      </g>
    ) : (
      <rect x={x + w * 0.36} y={y - h - 12} width={w * 0.28} height={16} rx={7} fill={P.inkSoft} />
    )}
    <rect x={x} y={y - h} width={w} height={h - 10} rx={16} fill={color} stroke="rgba(21,23,28,0.18)" strokeWidth={2} />
    {[0.28, 0.5, 0.72].map((f) => (
      <line key={f} x1={x + w * f} y1={y - h + 16} x2={x + w * f} y2={y - 26} stroke="rgba(255,255,255,0.16)" strokeWidth={5} strokeLinecap="round" />
    ))}
    <rect x={x + 4} y={y - h / 2 - 4} width={w - 8} height={7} rx={3} fill="rgba(21,23,28,0.14)" />
    <circle cx={x + 16} cy={y - 6} r={7} fill={P.inkSoft} />
    <circle cx={x + w - 16} cy={y - 6} r={7} fill={P.inkSoft} />
  </g>
);

// Wall unit: three tiers of suitcases in mixed sizes, one price tag.
export const LuggageWall: React.FC<{ x: number; width?: number }> = ({ x, width = 640 }) => {
  const top = FLOOR - 620;
  const tiers = [top + 200, top + 410, FLOOR - 6];
  return (
    <g>
      <rect x={x - 20} y={top - 20} width={width + 40} height={620 + 14} rx={12} fill="#E7E3DC" />
      <rect x={x - 20} y={top - 20} width={width + 40} height={30} rx={10} fill={P.ink} />
      <rect x={x + 10} y={top - 10} width={22} height={11} rx={3} fill={P.lime} />
      {tiers.map((ty, r) => {
        const sizes = r === 2 ? [[130, 190], [118, 170], [130, 190], [118, 170]] : [[96, 150], [86, 136], [96, 150], [86, 136], [96, 150]];
        let cx = x + 18;
        return (
          <g key={r}>
            {sizes.map(([w, h], i) => {
              const el = cx + w <= x + width - 10 ? <Suitcase key={i} x={cx} y={ty - 2} w={w} h={h} color={CASE_COLORS[(r * 3 + i) % CASE_COLORS.length]} /> : null;
              cx += w + 22;
              return el;
            })}
            {r < 2 ? <rect x={x} y={ty} width={width} height={12} rx={3} fill={P.surface} stroke={P.borderStrong} strokeWidth={2} /> : null}
          </g>
        );
      })}
      <g transform={`translate(${x + width - 70} ${top + 40})`}>
        <rect x={-40} y={0} width={80} height={56} rx={9} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
        <rect x={-40} y={0} width={80} height={16} rx={7} fill={P.lime} />
        <rect x={-26} y={28} width={52} height={7} rx={3} fill={P.inkSoft} />
        <rect x={-26} y={40} width={32} height={7} rx={3} fill={P.mutedSoft} />
      </g>
    </g>
  );
};

// Low display plinth with a featured suitcase (handle up) and its price tag.
export const LuggagePlinth: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <rect x={x} y={FLOOR - 110} width={300} height={104} rx={12} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
    <rect x={x} y={FLOOR - 110} width={300} height={14} rx={7} fill="#E7E3DC" />
    <Suitcase x={x + 80} y={FLOOR - 110} w={150} h={220} color="#4B5D7C" handle={90} />
    <g transform={`translate(${x + 20} ${FLOOR - 200})`}>
      <line x1={0} y1={-40} x2={0} y2={0} stroke={P.steel} strokeWidth={4} />
      <rect x={-34} y={0} width={68} height={48} rx={8} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={-34} y={0} width={68} height={14} rx={6} fill={P.lime} />
      <rect x={-22} y={24} width={44} height={6} rx={3} fill={P.inkSoft} />
      <rect x={-22} y={34} width={28} height={6} rx={3} fill={P.mutedSoft} />
    </g>
  </g>
);

// ---------- kitchen appliances

const APP_COLORS = [P.ink, '#B9BBC2', '#8FA89A', '#C9785B', P.surface, '#4B5D7C', '#5A5C66', '#D9A441'];

const Kettle: React.FC<{ x: number; y: number; c: string }> = ({ x, y, c }) => (
  <g>
    <path d={`M${x + 8} ${y} L${x + 14} ${y - 70} L${x + 62} ${y - 70} L${x + 68} ${y} Z`} fill={c} stroke="rgba(21,23,28,0.18)" strokeWidth={2} />
    <path d={`M${x + 68} ${y - 58} q 22 4 18 30 q -4 18 -16 20`} stroke={c} strokeWidth={9} fill="none" strokeLinecap="round" />
    <path d={`M${x + 12} ${y - 56} L${x - 6} ${y - 70}`} stroke={c} strokeWidth={9} strokeLinecap="round" />
    <rect x={x + 4} y={y - 8} width={68} height={10} rx={4} fill={P.inkSoft} />
  </g>
);

const Mixer: React.FC<{ x: number; y: number; c: string }> = ({ x, y, c }) => (
  <g>
    <rect x={x} y={y - 46} width={74} height={46} rx={10} fill={c} stroke="rgba(21,23,28,0.18)" strokeWidth={2} />
    <circle cx={x + 37} cy={y - 22} r={8} fill="rgba(255,255,255,0.6)" />
    <path d={`M${x + 12} ${y - 46} L${x + 8} ${y - 112} L${x + 66} ${y - 112} L${x + 62} ${y - 46} Z`} fill="rgba(227,232,234,0.9)" stroke={P.steel} strokeWidth={3} />
    <rect x={x + 6} y={y - 122} width={62} height={12} rx={4} fill={P.inkSoft} />
  </g>
);

const Box: React.FC<{ x: number; y: number; w: number; h: number; c: string }> = ({ x, y, w, h, c }) => (
  <g>
    <rect x={x} y={y - h} width={w} height={h} rx={5} fill={P.surface} stroke={P.borderStrong} strokeWidth={2} />
    <rect x={x + 10} y={y - h + 12} width={w - 20} height={h * 0.5} rx={6} fill={c} opacity={0.85} />
    <rect x={x + 10} y={y - 22} width={w * 0.5} height={8} rx={3} fill={P.inkSoft} />
  </g>
);

// Wall shelving of kitchen appliances: air fryers, kettles, mixers and boxed stock.
export const ApplianceWall: React.FC<{ x: number; width?: number }> = ({ x, width = 640 }) => {
  const top = FLOOR - 600;
  const shelves = [top + 170, top + 350, top + 530];
  return (
    <g>
      <rect x={x - 20} y={top - 20} width={width + 40} height={600 - 54} rx={12} fill="#E5E8E4" />
      <rect x={x - 20} y={top - 20} width={width + 40} height={30} rx={10} fill={P.ink} />
      <rect x={x + 10} y={top - 10} width={22} height={11} rx={3} fill={P.lime} />
      {shelves.map((sy, r) => {
        const items: React.ReactNode[] = [];
        let cx = x + 22, k = 0;
        while (cx < x + width - 110) {
          const t = (r + k) % 4, c = APP_COLORS[(r * 3 + k) % APP_COLORS.length];
          if (t === 0) { items.push(<AirFryerShape key={k} x={cx} y={sy - 120} scale={1.05} color={c} big={k % 2 === 0} />); cx += 120; }
          else if (t === 1) { items.push(<Kettle key={k} x={cx + 10} y={sy - 2} c={c} />); cx += 110; }
          else if (t === 2) { items.push(<Mixer key={k} x={cx} y={sy - 2} c={c} />); cx += 100; }
          else { items.push(<Box key={k} x={cx} y={sy - 2} w={96} h={120} c={c} />); cx += 112; }
          k++;
        }
        return (
          <g key={r}>
            {items}
            <rect x={x} y={sy} width={width} height={12} rx={3} fill={P.surface} stroke={P.borderStrong} strokeWidth={2} />
          </g>
        );
      })}
    </g>
  );
};

// Demo counter with two air fryers side by side, each with its own tag.
export const CompareCounter: React.FC<{ x: number; width?: number }> = ({ x, width = 420 }) => {
  const top = FLOOR - 230;
  return (
    <g>
      <rect x={x} y={top} width={width} height={224} rx={14} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x} y={top} width={width} height={18} rx={8} fill="#E5E8E4" />
      <AirFryerShape x={x + 50} y={top - 112} scale={1} color={P.ink} />
      <AirFryerShape x={x + width - 170} y={top - 140} scale={1.25} color="#B9BBC2" big />
      {[x + 92, x + width - 108].map((tx, i) => (
        <g key={i} transform={`translate(${tx} ${top + 50})`}>
          <rect x={-34} y={0} width={68} height={48} rx={8} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
          <rect x={-34} y={0} width={68} height={14} rx={6} fill={P.lime} />
          <rect x={-22} y={24} width={44} height={6} rx={3} fill={P.inkSoft} />
          <rect x={-22} y={34} width={28} height={6} rx={3} fill={P.mutedSoft} />
        </g>
      ))}
    </g>
  );
};

// ---------- optical store

const FRAME_COLORS = [P.ink, '#8C6A4F', '#4B5D7C', '#B9BBC2', '#C9785B', '#5A5C66', '#8FA89A', '#D9A441'];

// One pair of spectacle frames, centred on (x, y).
const Specs: React.FC<{ x: number; y: number; c: string; s?: number; round?: boolean }> = ({ x, y, c, s = 1, round = false }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} fill="rgba(227,232,234,0.55)" stroke={c} strokeWidth={6}>
    <rect x={-40} y={-14} width={34} height={28} rx={round ? 14 : 7} />
    <rect x={6} y={-14} width={34} height={28} rx={round ? 14 : 7} />
    <path d="M-6 -6 q 6 -6 12 0" fill="none" />
    <path d="M-40 -8 L-48 -12 M40 -8 L48 -12" fill="none" />
  </g>
);

// Wall panel of frames on slim acrylic rails, with a brand strip on top.
export const FrameWall: React.FC<{ x: number; width?: number }> = ({ x, width = 640 }) => {
  const top = FLOOR - 620;
  const rows = 5, per = Math.floor((width - 40) / 112);
  return (
    <g>
      <rect x={x - 20} y={top - 20} width={width + 40} height={560} rx={12} fill="#ECE8E1" />
      <rect x={x - 20} y={top - 20} width={width + 40} height={30} rx={10} fill={P.ink} />
      <rect x={x + 10} y={top - 10} width={22} height={11} rx={3} fill={P.lime} />
      {Array.from({ length: rows }, (_, r) => {
        const y = top + 70 + r * 98;
        return (
          <g key={r}>
            <rect x={x + 6} y={y + 24} width={width - 12} height={6} rx={3} fill="rgba(255,255,255,0.9)" stroke={P.borderStrong} strokeWidth={1.5} />
            {Array.from({ length: per }, (_, i) => (
              <Specs key={i} x={x + 66 + i * 112} y={y} c={FRAME_COLORS[(r * 3 + i) % FRAME_COLORS.length]} round={(r + i) % 3 === 0} />
            ))}
          </g>
        );
      })}
      <g transform={`translate(${x + width - 60} ${top + 520})`}>
        <rect x={-40} y={0} width={80} height={52} rx={9} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
        <rect x={-40} y={0} width={80} height={15} rx={7} fill={P.lime} />
        <rect x={-26} y={26} width={52} height={7} rx={3} fill={P.inkSoft} />
      </g>
    </g>
  );
};

// Fitting counter: a tabletop mirror on a stand and a tray of frames.
export const OpticalCounter: React.FC<{ x: number; width?: number }> = ({ x, width = 400 }) => {
  const top = FLOOR - 220;
  return (
    <g>
      <rect x={x} y={top} width={width} height={214} rx={14} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x} y={top} width={width} height={18} rx={8} fill="#ECE8E1" />
      <g transform={`translate(${x + 90} ${top})`}>
        <rect x={-6} y={-60} width={12} height={60} fill={P.steel} />
        <rect x={-40} y={-8} width={80} height={10} rx={4} fill={P.inkSoft} />
        <ellipse cx={0} cy={-150} rx={62} ry={92} fill={P.glass} stroke={P.inkSoft} strokeWidth={7} />
        <path d="M-30 -200 L-10 -230" stroke={P.glassLine} strokeWidth={9} strokeLinecap="round" />
      </g>
      <rect x={x + width - 200} y={top - 18} width={170} height={20} rx={6} fill="#2F3A4A" />
      <Specs x={x + width - 160} y={top - 26} c={P.ink} s={0.7} />
      <Specs x={x + width - 80} y={top - 26} c="#8C6A4F" s={0.7} round />
      <g transform={`translate(${x + width - 70} ${top + 60})`}>
        <rect x={-34} y={0} width={68} height={48} rx={8} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
        <rect x={-34} y={0} width={68} height={14} rx={6} fill={P.lime} />
        <rect x={-22} y={24} width={44} height={6} rx={3} fill={P.inkSoft} />
      </g>
    </g>
  );
};

// ---------- billing counter

// POS counter: monitor on a stand, card machine, scanner and a bag rack.
// flip: monitor at the right end facing the associate, card machine at the left
// end for the customer (keeps the screen out from between them in close shots)
export const BillingCounter: React.FC<{ x: number; width?: number; flip?: boolean }> = ({ x, width = 480, flip = false }) => {
  const top = FLOOR - 250;
  return (
    <g>
      <rect x={x} y={top} width={width} height={244} rx={14} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x - 10} y={top - 14} width={width + 20} height={22} rx={8} fill="#E3E1DA" stroke={P.borderStrong} strokeWidth={2} />
      <rect x={x + 30} y={top + 40} width={width - 60} height={60} rx={10} fill={P.ink} />
      <rect x={x + 46} y={top + 62} width={30} height={14} rx={4} fill={P.lime} />
      <rect x={x + 90} y={top + 64} width={140} height={10} rx={4} fill="rgba(255,255,255,0.35)" />
      {/* monitor */}
      <g transform={`translate(${flip ? x + width - 90 : x + 100} ${top - 14})`}>
        <rect x={-8} y={-70} width={16} height={70} fill={P.steel} />
        <rect x={-110} y={-200} width={220} height={140} rx={12} fill={P.ink} />
        <rect x={-98} y={-188} width={196} height={116} rx={6} fill="#2F3A4A" />
        <rect x={-84} y={-172} width={90} height={12} rx={4} fill={P.lime} />
        {[0, 1, 2].map((i) => <rect key={i} x={-84} y={-150 + i * 22} width={150 - i * 30} height={9} rx={4} fill="rgba(255,255,255,0.35)" />)}
      </g>
      {/* card machine + scanner */}
      <g transform={`translate(${flip ? x + 30 : x + width - 150} ${top - 14})`}>
        <rect x={0} y={-74} width={56} height={74} rx={10} fill={P.inkSoft} />
        <rect x={8} y={-66} width={40} height={26} rx={4} fill="#9DB4CF" />
        {[0, 1, 2].map((i) => <rect key={i} x={10 + i * 13} y={-32} width={9} height={9} rx={2} fill={P.surface} />)}
        {!flip ? <path d="M86 0 L96 -60 L126 -66 L120 -46 L104 -42 L100 0 Z" fill={P.ink} /> : null}
        {!flip ? <rect x={110} y={-66} width={16} height={8} rx={3} fill="#C9785B" /> : null}
      </g>
      {/* bag rack */}
      <g transform={`translate(${x + width - 40} ${top + 120})`}>
        {[0, 1].map((i) => (
          <g key={i} transform={`translate(${i * -46} 0)`}>
            <path d="M-18 0 L18 0 L22 70 L-22 70 Z" fill="#D9CBB4" stroke="#BFAF94" strokeWidth={2} />
            <path d="M-8 0 q 8 -16 16 0" stroke="#8C6A4F" strokeWidth={3} fill="none" />
          </g>
        ))}
      </g>
    </g>
  );
};

// A short queue of grey background shoppers (simple silhouettes).
export const QueueFigures: React.FC<{ x: number; count?: number }> = ({ x, count = 3 }) => (
  <g opacity={0.55}>
    {Array.from({ length: count }, (_, i) => {
      const cx = x + i * 110, s = 0.92 - i * 0.04;
      return (
        <g key={i} transform={`translate(${cx} ${FLOOR}) scale(${s})`}>
          <circle cx={0} cy={-392} r={36} fill="#B9BBC2" />
          <rect x={-46} y={-350} width={92} height={190} rx={30} fill="#C9CBD1" />
          <rect x={-38} y={-170} width={32} height={166} rx={12} fill="#B9BBC2" />
          <rect x={6} y={-170} width={32} height={166} rx={12} fill="#B9BBC2" />
          {i === 1 ? <rect x={40} y={-260} width={46} height={56} rx={8} fill="#D9CBB4" /> : null}
        </g>
      );
    })}
  </g>
);

// ---------- help / returns desk

// Customer service desk with a hanging "Help desk" sign, a returns shelf of
// boxes and bags, and a token display.
export const HelpDesk: React.FC<{ x: number; width?: number }> = ({ x, width = 520 }) => {
  const top = FLOOR - 240;
  return (
    <g>
      {/* hanging sign */}
      <line x1={x + 120} y1={FLOOR - 720} x2={x + 120} y2={FLOOR - 640} stroke={P.steel} strokeWidth={4} />
      <line x1={x + width - 120} y1={FLOOR - 720} x2={x + width - 120} y2={FLOOR - 640} stroke={P.steel} strokeWidth={4} />
      <rect x={x + 60} y={FLOOR - 640} width={width - 120} height={84} rx={14} fill={P.ink} />
      <circle cx={x + 112} cy={FLOOR - 598} r={20} fill={P.lime} />
      <path d={`M${x + 104} ${FLOOR - 604} q 8 -10 16 0 q 0 8 -8 10 v 6`} stroke={P.ink} strokeWidth={4} fill="none" strokeLinecap="round" />
      <rect x={x + 146} y={FLOOR - 606} width={190} height={16} rx={6} fill="rgba(255,255,255,0.55)" />
      {/* desk */}
      <rect x={x} y={top} width={width} height={234} rx={14} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x - 10} y={top - 14} width={width + 20} height={22} rx={8} fill="#E1E5EA" stroke={P.borderStrong} strokeWidth={2} />
      <rect x={x + 26} y={top + 34} width={width - 52} height={46} rx={10} fill="#E1E5EA" />
      <rect x={x + 44} y={top + 50} width={150} height={14} rx={5} fill={P.inkSoft} />
      {/* token display */}
      <g transform={`translate(${x + width - 110} ${top - 14})`}>
        <rect x={-6} y={-60} width={12} height={60} fill={P.steel} />
        <rect x={-70} y={-140} width={140} height={84} rx={12} fill={P.ink} />
        <text x={0} y={-86} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={40} fill={P.lime}>A12</text>
      </g>
      {/* paper + pen on the desk */}
      <rect x={x + 150} y={top - 22} width={90} height={12} rx={3} fill={P.surface} stroke={P.borderStrong} strokeWidth={2} />
      <rect x={x + 250} y={top - 20} width={60} height={6} rx={3} fill={P.ink} />
    </g>
  );
};

// Returns shelf: boxes and bags waiting with tags.
export const ReturnsShelf: React.FC<{ x: number; width?: number }> = ({ x, width = 420 }) => {
  const top = FLOOR - 520;
  const shelves = [top + 160, top + 330, FLOOR - 8];
  return (
    <g>
      <rect x={x - 14} y={top - 14} width={width + 28} height={520} rx={12} fill="#E6E9EC" />
      {shelves.map((sy, r) => (
        <g key={r}>
          {[0, 1, 2].map((k) => {
            const bx = x + 20 + k * (width / 3);
            const w = 90 + ((r + k) % 2) * 20, h = 90 + ((r * 2 + k) % 3) * 20;
            return (r + k) % 3 === 2 ? (
              <g key={k}>
                <path d={`M${bx} ${sy} L${bx + 8} ${sy - h} L${bx + w - 8} ${sy - h} L${bx + w} ${sy} Z`} fill="#D9CBB4" stroke="#BFAF94" strokeWidth={2} />
                <path d={`M${bx + w / 2 - 16} ${sy - h} q 16 -26 32 0`} stroke="#8C6A4F" strokeWidth={4} fill="none" />
              </g>
            ) : (
              <g key={k}>
                <rect x={bx} y={sy - h} width={w} height={h} rx={6} fill={['#C9A27E', '#B9BBC2', '#8FA89A'][(r + k) % 3]} stroke="rgba(21,23,28,0.2)" strokeWidth={2} />
                <rect x={bx + w - 34} y={sy - h + 12} width={24} height={30} rx={4} fill={P.surface} />
                <rect x={bx + w - 34} y={sy - h + 12} width={24} height={8} rx={3} fill={P.lime} />
              </g>
            );
          })}
          {r < 2 ? <rect x={x} y={sy} width={width} height={12} rx={3} fill={P.surface} stroke={P.borderStrong} strokeWidth={2} /> : null}
        </g>
      ))}
    </g>
  );
};

// ---------- grocery aisle

// A sign hung from the ceiling on two wires.
export const HangSign: React.FC<{ x: number; width: number; y: number; text: string }> = ({ x, width, y, text }) => (
  <g>
    <line x1={x + 40} y1={-200} x2={x + 40} y2={y} stroke={P.steel} strokeWidth={4} />
    <line x1={x + width - 40} y1={-200} x2={x + width - 40} y2={y} stroke={P.steel} strokeWidth={4} />
    <rect x={x} y={y} width={width} height={74} rx={12} fill={P.ink} />
    <rect x={x + 24} y={y + 24} width={26} height={26} rx={6} fill={P.lime} />
    <text x={x + 66} y={y + 49} fontFamily="Bricolage Grotesque" fontWeight={720} fontSize={30} letterSpacing={2} fill={P.surface}>{text}</text>
  </g>
);

const SACK = ['#EFE6D3', '#E2D2B0', '#F3EEE2', '#D9C7A3'];
// Aisle shelving with shelf-edge price labels. `feature` makes one label on
// the eye-level shelf big enough to read (and to circle in a freeze frame).
export const AisleShelf: React.FC<{ x: number; width?: number; seed?: number; feature?: { col: number; price: string }; gap?: number; gapLabel?: string }> = ({ x, width = 640, seed = 0, feature, gap = 0, gapLabel }) => {
  const top = FLOOR - 560;
  const rowsY = [top + 150, top + 270, top + 390, top + 510];
  const sack = (sx: number, y: number, w: number, h: number, c: string, band: string, k: number) => (
    <g key={k}>
      <path d={`M${sx} ${y} L${sx + 4} ${y - h + 18} Q${sx + w / 2} ${y - h - 6} ${sx + w - 4} ${y - h + 18} L${sx + w} ${y} Z`} fill={c} stroke="rgba(21,23,28,0.14)" strokeWidth={2} />
      <rect x={sx + 8} y={y - h * 0.55} width={w - 16} height={h * 0.26} rx={4} fill={band} />
    </g>
  );
  return (
    <g>
      <rect x={x} y={top} width={width} height={560 - 10} rx={8} fill="#DDE2DF" />
      <rect x={x} y={top} width={width} height={30} rx={8} fill={P.inkSoft} />
      {rowsY.map((y, r) => {
        const items: React.ReactNode[] = [];
        let cx = x + 14, k = 0;
        while (cx < x + width - 50) {
          const c = PACK[(r * 5 + k + seed) % PACK.length];
          if (r === 1 || r === 3) {
            const w = r === 3 ? 74 : 58, h = r === 3 ? 96 : 84;
            items.push(sack(cx, y, w, h, SACK[(k + seed) % SACK.length], ['#C9785B', '#6E8B7A', '#D9A441'][(k + r + seed) % 3], k));
            cx += w + 8;
          } else {
            const t = (r * 7 + k * 3 + seed) % 3;
            const w = t === 0 ? 46 : t === 1 ? 34 : 40, h = t === 0 ? 72 : t === 1 ? 80 : 54;
            items.push(t === 1
              ? <g key={k}><rect x={cx + 9} y={y - h} width={16} height={14} rx={4} fill={P.inkSoft} /><rect x={cx} y={y - h + 12} width={w} height={h - 12} rx={10} fill={c} stroke="rgba(21,23,28,0.15)" strokeWidth={2} /></g>
              : <rect key={k} x={cx} y={y - h} width={w} height={h} rx={t === 2 ? 14 : 4} fill={c} stroke="rgba(21,23,28,0.15)" strokeWidth={2} />);
            cx += w + 8;
          }
          k++;
        }
        const n = Math.floor((width - 40) / 120);
        return (
          <g key={r}>
            {items}
            {/* an empty slot on the bottom row (the atta sacks): the back of the shelf shows through */}
            {r === 3 && gap > 0 ? (
              <g opacity={gap}>
                <rect x={x + 250} y={y - 108} width={260} height={108} fill="#C9CFCB" />
                <rect x={x + 250} y={y - 108} width={260} height={10} fill="rgba(0,0,0,0.08)" />
              </g>
            ) : null}
            <rect x={x} y={y} width={width} height={26} rx={3} fill="#F4F1E6" stroke={P.borderStrong} strokeWidth={2} />
            {r === 3 && gapLabel ? (
              <g>
                <rect x={x + 330} y={y + 3} width={100} height={20} rx={3} fill="#FFFFFF" stroke={P.ink} strokeWidth={2} />
                <text x={x + 380} y={y + 18} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={13} fill={P.ink}>{gapLabel}</text>
              </g>
            ) : null}
            {Array.from({ length: n }, (_, i) => {
              const lx = x + 30 + i * 120;
              if (feature && r === 1 && i === feature.col) {
                return (
                  <g key={i}>
                    <rect x={lx - 14} y={y - 4} width={110} height={58} rx={6} fill={P.surface} stroke={P.ink} strokeWidth={3} />
                    <rect x={lx - 14} y={y - 4} width={110} height={12} rx={5} fill={P.lime} />
                    <text x={lx + 41} y={y + 42} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={30} fill={P.ink}>{feature.price}</text>
                  </g>
                );
              }
              return (
                <g key={i}>
                  <rect x={lx} y={y + 3} width={58} height={20} rx={3} fill={P.surface} stroke={P.borderStrong} strokeWidth={1.5} />
                  <rect x={lx + 8} y={y + 9} width={26} height={8} rx={2} fill={P.inkSoft} />
                </g>
              );
            })}
          </g>
        );
      })}
    </g>
  );
};

// ---------- ethnic wear store (wedding wear + alteration counter)

const GOLD = '#C9A24B';

// Headless display form on a stand, dressed in a sherwani or a lehenga.
export const Mannequin: React.FC<{ x: number; kind: 'sherwani' | 'lehenga'; color?: string }> = ({ x, kind, color }) => {
  const c = color ?? (kind === 'sherwani' ? '#E9DCC0' : '#9E3B4F');
  return (
    <g>
      <ellipse cx={x} cy={FLOOR - 4} rx={70} ry={10} fill="rgba(21,23,28,0.08)" />
      <rect x={x - 50} y={FLOOR - 14} width={100} height={12} rx={6} fill={P.inkSoft} />
      <rect x={x - 5} y={FLOOR - 140} width={10} height={128} fill={P.steel} />
      <rect x={x - 12} y={FLOOR - 498} width={24} height={26} rx={8} fill="#D8D2C6" />
      {kind === 'sherwani' ? (
        <g>
          <path d={`M${x - 62} ${FLOOR - 470} Q${x} ${FLOOR - 486} ${x + 62} ${FLOOR - 470} L${x + 70} ${FLOOR - 150} Q${x} ${FLOOR - 138} ${x - 70} ${FLOOR - 150} Z`} fill={c} />
          <path d={`M${x} ${FLOOR - 476} L${x} ${FLOOR - 146}`} stroke={GOLD} strokeWidth={6} />
          {Array.from({ length: 6 }, (_, i) => <circle key={i} cx={x} cy={FLOOR - 440 + i * 44} r={5} fill={GOLD} />)}
          <rect x={x - 26} y={FLOOR - 484} width={52} height={16} rx={6} fill={GOLD} />
          <path d={`M${x - 70} ${FLOOR - 160} L${x + 70} ${FLOOR - 160}`} stroke={GOLD} strokeWidth={8} />
          <rect x={x - 44} y={FLOOR - 400} width={24} height={30} rx={4} fill="none" stroke={GOLD} strokeWidth={3} />
        </g>
      ) : (
        <g>
          <path d={`M${x - 120} ${FLOOR - 150} Q${x} ${FLOOR - 120} ${x + 120} ${FLOOR - 150} L${x + 40} ${FLOOR - 330} L${x - 40} ${FLOOR - 330} Z`} fill={c} />
          <path d={`M${x - 120} ${FLOOR - 150} Q${x} ${FLOOR - 120} ${x + 120} ${FLOOR - 150}`} stroke={GOLD} strokeWidth={12} fill="none" />
          {Array.from({ length: 5 }, (_, i) => <circle key={i} cx={x - 70 + i * 35} cy={FLOOR - 190 + Math.abs(i - 2) * 4} r={5} fill={GOLD} />)}
          <path d={`M${x - 54} ${FLOOR - 472} Q${x} ${FLOOR - 486} ${x + 54} ${FLOOR - 472} L${x + 44} ${FLOOR - 330} L${x - 44} ${FLOOR - 330} Z`} fill={GOLD} />
          <path d={`M${x - 54} ${FLOOR - 470} L${x + 60} ${FLOOR - 250} L${x + 40} ${FLOOR - 240} L${x - 66} ${FLOOR - 440} Z`} fill="#E8B4BE" opacity={0.85} />
        </g>
      )}
    </g>
  );
};

// Rail of finished garment bags on the wall behind the alteration counter
// (drawn behind the associate).
export const GarmentRail: React.FC<{ x: number; width?: number }> = ({ x, width = 440 }) => (
  <g>
    <rect x={x + 10} y={FLOOR - 570} width={width - 20} height={10} rx={5} fill={P.steel} />
    {Array.from({ length: Math.floor((width - 40) / 62) }, (_, i) => (
      <g key={i} transform={`translate(${x + 40 + i * 62} ${FLOOR - 566})`}>
        <path d="M0 0 q 0 -12 8 -12" stroke={P.steel} strokeWidth={3} fill="none" />
        <path d="M-24 8 L24 8 L28 250 L-28 250 Z" fill={['#3A3D45', '#6E5A7A', '#2F3A4A', '#7A4A3A'][i % 4]} />
        <rect x={-10} y={26} width={20} height={26} rx={3} fill={P.surface} opacity={0.9} />
      </g>
    ))}
  </g>
);

// Alteration counter with a tape measure, folded fabric and a receipt book.
export const AlterationCounter: React.FC<{ x: number; width?: number }> = ({ x, width = 440 }) => {
  const top = FLOOR - 230;
  return (
    <g>
      {/* counter */}
      <rect x={x} y={top} width={width} height={224} rx={14} fill="#EFE7DA" stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x - 10} y={top - 14} width={width + 20} height={22} rx={8} fill="#B89A72" />
      <rect x={x + 30} y={top + 40} width={width - 60} height={8} rx={4} fill={GOLD} opacity={0.7} />
      {/* fabric stack, tape, receipt book */}
      <rect x={x + 40} y={top - 46} width={110} height={16} rx={4} fill="#9E3B4F" />
      <rect x={x + 46} y={top - 30} width={104} height={16} rx={4} fill="#E9DCC0" />
      <circle cx={x + width - 70} cy={top - 22} r={16} fill="#F2D64B" stroke={P.ink} strokeWidth={3} />
      <path d={`M${x + width - 82} ${top - 14} q -40 6 -70 2`} stroke="#F2D64B" strokeWidth={8} fill="none" />
    </g>
  );
};

// A padded bench with a small side table: the quiet corner.
export const Sofa: React.FC<{ x: number; width?: number }> = ({ x, width = 340 }) => (
  <g>
    <rect x={x} y={FLOOR - 230} width={width} height={110} rx={26} fill="#8E6F5A" />
    <rect x={x - 16} y={FLOOR - 150} width={width + 32} height={70} rx={22} fill="#A3826B" />
    <rect x={x + 12} y={FLOOR - 140} width={width / 2 - 18} height={30} rx={12} fill="#B8977E" />
    <rect x={x + width / 2 + 6} y={FLOOR - 140} width={width / 2 - 18} height={30} rx={12} fill="#B8977E" />
    <rect x={x + 10} y={FLOOR - 80} width={14} height={76} rx={4} fill={P.inkSoft} />
    <rect x={x + width - 24} y={FLOOR - 80} width={14} height={76} rx={4} fill={P.inkSoft} />
    <g transform={`translate(${x + width + 40} 0)`}>
      <rect x={0} y={FLOOR - 170} width={90} height={14} rx={5} fill="#B89A72" />
      <rect x={40} y={FLOOR - 156} width={10} height={150} fill={P.inkSoft} />
      <rect x={14} y={FLOOR - 230} width={20} height={60} rx={6} fill="#CFE3EC" stroke={P.borderStrong} strokeWidth={2} />
      <path d={`M60 ${FLOOR - 170} q -6 -60 18 -90 M60 ${FLOOR - 170} q 10 -50 -8 -84`} stroke="#6E8B7A" strokeWidth={8} fill="none" strokeLinecap="round" />
    </g>
  </g>
);

// ---------- in-set branding props

const LOGO = staticFile('brand/logo.png');

// Framed wall poster: the logo and the name only (owner rule: no slogan).
export const BrandPoster: React.FC<{ x: number; y?: number; w?: number }> = ({ x, y = FLOOR - 600, w = 180 }) => {
  const h = w * 1.2;
  return (
    <g>
      <rect x={x - 7} y={y - 7} width={w + 14} height={h + 14} rx={10} fill="#BDB5A6" />
      <rect x={x} y={y} width={w} height={h} rx={6} fill={P.ink} />
      <image href={LOGO} x={x + w * 0.2} y={y + w * 0.12} width={w * 0.6} height={w * 0.6} />
      <text x={x + w / 2} y={y + w * 0.9} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={780} fontSize={w * 0.115} fill={P.surface}>Delhi School</text>
      <text x={x + w / 2} y={y + w * 1.03} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={780} fontSize={w * 0.115} fill={P.surface}>of Retail</text>
    </g>
  );
};

// Hanging fabric banner on a rod, lime with the logo and the name.
export const BrandBanner: React.FC<{ x: number; y?: number; w?: number }> = ({ x, y = FLOOR - 700, w = 130 }) => {
  const h = w * 2.5;
  return (
    <g>
      <line x1={x + w * 0.2} y1={-200} x2={x + w * 0.2} y2={y} stroke={P.steel} strokeWidth={3} />
      <line x1={x + w * 0.8} y1={-200} x2={x + w * 0.8} y2={y} stroke={P.steel} strokeWidth={3} />
      <rect x={x - 10} y={y - 6} width={w + 20} height={12} rx={6} fill={P.inkSoft} />
      <path d={`M${x} ${y} L${x + w} ${y} L${x + w} ${y + h} L${x + w / 2} ${y + h - w * 0.22} L${x} ${y + h} Z`} fill={P.lime} />
      <rect x={x + w * 0.14} y={y + w * 0.16} width={w * 0.72} height={w * 0.72} rx={w * 0.16} fill={P.ink} />
      <image href={LOGO} x={x + w * 0.14} y={y + w * 0.16} width={w * 0.72} height={w * 0.72} />
      {['DELHI', 'SCHOOL', 'OF RETAIL'].map((t, i) => (
        <text key={t} x={x + w / 2} y={y + w * 1.12 + i * w * 0.2} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={w * 0.15} letterSpacing={1} fill={P.ink}>{t}</text>
      ))}
    </g>
  );
};

// Logo decal on the front of a counter.
export const CounterDecal: React.FC<{ x: number; y: number; s?: number }> = ({ x, y, s = 64 }) => (
  <g>
    <image href={LOGO} x={x - s / 2} y={y - s / 2} width={s} height={s} />
    <text x={x + s / 2 + 12} y={y + s * 0.14} fontFamily="Bricolage Grotesque" fontWeight={760} fontSize={s * 0.36} fill={P.ink}>Delhi School of Retail</text>
  </g>
);

// ---------- large appliances (washing machines, fridges, delivery desk)

export const WashingMachine: React.FC<{ x: number; color?: string; tag?: boolean }> = ({ x, color = '#F1F1EE', tag = true }) => (
  <g>
    <ellipse cx={x + 75} cy={FLOOR - 2} rx={80} ry={8} fill="rgba(21,23,28,0.08)" />
    <rect x={x} y={FLOOR - 196} width={150} height={192} rx={10} fill={color} stroke={P.borderStrong} strokeWidth={3} />
    <rect x={x} y={FLOOR - 196} width={150} height={36} rx={10} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
    <circle cx={x + 26} cy={FLOOR - 178} r={10} fill={P.steel} />
    <rect x={x + 50} y={FLOOR - 186} width={50} height={16} rx={4} fill={P.ink} />
    <rect x={x + 56} y={FLOOR - 182} width={20} height={8} rx={2} fill={P.lime} />
    <circle cx={x + 75} cy={FLOOR - 88} r={54} fill="#D9DCE0" stroke={P.steel} strokeWidth={6} />
    <circle cx={x + 75} cy={FLOOR - 88} r={38} fill="#AFC3D3" />
    <path d={`M${x + 52} ${FLOOR - 104} q 14 -16 32 -12`} stroke="rgba(255,255,255,0.7)" strokeWidth={6} fill="none" strokeLinecap="round" />
    {tag ? (
      <g>
        <rect x={x + 92} y={FLOOR - 226} width={52} height={30} rx={4} fill={P.surface} stroke={P.ink} strokeWidth={2} />
        <rect x={x + 92} y={FLOOR - 226} width={52} height={8} rx={3} fill={P.lime} />
        <rect x={x + 100} y={FLOOR - 212} width={34} height={6} rx={2} fill={P.ink} />
      </g>
    ) : null}
  </g>
);

export const Fridge: React.FC<{ x: number; color?: string }> = ({ x, color = '#DADDE1' }) => (
  <g>
    <ellipse cx={x + 80} cy={FLOOR - 2} rx={86} ry={8} fill="rgba(21,23,28,0.08)" />
    <rect x={x} y={FLOOR - 400} width={160} height={396} rx={14} fill={color} stroke={P.borderStrong} strokeWidth={3} />
    <line x1={x + 80} y1={FLOOR - 400} x2={x + 80} y2={FLOOR - 4} stroke={P.borderStrong} strokeWidth={3} />
    <rect x={x + 64} y={FLOOR - 300} width={8} height={110} rx={4} fill={P.steel} />
    <rect x={x + 88} y={FLOOR - 300} width={8} height={110} rx={4} fill={P.steel} />
    <rect x={x + 100} y={FLOOR - 370} width={44} height={30} rx={5} fill={P.ink} />
    <rect x={x + 106} y={FLOOR - 362} width={18} height={8} rx={2} fill="#7FD0E8" />
  </g>
);

// Delivery and installation desk: counter, monitor, a phone, a delivery
// schedule board on the wall and a hanging sign.
export const DeliveryDesk: React.FC<{ x: number; width?: number }> = ({ x, width = 420 }) => {
  const top = FLOOR - 236;
  return (
    <g>
      <rect x={x} y={top} width={width} height={230} rx={14} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x - 10} y={top - 14} width={width + 20} height={22} rx={8} fill="#DADDE1" stroke={P.borderStrong} strokeWidth={2} />
      <rect x={x + 30} y={top + 40} width={width - 60} height={50} rx={10} fill="#E9ECEF" />
      <rect x={x + 46} y={top + 58} width={140} height={14} rx={5} fill={P.inkSoft} />
      {/* monitor (at the left end, clear of whoever stands behind the desk) */}
      <g transform={`translate(${x + 40} ${top - 14})`}>
        <rect x={-6} y={-60} width={12} height={60} fill={P.steel} />
        <rect x={-90} y={-180} width={180} height={124} rx={10} fill={P.ink} />
        <rect x={-80} y={-170} width={160} height={104} rx={5} fill="#2F3A4A" />
        <rect x={-68} y={-156} width={70} height={10} rx={3} fill={P.lime} />
        {[0, 1, 2].map((i) => <rect key={i} x={-68} y={-136 + i * 20} width={120 - i * 26} height={8} rx={3} fill="rgba(255,255,255,0.35)" />)}
      </g>
      {/* phone */}
      <rect x={x + width - 96} y={top - 30} width={56} height={18} rx={6} fill={P.inkSoft} />
      <path d={`M${x + width - 92} ${top - 34} q 24 -18 48 0`} stroke={P.ink} strokeWidth={8} fill="none" strokeLinecap="round" />
    </g>
  );
};

// Wall board with the day's delivery slots.
export const DeliveryBoard: React.FC<{ x: number; y?: number }> = ({ x, y = FLOOR - 560 }) => (
  <g>
    <rect x={x} y={y} width={230} height={150} rx={10} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
    <rect x={x} y={y} width={230} height={32} rx={8} fill={P.ink} />
    <rect x={x + 14} y={y + 11} width={12} height={12} rx={3} fill={P.lime} />
    <rect x={x + 34} y={y + 12} width={110} height={9} rx={3} fill="rgba(255,255,255,0.6)" />
    {[0, 1, 2, 3].map((i) => (
      <g key={i}>
        <rect x={x + 16} y={y + 48 + i * 24} width={42} height={10} rx={3} fill={P.inkSoft} />
        <rect x={x + 70} y={y + 48 + i * 24} width={100 - (i % 2) * 30} height={10} rx={3} fill={P.mutedSoft} />
        <circle cx={x + 206} cy={y + 53 + i * 24} r={6} fill={i === 1 ? '#D9534F' : '#7FB069'} />
      </g>
    ))}
  </g>
);

// ---------- fashion store: exchange counter

// Wall cubbies of folded clothes (drawn behind the counter staff).
export const Cubbies: React.FC<{ x: number; width?: number; y?: number; rows?: number }> = ({ x, width = 460, y = FLOOR - 560, rows = 3 }) => {
  const cols = Math.floor(width / 92), cw = width / cols, ch = 84;
  const COL = ['#C9785B', '#4B5D7C', '#E2D6C3', '#8FA89A', '#D9A441', '#B4677A', '#3A3D45', '#F2F0EA'];
  return (
    <g>
      <rect x={x - 10} y={y - 10} width={width + 20} height={rows * ch + 20} rx={8} fill="#E4DCCF" />
      {Array.from({ length: rows * cols }, (_, i) => {
        const r = Math.floor(i / cols), c = i % cols;
        const cx = x + c * cw, cy = y + r * ch;
        const col = COL[(i * 3 + r) % COL.length];
        return (
          <g key={i}>
            <rect x={cx + 4} y={cy + 4} width={cw - 8} height={ch - 8} rx={4} fill="#F3EEE6" />
            {[0, 1, 2].map((k) => <rect key={k} x={cx + 12} y={cy + ch - 18 - k * 16} width={cw - 24} height={14} rx={4} fill={col} opacity={1 - k * 0.12} />)}
          </g>
        );
      })}
    </g>
  );
};

// Framed policy notice on the wall: a title bar and printed lines.
export const PolicyBoard: React.FC<{ x: number; y?: number; w?: number }> = ({ x, y = FLOOR - 650, w = 210 }) => (
  <g>
    <rect x={x - 6} y={y - 6} width={w + 12} height={w * 0.86 + 12} rx={8} fill="#BDB5A6" />
    <rect x={x} y={y} width={w} height={w * 0.86} rx={4} fill={P.surface} />
    <rect x={x} y={y} width={w} height={w * 0.18} rx={4} fill={P.ink} />
    <text x={x + w / 2} y={y + w * 0.125} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={w * 0.085} letterSpacing={1} fill={P.lime}>EXCHANGE POLICY</text>
    {[0, 1, 2, 3].map((i) => (
      <g key={i}>
        <circle cx={x + w * 0.1} cy={y + w * (0.3 + i * 0.14)} r={w * 0.022} fill={P.ink} />
        <rect x={x + w * 0.16} y={y + w * (0.28 + i * 0.14)} width={w * (0.7 - (i % 2) * 0.15)} height={w * 0.04} rx={3} fill={P.mutedSoft} />
      </g>
    ))}
  </g>
);

// ---------- sports footwear store

const KICKS = ['#4B5D7C', '#C9785B', P.ink, '#8FA89A', '#D9A441', '#B4677A', '#E2D6C3', '#6E80A0'];

// One sneaker in side view, toe to the right; (x, y) = left end of the sole.
const Sneaker: React.FC<{ x: number; y: number; c: string; w?: number }> = ({ x, y, c, w = 84 }) => {
  const k = w / 84;
  return (
    <g transform={`translate(${x} ${y}) scale(${k})`}>
      <path d="M4 -10 L4 -34 Q6 -43 18 -41 L32 -37 Q48 -31 64 -25 Q82 -21 82 -10 Z" fill={c} stroke="rgba(21,23,28,0.2)" strokeWidth={2} />
      <path d="M28 -14 L46 -32" stroke="rgba(255,255,255,0.55)" strokeWidth={5} strokeLinecap="round" />
      <path d="M4 -28 Q12 -30 18 -36" stroke="rgba(21,23,28,0.25)" strokeWidth={3} fill="none" strokeLinecap="round" />
      <rect x={0} y={-12} width={86} height={12} rx={6} fill="#F4F4F0" stroke="rgba(21,23,28,0.2)" strokeWidth={2} />
    </g>
  );
};

// Dark display wall with lit floating shelves of single sneakers and a header.
export const SneakerWall: React.FC<{ x: number; width?: number; title?: string }> = ({ x, width = 560, title = 'RUNNING · WALKING' }) => {
  const top = FLOOR - 640, rows = 4;
  const per = Math.floor((width - 40) / 120);
  return (
    <g>
      <rect x={x - 20} y={top} width={width + 40} height={640} rx={10} fill="#3A3D45" />
      <rect x={x - 20} y={top} width={width + 40} height={78} rx={10} fill={P.ink} />
      <rect x={x + 8} y={top + 26} width={26} height={26} rx={6} fill={P.lime} />
      <text x={x + 50} y={top + 51} fontFamily="Bricolage Grotesque" fontWeight={720} fontSize={30} letterSpacing={2} fill={P.surface}>{title}</text>
      {Array.from({ length: rows }, (_, r) => {
        const y = top + 190 + r * 120;
        return (
          <g key={r}>
            <rect x={x} y={y - 64} width={width} height={70} fill="rgba(255,244,214,0.07)" />
            <rect x={x} y={y} width={width} height={8} rx={3} fill="#F4F1E6" />
            <rect x={x} y={y + 8} width={width} height={10} fill="rgba(255,236,190,0.18)" />
            {Array.from({ length: per }, (_, i) => (
              <Sneaker key={i} x={x + 30 + i * ((width - 60) / per)} y={y} c={KICKS[(r * 3 + i * 2) % KICKS.length]} w={r === 3 ? 76 : 84} />
            ))}
          </g>
        );
      })}
    </g>
  );
};

// Two round fitting poufs with a foot-measuring plate on the floor.
export const FittingPouf: React.FC<{ x: number }> = ({ x }) => (
  <g>
    {[0, 130].map((dx, i) => (
      <g key={dx} transform={`translate(${x + dx} 0)`}>
        <rect x={0} y={FLOOR - 112} width={104} height={106} rx={14} fill={i ? '#8FA89A' : '#4B5D7C'} />
        <ellipse cx={52} cy={FLOOR - 112} rx={52} ry={14} fill={shadeHex(i ? '#8FA89A' : '#4B5D7C', -0.12)} />
        <rect x={0} y={FLOOR - 60} width={104} height={6} fill="rgba(21,23,28,0.12)" />
      </g>
    ))}
    {/* foot measure */}
    <g transform={`translate(${x + 270} ${FLOOR - 14})`}>
      <rect x={0} y={-10} width={120} height={18} rx={6} fill={P.steel} stroke={P.inkSoft} strokeWidth={2} />
      <rect x={10} y={-16} width={44} height={10} rx={4} fill={P.ink} />
      {Array.from({ length: 9 }, (_, i) => <rect key={i} x={62 + i * 6} y={-7} width={2} height={i % 3 ? 6 : 10} fill={P.ink} />)}
    </g>
  </g>
);

function shadeHex(hex: string, amt: number) {
  const v = hex.replace('#', '');
  const n = parseInt(v, 16);
  const ch = (s: number) => Math.max(0, Math.min(255, Math.round(((n >> s) & 255) * (1 + amt))));
  return `rgb(${ch(16)},${ch(8)},${ch(0)})`;
}

const BOXES = ['#C9785B', P.ink, '#E2D6C3', '#B9BBC2', '#4B5D7C', '#D9A441'];

// Wall shelving of shoeboxes behind the counter, ends facing out with size labels.
export const BoxShelf: React.FC<{ x: number; width?: number }> = ({ x, width = 460 }) => {
  const top = FLOOR - 560, rows = 4, rowH = 72;
  const per = Math.floor(width / 76);
  return (
    <g>
      <rect x={x - 12} y={top - 12} width={width + 24} height={rows * rowH + 24} rx={8} fill="#D8CDBB" />
      {Array.from({ length: rows }, (_, r) => (
        <g key={r}>
          {Array.from({ length: per }, (_, i) => {
            const c = BOXES[(r * 2 + i) % BOXES.length];
            const bx = x + 4 + i * (width / per), by = top + r * rowH + 6;
            return (
              <g key={i}>
                <rect x={bx} y={by} width={width / per - 8} height={rowH - 16} rx={4} fill={c} stroke="rgba(21,23,28,0.15)" strokeWidth={2} />
                <rect x={bx} y={by} width={width / per - 8} height={10} rx={3} fill="rgba(255,255,255,0.18)" />
                <rect x={bx + 14} y={by + 22} width={width / per - 36} height={18} rx={3} fill={P.surface} />
              </g>
            );
          })}
          <rect x={x - 12} y={top + (r + 1) * rowH - 10} width={width + 24} height={8} fill="#BFAF94" />
        </g>
      ))}
    </g>
  );
};

// Stock-room door with a porthole, push plate and a staff-only sign.
export const StockDoor: React.FC<{ x: number; width?: number; title?: string; sub?: string }> = ({ x, width = 170, title = 'STOCK ROOM', sub = 'Staff only' }) => (
  <g>
    <rect x={x - 12} y={FLOOR - 452} width={width + 24} height={446} rx={6} fill="#CFC8BB" />
    <rect x={x} y={FLOOR - 440} width={width} height={434} rx={4} fill="#9AA3AE" />
    <circle cx={x + width / 2} cy={FLOOR - 340} r={32} fill={P.glass} stroke={P.inkSoft} strokeWidth={6} />
    <rect x={x + width - 46} y={FLOOR - 250} width={24} height={70} rx={6} fill={P.steel} stroke={P.inkSoft} strokeWidth={2} />
    <rect x={x - 6} y={FLOOR - 540} width={width + 12} height={66} rx={10} fill={P.ink} />
    <text x={x + width / 2} y={FLOOR - 500} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={740} fontSize={26} letterSpacing={2} fill={P.surface}>{title}</text>
    <text x={x + width / 2} y={FLOOR - 481} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={600} fontSize={15} fill={P.lime}>{sub}</text>
  </g>
);

// ---------- beauty counter (department store)

const JARS = ['#F2D7D9', '#E8C9A8', '#FFFFFF', '#C9B6E4', '#BFD8D2', '#F5E6C8', '#E3A9A0', '#D4D7DE'];

// A small cosmetic: jar, bottle or tube, sitting on y.
const Cosmetic: React.FC<{ x: number; y: number; k: number; c: string }> = ({ x, y, k, c }) => {
  const kind = k % 3;
  return kind === 0 ? (
    <g><rect x={x} y={y - 26} width={34} height={26} rx={6} fill={c} stroke="rgba(21,23,28,0.15)" strokeWidth={2} /><rect x={x - 2} y={y - 34} width={38} height={10} rx={4} fill={shadeHex(c, -0.25)} /></g>
  ) : kind === 1 ? (
    <g><rect x={x + 4} y={y - 52} width={24} height={52} rx={8} fill={c} stroke="rgba(21,23,28,0.15)" strokeWidth={2} /><rect x={x + 10} y={y - 64} width={12} height={14} rx={3} fill={P.ink} /></g>
  ) : (
    <g><path d={`M${x + 6} ${y} L${x + 28} ${y} L${x + 24} ${y - 46} L${x + 10} ${y - 46} Z`} fill={c} stroke="rgba(21,23,28,0.15)" strokeWidth={2} /><rect x={x + 9} y={y - 54} width={16} height={9} rx={3} fill={shadeHex(c, -0.3)} /></g>
  );
};

// Back wall of lit glass shelves with skin-care jars, bottles and tubes.
export const BeautyWall: React.FC<{ x: number; width?: number; title?: string }> = ({ x, width = 560, title = 'SKIN CARE · BEAUTY' }) => {
  const top = FLOOR - 580, rows = 3;
  const per = Math.floor((width - 30) / 58);
  return (
    <g>
      <rect x={x - 16} y={top} width={width + 32} height={350} rx={12} fill="#EFE4E2" />
      <rect x={x - 16} y={top} width={width + 32} height={60} rx={12} fill={P.ink} />
      <rect x={x + 6} y={top + 18} width={24} height={24} rx={6} fill={P.lime} />
      <text x={x + 44} y={top + 41} fontFamily="Bricolage Grotesque" fontWeight={720} fontSize={26} letterSpacing={2} fill={P.surface}>{title}</text>
      {Array.from({ length: rows }, (_, r) => {
        const y = top + 140 + r * 86;
        return (
          <g key={r}>
            <rect x={x} y={y} width={width} height={7} rx={3} fill="rgba(255,255,255,0.9)" stroke="#D6C8C4" strokeWidth={2} />
            <rect x={x} y={y + 7} width={width} height={10} fill="rgba(255,236,220,0.5)" />
            {Array.from({ length: per }, (_, i) => <Cosmetic key={i} x={x + 16 + i * 58} y={y} k={i + r * 2} c={JARS[(i * 3 + r) % JARS.length]} />)}
          </g>
        );
      })}
    </g>
  );
};

// Glass-topped beauty counter with tester trays and a round lit mirror on a stand.
export const BeautyCounter: React.FC<{ x: number; width?: number }> = ({ x, width = 460 }) => {
  const top = FLOOR - 240;
  return (
    <g>
      <rect x={x} y={top} width={width} height={234} rx={14} fill="#F7F1EE" stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x + 24} y={top + 40} width={width - 48} height={70} rx={8} fill="rgba(227,232,234,0.8)" stroke="#C9CED2" strokeWidth={2} />
      {Array.from({ length: Math.floor((width - 70) / 44) }, (_, i) => <rect key={i} x={x + 40 + i * 44} y={top + 62} width={30} height={30} rx={6} fill={JARS[(i * 5) % JARS.length]} stroke="rgba(21,23,28,0.12)" strokeWidth={2} />)}
      <rect x={x - 10} y={top - 14} width={width + 20} height={20} rx={8} fill="rgba(227,232,234,0.95)" stroke="#BFC6CB" strokeWidth={2} />
      {/* tester tray on top */}
      <g transform={`translate(${x + width - 200} ${top - 14})`}>
        <rect x={0} y={-16} width={150} height={16} rx={4} fill={P.ink} />
        {[0, 1, 2, 3, 4].map((i) => <rect key={i} x={10 + i * 28} y={-40} width={14} height={26} rx={4} fill={['#B4492F', '#D97A7A', '#C9785B', '#8E3B46', '#E3A9A0'][i]} />)}
      </g>
      {/* mirror on a stand, at the customer's end */}
      <g transform={`translate(${x + 70} ${top - 14})`}>
        <rect x={-5} y={-60} width={10} height={60} fill={P.steel} />
        <rect x={-30} y={-6} width={60} height={8} rx={4} fill={P.steel} />
        <circle cx={0} cy={-104} r={50} fill="#F5E6C8" />
        <circle cx={0} cy={-104} r={40} fill={P.glass} stroke={P.surface} strokeWidth={4} />
        <path d="M-18 -120 L4 -92" stroke={P.glassLine} strokeWidth={6} strokeLinecap="round" />
      </g>
    </g>
  );
};

// Low tester table with lipstick and palette testers.
export const TesterTable: React.FC<{ x: number; width?: number }> = ({ x, width = 380 }) => {
  const top = FLOOR - 250;
  return (
    <g>
      <rect x={x + 30} y={top + 30} width={width - 60} height={224} fill="#E6DCDA" />
      <rect x={x} y={top} width={width} height={34} rx={10} fill={P.ink} />
      {Array.from({ length: Math.floor((width - 40) / 30) }, (_, i) => (
        <g key={i}>
          <rect x={x + 22 + i * 30} y={top - 34} width={16} height={34} rx={4} fill={['#B4492F', '#D97A7A', '#8E3B46', '#C9785B', '#E3A9A0', '#6E4A3A'][i % 6]} />
          <rect x={x + 22 + i * 30} y={top - 12} width={16} height={12} rx={2} fill="#C9A24B" />
        </g>
      ))}
      <rect x={x + 30} y={top + 70} width={width - 60} height={8} fill="rgba(21,23,28,0.12)" />
      <text x={x + width / 2} y={top + 140} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={760} fontSize={30} letterSpacing={3} fill="#9A8C88">TESTERS</text>
    </g>
  );
};

// ---------- hypermarket checkout

// One checkout lane seen side on: conveyor counter with a POS screen and a
// numbered lane light on a pole (lime when open); a closed lane has a stand sign.
export const CheckoutLane: React.FC<{ x: number; n: number; open: boolean; width?: number }> = ({ x, n, open, width = 340 }) => {
  const top = FLOOR - 230;
  return (
    <g>
      {/* lane light pole */}
      <rect x={x + 6} y={FLOOR - 640} width={12} height={420} fill={P.steel} />
      <rect x={x - 34} y={FLOOR - 720} width={92} height={92} rx={14} fill={open ? P.lime : '#5A5C66'} stroke={P.ink} strokeWidth={5} />
      <text x={x + 12} y={FLOOR - 655} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={820} fontSize={60} fill={open ? P.ink : '#8E9098'}>{n}</text>
      {/* counter + belt */}
      <rect x={x} y={top} width={width} height={224} rx={12} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x - 8} y={top - 16} width={width - 60} height={22} rx={8} fill="#2F3238" />
      {Array.from({ length: Math.floor((width - 80) / 26) }, (_, i) => <rect key={i} x={x + 4 + i * 26} y={top - 12} width={3} height={14} fill="#4A4D55" />)}
      <rect x={x + 20} y={top + 40} width={width - 40} height={10} rx={4} fill={P.lime} opacity={0.8} />
      {/* POS screen at the far end */}
      <g transform={`translate(${x + width - 50} ${top - 14})`}>
        <rect x={-6} y={-60} width={12} height={60} fill={P.steel} />
        <rect x={-58} y={-150} width={116} height={92} rx={10} fill={P.ink} />
        <rect x={-50} y={-142} width={100} height={76} rx={5} fill={open ? '#2F3A4A' : '#24262B'} />
        {open ? <rect x={-40} y={-130} width={50} height={10} rx={4} fill={P.lime} /> : null}
      </g>
      {!open ? (
        <g transform={`translate(${x + 90} ${top - 16})`}>
          <path d="M-46 0 L-30 -86 L30 -86 L46 0 Z" fill="#E5484D" stroke={P.ink} strokeWidth={3} />
          <text x={0} y={-36} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={820} fontSize={22} fill={P.surface}>CLOSED</text>
        </g>
      ) : null}
    </g>
  );
};

// Background shoppers standing in a line, all the same size (a real queue), a
// few with baskets.
export const QueueLine: React.FC<{ x: number; count?: number; gap?: number }> = ({ x, count = 3, gap = 120 }) => (
  <g opacity={0.6}>
    {Array.from({ length: count }, (_, i) => {
      const cx = x + i * gap, h = [0, 14, -10, 6][i % 4];
      return (
        <g key={i} transform={`translate(${cx} ${FLOOR})`}>
          <circle cx={0} cy={-392 + h} r={36} fill="#B9BBC2" />
          <rect x={-46} y={-350 + h} width={92} height={190 - h} rx={30} fill="#C9CBD1" />
          <rect x={-38} y={-170} width={32} height={166} rx={12} fill="#B9BBC2" />
          <rect x={6} y={-170} width={32} height={166} rx={12} fill="#B9BBC2" />
          {i % 2 === 0 ? <g><rect x={30} y={-250} width={62} height={44} rx={6} fill="#D9A3A3" /><path d="M36 -250 Q61 -280 86 -250" stroke="#B07A7A" strokeWidth={5} fill="none" /></g> : null}
        </g>
      );
    })}
  </g>
);

// Low impulse rack by the tills: gum, chocolate and batteries.
export const ImpulseRack: React.FC<{ x: number; width?: number }> = ({ x, width = 240 }) => {
  const top = FLOOR - 300;
  return (
    <g>
      <rect x={x} y={top} width={width} height={294} rx={8} fill="#3A3D45" />
      {[0, 1, 2].map((r) => (
        <g key={r}>
          <rect x={x + 10} y={top + 80 + r * 80} width={width - 20} height={8} rx={3} fill="#E9E9E4" />
          {Array.from({ length: Math.floor((width - 30) / 30) }, (_, i) => <rect key={i} x={x + 16 + i * 30} y={top + 46 + r * 80} width={22} height={34} rx={4} fill={['#D9A441', '#C9785B', '#8FA89A', '#E3A9A0', '#6E80A0'][(i + r) % 5]} />)}
        </g>
      ))}
      <rect x={x} y={top - 34} width={width} height={34} rx={8} fill={P.lime} />
      <text x={x + width / 2} y={top - 10} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={780} fontSize={20} letterSpacing={2} fill={P.ink}>QUICK PICKS</text>
    </g>
  );
};

// ---------- eyewear store

// Eye-test corner: a letter chart on the wall and an exam chair.
export const EyeTestCorner: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <rect x={x} y={FLOOR - 620} width={190} height={250} rx={10} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
    {['E', 'F P', 'T O Z', 'L P E D', 'P E C F D'].map((r, i) => (
      <text key={i} x={x + 95} y={FLOOR - 560 + i * 44} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={46 - i * 8} letterSpacing={2} fill={P.ink}>{r}</text>
    ))}
    <g transform={`translate(${x + 230} 0)`}>
      <rect x={0} y={FLOOR - 250} width={120} height={150} rx={18} fill="#4B5D7C" />
      <rect x={-10} y={FLOOR - 110} width={150} height={40} rx={14} fill="#3E4E6A" />
      <rect x={60} y={FLOOR - 70} width={14} height={64} fill={P.steel} />
      <rect x={20} y={FLOOR - 10} width={94} height={10} rx={4} fill={P.inkSoft} />
    </g>
  </g>
);

// Pickup shelf: cubbies of order envelopes with name labels, under a sign.
export const PickupShelf: React.FC<{ x: number; width?: number }> = ({ x, width = 400 }) => {
  const top = FLOOR - 560, cols = 4, rows = 3, cw = width / cols, rh = 82;
  return (
    <g>
      <rect x={x - 10} y={top - 70} width={width + 20} height={56} rx={10} fill={P.ink} />
      <rect x={x + 10} y={top - 56} width={26} height={26} rx={6} fill={P.lime} />
      <text x={x + 48} y={top - 34} fontFamily="Bricolage Grotesque" fontWeight={720} fontSize={24} letterSpacing={2} fill={P.surface}>READY FOR PICKUP</text>
      <rect x={x - 10} y={top - 10} width={width + 20} height={rows * rh + 20} rx={8} fill="#D8CDBB" />
      {Array.from({ length: rows * cols }, (_, i) => {
        const cx = x + (i % cols) * cw, cy = top + Math.floor(i / cols) * rh;
        return (
          <g key={i}>
            <rect x={cx + 4} y={cy + 4} width={cw - 8} height={rh - 10} rx={4} fill="#EFE7DA" />
            {(i * 7) % 3 !== 0 ? <rect x={cx + 14} y={cy + 22} width={cw - 28} height={rh - 30} rx={3} fill={['#F5E6C8', '#E2D6C3', '#FFFFFF'][i % 3]} stroke="rgba(21,23,28,0.15)" strokeWidth={2} /> : null}
            {(i * 7) % 3 !== 0 ? <rect x={cx + 22} y={cy + 32} width={cw - 60} height={8} rx={3} fill={P.inkSoft} /> : null}
          </g>
        );
      })}
    </g>
  );
};

// Order desk: counter with order slips, a desk phone and a small POS.
export const OrderDesk: React.FC<{ x: number; width?: number }> = ({ x, width = 420 }) => {
  const top = FLOOR - 230;
  return (
    <g>
      <rect x={x} y={top} width={width} height={224} rx={14} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x - 10} y={top - 14} width={width + 20} height={22} rx={8} fill="#E3E1DA" stroke={P.borderStrong} strokeWidth={2} />
      <rect x={x + 30} y={top + 40} width={width - 60} height={56} rx={10} fill="#2F3A4A" />
      <rect x={x + 46} y={top + 60} width={30} height={14} rx={4} fill={P.lime} />
      {/* order slips */}
      {[0, 1, 2].map((i) => <rect key={i} x={x + 40 + i * 8} y={top - 28 - i * 4} width={86} height={14} rx={2} fill={['#FFFFFF', '#F5E6C8', '#FFFFFF'][i]} stroke="rgba(21,23,28,0.2)" strokeWidth={1.5} transform={`rotate(${-4 + i * 3} ${x + 80} ${top - 20})`} />)}
      {/* desk phone */}
      <g transform={`translate(${x + width - 120} ${top - 14})`}>
        <path d="M-40 0 L-30 -34 L40 -34 L50 0 Z" fill={P.ink} />
        <rect x={-36} y={-50} width={80} height={20} rx={10} fill="#2F3238" />
        <rect x={-10} y={-26} width={30} height={14} rx={3} fill="#9DB4CF" />
      </g>
      <Specs x={x + 170} y={top - 22} c="#8C6A4F" s={0.7} round />
    </g>
  );
};

// ---------- cash desk (brand-store billing counter at opening time)

// Round wall clock showing a fixed time ("10:02").
export const WallClock: React.FC<{ x: number; y: number; r?: number; time: string }> = ({ x, y, r = 56, time }) => {
  const [h, m] = time.split(':').map(Number);
  const ma = (m / 60) * 360, ha = ((h % 12) / 12) * 360 + (m / 60) * 30;
  const hand = (deg: number, len: number, w: number, c: string) => (
    <line x1={x} y1={y} x2={x + Math.sin((deg * Math.PI) / 180) * len} y2={y - Math.cos((deg * Math.PI) / 180) * len} stroke={c} strokeWidth={w} strokeLinecap="round" />
  );
  return (
    <g>
      <circle cx={x} cy={y} r={r + 8} fill={P.ink} />
      <circle cx={x} cy={y} r={r} fill={P.surface} />
      {Array.from({ length: 12 }, (_, i) => {
        const a = (i / 12) * Math.PI * 2;
        return <line key={i} x1={x + Math.sin(a) * (r - 6)} y1={y - Math.cos(a) * (r - 6)} x2={x + Math.sin(a) * (r - (i % 3 ? 12 : 18))} y2={y - Math.cos(a) * (r - (i % 3 ? 12 : 18))} stroke={P.inkSoft} strokeWidth={i % 3 ? 2 : 4} />;
      })}
      {hand(ha, r * 0.5, 7, P.ink)}
      {hand(ma, r * 0.78, 5, P.ink)}
      <circle cx={x} cy={y} r={6} fill={P.lime} stroke={P.ink} strokeWidth={2} />
    </g>
  );
};

// Wall shelf behind the counter: folded carry bags and gift boxes.
export const BagShelf: React.FC<{ x: number; width?: number }> = ({ x, width = 420 }) => {
  const y1 = FLOOR - 470, y2 = FLOOR - 300;
  return (
    <g>
      {[y1, y2].map((y, r) => (
        <g key={r}>
          <rect x={x} y={y} width={width} height={14} rx={4} fill="#D9CBB4" stroke="#BFAF94" strokeWidth={2} />
          {Array.from({ length: Math.floor((width - 20) / 70) }, (_, i) => {
            const bx = x + 16 + i * 70, c = r ? ['#E7DCC8', P.ink, '#C9785B', '#E7DCC8', '#9DB4CF'][i % 5] : ['#D9CBB4', '#F2F0EA', '#B9BBC2', '#D9CBB4', '#F2F0EA'][i % 5];
            return r ? (
              <g key={i}>
                <rect x={bx} y={y - 74} width={56} height={74} rx={4} fill={c} stroke="rgba(21,23,28,0.18)" strokeWidth={2} />
                <path d={`M${bx + 16} ${y - 74} q12 -18 24 0`} stroke={P.bag} strokeWidth={3} fill="none" />
              </g>
            ) : (
              <g key={i}>
                <rect x={bx} y={y - 52} width={58} height={52} rx={4} fill={c} stroke="rgba(21,23,28,0.18)" strokeWidth={2} />
                <rect x={bx + 24} y={y - 52} width={10} height={52} fill={i % 2 ? P.lime : '#C9785B'} opacity={0.8} />
              </g>
            );
          })}
        </g>
      ))}
    </g>
  );
};

// The cash desk: counter body, POS monitor, receipt printer (a slip rises
// from it while `print` > 0), card machine, UPI QR standee and a soundbox.
export const CashDesk: React.FC<{ x: number; width?: number; print?: number }> = ({ x, width = 660, print = 0 }) => {
  const top = FLOOR - 250;
  // customer end (left): card machine, QR standee, soundbox; then the printer
  // beside the cashier and the monitor at the far end, so the cashier stays visible
  const card = x + 20, qr = x + 90, sound = x + 160, prn = x + 280, mon = x + width - 130;
  return (
    <g>
      <rect x={x} y={top} width={width} height={244} rx={14} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x - 10} y={top - 14} width={width + 20} height={22} rx={8} fill="#E3E1DA" stroke={P.borderStrong} strokeWidth={2} />
      <rect x={x + 30} y={top + 44} width={width - 60} height={56} rx={10} fill={P.ink} />
      <rect x={x + 48} y={top + 64} width={30} height={14} rx={4} fill={P.lime} />
      <rect x={x + 92} y={top + 66} width={150} height={10} rx={4} fill="rgba(255,255,255,0.35)" />
      {/* card machine */}
      <g transform={`translate(${card} ${top - 14})`}>
        <rect x={0} y={-78} width={58} height={78} rx={10} fill={P.inkSoft} />
        <rect x={8} y={-70} width={42} height={26} rx={4} fill="#9DB4CF" />
        {[0, 1, 2].map((i) => <rect key={i} x={10 + i * 13} y={-36} width={9} height={9} rx={2} fill={P.surface} />)}
        {[0, 1, 2].map((i) => <rect key={i} x={10 + i * 13} y={-22} width={9} height={9} rx={2} fill={P.surface} />)}
      </g>
      {/* QR standee */}
      <g transform={`translate(${qr} ${top - 14})`}>
        <path d="M-6 0 L66 0 L60 -10 L0 -10 Z" fill={P.steel} />
        <rect x={2} y={-118} width={56} height={108} rx={6} fill={P.surface} stroke={P.ink} strokeWidth={3} />
        <rect x={2} y={-118} width={56} height={22} rx={6} fill={P.ink} />
        <text x={30} y={-101} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={15} fill={P.lime}>UPI</text>
        {[0, 1, 2, 3, 4].map((r) => [0, 1, 2, 3, 4].map((c) => ((r * 7 + c * 3) % 5 < 3 || (r < 2 && c < 2) ? <rect key={`${r}${c}`} x={10 + c * 8.4} y={-88 + r * 8.4} width={7.6} height={7.6} fill={P.ink} /> : null)))}
        <rect x={10} y={-34} width={40} height={8} rx={3} fill={P.borderStrong} />
      </g>
      {/* soundbox */}
      <g transform={`translate(${sound} ${top - 14})`}>
        <rect x={0} y={-54} width={64} height={54} rx={14} fill="#3A3D45" />
        {[0, 1, 2].map((r) => [0, 1, 2, 3].map((c) => <circle key={`${r}${c}`} cx={14 + c * 12} cy={-40 + r * 11} r={3} fill="#8E9098" />))}
        <circle cx={56} cy={-46} r={4} fill={P.lime} />
      </g>
      {/* monitor */}
      <g transform={`translate(${mon} ${top - 14})`}>
        <rect x={-8} y={-70} width={16} height={70} fill={P.steel} />
        <rect x={-110} y={-200} width={220} height={140} rx={12} fill={P.ink} />
        <rect x={-98} y={-188} width={196} height={116} rx={6} fill="#2F3A4A" />
        <rect x={-84} y={-172} width={90} height={12} rx={4} fill={P.lime} />
        {[0, 1, 2].map((i) => <rect key={i} x={-84} y={-150 + i * 22} width={150 - i * 30} height={9} rx={4} fill="rgba(255,255,255,0.35)" />)}
      </g>
      {/* receipt printer */}
      <g transform={`translate(${prn} ${top - 14})`}>
        {print > 0 ? (
          <g>
            <rect x={-30} y={-70 - 130 * print} width={60} height={130 * print} fill={P.surface} stroke={P.borderStrong} strokeWidth={2} />
            {[0, 1, 2, 3].map((i) => (-70 - 130 * print + 18 + i * 22 < -78 ? <rect key={i} x={-20} y={-70 - 130 * print + 14 + i * 22} width={i === 3 ? 26 : 40} height={6} rx={2} fill={P.inkSoft} /> : null))}
          </g>
        ) : null}
        <path d="M-50 0 L50 0 L46 -62 Q46 -76 32 -76 L-32 -76 Q-46 -76 -46 -62 Z" fill="#2F3238" />
        <rect x={-34} y={-74} width={68} height={6} rx={3} fill="#15171C" />
        <circle cx={34} cy={-20} r={5} fill={P.lime} />
      </g>
    </g>
  );
};

// Warning pills on the cash desk: pill centre and the device it points at.
export const cashDeskSpots = (x: number) => ({
  card: { x: x + 120, y: 330, ax: x + 49, ay: FLOOR - 340 },
  printer: { x: x + 280, y: 250, ax: x + 280, ay: FLOOR - 350 },
  drawer: { x: x + 380, y: FLOOR - 170 },
});

// Red warning pill with an exclamation badge, popping in with `p`.
export const AlertPill: React.FC<{ x: number; y: number; text: string; p: number; ax?: number; ay?: number }> = ({ x, y, text, p, ax, ay }) => {
  const w = 60 + text.length * 17;
  return (
    <g opacity={Math.min(1, p * 1.6)}>
      {ax !== undefined && ay !== undefined ? (
        <g>
          <line x1={x} y1={y} x2={x + (ax - x) * Math.min(1, p)} y2={y + (ay - y) * Math.min(1, p)} stroke="#E5484D" strokeWidth={4} strokeDasharray="10 7" />
          <circle cx={ax} cy={ay} r={10} fill="#E5484D" stroke={P.surface} strokeWidth={3} opacity={p > 0.9 ? 1 : 0} />
        </g>
      ) : null}
    <g transform={`translate(${x} ${y}) scale(${0.6 + 0.4 * p})`}>
      <rect x={-w / 2} y={-30} width={w} height={60} rx={30} fill="#E5484D" stroke={P.ink} strokeWidth={3} />
      <circle cx={-w / 2 + 30} cy={0} r={17} fill={P.surface} />
      <text x={-w / 2 + 30} y={9} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={850} fontSize={26} fill="#E5484D">!</text>
      <text x={-w / 2 + 56} y={10} fontFamily="Bricolage Grotesque" fontWeight={760} fontSize={28} fill={P.surface}>{text}</text>
    </g>
    </g>
  );
};

// ---------- scan lane (hypermarket checkout seen from the side)

// Checkout counter: conveyor belt with groceries, flatbed scanner and tower,
// POS monitor, then the bagging shelf. A lane pole with a lit number stands
// at the belt end.
export const ScanCounter: React.FC<{ x: number; width?: number; n?: number }> = ({ x, width = 980, n = 4 }) => {
  const top = FLOOR - 250;
  const scan = x + 450, mon = x + 660;
  return (
    <g>
      {/* lane pole */}
      <rect x={x - 16} y={FLOOR - 580} width={12} height={340} fill={P.steel} />
      <rect x={x - 56} y={FLOOR - 650} width={92} height={92} rx={14} fill={P.lime} stroke={P.ink} strokeWidth={5} />
      <text x={x - 10} y={FLOOR - 585} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={820} fontSize={60} fill={P.ink}>{n}</text>
      <rect x={x} y={top} width={width} height={244} rx={14} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      <rect x={x + 24} y={top + 44} width={width - 48} height={12} rx={5} fill={P.lime} opacity={0.85} />
      {/* belt with groceries */}
      <rect x={x - 6} y={top - 18} width={440} height={24} rx={10} fill="#2F3238" />
      {Array.from({ length: 16 }, (_, i) => <rect key={i} x={x + 6 + i * 26} y={top - 14} width={3} height={16} fill="#4A4D55" />)}
      <g>
        <rect x={x + 40} y={top - 128} width={70} height={110} rx={4} fill="#E9B949" stroke="rgba(21,23,28,0.2)" strokeWidth={2} />
        <rect x={x + 50} y={top - 112} width={50} height={22} rx={3} fill="#C9785B" />
        {[0, 1].map((i) => (
          <g key={i}>
            <rect x={x + 140 + i * 40} y={top - 100} width={30} height={82} rx={10} fill={i ? '#9DB4CF' : '#B9D3C2'} />
            <rect x={x + 147 + i * 40} y={top - 116} width={16} height={18} rx={4} fill={P.ink} />
          </g>
        ))}
        <rect x={x + 240} y={top - 54} width={90} height={36} rx={6} fill="#B07D56" />
        <rect x={x + 252} y={top - 46} width={36} height={12} rx={3} fill="#F2E6CF" />
        <path d={`M${x + 350} ${top - 18} L${x + 356} ${top - 82} L${x + 414} ${top - 82} L${x + 420} ${top - 18} Z`} fill="#D9A3A3" />
      </g>
      <rect x={x + 434} y={top - 30} width={8} height={30} rx={3} fill={P.inkSoft} />
      {/* flatbed scanner + tower */}
      <rect x={scan} y={top - 16} width={130} height={20} rx={6} fill="#24262B" />
      <rect x={scan + 18} y={top - 14} width={94} height={8} rx={3} fill="#E5484D" opacity={0.7} />
      <rect x={scan + 100} y={top - 120} width={36} height={106} rx={8} fill="#3A3D45" />
      <rect x={scan + 106} y={top - 104} width={24} height={50} rx={5} fill="#E5484D" opacity={0.55} />
      {/* POS monitor + customer display */}
      <g transform={`translate(${mon} ${top - 14})`}>
        <rect x={-6} y={-58} width={12} height={58} fill={P.steel} />
        <rect x={-74} y={-170} width={148} height={114} rx={10} fill={P.ink} />
        <rect x={-64} y={-160} width={128} height={94} rx={5} fill="#2F3A4A" />
        <rect x={-54} y={-150} width={60} height={10} rx={4} fill={P.lime} />
        {[0, 1, 2].map((i) => <rect key={i} x={-54} y={-132 + i * 18} width={100 - i * 22} height={8} rx={3} fill="rgba(255,255,255,0.35)" />)}
      </g>
      {/* bagging shelf */}
      <rect x={x + 740} y={top - 10} width={width - 760} height={10} rx={4} fill="#C9CBD1" />
      <g transform={`translate(${x + 800} ${top - 10})`}>
        <path d="M0 0 L8 -96 L92 -96 L100 0 Z" fill="#EFE6D3" stroke="#BFAF94" strokeWidth={2} />
        <path d="M24 -96 q26 -30 52 0" stroke={P.bag} strokeWidth={4} fill="none" />
        <rect x={20} y={-118} width={34} height={30} rx={4} fill="#9DB4CF" />
      </g>
    </g>
  );
};

// Shopping trolley with groceries in the basket and, if `lower`, a water
// pack and an atta bag on the bottom tray. `ring` (0..1) circles that tray.
export const LoadedTrolley: React.FC<{ x: number; lower?: boolean; ring?: number; flip?: boolean }> = ({ x, lower = true, ring = 0, flip = false }) => (
  <g transform={flip ? `translate(${2 * x + 270} 0) scale(-1 1)` : undefined}>
    {/* basket contents */}
    <rect x={x + 44} y={FLOOR - 262} width={46} height={66} rx={4} fill="#E9B949" />
    <rect x={x + 94} y={FLOOR - 250} width={40} height={54} rx={4} fill="#9DB4CF" />
    <rect x={x + 138} y={FLOOR - 244} width={58} height={48} rx={6} fill="#B9D3C2" />
    <rect x={x + 160} y={FLOOR - 272} width={18} height={30} rx={6} fill="#C9785B" />
    {lower ? (
      <g>
        {/* water 6-pack */}
        <rect x={x + 62} y={FLOOR - 124} width={86} height={50} rx={8} fill="#CFE6F2" stroke="#8FB7CC" strokeWidth={2} />
        {[0, 1, 2].map((i) => <rect key={i} x={x + 70 + i * 26} y={FLOOR - 134} width={18} height={12} rx={4} fill="#4C8DF6" />)}
        {/* atta bag */}
        <path d={`M${x + 156} ${FLOOR - 74} L${x + 160} ${FLOOR - 128} Q${x + 192} ${FLOOR - 140} ${x + 226} ${FLOOR - 128} L${x + 230} ${FLOOR - 74} Z`} fill="#EFE2C2" stroke="#C9B27A" strokeWidth={2} />
        <rect x={x + 168} y={FLOOR - 112} width={52} height={18} rx={3} fill="#C9785B" />
        <text x={x + 194} y={FLOOR - 98} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={13} fill={P.surface} transform={flip ? `translate(${2 * (x + 194)} 0) scale(-1 1)` : undefined}>ATTA</text>
      </g>
    ) : null}
    <g stroke={P.steel} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" fill="none">
      <path d={`M${x} ${FLOOR - 230} L${x + 30} ${FLOOR - 230} L${x + 60} ${FLOOR - 70} L${x + 240} ${FLOOR - 70} L${x + 270} ${FLOOR - 200} L${x + 40} ${FLOOR - 200}`} />
      <path d={`M${x + 50} ${FLOOR - 150} L${x + 255} ${FLOOR - 150} M${x + 110} ${FLOOR - 200} L${x + 100} ${FLOOR - 70} M${x + 180} ${FLOOR - 200} L${x + 175} ${FLOOR - 70}`} strokeWidth={5} />
    </g>
    <circle cx={x + 80} cy={FLOOR - 26} r={18} fill={P.inkSoft} />
    <circle cx={x + 225} cy={FLOOR - 26} r={18} fill={P.inkSoft} />
    {ring > 0 ? <ellipse cx={x + 148} cy={FLOOR - 104} rx={118} ry={58} fill="none" stroke={P.lime} strokeWidth={9} strokeDasharray="20 12" opacity={Math.min(1, ring)} /> : null}
  </g>
);

// ---------- gadget store (headphones and accessories)

// Pegboard wall of headphones with small price tags.
export const HeadphoneWall: React.FC<{ x: number; width?: number }> = ({ x, width = 400 }) => {
  const top = FLOOR - 600;
  const cols = Math.floor((width - 40) / 92);
  const colors = ['#15171C', '#C9785B', '#9DB4CF', '#F2F0EA', '#4B5D7C', '#C5F82A'];
  return (
    <g>
      <rect x={x} y={top} width={width} height={440} rx={12} fill="#E4E7EC" />
      {Array.from({ length: 10 }, (_, r) => Array.from({ length: Math.floor(width / 26) }, (_, c) => <circle key={`${r}${c}`} cx={x + 14 + c * 26} cy={top + 16 + r * 44} r={3} fill="#C9CDD4" />))}
      {[0, 1, 2].map((r) => Array.from({ length: cols }, (_, c) => {
        const hx = x + 40 + c * 92, hy = top + 50 + r * 140, col = colors[(r * 3 + c) % colors.length];
        return (
          <g key={`${r}${c}`}>
            <line x1={hx + 28} y1={hy - 26} x2={hx + 28} y2={hy - 6} stroke={P.steel} strokeWidth={4} />
            <path d={`M${hx} ${hy + 44} Q${hx} ${hy} ${hx + 28} ${hy} Q${hx + 56} ${hy} ${hx + 56} ${hy + 44}`} stroke={col === '#F2F0EA' ? '#B9BBC2' : col} strokeWidth={9} fill="none" strokeLinecap="round" />
            <rect x={hx - 10} y={hy + 34} width={20} height={34} rx={9} fill={col} stroke="rgba(21,23,28,0.2)" strokeWidth={2} />
            <rect x={hx + 46} y={hy + 34} width={20} height={34} rx={9} fill={col} stroke="rgba(21,23,28,0.2)" strokeWidth={2} />
            <rect x={hx + 8} y={hy + 80} width={40} height={18} rx={3} fill={P.lime} />
          </g>
        );
      }))}
      <rect x={x - 10} y={FLOOR - 160} width={width + 20} height={150} rx={10} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} />
      {Array.from({ length: Math.floor(width / 70) }, (_, i) => <rect key={i} x={x + 16 + i * 70} y={FLOOR - 196} width={52} height={36} rx={5} fill={['#2F3A4A', '#C9785B', '#E9E9E3'][i % 3]} />)}
    </g>
  );
};

// ---------- homeware store (home & kitchen): crockery wall, pendant lamps, till desk

// Wooden shelf unit with plates on rails, stacked bowls and mugs, lime shelf
// tags, and a closed cabinet below.
export const CrockeryWall: React.FC<{ x: number; width?: number }> = ({ x, width = 560 }) => {
  const top = FLOOR - 640;
  const shelves = [top + 150, top + 300, top + 450];
  const tones = ['#F2F0EA', '#C9D8CF', '#E7C9B5', '#9DB4CF', '#F2F0EA', '#D9CBB4'];
  return (
    <g>
      <rect x={x} y={top} width={width} height={480} rx={10} fill="#E6D8C3" stroke="#CDBA9C" strokeWidth={3} />
      <rect x={x + 14} y={top + 14} width={width - 28} height={452} rx={6} fill="#F1E8DA" />
      {shelves.map((sy, s) => (
        <g key={s}>
          <rect x={x + 8} y={sy} width={width - 16} height={14} rx={3} fill="#CDBA9C" />
          {s === 0 ? Array.from({ length: Math.floor((width - 60) / 64) }, (_, i) => {
            const cx = x + 52 + i * 64, col = tones[i % tones.length];
            return (
              <g key={i}>
                <circle cx={cx} cy={sy - 52} r={46} fill={col} stroke="rgba(21,23,28,0.18)" strokeWidth={2.5} />
                <circle cx={cx} cy={sy - 52} r={30} fill="none" stroke="rgba(21,23,28,0.12)" strokeWidth={2.5} />
                <rect x={cx - 46} y={sy - 10} width={92} height={10} rx={3} fill="#B9A585" />
              </g>
            );
          }) : null}
          {s === 1 ? Array.from({ length: Math.floor((width - 60) / 120) }, (_, i) => {
            const bx = x + 50 + i * 120, col = tones[(i + 2) % tones.length];
            return (
              <g key={i}>
                {[0, 1, 2].map((q) => <path key={q} d={`M${bx - 4} ${sy - 18 - q * 26} Q${bx + 46} ${sy + 14 - q * 26} ${bx + 96} ${sy - 18 - q * 26} Z`} fill={col} stroke="rgba(21,23,28,0.18)" strokeWidth={2.5} />)}
              </g>
            );
          }) : null}
          {s === 2 ? Array.from({ length: Math.floor((width - 60) / 84) }, (_, i) => {
            const mx = x + 44 + i * 84, col = tones[(i + 1) % tones.length];
            return (
              <g key={i}>
                <rect x={mx} y={sy - 66} width={50} height={66} rx={8} fill={col} stroke="rgba(21,23,28,0.18)" strokeWidth={2.5} />
                <path d={`M${mx + 50} ${sy - 54} q22 0 22 20 q0 20 -22 20`} fill="none" stroke={col === '#F2F0EA' ? '#C9CBD1' : col} strokeWidth={7} />
              </g>
            );
          }) : null}
          <rect x={x + width / 2 - 26} y={sy + 16} width={52} height={20} rx={4} fill={P.lime} />
        </g>
      ))}
      <rect x={x - 6} y={FLOOR - 160} width={width + 12} height={154} rx={10} fill="#E6D8C3" stroke="#CDBA9C" strokeWidth={3} />
      {[0, 1, 2].map((i) => <rect key={i} x={x + 14 + i * ((width - 16) / 3)} y={FLOOR - 146} width={(width - 16) / 3 - 14} height={126} rx={6} fill="#EFE4D3" stroke="#D8C6AA" strokeWidth={2} />)}
      {[0, 1, 2].map((i) => <rect key={i} x={x + (i + 0.5) * ((width - 16) / 3) - 12} y={FLOOR - 90} width={24} height={6} rx={3} fill="#B9A585" />)}
    </g>
  );
};

export const PendantLamp: React.FC<{ x: number; drop?: number }> = ({ x, drop = 200 }) => (
  <g>
    <line x1={x} y1={0} x2={x} y2={drop} stroke={P.inkSoft} strokeWidth={3} />
    <path d={`M${x - 46} ${drop + 58} L${x - 18} ${drop} L${x + 18} ${drop} L${x + 46} ${drop + 58} Z`} fill={P.ink} />
    <ellipse cx={x} cy={drop + 58} rx={46} ry={8} fill="#F6E7B8" />
  </g>
);

// A note lying in the change tray (front view, slightly tilted so it reads).
const TRAY_NOTE: Record<string, string> = { '₹500': '#B9B4A7', '₹200': '#E9B949', '₹100': '#A99BD3', '₹50': '#7CC4D6', '₹20': '#C9D46A', '₹10': '#B07D56' };

// Till desk: wooden front, the change tray on the cashier's side (in view of
// both, under the cashier's hand), a pole display facing the customer (bill / tender / change) and the
// cashier's POS monitor at the far end. `tray` lists what lies in the
// tray; `pole` is the text on the customer display.
export const TillDesk: React.FC<{ x: number; width?: number; tray?: string[]; pole?: string }> = ({ x, width = 680, tray = [], pole }) => {
  const top = FLOOR - 250;
  const tx = x + 330, px = x + 190, mon = x + width - 70;
  return (
    <g>
      <rect x={x} y={top} width={width} height={244} rx={12} fill="#D9C3A2" stroke="#BFA47E" strokeWidth={3} />
      {Array.from({ length: Math.floor(width / 40) }, (_, i) => <rect key={i} x={x + 12 + i * 40} y={top + 16} width={28} height={206} rx={6} fill="#E4D1B3" />)}
      <rect x={x - 12} y={top - 16} width={width + 24} height={24} rx={8} fill="#5B4A3A" />
      {/* change tray, customer end */}
      <g transform={`translate(${tx} ${top - 16})`}>
        <path d="M0 0 L150 0 L140 -34 L10 -34 Z" fill="#3A3D45" />
        <rect x={6} y={-6} width={138} height={6} rx={2} fill="#2B2E35" />
        {tray.map((d, i) => {
          const coin = !(d in TRAY_NOTE); // ₹1 / ₹2 / ₹5 or a 'coin' entry
          const nx = 18 + i * 34;
          return coin ? (
            <g key={i}><circle cx={nx + 14} cy={-20} r={13} fill="#C9CBD1" stroke="rgba(21,23,28,0.3)" strokeWidth={2} /></g>
          ) : (
            <g key={i} transform={`translate(${nx} -30) rotate(${-8 + (i % 3) * 6})`}>
              <rect x={0} y={-26} width={66} height={32} rx={4} fill={TRAY_NOTE[d] ?? '#C9CBD1'} stroke="rgba(21,23,28,0.3)" strokeWidth={2} />
              <text x={33} y={-4} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={800} fontSize={17} fill={P.ink}>{d}</text>
            </g>
          );
        })}
      </g>
      {/* customer pole display */}
      <g transform={`translate(${px} ${top - 16})`}>
        <rect x={-6} y={-150} width={12} height={150} fill={P.steel} />
        <rect x={-30} y={-6} width={60} height={8} rx={3} fill={P.steel} />
        <rect x={-92} y={-214} width={184} height={74} rx={10} fill={P.ink} />
        <rect x={-82} y={-204} width={164} height={54} rx={5} fill="#15241A" />
        {pole ? <text x={0} y={-166} textAnchor="middle" fontFamily="ui-monospace, Menlo, monospace" fontWeight={700} fontSize={pole.length > 11 ? 20 : 26} fill="#7CF29A">{pole}</text> : null}
      </g>
      {/* cashier's POS monitor (back to the customer) */}
      <g transform={`translate(${mon} ${top - 16})`}>
        <rect x={-8} y={-60} width={16} height={60} fill={P.steel} />
        <rect x={-96} y={-190} width={192} height={132} rx={12} fill="#2F3238" />
        <rect x={-30} y={-8} width={60} height={8} rx={3} fill={P.steel} />
      </g>
    </g>
  );
};

// ---------- sale floor (apparel store during a sale): tee table with an offer standee, counter with a customer display

const TEES = ['#F2F0EA', '#4B5D7C', '#C9785B', '#8FA89A', '#2F3238', '#D9A441', '#B4677A', '#9DB4CF'];

// Folded tee stack (front view), used on the table and on the counter.
const TeeStack: React.FC<{ x: number; y: number; n: number; seed?: number; w?: number }> = ({ x, y, n, seed = 0, w = 96 }) => (
  <g>
    {Array.from({ length: n }, (_, k) => {
      const c = TEES[(seed + k * 3) % TEES.length];
      return (
        <g key={k}>
          <rect x={x} y={y - 20 - k * 20} width={w} height={20} rx={5} fill={c} stroke="rgba(21,23,28,0.16)" strokeWidth={2} />
          <path d={`M${x + w / 2 - 12} ${y - 20 - k * 20} q12 9 24 0`} stroke="rgba(21,23,28,0.18)" strokeWidth={2} fill="none" />
        </g>
      );
    })}
  </g>
);

// Display table of folded tees with an acrylic offer standee in the middle.
export const TeeTable: React.FC<{ x: number; width?: number; offer?: string; sub?: string }> = ({ x, width = 380, offer = 'BUY 2 GET 1', sub = 'Select styles' }) => {
  const top = FLOOR - 230;
  const sw = 210, sx = x + width / 2 - sw / 2;
  return (
    <g>
      <rect x={x} y={top} width={width} height={22} rx={6} fill="#E6D8C3" stroke="#CDBA9C" strokeWidth={3} />
      <rect x={x + 18} y={top + 22} width={16} height={208} fill="#BFA47E" />
      <rect x={x + width - 34} y={top + 22} width={16} height={208} fill="#BFA47E" />
      <rect x={x + 40} y={top + 120} width={width - 80} height={14} rx={4} fill="#CDBA9C" />
      <TeeStack x={x + 14} y={top} n={4} seed={0} w={80} />
      <TeeStack x={x + width - 94} y={top} n={3} seed={2} w={80} />
      <TeeStack x={x + 40} y={top + 120} n={3} seed={5} w={86} />
      <TeeStack x={x + width - 126} y={top + 120} n={3} seed={1} w={86} />
      {/* acrylic standee */}
      <g>
        <rect x={sx + 20} y={top - 12} width={sw - 40} height={12} rx={3} fill="#C9CBD1" />
        <rect x={sx} y={top - 176} width={sw} height={166} rx={10} fill={P.surface} stroke={P.ink} strokeWidth={4} />
        <rect x={sx} y={top - 176} width={sw} height={38} rx={10} fill={P.ink} />
        <rect x={sx} y={top - 150} width={sw} height={12} fill={P.ink} />
        <text x={sx + sw / 2} y={top - 149} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={760} fontSize={22} letterSpacing={3} fill={P.surface}>OFFER</text>
        <text x={sx + sw / 2} y={top - 86} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={850} fontSize={offer.length > 11 ? 30 : 36} letterSpacing={-0.5} fill={P.ink}>{offer}</text>
        <rect x={sx + 26} y={top - 70} width={sw - 52} height={6} rx={3} fill={P.lime} />
        <text x={sx + sw / 2} y={top - 34} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={650} fontSize={19} fill={P.inkSoft}>{sub}</text>
      </g>
    </g>
  );
};

export type SaleScreen = { lines?: string[]; total?: string; save?: string };

// Sale counter: laminate front, a customer display on a stand at the
// customer's end (lines, total, a lime savings pill), card machine, the
// customer's folded tees, and the cashier's POS monitor (back to the
// customer) at the far end.
export const SaleCounter: React.FC<{ x: number; width?: number; screen?: SaleScreen; items?: number }> = ({ x, width = 600, screen, items = 0 }) => {
  const top = FLOOR - 250;
  const dx = x + 120, mon = x + width - 80;
  return (
    <g>
      <rect x={x} y={top} width={width} height={244} rx={12} fill="#EDE6DC" stroke="#CDBFAE" strokeWidth={3} />
      {Array.from({ length: Math.floor((width - 24) / 48) }, (_, i) => <rect key={i} x={x + 16 + i * 48} y={top + 18} width={34} height={204} rx={6} fill="#F4EEE6" />)}
      <rect x={x - 12} y={top - 16} width={width + 24} height={24} rx={8} fill="#2F3238" />
      <rect x={x + width - 150} y={top + 30} width={110} height={8} rx={4} fill={P.lime} />
      {/* folded tees on the counter */}
      {items > 0 ? <TeeStack x={x + 250} y={top - 16} n={items} seed={1} w={104} /> : null}
      {/* card machine lying on the counter */}
      <g transform={`translate(${x + 400} ${top - 16})`}>
        <path d="M0 0 L70 0 L64 -30 L6 -30 Z" fill={P.inkSoft} />
        <rect x={14} y={-27} width={42} height={12} rx={3} fill="#9DB4CF" />
      </g>
      {/* customer display */}
      <g transform={`translate(${dx} ${top - 16})`}>
        <rect x={-7} y={-96} width={14} height={96} fill={P.steel} />
        <rect x={-36} y={-6} width={72} height={8} rx={3} fill={P.steel} />
        <rect x={-136} y={-304} width={272} height={212} rx={14} fill={P.ink} />
        <rect x={-126} y={-294} width={252} height={192} rx={8} fill="#1E2530" />
        {screen ? (
          <g fontFamily="Bricolage Grotesque">
            {(screen.lines ?? []).slice(0, 3).map((l, i) => (
              <text key={i} x={-110} y={-264 + i * 25} fontWeight={650} fontSize={20} fill="#B9C3D3">{l}</text>
            ))}
            {screen.total ? <line x1={-110} y1={-194} x2={110} y2={-194} stroke="#3A4558" strokeWidth={2} /> : null}
            {screen.total ? <text x={-110} y={-160} fontWeight={820} fontSize={30} fill={P.surface}>{screen.total}</text> : null}
            {screen.save ? (
              <g>
                <rect x={-112} y={-148} width={224} height={34} rx={17} fill={P.lime} />
                <text x={0} y={-123} textAnchor="middle" fontWeight={820} fontSize={21} fill={P.ink}>{screen.save}</text>
              </g>
            ) : null}
          </g>
        ) : (
          <text x={0} y={-190} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={700} fontSize={24} fill="#8E9AAD">Welcome</text>
        )}
      </g>
      {/* cashier's POS monitor (back to the customer) */}
      <g transform={`translate(${mon} ${top - 16})`}>
        <rect x={-8} y={-60} width={16} height={60} fill={P.steel} />
        <rect x={-96} y={-190} width={192} height={132} rx={12} fill="#2F3238" />
        <rect x={-30} y={-8} width={60} height={8} rx={3} fill={P.steel} />
      </g>
    </g>
  );
};

// A shop seen from the mall corridor at night: dark fascia, the glass front
// (lit inside until `lights` drops to 0), a rolling shutter that comes down
// to `shutter` (0 up, 1 shut) with slats and a bottom bar, and a padlock that
// snaps on at the foot of the shutter with `padlock` (0..1).
export const ShopFront: React.FC<{ x: number; width: number; shutter: number; lights: number; padlock: number }> = ({ x, width, shutter, lights, padlock }) => {
  const top = FLOOR - 640;
  const gx = x + 34, gw = width - 68;
  const y0 = top + 128;
  const H = FLOOR - 14 - y0;
  const sy = y0 + H * shutter;
  const slats = Math.max(0, Math.floor((sy - y0) / 22));
  const lit = P.wood;
  return (
    <g>
      {/* corridor ceiling lights pooling on the floor */}
      {[x - 160, x + width / 2, x + width + 160].map((cx, i) => (
        <ellipse key={i} cx={cx} cy={FLOOR + 90} rx={220} ry={46} fill="#FFFFFF" opacity={0.05 + 0.05 * lights} />
      ))}
      {/* pillars and fascia */}
      <rect x={x} y={top} width={34} height={640 - 14} fill="#2A2D34" />
      <rect x={x + width - 34} y={top} width={34} height={640 - 14} fill="#2A2D34" />
      <rect x={x} y={top} width={width} height={92} rx={6} fill={P.ink} />
      <rect x={x + 40} y={top + 34} width={24} height={24} rx={6} fill={lights > 0.5 ? P.lime : '#4A4D55'} />
      <rect x={x + 80} y={top + 38} width={220} height={16} rx={8} fill={lights > 0.5 ? '#5A5D66' : '#33363D'} />
      {/* glass front: lit interior fades to dark */}
      <rect x={gx} y={top + 92} width={gw} height={640 - 14 - 92} fill="#1B1D23" />
      <g opacity={lights}>
        <rect x={gx} y={top + 92} width={gw} height={640 - 14 - 92} fill="#F4EEDF" />
        <rect x={gx} y={FLOOR - 120} width={gw} height={106} fill="#E6DCC8" />
      </g>
      {/* racks inside, readable lit or dark */}
      {Array.from({ length: Math.floor(gw / 70) }, (_, i) => {
        const cx = gx + 50 + i * 70;
        const col = [P.denim[1], P.garment[0], P.garment[4], P.denim[3], P.garment[1], P.garment[5]][i % 6];
        return (
          <path key={i} d={`M${cx - 26} ${top + 250} L${cx} ${top + 232} L${cx + 26} ${top + 250} L${cx + 22} ${top + 440} L${cx - 22} ${top + 440} Z`}
            fill={col} opacity={0.25 + 0.65 * lights} />
        );
      })}
      <line x1={gx} y1={top + 226} x2={gx + gw} y2={top + 226} stroke={P.steel} strokeWidth={6} opacity={0.3 + 0.6 * lights} />
      <line x1={x + width / 2} y1={top + 92} x2={x + width / 2} y2={FLOOR - 14} stroke="#2A2D34" strokeWidth={8} />
      {/* shutter box */}
      <rect x={gx - 8} y={top + 92} width={gw + 16} height={36} rx={6} fill="#6C6F78" />
      <rect x={gx - 8} y={top + 122} width={gw + 16} height={6} fill="#4E5159" />
      {/* the shutter itself */}
      {sy > y0 + 2 ? (
        <g>
          <rect x={gx} y={y0} width={gw} height={sy - y0} fill="#A4A7AE" />
          {Array.from({ length: slats }, (_, i) => (
            <line key={i} x1={gx} y1={y0 + 11 + i * 22} x2={gx + gw} y2={y0 + 11 + i * 22} stroke="#878A92" strokeWidth={3} />
          ))}
          <rect x={gx} y={sy - 20} width={gw} height={20} fill="#5C5F67" />
          <rect x={gx + gw * 0.3 - 30} y={sy - 14} width={60} height={8} rx={4} fill="#2E3036" />
          <rect x={gx + gw * 0.7 - 30} y={sy - 14} width={60} height={8} rx={4} fill="#2E3036" />
        </g>
      ) : null}
      {/* shutter guide rails */}
      <rect x={gx - 8} y={y0} width={10} height={H} fill="#5C5F67" />
      <rect x={gx + gw - 2} y={y0} width={10} height={H} fill="#5C5F67" />
      {padlock > 0 ? (
        <g transform={`translate(${x + width / 2} ${FLOOR - 30}) scale(${0.6 + 0.4 * padlock})`} opacity={Math.min(1, padlock * 1.6)}>
          <path d="M-16 -22 V-36 a16 16 0 0 1 32 0 V-22" fill="none" stroke="#C9CBD1" strokeWidth={8} />
          <rect x={-26} y={-24} width={52} height={42} rx={8} fill={P.ink} />
          <circle cx={0} cy={-6} r={6} fill={P.lime} />
        </g>
      ) : null}
    </g>
  );
};

// The store's backroom receiving bay: a roller door open to the service lane
// (the vendor's van backed up to it), the delivered cartons stacked on the
// floor (`cartons`, taped, one can be `torn`), a receiving table with a
// clipboard and, with `open`, a cut-open carton of folded garments, and steel
// racks of stock along the right wall.
export const Backroom: React.FC<{ x: number; width: number; cartons: number; open: boolean; torn: boolean; layer: 'back' | 'front'; kind?: 'apparel' | 'appliance' | 'footwear'; messy?: number; labels?: boolean }> = ({ x, width, cartons, open, torn, layer, kind = 'apparel', messy = 0, labels = false }) => {
  const app = kind === 'appliance';
  const shoe = kind === 'footwear';
  const top = FLOOR - 620;
  const box = (bx: number, by: number, w: number, h: number, k: number, rip = false) => app ? (
    <g key={k}>
      <rect x={bx} y={by} width={w} height={h} rx={4} fill="#F4F2EE" stroke="#C9C6BF" strokeWidth={3} />
      <rect x={bx} y={by + h * 0.62} width={w} height={h * 0.2} fill="#3F6FB5" />
      <g transform={`translate(${bx + 14} ${by + 12})`}>
        <rect x={6} y={18} width={26} height={30} rx={5} fill="#3F6FB5" />
        <path d="M8 18 L12 4 L28 4 L30 18 Z" fill="#9DB6DA" />
        <rect x={10} y={46} width={18} height={6} rx={2} fill="#2D4F82" />
      </g>
      <rect x={bx + w - 54} y={by + 14} width={40} height={10} rx={3} fill="#C9C6BF" />
      {rip ? (
        <g>
          <path d={`M${bx + w - 46} ${by - 1} L${bx + w + 1} ${by - 1} L${bx + w + 1} ${by + 44} Z`} fill="#ECE8E0" />
          <path d={`M${bx + w - 46} ${by} L${bx + w - 18} ${by + 22} L${bx + w} ${by + 44}`} fill="none" stroke="#8C8778" strokeWidth={4} strokeLinejoin="round" />
          <path d={`M${bx + w - 30} ${by + 14} l10 4 M${bx + w - 14} ${by + 28} l8 -2`} stroke="#8C8778" strokeWidth={3} strokeLinecap="round" />
        </g>
      ) : null}
    </g>
  ) : (
    <g key={k}>
      <rect x={bx} y={by} width={w} height={h} rx={4} fill="#C9A77C" stroke="#A88A62" strokeWidth={3} />
      <rect x={bx + w / 2 - 9} y={by} width={18} height={h} fill="#E2CDA8" opacity={0.9} />
      <rect x={bx + 12} y={by + h - 30} width={w * 0.34} height={16} rx={3} fill="#FFFFFF" opacity={0.85} />
      {rip ? <path d={`M${bx + w * 0.62} ${by + 6} l14 22 l-10 14 l16 20`} fill="none" stroke="#6B4E34" strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" /> : null}
    </g>
  );
  // floor stack: rows of 3 boxes from the floor up
  const stack: React.ReactNode[] = [];
  const bw = 120, bh = 96, sx = x + 600;
  for (let i = 0; i < cartons; i++) {
    const row = Math.floor(i / 3), col = i % 3;
    stack.push(box(sx + col * (bw + 6) + (row % 2) * 30, FLOOR - 14 - (row + 1) * (bh + 4), bw, bh, i, torn && i === 1));
  }
  const rackX = x + width - 600;
  if (layer === 'front') return (
    <g>
      {open ? (
        <g>
          <rect x={x + 1020} y={FLOOR - 300} width={150} height={74} rx={4} fill={app ? '#F4F2EE' : '#C9A77C'} stroke={app ? '#C9C6BF' : '#A88A62'} strokeWidth={3} />
          <path d={`M${x + 1020} ${FLOOR - 300} l-30 -40 l40 0 Z`} fill="#D8C3A0" />
          <path d={`M${x + 1170} ${FLOOR - 300} l30 -40 l-40 0 Z`} fill="#D8C3A0" />
          {app ? (
            <g transform={`translate(${x + 1070} ${FLOOR - 352})`}>
              <rect x={6} y={26} width={40} height={40} rx={6} fill="#3F6FB5" />
              <path d="M8 26 L14 2 L38 2 L44 26 Z" fill="#9DB6DA" />
              <path d="M36 8 l-6 10 l8 2 l-8 12" fill="none" stroke="#E5484D" strokeWidth={3} strokeLinecap="round" />
            </g>
          ) : [0, 1, 2].map((k) => <rect key={k} x={x + 1032 + k * 44} y={FLOOR - 318} width={40} height={22} rx={4} fill={[P.denim[1], P.denim[1], P.garment[0]][k]} />)}
        </g>
      ) : null}
      <rect x={x + 1230} y={FLOOR - 250} width={120} height={22} rx={3} fill="#FFFFFF" transform={`rotate(-6 ${x + 1290} ${FLOOR - 240})`} />
      <rect x={x + 960} y={FLOOR - 226} width={440} height={22} rx={4} fill={P.wood} />
      <rect x={x + 980} y={FLOOR - 204} width={14} height={190} fill="#A89A82" />
      <rect x={x + 1366} y={FLOOR - 204} width={14} height={190} fill="#A89A82" />
    </g>
  );
  return (
    <g>
      {/* roller door, rolled up, opening onto the service lane with the van's back */}
      <rect x={x + 40} y={top} width={460} height={620 - 14} fill="#BFC6CC" />
      <rect x={x + 40} y={top + 330} width={460} height={620 - 14 - 330} fill="#9FA6AC" />
      <rect x={x + 90} y={top + 120} width={360} height={360} rx={18} fill="#F4F5F2" stroke="#C9CCD0" strokeWidth={6} />
      <rect x={x + 110} y={top + 150} width={150} height={300} rx={8} fill="#E2E5E8" />
      <rect x={x + 280} y={top + 150} width={150} height={300} rx={8} fill="#E2E5E8" />
      <rect x={x + 100} y={top + 470} width={340} height={26} rx={6} fill="#5C5F67" />
      <rect x={x + 20} y={top - 40} width={500} height={56} rx={8} fill="#7A7D85" />
      {[0, 1, 2].map((i) => <line key={i} x1={x + 24} y1={top - 30 + i * 16} x2={x + 516} y2={top - 30 + i * 16} stroke="#5E6168" strokeWidth={3} />)}
      <rect x={x + 20} y={top} width={22} height={620 - 14} fill="#6C6F78" />
      <rect x={x + 498} y={top} width={22} height={620 - 14} fill="#6C6F78" />
      {/* steel racks with stock cartons */}
      {shoe ? [0, 1, 2, 3].map((s) => (
        <g key={s}>
          <rect x={rackX} y={top + 30 + s * 150} width={560} height={12} fill={P.steel} />
          {Array.from({ length: 9 }, (_, k) => {
            const cols = ['#E4E1DA', '#E07B39', '#2F3A4A', '#F4F2EE', '#3F6FB5'];
            const jit = messy ? Math.sin((k + 1) * (s + 2) * 2.7) : 0;
            const bx = rackX + 14 + k * 60 + (k >= 4 ? 18 : 0);
            const tilt = messy ? jit * 12 : 0;
            const h = 52 + (messy && (k + s) % 3 === 0 ? 30 : 0);
            return (
              <g key={k} transform={`rotate(${tilt} ${bx + 26} ${top + 30 + s * 150})`}>
                <rect x={bx} y={top + 30 + s * 150 - h} width={52} height={h} rx={3} fill={cols[messy ? (k * 3 + s) % 5 : (s + (k >= 4 ? 1 : 0)) % 5]} stroke="#9E9A90" strokeWidth={2} />
                {!messy ? <rect x={bx + 10} y={top + 30 + s * 150 - 30} width={32} height={16} rx={2} fill="#FFFFFF" /> : null}
              </g>
            );
          })}
        </g>
      )) : [0, 1, 2, 3].map((s) => (
        <g key={s}>
          <rect x={rackX} y={top + 30 + s * 150} width={560} height={12} fill={P.steel} />
          {Array.from({ length: 4 }, (_, k) => (
            <rect key={k} x={rackX + 18 + k * 136} y={top + 30 + s * 150 - (s === 0 ? 70 : 96)} width={118} height={s === 0 ? 70 : 96} rx={4} fill={(app ? ['#F4F2EE', '#DDE6F2', '#F4F2EE', '#E9E6DF'] : ['#C9A77C', '#D8C3A0', '#BFA078', '#D2B88E'])[(k + s) % 4]} stroke={app ? '#C9C6BF' : 'none'} strokeWidth={2} />
          ))}
        </g>
      ))}
      <rect x={rackX - 6} y={top - 20} width={14} height={620 + 6} fill="#80838B" />
      <rect x={rackX + 552} y={top - 20} width={14} height={620 + 6} fill="#80838B" />
      {labels ? (
        <g>
          {[['A', 'MEN', rackX + 20], ['B', 'WOMEN', rackX + 300]].map(([k, t, lx]) => (
            <g key={k as string}>
              <rect x={lx as number} y={top - 70} width={240} height={46} rx={8} fill={P.ink} />
              <rect x={(lx as number) + 8} y={top - 62} width={34} height={30} rx={6} fill={P.lime} />
              <text x={(lx as number) + 25} y={top - 39} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={860} fontSize={24} fill={P.ink}>{k}</text>
              <text x={(lx as number) + 54} y={top - 39} fontFamily="Bricolage Grotesque" fontWeight={760} fontSize={22} fill="#FFFFFF">{t}</text>
            </g>
          ))}
          {[1, 2, 3, 4].map((n) => (
            <g key={n}>
              <rect x={rackX - 46} y={top + 30 + (n - 1) * 150 - 34} width={34} height={30} rx={6} fill={P.lime} stroke={P.ink} strokeWidth={2} />
              <text x={rackX - 29} y={top + 30 + (n - 1) * 150 - 12} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={860} fontSize={20} fill={P.ink}>{n}</text>
            </g>
          ))}
        </g>
      ) : null}
      {messy ? (
        <g opacity={messy}>
          {[[720, 0, -14, '#C9A77C'], [880, 0, 9, '#E07B39'], [1010, 0, -6, '#C9A77C'], [790, -96, 18, '#2F3A4A'], [1180, 0, 22, '#E4E1DA'], [1320, 0, -10, '#3F6FB5']].map(([bx, dy, r, col], k) => (
            <rect key={k} x={x + (bx as number)} y={FLOOR - 100 + (dy as number)} width={k % 2 ? 70 : 120} height={k % 2 ? 44 : 86} rx={4} fill={col as string} stroke="#8C8778" strokeWidth={3} transform={`rotate(${r} ${x + (bx as number) + 50} ${FLOOR - 60})`} />
          ))}
          <path d={`M${x + 1240} ${FLOOR - 18} q30 -30 60 -4 q20 -26 50 0`} fill="none" stroke="#F4F2EE" strokeWidth={10} strokeLinecap="round" />
        </g>
      ) : null}
      {/* floor stack of today's delivery (appliances sit on a pallet) */}
      {app ? (
        <g>
          <rect x={sx - 16} y={FLOOR - 40} width={3 * (bw + 6) + 50} height={14} fill="#B48D5E" />
          <rect x={sx - 16} y={FLOOR - 26} width={3 * (bw + 6) + 50} height={12} fill="#9C7A50" />
        </g>
      ) : null}
      <g transform={app ? 'translate(0 -40)' : undefined}>{stack}</g>
    </g>
  );
};

// ---------- luxury boutique (course 12): calm, warm, brass and dark wood

const BRASS = '#C9A24B', WOOD = '#5A4636', VELVET = '#2E2A33';
const STRAPS = ['#3A2A22', '#15171C', '#7A5A3A', '#C9C3B8', '#2F3A4A', '#8C2F39'];

// a wristwatch seen from the front: strap, case, dial and hands
const Watch: React.FC<{ x: number; y: number; s?: number; k?: number }> = ({ x, y, s = 1, k = 0 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-9} y={-34} width={18} height={68} rx={6} fill={STRAPS[k % STRAPS.length]} />
    <circle cx={0} cy={0} r={19} fill={k % 3 === 1 ? '#D9D4CA' : BRASS} />
    <circle cx={0} cy={0} r={14} fill={k % 2 ? '#F6F3EC' : '#1F2633'} />
    <path d="M0 0 L0 -9 M0 0 L7 3" stroke={k % 2 ? P.ink : '#F6F3EC'} strokeWidth={2.2} strokeLinecap="round" />
  </g>
);

// a structured handbag: body, flap, handle and a gold clasp
const BAGS = ['#7A4A2A', '#15171C', '#B98E62', '#8C2F39', '#2F3A4A', '#C9C3B8'];
const Handbag: React.FC<{ x: number; y: number; s?: number; k?: number }> = ({ x, y, s = 1, k = 0 }) => {
  const c = BAGS[k % BAGS.length];
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <path d="M-14 -22 Q0 -44 14 -22" stroke={c} strokeWidth={5} fill="none" />
      <path d="M-26 -22 L26 -22 L30 18 L-30 18 Z" fill={c} />
      <path d="M-26 -22 L26 -22 L22 -4 L-22 -4 Z" fill="rgba(255,255,255,0.12)" />
      <rect x={-5} y={-8} width={10} height={7} rx={2} fill={BRASS} />
    </g>
  );
};

// Back wall of lit niches, a watch (or a handbag, kind 'leather') on a small stand in each, with a slim header.
export const VitrineWall: React.FC<{ x: number; width?: number; title?: string; kind?: 'watches' | 'leather' }> = ({ x, width = 640, title, kind = 'watches' }) => {
  const head = title ?? (kind === 'leather' ? 'LEATHER GOODS' : 'FINE WATCHES');
  const top = FLOOR - 600, cols = 4, rows = 2, gap = 22;
  const w = (width - gap * (cols + 1)) / cols, h = 120;
  return (
    <g>
      <rect x={x} y={top} width={width} height={360} rx={10} fill={WOOD} />
      <text x={x + width / 2} y={top + 38} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={700} fontSize={22} letterSpacing={6} fill={BRASS}>{head}</text>
      {Array.from({ length: rows * cols }, (_, i) => {
        const c = i % cols, r = Math.floor(i / cols);
        const nx = x + gap + c * (w + gap), ny = top + 64 + r * (h + 22);
        return (
          <g key={i}>
            <rect x={nx} y={ny} width={w} height={h} rx={6} fill="#F7EBD2" />
            <rect x={nx} y={ny} width={w} height={h} rx={6} fill="url(#nicheGlow)" />
            <rect x={nx + w / 2 - 22} y={ny + h - 22} width={44} height={14} rx={3} fill={VELVET} />
            {kind === 'leather' ? <Handbag x={nx + w / 2} y={ny + h / 2 + 8} s={1.1} k={i} /> : <Watch x={nx + w / 2} y={ny + h / 2 - 2} s={0.95} k={i} />}
          </g>
        );
      })}
      <defs>
        <linearGradient id="nicheGlow" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#FFFFFF" stopOpacity={0.55} />
          <stop offset="1" stopColor="#E9D6B0" stopOpacity={0.2} />
        </linearGradient>
      </defs>
    </g>
  );
};

// Glass display counter on a dark-wood base; watches on cushions inside, an optional velvet
// tray on top (`tray` = number of watches presented, at the customer's end).
export const DisplayCounter: React.FC<{ x: number; width?: number; tray?: number; kind?: 'watches' | 'leather' }> = ({ x, width = 440, tray = 0, kind = 'watches' }) => {
  const top = FLOOR - 250;
  return (
    <g>
      <rect x={x} y={top + 96} width={width} height={154} rx={8} fill={WOOD} />
      <rect x={x + 14} y={top + 110} width={width - 28} height={8} fill={BRASS} opacity={0.8} />
      <rect x={x} y={top} width={width} height={100} rx={8} fill="rgba(226,234,236,0.75)" stroke="#BFC9CC" strokeWidth={3} />
      <rect x={x + 8} y={top + 70} width={width - 16} height={22} rx={4} fill="#EADFCB" />
      {Array.from({ length: Math.floor((width - 60) / 80) }, (_, i) => (kind === 'leather' ? <rect key={i} x={x + 36 + i * 80} y={top + 46} width={48} height={22} rx={5} fill={BAGS[(i + 1) % BAGS.length]} /> : <Watch key={i} x={x + 60 + i * 80} y={top + 52} s={0.7} k={i + 2} />))}
      <path d={`M${x + 30} ${top + 10} L${x + 90} ${top + 90}`} stroke="rgba(255,255,255,0.8)" strokeWidth={6} strokeLinecap="round" />
      {tray > 0 ? (
        <g transform={`translate(${x + 40} ${top - 14})`}>
          <rect x={0} y={0} width={60 + tray * 54} height={16} rx={5} fill={VELVET} />
          <rect x={4} y={-4} width={52 + tray * 54} height={6} rx={3} fill={BRASS} opacity={0.6} />
          {Array.from({ length: tray }, (_, i) => (kind === 'leather' ? <Handbag key={i} x={36 + i * 58} y={-14} s={0.85} k={i * 2 + 2} /> : <g key={i} transform="rotate(-90 0 0)"><Watch x={-6} y={44 + i * 54} s={0.6} k={i * 2 + 1} /></g>))}
        </g>
      ) : null}
    </g>
  );
};

// Seating corner: two armchairs, a low round table with a tray, two water glasses and a vase.
export const SeatingCorner: React.FC<{ x: number }> = ({ x }) => {
  const chair = (cx: number, flip: boolean) => (
    <g transform={`translate(${cx} 0) scale(${flip ? -1 : 1} 1)`}>
      <rect x={-70} y={FLOOR - 200} width={30} height={150} rx={14} fill="#B89C7E" />
      <rect x={-70} y={FLOOR - 120} width={140} height={60} rx={18} fill="#CDB394" />
      <rect x={-56} y={FLOOR - 230} width={110} height={120} rx={26} fill="#C2A586" />
      <rect x={-62} y={FLOOR - 60} width={8} height={56} fill={WOOD} />
      <rect x={54} y={FLOOR - 60} width={8} height={56} fill={WOOD} />
    </g>
  );
  return (
    <g>
      <rect x={x - 40} y={FLOOR - 16} width={460} height={14} rx={7} fill="#D9CFC0" />
      {chair(x + 80, false)}
      {chair(x + 340, true)}
      <rect x={x + 205} y={FLOOR - 120} width={10} height={116} fill={WOOD} />
      <ellipse cx={x + 210} cy={FLOOR - 122} rx={70} ry={12} fill={WOOD} />
      <rect x={x + 160} y={FLOOR - 140} width={100} height={12} rx={4} fill={BRASS} />
      <rect x={x + 175} y={FLOOR - 176} width={18} height={36} rx={4} fill="rgba(200,225,235,0.8)" stroke="#9FB8C2" strokeWidth={2} />
      <rect x={x + 203} y={FLOOR - 176} width={18} height={36} rx={4} fill="rgba(200,225,235,0.8)" stroke="#9FB8C2" strokeWidth={2} />
      <rect x={x + 234} y={FLOOR - 172} width={16} height={32} rx={6} fill="#F1ECE2" />
      <path d={`M${x + 242} ${FLOOR - 172} q-12 -30 -4 -50 M${x + 242} ${FLOOR - 172} q10 -28 16 -44`} stroke="#6E8C5A" strokeWidth={3} fill="none" />
      <circle cx={x + 238} cy={FLOOR - 222} r={7} fill="#E9C9C3" />
      <circle cx={x + 258} cy={FLOOR - 216} r={6} fill="#F3E1B8" />
    </g>
  );
};
