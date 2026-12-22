// POST /api/upload/delete  { url }
// Deletes a video from Mux, or a course image or PDF from R2. Instructors can
// only delete what they uploaded: files live under a folder named after their
// uid, and Mux videos carry their uid.
import { json, handle, requireInstructor, requireEnv, HttpError } from '../../_lib/auth.js';
import { MUX_KEYS, mux, muxId } from '../../_lib/mux.js';

export const onRequestPost = handle(async ({ request, env }) => {
  const { uid } = await requireInstructor(request, env);
  const { url = '' } = await request.json().catch(() => ({}));

  const assetId = muxId(url);
  if (assetId) {
    requireEnv(env, MUX_KEYS);
    const asset = await mux(env, `assets/${assetId}`);
    if (asset && asset.passthrough !== uid) throw new HttpError(403, 'You can only delete videos you uploaded');
    if (asset) await mux(env, `assets/${assetId}`, 'DELETE');
    return json({ deleted: true });
  }

  requireEnv(env, ['COURSE_IMAGES', 'R2_IMAGES_HOST']);
  let file;
  try { file = new URL(url); } catch { throw new HttpError(400, 'Not a file link'); }
  const path = decodeURIComponent(file.pathname.slice(1));
  const host = env.R2_IMAGES_HOST.replace(/^https?:\/\//, '').replace(/\/+$/, '');
  if (file.host !== host || !new RegExp(`^(course-images|pdfs)/${uid}/[^/]+$`).test(path)) {
    throw new HttpError(403, 'You can only delete files you uploaded');
  }
  await env.COURSE_IMAGES.delete(path);
  return json({ deleted: true });
});
