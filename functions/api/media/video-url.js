// POST /api/media/video-url  { courseId, lessonId }  or  { key }
// Videos live in a private R2 bucket with no public address. This hands out a
// link to one of them that stops working after an hour: for a lesson, to a
// learner enrolled in the course or to the course's instructor; for { key },
// only to the instructor who uploaded it (previewing in the course editor).
import { json, handle, requireUser, requireEnv, hmacHex, HttpError } from '../../_lib/auth.js';

const LINK_SECONDS = 60 * 60;

export const onRequestPost = handle(async ({ request, env }) => {
  requireEnv(env, ['VIDEOS', 'MEDIA_SIGNING_KEY']);
  const { uid, token } = await requireUser(request, env);
  const { courseId = '', lessonId = '', key: ownKey = '' } = await request.json().catch(() => ({}));

  let key;
  if (ownKey) {
    if (!new RegExp(`^videos/${uid}/[^/]+$`).test(ownKey)) throw new HttpError(403, 'You can only preview videos you uploaded');
    key = ownKey;
  } else {
    // Read with the learner's own sign-in, so Firestore's rules decide what they can see
    const projectId = env.FIREBASE_PROJECT_ID || 'retail-learning-marketplace';
    const read = (path) => fetch(`https://firestore.googleapis.com/v1/projects/${projectId}/databases/(default)/documents/${path}`, { headers: { Authorization: `Bearer ${token}` } });
    if (!/^[\w-]{1,128}$/.test(courseId)) throw new HttpError(400, 'Unknown course');
    const res = await read(`courses/${courseId}`);
    if (!res.ok) throw new HttpError(404, 'Course not found');
    const course = (await res.json()).fields || {};
    const instructorId = course.instructorId?.stringValue || '';
    const lesson = (course.lessons?.arrayValue?.values || []).map(v => v.mapValue?.fields || {}).find(l => l.id?.stringValue === lessonId);
    const ref = lesson?.bunnyUrl?.stringValue || '';
    // Only the course instructor's own uploads can be shown in their course
    if (!ref.startsWith(`r2:videos/${instructorId}/`)) throw new HttpError(404, 'Video not found');
    if (uid !== instructorId && !(await read(`enrollments/${uid}_${courseId}`)).ok) throw new HttpError(403, 'Enroll in this course to watch');
    key = ref.slice(3);
  }

  const expires = Math.floor(Date.now() / 1000) + LINK_SECONDS;
  const sig = await hmacHex(env.MEDIA_SIGNING_KEY, `${key}:${expires}`);
  return json({ url: `/api/media/video?k=${encodeURIComponent(key)}&e=${expires}&s=${sig}`, expires });
});
