// GET /api/media/video?k=<key>&e=<expiry>&s=<signature>
// Streams a video from the private R2 bucket to the lesson player, with byte
// ranges so seeking only loads the part needed. Only links signed by
// /api/media/video-url that haven't expired, and only for a player on this
// site: opening the link in a browser tab, or from another website, is refused.
import { hmacHex } from '../../_lib/auth.js';

const refuse = (status) => new Response(null, { status, headers: { 'Cache-Control': 'no-store' } });

export async function onRequestGet({ request, env }) {
  if (!env.VIDEOS || !env.MEDIA_SIGNING_KEY) return refuse(404);
  const q = new URL(request.url).searchParams;
  const key = q.get('k') || '', expires = Number(q.get('e')), sig = q.get('s') || '';
  const want = new TextEncoder().encode(await hmacHex(env.MEDIA_SIGNING_KEY, `${key}:${expires}`));
  const got = new TextEncoder().encode(sig);
  if (!(expires > Date.now() / 1000) || got.length !== want.length || !crypto.subtle.timingSafeEqual(got, want)) return refuse(403);

  // Browsers say what each request is for: refuse a page opening the link and other websites
  if (request.headers.get('Sec-Fetch-Mode') === 'navigate' || request.headers.get('Sec-Fetch-Site') === 'cross-site') return refuse(403);

  let object;
  try {
    object = await env.VIDEOS.get(key, { range: request.headers });
  } catch {
    return refuse(416);  // a range past the end of the file
  }
  if (!object) return refuse(404);

  const headers = new Headers({
    'Content-Type': object.httpMetadata?.contentType || 'video/mp4',
    'Accept-Ranges': 'bytes',
    'Cache-Control': 'private, max-age=3600',
    ETag: object.httpEtag
  });
  if (!request.headers.has('Range') || !object.range) return new Response(object.body, { headers });
  const askedStart = /^bytes=(\d+)-/.exec(request.headers.get('Range'))?.[1];
  if (Number(askedStart) >= object.size) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${object.size}` } });
  const r = object.range;
  const start = r.offset ?? (r.suffix !== undefined ? object.size - r.suffix : 0);
  const length = Math.min(r.length ?? object.size - start, object.size - start);
  headers.set('Content-Range', `bytes ${start}-${start + length - 1}/${object.size}`);
  return new Response(object.body, { status: 206, headers });
}
