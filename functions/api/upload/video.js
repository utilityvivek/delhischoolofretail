// POST /api/upload/video  { title }
// Creates a Mux direct upload and returns its one-time upload address, so the
// browser sends the file straight to Mux. The Mux keys never leave the server.
//
// GET /api/upload/video?id=<uploadId>
// Once Mux has the file: the lesson's video link, and a key that proves this
// instructor uploaded it (needed to play it in their course and to delete it).
import { json, handle, requireInstructor, requireEnv, HttpError } from '../../_lib/auth.js';
import { MUX_ENV, muxApi, muxUrl, videoKey } from '../../_lib/mux.js';

export const onRequestPost = handle(async ({ request, env }) => {
  requireEnv(env, MUX_ENV);
  const { uid } = await requireInstructor(request, env);
  const { title } = await request.json().catch(() => ({}));

  const upload = await muxApi(env, '/video/v1/uploads', {
    method: 'POST',
    body: JSON.stringify({
      cors_origin: new URL(request.url).origin,
      timeout: 6 * 60 * 60,  // enough for a large file on a slow connection
      new_asset_settings: {
        playback_policies: ['signed'],  // plays only with a pass from /api/media/video-token
        video_quality: 'basic',         // free to encode
        passthrough: uid,
        meta: { title: String(title || 'Untitled lesson').slice(0, 200), creator_id: uid }
      }
    })
  });
  return json({ uploadId: upload.id, uploadUrl: upload.url });
});

export const onRequestGet = handle(async ({ request, env }) => {
  requireEnv(env, MUX_ENV);
  const { uid } = await requireInstructor(request, env);
  const id = new URL(request.url).searchParams.get('id') || '';
  if (!/^[A-Za-z0-9]{10,64}$/.test(id)) throw new HttpError(400, 'Bad upload id');

  const upload = await muxApi(env, `/video/v1/uploads/${id}`);
  if (upload.new_asset_settings?.passthrough !== uid) throw new HttpError(403, 'This upload is not yours');
  if (['errored', 'cancelled', 'timed_out'].includes(upload.status)) {
    throw new HttpError(409, upload.error?.message || `Upload ${upload.status.replace('_', ' ')}`);
  }
  if (!upload.asset_id) return json({ ready: false });

  const asset = await muxApi(env, `/video/v1/assets/${upload.asset_id}`);
  if (asset.status === 'errored') throw new HttpError(422, asset.errors?.messages?.[0] || 'Mux could not read this video file');
  const playbackId = (asset.playback_ids || []).find(p => p.policy === 'signed')?.id;
  if (!playbackId) return json({ ready: false });
  return json({ ready: true, url: muxUrl(playbackId), key: await videoKey(env, uid, playbackId) });
});
