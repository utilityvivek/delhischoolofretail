// POST /api/upload/delete  { url, key }
// Deletes a video from Mux (or, for lessons made before the move, from Bunny
// Stream), a course image from R2 or a file from Bunny Storage. Instructors
// can only delete what they uploaded: files live under a folder named after
// their uid, and videos carry a key signed for their uid at upload time.
import { json, handle, requireInstructor, requireEnv, hmacHex, HttpError } from '../../_lib/auth.js';
import { MUX_ENV, muxApi, playbackIdOf, videoKey } from '../../_lib/mux.js';

const VIDEO_RE = /^https:\/\/iframe\.mediadelivery\.net\/(?:embed|play)\/(\d+)\/([0-9a-f-]{36})/i;

export const onRequestPost = handle(async ({ request, env }) => {
  const { uid } = await requireInstructor(request, env);
  const { url = '', key = '' } = await request.json().catch(() => ({}));

  const playbackId = playbackIdOf(url);
  if (playbackId) {
    requireEnv(env, MUX_ENV);
    if (key !== await videoKey(env, uid, playbackId)) throw new HttpError(403, 'You can only delete videos you uploaded');
    const found = await muxApi(env, `/video/v1/playback-ids/${playbackId}`).catch((err) => {
      if (err.status === 404) return null;  // already gone
      throw err;
    });
    if (found?.object?.type === 'asset') await muxApi(env, `/video/v1/assets/${found.object.id}`, { method: 'DELETE' });
    return json({ deleted: true });
  }

  const video = String(url).match(VIDEO_RE);
  if (video) {
    const [, libraryId, videoId] = video;
    if (!env.BUNNY_STREAM_API_KEY || libraryId !== String(env.BUNNY_STREAM_LIBRARY_ID)) {
      throw new HttpError(403, 'This video is not in your library');
    }
    const expected = await hmacHex(env.BUNNY_STREAM_API_KEY, `delete:${uid}:${videoId}`);
    if (key !== expected) throw new HttpError(403, 'You can only delete videos you uploaded');
    const res = await fetch(`https://video.bunnycdn.com/library/${libraryId}/videos/${videoId}`, {
      method: 'DELETE',
      headers: { AccessKey: env.BUNNY_STREAM_API_KEY, Accept: 'application/json' }
    });
    if (!res.ok && res.status !== 404) throw new HttpError(502, `Bunny Stream refused the delete (${res.status})`);
    return json({ deleted: true });
  }

  const host = String(env.BUNNY_CDN_HOST || '').replace(/^https?:\/\//, '').replace(/\/+$/, '');
  let parsed;
  try { parsed = new URL(url); } catch { throw new HttpError(400, 'Not a file link'); }
  const path = decodeURIComponent(parsed.pathname.replace(/^\/+/, ''));

  // Course images uploaded since the move to R2
  const r2Host = String(env.R2_IMAGES_HOST || '').replace(/^https?:\/\//, '').replace(/\/+$/, '');
  if (env.COURSE_IMAGES && r2Host && parsed.host === r2Host) {
    if (!new RegExp(`^course-images/${uid}/[^/]+$`).test(path)) throw new HttpError(403, 'You can only delete files you uploaded');
    await env.COURSE_IMAGES.delete(path);
    return json({ deleted: true });
  }

  const ownPath = new RegExp(`^(course-images|pdfs)/${uid}/[^/]+$`);
  if (!host || parsed.host !== host || !ownPath.test(path)) {
    throw new HttpError(403, 'You can only delete files you uploaded');
  }
  const region = (env.BUNNY_STORAGE_REGION || '').trim();
  const storageHost = region ? `${region}.storage.bunnycdn.com` : 'storage.bunnycdn.com';
  const res = await fetch(`https://${storageHost}/${env.BUNNY_STORAGE_ZONE}/${path}`, {
    method: 'DELETE',
    headers: { AccessKey: env.BUNNY_STORAGE_PASSWORD }
  });
  if (!res.ok && res.status !== 404) throw new HttpError(502, `Bunny Storage refused the delete (${res.status})`);
  return json({ deleted: true });
});
