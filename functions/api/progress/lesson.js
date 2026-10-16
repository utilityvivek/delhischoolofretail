// POST /api/progress/lesson  { courseId, lessonId, answers? }
// The only way a lesson gets marked done. Checks the learner is enrolled,
// grades quiz answers here, awards XP, moves the streak, unlocks badges,
// completes the course and issues its certificate, updates the leaderboard.
// All in one transaction, so a double tap can never count twice.
import { json, handle, requireUser, HttpError } from '../../_lib/auth.js';
import { firestore, adminConfigured, inTransaction } from '../../_lib/firestore.js';
import { newCertId, certName, gradeQuiz, cleanId, finishesAPath, certificateDoc } from '../../_lib/progress.js';
import { applyEvent, backfillGame, boardRow, LEVELS } from '../../../js/game-rules.js';

const MIN_GAP_MS = 10_000;  // a lesson can't be finished within 10 seconds of the last one

export const onRequestPost = handle(async ({ request, env }) => {
  if (!adminConfigured(env)) return json({ error: 'not-configured' }, 503);
  const user = await requireUser(request, env);
  const body = await request.json().catch(() => ({}));
  const courseId = cleanId(body.courseId, 'course');
  const lessonId = cleanId(body.lessonId, 'lesson');
  const db = firestore(env);

  const course = await db.get(`courses/${courseId}`);
  if (!course) throw new HttpError(404, 'Course not found');
  const lessons = Array.isArray(course.lessons) ? course.lessons : [];
  const lesson = lessons.find(l => l.id === lessonId);
  if (!lesson) throw new HttpError(404, 'Lesson not found');
  const quiz = lesson.type === 'quiz' ? gradeQuiz(lesson, body.answers) : null;

  const enrollPath = `enrollments/${user.uid}_${courseId}`;
  // Searches run before the transaction (they can't take part in its locks)
  const myEnrollments = await db.where('enrollments', 'userId', user.uid);
  const pathComplete = await finishesAPath(db, user.uid, course, courseId, myEnrollments);
  let out = null;

  await inTransaction(db, async (tx) => {
    const enrollment = await db.get(enrollPath, tx);
    if (!enrollment || enrollment.userId !== user.uid) throw new HttpError(403, 'Enroll in the course first');
    // Paid courses count only once a payment or a sponsor has unlocked them
    if (Math.round(Number(course.price) || 0) > 0 && !enrollment.paidAt && !enrollment.sponsorId) throw new HttpError(403, 'This is a paid course. Buy it or use a sponsor link first.');
    const userDoc = (await db.get(`users/${user.uid}`, tx)) || {};

    const done = new Set(enrollment.completedLessons || []);
    if (done.has(lessonId)) {
      out = { already: true, completed: !!enrollment.completed, certId: enrollment.certId || null, gained: 0, game: userDoc.game || null, streak: userDoc.streak || null, newBadges: [], levelUp: null, quiz: enrollment.quizScores?.[lessonId] || quiz };
      return [];
    }

    let game = userDoc.game?.v ? userDoc.game : backfillGame(myEnrollments);
    if (Date.now() - (game.lastLessonAt || 0) < MIN_GAP_MS) {
      throw new HttpError(429, 'Take a moment with the lesson before marking it done.');
    }

    done.add(lessonId);
    const allDone = lessons.length > 0 && lessons.every(l => done.has(l.id));
    const now = new Date();

    let r = applyEvent(game, userDoc.streak, { type: 'lesson', quiz });
    let gained = r.gained, newBadges = [...r.newBadges], levelUp = r.levelUp, usedFreezes = r.usedFreezes;
    // A course stays finished even if the instructor adds lessons later
    const enrollUpdate = { completedLessons: [...done], completed: allDone || !!enrollment.completed };
    if (quiz) enrollUpdate.quizScores = { ...(enrollment.quizScores || {}), [lessonId]: quiz };

    const writes = [];
    let certId = enrollment.certId || null;
    if (allDone && !enrollment.completed) {
      const c = applyEvent(r.game, r.streak, { type: 'course', category: course.category, pathComplete }, now);
      gained += c.gained; newBadges = [...newBadges, ...c.newBadges]; levelUp = c.levelUp || levelUp; usedFreezes += c.usedFreezes;
      r = c;
      enrollUpdate.completedAt = now;
      if (!certId) {
        certId = newCertId();
        writes.push(db.create(`certificates/${certId}`, certificateDoc({ certId, uid: user.uid, recipientName: certName(user, userDoc), courseId, course, now })));
        enrollUpdate.certId = certId;
        enrollUpdate.certIssuedAt = now;
      }
    }
    r.game.lastLessonAt = Date.now();

    writes.push(db.patch(enrollPath, enrollUpdate));
    writes.push(db.patch(`users/${user.uid}`, { game: r.game, streak: r.streak }));
    const row = boardRow({ ...userDoc, game: r.game }, user.name);
    writes.push(row ? db.set(`leaderboard/${user.uid}`, row) : db.remove(`leaderboard/${user.uid}`));

    out = {
      completed: allDone || !!enrollment.completed, certId, quiz, gained, usedFreezes,
      game: r.game, streak: r.streak, newBadges,
      levelUp: levelUp ? LEVELS.find(l => l.n === levelUp) : null
    };
    return writes;
  });

  return json(out);
});
