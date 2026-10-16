// Resume rendering shared by the builder (resume.html) and the public,
// verifiable view (resume-view.html). Three A4 templates; the browser's
// print engine turns them into a 1–2 page PDF.
import { escapeHtml, formatCertId } from './util.js?v=20261016-e';

export const TEMPLATES = [
  { id: 'classic', name: 'Classic', desc: 'One column, clear sections' },
  { id: 'modern', name: 'Modern', desc: 'Dark header, side column' },
  { id: 'minimal', name: 'Minimal', desc: 'Airy, labels on the left' }
];

export const SITE = 'https://delhischoolofretail.com';
export const verifyUrl = (id) => `${SITE}/resume-view.html?id=${id}`;

const e = (s) => escapeHtml(String(s ?? ''));
const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

/** '2024-03' -> 'Mar 2024' */
export function monthLabel(v) {
  const m = /^(\d{4})-(\d{2})$/.exec(v || '');
  return m ? `${MONTHS[Number(m[2]) - 1]} ${m[1]}` : e(v);
}

function dateRange(x) {
  const from = x.from ? monthLabel(x.from) : '';
  const to = x.current ? 'Present' : (x.to ? monthLabel(x.to) : '');
  return [from, to].filter(Boolean).join(' – ');
}

/** Description text -> bullet list (one line per bullet). */
function bullets(text) {
  const lines = String(text || '').split(/\n+/).map(l => l.replace(/^[-•*\s]+/, '').trim()).filter(Boolean);
  if (!lines.length) return '';
  if (lines.length === 1) return `<p class="rz-p">${e(lines[0])}</p>`;
  return `<ul class="rz-ul">${lines.map(l => `<li>${e(l)}</li>`).join('')}</ul>`;
}

const check = '<svg class="rz-tick" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>';

/**
 * QR code as inline SVG (crisp in print). Needs window.qrcode (qrcode-generator).
 */
export function qrSvg(text, { dark = '#15171C', light = 'transparent' } = {}) {
  if (!window.qrcode) return '';
  const qr = window.qrcode(0, 'M');
  qr.addData(text);
  qr.make();
  const n = qr.getModuleCount();
  let d = '';
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) if (qr.isDark(r, c)) d += `M${c} ${r}h1v1h-1z`;
  return `<svg class="rz-qr" viewBox="0 0 ${n} ${n}" shape-rendering="crispEdges" aria-hidden="true"><rect width="${n}" height="${n}" fill="${light}"/><path d="${d}" fill="${dark}"/></svg>`;
}

let qrLoading = null;
export function loadQrLibrary() {
  if (window.qrcode) return Promise.resolve();
  qrLoading ??= new Promise((resolve, reject) => {
    const s = document.createElement('script');
    s.src = 'https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js';
    s.onload = resolve;
    s.onerror = () => reject(new Error('Could not load QR library'));
    document.head.appendChild(s);
  });
  return qrLoading;
}

/* ------------------------------------------------------------ sections */

function contactItems(r) {
  return [
    r.city && { k: 'City', v: e(r.city) },
    r.phone && { k: 'Phone', v: e(r.phone) },
    r.email && { k: 'Email', v: e(r.email) }
  ].filter(Boolean);
}

/**
 * Certificates earned at DSR. `verified` maps certId -> true (checked against
 * the public certificate record), false (could not be checked) or undefined
 * (not checked: builder preview).
 */
function coursesBlock(r, verified) {
  const list = (r.courses || []);
  if (!list.length) return [];
  return list.map(c => {
    const v = verified?.[c.certId];
    const state = v === true ? `<span class="rz-ver">${check}Verified</span>` : v === false ? '<span class="rz-ver is-bad">Not verified</span>' : '';
    return `<div class="rz-item rz-a rz-course">
      <div class="rz-row"><b>${e(c.title)}</b>${state}</div>
      <div class="rz-meta">${[c.category, c.issued ? `Completed ${monthLabel(c.issued.slice(0, 7))}` : '', c.certId ? `Certificate ${e(formatCertId(c.certId))}` : ''].filter(Boolean).map(e).join(' · ')}</div>
    </div>`;
  });
}

function experienceBlock(r) {
  return (r.experience || []).filter(x => x.role || x.company).map(x => `
    <div class="rz-item rz-a">
      <div class="rz-row"><b>${e(x.role)}</b><span class="rz-date">${dateRange(x)}</span></div>
      <div class="rz-meta">${[x.company, x.place].filter(Boolean).map(e).join(', ')}</div>
      ${bullets(x.details)}
    </div>`);
}

