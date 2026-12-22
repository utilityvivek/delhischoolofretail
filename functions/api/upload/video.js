// POST /api/upload/video  { title }     → { uploadId, uploadUrl }
// POST /api/upload/video  { uploadId }  → { url } once Mux has the file, else { pending: true }
// The browser sends the file straight to Mux using uploadUrl, a one-time
// address that works for 6 hours. The Mux keys never leave the server.
import { json, handle, requireInstructor, requireEnv, HttpError } from '../../_lib/auth.js';
import { MUX_KEYS, mux } from '../../_lib/mux.js';

export const onRequestPost = handle(async ({ request, env }) => {
  requireEnv(env, MUX_KEYS);
  const { uid } = await requireInstructor(request, env);
  const { title, uploadId } = await request.json().catch(() => ({}));

  if (uploadId) {
    if (!/^[A-Za-z0-9]{1,128}$/.test(uploadId)) throw new HttpError(400, 'Bad upload');
    const upload = await mux(env, `uploads/${uploadId}`);
    if (!upload || upload.new_asset_settings?.passthrough !== uid) throw new HttpError(404, 'Upload not found');
    if (upload.asset_id) return json({ url: `mux:${upload.asset_id}` });
    if (upload.status !== 'waiting') throw new HttpError(502, `Mux could not use this file${upload.error?.message ? `: ${upload.error.message}` : ''}`);
    return json({ pending: true });
  }

  const upload = await mux(env, 'uploads', 'POST', {
    cors_origin: new URL(request.url).origin,
    timeout: 6 * 60 * 60,  // enough for a large upload on a slow connection
    new_asset_settings: {
      playback_policies: ['signed'],
      passthrough: uid,
      meta: { title: String(title || 'Untitled lesson').slice(0, 200) }
    }
  });
  return json({ uploadId: upload.id, uploadUrl: upload.url });
});
