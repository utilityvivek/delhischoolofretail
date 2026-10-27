// POST /api/upload/file?kind=image|pdf&name=<original file name>
// Body: the raw file. Images go to the R2 bucket bound as COURSE_IMAGES when
// it is set up; PDFs (and images until then) go to the Bunny Storage zone.
// Returns the file's public URL. No storage key ever leaves the server.
import { json, handle, requireInstructor, requireEnv, HttpError } from '../../_lib/auth.js';

const KINDS = {
  image: { folder: 'course-images', maxMb: 10, types: ['image/jpeg', 'image/png', 'image/webp'] },
  pdf: { folder: 'pdfs', maxMb: 50, types: ['application/pdf'] }
};

export const onRequestPost = handle(async ({ request, env }) => {
  const url = new URL(request.url);
  const kind = KINDS[url.searchParams.get('kind')];
  if (!kind) throw new HttpError(400, 'Unknown upload type');
  const toR2 = kind === KINDS.image && !!env.COURSE_IMAGES;
  requireEnv(env, toR2 ? ['R2_IMAGES_HOST'] : ['BUNNY_STORAGE_ZONE', 'BUNNY_STORAGE_PASSWORD', 'BUNNY_CDN_HOST']);
  const { uid } = await requireInstructor(request, env);

  const type = (request.headers.get('Content-Type') || '').split(';')[0].trim();
  if (!kind.types.includes(type)) throw new HttpError(415, `Use ${kind.types.map(t => t.split('/')[1].toUpperCase()).join(', ')}`);

  const declared = Number(request.headers.get('Content-Length') || 0);
  if (declared > kind.maxMb * 1024 * 1024) throw new HttpError(413, `File is larger than ${kind.maxMb} MB`);
  // Read into memory so Bunny gets an exact Content-Length (files are capped at 50 MB)
  const body = await request.arrayBuffer();
  if (!body.byteLength) throw new HttpError(400, 'Empty file');
  if (body.byteLength > kind.maxMb * 1024 * 1024) throw new HttpError(413, `File is larger than ${kind.maxMb} MB`);

  const original = (url.searchParams.get('name') || 'file').toLowerCase();
  const ext = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp', 'application/pdf': 'pdf' }[type];
  const base = original.replace(/\.[a-z0-9]+$/, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60) || 'file';
  const path = `${kind.folder}/${uid}/${Date.now()}-${base}.${ext}`;

  if (toR2) {
    // Every upload gets a new name, so browsers and Cloudflare can cache it for good
    await env.COURSE_IMAGES.put(path, body, { httpMetadata: { contentType: type, cacheControl: 'public, max-age=31536000, immutable' } });
    const r2Host = env.R2_IMAGES_HOST.replace(/^https?:\/\//, '').replace(/\/+$/, '');
    return json({ url: `https://${r2Host}/${path}` });
  }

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
