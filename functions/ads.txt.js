// /ads.txt for Google AdSense, made from the Cloudflare variable ADSENSE_CLIENT (ca-pub-…)
export function onRequestGet({ env }) {
  const m = /^ca-pub-(\d{10,20})$/.exec(env.ADSENSE_CLIENT || '');
  if (!m) return new Response('Not found', { status: 404 });
  return new Response(`google.com, pub-${m[1]}, DIRECT, f08c47fec0942fa0\n`, {
    headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'public, max-age=3600' }
  });
}