function educationBlock(r) {
  return (r.education || []).filter(x => x.title).map(x => `
    <div class="rz-item rz-a">
      <div class="rz-row"><b>${e(x.title)}</b><span class="rz-date">${e(x.year)}</span></div>
      ${x.place ? `<div class="rz-meta">${e(x.place)}</div>` : ''}
    </div>`);
}

const chips = (arr) => (arr || []).filter(Boolean).length
  ? `<div class="rz-chips">${arr.filter(Boolean).map(s => `<span>${e(s)}</span>`).join('')}</div>` : '';

const languagesText = (r) => (r.languages || []).filter(l => l.name)
  .map(l => `${e(l.name)}${l.level ? ` <span class="rz-muted">(${e(l.level)})</span>` : ''}`).join(', ');

function prefsBlock(r) {
  const p = r.prefs || {};
  const rows = [
    p.roles && ['Looking for', e(p.roles)],
    p.locations && ['Locations', e(p.locations)],
    (p.shifts || []).length && ['Shifts', p.shifts.map(e).join(', ')],
    p.joining && ['Can join', e(p.joining)]
  ].filter(Boolean);
  if (!rows.length) return '';
  return `<dl class="rz-dl">${rows.map(([k, v]) => `<dt>${k}</dt><dd>${v}</dd>`).join('')}</dl>`;
}

function statsLine(r) {
  const s = r.stats;
  if (!r.showStats || !s) return '';
  return [s.levelName && `Level ${s.level} · ${e(s.levelName)}`, s.xp && `${s.xp} XP`, s.badges && `${s.badges} badge${s.badges === 1 ? '' : 's'}`].filter(Boolean).join(' · ');
}

function verifyBlock(r, qr) {
  const id = r.resumeId;
  return `<div class="rz-verify rz-a">
    ${qr ? `<div class="rz-qrbox">${qr}</div>` : ''}
    <div>
      <div class="rz-vk"><span class="rz-logo"></span>Delhi School of Retail</div>
      <div class="rz-vt">${id ? `Resume ID <b>${e(formatCertId(id))}</b>` : 'Save to get your Resume ID'}</div>
      <div class="rz-vs">${id ? `Scan or visit delhischoolofretail.com/verify to check certificates` : 'Employers use it to check your certificates'}</div>
    </div>
  </div>`;
}

/** blocks: HTML string or array of unbreakable blocks. The heading stays with the first one. */
function section(title, blocks) {
  const list = (Array.isArray(blocks) ? blocks : [blocks]).filter(Boolean);
  if (!list.length) return '';
  const [first, ...rest] = list;
  return `<section class="rz-sec"><div class="rz-a rz-keep"><h2>${title}</h2>${first}</div>${rest.join('')}</section>`;
}
const withStats = (blocks, stats) => stats ? [...blocks, `<div class="rz-meta rz-stats rz-a">${stats}</div>`] : blocks;

/* ------------------------------------------------------------ templates */

function header(r, { withPhoto = true } = {}) {
  const photo = withPhoto && r.showPhoto && r.photoURL ? `<img class="rz-photo" src="${e(r.photoURL)}" alt="" referrerpolicy="no-referrer" />` : '';
  return `<header class="rz-head">
    <div class="rz-id">
      <h1>${e(r.name || 'Your name')}</h1>
      ${r.headline ? `<div class="rz-headline">${e(r.headline)}</div>` : ''}
      <div class="rz-contact">${contactItems(r).map(c => `<span>${c.v}</span>`).join('')}</div>
    </div>
    ${photo}
  </header>`;
}

function classic(r, o) {
  const stats = statsLine(r);
  return `
    <div class="rz-a">${header(r)}<div class="rz-rule"></div></div>
    ${section('About', r.summary ? `<p class="rz-p">${e(r.summary)}</p>` : '')}
    ${section('Experience', experienceBlock(r))}
    ${section('Delhi School of Retail certificates', withStats(coursesBlock(r, o.verified), stats))}
    ${section('Skills', chips(r.skills))}
    ${section('Education', educationBlock(r))}
    ${section('Languages', languagesText(r) ? `<p class="rz-p">${languagesText(r)}</p>` : '')}
    ${section('Job preferences', prefsBlock(r))}
    ${verifyBlock(r, o.qr)}`;
}

