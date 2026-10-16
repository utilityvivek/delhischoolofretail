// POST /api/lead
// Saves a message from one of the site's forms (contact, campus hiring,
// sponsorship, data-protection requests, practice-lab waitlist, paid course
// interest) to the `leads` collection. Nobody can read that collection from
// the browser; the team reads it in the Firebase console.
//
// Signing in is optional. When a learner is signed in, their account and
// email are attached so they don't have to type them.
import { json, handle, requireUser, sha256Hex, HttpError } from '../_lib/auth.js';
import { firestore, adminConfigured, inTransaction } from '../_lib/firestore.js';

// Form type -> extra fields it may send (short text only)
const TYPES = {
  contact: ['topic'],
  hiring: ['roles', 'cities', 'hires', 'timeline'],
  sponsor: ['sponsorType', 'courses', 'seats'],
  'data-request': ['requestType'],
  waitlist: ['tool'],
  'course-interest': ['courseId', 'courseTitle']
};
// These need a message from the person
const NEEDS_MESSAGE = new Set(['contact', 'data-request']);
// These need the organisation's name
const NEEDS_COMPANY = new Set(['hiring', 'sponsor']);

const WINDOW_MS = 10 * 60 * 1000;
const MAX_PER_WINDOW = 5;

const text = (v, max) => String(v ?? '').replace(/\s+/g, ' ').trim().slice(0, max);
const longText = (v, max) => String(v ?? '').replace(/\r\n/g, '\n').trim().slice(0, max);
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const PHONE = /^[+\d][\d\s()-]{6,19}$/;

function bad(message) { return new HttpError(400, message); }

function randomId() {
  const abc = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
  const bytes = crypto.getRandomValues(new Uint8Array(20));
  return [...bytes].map(b => abc[b % abc.length]).join('');
}

export const onRequestPost = handle(async ({ request, env }) => {
  // Only our own pages may post here
  const origin = request.headers.get('Origin');
  if (origin && new URL(origin).host !== new URL(request.url).host) throw new HttpError(403, 'Not allowed');
  if (!adminConfigured(env)) return json({ error: 'not-configured' }, 503);

  let body;
  try { body = await request.json(); } catch { throw bad('Send the form as JSON'); }

  // Bots fill the hidden "website" field; pretend it worked
  if (text(body.website, 200)) return json({ ok: true });

  const type = text(body.type, 30);
  if (!TYPES[type]) throw bad('Unknown form');

  const user = request.headers.get('Authorization') ? await requireUser(request, env) : null;

  const lead = {
    type,
    status: 'new',
    name: text(body.name, 80) || text(user?.name, 80),
    email: text(body.email, 120).toLowerCase() || text(user?.email, 120).toLowerCase(),
    phone: text(body.phone, 20),
    company: text(body.company, 120),
    message: longText(body.message, 2000),
    page: text(body.page, 100),
    uid: user?.uid || null,
    createdAt: new Date()
  };
  const fields = {};
  for (const k of TYPES[type]) {
    const v = text(body.fields?.[k], 300);
    if (v) fields[k] = v;
  }
  lead.fields = fields;

  if (body.consent !== true) throw bad('Please tick the box to let us use these details to reply to you');
  if (!lead.name) throw bad('Add your name');
  if (!EMAIL.test(lead.email)) throw bad('Add a valid email address');
  if (lead.phone && !PHONE.test(lead.phone)) throw bad('Check the phone number');
  if (NEEDS_COMPANY.has(type) && !lead.company) throw bad('Add your company or organisation name');
  if (NEEDS_MESSAGE.has(type) && lead.message.length < 5) throw bad('Add a short message');
  if (type === 'waitlist' && !fields.tool) throw bad('Pick a tool');

  // A few messages per visitor every 10 minutes; the IP is stored only as a hash
  const ip = request.headers.get('CF-Connecting-IP') || request.headers.get('X-Forwarded-For') || 'unknown';
  const rateId = `lead-${(await sha256Hex(`dsr-lead|${ip}`)).slice(0, 32)}`;
  const db = firestore(env);
  const id = randomId();

  await inTransaction(db, async (tx) => {
    const rate = await db.get(`rate/${rateId}`, tx);
    const now = Date.now();
    const fresh = !rate || now - (rate.start || 0) > WINDOW_MS;
    const count = fresh ? 1 : (rate.count || 0) + 1;
    if (count > MAX_PER_WINDOW) throw new HttpError(429, 'Too many messages from here. Please try again in a few minutes.');
    return [
      db.set(`rate/${rateId}`, { start: fresh ? now : rate.start, count }),
      db.create(`leads/${id}`, lead)
    ];
  });

  return json({ ok: true, id });
});
