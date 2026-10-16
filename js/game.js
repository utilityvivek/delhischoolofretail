// Gamification: XP, levels, badges, streak freezes and the leaderboards.
//
// Everything lives on the learner's own users/{uid} doc under `game`, plus a
// small public mirror at leaderboard/{uid} (first name, store, XP) that other
// signed-in learners can read. XP is only awarded the first time a lesson or
// course is finished, so repeating content earns nothing.
import { db, auth, doc, getDoc, setDoc, deleteDoc, collection, query, where, getDocs } from './firebase.js?v=20261016-a';
import { todayKey, weekKey, freezesAvailable, daysBetweenKeys, MAX_FREEZES, escapeHtml } from './util.js?v=20261016-b';

export const XP = { lesson: 10, quizCorrect: 5, quizPerfect: 10, course: 100, streakDay: 5 };

export const LEVELS = [
  { n: 1, name: 'Trainee', min: 0 },
  { n: 2, name: 'Floor Pro', min: 200 },
  { n: 3, name: 'Store Star', min: 600 },
  { n: 4, name: 'Shift Lead', min: 1200 },
  { n: 5, name: 'Store Captain', min: 2000 },
  { n: 6, name: 'Retail Legend', min: 3500 }
];

export const BADGES = [
  { id: 'first-step', code: '1st', name: 'First step', desc: 'Finish your first lesson' },
  { id: 'certified', code: 'C1', name: 'Certified', desc: 'Finish your first course' },
  { id: 'hat-trick', code: '3C', name: 'Hat-trick', desc: 'Finish 3 courses' },
  { id: 'five-star', code: '5C', name: 'Five star', desc: 'Finish 5 courses' },
  { id: 'sharp', code: '100', name: 'Sharp shooter', desc: 'Get every quiz question right first time' },
  { id: 'week-streak', code: '7D', name: 'Week warrior', desc: 'Keep a 7-day streak' },
  { id: 'month-streak', code: '30D', name: 'Month master', desc: 'Keep a 30-day streak' },
  { id: 'specialist', code: 'SP', name: 'Specialist', desc: 'Finish 3 courses in one category' },
  { id: 'path', code: 'PATH', name: 'Path finisher', desc: 'Finish every course in a role path' }
];

/** Level for an XP total, with progress towards the next one. */
export function levelFor(xp = 0) {
  let i = LEVELS.length - 1;
  while (i > 0 && xp < LEVELS[i].min) i--;
  const cur = LEVELS[i];
  const next = LEVELS[i + 1] || null;
  return {
    ...cur,
    next,
    toNext: next ? next.min - xp : 0,
    progress: next ? (xp - cur.min) / (next.min - cur.min) : 1
  };
}

/** Badges whose rule is met by these stats and streak. */
function badgesEarned(stats, streakCurrent) {
  const s = stats || {};
  const topCat = Math.max(0, ...Object.values(s.byCat || {}));
  const ok = {
    'first-step': (s.lessons || 0) >= 1,
    'certified': (s.courses || 0) >= 1,
    'hat-trick': (s.courses || 0) >= 3,
    'five-star': (s.courses || 0) >= 5,
    'sharp': (s.perfect || 0) >= 1,
    'week-streak': streakCurrent >= 7,
    'month-streak': streakCurrent >= 30,
    'specialist': topCat >= 3,
    'path': (s.paths || 0) >= 1
  };
  return BADGES.filter(b => ok[b.id]).map(b => b.id);
}

