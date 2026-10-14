// Shared UI utilities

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

export function setupNav() {
  const toggle = document.querySelector('.nav-toggle');
  const menu = document.querySelector('.mobile-menu');
  const closeBtn = document.querySelector('.mobile-close');

  if (toggle && menu) {
    toggle.addEventListener('click', () => {
      menu.classList.add('open');
      toggle.classList.add('open');
      document.body.style.overflow = 'hidden';
    });
  }
  if (closeBtn && menu) {
    closeBtn.addEventListener('click', () => {
      menu.classList.remove('open');
      toggle?.classList.remove('open');
      document.body.style.overflow = '';
    });
  }
  // close on link tap
  menu?.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    menu.classList.remove('open');
    document.body.style.overflow = '';
  }));
}

/**
 * Reflect auth state in the nav (both desktop CTA + mobile menu).
 * Call this from every page on auth state change.
 *
 * options:
 *   - role: 'learner' | 'instructor' (controls dashboard link target)
 *   - onSignOut: function called when "Sign out" is clicked
 *   - currentPage: 'home'|'courses'|'dashboard'|'instructor'|'course' (for is-current)
 */
export function applyAuthToNav(user, options = {}) {
  const { role = 'learner', onSignOut, currentPage } = options;
  const dashHref = role === 'instructor' ? 'instructor.html' : 'dashboard.html';

  // ---- DESKTOP CTA
  const navCta = document.querySelector('.nav-cta');
  if (navCta) {
    const toggle = navCta.querySelector('.nav-toggle');
    if (user) {
      navCta.innerHTML = `
        <a href="${dashHref}" class="btn btn-ghost">${role === 'instructor' ? 'My courses' : 'My dashboard'}</a>
        <button id="nav-signout-btn" class="btn btn-dark">Sign out</button>
      `;
    } else {
      navCta.innerHTML = `
        <a href="login.html" class="btn btn-ghost">Sign in</a>
        <a href="login.html" class="btn btn-dark">Get started</a>
      `;
    }
    if (toggle) navCta.appendChild(toggle);
    else {
      const btn = document.createElement('button');
      btn.className = 'nav-toggle';
      btn.setAttribute('aria-label', 'Open menu');
      btn.innerHTML = '<span></span><span></span>';
      navCta.appendChild(btn);
    }

    if (onSignOut) {
      document.getElementById('nav-signout-btn')?.addEventListener('click', onSignOut);
    }
  }

  // ---- MOBILE MENU
  const menu = document.querySelector('.mobile-menu');
  if (menu) {
    const closeBtnHtml = '<button class="mobile-close" aria-label="Close menu">✕</button>';

    // User identity strip at the top (only when signed in)
    let identityHtml = '';
    if (user) {
      const displayName = user.displayName || (user.email ? user.email.split('@')[0] : 'You');
      const initial = (displayName[0] || '?').toUpperCase();
      const avatarHtml = user.photoURL
        ? `<img src="${user.photoURL}" alt="" class="mobile-avatar-img" onerror="this.replaceWith(Object.assign(document.createElement('span'),{className:'mobile-avatar-letter',textContent:'${initial}'}))">`
        : `<span class="mobile-avatar-letter">${initial}</span>`;
      identityHtml = `
        <div class="mobile-identity">
          <div class="mobile-avatar">${avatarHtml}</div>
          <div class="mobile-identity-text">
            <div class="mobile-identity-name">${escapeHtml(displayName)}</div>
            <div class="mobile-identity-meta">${role === 'instructor' ? 'Instructor' : 'Learner'}</div>
          </div>
        </div>
      `;
    }

    // Primary links
    let linksHtml = '<div class="mobile-links">';
    linksHtml += `<a href="index.html"${currentPage === 'home' ? ' class="is-current"' : ''}>Home</a>`;
    linksHtml += `<a href="courses.html"${currentPage === 'courses' ? ' class="is-current"' : ''}>Courses</a>`;
    if (user) {
      linksHtml += `<a href="${dashHref}"${(currentPage === 'dashboard' || currentPage === 'instructor') ? ' class="is-current"' : ''}>${role === 'instructor' ? 'My courses' : 'Dashboard'}</a>`;
    } else {
      linksHtml += `<a href="index.html#why">Why us</a>`;
    }
    linksHtml += '</div>';

    // Secondary links — quieter typography
    let secondaryHtml = `
      <div class="mobile-secondary">
        <a href="about.html"${currentPage === 'about' ? ' class="is-current"' : ''}>About</a>
        <a href="verify.html"${currentPage === 'verify' ? ' class="is-current"' : ''}>Verify certificate</a>
        <a href="contact.html"${currentPage === 'contact' ? ' class="is-current"' : ''}>Contact</a>
      </div>
    `;

    // Bottom actions
    let actionsHtml = '';
    if (user) {
      actionsHtml = `<button id="mobile-signout-btn" class="btn btn-ghost-light">Sign out</button>`;
    } else {
      actionsHtml = `
        <a href="login.html" class="btn btn-accent">Get started — it's free</a>
        <a href="login.html" class="btn btn-ghost-light">Sign in</a>
      `;
    }

    menu.innerHTML = `
      ${closeBtnHtml}
      ${identityHtml}
      ${linksHtml}
      ${secondaryHtml}
      <div class="mobile-actions">${actionsHtml}</div>
    `;

    if (user && onSignOut) {
      document.getElementById('mobile-signout-btn')?.addEventListener('click', onSignOut);
    }
  }

  // Re-bind nav toggle since we may have replaced markup
  setupNav();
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
