import React from 'react';
import { P } from './palette';

// Store fixtures for organised-retail scenes. All drawn on the floor line
// (y = floor) in world units; no brand names or logos.

export const FLOOR = 820;

export const Room: React.FC<{ width: number }> = ({ width }) => (
  <g>
    <rect x={-400} y={-200} width={width + 800} height={FLOOR + 200} fill={P.wall} />
    {/* skirting and floor */}
    <rect x={-400} y={FLOOR - 14} width={width + 800} height={14} fill={P.floorLine} />
    <rect x={-400} y={FLOOR} width={width + 800} height={400} fill={P.floor} />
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
