// XP, levels, badges and streak rules. Pure functions with no imports, shared
// by the browser (display) and the server (functions/api/progress), so both
// always agree. Dates are India time: the server runs in UTC.

export const XP = { lesson: 10, quizCorrect: 5, quizPerfect: 10, course: 100, streakDay: 5 };
export const MAX_FREEZES = 2;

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

/* ---------------------------------------------------------- dates (IST) */

const IST_OFFSET_MIN = 330;
const pad = (n) => String(n).padStart(2, '0');
function istParts(now = new Date()) {
  const d = new Date(now.getTime() + IST_OFFSET_MIN * 60000);
  return { y: d.getUTCFullYear(), m: d.getUTCMonth(), d: d.getUTCDate(), dow: d.getUTCDay() };
}
/** Today in India as YYYY-MM-DD. */
export function istDay(now = new Date()) {
  const p = istParts(now);
  return `${p.y}-${pad(p.m + 1)}-${pad(p.d)}`;
}
/** Monday of this week in India as YYYY-MM-DD (the weekly leaderboard key). */
export function istWeek(now = new Date()) {
  const p = istParts(now);
  const monday = new Date(Date.UTC(p.y, p.m, p.d - ((p.dow + 6) % 7)));
  return `${monday.getUTCFullYear()}-${pad(monday.getUTCMonth() + 1)}-${pad(monday.getUTCDate())}`;
}
export function daysBetween(a, b) {
  return Math.round((Date.parse(b + 'T00:00:00Z') - Date.parse(a + 'T00:00:00Z')) / 86400000);
}

/* ---------------------------------------------------------- levels and badges */

export function levelFor(xp = 0) {
  let i = LEVELS.length - 1;
  while (i > 0 && xp < LEVELS[i].min) i--;
  const cur = LEVELS[i];
  const next = LEVELS[i + 1] || null;
  return { ...cur, next, toNext: next ? next.min - xp : 0, progress: next ? (xp - cur.min) / (next.min - cur.min) : 1 };
}

