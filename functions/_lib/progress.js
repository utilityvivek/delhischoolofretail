// Shared server logic for learner progress: certificate IDs, names, quiz
// grading and role-path checks.
import { HttpError } from './auth.js';

const CERT_ALPHABET = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';

export function newCertId() {
  const bytes = crypto.getRandomValues(new Uint8Array(9));
  return [...bytes].map(b => CERT_ALPHABET[b % CERT_ALPHABET.length]).join('');
}

/** Name printed on certificates: Google name, else a tidy version of the email. */
export function certName(user, userDoc = {}) {
  const n = String(userDoc.displayName || user.name || '').trim();
  if (n) return n.slice(0, 100);
  const local = String(user.email || userDoc.email || '').split('@')[0].replace(/[._-]/g, ' ').replace(/\d+/g, '').trim();
  return local ? local.split(' ').map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(' ').slice(0, 100) : 'Learner';
}

/** Quiz questions in the current and the older single-question format. */
export function quizQuestions(lesson) {
  const q = lesson?.quiz || {};
  if (Array.isArray(q.questions)) return q.questions;
  return q.question ? [{ question: q.question, optionA: q.optionA, optionB: q.optionB, correct: q.correct || 'A' }] : [];
}

/** Grade first-try answers (['A', 'B', …]) on the server. */
export function gradeQuiz(lesson, answers) {
  const questions = quizQuestions(lesson);
  const picks = Array.isArray(answers) ? answers : [];
  const correct = questions.filter((q, i) => String(picks[i] || '').toUpperCase() === String(q.correct || 'A').toUpperCase()).length;
  return { correct, total: questions.length };
}

export function cleanId(v, label) {
  const s = String(v || '');
  if (!/^[A-Za-z0-9_-]{1,64}$/.test(s)) throw new HttpError(400, `Bad ${label}`);
  return s;
}

/** Paid courses open only once a payment or a sponsor has unlocked them. */
export function needsPayment(course, enrollment) {
  return Math.round(Number(course.price) || 0) > 0 && !enrollment.paidAt && !enrollment.sponsorId;
}

/** True when finishing `course` completes every course in one of its role paths. */
export async function finishesAPath(db, uid, course, courseId, enrollments) {
  const roles = Array.isArray(course.roles) ? course.roles : [];
  if (!roles.length) return false;
  const done = new Set((enrollments || await db.where('enrollments', 'userId', uid)).filter(e => e.completed).map(e => e.courseId));
  done.add(courseId);
  for (const role of roles) {
    // Drafts (courses with no lessons yet) don't count towards a path
    const inPath = (await db.where('courses', 'roles', role, 'ARRAY_CONTAINS')).filter(c => Array.isArray(c.lessons) && c.lessons.length > 0);
    if (inPath.length > 1 && inPath.every(c => done.has(c.id))) return true;
  }
  return false;
}

export function certificateDoc({ certId, uid, recipientName, courseId, course, now }) {
  return {
    certId,
    userId: uid,
    recipientName,
    courseId,
    courseTitle: String(course.title || 'Course').slice(0, 200),
    instructorName: String(course.instructorName || 'Delhi School of Retail').slice(0, 100),
    issuedAt: now
  };
}
