// Mirrors the site's design tokens in assets/style.css.
export const C = {
  paper: '#F6F6F2',
  surface: '#FFFFFF',
  ink: '#15171C',
  inkSoft: '#464852',
  muted: '#6A6C75',
  mutedSoft: '#9A9CA3',
  border: '#E4E4DE',
  borderStrong: '#D6D6CF',
  sunken: '#EEEEE8',
  lime: '#C5F82A',
} as const;

export const FONT = 'Bricolage Grotesque';

// Spring presets. "snappy" for UI-like arrivals, "soft" for big moves,
// "swing" for the hanging price tag (under-damped so it settles with a sway).
export const SPRING = {
  snappy: { damping: 18, stiffness: 180, mass: 0.7 },
  soft: { damping: 22, stiffness: 110, mass: 1 },
  swing: { damping: 7, stiffness: 90, mass: 0.9 },
  pop: { damping: 11, stiffness: 220, mass: 0.6 },
} as const;

export const INTRO_S = 2.5;
export const OUTRO_S = 2.8;
