// Mux: video hosting. Every video is "signed", so its ID alone plays nothing:
// the player needs tokens made here, which stop working after a few hours.
// A lesson stores "mux:<asset ID>". The asset carries the uploader's uid in
// Mux's "passthrough" field, which is how we know whose video it is.
import { HttpError } from './auth.js';
import { signJwt } from './firestore.js';

export const MUX_KEYS = ['MUX_TOKEN_ID', 'MUX_TOKEN_SECRET', 'MUX_SIGNING_KEY', 'MUX_PRIVATE_KEY'];
// Must be longer than any lesson: a video stops when its token runs out
const LINK_SECONDS = 6 * 60 * 60;

/** Asset ID from a lesson's "mux:<asset ID>", or '' if it isn't a Mux video. */
export const muxId = (ref) => String(ref || '').match(/^mux:([A-Za-z0-9]{1,128})$/)?.[1] || '';

/** Call the Mux Video API. Returns the response's data, or null if it doesn't exist. */
export async function mux(env, path, method = 'GET', body) {
  const res = await fetch(`https://api.mux.com/video/v1/${path}`, {
    method,
    headers: {
      Authorization: `Basic ${btoa(`${env.MUX_TOKEN_ID.trim()}:${env.MUX_TOKEN_SECRET.trim()}`)}`,
      'Content-Type': 'application/json'
    },
    body: body && JSON.stringify(body)
  });
  if (res.status === 404) return null;
  if (res.status === 401 || res.status === 403) throw new HttpError(500, 'Mux refused the access token. Check MUX_TOKEN_ID and MUX_TOKEN_SECRET on Cloudflare.');
  if (res.status === 429) throw new HttpError(503, 'Mux is busy. Try again in a minute.');
  if (!res.ok) throw new HttpError(502, `Mux refused the request (${res.status})`);
  return res.status === 204 ? {} : (await res.json()).data;
}

// Owner and playback ID never change once a video is ready, so remember them:
// a class opening the same lesson doesn't use up Mux's API rate limit.
const ready = new Map();

/** True for videos filmed upright, like "9:16". */
function isTall(ratio) {
  const [w, h] = String(ratio || '').split(':').map(Number);
  return h > w;
}

/** Player address for a video that `owner` uploaded, or null while Mux is still processing it. */
export async function playerUrl(env, assetId, owner) {
  let video = ready.get(assetId);
  if (!video) {
    const asset = await mux(env, `assets/${assetId}`);
    if (!asset) throw new HttpError(404, 'Video not found');
    if (asset.status === 'errored') throw new HttpError(422, 'Mux could not process this video. Upload it again.');
    video = { owner: asset.passthrough, playbackId: asset.playback_ids?.find(p => p.policy === 'signed')?.id, ready: asset.status === 'ready', tall: isTall(asset.aspect_ratio) };
    if (video.ready && video.playbackId) ready.set(assetId, video);
  }
  // Stops an instructor from showing someone else's video by copying its ID
  if (!owner || video.owner !== owner) throw new HttpError(404, 'Video not found');
  if (!video.ready) return null;
  if (!video.playbackId) throw new HttpError(422, 'This video has no signed playback ID on Mux');

  const exp = Math.floor(Date.now() / 1000) + LINK_SECONDS;
  const raw = env.MUX_PRIVATE_KEY.trim();
  const sign = (aud) => signJwt({ sub: video.playbackId, aud, exp, kid: env.MUX_SIGNING_KEY.trim() }, raw.startsWith('-----') ? raw : atob(raw));
  let tokens;
  try {
    // One token each for the video, its poster and its seek-bar previews
    tokens = await Promise.all(['v', 't', 's'].map(sign));
  } catch {
    throw new HttpError(500, 'MUX_PRIVATE_KEY is not a valid key. Paste the whole private key from Mux.');
  }
  const q = new URLSearchParams({ 'playback-token': tokens[0], 'thumbnail-token': tokens[1], 'storyboard-token': tokens[2], 'accent-color': '#C5F82A' });
  return { src: `https://player.mux.com/${video.playbackId}?${q}`, expires: exp * 1000, tall: video.tall };
}
