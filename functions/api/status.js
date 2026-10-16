// GET /api/status
// A plain page for the site owner: is the server allowed to save progress?
// Shows no secrets, only whether the key is present and working.
import { firestore, adminConfigured } from '../_lib/firestore.js';

const page = (ok, title, detail) => new Response(`<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Server status</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#F6F6F2;font:16px/1.5 system-ui,sans-serif;color:#15171C}
.c{max-width:460px;margin:24px;background:#fff;border:1px solid #E4E4DE;border-radius:20px;padding:28px}
.i{width:48px;height:48px;border-radius:14px;display:grid;place-items:center;font-weight:800;font-size:22px;background:${ok ? '#C5F82A' : '#FBE3DF'};color:${ok ? '#15171C' : '#9A2B1B'}}
h1{font-size:22px;margin:16px 0 6px}p{margin:0;color:#464852}</style></head>
<body><div class="c"><div class="i">${ok ? '✓' : '!'}</div><h1>${title}</h1><p>${detail}</p></div></body></html>`,
  { status: 200, headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' } });

export async function onRequestGet({ env }) {
  if (!adminConfigured(env)) {
    return page(false, 'Server progress is off', 'The FIREBASE_SERVICE_ACCOUNT key has not been added on Cloudflare yet, or the site has not been redeployed since. Lessons still save the older way.');
  }
  try {
    await firestore(env).get('users/status-check');
    return page(true, 'Server progress is on', 'The key works. Lessons, XP, certificates and the leaderboard are saved by the server. You can publish the new Firestore rules now.');
  } catch (err) {
    return page(false, 'The key is not working', `${String(err.message || 'Unknown error').replace(/[<>&]/g, '')} Check that you pasted the whole key file, then redeploy.`);
  }
}
