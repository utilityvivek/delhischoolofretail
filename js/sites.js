// Which pages live on which address. Shared by the browser (to build links)
// and the server router (functions/_middleware.js), so both always agree.
//
//   delhischoolofretail.com      the public website
//   app.delhischoolofretail.com  the app: sign-in, courses, learning, instructors
//
// The app never sends people to the website: help, policies and certificate
// checks (SHARED_PAGES) open on both addresses, each with its own menu and
// footer. Only the website's home page and blog are website-only.
//
// Anywhere else (your computer, Cloudflare preview links) everything is
// served from one address, so links stay relative and work as before.

export const MAIN_HOST = 'delhischoolofretail.com';
export const APP_HOST = 'app.delhischoolofretail.com';

export const SITE_PAGES = [
  'index', 'about', 'contact', 'hire', 'blog',
  'terms', 'privacy', 'refund', 'shipping', 'data-protection',
  'verify', 'resume-view', '404'
];
export const APP_PAGES = [
  'learn', 'login', 'instructor-login', 'courses', 'course', 'dashboard',
  'leaderboard', 'resume', 'instructor', 'practice', 'offline'
];
// Website pages that also open inside the app. Their canonical link names the
// website, so search engines keep one copy.
export const SHARED_PAGES = [
  'about', 'contact', 'hire', 'verify', 'resume-view',
  'terms', 'privacy', 'refund', 'shipping', 'data-protection'
];
// App pages that are personal or sign-in only: kept out of search results
export const PRIVATE_APP_PAGES = ['learn', 'login', 'instructor-login', 'dashboard', 'leaderboard', 'resume', 'instructor', 'offline'];

/** "/about.html", "/about", "/about/" -> "about"; "/" -> "index"; "/blog/a-post" -> "blog/a-post"; assets and unknown paths -> null. */
export function pageKey(pathname) {
  const p = String(pathname || '/').replace(/^\/+/, '').replace(/\/+$/, '').replace(/\.html$/i, '');
  const key = p === '' ? 'index' : p;
  if (/^blog\/[a-z0-9-]+$/.test(key)) return key; // blog posts live on the website
  if (key.includes('/')) return null;
  return SITE_PAGES.includes(key) || APP_PAGES.includes(key) ? key : null;
}

/** 'site' | 'app' | null */
export function sideOf(key) {
  if (APP_PAGES.includes(key)) return 'app';
  if (SITE_PAGES.includes(key) || String(key).startsWith('blog/')) return 'site';
  return null;
}

export function hostSide(host, hosts = {}) {
  const main = hosts.main || MAIN_HOST;
  const app = hosts.app || APP_HOST;
  if (host === app) return 'app';
  if (host === main || host === `www.${main}`) return 'site';
  return null; // preview or local: one address for everything
}

/**
 * A link written for one address ("course.html?id=1"), made to work from the
 * current page: unchanged if the page opens here, otherwise the full address
 * on the other side. "index.html" is each address's own front door.
 */
export function crossHref(href, host, hosts = {}) {
  if (!href || /^(?:[a-z][a-z0-9+.-]*:|\/\/|#)/i.test(href)) return href; // full URLs, mailto:, tel:, #anchors
  const here = hostSide(host, hosts);
  if (!here) return href;
  const path = href.replace(/^\.?\//, '');
  const key = pageKey('/' + path.split(/[?#]/)[0]);
  const side = key && sideOf(key);
  if (here === 'app' && key === 'index') return '/';
  if (!side || side === here || SHARED_PAGES.includes(key)) return href;
  const protocol = hosts.protocol || 'https:';
  const port = hosts.port ? `:${hosts.port}` : '';
  return `${protocol}//${side === 'app' ? (hosts.app || APP_HOST) : (hosts.main || MAIN_HOST)}${port}/${path}`;
}
