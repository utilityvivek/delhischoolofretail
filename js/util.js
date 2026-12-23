// Shared UI utilities

import { BUSINESS } from './business.js?v=20261016-a';
import { crossHref, hostSide, pageKey, sideOf } from './sites.js?v=20261222-b';

// Website and app on separate addresses? The server says so with a
// <meta name="dsr-hosts"> tag once the split is switched on. Without it (or
// on your computer and preview links) everything is one address.
const HOSTS = (() => {
  const m = typeof document !== 'undefined' && document.querySelector('meta[name="dsr-hosts"]');
  const [main, app] = (m?.content || '').split('|');
  return main && app ? { main, app, protocol: location.protocol, port: location.port || undefined } : null;
})();
// 'site' on the website, 'app' on the app, null when it's all one address
const SIDE = HOSTS ? hostSide(location.hostname, HOSTS) : null;
// The app has its own menu and footer, with no way out to the website. Where
// it's all one address, the page decides.
const IN_APP = (SIDE || (typeof location !== 'undefined' && sideOf(pageKey(location.pathname)))) === 'app';

/** A page link that works from here: relative, or the full address on the other side. */
export function href(path) {
  return HOSTS ? crossHref(path, location.hostname, HOSTS) : path;
}
/** Point links inside markup we build at the right address. */
export function fixLinks(root) {
  if (!SIDE || !root) return root;
  root.querySelectorAll?.('a[href]').forEach(a => { const v = a.getAttribute('href'); const f = href(v); if (f !== v) a.setAttribute('href', f); });
  return root;
}
function fixLinksHtml(html) {
  return SIDE ? html.replace(/href="([^"]*)"/g, (m, v) => `href="${href(v)}"`) : html;
}

// Installable app: the service worker and the "install" offer belong to the
// app. The public website has none, and removes any left from before the split.
if (typeof window !== 'undefined' && !window.__dsrPwa) {
  window.__dsrPwa = true;
  if ('serviceWorker' in navigator && SIDE === 'site') {
    navigator.serviceWorker.getRegistrations().then(rs => rs.forEach(r => r.unregister())).catch(() => {});
  } else if ('serviceWorker' in navigator && location.protocol === 'https:') {
    const register = () => navigator.serviceWorker.register('/sw.js').catch(err => console.warn('[sw]', err.message));
    if (document.readyState === 'complete') register(); else window.addEventListener('load', register);
  }
  window.addEventListener('beforeinstallprompt', (e) => {
    window.dsrInstallPrompt = e;
    window.dispatchEvent(new Event('dsr-install-ready'));
  });
  window.addEventListener('appinstalled', () => { window.dsrInstallPrompt = null; });
}

export function toast(message, type = '') {
  const existing = document.querySelector('.toast');
  if (existing) existing.remove();

  const icons = {
    success: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>',
    error: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
    info: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>'
  };

  const el = document.createElement('div');
  el.className = `toast ${type}`;
  const icon = icons[type] || '';
  el.innerHTML = icon
    ? `<span class="toast-icon">${icon}</span><span>${message}</span>`
    : message;
  document.body.appendChild(el);
  requestAnimationFrame(() => el.classList.add('show'));
  setTimeout(() => {
    el.classList.remove('show');
    setTimeout(() => el.remove(), 350);
  }, 3000);
}

export function escapeHtml(str = '') {
  return String(str)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#039;');
}

