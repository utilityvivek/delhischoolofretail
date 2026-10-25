// Runs in front of every page (not images, CSS or JS; see _routes.json).
//
// One Cloudflare Pages project answers on two addresses:
//   delhischoolofretail.com      the public website
//   app.delhischoolofretail.com  the app (sign-in, courses, learning, instructors)
//
// - A page asked for on the wrong address is sent to the right one, so old
//   links and bookmarks keep working.
// - app.delhischoolofretail.com/ opens the course catalogue for new visitors,
//   and My learning or the instructor portal for people signed in.
// - Links in pages that point to the other address are rewritten to full
//   addresses, so visitors go straight there without a redirect.
// - Personal app pages are kept out of search results.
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
import { pageKey, sideOf, hostSide, crossHref, PRIVATE_APP_PAGES } from '../js/sites.js';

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
  if (!here || url.pathname.startsWith('/api/')) return withAds(await next(), env, pageKey(url.pathname));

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
    const side = sideOf(key);
    if (side !== here) {
      const target = `${url.protocol}//${side === 'app' ? app : main}${port}${url.pathname}${url.search}`;
      return Response.redirect(target, 302);
    }
  }

  const res = await next();
  return key ? withAds(fixLinks(res, url.hostname, hosts, key), env, key) : res;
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
