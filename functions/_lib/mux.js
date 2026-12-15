// Mux Video from a Cloudflare Function: API calls with the access token, and
// signed playback passes (RS256 JWTs) made with the signing key. Neither key
// ever leaves the server. Every video is uploaded with a "signed" playback
// policy, so its playback ID alone plays nothing.
import { HttpError, hmacHex } from './auth.js';

export const MUX_ENV = ['MUX_TOKEN_ID', 'MUX_TOKEN_SECRET', 'VIDEO_KEY_SECRET'];
export const MUX_PLAY_ENV = ['MUX_SIGNING_KEY_ID', 'MUX_SIGNING_KEY', 'VIDEO_KEY_SECRET'];

// A lesson stores https://player.mux.com/<playbackId> (stream.mux.com is accepted too)
const MUX_URL_RE = /^https:\/\/(?:player|stream)\.mux\.com\/([A-Za-z0-9]{10,})(?:[./?#]|$)/;
export const muxUrl = (playbackId) => `https://player.mux.com/${playbackId}`;
export const playbackIdOf = (url) => String(url || '').match(MUX_URL_RE)?.[1] || null;

/** Proof that `uid` uploaded this video, stored with the lesson as videoKey. */
export const videoKey = (env, uid, playbackId) => hmacHex(env.VIDEO_KEY_SECRET, `mux:${uid}:${playbackId}`);

/** Call the Mux API. Returns the response's `data`; a DELETE of something already gone is fine. */
export async function muxApi(env, path, init = {}) {
  const res = await fetch(`https://api.mux.com${path}`, {
    ...init,
    headers: {
      Authorization: `Basic ${btoa(`${env.MUX_TOKEN_ID}:${env.MUX_TOKEN_SECRET}`)}`,
      'Content-Type': 'application/json',
      ...(init.headers || {})
    }
  });
  if (init.method === 'DELETE' && (res.ok || res.status === 404)) return null;
  const body = await res.json().catch(() => ({}));
  if (!res.ok) {
    const why = body?.error?.messages?.[0];
    throw new HttpError(res.status === 404 ? 404 : 502, `Mux refused the request (${res.status}${why ? `: ${why}` : ''})`);
  }
  return body.data;
}

const b64url = (bytes) => btoa(String.fromCharCode(...bytes)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');

// Mux hands out PKCS#1 keys ("BEGIN RSA PRIVATE KEY"); Web Crypto only reads
// PKCS#8, which is the same key wrapped with the RSA algorithm id.
const RSA_ALG = [0x02, 0x01, 0x00, 0x30, 0x0d, 0x06, 0x09, 0x2a, 0x86, 0x48, 0x86, 0xf7, 0x0d, 0x01, 0x01, 0x01, 0x05, 0x00];
function derLen(n) {
  if (n < 0x80) return [n];
  const bytes = [];
  while (n) { bytes.unshift(n & 0xff); n >>>= 8; }
  return [0x80 | bytes.length, ...bytes];
}
function pkcs1to8(pkcs1) {
  const octet = [0x04, ...derLen(pkcs1.length)];
  return Uint8Array.from([0x30, ...derLen(RSA_ALG.length + octet.length + pkcs1.length), ...RSA_ALG, ...octet, ...pkcs1]);
}

let keyCache = { src: '', key: null };
async function signingKey(env) {
  const src = env.MUX_SIGNING_KEY;
  if (keyCache.src === src) return keyCache.key;
  // Accept the key as Mux shows it (base64 of the PEM file) or as the PEM itself
  let pem = String(src).trim();
  if (!pem.startsWith('-----')) { try { pem = atob(pem.replace(/\s+/g, '')); } catch { pem = ''; } }
  if (!pem.startsWith('-----BEGIN')) throw new HttpError(500, 'MUX_SIGNING_KEY is not a valid key. Paste the private key exactly as Mux showed it.');
  let der = Uint8Array.from(atob(pem.replace(/-----[^-]+-----/g, '').replace(/\\n/g, '').replace(/\s+/g, '')), c => c.charCodeAt(0));
  if (pem.includes('BEGIN RSA PRIVATE KEY')) der = pkcs1to8(der);
  const key = await crypto.subtle.importKey('pkcs8', der, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['sign']);
  keyCache = { src, key };
  return key;
}

/** A signed pass for one playback ID. aud: v = video, t = thumbnail, s = timeline previews. */
export async function signPlayback(env, playbackId, aud, exp, extraClaims = {}) {
  const enc = (o) => b64url(new TextEncoder().encode(JSON.stringify(o)));
  const kid = env.MUX_SIGNING_KEY_ID;
  const unsigned = `${enc({ alg: 'RS256', typ: 'JWT', kid })}.${enc({ sub: playbackId, aud, exp, kid, ...extraClaims })}`;
  const sig = await crypto.subtle.sign('RSASSA-PKCS1-v1_5', await signingKey(env), new TextEncoder().encode(unsigned));
  return `${unsigned}.${b64url(new Uint8Array(sig))}`;
}

// Mux checks the pass on every request, so it must outlast a lesson watched
// with pauses. Reloading the lesson fetches a fresh one.
const PASS_HOURS = 6;

/**
 * A player.mux.com link that plays this video for the next few hours.
 * Playback is capped at 720p: plenty on a phone, and cheaper to deliver.
 */
export async function playerSrc(env, playbackId, { title = '', videoId = '', viewerId = '' } = {}) {
  const exp = Math.floor(Date.now() / 1000) + PASS_HOURS * 3600;
  const [video, thumb, board] = await Promise.all([
    signPlayback(env, playbackId, 'v', exp, { max_resolution: '720p' }),
    signPlayback(env, playbackId, 't', exp),
    signPlayback(env, playbackId, 's', exp)
  ]);
  const q = new URLSearchParams({ 'playback-token': video, 'thumbnail-token': thumb, 'storyboard-token': board });
  // Mux Data: which lesson and which learner, for watch-time reports
  if (videoId) q.set('metadata-video-id', videoId);
  if (title) q.set('metadata-video-title', String(title).slice(0, 200));
  if (viewerId) q.set('metadata-viewer-user-id', viewerId);
  return { src: `https://player.mux.com/${playbackId}?${q}`, expiresAt: exp };
}
