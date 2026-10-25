// /sitemap.xml: the website pages, blog posts and public app pages (including
// every live course), so search engines find them all.
import { SITE_PAGES } from '../js/sites.js';
import { POSTS } from '../js/blog-posts.js';
import { listCourses } from '../js/public-db.js';

const PRIVATE = ['404', 'resume-view'];
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');

export async function onRequestGet({ env }) {
  const main = `https://${env.MAIN_HOST || 'delhischoolofretail.com'}`;
  const app = env.APP_HOST ? `https://${env.APP_HOST}` : main;
  const urls = [
    ...SITE_PAGES.filter(p => !PRIVATE.includes(p)).map(p => [`${main}/${p === 'index' ? '' : p}`]),
    ...POSTS.map(p => [`${main}/blog/${p.slug}`, p.updated || p.date]),
    [`${app}/courses`], [`${app}/practice`]
  ];
  try {
    for (const c of await listCourses()) if (c.lessons?.length) urls.push([`${app}/course?id=${encodeURIComponent(c.id)}`]);
  } catch {} // the rest of the sitemap is still useful
  const body = urls.map(([loc, mod]) => `  <url><loc>${esc(loc)}</loc>${mod ? `<lastmod>${mod}</lastmod>` : ''}</url>`).join('\n');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${body}\n</urlset>\n`, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8', 'Cache-Control': 'public, max-age=3600' }
  });
}
