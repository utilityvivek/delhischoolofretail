// POST /api/video/play  { courseId, lessonId }  or  { url }
// Checks who is asking, then returns a Mux player address that works for a few
// hours. For a lesson: a learner enrolled in the course (and paid, if it has a
// price) or the course's instructor. For { url }: only the instructor who
// uploaded it, to preview a video in the course editor.
import { json, handle, requireUser, requireEnv, HttpError } from '../../_lib/auth.js';
import { readAs } from '../../_lib/firestore.js';
import { cleanId, needsPayment } from '../../_lib/progress.js';
import { MUX_KEYS, muxId, playerUrl } from '../../_lib/mux.js';

export const onRequestPost = handle(async ({ request, env }) => {
  requireEnv(env, MUX_KEYS);
  const { uid, token } = await requireUser(request, env);
  const body = await request.json().catch(() => ({}));
  let ref = body.url, owner = uid;

  if (!ref) {
    const courseId = cleanId(body.courseId, 'course');
    const lessonId = cleanId(body.lessonId, 'lesson');
    // Read with the learner's own sign-in, so Firestore's rules apply
    const course = await readAs(env, token, `courses/${courseId}`);
    const lesson = (course?.lessons || []).find(l => l.id === lessonId);
    if (!lesson) throw new HttpError(404, 'Lesson not found');
    ref = lesson.bunnyUrl;
    owner = course.instructorId;
    if (uid !== owner) {
      const enrollment = await readAs(env, token, `enrollments/${uid}_${courseId}`);
      if (!enrollment) throw new HttpError(403, 'Enroll in this course to watch.');
      if (needsPayment(course, enrollment)) throw new HttpError(403, 'This is a paid course. Buy it or use a sponsor link to watch.');
    }
  }

  const assetId = muxId(ref);
  if (!assetId) throw new HttpError(404, 'Video not found');
  return json(await playerUrl(env, assetId, owner) || { processing: true });
});
