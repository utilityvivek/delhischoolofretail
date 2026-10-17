import React from 'react';
import { C } from '../brand';

// A flat air fryer: rounded body, display strip with a dial, and a pull-out
// basket drawer with a handle. Drawn in a 100 × 110 box; `big` widens it for
// larger-capacity models so two sizes read differently side by side.
export const AirFryerShape: React.FC<{ x?: number; y?: number; scale?: number; color?: string; big?: boolean; accent?: string }> = ({
  x = 0, y = 0, scale = 1, color = C.ink, big = false, accent = C.lime,
}) => {
  const w = big ? 100 : 84, ox = (100 - w) / 2;
  return (
    <g transform={`translate(${x} ${y}) scale(${scale})`}>
      <rect x={ox} y={4} width={w} height={102} rx={20} fill={color} />
      <rect x={ox + 12} y={14} width={w - 24} height={20} rx={6} fill="rgba(255,255,255,0.16)" />
      <circle cx={ox + w - 24} cy={24} r={5} fill={accent} />
      <rect x={ox + 18} y={20} width={22} height={8} rx={3} fill="rgba(255,255,255,0.55)" />
      <rect x={ox + 8} y={46} width={w - 16} height={50} rx={12} fill="rgba(0,0,0,0.22)" />
      <rect x={ox + w / 2 - 18} y={62} width={36} height={12} rx={6} fill="rgba(255,255,255,0.75)" />
      <rect x={ox + 10} y={104} width={14} height={6} rx={2} fill={C.inkSoft} />
      <rect x={ox + w - 24} y={104} width={14} height={6} rx={2} fill={C.inkSoft} />
    </g>
  );
};

export const AirFryer: React.FC<{ size?: number; color?: string; big?: boolean }> = ({ size = 120, color, big }) => (
  <svg width={size} height={size * 1.1} viewBox="0 0 100 110" style={{ display: 'block', flexShrink: 0 }}>
    <AirFryerShape color={color} big={big} />
  </svg>
);