let menuKeysBound = false;
export function setupNav() {
  const toggle = document.querySelector('.nav-toggle');
  const menu = document.querySelector('.mobile-menu');
  const closeBtn = document.querySelector('.mobile-close');

  const open = () => {
    if (!menu) return;
    menu.classList.add('open');
    toggle?.classList.add('open');
    document.body.style.overflow = 'hidden';
    menu.querySelector('.mobile-close')?.focus();
  };
  const close = () => {
    if (!menu || !menu.classList.contains('open')) return;
    menu.classList.remove('open');
    toggle?.classList.remove('open');
    document.body.style.overflow = '';
  };
  if (!menuKeysBound) {
    menuKeysBound = true;
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') document.querySelector('.mobile-menu.open .mobile-close')?.click(); });
  }

  // Elements are re-rendered by applyAuthToNav, so guard against double binding.
  if (toggle && !toggle.dataset.bound) {
    toggle.dataset.bound = '1';
    toggle.addEventListener('click', open);
  }
  if (closeBtn && !closeBtn.dataset.bound) {
    closeBtn.dataset.bound = '1';
    closeBtn.addEventListener('click', close);
  }
  menu?.querySelectorAll('a').forEach(a => {
    if (a.dataset.bound) return;
    a.dataset.bound = '1';
    a.addEventListener('click', close);
  });
  document.querySelectorAll('[data-open-menu]').forEach(b => {
    if (b.dataset.bound) return;
    b.dataset.bound = '1';
    b.addEventListener('click', (e) => { e.preventDefault(); open(); });
  });

  // Desktop profile dropdown
  const pBtn = document.querySelector('.profile-btn');
  const pMenu = document.querySelector('.profile-menu');
  if (pBtn && pMenu && !pBtn.dataset.bound) {
    pBtn.dataset.bound = '1';
    const setOpen = (v) => {
      pMenu.classList.toggle('open', v);
      pBtn.setAttribute('aria-expanded', String(v));
    };
    pBtn.addEventListener('click', (e) => { e.stopPropagation(); setOpen(!pMenu.classList.contains('open')); });
    document.addEventListener('click', (e) => { if (!pMenu.contains(e.target)) setOpen(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setOpen(false); });
  }
}

/**
 * Current streak length, or 0 if it has lapsed. Missed days are covered by
 * streak freezes (pass the user's game object to count them).
 */
export function activeStreak(streak, game) {
  if (!streak || !streak.current || !streak.lastDate) return 0;
  const missed = daysBetween(streak.lastDate, todayKey()) - 1;
  if (missed <= 0) return streak.current;
  return missed <= freezesAvailable(game) ? streak.current : 0;
}

/** Monday of the current week as YYYY-MM-DD (the weekly leaderboard key). */
export function weekKey(date = new Date()) {
  const d = new Date(date.getFullYear(), date.getMonth(), date.getDate());
  d.setDate(d.getDate() - ((d.getDay() + 6) % 7));
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

/** Streak freezes ready to use: one is added each week, up to two banked. */
export const MAX_FREEZES = 2;
export function freezesAvailable(game) {
  const banked = Number(game?.freezes) || 0;
  return game?.freezeWeek === weekKey() ? banked : Math.min(MAX_FREEZES, banked + 1);
}

export function daysBetweenKeys(a, b) { return daysBetween(a, b); }

const ICONS = {
  plus: '<path d="M12 5v14M5 12h14"/>',
  dots: '<path d="M12 5h.01M12 12h.01M12 19h.01" stroke-width="3"/>',
  eye: '<path d="M2.5 12s3.5-6.5 9.5-6.5 9.5 6.5 9.5 6.5-3.5 6.5-9.5 6.5S2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.5"/>',
  bin: '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
  up: '<path d="M12 19V5M6 11l6-6 6 6"/>',
  down: '<path d="M12 5v14M6 13l6 6 6-6"/>',
  upload: '<path d="M12 16V5M7 10l5-5 5 5M5 19h14"/>',
  clip: '<path d="M20 11.5l-8 8a5 5 0 0 1-7-7l8.5-8.5a3.3 3.3 0 0 1 4.7 4.7L10 16.8a1.6 1.6 0 0 1-2.3-2.3L15 7.3"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
  shop: '<path d="M4 9l1.5-5h13L20 9M4 9v11h16V9M4 9h16M9 20v-6h6v6"/>',
  list: '<path d="M9 6h11M9 12h11M9 18h11M4.500 6h.01M4.500 12h.01M4.500 18h.01"/>',
  back: '<path d="M15 5l-7 7 7 7"/>',
  check: '<path d="M5 12.500l4.500 4.500L19 7.500" stroke-width="3"/>',
  play: '<path d="M7 5v14l12-7z" fill="currentColor"/>',
  doc: '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 13h6M9 17h4"/>',
  link: '<path d="M10 14a4 4 0 0 0 6 .5l3-3a4 4 0 0 0-5.700-5.700l-1 1M14 10a4 4 0 0 0-6-.5l-3 3a4 4 0 0 0 5.700 5.700l1-1"/>',
  home: '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>',
  grid: '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
  trophy: '<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 5H4v2a3 3 0 0 0 4 3M16 5h4v2a3 3 0 0 1-4 3M12 13v4M8 20h8"/>',
  gear: '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.600 5.600l2.100 2.100M16.300 16.300l2.100 2.100M5.600 18.400l2.100-2.100M16.300 7.700l2.100-2.100"/>',
  search: '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
  book: '<path d="M4 5h6a2 2 0 0 1 2 2v13a2 2 0 0 0-2-2H4zM20 5h-6a2 2 0 0 0-2 2v13a2 2 0 0 1 2-2h6z"/>',
  user: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
  flame: '<path d="M12 3c1 4 5 5 5 10a5 5 0 0 1-10 0c0-3 2-4 2-7 1.5 1 3 2 3 4"/>',
  chevron: '<path d="M6 9l6 6 6-6"/>',
  next: '<path d="M9 6l6 6-6 6"/>',
  cert: '<circle cx="12" cy="9" r="5"/><path d="M9 13.500L8 21l4-2 4 2-1-7.500"/>',
  pen: '<path d="M4 20h4L19 9l-4-4L4 16z"/>',
  help: '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6M12 17h.01"/>',
  flask: '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/>',
  out: '<path d="M15 4h4v16h-4M10 8l-4 4 4 4M6 12h10"/>',
  moon: '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'
};
export const icon = (name, size = 20) =>
  `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICONS[name]}</svg>`;

// js/theme.js does the switching for anything with data-theme-toggle
const themeToggle = () =>
  `<button type="button" class="theme-toggle" data-theme-toggle aria-pressed="${document.documentElement.dataset.theme === 'dark'}" aria-label="Dark mode">${icon('moon', 20).replace('<svg', '<svg class="i-moon"')}${icon('sun', 20).replace('<svg', '<svg class="i-sun"')}</button>`;

// Light / Dark / Auto (follows the device); js/theme.js handles the clicks
export function themeSeg() {
  let choice = 'auto';
  try { choice = localStorage.getItem('dsr-theme') || 'auto'; } catch {}
  return `<div class="theme-seg" role="group" aria-label="Appearance">${[['light', 'sun', 'Light'], ['dark', 'moon', 'Dark'], ['auto', '', 'Auto']]
    .map(([v, i, l]) => `<button type="button" data-theme-set="${v}" aria-pressed="${choice === v}">${i ? icon(i, 15) : ''}${l}</button>`).join('')}</div>`;
}

function avatarHtml(user, cls) {
  const displayName = user.displayName || (user.email ? user.email.split('@')[0] : 'You');
  const initial = escapeHtml((displayName[0] || '?').toUpperCase());
  return user.photoURL
    ? `<span class="${cls}"><img src="${escapeHtml(user.photoURL)}" alt="" referrerpolicy="no-referrer" onerror="this.replaceWith(document.createTextNode('${initial}'))"></span>`
    : `<span class="${cls}">${initial}</span>`;
}

/**
 * Reflect auth state in the nav: desktop links + CTA/profile menu,
 * the full-screen mobile menu, and (signed in) the mobile bottom tab bar.
 * Call this from every page on auth state change.
 *
 * options:
 *   - role: 'learner' | 'instructor' (controls dashboard link target)
 *   - onSignOut: function called when "Sign out" is clicked
 *   - currentPage: 'home'|'courses'|'dashboard'|'instructor'|'about'|'verify'|'contact'
 *   - streak: the user doc's streak object, to show a streak chip
 *   - game: the user doc's game object (XP chip, streak freezes)
 */
/* ---------- Who was signed in last time (so the menu is right from the first moment)
   Firebase takes a moment to confirm sign-in on every page. Until then we draw
   the menu from this note, then redraw once sign-in is confirmed. Holds only
   what the menu shows; cleared on sign-out. */
const NAV_HINT = 'dsr-nav';
function readNavHint() {
  try { return JSON.parse(localStorage.getItem(NAV_HINT) || 'null'); } catch { return null; }
}
/** Called by the sign-in pages so the very first page after signing in shows the right menu. */
export function rememberSignIn(user, role = 'learner') { writeNavHint(user, role, undefined, undefined); }
export function clearNavHint() {
  try { localStorage.removeItem(NAV_HINT); } catch {}
  setAppCookie(null);
}
// A small cookie shared with the public website, so its menu can offer
// "Open my learning" to people signed in on the app. Holds only the role.
const APP_COOKIE = 'dsr_app';
function setAppCookie(role) {
  if (SIDE !== 'app') return;
  document.cookie = role
    ? `${APP_COOKIE}=${role}; Domain=.${HOSTS.main}; Path=/; Max-Age=2592000; SameSite=Lax; Secure`
    : `${APP_COOKIE}=; Domain=.${HOSTS.main}; Path=/; Max-Age=0; SameSite=Lax; Secure`;
}
function appCookieRole() {
  const m = (typeof document !== 'undefined' ? document.cookie : '').match(/(?:^|;\s*)dsr_app=(learner|instructor)/);
  return m ? m[1] : '';
}
function writeNavHint(user, role, streak, game) {
  if (!user) { clearNavHint(); return; }
  const prev = readNavHint();
  const same = prev?.uid === user.uid;
  const hint = {
    uid: user.uid, displayName: user.displayName || '', email: user.email || '', photoURL: user.photoURL || '',
    role,
    // Some pages don't load XP or streak; keep what we knew
    streak: streak !== undefined ? (streak ? { current: streak.current, lastDate: streak.lastDate } : null) : (same ? prev.streak : null),
    game: game !== undefined ? (game ? { xp: game.xp, freezes: game.freezes, freezeWeek: game.freezeWeek } : null) : (same ? prev.game : null)
  };
  try { localStorage.setItem(NAV_HINT, JSON.stringify(hint)); } catch {}
  setAppCookie(role === 'instructor' ? 'instructor' : 'learner');
}
async function signOutFromHint() {
  clearNavHint();
  try {
    const { auth, signOut } = await import('./firebase.js?v=20261016-a');
    await signOut(auth);
  } catch {}
  location.href = 'index.html';
}

/**
 * First paint, before Firebase confirms sign-in: draw the menu for whoever
 * was signed in last time on this device (or the signed-out menu).
 */
export function paintNavEarly(options = {}) {
  // The public website never has a signed-in session of its own
  if (SIDE === 'site') return applyAuthToNav(null, { ...options, early: true });
  const h = readNavHint();
  if (!h?.uid) return applyAuthToNav(null, { ...options, early: true });
  const user = { uid: h.uid, displayName: h.displayName, email: h.email, photoURL: h.photoURL };
  applyAuthToNav(user, { ...options, role: h.role || 'learner', streak: h.streak, game: h.game, onSignOut: signOutFromHint, early: true });
  // If it turns out nobody is signed in any more (signed out elsewhere, session
  // expired), switch to the signed-out menu even on pages that redirect away.
  import('./firebase.js?v=20261016-a').then(({ auth, onAuthStateChanged }) => {
    let done = false;
    const stop = onAuthStateChanged(auth, (u) => {
      if (done) return;
      done = true;
      setTimeout(() => stop && stop(), 0);
      if (!u) { clearNavHint(); applyAuthToNav(null, { ...options, early: true }); }
    });
  }).catch(() => {});
}

// Pages that light up the Courses and Me tabs
const COURSE_PAGES = ['courses', 'course'];
const INSTRUCTOR_ME_PAGES = ['instructor-me', 'contact'];
const ME_PAGES = ['dashboard', 'resume', 'leaderboard', 'practice', 'contact'];

export function applyAuthToNav(user, options = {}) {
  const { role = 'learner', currentPage, streak, game, early = false, footer: footerMode } = options;
  // Signing out also forgets the menu note
  const onSignOut = options.onSignOut ? (...a) => { clearNavHint(); return options.onSignOut(...a); } : null;
  if (!early) writeNavHint(user, role, streak, game);
  const isInstructor = role === 'instructor';
  const cur = (page) => ([].concat(page).includes(currentPage) ? ' class="is-current"' : '');
  // Each role has its own home: the public page (all courses in the app), the learner home, or the instructor portal
  const homeHref = !user ? (IN_APP ? 'courses.html' : 'index.html') : isInstructor ? 'instructor.html' : 'courses.html';
  document.querySelectorAll('.nav .brand').forEach(a => a.setAttribute('href', href(homeHref)));
  const displayName = user ? (user.displayName || (user.email ? user.email.split('@')[0] : 'You')) : '';

  // ---- DESKTOP LINKS
  const navLinks = document.querySelector('.nav-links');
  if (navLinks) {
    navLinks.innerHTML = user && isInstructor
      ? `<li><a href="instructor.html"${cur('instructor')}>My courses</a></li>
         <li><a href="courses.html"${cur(COURSE_PAGES)}>Catalogue</a></li>
         <li><a href="instructor.html?me"${cur(INSTRUCTOR_ME_PAGES)}>Me</a></li>`
      : user
      ? `<li><a href="courses.html"${cur(COURSE_PAGES)}>Courses</a></li>
         <li><a href="dashboard.html?tab=completed"${cur('certificates')}>Certificates</a></li>
         <li><a href="dashboard.html"${cur(ME_PAGES)}>Me</a></li>`
      : IN_APP
      ? `<li><a href="courses.html"${cur('courses')}>Courses</a></li>
         <li><a href="practice.html"${cur('practice')}>Practice lab</a></li>
         <li><a href="contact.html"${cur('contact')}>Help</a></li>`
      : `<li><a href="courses.html"${cur('courses')}>Courses</a></li>
         <li><a href="practice.html"${cur('practice')}>Practice lab</a></li>
         <li><a href="blog.html"${cur('blog')}>Blog</a></li>
         <li><a href="hire.html"${cur('hire')}>For companies</a></li>
         <li><a href="verify.html"${cur('verify')}>Verify a certificate</a></li>`;
  }

  // ---- DESKTOP CTA / PROFILE MENU
  const navCta = document.querySelector('.nav-cta');
  if (navCta) {
    const days = activeStreak(streak, game);
    navCta.innerHTML = themeToggle() + (user
      ? `${!isInstructor && game?.xp ? `<a href="leaderboard.html" class="xp-chip" title="Your XP. See the leaderboard">${Math.round(game.xp)} XP</a>` : ''}${days ? `<span class="streak-chip" title="Day streak">${icon('flame', 16)} ${days} day${days === 1 ? '' : 's'}</span>` : ''}
         <div class="profile-wrap">
           <button class="profile-btn" aria-haspopup="true" aria-expanded="false" aria-label="Open profile menu">
             ${avatarHtml(user, 'nav-avatar')}
             <span class="profile-name">${escapeHtml(displayName.split(' ')[0])}</span>
             ${icon('chevron', 14)}
           </button>
           <div class="profile-menu" role="menu">
             <div class="profile-menu-head">
               <strong>${escapeHtml(displayName)}</strong>
               <span>${escapeHtml(user.email || '')} · ${isInstructor ? 'Instructor' : 'Learner'}</span>
             </div>
             ${isInstructor ? `<a href="instructor.html" role="menuitem">${icon('grid', 18)}My courses</a>
             <a href="instructor.html?me" role="menuitem">${icon('user', 18)}Me</a>` : `<a href="dashboard.html" role="menuitem">${icon('book', 18)}My learning</a>
             <a href="dashboard.html?tab=completed" role="menuitem">${icon('cert', 18)}My certificates</a>
             <a href="resume.html" role="menuitem">${icon('pen', 18)}My resume</a>
             <a href="dashboard.html#profile" role="menuitem">${icon('user', 18)}Profile &amp; settings</a>`}
             <a href="contact.html" role="menuitem">${icon('help', 18)}Help and contact</a>
             <div class="profile-theme"><span>Appearance</span>${themeSeg()}</div>
             <button id="nav-signout-btn" class="profile-signout" role="menuitem">${icon('out', 18)}Sign out</button>
           </div>
         </div>
         <button class="nav-toggle" aria-label="Open menu"><span></span><span></span></button>`
      : appCookieRole() && SIDE === 'site'
      ? `<a href="${appCookieRole() === 'instructor' ? 'instructor.html' : 'courses.html'}" class="btn btn-dark">${appCookieRole() === 'instructor' ? 'Open the instructor portal' : 'Open my learning'}</a>
         <button class="nav-toggle" aria-label="Open menu"><span></span><span></span></button>`
      : `<a href="login.html" class="btn btn-ghost nav-signin">Sign in</a>
         <a href="login.html?signup=1" class="btn btn-dark">Sign up</a>
         <button class="nav-toggle" aria-label="Open menu"><span></span><span></span></button>`);

    if (user && onSignOut) {
      document.getElementById('nav-signout-btn')?.addEventListener('click', onSignOut);
    }
  }

  // ---- MOBILE MENU (full screen; opened by ☰ or the Profile tab)
  const menu = document.querySelector('.mobile-menu');
  if (menu) {
    const identityHtml = user ? `
      <a class="mobile-identity" href="${isInstructor ? 'instructor.html?me' : 'dashboard.html#profile'}">
        <div class="mobile-avatar">${avatarHtml(user, 'mobile-avatar-letter')}</div>
        <div class="mobile-identity-text">
          <div class="mobile-identity-name">${escapeHtml(displayName)}</div>
          <div class="mobile-identity-meta">${isInstructor ? 'Instructor' : 'View profile &amp; settings'}</div>
        </div>
      </a>` : '';

    const row = (h, page, label) => `<a href="${h}"${page ? cur(page) : ''}>${label}${icon('next', 18)}</a>`;
    const linksHtml = `<div class="mobile-links">${user
      ? (isInstructor ? row(homeHref, 'instructor', 'My courses') : '') + row('courses.html', COURSE_PAGES, isInstructor ? 'Catalogue' : 'Courses') + (isInstructor ? '' :
        row('dashboard.html?tab=completed', 'certificates', 'Certificates') + row('dashboard.html', 'dashboard', 'Me') + row('resume.html', 'resume', 'My resume') +
        row('practice.html', 'practice', 'Practice lab') + row('leaderboard.html', 'leaderboard', 'Leaderboard'))
      : row('courses.html', 'courses', 'Courses') + row('practice.html', 'practice', 'Practice lab') +
        (IN_APP ? '' : row('blog.html', 'blog', 'Blog') + row('hire.html', 'hire', 'For companies')) +
        row('verify.html', 'verify', 'Verify a certificate') + (IN_APP ? row('contact.html', 'contact', 'Help and contact') : '')}</div>`;

    const secondaryHtml = user
      ? `<div class="mobile-secondary">
          <a href="verify.html"${cur('verify')}>Verify a certificate</a>
          <a href="contact.html"${cur('contact')}>Help and contact</a>
        </div>`
      : IN_APP ? '' : `<div class="mobile-secondary">
          <a href="about.html"${cur('about')}>About</a>
          <a href="contact.html"${cur('contact')}>Contact</a>
        </div>`;
    const legalHtml = user || IN_APP
      ? `<div class="mobile-legal">${POLICY_LINKS}</div>`
      : '';

    const actionsHtml = user
      ? '<button id="mobile-signout-btn" class="mobile-signout">Sign out</button>'
      : `<a href="login.html?signup=1" class="btn btn-accent">Sign up</a>
         <a href="login.html" class="btn btn-ghost-light">Sign in</a>`;

    menu.innerHTML = `
      <div class="mobile-head">
        <a href="${homeHref}" class="brand"><span class="brand-mark" aria-hidden="true"></span><span>Delhi School of Retail</span></a>
        <button class="mobile-close" aria-label="Close menu"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
      </div>
      ${identityHtml}
      ${linksHtml}
      ${secondaryHtml}
      ${themeSeg()}
      <div class="mobile-actions">${actionsHtml}</div>
      ${legalHtml}
    `;

    if (user && onSignOut) {
      document.getElementById('mobile-signout-btn')?.addEventListener('click', onSignOut);
    }
  }

  // ---- MOBILE BOTTOM TAB BAR (signed in only)
  let tabbar = document.querySelector('.tabbar');
  if (user) {
    if (!tabbar) {
      tabbar = document.createElement('nav');
      tabbar.className = 'tabbar';
      tabbar.setAttribute('aria-label', 'Main');
      document.body.appendChild(tabbar);
    }
    const tab = (href, ic, label, active) =>
      `<a href="${href}" class="tab-item${active ? ' is-current' : ''}"${active ? ' aria-current="page"' : ''}><span class="tab-icon">${icon(ic)}</span>${label}</a>`;
    const on = (pages) => pages.includes(currentPage);
    tabbar.innerHTML = isInstructor
      ? tab(homeHref, 'grid', 'My courses', on(['instructor'])) + tab('courses.html', 'shop', 'Catalogue', on(COURSE_PAGES)) + tab('instructor.html?me', 'user', 'Me', on(INSTRUCTOR_ME_PAGES))
      : tab('courses.html', 'grid', 'Courses', on(COURSE_PAGES)) + tab('dashboard.html?tab=completed', 'cert', 'Certificates', on(['certificates'])) + tab('dashboard.html', 'user', 'Me', on(ME_PAGES));
    document.body.classList.add('has-tabbar');
  } else {
    tabbar?.remove();
    document.body.classList.remove('has-tabbar');
  }

  renderFooter(!!user, { full: footerMode === 'full', homeHref, isInstructor });
  [navLinks, navCta, menu, document.querySelector('.tabbar'), document.querySelector('footer.site-footer')].forEach(fixLinks);
  document.querySelectorAll('.nav').forEach(n => n.classList.add('is-ready'));

  // Re-bind since markup was replaced
  setupNav();
}

const POLICY_LINKS = '<a href="terms.html">Terms</a><a href="privacy.html">Privacy</a><a href="refund.html">Refunds</a><a href="shipping.html">Delivery</a><a href="data-protection.html">Your data</a>';

/** Website: the full ink footer with a sign-up prompt. App, or signed in: one slim line. */
function renderFooter(signedIn, { full = false, homeHref = 'index.html', isInstructor = false } = {}) {
  const footer = document.querySelector('footer.site-footer');
  if (!footer) return;
  const year = new Date().getFullYear();
  const slim = IN_APP || (signedIn && !full);
  const owner = BUSINESS.legalName ? `${escapeHtml(BUSINESS.legalName)}. ` : '';
  footer.classList.toggle('is-slim', slim);
  footer.innerHTML = slim
    ? `<span>© ${year} ${owner}Delhi School of Retail</span>
       <span class="site-footer-slim-links"><a href="contact.html">Help</a><a href="verify.html">Verify a certificate</a>${POLICY_LINKS}</span>`
    : `<div class="sf-top">
         <h2 class="sf-title">Your next shift starts <span>smarter.</span></h2>
         <div class="sf-cta">
           ${signedIn
             ? `<a href="${homeHref}" class="btn btn-accent btn-lg">${isInstructor ? 'Open the instructor portal' : 'Continue learning'}</a>`
             : '<a href="login.html?signup=1" class="btn btn-accent btn-lg">Start learning</a>'}
           <a href="courses.html" class="btn sf-btn-out btn-lg">Browse courses</a>
         </div>
       </div>
       <div class="sf-cols">
         <div class="sf-about">
           <a href="index.html" class="brand"><span class="brand-mark" aria-hidden="true"></span><span>Delhi School of Retail</span></a>
           <p>AI-powered learning for India's retail employees, built by people who have worked the floor.</p>
         </div>
         <div><h3>Learn</h3><ul>
           <li><a href="courses.html">All courses</a></li>
           <li><a href="practice.html">Practice lab</a></li>
           <li><a href="verify.html">Verify a certificate</a></li>
           ${signedIn ? `<li><a href="${homeHref}">My home</a></li>` : '<li><a href="login.html">Sign in</a></li>'}</ul></div>
         <div><h3>For companies</h3><ul>
           <li><a href="hire.html">Campus hiring</a></li>
           <li><a href="verify.html">Verify a candidate</a></li></ul></div>
         <div><h3>Teach</h3><ul>
           <li><a href="instructor-login.html">Instructor sign in</a></li>
           <li><a href="contact.html?topic=instructor">Become an instructor</a></li></ul></div>
         <div><h3>Company</h3><ul>
           <li><a href="about.html">About us</a></li>
           <li><a href="contact.html">Contact us</a></li></ul></div>
       </div>
       <div class="sf-bot">
         <span>© ${year} ${owner}Delhi School of Retail. Made in India, for India's stores.</span>
         <span class="sf-legal"><a href="terms.html">Terms</a><a href="privacy.html">Privacy</a><a href="refund.html">Refunds</a><a href="shipping.html">Shipping</a><a href="data-protection.html">Data protection</a></span>
       </div>`;
}

export function getQueryParam(name) {
  return new URLSearchParams(window.location.search).get(name);
}

/* ============================================================
   signInWithGoogle — handles popup, falls back to redirect
   if popup is blocked (in-app browsers, mobile WebView, etc).

   On success, ensures the user doc exists in Firestore with
   role: 'learner' (idempotent). Returns the auth user.

   Usage in pages:
     const user = await signInWithGoogle({ auth, db, ... });

   Pass in the firestore methods and the provider to keep this
   module dependency-free at top level.
   ============================================================ */
export async function signInWithGoogle(deps) {
  const {
    auth, db, googleProvider,
    signInWithPopup, signInWithRedirect,
    doc, getDoc, setDoc, serverTimestamp
  } = deps;

  let cred;
  try {
    cred = await signInWithPopup(auth, googleProvider);
  } catch (err) {
    // Common reasons popup fails: in-app browser, popup blocker,
    // user closed popup. For the "blocked / unsupported" errors,
    // fall through to redirect. For "user cancelled", just bubble up.
    const fallbackCodes = [
      'auth/popup-blocked',
      'auth/popup-closed-by-user',
      'auth/cancelled-popup-request',
      'auth/operation-not-supported-in-this-environment'
    ];
    if (err.code === 'auth/popup-closed-by-user' || err.code === 'auth/cancelled-popup-request') {
      // User intentionally cancelled — don't fall back to redirect.
      throw err;
    }
    if (fallbackCodes.includes(err.code)) {
      // Switch to redirect — page will navigate, function effectively never returns.
      // The caller should handle getRedirectResult() on next page load.
      await signInWithRedirect(auth, googleProvider);
      return null;
    }
    throw err;
  }

  // Ensure the users/{uid} doc exists (first-time sign-in)
  await ensureUserDoc(cred.user, { db, doc, getDoc, setDoc, serverTimestamp });
  return cred.user;
}

/* ============================================================
   ensureUserDoc — creates users/{uid} if missing, with
   role: 'learner'. Idempotent and rules-safe.
   ============================================================ */
export async function ensureUserDoc(user, deps) {
  const { db, doc, getDoc, setDoc, serverTimestamp } = deps;
  if (!user) return;
  const ref = doc(db, 'users', user.uid);
  try {
    const snap = await getDoc(ref);
    if (!snap.exists()) {
      await setDoc(ref, {
        email: user.email || '',
        displayName: user.displayName || '',
        photoURL: user.photoURL || '',
        phone: '',
        city: '',
        role: 'learner',
        createdAt: serverTimestamp()
      });
    }
  } catch (err) {
    console.warn('[ensureUserDoc]', err.code, err.message);
  }
}

// Wait for first auth state result, return user (or null) once.
export function waitForAuth(auth, onAuthStateChanged) {
  return new Promise((resolve) => {
    const unsub = onAuthStateChanged(auth, (user) => {
      unsub();
      resolve(user);
    });
  });
}

export function formatDate(ts) {
  if (!ts) return '—';
  const d = ts.toDate ? ts.toDate() : new Date(ts);
  return d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
}

/* ============================================================
   countUp — animate a number from 0 to target over `duration` ms.
   Usage: countUp(document.getElementById('myEl'), 42)
   ============================================================ */
export function countUp(el, target, duration = 700) {
  if (!el) return;
  const start = 0;
  const startTime = performance.now();
  function frame(now) {
    const elapsed = now - startTime;
    const t = Math.min(elapsed / duration, 1);
    // easeOutCubic
    const eased = 1 - Math.pow(1 - t, 3);
    const value = Math.round(start + (target - start) * eased);
    el.textContent = value;
    if (t < 1) requestAnimationFrame(frame);
    else el.textContent = target;
  }
  requestAnimationFrame(frame);
}

/* ============================================================
   Streak helper — given a "last active date" YYYY-MM-DD string,
   returns the new streak object after a learning event today.

   Rules:
   - Same day as last active: no change
   - Exactly 1 day after last active: streak++
   - More than 1 day after: streak resets to 1
   - No previous streak: streak starts at 1
   ============================================================ */
export function bumpStreak(prev) {
  const today = todayKey();
  if (!prev || !prev.lastDate) {
    return { current: 1, longest: 1, lastDate: today };
  }
  if (prev.lastDate === today) {
    return prev;
  }
  const diff = daysBetween(prev.lastDate, today);
  let next;
  if (diff === 1) {
    next = {
      current: (prev.current || 0) + 1,
      longest: Math.max(prev.longest || 0, (prev.current || 0) + 1),
      lastDate: today
    };
  } else {
    next = {
      current: 1,
      longest: Math.max(prev.longest || 0, 1),
      lastDate: today
    };
  }
  return next;
}

export function todayKey() {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

function daysBetween(a, b) {
  const da = new Date(a + 'T00:00:00');
  const db = new Date(b + 'T00:00:00');
  return Math.round((db - da) / (1000 * 60 * 60 * 24));
}

/* ============================================================
   Certificate IDs — 9-char alphanumeric, uppercase only.
   Skip ambiguous characters: 0, O, 1, I, L.
   Stored without dashes (e.g. "K7P2NXF9R"). Displayed with
   dashes for readability ("K7P-2NX-F9R").
   ============================================================ */
const CERT_ALPHABET = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';

export function generateCertId() {
  let id = '';
  const arr = new Uint8Array(9);
  crypto.getRandomValues(arr);
  for (let i = 0; i < 9; i++) {
    id += CERT_ALPHABET[arr[i] % CERT_ALPHABET.length];
  }
  return id;
}

export function formatCertId(id) {
  if (!id || id.length !== 9) return id || '';
  return `${id.slice(0, 3)}-${id.slice(3, 6)}-${id.slice(6, 9)}`;
}

export function normalizeCertId(input) {
  if (!input) return '';
  return String(input).toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 9);
}

/* ============================================================
   Confetti — quick canvas burst, ~120 lime/black particles
   with gravity. Cleans up after itself. Used on course completion.
   ============================================================ */
export function confettiBurst() {
  const canvas = document.createElement('canvas');
  canvas.style.cssText = `
    position: fixed; inset: 0; pointer-events: none;
    z-index: 9999; width: 100vw; height: 100vh;
  `;
  document.body.appendChild(canvas);
  const ctx = canvas.getContext('2d');

  function resize() {
    canvas.width = window.innerWidth * devicePixelRatio;
    canvas.height = window.innerHeight * devicePixelRatio;
    ctx.scale(devicePixelRatio, devicePixelRatio);
  }
  resize();

  const colors = ['#C5F82A', '#0A0A0A', '#A8DD15', '#FFFFFF'];
  const particles = [];
  const W = window.innerWidth;
  const H = window.innerHeight;

  for (let i = 0; i < 120; i++) {
    particles.push({
      x: W / 2,
      y: H / 3,
      vx: (Math.random() - 0.5) * 16,
      vy: -Math.random() * 18 - 6,
      size: 6 + Math.random() * 6,
      color: colors[Math.floor(Math.random() * colors.length)],
      rot: Math.random() * Math.PI,
      vRot: (Math.random() - 0.5) * 0.3,
      opacity: 1
    });
  }

  let frames = 0;
  function tick() {
    frames++;
    ctx.clearRect(0, 0, W, H);
    let alive = 0;
    for (const p of particles) {
      p.vy += 0.55; // gravity
      p.x += p.vx;
      p.y += p.vy;
      p.rot += p.vRot;
      if (frames > 60) p.opacity -= 0.02;
      if (p.opacity > 0 && p.y < H + 50) {
        alive++;
        ctx.save();
        ctx.globalAlpha = Math.max(p.opacity, 0);
        ctx.translate(p.x, p.y);
        ctx.rotate(p.rot);
        ctx.fillStyle = p.color;
        ctx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size * 0.5);
        ctx.restore();
      }
    }
    if (alive > 0) {
      requestAnimationFrame(tick);
    } else {
      canvas.remove();
    }
  }
  tick();
}

/** Roles learners pick on the courses page; instructors tag courses with them. */
export const ROLES = [
  { id: 'associate', label: 'Store associate' },
  { id: 'cashier', label: 'Cashier' },
  { id: 'supervisor', label: 'Supervisor' },
  { id: 'vm', label: 'Visual merchandiser' }
];

/** Course level sets the order within a role's path. */
export const LEVELS = [
  { id: 1, label: 'Starter' },
  { id: 2, label: 'Core' },
  { id: 3, label: 'Advanced' }
];

/** Starter categories; instructors can add their own. */
export const DEFAULT_CATEGORIES = ['Customer service', 'Operations', 'Billing', 'Merchandising', 'Management'];

/** Tidy a typed category and reuse an existing one when only the case differs. */
export function normalizeCategory(input, known = []) {
  let c = String(input || '').replace(/\s+/g, ' ').trim().slice(0, 40);
  if (!c) return 'General';
  const match = known.find(k => k.toLowerCase() === c.toLowerCase());
  if (match) return match;
  return c.charAt(0).toUpperCase() + c.slice(1);
}

/** Categories in use, most courses first. */
export function categoriesFrom(courses) {
  const counts = new Map();
  courses.forEach(c => {
    const cat = (c.category || '').trim();
    if (cat) counts.set(cat, (counts.get(cat) || 0) + 1);
  });
  return [...counts.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).map(([c]) => c);
}

export function courseMinutes(c) {
  const lessons = Array.isArray(c.lessons) ? c.lessons : [];
  return lessons.reduce((sum, l) => sum + (parseInt(l?.duration, 10) || 0), 0);
}

/**
 * Course card (image first): cover with category, FREE and length on it,
 * then title, two-line description, instructor, and Enroll / Preview.
 * opts.enrollment: the viewer's enrollment doc, to show progress and Continue.
 * opts.demo: sample course, buttons lead to sign-up.
 */
/** Course price in whole rupees; 0 means free. */
export function coursePrice(c) {
  const p = Math.round(Number(c?.price) || 0);
  return p > 0 ? p : 0;
}
export function formatInr(n) { return `₹${Number(n || 0).toLocaleString('en-IN')}`; }

export function courseCardHtml(c, opts = {}) {
  const { enrollment = null, demo = false, showDesc = true } = opts;
  const id = encodeURIComponent(c.id);
  const preview = demo ? 'login.html?signup=1' : `course.html?id=${id}`;
  const price = coursePrice(c);
  const enrollHref = demo ? 'login.html?signup=1' : `course.html?id=${id}&${price ? 'buy' : 'enroll'}=1`;
  const n = Array.isArray(c.lessons) ? c.lessons.length : 0;
  const mins = courseMinutes(c);
  const done = enrollment ? new Set(enrollment.completedLessons || []) : null;
  const pct = enrollment && n
    ? Math.round(c.lessons.filter(l => done.has(l?.id)).length / n * 100)
    : 0;
  const by = c.instructorName ? escapeHtml(c.instructorName) : '';
  const initial = escapeHtml((c.instructorName || 'D').trim().charAt(0).toUpperCase());

  let actions;
  if (enrollment?.completed) {
    actions = `<a href="${preview}" class="btn btn-light">Review course</a>
      <a href="dashboard.html?tab=completed" class="btn btn-dark">Certificate</a>`;
  } else if (enrollment) {
    actions = `<a href="${preview}" class="btn btn-accent ccard-wide">Continue${pct ? ` · ${pct}%` : ''}</a>`;
  } else {
    actions = `<a href="${enrollHref}" class="btn btn-dark">${price ? `Buy ${formatInr(price)}` : 'Enroll free'}</a>
      <a href="${preview}" class="btn btn-light">Preview</a>`;
  }

  return fixLinksHtml(`
    <article class="ccard">
      <a href="${preview}" class="ccard-cover${c.heroImageUrl ? '' : ' is-empty'}" tabindex="-1" aria-hidden="true"
        ${c.heroImageUrl ? `style="background-image:url('${escapeHtml(c.heroImageUrl)}')"` : ''}></a>
      <div class="ccard-body">
        <div class="ccard-meta">
          <span class="ccard-cat">${escapeHtml(c.category || 'General')}</span>${mins ? `<span class="ccard-time">${mins} min</span>` : ''}
          ${enrollment ? '' : price ? `<span class="ccard-free is-paid">${formatInr(price)}</span>` : '<span class="ccard-free">Free</span>'}
        </div>
        <h3 class="ccard-title"><a href="${preview}">${escapeHtml(c.title || 'Untitled course')}</a></h3>
        ${showDesc && c.description ? `<p class="ccard-desc">${escapeHtml(c.description)}</p>` : ''}
        <div class="ccard-who">${by ? `<span class="ccard-av" aria-hidden="true">${initial}</span>${by} · ` : ''}${n} lesson${n === 1 ? '' : 's'}</div>
        ${enrollment && !enrollment.completed ? `<div class="ccard-prog" role="progressbar" aria-valuenow="${pct}" aria-valuemin="0" aria-valuemax="100"><span style="width:${pct}%"></span></div>` : ''}
        <div class="ccard-actions">${actions}</div>
      </div>
    </article>`);
}

