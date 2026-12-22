// POST /api/upload/file?kind=image|pdf&name=<original file name>
// Body: the raw file. Images and PDFs go to the Cloudflare R2 bucket bound as
// COURSE_IMAGES, served from R2_IMAGES_HOST. Returns the file's public URL.
import { json, handle, requireInstructor, requireEnv, HttpError } from '../../_lib/auth.js';

const KINDS = {
  image: { folder: 'course-images', maxMb: 10, types: ['image/jpeg', 'image/png', 'image/webp'] },
  pdf: { folder: 'pdfs', maxMb: 50, types: ['application/pdf'] }
};

export const onRequestPost = handle(async ({ request, env }) => {
  const url = new URL(request.url);
  const kind = KINDS[url.searchParams.get('kind')];
  if (!kind) throw new HttpError(400, 'Unknown upload type');
  requireEnv(env, ['COURSE_IMAGES', 'R2_IMAGES_HOST']);
  const { uid } = await requireInstructor(request, env);

  const type = (request.headers.get('Content-Type') || '').split(';')[0].trim();
  if (!kind.types.includes(type)) throw new HttpError(415, `Use ${kind.types.map(t => t.split('/')[1].toUpperCase()).join(', ')}`);

  const declared = Number(request.headers.get('Content-Length') || 0);
  if (declared > kind.maxMb * 1024 * 1024) throw new HttpError(413, `File is larger than ${kind.maxMb} MB`);
  const body = await request.arrayBuffer();
  if (!body.byteLength) throw new HttpError(400, 'Empty file');
  if (body.byteLength > kind.maxMb * 1024 * 1024) throw new HttpError(413, `File is larger than ${kind.maxMb} MB`);

  const original = (url.searchParams.get('name') || 'file').toLowerCase();
  const ext = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp', 'application/pdf': 'pdf' }[type];
  const base = original.replace(/\.[a-z0-9]+$/, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60) || 'file';
  const path = `${kind.folder}/${uid}/${Date.now()}-${base}.${ext}`;

  // Every upload gets a new name, so browsers and Cloudflare can cache it for good
  await env.COURSE_IMAGES.put(path, body, { httpMetadata: { contentType: type, cacheControl: 'public, max-age=31536000, immutable' } });
  const host = env.R2_IMAGES_HOST.replace(/^https?:\/\//, '').replace(/\/+$/, '');
  return json({ url: `https://${host}/${path}` });
});
