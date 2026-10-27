import React from 'react';
import { C } from '../brand';

// Line icons drawn on a 24×24 grid, round caps, one stroke weight, to sit
// alongside the site's minimal UI. Each icon "draws on" when `progress`
// goes 0 → 1 (stroke-dashoffset), so scenes can animate them.
const PATHS = {
  clock: ['M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18', 'M12 7.5V12l3 2'],
  eye: ['M2.5 12S6 5.5 12 5.5S21.5 12 21.5 12S18 18.5 12 18.5S2.5 12 2.5 12Z', 'M12 9.2a2.8 2.8 0 1 0 0 5.6a2.8 2.8 0 1 0 0-5.6'],
  smile: ['M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18', 'M8.2 14.2c1 1.4 2.3 2.1 3.8 2.1s2.8-.7 3.8-2.1', 'M9 9.5v.5', 'M15 9.5v.5'],
  wave: [
    'M8 13V6.5a1.5 1.5 0 0 1 3 0V12',
    'M11 11V4.5a1.5 1.5 0 0 1 3 0V11',
    'M14 11V6a1.5 1.5 0 0 1 3 0v7c0 4-2.5 7.5-6.5 7.5c-3 0-4.6-1.6-6-4.2L3 13.4a1.5 1.5 0 0 1 2.4-1.7L8 14.5',
  ],
  user: ['M12 4a4 4 0 1 0 0 8a4 4 0 1 0 0-8', 'M4.5 20.5c.8-3.7 3.8-6 7.5-6s6.7 2.3 7.5 6'],
  store: ['M3.5 9.5L5 4h14l1.5 5.5', 'M3.5 9.5c0 1.6 1.3 2.6 2.8 2.6S9.1 11 9.1 9.5c0 1.6 1.3 2.6 2.9 2.6s2.9-1 2.9-2.6c0 1.6 1.3 2.6 2.8 2.6s2.8-1 2.8-2.6', 'M5 12v8h14v-8', 'M10 20v-4.5h4V20'],
  bag: ['M5 8h14l-1 12.5H6L5 8Z', 'M9 10V7a3 3 0 0 1 6 0v3'],
  cart: ['M3 4h2.2l2.3 11h10.3l2-7.5H6.4', 'M9 19.2a1.2 1.2 0 1 0 0 .1', 'M17 19.2a1.2 1.2 0 1 0 0 .1'],
  chat: ['M4 5.5h16v10H10l-4.5 4v-4H4v-10Z', 'M8 9.5h8', 'M8 12.2h5'],
  check: ['M4.5 12.5l4.8 4.8L19.5 7'],
  cross: ['M6 6l12 12', 'M18 6L6 18'],
  rupee: ['M7 4.5h10', 'M7 8.5h10', 'M10 4.5c3 0 4.5 1.5 4.5 4s-1.8 4-4.5 4H7l7.5 7'],
  star: ['M12 3.8l2.5 5.2l5.7.8l-4.1 4l1 5.6L12 16.7l-5.1 2.7l1-5.6l-4.1-4l5.7-.8L12 3.8Z'],
  phone: ['M8 2.8h8a1.5 1.5 0 0 1 1.5 1.5v15.4a1.5 1.5 0 0 1-1.5 1.5H8a1.5 1.5 0 0 1-1.5-1.5V4.3A1.5 1.5 0 0 1 8 2.8Z', 'M11 18h2'],
  heart: ['M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.4A4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10Z'],
  door: ['M6 21V3.5h12V21', 'M3.5 21h17', 'M14.5 12.5v.5'],
  home: ['M3.5 11.5L12 4l8.5 7.5', 'M5.5 10v10h13V10', 'M10 20v-5.5h4V20'],
  tag: ['M3.5 12.3V4.5a1 1 0 0 1 1-1h7.8l8.2 8.2a1.4 1.4 0 0 1 0 2l-6.6 6.6a1.4 1.4 0 0 1-2 0L3.5 12.3Z', 'M8 7.2a.9.9 0 1 0 0 1.8a.9.9 0 1 0 0-1.8'],
  hands: ['M3 13l4-4l4 3l3-3', 'M21 13l-4-4', 'M7 9l-1.5 6.5L10 20l4.5-4.5', 'M17 9l1.5 6.5L14 20'],
  ear: ['M7 9a5 5 0 0 1 10 0c0 3-2.5 4-3 6s-1.5 4.5-4 4.5', 'M10 9.5a2 2 0 0 1 4 0c0 1.2-1 1.6-1.5 2.4'],
  chart: ['M4 20h16', 'M7 16v-5', 'M12 16V7', 'M17 16V9'],
  target: ['M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18', 'M12 7.5a4.5 4.5 0 1 0 0 9a4.5 4.5 0 1 0 0-9', 'M12 11.2a.8.8 0 1 0 0 1.6a.8.8 0 1 0 0-1.6'],
  search: ['M10.5 4a6.5 6.5 0 1 0 0 13a6.5 6.5 0 1 0 0-13', 'M15.5 15.5L20 20'],
  arrow: ['M4 12h15', 'M13.5 6.5L19 12l-5.5 5.5'],
  key: ['M7.5 9.5a3.5 3.5 0 1 0 0 7a3.5 3.5 0 1 0 0-7', 'M11 13h10', 'M18 13v3', 'M15.5 13v2'],
  lock: ['M6.5 11h11a1 1 0 0 1 1 1v7.5a1 1 0 0 1-1 1h-11a1 1 0 0 1-1-1V12a1 1 0 0 1 1-1Z', 'M8.5 11V8a3.5 3.5 0 0 1 7 0v3', 'M12 15v2'],
  bolt: ['M13 3L5 13.5h6L10 21l8-10.5h-6L13 3Z'],
  volume: ['M4 9.5h3.5L12 6v12l-4.5-3.5H4v-5Z', 'M15.5 9.5a3.5 3.5 0 0 1 0 5', 'M18 7a7 7 0 0 1 0 10'],
  space: ['M6 7.5a1.8 1.8 0 1 0 0.01 0', 'M18 7.5a1.8 1.8 0 1 0 0.01 0', 'M4 16.5h16', 'M7 14l-3 2.5L7 19', 'M17 14l3 2.5L17 19'],
  sparkle: ['M12 3.5l1.8 5.2l5.2 1.8l-5.2 1.8L12 17.5l-1.8-5.2L5 10.5l5.2-1.8L12 3.5Z', 'M18.5 16.5l.7 2l2 .7l-2 .7l-.7 2l-.7-2l-2-.7l2-.7l.7-2Z'],
} as const;

export type IconName = keyof typeof PATHS;

export const Icon: React.FC<{
  name: IconName;
  size?: number;
  color?: string;
  strokeWidth?: number;
  progress?: number;
}> = ({ name, size = 64, color = C.ink, strokeWidth = 1.8, progress = 1 }) => {
  const paths = PATHS[name];
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" style={{ display: 'block', flexShrink: 0 }}>
      {paths.map((d, i) => {
        // stagger multi-part icons a little so they draw in sequence
        const p = Math.max(0, Math.min(1, progress * (1 + i * 0.25) - i * 0.25));
        return (
          <path
            key={i}
            d={d}
            stroke={color}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            pathLength={1}
            strokeDasharray={1}
            strokeDashoffset={1 - p}
          />
        );
      })}
    </svg>
  );
};
