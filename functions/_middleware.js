// Runs in front of every page (not images, CSS or JS; see _routes.json).
//
// One Cloudflare Pages project answers on two addresses:
//   delhischoolofretail.com      the public website
//   app.delhischoolofretail.com  the app (sign-in, courses, learning, instructors)
//
// - A page asked for on the wrong address is sent to the right one, so old
//   links and bookmarks keep working. Help, policies and certificate checks
//   (SHARED_PAGES) open on both, so the app never sends people to the website.
// - app.delhischoolofretail.com/ opens the course catalogue for new visitors,
//   and My learning or the instructor portal for people signed in.
// - Links in pages that point to the other address are rewritten to full
//   addresses, so visitors go straight there without a redirect.
// - Personal app pages are kept out of search results.
// - Each course page gets its own title, description and course data, so search
//   results and WhatsApp previews show the course and not just "Course".
// Any other address (preview links) serves everything, unchanged.
//
// Google AdSense switches on with the Cloudflare variable ADSENSE_CLIENT
// (ca-pub-…): the ownership tag goes on every website page and ads on the
// blog only, never in the app. /ads.txt is functions/ads.txt.js.
//
// The split is OFF until the Cloudflare variable APP_HOST is set (to
// app.delhischoolofretail.com). Until then the whole site stays on one
// address, exactly as before, so nothing breaks while the app address is
// being set up.
import { pageKey, sideOf, hostSide, crossHref, SHARED_PAGES, PRIVATE_APP_PAGES } from '../js/sites.js';
import { getPublicDoc } from '../js/public-db.js';

function hostsFrom(env, url) {
  if (!env.APP_HOST) return null;
  // Port only matters when testing on your own computer
  return { main: env.MAIN_HOST || 'delhischoolofretail.com', app: env.APP_HOST, protocol: url.protocol, port: url.port || undefined };
}

// Tells the page's scripts which address is which, so the links they build go straight to the right place
class HostsMeta {
  constructor(hosts) { this.hosts = hosts; }
  element(el) { el.append(`<meta name="dsr-hosts" content="${this.hosts.main}|${this.hosts.app}">`, { html: true }); }
}

class LinkFixer {
  constructor(attr, host, hosts) { this.attr = attr; this.host = host; this.hosts = hosts; }
  element(el) {
    const v = el.getAttribute(this.attr);
    const fixed = crossHref(v, this.host, this.hosts);
    if (fixed !== v) el.setAttribute(this.attr, fixed);
  }
}

export async function onRequest({ request, env, next }) {
  const url = new URL(request.url);
  // Claude Code skills are kept in the repo but are not part of the website
  if (url.pathname.startsWith('/.claude/')) return new Response('Not found', { status: 404 });
  const hosts = hostsFrom(env, url);
  const here = hosts && hostSide(url.hostname, hosts);
  if (!here || url.pathname.startsWith('/api/')) return withAds(await withCourse(next(), url, env), env, pageKey(url.pathname));

  const { main, app } = hosts;
  const port = url.port ? `:${url.port}` : '';

  // www.delhischoolofretail.com -> delhischoolofretail.com
  if (url.hostname === `www.${main}`) {
    return Response.redirect(`${url.protocol}//${main}${port}${url.pathname}${url.search}`, 301);
  }

  const key = pageKey(url.pathname);
  if (key && request.method === 'GET') {
    // The app's front door: new visitors see all courses (with Sign in in the
    // menu); signed-in people get their own home. The cookie is only a hint,
    // each page still checks sign-in itself.
    if (here === 'app' && url.pathname === '/') {
      const role = (request.headers.get('Cookie') || '').match(/(?:^|;\s*)dsr_app=(learner|instructor)/)?.[1];
      const home = role === 'instructor' ? 'instructor' : role ? 'learn' : 'courses';
      return fixLinks(await env.ASSETS.fetch(new Request(new URL('/' + home, url), request)), url.hostname, hosts, home);
    }
    // The app's own front door, not the website's home page
    if (here === 'app' && key === 'index') return Response.redirect(`${url.protocol}//${app}${port}/`, 302);
    const side = sideOf(key);
    if (side !== here && !SHARED_PAGES.includes(key)) {
      const target = `${url.protocol}//${side === 'app' ? app : main}${port}${url.pathname}${url.search}`;
      return Response.redirect(target, 302);
    }
  }

  const res = await withCourse(next(), url, env);
  if (!key) return res;
  const page = fixLinks(res, url.hostname, hosts, key);
  return here === 'app' ? page : withAds(page, env, key); // no ads in the app, shared pages included
}