/** What the learner still needs for their closest locked badge. */
export function nextBadgeHint(game, streakCurrent = 0) {
  const s = game?.stats || {};
  const have = game?.badges || {};
  const hints = [
    ['certified', 1 - (s.courses || 0), n => `Finish ${n} course to unlock Certified`],
    ['hat-trick', 3 - (s.courses || 0), n => `Finish ${n} more course${n === 1 ? '' : 's'} to unlock Hat-trick`],
    ['week-streak', 7 - streakCurrent, n => `Learn ${n} more day${n === 1 ? '' : 's'} in a row to unlock Week warrior`],
    ['specialist', 3 - Math.max(0, ...Object.values(s.byCat || {})), n => `Finish ${n} more course${n === 1 ? '' : 's'} in one category to unlock Specialist`],
    ['five-star', 5 - (s.courses || 0), n => `Finish ${n} more course${n === 1 ? '' : 's'} to unlock Five star`],
    ['month-streak', 30 - streakCurrent, n => `Learn ${n} more days in a row to unlock Month master`]
  ].filter(([id, n]) => !have[id] && n > 0).sort((a, b) => a[1] - b[1]);
  return hints.length ? hints[0][2](hints[0][1]) : '';
}

export function badgeHtml(id, { small = false } = {}) {
  const b = BADGES.find(x => x.id === id);
  if (!b) return '';
  return `<span class="gbadge${small ? ' sm' : ''}" title="${escapeHtml(b.name)}: ${escapeHtml(b.desc)}"><span>${escapeHtml(b.code)}</span></span>`;
}

function emptyGame() {
  return { v: 1, xp: 0, weekXp: 0, weekKey: weekKey(), badges: {}, stats: { lessons: 0, courses: 0, perfect: 0, paths: 0, byCat: {} }, freezes: 1, freezeWeek: weekKey() };
}

/**
 * Learners who used the site before gamification get credit for what they
 * already finished: 10 XP per lesson and 100 per course, counted once.
 */
async function backfill(uid) {
  const game = emptyGame();
  try {
    const snap = await getDocs(query(collection(db, 'enrollments'), where('userId', '==', uid)));
    snap.docs.forEach(d => {
      const e = d.data();
      const lessons = Array.isArray(e.completedLessons) ? e.completedLessons.length : 0;
      game.stats.lessons += lessons;
      game.xp += lessons * XP.lesson;
      if (e.completed) {
        game.stats.courses += 1;
        game.xp += XP.course;
        const cat = (e.courseCategory || '').trim();
        if (cat) game.stats.byCat[cat] = (game.stats.byCat[cat] || 0) + 1;
      }
    });
  } catch (err) {
    console.warn('[game backfill]', err.code || err.message);
  }
  return game;
}

/** Load the learner's game state, creating it (with backfill) on first use. */
export async function loadGame(uid) {
  const ref = doc(db, 'users', uid);
  const snap = await getDoc(ref);
  const data = snap.exists() ? snap.data() : {};
  if (data.game?.v) return { user: data, game: data.game };
  const game = await backfill(uid);
  game.badges = Object.fromEntries(badgesEarned(game.stats, 0).map(id => [id, todayKey()]));
  await setDoc(ref, { game }, { merge: true });
  const user = { ...data, game };
  syncLeaderboard(uid, user).catch(() => {});
  return { user, game };
}

/** Move the streak forward for today, spending freezes on missed days. */
function advanceStreak(prev, game) {
  const today = todayKey();
  const wk = weekKey();
  if (game.freezeWeek !== wk) {
    game.freezes = Math.min(MAX_FREEZES, (Number(game.freezes) || 0) + 1);
    game.freezeWeek = wk;
  }
  if (prev?.lastDate === today) return { streak: prev, newDay: false, usedFreezes: 0 };
  let current = 1;
  let usedFreezes = 0;
  if (prev?.lastDate) {
    const missed = daysBetweenKeys(prev.lastDate, today) - 1;
    if (missed <= 0) current = (prev.current || 0) + 1;
    else if (missed <= game.freezes) {
      usedFreezes = missed;
      game.freezes -= missed;
      current = (prev.current || 0) + 1;
    }
  }
  return {
    streak: { current, longest: Math.max(prev?.longest || 0, current), lastDate: today },
    newDay: true,
    usedFreezes
  };
}

