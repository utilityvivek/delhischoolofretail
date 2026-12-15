// POST /api/media/video-token  { courseId, lessonId }  or  { url, key }
// A player link for a Mux lesson video, signed for a few hours.
//  - Given a lesson: only for the course's instructor, or a learner enrolled
//    in it (who has paid or has a sponsor, if the course has a price).
//  - Given a video link and its key: only for the instructor who uploaded it
//    (previews in the course editor before the lesson is saved).
import { json, handle, requireUser, requireEnv, HttpError } from '../../_lib/auth.js';
import { firestore, adminConfigured } from '../../_lib/firestore.js';
import { cleanId } from '../../_lib/progress.js';
import { MUX_PLAY_ENV, playbackIdOf, videoKey, playerSrc } from '../../_lib/mux.js';

export const onRequestPost = handle(async ({ request, env }) => {
  requireEnv(env, MUX_PLAY_ENV);
  const user = await requireUser(request, env);
  const body = await request.json().catch(() => ({}));

  if (body.url) {
    const playbackId = playbackIdOf(body.url);
    if (!playbackId || body.key !== await videoKey(env, user.uid, playbackId)) {
      throw new HttpError(403, 'You can only preview videos you uploaded');
    }
    return json(await playerSrc(env, playbackId, { viewerId: user.uid }));
  }

  if (!adminConfigured(env)) return json({ error: 'not-configured' }, 503);
  const courseId = cleanId(body.courseId, 'course');
  const lessonId = cleanId(body.lessonId, 'lesson');
  const db = firestore(env);

  const course = await db.get(`courses/${courseId}`);
  const lesson = (Array.isArray(course?.lessons) ? course.lessons : []).find(l => l.id === lessonId);
  if (!lesson) throw new HttpError(404, 'Lesson not found');
  const playbackId = playbackIdOf(lesson.bunnyUrl);
  // The key ties the video to this course's instructor, so nobody can borrow
  // another instructor's video into their own course
  if (!playbackId || !course.instructorId || lesson.videoKey !== await videoKey(env, course.instructorId, playbackId)) {
    throw new HttpError(404, 'This lesson has no playable video');
  }

  if (user.uid !== course.instructorId) {
    const enrollment = await db.get(`enrollments/${user.uid}_${courseId}`);
    if (!enrollment || enrollment.userId !== user.uid) throw new HttpError(403, 'Enroll in the course first');
    // Same rule as /api/progress/lesson: a priced course plays once paid for or sponsored
    if (Math.round(Number(course.price) || 0) > 0 && !enrollment.paidAt && !enrollment.sponsorId) {
      throw new HttpError(403, 'This is a paid course. Buy it or use a sponsor link first.');
    }
  }

  return json(await playerSrc(env, playbackId, { title: lesson.title, videoId: `${courseId}/${lessonId}`, viewerId: user.uid }));
});
