// POST /api/game/sync
// Sets up XP for learners who finished lessons before XP existed (counted
// once), then refreshes their public leaderboard row from their profile
// (name, store, city, hidden or not). Never adds XP on its own.
import { json, handle, requireUser } from '../../_lib/auth.js';
import { firestore, adminConfigured, inTransaction } from '../../_lib/firestore.js';
import { backfillGame, boardRow } from '../../../js/game-rules.js';

export const onRequestPost = handle(async ({ request, env }) => {
  if (!adminConfigured(env)) return json({ error: 'not-configured' }, 503);
  const user = await requireUser(request, env);
  const db = firestore(env);
  const myEnrollments = await db.where('enrollments', 'userId', user.uid);
  let out = null;

  await inTransaction(db, async (tx) => {
    const userDoc = (await db.get(`users/${user.uid}`, tx)) || {};
    const writes = [];
    let game = userDoc.game;
    if (!game?.v) {
      game = backfillGame(myEnrollments);
      writes.push(db.patch(`users/${user.uid}`, { game }));
    }
    const row = boardRow({ ...userDoc, game }, user.name);
    writes.push(row ? db.set(`leaderboard/${user.uid}`, row) : db.remove(`leaderboard/${user.uid}`));
    out = { game, streak: userDoc.streak || null };
    return writes;
  });

  return json(out);
});