export function badgesEarned(stats, streakCurrent = 0) {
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

/* ---------------------------------------------------------- state changes */

export function emptyGame(now = new Date()) {
  return { v: 1, xp: 0, weekXp: 0, weekKey: istWeek(now), level: 1, badges: {}, stats: { lessons: 0, courses: 0, perfect: 0, paths: 0, byCat: {} }, freezes: 1, freezeWeek: istWeek(now) };
}

/** Starting XP for learners who finished lessons before XP existed: counted once. */
export function backfillGame(enrollments, now = new Date()) {
  const game = emptyGame(now);
  for (const e of enrollments) {
    const lessons = Array.isArray(e.completedLessons) ? e.completedLessons.length : 0;
    game.stats.lessons += lessons;
    game.xp += lessons * XP.lesson;
    if (e.completed) {
      game.stats.courses += 1;
      game.xp += XP.course;
      const cat = String(e.courseCategory || '').trim();
      if (cat) game.stats.byCat[cat] = (game.stats.byCat[cat] || 0) + 1;
    }
  }
  game.badges = Object.fromEntries(badgesEarned(game.stats, 0).map(id => [id, istDay(now)]));
  game.level = levelFor(game.xp).n;
  return game;
}

/** Streak freezes ready: one added each week, up to MAX_FREEZES banked. */
export function freezesAvailable(game, now = new Date()) {
  const banked = Number(game?.freezes) || 0;
  return game?.freezeWeek === istWeek(now) ? banked : Math.min(MAX_FREEZES, banked + 1);
}

/** Streak as shown today: missed days are covered by available freezes. */
export function activeStreak(streak, game, now = new Date()) {
  if (!streak || !streak.current || !streak.lastDate) return 0;
  const missed = daysBetween(streak.lastDate, istDay(now)) - 1;
  if (missed <= 0) return streak.current;
  return missed <= freezesAvailable(game, now) ? streak.current : 0;
}

/**
 * Apply one learning event to a copy of the learner's state.
 * event: { type: 'lesson', quiz?: { correct, total } } | { type: 'course', category, pathComplete }
 * Returns { game, streak, gained, newDay, usedFreezes, newBadges, levelUp }.
 */
export function applyEvent(prevGame, prevStreak, event, now = new Date()) {
  const game = JSON.parse(JSON.stringify(prevGame || emptyGame(now)));
  game.stats = { lessons: 0, courses: 0, perfect: 0, paths: 0, byCat: {}, ...(game.stats || {}) };
  game.badges = game.badges || {};
  const before = levelFor(game.xp || 0).n;
  const today = istDay(now);
  const wk = istWeek(now);
  if (game.weekKey !== wk) { game.weekKey = wk; game.weekXp = 0; }
  if (game.freezeWeek !== wk) {
    game.freezes = Math.min(MAX_FREEZES, (Number(game.freezes) || 0) + 1);
    game.freezeWeek = wk;
  }

  let gained = 0;
  if (event.type === 'lesson') {
    game.stats.lessons += 1;
    gained += XP.lesson;
    const q = event.quiz;
    if (q && q.total > 0) {
      gained += q.correct * XP.quizCorrect;
      if (q.correct === q.total) { gained += XP.quizPerfect; game.stats.perfect += 1; }
    }
  } else if (event.type === 'course') {
    game.stats.courses += 1;
    gained += XP.course;
    const cat = String(event.category || '').trim();
    if (cat) game.stats.byCat[cat] = (game.stats.byCat[cat] || 0) + 1;
    if (event.pathComplete) game.stats.paths += 1;
  }

  // Streak: first activity of the day moves it on; freezes cover missed days
  let streak = prevStreak || null;
  let newDay = false, usedFreezes = 0;
  if (streak?.lastDate !== today) {
    newDay = true;
    let current = 1;
    if (streak?.lastDate) {
      const missed = daysBetween(streak.lastDate, today) - 1;
      if (missed <= 0) current = (streak.current || 0) + 1;
      else if (missed <= game.freezes) { usedFreezes = missed; game.freezes -= missed; current = (streak.current || 0) + 1; }
    }
    streak = { current, longest: Math.max(streak?.longest || 0, current), lastDate: today };
    gained += XP.streakDay;
  }

  game.xp = (game.xp || 0) + gained;
  game.weekXp = (game.weekXp || 0) + gained;
  const newBadges = badgesEarned(game.stats, streak.current).filter(id => !game.badges[id]);
  newBadges.forEach(id => { game.badges[id] = today; });
  game.level = levelFor(game.xp).n;
  return { game, streak, gained, newDay, usedFreezes, newBadges, levelUp: game.level > before ? game.level : null };
}

/* ---------------------------------------------------------- leaderboard row */

export function shortName(name) {
  const parts = String(name || '').trim().split(/\s+/).filter(Boolean);
  if (!parts.length) return 'Learner';
  return parts.length > 1 ? `${parts[0]} ${parts[parts.length - 1][0].toUpperCase()}.` : parts[0];
}

export function storeKeyFor(store, city) {
  const norm = (s) => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  return store ? `${norm(store)}|${norm(city)}` : '';
}

/** The public leaderboard row for a learner, or null if they chose to hide. */
export function boardRow(user, fallbackName = '') {
  if (user.showOnBoard === false) return null;
  const game = user.game || {};
  const store = String(user.store || '').trim().slice(0, 60);
  const city = String(user.city || '').trim().slice(0, 40);
  return {
    name: shortName(user.displayName || fallbackName || String(user.email || '').split('@')[0]).slice(0, 40),
    xp: Math.max(0, Math.round(game.xp || 0)),
    weekXp: Math.max(0, Math.round(game.weekXp || 0)),
    weekKey: game.weekKey || istWeek(),
    level: levelFor(game.xp || 0).n,
    store,
    city,
    storeKey: storeKeyFor(store, city),
    updatedAt: Date.now()
  };
}
