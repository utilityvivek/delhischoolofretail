// Gamification in the browser: shows XP, levels, badges and streaks, and asks
// the server to record progress.
//
// The server (functions/api/progress, /game, /certificate) is the only place
// XP, lesson progress, certificates and leaderboard rows are written once
// FIREBASE_SERVICE_ACCOUNT is set on Cloudflare. Until then the server answers
// "not-configured" and the older in-browser path below is used, so the site
// keeps working during the switch.
import { db, auth, doc, getDoc, setDoc, deleteDoc, collection, query, where, getDocs } from './firebase.js?v=20261016-a';
import { escapeHtml } from './util.js?v=20261016-d';
import { XP, LEVELS, BADGES, levelFor, nextBadgeHint, applyEvent, backfillGame, boardRow, shortName, storeKeyFor, freezesAvailable } from './game-rules.js?v=20261016-a';

export { XP, LEVELS, BADGES, levelFor, nextBadgeHint, shortName, storeKeyFor, freezesAvailable };

let serverOff = false;  // the server said it isn't set up yet; don't ask again on this page

/** POST to our server with the learner's sign-in token. Returns { notConfigured: true } before setup. */
async function api(path, body) {
  if (serverOff) return { notConfigured: true };
  const user = auth.currentUser;
  if (!user) throw new Error('Sign in again to continue');
  let res;
  try {
    res = await fetch(path, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${await user.getIdToken()}` },
      body: JSON.stringify(body || {})
    });
  } catch {
    throw new Error('No connection. Check your internet and try again.');
  }
  const data = await res.json().catch(() => null);
  // 'not-configured' from our server, or no server code at all (static host answers 404/405/501)
  if ((res.status === 503 && data?.error === 'not-configured') || (!data && [404, 405, 501].includes(res.status))) {
    serverOff = true;
    return { notConfigured: true };
  }
  if (!res.ok) {
    const err = new Error(data?.error || `Something went wrong (${res.status})`);
    err.status = res.status;
    throw err;
  }
  return data;
}

const badgeObjects = (ids) => (ids || []).map(id => BADGES.find(b => b.id === id)).filter(Boolean);

/**
 * Record a finished lesson on the server. answers: first-try quiz picks.
 * Returns the server result, or { notConfigured: true }.
 */
export async function completeLesson(courseId, lessonId, answers) {
  const r = await api('/api/progress/lesson', { courseId, lessonId, answers });
  if (r.notConfigured) return r;
  return { ...r, newBadges: badgeObjects(r.newBadges), xp: r.game?.xp || 0 };
}

/** Issue a missing certificate on the server. Returns the ID, or null before setup. */
export async function issueCertificate(courseId) {
  const r = await api('/api/certificate/issue', { courseId });
  return r.notConfigured ? null : r.certId;
}

export function badgeHtml(id, { small = false } = {}) {
  const b = BADGES.find(x => x.id === id);
  if (!b) return '';
  return `<span class="gbadge${small ? ' sm' : ''}" title="${escapeHtml(b.name)}: ${escapeHtml(b.desc)}"><span>${escapeHtml(b.code)}</span></span>`;
}

/** Load the learner's game state; the server sets it up on first use. */
export async function loadGame(uid) {
  const snap = await getDoc(doc(db, 'users', uid));
  const data = snap.exists() ? snap.data() : {};
  if (data.game?.v) return { user: data, game: data.game };
  const r = await api('/api/game/sync').catch(err => { console.warn('[game sync]', err.message); return null; });
  if (r && !r.notConfigured && r.game) return { user: { ...data, game: r.game }, game: r.game };
  if (r?.notConfigured) return legacyInit(uid, data);
  return { user: data, game: data.game || null };
}

/** Refresh the learner's public leaderboard row after a profile change. */
export async function syncLeaderboard(uid, user) {
  const r = await api('/api/game/sync');
  if (r.notConfigured) return legacySyncBoard(uid, user);
}

/** Small "+10 XP" pop near the bottom of the screen. */
export function showXpPop(amount) {
  if (!amount) return;
  const el = document.createElement('div');
  el.className = 'xp-pop';
  el.textContent = `+${amount} XP`;
  document.body.appendChild(el);
  requestAnimationFrame(() => el.classList.add('show'));
  setTimeout(() => { el.classList.remove('show'); setTimeout(() => el.remove(), 400); }, 1600);
}

/* ------------------------------------------------------------------
   Older in-browser path, used only while the server key isn't set up.
   Once the stricter Firestore rules are published these writes are
   refused, which is intended.
   ------------------------------------------------------------------ */

async function legacyInit(uid, data) {
  const snap = await getDocs(query(collection(db, 'enrollments'), where('userId', '==', uid)));
  const game = backfillGame(snap.docs.map(d => d.data()));
  // Refused once the stricter rules are live; the XP still shows on the page
  await setDoc(doc(db, 'users', uid), { game }, { merge: true }).catch(err => console.warn('[game init]', err.code || err.message));
  const user = { ...data, game };
  legacySyncBoard(uid, user).catch(() => {});
  return { user, game };
}

export async function legacyRecordProgress(uid, event) {
  const { user, game } = await loadGame(uid);
  const r = applyEvent(game, user.streak, event);
  await setDoc(doc(db, 'users', uid), { game: r.game, streak: r.streak }, { merge: true });
  legacySyncBoard(uid, { ...user, game: r.game }).catch(err => console.warn('[leaderboard sync]', err.code || err.message));
  return {
    gained: r.gained, xp: r.game.xp, game: r.game, streak: r.streak, usedFreezes: r.usedFreezes,
    levelUp: r.levelUp ? LEVELS.find(l => l.n === r.levelUp) : null,
    newBadges: badgeObjects(r.newBadges)
  };
}

async function legacySyncBoard(uid, user) {
  const ref = doc(db, 'leaderboard', uid);
  const row = boardRow(user, auth.currentUser?.displayName || '');
  if (!row) { await deleteDoc(ref).catch(() => {}); return; }
  await setDoc(ref, row);
}
