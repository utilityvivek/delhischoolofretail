// Firestore with admin rights from a Cloudflare Function.
//
// Signs in as a Google service account (the key lives only in the
// FIREBASE_SERVICE_ACCOUNT secret on Cloudflare) and talks to the Firestore
// REST API. Admin access skips the security rules, which is the point: the
// rules stop learners from writing XP, progress and certificates, and only
// this server code can.
import { HttpError } from './auth.js';

const SCOPE = 'https://www.googleapis.com/auth/datastore';
const tokens = new Map();  // scope → { token, exp, email }

export function adminConfigured(env) {
  return !!(env.FIRESTORE_EMULATOR_HOST || env.FIREBASE_SERVICE_ACCOUNT);
}

function serviceAccount(env) {
  let sa;
  try { sa = JSON.parse(env.FIREBASE_SERVICE_ACCOUNT); } catch { sa = null; }
  if (!sa?.client_email || !sa?.private_key) {
    throw new HttpError(500, 'FIREBASE_SERVICE_ACCOUNT is not a valid key. Paste the whole downloaded .json file.');
  }
  return sa;
}

const b64url = (bytes) => btoa(String.fromCharCode(...bytes)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');

function pemToDer(pem) {
  const b64 = pem.replace(/-----[^-]+-----/g, '').replace(/\\n/g, '').replace(/\s+/g, '');
  const der = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
  return pem.includes('BEGIN RSA PRIVATE KEY') ? pkcs1ToPkcs8(der) : der;
}

// importKey only reads PKCS#8. Google's keys are; Mux's are PKCS#1, the same
// key without the wrapper that says "this is RSA", so add it.
function pkcs1ToPkcs8(der) {
  const len = (n) => [0x82, n >> 8, n & 255];
  const rsa = [0x02, 1, 0, 0x30, 13, 0x06, 9, 0x2a, 0x86, 0x48, 0x86, 0xf7, 0x0d, 1, 1, 1, 0x05, 0];
  const body = [...rsa, 0x04, ...len(der.length), ...der];
  return Uint8Array.from([0x30, ...len(body.length), ...body]);
}

/** JWT signed with a PEM private key (RS256). */
export async function signJwt(claims, pem) {
  const enc = (o) => b64url(new TextEncoder().encode(JSON.stringify(o)));
  const unsigned = `${enc({ alg: 'RS256', typ: 'JWT' })}.${enc(claims)}`;
  const key = await crypto.subtle.importKey('pkcs8', pemToDer(pem), { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('RSASSA-PKCS1-v1_5', key, new TextEncoder().encode(unsigned));
  return `${unsigned}.${b64url(new Uint8Array(sig))}`;
}

/** Signed JWT for the service account (exported for tests). */
export function signServiceJwt(sa, now = Math.floor(Date.now() / 1000), scope = SCOPE) {
  return signJwt({ iss: sa.client_email, scope, aud: 'https://oauth2.googleapis.com/token', iat: now, exp: now + 3600 }, sa.private_key);
}

/** Google access token for the service account. */
export async function accessToken(env, scope = SCOPE) {
  if (env.FIRESTORE_EMULATOR_HOST) return 'owner';
  const sa = serviceAccount(env);
  const now = Math.floor(Date.now() / 1000);
  const saved = tokens.get(scope);
  if (saved?.email === sa.client_email && saved.exp - 120 > now) return saved.token;
  const res = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer', assertion: await signServiceJwt(sa, now, scope) })
  });
  const body = await res.json().catch(() => ({}));
  if (!res.ok || !body.access_token) throw new HttpError(500, 'Google refused the service account key. Check FIREBASE_SERVICE_ACCOUNT on Cloudflare.');
  tokens.set(scope, { token: body.access_token, exp: now + (body.expires_in || 3600), email: sa.client_email });
  return body.access_token;
}

/* ---------------------------------------------------------- value encoding */

export function toValue(v) {
  if (v === null || v === undefined) return { nullValue: null };
  if (typeof v === 'boolean') return { booleanValue: v };
  if (typeof v === 'number') return Number.isInteger(v) ? { integerValue: String(v) } : { doubleValue: v };
  if (typeof v === 'string') return { stringValue: v };
  if (v instanceof Date) return { timestampValue: v.toISOString() };
  if (Array.isArray(v)) return { arrayValue: { values: v.map(toValue) } };
  return { mapValue: { fields: toFields(v) } };
}
export function toFields(obj) {
  const out = {};
  for (const [k, v] of Object.entries(obj)) if (v !== undefined) out[k] = toValue(v);
  return out;
}
export function fromValue(v) {
  if (!v) return null;
  if ('stringValue' in v) return v.stringValue;
  if ('integerValue' in v) return Number(v.integerValue);
  if ('doubleValue' in v) return v.doubleValue;
  if ('booleanValue' in v) return v.booleanValue;
  if ('nullValue' in v) return null;
  if ('timestampValue' in v) return new Date(v.timestampValue);
  if ('arrayValue' in v) return (v.arrayValue.values || []).map(fromValue);
  if ('mapValue' in v) return fromFields(v.mapValue.fields || {});
  if ('referenceValue' in v) return v.referenceValue;
  return null;
}
export function fromFields(fields) {
  const out = {};
  for (const [k, v] of Object.entries(fields || {})) out[k] = fromValue(v);
  return out;
}

/** Read one doc with a signed-in person's own token, so the security rules apply. Null if missing. */
export async function readAs(env, token, path) {
  const projectId = env.FIREBASE_PROJECT_ID || 'retail-learning-marketplace';
  const res = await fetch(`https://firestore.googleapis.com/v1/projects/${projectId}/databases/(default)/documents/${path}`, { headers: { Authorization: `Bearer ${token}` } });
  if (res.status === 404) return null;
  if (!res.ok) throw new HttpError(502, `Database error (${res.status})`);
  return fromFields((await res.json()).fields);
}

/* ---------------------------------------------------------- client */

export function firestore(env) {
  const projectId = env.FIREBASE_PROJECT_ID || 'retail-learning-marketplace';
  const root = `projects/${projectId}/databases/(default)/documents`;
  const base = env.FIRESTORE_EMULATOR_HOST
    ? `http://${env.FIRESTORE_EMULATOR_HOST}/v1/${root}`
    : `https://firestore.googleapis.com/v1/${root}`;
  const name = (path) => `${root}/${path}`;

  async function call(url, init = {}) {
    const res = await fetch(url, {
      ...init,
      headers: { Authorization: `Bearer ${await accessToken(env)}`, 'Content-Type': 'application/json', ...(init.headers || {}) }
    });
    if (res.status === 404 && (init.method || 'GET') === 'GET') return null;
    const body = await res.json().catch(() => ({}));
    if (!res.ok) {
      const err = new HttpError(res.status === 409 ? 409 : 502, body?.error?.message || `Database error (${res.status})`);
      err.dbStatus = body?.error?.status || '';
      throw err;
    }
    return body;
  }

  return {
    name,
    /** Read one doc as a plain object, or null if missing. */
    async get(path, tx) {
      if (tx) {
        // Reads inside a transaction go through batchGet so they take its locks
        const body = await call(`${base}:batchGet`, { method: 'POST', body: JSON.stringify({ documents: [name(path)], transaction: tx }) });
        const found = (body || [])[0]?.found;
        return found ? fromFields(found.fields) : null;
      }
      const body = await call(`${base}/${path}`);
      return body ? fromFields(body.fields) : null;
    },
    /** Docs in a collection where field == value (or array-contains). */
    async where(collectionId, field, value, op = 'EQUAL') {
      const body = await call(`${base}:runQuery`, {
        method: 'POST',
        body: JSON.stringify({ structuredQuery: { from: [{ collectionId }], where: { fieldFilter: { field: { fieldPath: field }, op, value: toValue(value) } } } })
      });
      return (body || []).filter(r => r.document).map(r => ({ id: r.document.name.split('/').pop(), ...fromFields(r.document.fields) }));
    },
    /** How many docs match all the equality filters, e.g. [['courseId', id], ['completed', true]]. */
    async count(collectionId, filters) {
      const f = ([field, value]) => ({ fieldFilter: { field: { fieldPath: field }, op: 'EQUAL', value: toValue(value) } });
      const where = filters.length === 1 ? f(filters[0]) : { compositeFilter: { op: 'AND', filters: filters.map(f) } };
      const body = await call(`${base}:runAggregationQuery`, {
        method: 'POST',
        body: JSON.stringify({ structuredAggregationQuery: { structuredQuery: { from: [{ collectionId }], where }, aggregations: [{ alias: 'n', count: {} }] } })
      });
      return Number(body?.[0]?.result?.aggregateFields?.n?.integerValue || 0);
    },
    async begin() {
      const body = await call(`${base}:beginTransaction`, { method: 'POST', body: JSON.stringify({ options: { readWrite: {} } }) });
      return body.transaction;
    },
    async commit(writes, tx) {
      return call(`${base}:commit`, { method: 'POST', body: JSON.stringify(tx ? { writes, transaction: tx } : { writes }) });
    },
    async rollback(tx) {
      try { await call(`${base}:rollback`, { method: 'POST', body: JSON.stringify({ transaction: tx }) }); } catch {}
    },
    /* write builders */
    set: (path, data) => ({ update: { name: name(path), fields: toFields(data) } }),
    create: (path, data) => ({ update: { name: name(path), fields: toFields(data) }, currentDocument: { exists: false } }),
    /** Change only the listed top-level fields; creates the doc if it is missing. */
    patch: (path, data) => ({ update: { name: name(path), fields: toFields(data) }, updateMask: { fieldPaths: Object.keys(data) } }),
    remove: (path) => ({ delete: name(path) })
  };
}

/** Run fn(tx) in a transaction, retrying when Firestore reports a conflict. */
export async function inTransaction(db, fn, attempts = 3) {
  for (let i = 0; i < attempts; i++) {
    const tx = await db.begin();
    try {
      const writes = await fn(tx);
      if (writes?.length) await db.commit(writes, tx);
      else await db.rollback(tx);
      return;
    } catch (err) {
      // Conflicts, and the rare certificate ID clash (fn makes a new ID each attempt)
      const retry = (err.status === 409 || ['ABORTED', 'FAILED_PRECONDITION', 'ALREADY_EXISTS'].includes(err.dbStatus)) && i < attempts - 1;
      if (!retry) { await db.rollback(tx); throw err; }
    }
  }
}
