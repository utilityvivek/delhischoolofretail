// POST /api/certificate/issue  { courseId }
// Issues the certificate for a course the learner has finished, if it
// doesn't have one yet (courses finished before certificates moved to the
// server). Certificates can only be created here.
import { json, handle, requireUser, HttpError } from '../../_lib/auth.js';
import { firestore, adminConfigured, inTransaction } from '../../_lib/firestore.js';
import { newCertId, certName, cleanId, certificateDoc } from '../../_lib/progress.js';

export const onRequestPost = handle(async ({ request, env }) => {
  if (!adminConfigured(env)) return json({ error: 'not-configured' }, 503);
  const user = await requireUser(request, env);
  const body = await request.json().catch(() => ({}));
  const courseId = cleanId(body.courseId, 'course');
  const db = firestore(env);
  const enrollPath = `enrollments/${user.uid}_${courseId}`;
  const course = (await db.get(`courses/${courseId}`)) || {};
  let certId = null;

  await inTransaction(db, async (tx) => {
    const enrollment = await db.get(enrollPath, tx);
    if (!enrollment || enrollment.userId !== user.uid) throw new HttpError(403, 'Enroll in the course first');
    if (!enrollment.completed) throw new HttpError(403, 'Finish the course first');
    if (enrollment.certId) { certId = enrollment.certId; return []; }
    if (!course.title) course.title = enrollment.courseTitle;
    const userDoc = (await db.get(`users/${user.uid}`, tx)) || {};
    const now = new Date();
    certId = newCertId();
    return [
      db.create(`certificates/${certId}`, certificateDoc({ certId, uid: user.uid, recipientName: certName(user, userDoc), courseId, course, now })),
      db.patch(enrollPath, { certId, certIssuedAt: now })
    ];
  });

  return json({ certId });
});