class SetContent {
  constructor(value) { this.value = value; }
  element(el) { if (el.tagName === 'title') el.setInnerContent(this.value); else el.setAttribute('content', this.value); }
}
/** The page and its course are fetched together; if the course can't be read in time, the page keeps its general tags. */
async function withCourse(page, url, env) {
  const id = pageKey(url.pathname) === 'course' && url.searchParams.get('id');
  if (!id || !/^[\w-]{1,128}$/.test(id)) return page;
  const [res, c] = await Promise.all([page, Promise.race([
    getPublicDoc(`courses/${id}`, { cf: { cacheTtl: 300, cacheEverything: true } }).catch(() => null),
    new Promise(done => setTimeout(done, 1500, null))
  ])]);
  const n = c?.lessons?.length;
  if (!n || !c.title || !(res.headers.get('Content-Type') || '').includes('text/html')) return res;

  const main = `https://${env.MAIN_HOST || 'delhischoolofretail.com'}`;
  const link = `${env.APP_HOST ? `https://${env.APP_HOST}` : main}/course?id=${id}`;
  const title = `${c.title} | Delhi School of Retail`;
  const intro = String(c.description || '').trim().replace(/\.$/, '').slice(0, 200);
  const description = `${intro ? `${intro}. ` : ''}${n} short Hinglish ${n === 1 ? 'lesson' : 'lessons'} for retail employees in India, with a certificate employers can verify.`;
  const data = JSON.stringify({
    '@context': 'https://schema.org', '@type': 'Course', name: c.title, description, url: link,
    provider: { '@type': 'EducationalOrganization', '@id': `${main}/#org`, name: 'Delhi School of Retail', url: `${main}/` },
    offers: { '@type': 'Offer', category: c.price > 0 ? 'Paid' : 'Free', price: c.price > 0 ? c.price : 0, priceCurrency: 'INR' }
  }).replace(/</g, '\\u003c'); // a "</script>" in a course title can't end the tag early
  const fresh = new Response(res.body, res);
  fresh.headers.delete('ETag'); // the tags change when the course does, not only when this file does
  return new HTMLRewriter()
    .on('head > title', new SetContent(title))
    .on('meta[property="og:title"]', new SetContent(title))
    .on('meta[name="description"], meta[property="og:description"]', new SetContent(description))
    .on('head', { element(el) {
      el.append(`<link rel="canonical" href="${link}"><meta property="og:url" content="${link}"><script type="application/ld+json">${data}</script>`, { html: true });
    } })
    .transform(fresh);
}

class AdsHead {
  constructor(client, blog) { this.client = client; this.blog = blog; }
  element(el) {
    el.append(`<meta name="google-adsense-account" content="${this.client}">`, { html: true });
    if (this.blog) el.append(`<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${this.client}" crossorigin="anonymous"></script>`, { html: true });
  }
}
function withAds(res, env, key) {
  const client = env.ADSENSE_CLIENT;
  if (!client || !/^ca-pub-\d{10,20}$/.test(client) || !key || sideOf(key) !== 'site') return res;
  if (!(res.headers.get('Content-Type') || '').includes('text/html')) return res;
  return new HTMLRewriter().on('head', new AdsHead(client, key === 'blog' || key.startsWith('blog/'))).transform(res);
}

function fixLinks(res, host, hosts, key) {
  if (!(res.headers.get('Content-Type') || '').includes('text/html')) return res;
  let out = new HTMLRewriter()
    .on('head', new HostsMeta(hosts))
    .on('a[href]', new LinkFixer('href', host, hosts))
    .on('form[action]', new LinkFixer('action', host, hosts))
    .transform(res);
  if (PRIVATE_APP_PAGES.includes(key)) {
    out = new Response(out.body, out);
    out.headers.set('X-Robots-Tag', 'noindex');
  }
  return out;
}
