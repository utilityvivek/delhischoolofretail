// Shared helpers for Pages Functions: verify the caller is a signed-in
// instructor, using their Firebase ID token. No service account needed:
// the token is checked against Google's public keys, and the role is read
// from Firestore with the caller's own token (rules allow signed-in reads
// of users/{uid}).

const JWKS_URL = 'https://www.googleapis.com/service_accounts/v1/jwk/securetoken@system.gserviceaccount.com';
let jwksCache = { keys: null, expires: 0 };

export function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' }
  });
}

export class HttpError extends Error {
  constructor(status, message) { super(message); this.status = status; }
}

function b64urlToBytes(s) {
  const b64 = s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4);
  return Uint8Array.from(atob(b64), c => c.charCodeAt(0));
}

async function getJwks() {
  if (jwksCache.keys && Date.now() < jwksCache.expires) return jwksCache.keys;
  const res = await fetch(JWKS_URL);
  if (!res.ok) throw new HttpError(503, 'Could not fetch Google signing keys');
  const { keys } = await res.json();
  const maxAge = Number((res.headers.get('Cache-Control') || '').match(/max-age=(\d+)/)?.[1] || 3600);
  jwksCache = { keys, expires: Date.now() + maxAge * 1000 };
  return keys;
}

async function verifyIdToken(token, projectId) {
  const parts = token.split('.');
  if (parts.length !== 3) throw new HttpError(401, 'Malformed token');
  const header = JSON.parse(new TextDecoder().decode(b64urlToBytes(parts[0])));
  const payload = JSON.parse(new TextDecoder().decode(b64urlToBytes(parts[1])));
  if (header.alg !== 'RS256') throw new HttpError(401, 'Unexpected token algorithm');

  const jwk = (await getJwks()).find(k => k.kid === header.kid);
  if (!jwk) throw new HttpError(401, 'Unknown signing key');
  const key = await crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
  const ok = await crypto.subtle.verify(
    'RSASSA-PKCS1-v1_5', key, b64urlToBytes(parts[2]),
    new TextEncoder().encode(`${parts[0]}.${parts[1]}`)
  );
  if (!ok) throw new HttpError(401, 'Invalid token signature');

  const now = Math.floor(Date.now() / 1000);
  if (payload.aud !== projectId || payload.iss !== `https://securetoken.google.com/${projectId}`) {
    throw new HttpError(401, 'Token is for a different project');
  }
  if (!payload.sub || payload.exp <= now || payload.iat > now + 60) throw new HttpError(401, 'Token expired, sign in again');
  return payload;
}

// Swappable in tests only; production always uses the real check above.
export const deps = { verifyIdToken };

/** Returns { uid, name, email, token } for a valid Firebase ID token, else throws HttpError(401). */
export async function requireUser(request, env) {
  const projectId = env.FIREBASE_PROJECT_ID || 'retail-learning-marketplace';
  const token = (request.headers.get('Authorization') || '').replace(/^Bearer\s+/i, '');
  if (!token) throw new HttpError(401, 'Sign in required');
  const claims = await deps.verifyIdToken(token, projectId);
  return { uid: claims.sub, name: claims.name || '', email: claims.email || '', token, claims };
}

/** Returns { uid } if the request carries a valid instructor's ID token, else throws HttpError. */
export async function requireInstructor(request, env) {
  const projectId = env.FIREBASE_PROJECT_ID || 'retail-learning-marketplace';
  const { token, claims } = await requireUser(request, env);

  const res = await fetch(
    `https://firestore.googleapis.com/v1/projects/${projectId}/databases/(default)/documents/users/${claims.sub}`,
    { headers: { Authorization: `Bearer ${token}` } }
  );
  if (!res.ok) throw new HttpError(403, 'Could not read your account');
  const userDoc = await res.json();
  if (userDoc?.fields?.role?.stringValue !== 'instructor') throw new HttpError(403, 'Only instructors can upload');
  return { uid: claims.sub };
}

export function requireEnv(env, names) {
  const missing = names.filter(n => !env[n]);
  if (missing.length) throw new HttpError(500, `Server is missing settings: ${missing.join(', ')}`);
}

export async function sha256Hex(text) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
}

/** Hex HMAC-SHA256: binds an uploaded video to the instructor who uploaded it. */
export async function hmacHex(secret, text) {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(text));
  return [...new Uint8Array(sig)].map(b => b.toString(16).padStart(2, '0')).join('');
}

export function handle(fn) {
  return async (context) => {
    try {
      return await fn(context);
    } catch (err) {
      const status = err instanceof HttpError ? err.status : 500;
      if (status >= 500) console.error(err);
      // Cloudflare swaps a 502 or 504 for its own error page, which hides our message
      return json({ error: err.message || 'Upload failed' }, status === 502 || status === 504 ? 500 : status);
    }
  };
}