/**
 * Record progress and award XP. event:
 *   { type: 'lesson', quiz?: { correct, total } }
 *   { type: 'course', category?, pathComplete? }
 * Returns { gained, xp, level, levelUp, newBadges, streak, usedFreezes }.
 */
export async function recordProgress(uid, event) {
  const { user, game: loaded } = await loadGame(uid);
  const game = JSON.parse(JSON.stringify(loaded));
  game.stats = { lessons: 0, courses: 0, perfect: 0, paths: 0, byCat: {}, ...(game.stats || {}) };
  game.badges = game.badges || {};
  const before = levelFor(game.xp || 0);

  const wk = weekKey();
  if (game.weekKey !== wk) { game.weekKey = wk; game.weekXp = 0; }

  let gained = 0;
  if (event.type === 'lesson') {
    game.stats.lessons += 1;
    gained += XP.lesson;
    if (event.quiz && event.quiz.total > 0) {
      gained += event.quiz.correct * XP.quizCorrect;
      if (event.quiz.correct === event.quiz.total) {
        gained += XP.quizPerfect;
        game.stats.perfect += 1;
      }
    }
  } else if (event.type === 'course') {
    game.stats.courses += 1;
    gained += XP.course;
    const cat = (event.category || '').trim();
    if (cat) game.stats.byCat[cat] = (game.stats.byCat[cat] || 0) + 1;
    if (event.pathComplete) game.stats.paths += 1;
  }

  const { streak, newDay, usedFreezes } = advanceStreak(user.streak, game);
  if (newDay) gained += XP.streakDay;

  game.xp = (game.xp || 0) + gained;
  game.weekXp = (game.weekXp || 0) + gained;

  const newBadges = badgesEarned(game.stats, streak.current).filter(id => !game.badges[id]);
  newBadges.forEach(id => { game.badges[id] = todayKey(); });

  const after = levelFor(game.xp);
  game.level = after.n;

  await setDoc(doc(db, 'users', uid), { game, streak }, { merge: true });
  syncLeaderboard(uid, { ...user, game, streak }).catch(err => console.warn('[leaderboard sync]', err.code || err.message));

  return {
    gained,
    xp: game.xp,
    game,
    level: after,
    levelUp: after.n > before.n ? after : null,
    newBadges: newBadges.map(id => BADGES.find(b => b.id === id)),
    streak,
    usedFreezes
  };
}

/** "Vivek Kumar" -> "Vivek K." so full names never go public. */
export function shortName(name) {
  const parts = String(name || '').trim().split(/\s+/).filter(Boolean);
  if (!parts.length) return 'Learner';
  return parts.length > 1 ? `${parts[0]} ${parts[parts.length - 1][0].toUpperCase()}.` : parts[0];
}

export function storeKeyFor(store, city) {
  const norm = (s) => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  return store ? `${norm(store)}|${norm(city)}` : '';
}

/** Keep the public leaderboard row in step with the learner's doc. */
export async function syncLeaderboard(uid, user) {
  const ref = doc(db, 'leaderboard', uid);
  if (user.showOnBoard === false) {
    await deleteDoc(ref).catch(() => {});
    return;
  }
  const game = user.game || {};
  const name = shortName(user.displayName || auth.currentUser?.displayName || (user.email || '').split('@')[0]);
  const store = String(user.store || '').trim().slice(0, 60);
  const city = String(user.city || '').trim().slice(0, 40);
  await setDoc(ref, {
    name: name.slice(0, 40),
    xp: Math.max(0, Math.round(game.xp || 0)),
    // A stale week key keeps inactive learners off this week's board
    weekXp: Math.max(0, Math.round(game.weekXp || 0)),
    weekKey: game.weekKey || weekKey(),
    level: levelFor(game.xp || 0).n,
    store,
    city,
    storeKey: storeKeyFor(store, city),
    updatedAt: Date.now()
  });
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

export { freezesAvailable };
