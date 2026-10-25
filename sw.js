// Service worker: makes the site installable as an app, loads repeat visits
// faster, and shows a friendly page when there's no internet.
//
// - Pages: always try the network first (so content is fresh), fall back to
//   the last saved copy, then to the offline page.
// - Our CSS, JS, images and fonts: served from the saved copy straight away
//   and refreshed in the background. File names change with every release
//   (?v=...), so updates still arrive.
// - Never touched: anything from another website (Firebase, Google fonts,
//   videos, payments) and our /api/ server calls.
//
// Bump VERSION to throw away everything saved by an older version.
const VERSION = 'dsr-2026-10-25b';
const PAGES = `${VERSION}-pages`;
const FILES = `${VERSION}-files`;
const OFFLINE = '/offline.html';
const PRECACHE = [OFFLINE, '/assets/icons/icon-192.png', '/assets/logo.svg', '/manifest.webmanifest'];
const STATIC = /\.(?:css|js|mjs|svg|png|jpe?g|webp|gif|ico|woff2?|webmanifest)$/i;

// A copy without "this was redirected" (Cloudflare redirects /x.html to /x),
// which browsers refuse to use as a page response.
async function plain(res) {
  return new Response(await res.blob(), { status: 200, headers: res.headers });
}

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(FILES);
    await Promise.all(PRECACHE.map(async (url) => {
      try {
        const res = await fetch(url, { cache: 'reload' });
        if (res.ok) await cache.put(url, res.redirected ? await plain(res) : res);
      } catch { /* offline during install: try again next time */ }
    }));
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keep = new Set([PAGES, FILES]);
    for (const key of await caches.keys()) if (!keep.has(key)) await caches.delete(key);
    await self.clients.claim();
  })());
});

async function fromNetworkFirst(request) {
  const cache = await caches.open(PAGES);
  try {
    const res = await fetch(request);
    if (res.ok && res.type === 'basic' && !res.redirected) cache.put(request, res.clone());
    return res;
  } catch {
    const url = new URL(request.url);
    const twin = url.pathname.endsWith('.html') ? url.pathname.slice(0, -5) : `${url.pathname}.html`;
    return (await cache.match(request))
      || (await cache.match(url.pathname, { ignoreSearch: true }))
      || (await cache.match(twin, { ignoreSearch: true }))
      || (await caches.match(OFFLINE))
      || new Response('You are offline', { status: 503, headers: { 'Content-Type': 'text/plain' } });
  }
}

async function fromCacheThenRefresh(event) {
  const cache = await caches.open(FILES);
  const cached = await cache.match(event.request);
  const refresh = fetch(event.request).then((res) => {
    if (res.ok && res.type === 'basic') cache.put(event.request, res.clone());
    return res;
  }).catch(() => null);
  if (cached) { event.waitUntil(refresh); return cached; }
  return (await refresh) || new Response('', { status: 504 });
}

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET') return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.startsWith('/api/')) return;
  if (request.mode === 'navigate') { event.respondWith(fromNetworkFirst(request)); return; }
  if (STATIC.test(url.pathname)) event.respondWith(fromCacheThenRefresh(event));
});
