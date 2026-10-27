// POST /api/upload/video  { title }
// Once the private R2 video bucket is bound as VIDEOS, answers { r2: true } and
// the browser sends the video to /api/upload/file?kind=video instead. Until then, creates
// an empty video in Bunny Stream and returns a short-lived signature so the
// browser can upload the file straight to Bunny over TUS. The Stream API key
// never leaves the server.
import { json, handle, requireInstructor, requireEnv, sha256Hex, hmacHex, HttpError } from '../../_lib/auth.js';

export const onRequestPost = handle(async ({ request, env }) => {
  if (env.VIDEOS) {
    await requireInstructor(request, env);
    return json({ r2: true });
  }
  requireEnv(env, ['BUNNY_STREAM_LIBRARY_ID', 'BUNNY_STREAM_API_KEY']);
  const { uid } = await requireInstructor(request, env);

  const { title } = await request.json().catch(() => ({}));
  const cleanTitle = String(title || 'Untitled lesson').slice(0, 200);
  const libraryId = env.BUNNY_STREAM_LIBRARY_ID;

  const created = await fetch(`https://video.bunnycdn.com/library/${libraryId}/videos`, {
    method: 'POST',
    headers: { AccessKey: env.BUNNY_STREAM_API_KEY, 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify({ title: cleanTitle })
  });
  if (!created.ok) throw new HttpError(502, `Bunny Stream refused the video (${created.status})`);
  const { guid: videoId } = await created.json();

  // Signature valid for 6 hours: enough for a large upload on a slow connection
  const expires = Math.floor(Date.now() / 1000) + 6 * 60 * 60;
  const signature = await sha256Hex(`${libraryId}${env.BUNNY_STREAM_API_KEY}${expires}${videoId}`);

  return json({
    libraryId,
    videoId,
    expires,
    signature,
    // Proof of ownership, stored with the lesson so the uploader can delete it later
    deleteKey: await hmacHex(env.BUNNY_STREAM_API_KEY, `delete:${uid}:${videoId}`),
    embedUrl: `https://iframe.mediadelivery.net/embed/${libraryId}/${videoId}`
  });
});
