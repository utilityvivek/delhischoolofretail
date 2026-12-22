// A picture for each course, so learners can recognise it at a glance. Picked
// from the course's category; the instructor's own course image is used instead
// when there is one. Colours come from .look in assets/kit.css.
import { escapeHtml } from './util.js?v=20261224-a';

const line = `fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"`;
const white = `fill="var(--pic)" stroke="currentColor" stroke-width="5" stroke-linejoin="round"`;
const PICTURES = {
  badge: `<path d="M34 4l16 26L66 4" ${line}/><rect x="22" y="28" width="56" height="64" rx="8" ${white}/><circle cx="50" cy="52" r="10" fill="currentColor"/><path d="M34 76h32" ${line}/>`,
  chat: `<path d="M8 18h54v36H32L18 66V54H8z" ${white}/><path d="M92 42H72v22H44v14h26l14 12V78h8z" fill="currentColor" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M20 32h30M20 42h18" ${line}/>`,
  bill: `<path d="M24 8h52v82l-9-7-9 7-8-7-8 7-9-7-9 7z" ${white}/><path d="M36 26h28M36 40h28M37 54v14M44 54v14M50 54v14M57 54v14M63 54v14" ${line}/>`,
  shirt: `<path d="M50 27v-5a6 6 0 1 0-6-6" ${line}/><path d="M37 29l13 7 13-7 21 16-10 14-8-4v37H34V55l-8 4-10-14z" ${white}/>`,
  bag: `<path d="M14 30h72l-6 62H20z" ${white}/><path d="M34 36V22a16 16 0 0 1 32 0v14M36 78V66M50 78V56M64 78V46" ${line}/>`,
  tag: `<path d="M14 50L48 16h38v38L52 88z" ${white}/><circle cx="74" cy="29" r="6" fill="currentColor"/><path d="M36 53l10 10 18-18" ${line}/>`
};
const LOOKS = [
  [/bill|cash|pos\b|payment/i, 'bill'],
  [/customer|service|communicat/i, 'chat'],
  [/merchandis|display|visual|fashion/i, 'shirt'],
  [/kpi|number|manag|lead|supervis/i, 'bag'],
  [/sale|sell|operation|stock|inventor/i, 'tag']
];

/** A course's picture box: attributes for the element, and what goes inside it. `now`: the learner is on this course. */
export function courseLook(course, { size = 78, now = false } = {}) {
  if (course.heroImageUrl) return { attrs: `style="background-image:url('${escapeHtml(course.heroImageUrl)}')"`, cls: '', html: '' };
  const picture = LOOKS.find(([re]) => re.test(course.category || ''))?.[1] || 'badge';
  return { attrs: '', cls: now ? 'look is-now' : 'look', html: `<svg aria-hidden="true" width="${size}" height="${size}" viewBox="0 0 100 100" style="flex:none">${PICTURES[picture]}</svg>` };
}
