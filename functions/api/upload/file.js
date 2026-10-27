// POST /api/upload/file?kind=image|pdf|video&name=<original file name>
// Body: the raw file. Images and PDFs go to the public R2 bucket bound as MEDIA
// and are served from MEDIA_HOST; until that binding is set up they go to the
// Bunny Storage zone. Videos go to the private R2 bucket bound as VIDEOS, which
// has no public address: learners get short-lived links from
// /api/media/video-url (until it is set up, videos use Bunny Stream, see video.js).
// Returns the file's URL, or "r2:<key>" for a video. No storage key ever leaves the server.
import { json, handle, requireInstructor, requireEnv, HttpError } from '../../_lib/auth.js';

const KINDS = {
  image: { folder: 'course-images', maxMb: 10, types: ['image/jpeg', 'image/png', 'image/webp'] },
  pdf: { folder: 'pdfs', maxMb: 50, types: ['application/pdf'] },
  // Cloudflare caps a request at 100 MB, so videos stay safely under it
  video: { folder: 'videos', maxMb: 90, types: ['video/mp4'], private: true }
};

export const onRequestPost = handle(async ({ request, env }) => {
  const url = new URL(request.url);
  const kind = KINDS[url.searchParams.get('kind')];
  if (!kind) throw new HttpError(400, 'Unknown upload type');
  const bucket = kind.private ? env.VIDEOS : env.MEDIA;
  if (kind.private && !bucket) throw new HttpError(400, 'Video uploads to R2 are not set up yet');
  requireEnv(env, kind.private ? [] : bucket ? ['MEDIA_HOST'] : ['BUNNY_STORAGE_ZONE', 'BUNNY_STORAGE_PASSWORD', 'BUNNY_CDN_HOST']);
  const { uid } = await requireInstructor(request, env);

  const type = (request.headers.get('Content-Type') || '').split(';')[0].trim();
  if (!kind.types.includes(type)) throw new HttpError(415, `Use ${kind.types.map(t => t.split('/')[1].toUpperCase()).join(', ')}`);

  const declared = Number(request.headers.get('Content-Length') || 0);
  if (declared > kind.maxMb * 1024 * 1024) throw new HttpError(413, `File is larger than ${kind.maxMb} MB`);

  const original = (url.searchParams.get('name') || 'file').toLowerCase();
  const ext = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp', 'application/pdf': 'pdf', 'video/mp4': 'mp4' }[type];
  const base = original.replace(/\.[a-z0-9]+$/, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60) || 'file';
  const path = `${kind.folder}/${uid}/${Date.now()}-${base}.${ext}`;

  if (bucket) {
    // Streamed straight into R2 (a 90 MB video never sits in memory). Every
    // upload gets a new name, so browsers and Cloudflare can cache it for good.
    if (!declared || !request.body) throw new HttpError(400, 'Empty file');
    await bucket.put(path, request.body, { httpMetadata: { contentType: type, cacheControl: 'public, max-age=31536000, immutable' } });
    if (kind.private) return json({ url: `r2:${path}` });
    const host = env.MEDIA_HOST.replace(/^https?:\/\//, '').replace(/\/+$/, '');
    return json({ url: `https://${host}/${path}` });
  }

  // Read into memory so Bunny gets an exact Content-Length (files are capped at 50 MB)
  const body = await request.arrayBuffer();
  if (!body.byteLength) throw new HttpError(400, 'Empty file');
  if (body.byteLength > kind.maxMb * 1024 * 1024) throw new HttpError(413, `File is larger than ${kind.maxMb} MB`);

  const region = (env.BUNNY_STORAGE_REGION || '').trim();
  const storageHost = region ? `${region}.storage.bunnycdn.com` : 'storage.bunnycdn.com';
  const put = await fetch(`https://${storageHost}/${env.BUNNY_STORAGE_ZONE}/${path}`, {
    method: 'PUT',
    headers: { AccessKey: env.BUNNY_STORAGE_PASSWORD, 'Content-Type': type },
    body
  });
  if (!put.ok) throw new HttpError(502, `Bunny Storage refused the file (${put.status})`);

  const host = env.BUNNY_CDN_HOST.replace(/^https?:\/\//, '').replace(/\/+$/, '');
  return json({ url: `https://${host}/${path}` });
});
