// POST /api/instructor/stats
// For the signed-in instructor: how many learners joined and finished each of
// their courses. Only counts leave the server; learners' records stay private.
import { json, handle, requireUser, HttpError } from '../../_lib/auth.js';
import { firestore, adminConfigured } from '../../_lib/firestore.js';

export const onRequestPost = handle(async ({ request, env }) => {
  if (!adminConfigured(env)) return json({ error: 'not-configured' }, 503);
  const { uid } = await requireUser(request, env);
  const db = firestore(env);
  const me = await db.get(`users/${uid}`);
  if (me?.role !== 'instructor') throw new HttpError(403, 'Only instructors can see course numbers');

  const mine = (await db.where('courses', 'instructorId', uid)).slice(0, 100);
  const rows = await Promise.all(mine.map(async (c) => {
    const [enrolled, completed] = await Promise.all([
      db.count('enrollments', [['courseId', c.id]]),
      db.count('enrollments', [['courseId', c.id], ['completed', true]])
    ]);
    return [c.id, { enrolled, completed }];
  }));
  return json({ courses: Object.fromEntries(rows) });
});
