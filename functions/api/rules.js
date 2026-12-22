// GET  /api/rules  → { same, site, live, publishedAt }: are the published Firestore rules this repo's?
// POST /api/rules  → the same, after publishing this repo's firestore.rules if they differ
// Called after a change to firestore.rules goes live (see README). It needs no
// sign-in because it takes no input: all it can do is publish the file that is
// in the live version of the site. Only on the live address, since Cloudflare
// keeps old deployments reachable and those hold old rules.
import { json, handle, sha256Hex, HttpError } from '../_lib/auth.js';
import { accessToken } from '../_lib/firestore.js';

const hash = (rules) => sha256Hex(rules.replace(/\r\n/g, '\n').trim());

async function google(env, path, method = 'GET', body) {
  const res = await fetch(`https://firebaserules.googleapis.com/v1/${path}`, {
    method,
    headers: { Authorization: `Bearer ${await accessToken(env, 'https://www.googleapis.com/auth/firebase')}`, 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body)
  });
  const data = await res.json().catch(() => ({}));
  if (res.status === 403) throw new HttpError(500, 'The Firebase key is not allowed to manage rules. Give its service account the role "Firebase Rules Admin".');
  if (!res.ok) throw new HttpError(500, `Google refused: ${data.error?.message || res.status}`);
  return data;
}

const run = (publish) => handle(async ({ request, env }) => {
  const url = new URL(request.url);
  if (!env.APP_HOST || url.hostname !== env.APP_HOST) throw new HttpError(404, 'Only on the live app address');
  const rules = await (await env.ASSETS.fetch(new URL('/firestore.rules', url))).text();
  if (!rules.includes('service cloud.firestore')) throw new HttpError(500, 'firestore.rules is missing from the site');

  const project = `projects/${env.FIREBASE_PROJECT_ID || 'retail-learning-marketplace'}`;
  const name = `${project}/releases/cloud.firestore`;
  const release = await google(env, name);
  const files = (await google(env, release.rulesetName)).source.files;
  const [site, live] = await Promise.all([hash(rules), hash(files.map(f => f.content).join('\n'))]);
  if (site === live || !publish) return json({ same: site === live, site, live, publishedAt: release.updateTime });

  // Google checks the rules here and refuses broken ones, so the live ones stay
  const ruleset = await google(env, `${project}/rulesets`, 'POST', { source: { files: [{ name: 'firestore.rules', content: rules }] } });
  const now = await google(env, name, 'PATCH', { release: { name, rulesetName: ruleset.name } });
  return json({ same: true, published: true, site, live: site, replaced: live, publishedAt: now.updateTime });
});

export const onRequestGet = run(false);
export const onRequestPost = run(true);
