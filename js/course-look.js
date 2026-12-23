// A picture for each course: the instructor's own course image, or a store scene
// picked from the course's category (assets/scenes: our staff wear the lime apron).
import { escapeHtml } from './util.js?v=20261225-a';

// name, then where the person's face is, for small square pictures (% across, % down)
const SCENES = [
  [/bill|cash|pos\b|payment/i, 'billing', 30, 18],
  [/customer|service|communicat/i, 'customer', 10, 62],
  [/merchandis|display|visual|fashion/i, 'display', 24, 40],
  [/kpi|number|manag|lead|supervis/i, 'lead', 24, 38],
  [/sale|sell|operation|stock|inventor/i, 'stock', 57, 22]
];

/** style="…" for a course's picture. The element needs class k-pic. small: a close-up for list thumbnails. */
export function coursePicture(course, small = false) {
  if (course.heroImageUrl) return `style="background-image:url('${escapeHtml(course.heroImageUrl)}')"`;
  const [, name, x, y] = SCENES.find(([re]) => re.test(course.category || '')) || [0, 'welcome', 50, 40];
  return `style="background-image:url('/assets/scenes/${name}.svg')${small ? `;background-size:256% auto;background-position:${x}% ${y}%` : ''}"`;
}

/** Progress as one piece per lesson, or a plain bar when there are many. */
export function progressHtml(done, total, now = -1) {
  if (total > 12) return `<span class="k-bar" aria-hidden="true"><i style="width:${Math.round(done / total * 100)}%"></i></span>`;
  return `<span class="k-segs" aria-hidden="true">${Array.from({ length: total }, (_, i) => `<i class="${i < done ? 'is-on' : ''}${i === now ? ' is-now' : ''}"></i>`).join('')}</span>`;
}
