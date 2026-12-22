// Read public data (courses, certificates, resumes) on the public website
// without loading the Firebase library. Uses the same public web key as
// js/firebase.js; the Firestore rules decide what anyone may read.
const PROJECT = 'retail-learning-marketplace';
const KEY = 'AIzaSyAoNhZ05y4H-xloa9_EcZGHW2brV6rW7-Y';
const BASE = `https://firestore.googleapis.com/v1/projects/${PROJECT}/databases/(default)/documents`;

// Dates come back looking like the Firebase library's (toDate, seconds)
function stamp(iso) {
  const ms = new Date(iso).getTime();
  return { seconds: Math.floor(ms / 1000), nanoseconds: 0, toDate: () => new Date(ms), toMillis: () => ms };
}
function value(v) {
  if (!v) return null;
  if ('stringValue' in v) return v.stringValue;
  if ('integerValue' in v) return Number(v.integerValue);
  if ('doubleValue' in v) return v.doubleValue;
  if ('booleanValue' in v) return v.booleanValue;
  if ('nullValue' in v) return null;
  if ('timestampValue' in v) return stamp(v.timestampValue);
  if ('arrayValue' in v) return (v.arrayValue.values || []).map(value);
  if ('mapValue' in v) return fields(v.mapValue.fields);
  return null;
}
function fields(f) {
  const out = {};
  for (const [k, v] of Object.entries(f || {})) out[k] = value(v);
  return out;
}
function failure(res) {
  const err = new Error(res.status === 403 ? 'Missing or insufficient permissions.' : `Couldn't load (${res.status})`);
  err.code = res.status === 403 ? 'permission-denied' : 'unavailable';
  return err;
}

/** One document as a plain object, or null if it doesn't exist. path: 'certificates/ABC123XYZ'. init: fetch options, e.g. Cloudflare caching. */
export async function getPublicDoc(path, init) {
  const safe = path.split('/').map(encodeURIComponent).join('/');
  const res = await fetch(`${BASE}/${safe}?key=${KEY}`, init);
  if (res.status === 404) return null;
  if (!res.ok) throw failure(res);
  return fields((await res.json()).fields);
}

/** All courses, newest first, each with its id. */
export async function listCourses() {
  const out = [];
  let token = '';
  for (let page = 0; page < 5; page++) {
    const res = await fetch(`${BASE}/courses?key=${KEY}&pageSize=100${token ? `&pageToken=${encodeURIComponent(token)}` : ''}`);
    if (!res.ok) throw failure(res);
    const body = await res.json();
    for (const d of body.documents || []) out.push({ id: d.name.split('/').pop(), ...fields(d.fields) });
    token = body.nextPageToken || '';
    if (!token) break;
  }
  const t = (c) => c.createdAt?.toMillis?.() || 0;
  return out.sort((a, b) => t(b) - t(a));
}