function modern(r, o) {
  const stats = statsLine(r);
  return `
    <div class="rz-band rz-a">${header(r)}</div>
    <div class="rz-cols">
      <div class="rz-main">
        ${section('About', r.summary ? `<p class="rz-p">${e(r.summary)}</p>` : '')}
        ${section('Experience', experienceBlock(r))}
        ${section('Certificates', coursesBlock(r, o.verified))}
        ${section('Education', educationBlock(r))}
      </div>
      <aside class="rz-side">
        ${section('Skills', chips(r.skills))}
        ${section('Languages', (r.languages || []).filter(l => l.name).length ? `<div>${r.languages.filter(l => l.name).map(l => `<div class="rz-lang"><b>${e(l.name)}</b><span>${e(l.level || '')}</span></div>`).join('')}</div>` : '')}
        ${section('Job preferences', prefsBlock(r))}
        ${stats ? section('Learning record', `<p class="rz-p">${stats}</p>`) : ''}
        ${verifyBlock(r, o.qr)}
      </aside>
    </div>`;
}

function minimal(r, o) {
  const stats = statsLine(r);
  const row = (label, blocks) => {
    const list = (Array.isArray(blocks) ? blocks : [blocks]).filter(Boolean);
    if (!list.length) return '';
    return `<section class="rz-mrow"><h2>${label}</h2><div class="rz-body">${list.map(b => b.includes('rz-a') ? b : `<div class="rz-a">${b}</div>`).join('')}</div></section>`;
  };
  return `
    <div class="rz-a">${header(r)}</div>
    ${row('About', r.summary ? `<p class="rz-p">${e(r.summary)}</p>` : '')}
    ${row('Experience', experienceBlock(r))}
    ${row('Certificates', withStats(coursesBlock(r, o.verified), stats))}
    ${row('Skills', (r.skills || []).filter(Boolean).length ? `<p class="rz-p">${r.skills.filter(Boolean).map(e).join(' · ')}</p>` : '')}
    ${row('Education', educationBlock(r))}
    ${row('Languages', languagesText(r) ? `<p class="rz-p">${languagesText(r)}</p>` : '')}
    ${row('Preferences', prefsBlock(r))}
    <div class="rz-mrow rz-mfoot"><div></div>${verifyBlock(r, o.qr)}</div>`;
}

/**
 * Estimate how the print engine splits the sheet into A4 pages. Blocks marked
 * .rz-a never split, so a block that crosses a page edge moves to the next page.
 * Returns { pages, breaks } with break positions in sheet pixels.
 */
export function paginate(sheetEl, pageHeight) {
  const rz = sheetEl.querySelector('.rz');
  if (!rz) return { pages: 1, breaks: [] };
  const base = rz.getBoundingClientRect().top;
  const scale = rz.getBoundingClientRect().height / rz.offsetHeight || 1;
  const atomsIn = (el) => [...el.querySelectorAll('.rz-a')].filter(a => !a.parentElement.closest('.rz-a'))
    .map(a => { const b = a.getBoundingClientRect(); return { top: (b.top - base) / scale, bottom: (b.bottom - base) / scale }; })
    .sort((x, y) => x.top - y.top);
  const run = (atoms) => {
    let shift = 0, page = 1, end = pageHeight;
    const breaks = [];
    for (const a of atoms) {
      let t = a.top + shift, b = a.bottom + shift;
      while (t >= end) { breaks.push(end - shift); page++; end += pageHeight; }
      if (b > end) {
        if (b - t <= pageHeight) { breaks.push(a.top); shift += end - t; page++; end += pageHeight; }
        else while (b > end) { breaks.push(end - shift); page++; end += pageHeight; }
      }
    }
    return { pages: page, breaks };
  };
  const cols = rz.querySelectorAll('.rz-main, .rz-side');
  if (!cols.length) return run(atomsIn(rz));
  const head = [...rz.querySelectorAll('.rz-band')].map(a => { const b = a.getBoundingClientRect(); return { top: (b.top - base) / scale, bottom: (b.bottom - base) / scale }; });
  return [...cols].map(c => run([...head, ...atomsIn(c)])).sort((x, y) => y.pages - x.pages)[0];
}

/** Render the resume sheet. opts: { verified, qr } */
export function renderResume(r, opts = {}) {
  const t = TEMPLATES.some(x => x.id === r.template) ? r.template : 'classic';
  const body = t === 'modern' ? modern(r, opts) : t === 'minimal' ? minimal(r, opts) : classic(r, opts);
  return `<article class="rz rz-${t}">${body}</article>`;
}
