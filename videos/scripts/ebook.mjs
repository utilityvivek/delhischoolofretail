// Builds a mini ebook (A4) for a lesson from public/lessons/<slug>/ebook.json,
// plus a PNG of every page.
//
// Two formats:
//  - "pages" (current): the ebook lists its own pages as typed blocks
//    (report, formula, flow, pace, table, fill, quiz, ...), so every topic
//    gets a layout that suits it. A cover variant and a closing thank-you
//    page with the website CTA and QR code are added automatically.
//  - legacy: fixed five pages (intro, steps, case, practice) in one of
//    three designs.
//
//   npm run ebook -- <slug> [editorial|tag|workbook]   (editorial = owner's choice, default)
//   → out/<slug>-ebook-<style>.pdf, out/<slug>-ebook-<style>-p<n>.png
//
// Uses the same headless Chrome as the renders (REMOTION_BROWSER_EXECUTABLE).

import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import QRCode from 'qrcode';
import { ROOT, lessonDir, readLesson } from './lib/lesson.mjs';
import { cover as coverX, closing as closingX, ENDS_CSS } from './lib/ebook-ends.mjs';
import { existsSync } from 'node:fs';

const [slug, style = 'editorial'] = process.argv.slice(2);
if (!slug || !['editorial', 'tag', 'workbook'].includes(style)) {
  console.error('usage: npm run ebook -- <slug> [editorial|tag|workbook]');
  process.exit(1);
}
const chrome = process.env.REMOTION_BROWSER_EXECUTABLE;
if (!chrome) {
  console.error('Set REMOTION_BROWSER_EXECUTABLE to a Chrome/Chromium binary (see README).');
  process.exit(1);
}
const lesson = readLesson(slug);
const e = JSON.parse(readFileSync(join(lessonDir(slug), 'ebook.json'), 'utf8'));

const iconSrc = readFileSync(join(ROOT, 'src/components/Icon.tsx'), 'utf8');
const PATHS = Function(`return ${iconSrc.slice(iconSrc.indexOf('const PATHS = ') + 14, iconSrc.indexOf(' as const;'))}`)();
const icon = (name, color = 'currentColor', size = 22) =>
  `<svg viewBox="0 0 24 24" width="${size}" height="${size}" fill="none">${(PATHS[name] ?? PATHS.check)
    .map((d) => `<path d="${d}" stroke="${color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>`).join('')}</svg>`;
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const mark = (s, h) => (h ? esc(s).replace(esc(h), `<em>${esc(h)}</em>`) : esc(s));
const file = (p) => pathToFileURL(join(ROOT, p)).href;
const course = lesson.course ?? 'Customer service';
// where this lesson sits in the curriculum (for the cover's course tag and progress)
const META = (() => {
  try {
    const cur = JSON.parse(readFileSync(join(ROOT, 'curriculum/curriculum.json'), 'utf8'));
    for (const [ci, c] of cur.courses.entries()) {
      const t = c.topics.find((x) => x.lessonSlug === slug || x.voxSlug === slug);
      if (t) return { courseNo: ci + 1, courseTitle: c.title, topicNo: t.n, topicCount: c.topics.length };
    }
  } catch {}
  return null;
})();
const COVER = process.env.EBOOK_COVER ?? e.coverStyle ?? 'course'; // owner's choice: course card cover
const CLOSING = process.env.EBOOK_CLOSING ?? e.closingStyle ?? 'ladder'; // owner's choice: get-certified career ladder
const HERO = (() => { const h = process.env.EBOOK_HERO ?? join(lessonDir(slug), 'cover.png'); return existsSync(h) ? pathToFileURL(h).href : null; })();
const N = CLOSING === 'thanks' ? 5 : 6; // legacy books get the closing page as page 6
// section labels; an ebook can override any of them with "labels" (e.g. a more formal register)
const LB = { s1: 'Shuruaat', why: 'Kyun zaroori hai?', terms: 'Kuch shabd, aasaan bhasha mein', s2: 'Kya karein', s2t: 'Teen kadam, har baar', say: 'Aise bolo', tip: 'Dhyaan rakho:',
  s3: 'Example', s3t: 'Ek hi customer, do tarike', bad: 'Pehli baar', good: 'Doosri baar', s4: 'Ready lines', s4t: 'Floor pe bolne ke liye 8 lines',
  s5: 'Practice', s5t: 'Ab khud karke dekho', role: 'Role-play (2 minute)', keep: 'Yaad rakhne layak', dont: 'Yeh mat bolo', care: 'Dhyaan rakho', check: 'Apni checklist', write: 'Likh kar socho', writeLines: 2, ...(e.labels ?? {}) };

const foot = (n) => `<footer><span>© Delhi School of Retail · delhischoolofretail.com</span><span>${esc(e.title)} · ${n}/${N}</span></footer>`;
const sec = (num, label, title) => `<div class="sec"><span class="num">${num}</span><span class="lbl">${esc(label)}</span></div><h2>${esc(title)}</h2>`;
const side = (label, n) => `<aside class="side"><img src="${file('public/brand/logo.png')}"><span class="vlabel">${esc(label)}</span><span class="pn">${n}</span></aside>`;

const cover = () => `
<section class="page cover">
  ${style === 'workbook' ? '<div class="band"></div>' : ''}
  ${style === 'editorial' ? '<div class="ring"></div><div class="dots"></div>' : ''}
  <div class="brand"><img src="${file('public/brand/logo.png')}"><div><b>Delhi School of Retail</b><span class="cat"><i></i>${esc(course)}</span></div></div>
  <div class="cover-main">
    <div class="kicker">Mini ebook · ${esc(e.readTime)} padhai</div>
    <h1>${esc(e.title)}</h1>
    <p class="sub">${esc(e.subtitle)}</p>
  </div>
  <div class="learn">
    <div class="learn-h">Is ebook mein aap seekhenge</div>
    ${e.learn.map((l, i) => `<div class="learn-i"><span>${i + 1}</span>${esc(l)}</div>`).join('')}
  </div>
  <div class="cover-foot"><span>Building India's retail professionals.</span><span>delhischoolofretail.com</span></div>
</section>`;

const p2 = () => `
<section class="page">${style === 'workbook' ? side('Shuruaat', 2) : ''}<div class="inner">
  ${sec('01', LB.s1, e.intro.heading)}
  <div class="story">${icon('chat', undefined, 26)}<p>${esc(e.intro.story)}</p></div>
  ${e.intro.paras.map((p) => `<p class="body">${esc(p)}</p>`).join('')}
  <blockquote>${esc(e.intro.quote)}</blockquote>
  <h3>${esc(LB.why)}</h3>
  <div class="why">${e.why.map((w) => `<div class="card"><div class="ic">${icon(w.icon)}</div><b>${esc(w.t)}</b><p>${esc(w.d)}</p></div>`).join('')}</div>
  <h3>${esc(LB.terms)}</h3>
  <div class="terms">${e.terms.map(([t, d]) => `<div><b>${esc(t)}</b><span>${esc(d)}</span></div>`).join('')}</div>
</div>${foot(2)}</section>`;

const p3 = () => `
<section class="page">${style === 'workbook' ? side('Teen kadam', 3) : ''}<div class="inner">
  ${sec('02', LB.s2, LB.s2t)}
  <div class="steps">${e.steps.map((s, i) => `
    <div class="step card">
      <div class="step-h"><span class="sn">${i + 1}</span><b>${esc(s.t)}</b></div>
      <p>${esc(s.what)}</p>
      <div class="say"><div class="say-h">${icon('chat', undefined, 16)} ${esc(LB.say)}</div>${s.say.map((l) => `<div class="q">${esc(l)}</div>`).join('')}</div>
      <div class="tip"><b>${esc(LB.tip)}</b> ${esc(s.tip)}</div>
    </div>`).join('')}</div>
</div>${foot(3)}</section>`;

const dlg = (rows) => rows.map(([who, t]) => `<div class="d"><b>${esc(who)}:</b> ${esc(t)}</div>`).join('');
const p4 = () => `
<section class="page">${style === 'workbook' ? side('Example', 4) : ''}<div class="inner">
  ${sec('03', LB.s3, LB.s3t)}
  <p class="body setting">${esc(e.example.setting)}</p>
  <div class="ex">
    <div class="card bad"><div class="ex-h">${icon('cross', undefined, 18)} ${esc(LB.bad)}</div>${dlg(e.example.bad)}<p class="note">${esc(e.example.badNote)}</p></div>
    <div class="card good"><div class="ex-h">${icon('check', undefined, 18)} ${esc(LB.good)}</div>${dlg(e.example.good)}<p class="note">${esc(e.example.goodNote)}</p></div>
  </div>
  ${sec('04', LB.s4, LB.s4t)}
  <ol class="lines">${e.lines.map((l) => `<li>"${esc(l)}"</li>`).join('')}</ol>
</div>${foot(4)}</section>`;

const p5 = () => `
<section class="page">${style === 'workbook' ? side('Practice', 5) : ''}<div class="inner">
  ${sec('05', LB.s5, LB.s5t)}
  <div class="card role"><div class="ex-h">${icon('user', undefined, 18)} ${esc(LB.role)}</div><p>${esc(e.practice.roleplay)}</p></div>
  <h3>${esc(LB.keep)}</h3>
  <div class="two">
    <div class="card dont"><div class="ex-h">${icon('cross', undefined, 18)} ${esc(LB.dont)}</div>${e.dont.map((d) => `<div class="li">${esc(d)}</div>`).join('')}</div>
    <div class="card care"><div class="ex-h">${icon('star', undefined, 18)} ${esc(LB.care)}</div>${e.careful.map((d) => `<div class="li">${esc(d)}</div>`).join('')}</div>
  </div>
  <h3>${esc(LB.check)}</h3>
  <div class="checks">${e.practice.check.map((c) => `<div class="ck"><span class="box"></span>${esc(c)}</div>`).join('')}</div>
  <h3>${esc(LB.write)}</h3>
  <p class="body">${esc(e.practice.write)}</p>
  ${LB.writeLines ? `<div class="write">${'<i></i>'.repeat(LB.writeLines)}</div>` : '<div style="height:14px"></div>'}
  <div class="rule"><b>${mark(e.rule, e.ruleHighlight)}</b><span>${esc(e.ruleSub)}</span></div>
  <div class="share">Apni team ke saath share karein · Video dekhein: delhischoolofretail.com</div>
</div>${foot(5)}</section>`;

const BASE = `
@font-face { font-family: 'Bricolage Grotesque'; src: url('${file('public/fonts/BricolageGrotesque.ttf')}'); font-weight: 200 800; }
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Bricolage Grotesque', sans-serif; color: #15171C; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; background: #F6F6F2; }
.inner { padding: 13mm 13mm 14mm; zoom: 1.2; width: calc(210mm / 1.2); }
footer { position: absolute; left: 16mm; right: 16mm; bottom: 8mm; display: flex; justify-content: space-between; font-size: 10.5px; color: #6A6C75; }
h1 { font-weight: 780; letter-spacing: -0.04em; line-height: 0.98; }
h2 { font-size: 30px; font-weight: 760; letter-spacing: -0.03em; line-height: 1.05; margin: 4px 0 14px; }
h3 { font-size: 16px; font-weight: 720; margin: 18px 0 9px; }
em { font-style: normal; background: #C5F82A; padding: 0 6px; border-radius: 6px; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.sec { display: flex; align-items: center; gap: 10px; font-size: 12px; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; color: #6A6C75; }
.num { background: #15171C; color: #C5F82A; border-radius: 6px; padding: 2px 7px; letter-spacing: 0; }
.body { font-size: 14px; line-height: 1.55; color: #33353D; margin-bottom: 9px; }
.card { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 14px; padding: 13px 15px; }
.story { display: flex; gap: 12px; align-items: flex-start; background: #fff; border-radius: 14px; padding: 14px 16px; margin-bottom: 12px; border: 1.5px solid #E4E4DE; }
.story p { font-size: 14.5px; line-height: 1.55; }
.story svg { flex: none; margin-top: 2px; }
blockquote { font-size: 21px; font-weight: 720; letter-spacing: -0.02em; line-height: 1.25; padding: 4px 0 4px 16px; border-left: 5px solid #C5F82A; margin: 14px 0 4px; }
.why { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
.why .card b { display: block; font-size: 13.5px; margin: 8px 0 5px; line-height: 1.25; }
.why .card p { font-size: 12.5px; line-height: 1.45; color: #464852; }
.ic { width: 36px; height: 36px; border-radius: 10px; background: #F6F6F2; display: grid; place-items: center; border: 1.5px solid #E4E4DE; }
.terms { display: grid; gap: 7px; }
.terms div { display: flex; gap: 10px; font-size: 13px; }
.terms b { min-width: 92px; }
.terms span { color: #464852; }
.steps { display: grid; gap: 12px; }
.step-h { display: flex; align-items: center; gap: 10px; margin-bottom: 6px; }
.step-h b { font-size: 18px; letter-spacing: -0.01em; }
.sn { width: 30px; height: 30px; border-radius: 9px; background: #15171C; color: #C5F82A; display: grid; place-items: center; font-weight: 760; font-size: 15px; }
.step p { font-size: 13.5px; line-height: 1.5; color: #33353D; }
.say { margin: 9px 0 8px; background: #F6F6F2; border-radius: 10px; padding: 8px 12px; }
.say-h { display: flex; align-items: center; gap: 6px; font-size: 11px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: #6A6C75; margin-bottom: 4px; }
.q { font-size: 13.5px; font-weight: 600; padding: 3px 0; }
.tip { font-size: 12.5px; color: #464852; line-height: 1.45; }
.setting { font-weight: 600; }
.ex { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 18px; }
.ex-h { display: flex; align-items: center; gap: 6px; font-weight: 720; font-size: 14px; margin-bottom: 8px; }
.d { font-size: 13px; line-height: 1.45; padding: 3px 0; }
.note { font-size: 12.5px; margin-top: 8px; padding-top: 8px; border-top: 1.5px dashed #D6D6CF; color: #464852; }
.bad .ex-h { color: #A4492F; }
.good { border-color: #15171C; }
.lines { counter-reset: l; list-style: none; display: grid; grid-template-columns: 1fr 1fr; gap: 7px 12px; margin-bottom: 14px; }
.lines li { counter-increment: l; font-size: 13px; font-weight: 600; line-height: 1.35; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 10px; padding: 8px 10px 8px 36px; position: relative; }
.lines li::before { content: counter(l); position: absolute; left: 9px; top: 7px; width: 19px; height: 19px; border-radius: 6px; background: #C5F82A; font-size: 11px; display: grid; place-items: center; font-weight: 760; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.li { font-size: 13px; padding: 3px 0 3px 14px; position: relative; }
.li::before { content: ''; position: absolute; left: 0; top: 10px; width: 6px; height: 6px; border-radius: 50%; background: #15171C; }
.role p { font-size: 13.5px; line-height: 1.5; }
.checks { display: grid; gap: 8px; }
.ck { display: flex; align-items: center; gap: 10px; font-size: 13.5px; }
.box { width: 18px; height: 18px; border: 2px solid #15171C; border-radius: 5px; flex: none; background: #fff; }
.write { display: grid; gap: 22px; margin: 18px 0 20px; }
.write i { display: block; height: 1.5px; background: #D6D6CF; }
.rule { background: #15171C; color: #fff; border-radius: 16px; padding: 16px 20px; display: flex; align-items: center; justify-content: space-between; gap: 16px; }
.rule b { font-size: 21px; letter-spacing: -0.02em; }
.rule em { color: #15171C; }
.rule span { font-size: 13px; color: #B9BBC2; max-width: 40%; text-align: right; }
.share { margin-top: 12px; font-size: 13px; font-weight: 650; text-align: center; }
/* cover */
.cover { padding: 16mm; display: flex; flex-direction: column; }
.brand { display: flex; align-items: center; gap: 12px; position: relative; }
.brand img { width: 48px; height: 48px; }
.brand b { font-size: 17px; font-weight: 720; display: block; }
.cat { display: inline-flex; align-items: center; gap: 6px; background: #C5F82A; color: #15171C; border-radius: 6px; padding: 2px 9px 2px 6px; font-size: 12px; font-weight: 650; margin-top: 3px; }
.cat i { width: 7px; height: 7px; border-radius: 50%; background: #F6F6F2; }
.cover-main { position: relative; margin-top: auto; }
.kicker { font-size: 13px; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 14px; }
.cover h1 { font-size: 64px; }
.sub { font-size: 18px; line-height: 1.45; margin-top: 16px; max-width: 150mm; }
.learn { position: relative; margin-top: 18mm; border-radius: 16px; padding: 16px 18px; }
.learn-h { font-size: 12px; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 10px; }
.learn-i { display: flex; gap: 12px; align-items: center; font-size: 15px; font-weight: 600; padding: 6px 0; }
.learn-i span { width: 24px; height: 24px; border-radius: 7px; display: grid; place-items: center; font-size: 13px; font-weight: 760; flex: none; }
.cover-foot { position: relative; margin-top: 12mm; display: flex; justify-content: space-between; font-size: 12px; font-weight: 600; }
`;

const THEME = {
  // A: magazine. Ink cover with the lime ring; light, airy inner pages.
  editorial: `
.cover { background: #15171C; color: #fff; }
.ring { position: absolute; right: -60mm; top: -60mm; width: 150mm; height: 150mm; border-radius: 50%; border: 14mm solid #C5F82A; }
.dots { position: absolute; inset: 0; background-image: radial-gradient(rgba(255,255,255,.07) 1.5px, transparent 1.5px); background-size: 7mm 7mm; }
.brand b { color: #fff; }
.kicker { color: #C5F82A; }
.sub { color: #C9CBD2; }
.learn { background: rgba(255,255,255,.06); border: 1.5px solid rgba(255,255,255,.12); }
.learn-h { color: #9A9CA3; }
.learn-i span { background: #C5F82A; color: #15171C; }
.cover-foot { color: #9A9CA3; }
.page:not(.cover) { background: #FBFBF8; }
h2 { font-size: 34px; }
.card { border-color: #ECECE6; box-shadow: 0 10px 24px -18px rgba(21,23,28,.35); }
`,
  // B: shelf price tag. Lime cover with a big hanging tag; every card is a tag.
  tag: `
.cover { background: #C5F82A; }
.cover::before { content: ''; position: absolute; left: 0; right: 0; top: 40mm; height: 4mm; background: #15171C; }
.cover-main { margin-top: 30mm; background: #fff; border-radius: 22px; padding: 18mm 14mm 14mm; box-shadow: 0 30px 50px -30px rgba(21,23,28,.5); }
.cover-main::before { content: ''; position: absolute; left: 14mm; top: 7mm; width: 7mm; height: 7mm; border-radius: 50%; background: #C5F82A; box-shadow: inset 0 0 0 2px rgba(21,23,28,.25); }
.cover-main::after { content: ''; position: absolute; left: 17.2mm; top: -17mm; width: 1px; height: 24mm; background: #15171C; }
.kicker { color: #6A6C75; }
.cover h1 { font-size: 56px; }
.sub { color: #464852; }
.learn { background: #15171C; color: #fff; margin-top: 10mm; }
.learn-h { color: #C5F82A; }
.learn-i span { background: #C5F82A; color: #15171C; }
.card { border-radius: 16px; padding-top: 22px; position: relative; border-color: #D6D6CF; }
.card::before { content: ''; position: absolute; left: 14px; top: 8px; width: 9px; height: 9px; border-radius: 50%; background: #F6F6F2; box-shadow: inset 0 0 0 1.5px rgba(21,23,28,.3); }
.card::after { content: ''; position: absolute; left: 0; right: 0; top: 0; height: 5px; background: #C5F82A; border-radius: 16px 16px 0 0; }
.bad::after, .dont::after { background: #15171C; }
.sec .num { background: #C5F82A; color: #15171C; }
.sec { color: #15171C; }
blockquote { background: #15171C; color: #fff; border: 0; border-radius: 14px; padding: 14px 18px; }
`,
  // C: workbook. Ink sidebar with the section name; practical and structured.
  workbook: `
.page:not(.cover) { background: #fff; }
.page:not(.cover) .inner { margin-left: calc(20mm / 1.2); padding-left: 10mm; width: calc(190mm / 1.2); }
.page:not(.cover) footer { left: 32mm; }
.side { position: absolute; left: 0; top: 0; bottom: 0; width: 20mm; background: #15171C; display: flex; flex-direction: column; align-items: center; padding: 8mm 0; }
.side img { width: 11mm; height: 11mm; }
.vlabel { margin-top: auto; margin-bottom: auto; writing-mode: vertical-rl; transform: rotate(180deg); color: #C5F82A; font-weight: 760; font-size: 22px; letter-spacing: 0.04em; text-transform: uppercase; }
.pn { color: #fff; font-weight: 760; font-size: 16px; }
.cover { background: #F6F6F2; }
.band { position: absolute; left: 0; right: 0; top: 0; height: 62%; background: #15171C; }
.band::after { content: ''; position: absolute; left: 0; right: 0; bottom: 0; height: 6mm; background: #C5F82A; }
.brand b { color: #fff; }
.cover-main { margin-top: 26mm; flex: 0 0 auto; }
.kicker { color: #C5F82A; }
.cover h1 { color: #fff; font-size: 60px; }
.sub { color: #C9CBD2; }
.learn { margin-top: auto; background: #fff; border: 2px solid #15171C; }
.learn-h { color: #6A6C75; }
.learn-i span { background: #15171C; color: #C5F82A; }
.cover-foot { color: #464852; }
.card { border: 2px solid #15171C; border-radius: 10px; }
.story, .lines li { border-color: #15171C; border-width: 2px; border-radius: 10px; }
.say { background: #F3F7E3; }
.sn { border-radius: 50%; }
`,
};


// ---------- "pages" format ----------
const SITE = 'https://delhischoolofretail.com';
const tone = (t) => (t === 'down' ? 'dn' : t === 'up' ? 'up' : '');
const BLOCK = {
  h: (b) => sec(b.num, b.label, b.title),
  p: (b) => `<p class="body">${esc(b.text)}</p>`,
  story: (b) => `<div class="story">${icon(b.icon ?? 'chat', undefined, 26)}<p>${esc(b.text)}</p></div>`,
  quote: (b) => `<blockquote>${esc(b.text)}</blockquote>`,
  h3: (b) => `<h3>${esc(b.text)}</h3>`,
  tip: (b) => `<div class="tipbox"><b>${icon(b.icon ?? 'star', undefined, 16)} ${esc(b.title ?? 'Dhyaan dein')}</b><p>${esc(b.text)}</p></div>`,
  cards: (b) => `<div class="why" style="grid-template-columns:repeat(${b.cols ?? b.items.length},1fr)">${b.items.map((w) => `<div class="card"><div class="ic">${icon(w.icon)}</div><b>${esc(w.t)}</b><p>${esc(w.d)}</p></div>`).join('')}</div>`,
  terms: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="terms">${b.items.map(([t, d]) => `<div><b>${esc(t)}</b><span>${esc(d)}</span></div>`).join('')}</div>`,
  // a sample report with numbered markers and a legend that explains them
  report: (b) => `<div class="rep"><div class="rep-h"><div><b>${esc(b.title)}</b><span>${esc(b.sub ?? '')}</span></div><i>${esc(b.badge ?? 'DSR')}</i></div>
    <table>${b.rows.map((r) => `<tr class="${r.hl ? 'hl' : ''}"><td>${r.mark ? `<span class="mk">${esc(r.mark)}</span>` : ''}${esc(r.label)}</td><td class="note">${esc(r.note ?? '')}</td><td class="val ${tone(r.status)}">${esc(r.value)}</td></tr>`).join('')}</table></div>
    ${b.legend ? `<div class="legend">${b.legend.map(([m, t]) => `<div><span class="mk">${esc(m)}</span>${esc(t)}</div>`).join('')}</div>` : ''}`,
  formula: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="formula">${b.nodes.map((n, i) => `<div class="fn ${n.hl ? 'hl' : ''}"><span>${esc(n.label)}</span><b>${esc(n.value)}</b></div>${n.op && i < b.nodes.length - 1 ? `<div class="fop">${esc(n.op)}</div>` : ''}`).join('')}</div>${b.caption ? `<p class="cap">${esc(b.caption)}</p>` : ''}`,
  flow: (b) => `<div class="flow">${b.steps.map((st, i) => `${i ? '<div class="farr">' + icon('arrow', undefined, 18) + '</div>' : ''}<div class="fstep"><div class="fs-h"><span class="sn">${i + 1}</span><b>${esc(st.t)}</b></div><p>${esc(st.d)}</p>${st.q ? `<ul>${st.q.map((q) => `<li>${esc(q)}</li>`).join('')}</ul>` : ''}</div>`).join('')}</div>`,
  pace: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="pace">${b.bars.map((x, i) => `<div class="pb"><div class="pb-h"><span>${esc(x.label)}</span><b>${esc(x.display ?? x.value + '%')}</b></div><div class="track"><div class="fill ${i ? 'lime' : ''}" style="width:${x.value}%"></div>${i && x.value < b.bars[0].value ? `<div class="gap" style="left:${x.value}%;width:${b.bars[0].value - x.value}%"></div>` : ''}${i ? `<div class="mark" style="left:${b.bars[0].value}%"></div>` : ''}</div></div>`).join('')}</div>${b.note ? `<p class="cap">${esc(b.note)}</p>` : ''}`,
  table: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<table class="tbl"><tr>${b.head.map((x) => `<th>${esc(x)}</th>`).join('')}</tr>${b.rows.map((r, i) => `<tr class="${(b.hl ?? []).includes(i) ? 'hl' : ''}">${r.map((c) => `<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</table>${b.verdict ? `<div class="verdict">${icon('search', undefined, 18)}<p><b>${esc(b.verdictTitle ?? 'Nateeja')}:</b> ${esc(b.verdict)}</p></div>` : ''}`,
  // practice report with blanks to fill in
  fill: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}${b.text ? `<p class="body">${esc(b.text)}</p>` : ''}<div class="fill-grid">${b.rows.map(([k, v]) => `<div class="fc"><span>${esc(k)}</span>${v ? `<b>${esc(v)}</b>` : '<i></i>'}</div>`).join('')}</div>`,
  quiz: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<ol class="quiz" type="${b.type ?? '1'}">${b.items.map((x) => `<li>${esc(x.q)}</li>`).join('')}</ol>`,
  // items: "text" (auto-numbered) or ["label", "text"]
  answers: (b) => `<div class="answers"><b>${esc(b.title ?? 'Uttar')}</b> ${b.items.map((a, i) => `<span>${Array.isArray(a) ? `<u>${esc(a[0])}</u> ${esc(a[1])}` : `${i + 1}. ${esc(a)}`}</span>`).join('')}</div>`,
  two: (b) => `<div class="two"><div class="card dont"><div class="ex-h">${icon('cross', undefined, 18)} ${esc(b.leftTitle ?? 'Inse bachein')}</div>${b.left.map((d) => `<div class="li">${esc(d)}</div>`).join('')}</div><div class="card care"><div class="ex-h">${icon('star', undefined, 18)} ${esc(b.rightTitle ?? 'Dhyaan dein')}</div>${b.right.map((d) => `<div class="li">${esc(d)}</div>`).join('')}</div></div>`,
  checks: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="checks ${b.cols === 2 ? 'c2' : ''}">${b.items.map((c) => `<div class="ck"><span class="box"></span>${esc(c)}</div>`).join('')}</div>`,
  rule: (b) => `<div class="rule"><b>${mark(b.text, b.hl)}</b><span>${esc(b.sub ?? '')}</span></div>`,
  gap: (b) => `<div style="height:${b.h ?? 10}px"></div>`,
  // main product → sensible add-ons, as a grid of cards
  pairs: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="pairs">${b.items.map((it) => `<div class="pr"><span class="pc">${esc(it.cat)}</span><b>${esc(it.main)}</b><i>→</i><div>${it.adds.map((a) => `<em>${esc(a)}</em>`).join('')}</div></div>`).join('')}</div>`,
  // the customer's path with the right-moment window highlighted
  journey: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="jr">${b.stages.map((st, i) => `<div class="js ${i >= b.from && i <= b.to ? 'on' : ''} ${b.early && i < b.from ? 'early' : ''}"><span>${i + 1}</span>${esc(st)}</div>`).join('')}</div><div class="jl"><span class="ok">${esc(b.label)}</span>${b.earlyLabel ? `<span class="no">${esc(b.earlyLabel)}</span>` : ''}</div>`,
  // big numbered steps with an example line each
  numbered: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="numd">${b.items.map((it, i) => `<div class="nd"><b class="ndn">${i + 1}</b><div><b>${esc(it.t)}</b><p>${esc(it.d)}</p>${it.ex ? `<q>${esc(it.ex)}</q>` : ''}</div></div>`).join('')}</div>`,
  // scenario cards with ruled lines to answer on
  scenario: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="scn">${b.items.map((it) => `<div class="sc"><p><b>${esc(it.who)}:</b> ${esc(it.text)}</p>${(it.asks ?? []).map((a) => `<div class="sl"><span>${esc(a)}</span><i></i></div>`).join('')}</div>`).join('')}</div>`,
  // Feature → Advantage → Benefit grid with arrows; last column lime
  fab: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="fabg"><div class="fh">${b.heads.map((h, i) => `<span class="${i === b.heads.length - 1 ? 'last' : ''}">${esc(h)}</span>`).join('<i></i>')}</div>${b.rows.map((r) => `<div class="fr">${r.map((c, i) => `<div class="fc2 ${i === r.length - 1 ? 'last' : ''}">${esc(c)}</div>`).join('<i>→</i>')}</div>`).join('')}</div>`,
  chips: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="chips">${b.items.map((c) => `<span>${esc(c)}</span>`).join('')}</div>`,
  // practice rows: first column given, the rest blank to fill in
  worksheet: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}${b.text ? `<p class="body">${esc(b.text)}</p>` : ''}<table class="tbl ws"><tr>${b.head.map((x) => `<th>${esc(x)}</th>`).join('')}</tr>${b.rows.map((r) => `<tr><td>${esc(r)}</td>${b.head.slice(1).map(() => '<td></td>').join('')}</tr>`).join('')}</table>`,
  // KPI tree as an inline SVG (root, level 1, level 2 under its parent)
  tree: (b) => {
    const W = 600, NH = 40, rowY = [6, 82, 158];
    const depth = (id) => { const n = b.nodes.find((x) => x.id === id); return n.parent ? depth(n.parent) + 1 : 0; };
    const pos = {};
    for (const l of [0, 1]) {
      const row = b.nodes.filter((n) => depth(n.id) === l);
      row.forEach((n, i) => (pos[n.id] = { x: (W * (2 * i + 1)) / (2 * row.length), y: rowY[l], w: 150 }));
    }
    for (const pid of [...new Set(b.nodes.filter((n) => depth(n.id) === 2).map((n) => n.parent))]) {
      const kids = b.nodes.filter((n) => n.parent === pid);
      const w = 112, gap = 10, span = kids.length * w + (kids.length - 1) * gap;
      const left = Math.max(0, Math.min(W - span, pos[pid].x - span / 2));
      kids.forEach((k, i) => (pos[k.id] = { x: left + w / 2 + i * (w + gap), y: rowY[2], w }));
    }
    const H = Math.max(...Object.values(pos).map((p) => p.y)) + NH + 6;
    const lines = b.nodes.filter((n) => n.parent).map((n) => { const a = pos[n.parent], c = pos[n.id], m = (a.y + NH + c.y) / 2; return `<path d="M${a.x} ${a.y + NH} C${a.x} ${m} ${c.x} ${m} ${c.x} ${c.y}" stroke="#D6D6CF" stroke-width="2" fill="none"/>`; }).join('');
    const boxes = b.nodes.map((n) => { const p = pos[n.id], d = depth(n.id), root = d === 0, hl = (b.hl ?? []).includes(n.id);
      return `<rect x="${p.x - p.w / 2}" y="${p.y}" width="${p.w}" height="${NH}" rx="10" fill="${root ? '#15171C' : hl ? '#C5F82A' : '#fff'}" stroke="${root || hl ? '#15171C' : '#D6D6CF'}" stroke-width="1.5"/><text x="${p.x}" y="${p.y + (n.sub ? 17 : 25)}" text-anchor="middle" font-size="${d === 2 ? 13 : 15}" font-weight="760" fill="${root ? '#C5F82A' : '#15171C'}">${esc(n.label)}</text>${n.sub ? `<text x="${p.x}" y="${p.y + 32}" text-anchor="middle" font-size="10" font-weight="600" fill="${root ? '#9A9CA3' : '#6A6C75'}">${esc(n.sub)}</text>` : ''}`; }).join('');
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<svg class="treeg" viewBox="0 0 ${W} ${H}" width="100%">${lines}${boxes}</svg>${b.caption ? `<p class="cap">${esc(b.caption)}</p>` : ''}`;
  },
  // good → better → best as rising steps; `fit` is the step that matches the need
  ladder: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="lad">${b.steps.map((st, i) => `<div class="ls ${i === b.fit ? 'fit' : ''} ${i === b.steps.length - 1 && i !== b.fit ? 'top' : ''}" style="height:${(b.base ?? 104) + i * (b.rise ?? 26)}px">${i === b.fit && b.fitLabel ? `<i class="lf">${icon('user', undefined, 12)} ${esc(b.fitLabel)}</i>` : ''}<span>${esc(st.tier)}</span><b>${esc(st.label)}</b>${st.sub ? `<p>${esc(st.sub)}</p>` : ''}<strong>${esc(st.price)}</strong></div>`).join('')}</div>${b.caption ? `<p class="cap">${esc(b.caption)}</p>` : ''}`,
  // a printable index card: reason chip, what the customer says, the reply; dashed cut line around it
  script: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="scut"><span class="scis">✂ ${esc(b.cut ?? 'Kaat kar counter ke paas rakhiye')}</span><div class="scard"><div class="sc-h"><i>Script card</i><b>${esc(b.head)}</b></div>${b.rows.map((r) => `<div class="sc-r"><span class="sc-tag">${esc(r.tag)}</span><div><em class="sc-cue">${esc(r.cue)}</em><p>${esc(r.reply)}</p></div></div>`).join('')}${b.foot ? `<div class="sc-f">${esc(b.foot)}</div>` : ''}</div></div>`,
  // big numbers side by side, each with a label and a sub-line; caption below
  stats: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="stats">${b.items.map((it) => `<div class="st ${it.hl ? 'hl' : ''}"><b>${esc(it.value)}</b><span>${esc(it.label)}</span><em>${esc(it.sub ?? '')}</em></div>`).join(b.vs ? '<i class="st-vs">vs</i>' : '')}</div>${b.caption ? `<p class="cap">${esc(b.caption)}</p>` : ''}`,
  // two products head to head: shared features band, difference rows, verdict side
  versus: (b) => { const col = (s) => `<div class="vs-h ${b.verdict?.side === s ? 'pick' : ''}">${b.verdict?.side === s ? `<i>${esc(b.verdict.text)}</i>` : ''}<b>${esc(b[s].name)}</b><span>${esc(b[s].sub ?? '')}</span></div>`;
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="vsg"><div class="vs-top">${col('left')}<div class="vs-x">VS</div>${col('right')}</div><div class="vs-same"><span>${esc(b.sameLabel ?? 'Dono mein')}</span>${b.same.map((x) => `<em>✓ ${esc(x)}</em>`).join('')}</div>${b.diffs.map((d) => `<div class="vs-r"><div class="${d.pick === 'left' ? 'on' : ''}">${esc(d.left)}</div><span>${esc(d.label)}</span><div class="${d.pick === 'right' ? 'on' : ''}">${esc(d.right)}</div></div>`).join('')}</div>${b.caption ? `<p class="cap">${esc(b.caption)}</p>` : ''}`; },
  // readiness meter: a half-dial with three zones and the needle, signal groups beside it
  gauge: (b) => { const r = 70, cx = 90, cy = 86; const pt = (t, rr) => [cx + rr * Math.cos(Math.PI * (1 - t)), cy - rr * Math.sin(Math.PI * (1 - t))];
    const arc = (a, z) => { const [x1, y1] = pt(a, r), [x2, y2] = pt(z, r); return `M${x1.toFixed(1)} ${y1.toFixed(1)} A ${r} ${r} 0 0 1 ${x2.toFixed(1)} ${y2.toFixed(1)}`; };
    const B = [0, 0.4, 0.72, 1], Z = ['#E4E4DE', '#DDE9B4', '#C5F82A']; const [tx, ty] = pt(b.value ?? 0.86, r - 22);
    const svg = `<svg viewBox="0 0 180 130" width="180" height="130">${[0, 1, 2].map((z) => `<path d="${arc(B[z] + 0.006, B[z + 1] - 0.006)}" stroke="${Z[z]}" stroke-width="22" fill="none"/>`).join('')}<line x1="${cx}" y1="${cy}" x2="${tx.toFixed(1)}" y2="${ty.toFixed(1)}" stroke="#15171C" stroke-width="5" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="9" fill="#15171C"/><circle cx="${cx}" cy="${cy}" r="3.5" fill="#C5F82A"/><rect x="${cx - 40}" y="${cy + 14}" width="80" height="22" rx="11" fill="#C5F82A" stroke="#15171C" stroke-width="1.5"/><text x="${cx}" y="${cy + 29}" text-anchor="middle" font-size="11" font-weight="760" font-family="Bricolage Grotesque">${esc(b.zones[2])}</text></svg>`;
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="gg">${svg}<div class="gg-g">${b.groups.map((g) => `<div><b>${esc(g.title)}</b>${g.items.map((x) => `<span>${esc(x)}</span>`).join('')}</div>`).join('')}</div></div>${b.caption ? `<p class="cap">${esc(b.caption)}</p>` : ''}`; },
  // a pressure-to-help scale with lines placed along it
  spectrum: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="spx"><div class="spx-bar"></div><span class="spx-l">${esc(b.ends[0])}</span><span class="spx-r">${esc(b.ends[1])}</span>${b.items.map((it, i) => { const left = Math.max(0, Math.min(62, it.pos * 100 - 19)); const bad = it.pos < 0.5;
    return `<i class="spx-pin" style="left:${it.pos * 100}%"></i><div class="spx-c ${i % 2 ? 'dn' : 'up'} ${bad ? 'bad' : 'ok'}" style="left:${left}%"><p>"${esc(it.quote)}"</p><em>${bad ? '✕' : '✓'} ${esc(it.tag)}</em></div>`; }).join('')}</div>`,
  // three numbered techniques, each with a dark example box
  trio: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="trio">${b.items.map((it, i) => `<div class="tr"><span class="tr-n">${i + 1}</span><b>${esc(it.t)}</b><p>${esc(it.d)}</p><q>${esc(it.ex)}</q></div>`).join('')}</div>`,
  // one sentence split into labelled parts (e.g. benefit + time + question)
  annotated: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="ann"><div class="ann-s">${b.parts.map((p, i) => `<span class="ap c${i % 3}"><b>${esc(p.text)}</b><i>${esc(p.label)}</i></span>`).join(' ')}</div>${b.caption ? `<p class="cap">${esc(b.caption)}</p>` : ''}</div>`,
  // a sign-up screen mock: fields, purpose line, optional choice, consent tick
  consent: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="csw"><div class="cs"><div class="cs-h"><i></i>${esc(b.head)}</div><div class="cs-b">${b.fields.map(([k, v]) => `<div class="cs-f"><span>${esc(k)}</span><div>${esc(v)}</div></div>`).join('')}<div class="cs-p">${icon('search', undefined, 14)} ${esc(b.purpose)}</div><div class="cs-c"><span>${esc(b.choice)}</span><em>${esc(b.choiceTag)}</em></div><div class="cs-k"><b>✓</b>${esc(b.consent)}</div></div></div>${b.notes ? `<div class="cs-n">${b.notes.map((n, i) => `<div><b>${i + 1}</b>${esc(n)}</div>`).join('')}</div>` : ''}</div>`,
  // statements judged right or wrong, each with a short reason
  verdicts: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="vd">${b.items.map((it) => `<div class="vdi ${it.ok ? 'ok' : 'no'}"><p>"${esc(it.text)}"</p><span>${it.ok ? '✓ Sahi' : '✕ Galat'}</span><em>${esc(it.why)}</em></div>`).join('')}</div>`,
  // a cycle of stations on a ring with arrows, plus a short note per station
  cycle: (b) => { const n = b.nodes.length, R = 62, cx = 90, cy = 84; const P = (i) => { const a = -Math.PI / 2 + (2 * Math.PI * i) / n; return [cx + R * Math.cos(a), cy + R * Math.sin(a)]; };
    const arcs = b.nodes.map((_, i) => { const a0 = -Math.PI / 2 + (2 * Math.PI * i) / n + 0.32, a1 = -Math.PI / 2 + (2 * Math.PI * (i + 1)) / n - 0.32; const [x0, y0] = [cx + R * Math.cos(a0), cy + R * Math.sin(a0)], [x1, y1] = [cx + R * Math.cos(a1), cy + R * Math.sin(a1)]; return `<path d="M${x0.toFixed(1)} ${y0.toFixed(1)} A ${R} ${R} 0 0 1 ${x1.toFixed(1)} ${y1.toFixed(1)}" stroke="#15171C" stroke-width="3" fill="none" marker-end="url(#ah)"/>`; }).join('');
    const dots = b.nodes.map((nd, i) => { const [x, y] = P(i); return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="13" fill="#15171C"/><text x="${x.toFixed(1)}" y="${(y + 4).toFixed(1)}" text-anchor="middle" font-size="11" font-weight="800" fill="#C5F82A" font-family="Bricolage Grotesque">${i + 1}</text>`; }).join('');
    const svg = `<svg viewBox="0 0 180 168" width="180" height="168"><defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#15171C"/></marker></defs>${arcs}${dots}<circle cx="${cx}" cy="${cy}" r="30" fill="#C5F82A" stroke="#15171C" stroke-width="2"/><text x="${cx}" y="${cy + 4}" text-anchor="middle" font-size="11" font-weight="800" font-family="Bricolage Grotesque">${esc(b.center ?? 'Repeat')}</text></svg>`;
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="cyc">${svg}<div class="cyc-l">${b.nodes.map((nd, i) => `<div><b><span>${i + 1}</span>${esc(nd.t)}</b><p>${esc(nd.d)}</p></div>`).join('')}</div></div>`; },
  // habits as a stacked wall (bottom first), with what knocks bricks out beside it
  bricks: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="brk"><div class="brk-w">${[...b.items].reverse().map((it, i) => `<div class="bk ${i % 2 ? 'alt' : ''}"><b>${esc(it.t)}</b><span>${esc(it.d)}</span></div>`).join('')}<div class="brk-g"></div></div><div class="brk-x"><b>${icon('bolt', '#B4492F', 16)} ${esc(b.breakTitle ?? 'Kya girata hai')}</b>${b.breaks.map((x) => `<span>${esc(x)}</span>`).join('')}</div></div>`,
  // a printable customer card with blank lines to fill
  custcard: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="cc2"><div class="cc2-h"><i></i><b>${esc(b.head ?? 'Customer card')}</b><em>${esc(b.badge ?? 'Sirf kaam ki baatein')}</em></div><div class="cc2-g">${b.fields.map((f) => `<div class="${f.wide ? 'w' : ''}"><span>${esc(f.k)}</span><i></i></div>`).join('')}</div>${b.consent ? `<div class="cc2-c">${b.consent.map((c) => `<span><u></u>${esc(c)}</span>`).join('')}</div>` : ''}</div>`,
  // a case-file dossier: stamped header, fact rows, and the incident in brief
  policymemo: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="pm"><div class="pm-sheet"><div class="pm-h">${esc(b.head)}</div>${b.lines.map((l, i) => { const m = (b.marks ?? []).find((x) => x.line === i); return `<div class="pm-l ${m ? 'on' : ''}"><i></i><span>${esc(l)}</span>${m ? `<span class="pm-n">← ${esc(m.note)}</span>` : ''}</div>`; }).join('')}</div>${b.tag ? `<div class="pm-tag">${esc(b.tag)}</div>` : ''}</div>`,
  doors: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="dr"><div class="dr-c no"><div class="dr-h"><span class="dr-i">▮</span>${esc(b.closedTitle ?? 'Band darwaaza')}</div>${b.closed.map((t) => `<p>${esc(t)}</p>`).join('')}</div><div class="dr-c ok"><div class="dr-h"><span class="dr-i">▯</span>${esc(b.openTitle ?? 'Khula darwaaza')}</div>${b.open.map((t) => `<p>${esc(t)}</p>`).join('')}</div></div>`,
  takes: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="tk">${b.takes.map((t) => `<div class="tk-c ${t.good ? 'ok' : 'no'}"><div class="tk-clap"></div><div class="tk-h"><b>Take ${t.n}</b><em>${esc(t.label)}</em></div><p class="tk-l">${esc(t.line)}</p><ul>${t.notes.map((n) => `<li>${esc(n)}</li>`).join('')}</ul></div>`).join('')}</div>`,
  picker: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="pk2">${b.rows.map((r) => `<div class="pk2-r"><span class="pk2-s">${esc(r.sit)}</span><span class="pk2-a">→</span><span class="pk2-c k-${r.kind}"><i>${r.kind === 'thanks' ? 'Shukriya' : 'Maafi + hal'}</i>${esc(r.say)}</span></div>`).join('')}</div>`,
  heat: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="heat">${b.rows.map((r, i) => `<div class="ht-r" style="--c:${['#D9534F', '#E0855A', '#E8B04A', '#9CC94A'][i] ?? '#9CC94A'}"><div class="ht-l"><b>${b.rows.length - i}</b><span>${esc(r.level)}</span></div><div class="ht-s"><span class="ht-k">Kya dikhta hai</span>${esc(r.sign)}</div><div class="ht-d"><span class="ht-k">Aap kya karein</span>${esc(r.act)}</div></div>`).join('')}</div>`,
  swapline: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="swl">${b.rows.map((r) => `<div class="sw-r"><div class="sw-b"><span>${esc(r.bad)}</span><i>✕</i></div><div class="sw-a">→</div><div class="sw-g">${esc(r.good)}${r.why ? `<small>${esc(r.why)}</small>` : ''}</div></div>`).join('')}</div>`,
  stance: (b) => {
    const fig = (x, y, rot, arms) => `<g transform="translate(${x} ${y}) rotate(${rot})"><ellipse rx="26" ry="12" fill="#4B5D7C"/><circle r="11" fill="#C68A63"/><path d="M-4 -10 L0 -17 L4 -10 Z" fill="#15171C"/>${arms === 'fold' ? '<path d="M-16 4 L16 4" stroke="#15171C" stroke-width="5" stroke-linecap="round"/>' : '<circle cx="-24" cy="-8" r="4" fill="#C68A63"/><circle cx="24" cy="-8" r="4" fill="#C68A63"/>'}</g>`;
    const cust = (x, y) => `<g transform="translate(${x} ${y}) rotate(180)"><ellipse rx="26" ry="12" fill="#6E8B7A"/><circle r="11" fill="#C68A63"/><path d="M-4 -10 L0 -17 L4 -10 Z" fill="#15171C"/></g>`;
    const bad = `<svg viewBox="0 0 220 150" width="100%">${cust(110, 40)}${fig(110, 82, 0, 'fold')}<text x="110" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="#8A3A26">bahut paas, seedhe saamne</text></svg>`;
    const good = `<svg viewBox="0 0 220 150" width="100%">${cust(80, 36)}${fig(140, 104, -35, 'open')}<path d="M95 52 L128 88" stroke="#15171C" stroke-width="2" stroke-dasharray="4 4"/><rect x="118" y="56" width="66" height="18" rx="9" fill="#C5F82A"/><text x="151" y="69" text-anchor="middle" font-size="10.5" font-weight="800" fill="#15171C">~1 haath</text><text x="110" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="#2F5A1E">thoda tirchha, haath khule</text></svg>`;
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="stc"><div class="stc-c no"><span>Galat</span>${bad}</div><div class="stc-c ok"><span>Sahi</span>${good}</div><p class="stc-n">${esc(b.note ?? '')}</p></div>`;
  },
  timelog: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="tlog">${b.rows.map((r) => `<div class="tl-r"><time>${esc(r.time)}</time><i></i><div><span class="tl-s">${esc(r.step)}</span><p>${esc(r.text)}</p></div></div>`).join('')}</div>`,
  steps4: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="s4">${b.items.map((it, i) => `<div class="s4c"><div class="s4h"><b>${i + 1}</b><span>${esc(it.t)}</span></div><p>${esc(it.d)}</p><q>${esc(it.say)}</q><div class="s4x">${esc(it.avoid)}</div></div>`).join('')}</div>`,
  pocketcard: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="pk"><span class="pk-cut">✂ ${esc(b.cut ?? 'Kaatiye, beech se modiye, jeb mein rakhiye')}</span><div class="pk-in"><div class="pk-f"><div class="pk-top"><i></i><b>${esc(b.head)}</b></div>${b.steps.map((st, i) => `<div class="pk-s"><b>${i + 1}</b><div><strong>${esc(st.t)}</strong><span>${esc(st.say)}</span></div></div>`).join('')}</div><div class="pk-fold"></div><div class="pk-b"><div class="pk-top"><i></i><b>${esc(b.backHead)}</b></div><ul>${b.checks.map((c) => `<li>${esc(c)}</li>`).join('')}</ul><div class="pk-n"><span>${esc(b.noteLabel ?? 'Supervisor')}</span><i></i></div><div class="pk-brand">Delhi School of Retail</div></div></div></div>`,
  casefile: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="cf"><div class="cf-h"><b>${esc(b.head ?? 'Case file')}</b><span>${esc(b.ref ?? '')}</span><i>${esc(b.stamp ?? 'Udaaharan')}</i></div><div class="cf-g">${b.facts.map(([k, v]) => `<div><span>${esc(k)}</span><b>${esc(v)}</b></div>`).join('')}</div><p>${esc(b.text)}</p></div>`,
  // excuses that push the mistake elsewhere, then the one line that owns it
  passmap: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="psm"><div class="psm-g">${b.items.map((it) => `<div class="psm-c"><div class="psm-h"><i>${esc(b.chip ?? 'Galti')}</i><span>→ ${esc(it.to)}</span></div><p>“${esc(it.text)}”</p></div>`).join('')}</div><div class="psm-own"><div class="psm-h"><i>${esc(b.chip ?? 'Galti')}</i><span>→ ${esc(b.ownTo ?? 'Hum')}</span></div><p>“${esc(b.own)}”</p></div></div>`,
  // a research ranking as a small podium (2 · 1 · 3)
  podium: (b) => { const by = (r) => b.places.find((x) => x.rank === r); return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="pod"><div class="pod-row">${[2, 1, 3].map((r) => `<div class="pod-c r${r}"><b class="pod-l">${esc(by(r).label)}</b>${by(r).sub ? `<span class="pod-s">${esc(by(r).sub)}</span>` : ''}<div class="pod-b"><span class="pod-n">${r}</span></div></div>`).join('')}</div>${b.caption ? `<p class="pod-cap">${esc(b.caption)}</p>` : ''}${b.source ? `<p class="pod-src">${esc(b.source)}</p>` : ''}</div>`; },
  // what the customer lost vs what the store gave back, with a verdict and an overdo row
  ledger: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="lg"><div class="lg-h"><b>${esc(b.head ?? 'Galti ka hisaab')}</b>${b.verdict ? `<i>${esc(b.verdict)}</i>` : ''}</div><div class="lg-g"><div><span class="lg-k no">${esc(b.left.head)}</span>${b.left.rows.map((r) => `<p class="no">− ${esc(r)}</p>`).join('')}</div><div><span class="lg-k ok">${esc(b.right.head)}</span>${b.right.rows.map((r) => `<p class="ok">+ ${esc(r)}</p>`).join('')}${b.extra ? `<p class="lg-ex">+ ${esc(b.extra.text)}</p><p class="lg-exn">↳ ${esc(b.extra.note)}</p>` : ''}</div></div>${b.source ? `<div class="lg-src">${esc(b.source)}</div>` : ''}</div>`,
  // a printable counter SOP card; the new step is highlighted
  sopcard: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="sopc"><span class="scis">✂ ${esc(b.cut ?? 'Kaat kar counter par lagaaiye')}</span><div class="sop-in"><div class="sop-h"><i></i><b>${esc(b.head)}</b></div>${b.steps.map((st, i) => `<div class="sop-r ${i === b.new ? 'new' : ''}"><b>${i + 1}</b><span>${esc(st)}</span>${i === b.new ? `<em>${esc(b.stamp ?? 'Naya')}</em>` : ''}</div>`).join('')}<div class="sop-f">Delhi School of Retail</div></div></div>`,
  // a short note for the team after a store mistake, with lines to fill
  fixnote: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="fxn"><div class="fxn-h"><b>${esc(b.head ?? 'Galti note')}</b><span>${esc(b.sub ?? '')}</span></div>${b.fields.map((f) => `<div class="fxn-f"><span>${esc(f)}</span><i></i>${b.tall ? '<i></i>' : ''}</div>`).join('')}${b.foot ? `<p class="fxn-ft">${esc(b.foot)}</p>` : ''}</div>`,
  // escalation signs as lit lamps: colour dot, sign, examples, what to do
  lamps: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="lmp">${b.items.map((it) => `<div class="lmp-c" style="--c:${({ red: '#E5484D', amber: '#F0A030', blue: '#4C8DF6', violet: '#9B6CF0' })[it.tone] ?? '#E5484D'}"><div class="lmp-h"><i></i><b>${esc(it.t)}</b></div><p>${esc(it.ex)}</p><span class="lmp-d">${esc(it.do)}</span></div>`).join('')}</div>`,
  // a when-to-escalate flowchart: questions down the left, "haan" to the manager, last "nahi" to handling it yourself
  escflow: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="efl">${b.checks.map((c, i) => `<div class="efl-r"><div class="efl-q"><span>${i + 1}</span>${esc(c.q)}</div><div class="efl-a">Haan →</div><div class="efl-y">${esc(c.yes ?? b.yes)}</div></div>${i < b.checks.length - 1 ? '<div class="efl-n">↓ Nahi</div>' : ''}`).join('')}<div class="efl-n">↓ Nahi</div><div class="efl-end">${esc(b.no)}</div>${b.foot ? `<div class="efl-f"><b>${esc(b.footTitle ?? 'Bulaane ka tareeka')}</b>${esc(b.foot)}</div>` : ''}</div>`,
  // the warm handover as three steps with a line to say each
  handoff: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="hof">${b.steps.map((st, i) => `<div class="hof-c"><b class="hof-n">${i + 1}</b><b class="hof-t">${esc(st.t)}</b><p>${esc(st.d)}</p><q>${esc(st.say)}</q></div>`).join('<span class="hof-ar">→</span>')}</div>`,
  // a printable handover slip
  handslip: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="hsl"><span class="scis">✂ ${esc(b.cut ?? 'Kaatiye, counter par rakhiye')}</span><div class="hsl-in"><div class="hsl-h"><b>Handover</b><span>Kisse: ________ &nbsp;→&nbsp; Kisko: ________ &nbsp; Samay: ______</span></div>${b.rows.map((r, i) => `<div class="hsl-r"><span>${i + 1} · ${esc(r)}</span><i></i></div>`).join('')}<div class="hsl-f">${esc(b.foot ?? 'Customer ke saamne bataaiye · saath rahiye')}</div></div></div>`,
  // what makes a wait feel long vs short, around a small hourglass
  hourglass: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="hg"><div class="hg-c l"><span class="hg-k">${esc(b.left ?? 'Lamba lagta hai')}</span>${b.pairs.map((p) => `<p>${esc(p[0])}</p>`).join('')}</div><svg class="hg-i" viewBox="0 0 60 100" width="60" height="100"><rect x="4" y="2" width="52" height="6" rx="2" fill="#8C6A4F"/><rect x="4" y="92" width="52" height="6" rx="2" fill="#8C6A4F"/><path d="M10 8 L50 8 Q50 34 32 50 Q50 66 50 92 L10 92 Q10 66 28 50 Q10 34 10 8 Z" fill="#F6F6F2" stroke="#15171C" stroke-width="2.5"/><path d="M16 22 L44 22 Q42 36 30 44 Q18 36 16 22 Z" fill="#E8C27A"/><path d="M14 92 L46 92 Q44 78 30 72 Q16 78 14 92 Z" fill="#E8C27A"/></svg><div class="hg-c r"><span class="hg-k">${esc(b.right ?? 'Chhota lagta hai')}</span>${b.pairs.map((p) => `<p>${esc(p[1])}</p>`).join('')}</div>${b.source ? `<div class="hg-s">${esc(b.source)}</div>` : ''}</div>`,
  // two small top-down lane maps: the wrong move and the right move when a till opens
  lanemap: (b) => { const map = (good) => { const dots = (lane, n, hl) => Array.from({ length: n }, (_, i) => `<circle cx="${150 - i * 20}" cy="${lane}" r="7" fill="${hl === i ? (good ? '#C5F82A' : '#D9534F') : '#B9BBC2'}" stroke="#15171C" stroke-width="1.2"/>`).join(''); const mover = good ? 0 : 5; const from = [150 - mover * 20, 30]; return `<svg viewBox="0 0 220 96" width="100%"><rect x="168" y="20" width="40" height="20" rx="4" fill="#2E3238"/><text x="188" y="34" text-anchor="middle" font-size="11" font-weight="800" fill="#C5F82A">2</text><rect x="168" y="58" width="40" height="20" rx="4" fill="#2E3238" stroke="#C5F82A" stroke-width="1.5"/><text x="188" y="72" text-anchor="middle" font-size="11" font-weight="800" fill="#C5F82A">3</text>${dots(30, 6, mover)}<path d="M${from[0]} ${from[1] + 8} Q${from[0] + 20} 66 158 68" stroke="${good ? '#7FB069' : '#D9534F'}" stroke-width="2" fill="none" stroke-dasharray="4 3" marker-end="url(#a${good ? 'g' : 'b'})"/><defs><marker id="a${good ? 'g' : 'b'}" markerWidth="6" markerHeight="6" refX="4" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6 Z" fill="${good ? '#7FB069' : '#D9534F'}"/></marker></defs></svg>`; };
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="lm"><div class="lm-c no"><span>✕ ${esc(b.wrong)}</span>${map(false)}<p>${esc(b.wrongWhy)}</p></div><div class="lm-c ok"><span>✓ ${esc(b.right)}</span>${map(true)}<p>${esc(b.rightWhy)}</p></div></div>`; },
  // a printable queue card for the till, with blanks for the store's own numbers
  queuecard: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="qc"><span class="scis">✂ ${esc(b.cut ?? 'Kaatiye, till ke paas lagaaiye')}</span><div class="qc-in"><div class="qc-h"><i></i><b>${esc(b.head)}</b></div>${b.rows.map((r) => `<div class="qc-r"><b>${esc(r.when)}</b><span>${esc(r.do)}</span></div>`).join('')}<div class="qc-f">${esc(b.foot ?? '')}</div></div></div>`,
  // a working week as two rows (without / with follow-up), one entry per day
  weekstrip: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="wk"><div class="wk-h"><span></span>${b.days.map((d) => `<b>${esc(d)}</b>`).join('')}</div>${b.rows.map((r) => `<div class="wk-r ${r.tone ?? ''}"><span>${esc(r.label)}</span>${b.days.map((_, i) => `<div>${r.cells[i] ? `<em>${esc(r.cells[i])}</em>` : ''}</div>`).join('')}</div>`).join('')}</div>`,
  // a trust scale: broken / kept / exceeded promises as pins on one line
  trustscale: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="ts"><div class="ts-bar"></div>${b.pins.map((p, i) => `<div class="ts-pin ${p.tone}" style="left:${((p.pos + 1) / 2) * 100}%;--h:${28 + (i % 2) * 30}px"><i></i><span>${esc(p.label)}</span></div>`).join('')}<div class="ts-e l">← ${esc(b.ends[0])}</div><div class="ts-e r">${esc(b.ends[1])} →</div>${b.note ? `<p class="ts-n">${esc(b.note)}</p>` : ''}${b.source ? `<p class="ts-s">${esc(b.source)}</p>` : ''}</div>`,
  // the delay call as a strip of parts, each with a line to say
  callflow: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="cfl"><div class="cfl-ph">☎</div>${b.parts.map((p, i) => `<div class="cfl-c"><b><span>${i + 1}</span>${esc(p.t)}</b><q>${esc(p.say)}</q></div>`).join('')}</div>`,
  // a printable promise log: one row per promise, with tick boxes
  promiselog: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="plg"><span class="scis">✂ ${esc(b.cut ?? 'Print karke counter par rakhiye')}</span><table><tr>${b.head.map((h) => `<th>${esc(h)}</th>`).join('')}</tr>${(b.example ? [b.example] : []).map((r) => `<tr class="plg-ex">${r.map((c) => `<td>${c === true ? '☑' : c === false ? '☐' : esc(c)}</td>`).join('')}</tr>`).join('')}${Array.from({ length: b.rows ?? 4 }, () => `<tr>${b.head.map((_, j) => `<td>${j >= b.head.length - (b.boxes ?? 2) ? '☐' : ''}</td>`).join('')}</tr>`).join('')}</table></div>`,
  // overhead counter map: four numbered zones with a legend beside it
  countermap: (b) => { const z = { drawer: [16, 16, 128, 152], pos: [152, 16, 104, 86], printer: [264, 16, 60, 86], payment: [152, 110, 172, 58] };
    const art = `<rect x="4" y="4" width="328" height="176" rx="12" fill="#ECE7DD" stroke="#CFC6B5" stroke-width="2"/><rect x="24" y="24" width="112" height="76" rx="6" fill="#3A3D45"/>${['#E9B949', '#A99BD3', '#7CC4D6', '#C9D46A', '#B07D56'].map((c, i) => `<rect x="${29 + i * 21}" y="29" width="17" height="40" rx="2" fill="${c}"/>`).join('')}${[0, 1, 2, 3].map((i) => `<circle cx="${38 + i * 27}" cy="85" r="9" fill="${i % 2 ? '#C9B27A' : '#C9CBD1'}"/>`).join('')}<rect x="30" y="110" width="100" height="50" rx="4" fill="#fff" stroke="#C9B79A" stroke-width="3"/>${[0, 1, 2].map((i) => `<rect x="38" y="${120 + i * 11}" width="${i === 2 ? 44 : 80}" height="3" rx="1.5" fill="#D6D6CF"/>`).join('')}<rect x="166" y="24" width="76" height="10" rx="3" fill="#15171C"/><rect x="160" y="48" width="88" height="40" rx="5" fill="#D6D6CF"/><rect x="274" y="30" width="42" height="58" rx="7" fill="#2F3238"/><rect x="284" y="22" width="22" height="12" fill="#fff" stroke="#D6D6CF"/><rect x="164" y="118" width="30" height="44" rx="6" fill="#3A3D45"/><rect x="206" y="118" width="44" height="44" rx="3" fill="#fff" stroke="#15171C" stroke-width="2"/>${Array.from({ length: 16 }, (_, k) => ((k * 7) % 5 < 3 ? `<rect x="${210 + (k % 4) * 9.5}" y="${122 + Math.floor(k / 4) * 9.5}" width="8" height="8" fill="#15171C"/>` : '')).join('')}<circle cx="290" cy="140" r="20" fill="#3A3D45"/>`;
    const rings = b.zones.map((it, i) => { const [x, y, w, h] = z[it.zone]; return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" fill="rgba(197,248,42,.14)" stroke="#15171C" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="${x + w - 6}" cy="${y + 6}" r="10" fill="#15171C" stroke="#C5F82A" stroke-width="1.6"/><text x="${x + w - 6}" y="${y + 10}" text-anchor="middle" font-size="11" font-weight="800" fill="#C5F82A">${i + 1}</text>`; }).join('');
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="cmap"><svg viewBox="0 0 336 184" width="100%">${art}${rings}<text x="168" y="178" text-anchor="middle" font-size="7" font-weight="700" letter-spacing="1.5" fill="#9A9CA3">CUSTOMER KI TARAF</text></svg><ol>${b.zones.map((it) => `<li><b>${esc(it.label)}</b><span>${esc(it.text)}</span></li>`).join('')}</ol></div>`; },
  // a printable float count sheet: denomination rows with a worked example column and blanks for today
  floatsheet: (b) => { const inr = (n) => `₹${Number(n).toLocaleString('en-IN')}`; const tot = b.rows.reduce((a, r) => a + r.d * r.n, 0);
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="fsh"><span class="scis">✂ ${esc(b.cut ?? 'Print karke har subah bhariye')}</span><div class="fsh-h"><b>Float sheet</b><span>Counter: ____ &nbsp; Date: ________ &nbsp; Samay: ______</span></div><table><tr><th>Note / sikka</th><th class="fs-ex">Udaaharan: ginti</th><th class="fs-ex">Rakam</th><th>Aaj: ginti</th><th>Rakam</th></tr>${b.rows.map((r) => `<tr><td><b>₹${r.d}</b></td><td class="fs-ex">× ${r.n}</td><td class="fs-ex">${inr(r.d * r.n)}</td><td></td><td></td></tr>`).join('')}<tr class="tot"><td>Total</td><td class="fs-ex"></td><td class="fs-ex">${inr(tot)}</td><td></td><td></td></tr><tr class="tot"><td>Sheet par float</td><td class="fs-ex"></td><td class="fs-ex">${inr(b.expected ?? tot)}</td><td></td><td></td></tr><tr class="tot"><td>Antar (kam / zyada)</td><td class="fs-ex"></td><td class="fs-ex">₹0</td><td></td><td></td></tr></table><div class="fsh-s"><div><i></i><span>Cashier sign</span></div><div><i></i><span>Manager sign</span></div></div>${b.note ? `<p class="fsh-n">${esc(b.note)}</p>` : ''}</div>`; },
  // a printable counter-opening checklist, grouped, with tick boxes
  opencheck: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="ock"><span class="scis">✂ ${esc(b.cut ?? 'Kaatiye, counter par chipkaaiye')}</span><div class="ock-h"><i></i><b>${esc(b.head)}</b><span>${esc(b.sub ?? '')}</span></div><div class="ock-g">${b.groups.map((g, i) => `<div class="ock-c"><div class="ock-t"><b>${i + 1}</b>${esc(g.t)}</div>${g.items.map((x) => `<p><span>☐</span>${esc(x)}</p>`).join('')}</div>`).join('')}</div><div class="ock-f"><span>Counter khula: ______ baje</span><span>Cashier: __________</span></div></div>`,
  // a mock POS screen: column callouts and a flagged double-scan row
  screenread: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="scr"><div class="scr-n">${b.notes.map((n) => `<span class="c-${n.col}"><b>${esc(n.label)}</b>${esc(n.text)}</span>`).join('')}</div><div class="scr-s"><div class="scr-h"><span>Item</span><span>Qty</span><span>Price</span></div>${b.rows.map((r) => `<div class="scr-r ${r.flag ? 'bad' : ''}"><span>${esc(r.name)}</span><span>${esc(r.qty)}</span><span>${esc(r.price)}</span>${r.flag ? `<em>${esc(r.flag)}</em>` : ''}</div>`).join('')}</div>${b.foot ? `<p class="scr-f">${esc(b.foot)}</p>` : ''}</div>`,
  // look-alike items that are different products: pair, difference, what to do
  lookalike: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="lka"><div class="lka-h"><span>Dikhne mein same</span><span>Farq</span><span>Kya karein</span></div>${b.items.map((it) => `<div class="lka-r"><div class="lka-p"><i style="background:${it.c1 ?? '#E7A3B4'}"></i><b>${esc(it.a)}</b><span>≠</span><i style="background:${it.c2 ?? '#F0C24B'}"></i><b>${esc(it.b)}</b></div><p>${esc(it.diff)}</p><p class="lka-d">${esc(it.do)}</p></div>`).join('')}</div>`,
  // barcode anatomy + what to do when it will not scan
  barcodeanat: (b) => { let x = 0; const code = String(b.code); const bars = []; const pat = `101${code}01010${code.split('').reverse().join('')}101`; for (let i = 0; i < pat.length; i++) { const d = Number(pat[i]) || 0; const w = 1 + (d % 3); if (i % 2 === 0) bars.push(`<rect x="${x}" y="0" width="${w}" height="60" fill="#15171C"/>`); x += w + 1 + ((d + i) % 2); }
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="bca"><div class="bca-l"><svg viewBox="0 0 ${x} 60" preserveAspectRatio="none" width="100%" height="70">${bars.join('')}</svg><div class="bca-d">${esc(code[0])} ${esc(code.slice(1, 7))} ${esc(code.slice(7))}</div><span class="bca-t">↑ ${esc(b.digitsLabel ?? 'Yeh number type kijiye')}</span></div><div class="bca-r">${b.steps.map((st, i) => `<div class="bca-s"><b>${i + 1}</b><span>${esc(st)}</span></div>${i < b.steps.length - 1 ? '<div class="bca-ar">↓</div>' : ''}`).join('')}<div class="bca-x"><b>Kabhi nahi</b>${b.never.map((n) => `<span>✕ ${esc(n)}</span>`).join('')}</div></div></div>`; },
  // a printable card for beside the scanner
  scancard: (b) => { const strip = Array.from({ length: 46 }, (_, i) => `<rect x="${i * 6}" y="0" width="${1 + ((i * 7) % 3)}" height="22" fill="#15171C"/>`).join('');
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="sck"><span class="scis">✂ ${esc(b.cut ?? 'Kaatiye, scanner ke paas lagaaiye')}</span><div class="sck-in"><svg viewBox="0 0 276 22" width="100%" height="22" preserveAspectRatio="none">${strip}</svg><div class="sck-h">${esc(b.head)}</div><div class="sck-g">${b.rules.map((r, i) => `<div><b>${String(i + 1).padStart(2, '0')}</b><strong>${esc(r.t)}</strong><span>${esc(r.d)}</span></div>`).join('')}</div><div class="sck-f"><span>${esc(b.foot ?? '')}</span><span>Delhi School of Retail</span></div></div></div>`; },
  // three payment modes side by side: steps and a "kabhi nahi" line each
  modecards: (b) => { const ic = { cash: '<rect x="4" y="12" width="40" height="24" rx="4"/><circle cx="24" cy="24" r="6"/>', card: '<rect x="4" y="10" width="40" height="28" rx="5"/><path d="M4 18 h40"/><rect x="10" y="25" width="10" height="7" rx="1.5"/>', upi: '<rect x="13" y="4" width="22" height="40" rx="5"/><rect x="18" y="13" width="5" height="5"/><rect x="25" y="13" width="5" height="5"/><rect x="18" y="20" width="5" height="5"/><path d="M21 37 h6"/>' };
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="mdc">${b.items.map((it) => `<div class="mdc-c"><div class="mdc-h"><svg viewBox="0 0 48 48" width="26" height="26" fill="none" stroke="#C5F82A" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">${ic[it.mode] ?? ''}</svg><b>${esc(it.t)}</b></div><ol>${it.steps.map((x) => `<li>${esc(x)}</li>`).join('')}</ol><div class="mdc-x"><b>Kabhi nahi</b>${esc(it.never)}</div></div>`).join('')}</div>`; },
  // a mini closing board: one payment keyed in the wrong mode shows up as a gap in two rows
  recontable: (b) => { const inr = (n) => `₹${Number(n).toLocaleString('en-IN')}`;
    const tbl = (title, rows, ok) => `<div class="rct-t ${ok ? 'ok' : 'no'}"><span class="rct-k">${esc(title)}</span><table><tr><th>Mode</th><th>POS</th><th>Asli</th><th>Farq</th></tr>${rows.map((r) => { const d = r[2] - r[1]; return `<tr><td>${esc(r[0])}</td><td>${inr(r[1])}</td><td>${inr(r[2])}</td><td class="${d === 0 ? 'z' : d < 0 ? 'm' : 'p'}">${d === 0 ? '✓ 0' : `${d > 0 ? '+' : '−'}${inr(Math.abs(d))}`}</td></tr>`; }).join('')}</table></div>`;
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="rct">${tbl(b.wrong.title, b.wrong.rows, false)}${tbl(b.right.title, b.right.rows, true)}</div>${b.note ? `<p class="rct-n">${esc(b.note)}</p>` : ''}`; },
  // what counts as proof: the customer's side vs the store's own device
  proofsides: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="pfs"><div class="pfs-c no"><div class="pfs-h"><span>✕</span><b>${esc(b.left.head)}</b></div>${b.left.items.map((x) => `<p>${esc(x)}</p>`).join('')}<span class="pfs-f">${esc(b.left.foot)}</span></div><div class="pfs-c ok"><div class="pfs-h"><span>✓</span><b>${esc(b.right.head)}</b></div>${b.right.items.map((x) => `<p>${esc(x)}</p>`).join('')}<span class="pfs-f">${esc(b.right.foot)}</span></div></div>`,
  // what to do for each UPI status on the store's device
  statusflow: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="stf">${b.items.map((it) => `<div class="stf-c ${it.tone}"><span class="stf-p">${esc(it.status)}</span>${it.steps.map((x, i) => `<div class="stf-s"><b>${i + 1}</b><span>${esc(x)}</span></div>`).join('')}${it.say ? `<q>${esc(it.say)}</q>` : ''}</div>`).join('')}</div>`,
  // a printable UPI check card for the till
  upicard: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="upc"><span class="scis">✂ ${esc(b.cut ?? 'Kaatiye, billing counter par rakhiye')}</span><div class="upc-in"><div class="upc-h"><i>UPI</i><b>${esc(b.head)}</b></div><div class="upc-g"><div><span class="upc-k">Store ke device par</span>${b.checks.map((c) => `<p><span>☐</span>${esc(c)}</p>`).join('')}</div><div class="upc-x"><span class="upc-k">Kabhi nahi</span>${b.never.map((c) => `<p>✕ ${esc(c)}</p>`).join('')}</div></div><div class="upc-f"><b>Pending?</b> ${esc(b.pending)}</div><div class="upc-b">Delhi School of Retail</div></div></div>`,
  // traffic-light decision rows
  twopaths: (b) => { const row = (r, k) => `<div class="tp-r ${k}"><span class="tp-l">${esc(r.head)}</span><div class="tp-c">${r.steps.map((x, i) => `${i ? '<i>→</i>' : ''}<span>${esc(x)}</span>`).join('')}<i>→</i><b>${esc(r.end)}</b></div></div>`;
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="tp">${row(b.wrong, 'no')}${row(b.right, 'ok')}</div>`; },
  stepstrip: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="ss5">${b.steps.map((st, i) => `<div class="ss5-c"><div class="ss5-h"><b>${i + 1}</b><span>${esc(st.word)}</span></div><p>${esc(st.do)}</p>${st.say ? `<q>${esc(st.say)}</q>` : ''}</div>`).join('')}</div>`,
  countladder: (b) => { const inr = (n) => `₹${Number(n).toLocaleString('en-IN')}`;
    const worked = b.rows.map((r) => `<div class="cl-r"><span class="cl-b">Bill ${inr(r.bill)}<span class="cl-m">Mile ${inr(r.paid)}</span></span><div class="cl-h"><span class="cl-n">${r.bill}</span>${r.hops.map(([d, to]) => `<span class="cl-a">+${esc(d)}</span><span class="cl-n">${to}</span>`).join('')}</div><span class="cl-t">Change ${inr(r.paid - r.bill)}</span></div>`).join('');
    const prac = (b.practice ?? []).map((r, i) => `<div class="cl-r cl-p"><span class="cl-b">${String.fromCharCode(65 + i)}. Bill ${inr(r.bill)}<span class="cl-m">Mile ${inr(r.paid)}</span></span><div class="cl-h"><span class="cl-n">${r.bill}</span>${Array.from({ length: r.slots ?? 3 }, () => '<span class="cl-a">+__</span><span class="cl-n cl-x">___</span>').join('')}</div><span class="cl-t">Change ₹____</span></div>`).join('');
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="cl">${worked}${prac ? `<div class="cl-k">${esc(b.practiceLabel ?? 'Ab aap giniye')}</div>${prac}` : ''}</div>`; },
  ifthen: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="itn"><div class="itn-hd"><span>Agar…</span><span>Kya karein</span><span>Kya kahein</span></div>${b.rows.map((r) => `<div class="itn-r"><b>${esc(r.if)}</b><p>${esc(r.do)}</p>${r.say ? `<q>${esc(r.say)}</q>` : '<span></span>'}</div>`).join('')}</div>`,
  tillcard: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="tcd"><span class="scis">✂ ${esc(b.cut ?? 'Kaatiye, cash drawer ke paas rakhiye')}</span><div class="tcd-in"><div class="tcd-h"><i>₹</i><b>${esc(b.head)}</b></div><div class="tcd-g"><div>${b.steps.map(([w, line], i) => `<p><span>${i + 1}</span><b>${esc(w)}</b>${esc(line)}</p>`).join('')}</div><div class="tcd-x"><span class="tcd-k">Kabhi nahi</span>${b.never.map((c) => `<p>✕ ${esc(c)}</p>`).join('')}</div></div>${b.foot ? `<div class="tcd-f">${esc(b.foot)}</div>` : ''}<div class="tcd-b">Delhi School of Retail</div></div></div>`,
  threechecks: (b) => { const ic = { feel: '<path d="M18 26 V10 a3 3 0 0 1 6 0 v13"/><path d="M24 22 v-3 a3 3 0 0 1 6 0 v5"/><path d="M30 23 a3 3 0 0 1 6 0 v7 c0 8 -5 13 -12 13 c-6 0 -9 -3 -12 -8 l-4 -7 a3 3 0 0 1 5 -3 l3 4"/>', light: '<circle cx="24" cy="20" r="10"/><path d="M20 34 h8 M21 39 h6 M10 8 l3 3 M38 8 l-3 3 M4 20 h4 M40 20 h4"/>', tilt: '<rect x="8" y="14" width="26" height="16" rx="3" transform="rotate(-18 21 22)"/><path d="M36 10 a14 14 0 0 1 4 18"/><path d="M40 28 l-5 -1 M40 28 l1 -5"/>' };
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="tc3">${b.items.map((it, i) => `<div class="tc3-c"><div class="tc3-h"><svg viewBox="0 0 48 48" width="30" height="30" fill="none" stroke="#15171C" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">${ic[it.kind]}</svg><b>${i + 1}. ${esc(it.title)}</b></div>${it.how ? `<span class="tc3-w">${esc(it.how)}</span>` : ''}${it.points.map((x) => `<p>${esc(x)}</p>`).join('')}</div>`).join('')}</div>`; },
  featureposter: (b) => { const z = { bleed: [6, 27, 'l'], see: [17, 79, 'l'], portrait: [41, 18, 't'], water: [72, 18, 't'], thread: [58, 50, 'r'], emblem: [87, 64, 'r'], idmark: [94, 30, 'r'], numeral: [89, 92, 'r'] };
    const card = `<svg viewBox="0 0 1000 640" class="fp-svg"><rect x="3" y="3" width="994" height="634" rx="30" fill="#FAF9F5" stroke="#15171C" stroke-width="5"/><text x="36" y="60" font-weight="800" font-size="30" fill="#15171C">₹${esc(b.denom)}</text><text x="36" y="92" font-weight="700" font-size="19" letter-spacing="3" fill="#6A6C75">DIAGRAM · ASLI NOTE NAHI</text>${[0, 1, 2, 3, 4].map((i) => `<line x1="34" y1="${214 + i * 46}" x2="74" y2="${194 + i * 46}" stroke="#15171C" stroke-width="6" stroke-linecap="round"/><line x1="966" y1="${294 + i * 40}" x2="986" y2="${280 + i * 40}" stroke="#15171C" stroke-width="6" stroke-linecap="round"/>`).join('')}<g transform="translate(140 470)"><path d="M0 45 Q45 0 90 45" fill="none" stroke="#464852" stroke-width="6"/><path d="M0 45 Q45 90 90 45" fill="none" stroke="#464852" stroke-width="6" stroke-dasharray="6 8"/></g><rect x="290" y="120" width="240" height="330" rx="120" fill="none" stroke="#464852" stroke-width="5" stroke-dasharray="14 10"/><text x="410" y="293" text-anchor="middle" font-weight="700" font-size="26" fill="#6A6C75">CHITRA</text>${Array.from({ length: 11 }, (_, i) => `<rect x="568" y="${18 + i * 56}" width="24" height="34" rx="5" fill="#2F8F4E"/>`).join('')}<rect x="640" y="120" width="170" height="210" rx="80" fill="#EFEDE6" stroke="#B9BBC2" stroke-width="3"/><text x="725" y="235" text-anchor="middle" font-weight="700" font-size="22" fill="#9A9CA3">WATERMARK</text><rect x="840" y="345" width="60" height="130" rx="10" fill="none" stroke="#464852" stroke-width="4" stroke-dasharray="8 6"/><circle cx="938" cy="208" r="30" fill="none" stroke="#15171C" stroke-width="5"/><text x="890" y="604" text-anchor="middle" font-weight="850" font-size="62" fill="#2F8F4E">₹${esc(b.denom)}</text></svg>`;
    const pins = b.items.map((it, i) => { const p = it.pin ?? z[it.zone]; return p ? `<span class="fp-pin" style="left:${p[0]}%;top:${p[1]}%">${i + 1}</span>` : ''; }).join('');
    const groups = ['feel', 'light', 'tilt'].map((k) => ({ k, items: b.items.map((it, i) => ({ ...it, n: i + 1 })).filter((it) => it.check === k) }));
    const gname = { feel: 'Chhuiye', light: 'Roshni mein', tilt: 'Jhukaaiye' };
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="fp"><span class="scis">✂ ${esc(b.cut ?? 'Print karke billing counter par lagaaiye')}</span><div class="fp-in"><div class="fp-h"><b>${esc(b.head)}</b><span>${esc(b.sub ?? '')}</span></div><div class="fp-card">${card}${pins}</div><div class="fp-l">${groups.map((g) => `<div><span class="fp-k">${gname[g.k]}</span>${g.items.map((it) => `<p><i>${it.n}</i>${esc(it.text)}</p>`).join('')}</div>`).join('')}</div>${b.foot ? `<div class="fp-f">${esc(b.foot)}</div>` : ''}<div class="fp-b">Delhi School of Retail · diagram sirf samajhne ke liye</div></div></div>`; },
  denomtable: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<table class="dnt"><tr><th></th>${b.cols.map((c) => `<th>${esc(c)}</th>`).join('')}</tr>${b.rows.map((r) => `<tr><td>${esc(r[0])}</td>${r.slice(1).map((c) => `<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</table>${b.note ? `<p class="dnt-n">${esc(b.note)}</p>` : ''}`,
  doubtflow: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="dbf">${b.steps.map((st, i) => `<div class="dbf-s ${st.tone ?? ''}"><b>${i + 1}</b><div><strong>${esc(st.do)}</strong>${st.say ? `<q>${esc(st.say)}</q>` : ''}${st.why ? `<span>${esc(st.why)}</span>` : ''}</div></div>`).join('')}</div>`,
  mythbust: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="mtb">${b.items.map((it) => `<div class="mtb-r"><span class="mtb-q">${esc(it.myth)}</span><span class="mtb-a">✓ ${esc(it.fact)}</span></div>`).join('')}</div>`,
  casebox: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="cbx">${b.items.map((it) => `<div class="cbx-r"><div class="cbx-n"><span>${esc(it.small)}</span><i>→</i><b>${esc(it.big)}</b></div><div class="cbx-t"><strong>${esc(it.what)}</strong><span>${esc(it.where)}</span></div></div>`).join('')}${b.note ? `<p class="cbx-x">${esc(b.note)}</p>` : ''}</div>`,
  rolechain: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="rch">${b.items.map((it, i) => `${i ? '<i class="rch-a">→</i>' : ''}<div class="rch-c ${i === b.items.length - 1 ? 'me' : ''}"><span>${esc(it.who)}</span><b>${esc(it.role)}</b>${it.points.map((x) => `<p>${esc(x)}</p>`).join('')}</div>`).join('')}</div>`,
  billanat: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="ban"><div class="ban-b"><div class="ban-h">${esc(b.head ?? 'POS · BILL')}</div>${b.lines.map((l) => `<div class="ban-r ${l.kind ?? ''}"><span>${l.n ? `<i>${l.n}</i>` : ''}${esc(l.text)}</span><b>${esc(l.amount)}</b></div>`).join('')}</div><div class="ban-l">${b.notes.map((x, i) => `<p><i>${i + 1}</i><span><b>${esc(x[0])}</b> ${esc(x[1])}</span></p>`).join('')}</div></div>`,
  coupontc: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="ctc"><div class="ctc-t"><b>${esc(b.coupon.value)}</b>${b.coupon.terms.map((t) => `<span>${esc(t)}</span>`).join('')}<em>${esc(b.coupon.code)}</em></div><table class="ctc-g"><tr><th>Reason</th><th>Matlab</th><th>Aap kya kahein</th></tr>${b.rows.map((r) => `<tr><td>${esc(r[0])}</td><td>${esc(r[1])}</td><td><q>${esc(r[2])}</q></td></tr>`).join('')}</table></div>${b.note ? `<p class="ctc-n">${esc(b.note)}</p>` : ''}`,
  offertypes: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="oft">${b.items.map((it) => `<div class="oft-c"><b>${esc(it.name)}</b><span class="oft-w"><i>Kahan lagta hai</i>${esc(it.where)}</span><span><i>Aap check karein</i>${esc(it.check)}</span></div>`).join('')}</div>`,
  redlines: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="rdl">${b.items.map((x) => `<div class="rdl-r">${icon('lock', '#E5484D', 15)}<span>${esc(x)}</span></div>`).join('')}</div>`,
  offercard: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="ofc"><span class="scis">✂ ${esc(b.cut ?? 'Kaatiye, POS ke paas rakhiye')}</span><div class="ofc-in"><div class="ofc-h"><i>%</i><b>${esc(b.head)}</b></div><div class="ofc-g"><div>${b.steps.map(([w, line], i) => `<p><span>${i + 1}</span><b>${esc(w)}</b>${esc(line)}</p>`).join('')}<div class="ofc-m"><b>${esc(b.mismatch[0])}</b> ${esc(b.mismatch[1])}</div></div><div class="ofc-x"><span class="ofc-k">${esc(b.morningTitle ?? 'Shift se pehle')}</span>${b.morning.map((c) => `<p><span class="ofc-box"></span>${esc(c)}</p>`).join('')}</div></div><div class="ofc-b">Delhi School of Retail</div></div></div>`,
  signals: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="sig">${b.items.map((it) => `<div class="sg ${it.color}"><div class="lamp">${['green', 'yellow', 'red'].map((c) => `<i class="${c === it.color ? 'on ' + c : ''}"></i>`).join('')}</div><div><b>${esc(it.title)}</b><p>${esc(it.text)}</p>${it.say ? `<q>${esc(it.say)}</q>` : ''}</div></div>`).join('')}</div>`,
  dialog: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="dialog">${b.lines.map(([who, t, side]) => `<div class="bub ${side === 'r' ? 'r' : ''}"><span>${esc(who)}</span><p>${esc(t)}</p></div>`).join('')}</div>`,
  receipt: (b) => { const tot = b.items.reduce((s, [, p]) => s + (parseFloat(String(p).replace(/[^\d.]/g, '')) || 0), 0);
    return `<div class="rcpt"><div class="rc-h"><b>${esc(b.title ?? 'TAX INVOICE')}</b>${b.sub ? `<span>${esc(b.sub)}</span>` : ''}</div>${b.items.map(([n, p]) => `<div class="rc-r"><span>${esc(n)}</span><b>${esc(p)}</b></div>`).join('')}<div class="rc-t"><span>Items: ${b.items.length}</span><b>₹${Math.round(tot).toLocaleString('en-IN')}</b></div></div>${b.caption ? `<p class="cap">${esc(b.caption)}</p>` : ''}`; },
  side: (b) => `<div class="side2" style="grid-template-columns:${b.cols ?? '1fr 1fr'}"><div>${[].concat(b.left).map((x) => BLOCK[x.t](x)).join('')}</div><div>${[].concat(b.right).map((x) => BLOCK[x.t](x)).join('')}</div></div>`,
  // waterfall: base, steps on the running total, total; zero baseline
  bars: (b) => { let run = 0; const g = b.bars.map((x) => { const from = x.kind === 'step' ? run : 0; const to = x.kind === 'step' ? run + x.value : x.value; run = x.kind === 'total' ? x.value : to; return { ...x, from, to }; });
    const max = Math.max(...g.map((x) => x.to)) * 1.05, H = 130;
    return `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<div class="wf" style="height:${H + 40}px">${g.map((x, i) => `<div class="wf-c" style="left:${(i * 100) / g.length}%;width:${100 / g.length}%"><div class="wf-v" style="bottom:${(x.to / max) * H + 30}px">${esc(x.display)}</div><div class="wf-b ${x.kind}" style="bottom:${(x.from / max) * H + 24}px;height:${Math.max(3, ((x.to - x.from) / max) * H)}px"></div><div class="wf-l">${esc(x.label)}</div></div>`).join('')}<div class="wf-axis"></div>${b.badge ? `<div class="wf-badge">${esc(b.badge)}</div>` : ''}</div>${b.caption ? `<p class="cap">${esc(b.caption)}</p>` : ''}`; },
  planner: (b) => `${b.title ? `<h3>${esc(b.title)}</h3>` : ''}<table class="tbl plan"><tr>${b.head.map((x) => `<th>${esc(x)}</th>`).join('')}</tr>${Array.from({ length: b.rows ?? 7 }, (_, i) => `<tr><td>${esc((b.rowLabel ?? 'Din') + ' ' + (i + 1))}</td>${b.head.slice(1).map(() => '<td></td>').join('')}</tr>`).join('')}</table>`,
};

async function blocksBook() {
  const total = e.pages.length + 2;
  const footB = (n) => `<footer><span>© Delhi School of Retail · delhischoolofretail.com</span><span>${esc(e.title)} · ${n}/${total}</span></footer>`;
  const cv = e.cover ?? 'ink';
  const mini = e.coverReport
    ? `<div class="cv-card"><div class="rep-h"><div><b>${esc(e.coverReport.title)}</b><span>${esc(e.coverReport.sub ?? '')}</span></div><i>DSR</i></div>${e.coverReport.rows.map(([k, v, t]) => `<div class="cv-row"><span>${esc(k)}</span><b class="${tone(t)}">${esc(v)}</b></div>`).join('')}</div>`
    : '';
  const coverB = `
<section class="page cover cv-${cv}">
  ${cv === 'ink' ? '<div class="ring"></div><div class="dots"></div>' : ''}
  <div class="brand"><img src="${file('public/brand/logo.png')}"><div><b>Delhi School of Retail</b><span class="cat"><i></i>${esc(course)}</span></div></div>
  ${mini}
  <div class="cover-main">
    <div class="kicker">Mini ebook · ${esc(e.readTime)} padhai</div>
    <h1>${esc(e.title)}</h1>
    <p class="sub">${esc(e.subtitle)}</p>
  </div>
  <div class="learn">
    <div class="learn-h">Is ebook mein aap seekhenge</div>
    ${e.learn.map((l, i) => `<div class="learn-i"><span>${i + 1}</span>${esc(l)}</div>`).join('')}
  </div>
  <div class="cover-foot"><span>Building India's retail professionals.</span><span>delhischoolofretail.com</span></div>
</section>`;
  const pagesB = e.pages.map((pg, i) => `
<section class="page"><div class="inner">${pg.blocks.map((b) => {
    const f = BLOCK[b.t];
    if (!f) throw new Error(`ebook.json: unknown block type "${b.t}"`);
    return f(b);
  }).join('')}</div>${footB(i + 2)}</section>`).join('');
  const qr = await QRCode.toString(SITE, { type: 'svg', margin: 0, color: { dark: '#15171C', light: '#FFFFFF' } });
  const thanks = `
<section class="page thanks">
  <div class="ring"></div><div class="dots"></div>
  <div class="brand"><img src="${file('public/brand/logo.png')}"><div><b>Delhi School of Retail</b><span class="cat"><i></i>${esc(course)}</span></div></div>
  <div class="th-main">
    <div class="kicker">Padhne ke liye</div>
    <h1>Dhanyavaad!</h1>
    <p class="th-lead">Aapne apne kaam ko behtar banane ke liye samay nikaala. Yahi ek retail professional ki pehchaan hai.</p>
    <div class="th-about">
      <b>Delhi School of Retail ke baare mein</b>
      <p>Delhi School of Retail India ke organised retail professionals ke liye bana hai. Hum floor ki asli situations ko chhote, practical lessons mein badalte hain, taaki sales associate se store manager tak, har koi apna kaam aur behtar kar sake.</p>
      <div class="th-tiles">
        <div>${icon('sparkle', '#C5F82A', 22)}<b>Micro-lessons</b><span>1 se 3 minute ke Hinglish videos</span></div>
        <div>${icon('check', '#C5F82A', 22)}<b>Mini ebooks</b><span>Har topic ka practical guide</span></div>
        <div>${icon('user', '#C5F82A', 22)}<b>Role-based courses</b><span>Floor se management tak</span></div>
      </div>
    </div>
  </div>
  <div class="th-cta">
    <div class="qr">${qr}</div>
    <div>
      <span>Aur lessons aur courses dekhein</span>
      <a href="${SITE}">delhischoolofretail.com</a>
    </div>
  </div>
  <div class="cover-foot"><span>Building India's retail professionals.</span><span>© Delhi School of Retail</span></div>
</section>`;
  const ctx = { e, esc, logo: file('public/brand/logo.png'), meta: META, hero: HERO, course, qr, site: SITE };
  return (COVER === 'classic' ? coverB : coverX(COVER, ctx)) + pagesB + (CLOSING === 'thanks' ? thanks : closingX(CLOSING, ctx));
}

const BLOCKS_CSS = `
.tipbox { background: #fff; border: 1.5px solid #ECECE6; border-left: 5px solid #C5F82A; border-radius: 12px; padding: 10px 14px; margin: 10px 0; }
.tipbox b { display: flex; align-items: center; gap: 6px; font-size: 13px; margin-bottom: 3px; }
.tipbox p { font-size: 12.5px; line-height: 1.45; color: #464852; }
.rep { background: #fff; border-radius: 14px; overflow: hidden; border: 1.5px solid #ECECE6; box-shadow: 0 10px 24px -18px rgba(21,23,28,.35); margin: 8px 0 10px; }
.rep-h { background: #15171C; color: #fff; padding: 9px 14px; display: flex; justify-content: space-between; align-items: center; }
.rep-h b { font-size: 15px; display: block; }
.rep-h span { font-size: 11px; color: #9A9CA3; }
.rep-h i { font-style: normal; background: #C5F82A; color: #15171C; font-weight: 760; font-size: 11px; border-radius: 6px; padding: 2px 8px; }
.rep table { width: 100%; border-collapse: collapse; }
.rep td { font-size: 13px; padding: 6px 14px; border-top: 1px solid #F0F0EA; }
.rep td:first-child { font-weight: 700; width: 34%; }
.rep td.note { color: #6A6C75; font-size: 11.5px; }
.rep td.val { text-align: right; font-weight: 760; font-size: 14px; font-variant-numeric: tabular-nums; }
.rep tr.hl td { background: rgba(197,248,42,.3); }
.dn { color: #B4492F; }
.mk { display: inline-grid; place-items: center; width: 17px; height: 17px; border-radius: 50%; background: #15171C; color: #C5F82A; font-size: 10px; font-weight: 760; margin-right: 7px; vertical-align: 1px; }
.legend { display: grid; grid-template-columns: 1fr 1fr; gap: 5px 14px; margin-bottom: 4px; }
.legend div { font-size: 12px; line-height: 1.35; color: #33353D; display: flex; align-items: flex-start; }
.legend .mk { flex: none; margin-top: 1px; }
.formula { display: flex; align-items: stretch; gap: 5px; margin: 4px 0 6px; }
.fn { flex: 1; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 12px; padding: 8px 6px; text-align: center; }
.fn span { display: block; font-size: 10.5px; color: #6A6C75; font-weight: 650; }
.fn b { font-size: 16px; letter-spacing: -0.02em; }
.fn.hl { background: #C5F82A; border-color: #15171C; }
.fop { align-self: center; font-size: 18px; font-weight: 700; color: #6A6C75; }
.cap { font-size: 12px; color: #6A6C75; line-height: 1.45; margin-top: 4px; }
.flow { display: flex; align-items: stretch; gap: 4px; margin: 6px 0 4px; }
.fstep { flex: 1; background: #fff; border: 1.5px solid #ECECE6; border-radius: 14px; padding: 11px 12px; box-shadow: 0 10px 24px -18px rgba(21,23,28,.35); }
.fstep:last-child { background: #C5F82A; border-color: #C5F82A; }
.fs-h { display: flex; align-items: center; gap: 8px; margin-bottom: 5px; }
.fs-h b { font-size: 16px; }
.fs-h .sn { width: 24px; height: 24px; font-size: 12px; border-radius: 7px; }
.fstep p { font-size: 12px; line-height: 1.4; color: #33353D; margin-bottom: 5px; }
.fstep ul { list-style: none; }
.fstep li { font-size: 11.5px; line-height: 1.35; padding: 2px 0 2px 12px; position: relative; font-weight: 600; }
.fstep li::before { content: ''; position: absolute; left: 0; top: 7px; width: 5px; height: 5px; border-radius: 50%; background: #15171C; }
.farr { align-self: center; flex: none; }
.pace { display: grid; gap: 8px; }
.pb-h { display: flex; justify-content: space-between; font-size: 12.5px; font-weight: 650; color: #464852; margin-bottom: 3px; }
.pb-h b { color: #15171C; font-size: 14px; }
.track { position: relative; height: 14px; border-radius: 7px; background: #EEEEE8; }
.fill { position: absolute; left: 0; top: 0; bottom: 0; border-radius: 7px; background: #15171C; }
.fill.lime { background: #C5F82A; }
.gap { position: absolute; top: 0; bottom: 0; background: repeating-linear-gradient(45deg, rgba(180,73,47,.7) 0 4px, rgba(180,73,47,.15) 4px 8px); }
.mark { position: absolute; top: -4px; bottom: -4px; border-left: 2px dashed #15171C; }
.tbl { width: 100%; border-collapse: separate; border-spacing: 0; background: #fff; border: 1.5px solid #ECECE6; border-radius: 12px; overflow: hidden; }
.tbl th { background: #F3F3EE; font-size: 11px; text-transform: uppercase; letter-spacing: .08em; color: #6A6C75; text-align: left; padding: 7px 12px; }
.tbl td { font-size: 13px; padding: 6px 12px; border-top: 1px solid #F0F0EA; }
.tbl td:first-child { font-weight: 700; }
.tbl tr.hl td { background: rgba(197,248,42,.35); font-weight: 700; }
.verdict { display: flex; gap: 10px; align-items: flex-start; background: #15171C; color: #fff; border-radius: 12px; padding: 10px 14px; margin-top: 8px; }
.verdict svg { flex: none; stroke: #C5F82A; margin-top: 2px; }
.verdict svg path { stroke: #C5F82A; }
.verdict p { font-size: 12.5px; line-height: 1.45; }
.fill-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin-bottom: 6px; }
.fc { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 10px; padding: 7px 10px; min-height: 48px; }
.fc span { display: block; font-size: 10.5px; color: #6A6C75; font-weight: 650; }
.fc b { font-size: 15px; }
.fc i { display: block; height: 18px; border-bottom: 1.5px dashed #9A9CA3; margin-top: 2px; }
.quiz { padding-left: 18px; display: grid; gap: 5px; }
.quiz li { font-size: 13px; line-height: 1.45; padding-left: 3px; }
.answers { font-size: 11px; color: #6A6C75; margin: 8px 0 4px; padding-top: 6px; border-top: 1.5px dashed #D6D6CF; line-height: 1.5; }
.answers b { color: #15171C; margin-right: 4px; }
.answers span { margin-right: 10px; }
.answers u { text-decoration: none; font-weight: 700; color: #15171C; }
.checks.c2 { grid-template-columns: 1fr 1fr; gap: 7px 14px; }
.checks + .rule { margin-top: 12px; }
.treeg { display: block; margin: 4px 0 2px; font-family: 'Bricolage Grotesque', sans-serif; }
.dialog { display: grid; gap: 6px; }
.bub { max-width: 86%; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 12px 12px 12px 4px; padding: 6px 10px; }
.bub.r { justify-self: end; background: #15171C; color: #fff; border-color: #15171C; border-radius: 12px 12px 4px 12px; }
.bub span { display: block; font-size: 10px; font-weight: 700; color: #6A6C75; text-transform: uppercase; letter-spacing: .08em; }
.bub.r span { color: #C5F82A; }
.bub p { font-size: 12.5px; line-height: 1.4; }
.rcpt { background: #fff; border-radius: 6px 6px 0 0; padding: 12px 14px 10px; box-shadow: 0 10px 24px -16px rgba(21,23,28,.4); position: relative; margin-bottom: 14px; }
.rcpt::after { content: ''; position: absolute; left: 0; right: 0; bottom: -8px; height: 8px; background: linear-gradient(-45deg, transparent 6px, #fff 0) 0 0 / 12px 8px repeat-x, linear-gradient(45deg, transparent 6px, #fff 0) 0 0 / 12px 8px repeat-x; }
.rc-h { text-align: center; border-bottom: 1.5px dashed #D6D6CF; padding-bottom: 6px; margin-bottom: 4px; }
.rc-h b { font-size: 12px; letter-spacing: .18em; display: block; }
.rc-h span { font-size: 10px; color: #6A6C75; }
.rc-r { display: flex; justify-content: space-between; font-size: 12.5px; padding: 3px 0; }
.rc-t { display: flex; justify-content: space-between; align-items: baseline; border-top: 1.5px dashed #D6D6CF; margin-top: 4px; padding-top: 6px; font-size: 11px; color: #464852; }
.rc-t b { font-size: 18px; color: #15171C; }
.side2 { display: grid; gap: 14px; align-items: start; }
.wf { position: relative; margin: 30px 0 4px; }
.wf-c { position: absolute; top: 0; bottom: 0; }
.wf-b { position: absolute; left: 22%; right: 22%; border-radius: 4px; }
.wf-b.base { background: #D6D6CF; }
.wf-b.step { background: #C5F82A; border: 1.5px solid #15171C; }
.wf-b.total { background: #15171C; }
.wf-v { position: absolute; left: 0; right: 0; text-align: center; font-size: 12.5px; font-weight: 760; }
.wf-l { position: absolute; left: 0; right: 0; bottom: 0; text-align: center; font-size: 10.5px; color: #464852; font-weight: 600; line-height: 1.2; }
.wf-axis { position: absolute; left: 0; right: 0; bottom: 23px; height: 1.5px; background: #15171C; }
.wf-badge { position: absolute; right: -4px; top: -34px; background: #C5F82A; border: 1.5px solid #15171C; border-radius: 999px; padding: 2px 10px; font-size: 13px; font-weight: 800; transform: rotate(-4deg); }
.plan td { height: 25px; }
.plan td:first-child { width: 14%; font-size: 12px; color: #464852; }
.fabg { display: grid; gap: 6px; margin: 4px 0 8px; }
.fh, .fr { display: grid; grid-template-columns: 1fr 16px 1fr 16px 1fr; align-items: stretch; }
.fh span { text-align: center; font-size: 10.5px; font-weight: 760; letter-spacing: .1em; text-transform: uppercase; color: #6A6C75; }
.fh span.last { color: #15171C; }
.fh i { display: block; }
.fr i { font-style: normal; align-self: center; text-align: center; font-weight: 700; color: #6A6C75; }
.fc2 { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 10px; padding: 6px 8px; font-size: 12px; line-height: 1.3; text-align: center; display: grid; place-items: center; }
.fc2.last { background: #C5F82A; border-color: #15171C; font-weight: 700; }
.chips { display: flex; flex-wrap: wrap; gap: 6px; }
.chips span { background: #15171C; color: #fff; border-radius: 999px; padding: 5px 12px; font-size: 12.5px; font-weight: 650; }
.ws td { height: 30px; }
.ws td:first-child { width: 30%; font-size: 12.5px; }
/* paper cover */
.cv-paper { background: #F6F6F2 !important; color: #15171C; }
.cv-paper::before { content: ''; position: absolute; left: 0; right: 0; top: 0; height: 9mm; background: #C5F82A; }
.cv-paper::after { content: ''; position: absolute; left: 16mm; right: 16mm; top: 58mm; height: 3px; background: #15171C; }
.cv-paper .brand b { color: #15171C; }
.cv-paper .brand { margin-top: 6mm; }
.cv-paper .kicker { color: #464852; }
.cv-paper h1 { font-size: 66px; }
.cv-paper .sub { color: #33353D; }
.cv-paper .learn { background: #15171C; color: #fff; }
.cv-paper .learn-h { color: #C5F82A; }
.cv-paper .learn-i span { background: #C5F82A; color: #15171C; }
.cv-paper .cover-foot { color: #464852; }
.numd { display: grid; gap: 8px; }
.nd { display: flex; gap: 12px; align-items: flex-start; background: #fff; border: 1.5px solid #ECECE6; border-radius: 14px; padding: 10px 14px; }
.ndn { font-size: 34px; line-height: 0.9; font-weight: 800; color: #15171C; background: #C5F82A; border-radius: 10px; min-width: 44px; text-align: center; padding: 4px 0 6px; }
.nd b { font-size: 15px; }
.nd p { font-size: 12.5px; line-height: 1.45; color: #33353D; margin-top: 2px; }
.nd q { display: block; font-size: 12.5px; font-weight: 650; margin-top: 4px; quotes: '"' '"'; }
.scn { display: grid; gap: 8px; }
.sc { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 12px; padding: 9px 12px; }
.sc p { font-size: 12.5px; line-height: 1.4; margin-bottom: 4px; }
.sl { display: flex; align-items: flex-end; gap: 8px; margin-top: 11px; }
.sl span { font-size: 11px; font-weight: 700; color: #6A6C75; white-space: nowrap; }
.sl i { flex: 1; border-bottom: 1.5px dashed #9A9CA3; height: 18px; }
.pairs { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; }
.pr { display: grid; grid-template-columns: auto auto 1fr; align-items: center; gap: 6px; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 12px; padding: 7px 10px; position: relative; padding-top: 16px; }
.pc { position: absolute; left: 10px; top: 3px; font-size: 9px; font-weight: 760; letter-spacing: .1em; text-transform: uppercase; color: #6A6C75; }
.pr b { font-size: 13px; }
.pr i { font-style: normal; color: #6A6C75; font-weight: 700; }
.pr em { font-style: normal; display: inline-block; background: #C5F82A; border-radius: 999px; padding: 2px 8px; font-size: 11.5px; font-weight: 650; margin: 2px 3px 2px 0; }
.jr { display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; margin-top: 4px; }
.js { position: relative; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 10px; padding: 7px 6px; text-align: center; font-size: 12px; font-weight: 650; }
.js span { display: block; font-size: 10px; color: #6A6C75; font-weight: 760; }
.js.on { background: #C5F82A; border-color: #15171C; }
.js.early { background: repeating-linear-gradient(45deg, rgba(180,73,47,.10) 0 6px, #fff 6px 12px); }
.jl { display: flex; gap: 8px; margin-top: 6px; font-size: 12px; }
.jl .ok { background: #15171C; color: #C5F82A; border-radius: 999px; padding: 3px 10px; font-weight: 700; }
.jl .no { border: 1.5px solid #B4492F; color: #B4492F; border-radius: 999px; padding: 2px 10px; font-weight: 700; }
.lad { display: flex; align-items: flex-end; gap: 8px; margin: 26px 0 4px; }
.ls { flex: 1; position: relative; background: #fff; border: 1.5px solid #D6D6CF; border-radius: 14px 14px 5px 5px; padding: 9px 11px; display: flex; flex-direction: column; }
.ls span { font-size: 9.5px; font-weight: 760; letter-spacing: .1em; text-transform: uppercase; color: #6A6C75; }
.ls b { font-size: 14px; line-height: 1.15; margin-top: 1px; }
.ls p { font-size: 11px; line-height: 1.3; color: #464852; margin-top: 2px; }
.ls strong { margin-top: auto; font-size: 17px; letter-spacing: -0.02em; font-variant-numeric: tabular-nums; }
.ls.fit { background: #C5F82A; border: 2.5px solid #15171C; }
.ls.top { background: #15171C; color: #fff; border-color: #15171C; }
.ls.top span, .ls.top p { color: #B9BBC2; }
.lf { position: absolute; left: 50%; top: -24px; transform: translateX(-50%); white-space: nowrap; font-style: normal; background: #15171C; color: #C5F82A; border-radius: 999px; padding: 2px 9px; font-size: 11px; font-weight: 720; display: flex; align-items: center; gap: 4px; }
.lf svg path, .lf svg circle { stroke: #C5F82A; }
.sig { display: grid; gap: 7px; }
.sg { display: flex; gap: 12px; align-items: flex-start; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 13px; padding: 9px 12px; }
.sg.green { border-left: 7px solid #3FAE5A; }
.sg.yellow { border-left: 7px solid #E6B422; }
.sg.red { border-left: 7px solid #B4492F; }
.lamp { flex: none; display: grid; gap: 3px; background: #15171C; border-radius: 9px; padding: 5px; }
.lamp i { display: block; width: 11px; height: 11px; border-radius: 50%; background: rgba(255,255,255,.14); }
.lamp i.on.green { background: #3FAE5A; box-shadow: 0 0 6px #3FAE5A; }
.lamp i.on.yellow { background: #E6B422; box-shadow: 0 0 6px #E6B422; }
.lamp i.on.red { background: #B4492F; box-shadow: 0 0 6px #B4492F; }
.sg b { font-size: 14px; }
.sg p { font-size: 12.5px; line-height: 1.4; color: #33353D; margin-top: 1px; }
.sg q { display: block; font-size: 12px; font-weight: 650; margin-top: 4px; quotes: '"' '"'; }
.scut { border: 1.5px dashed #9A9CA3; border-radius: 18px; padding: 14px 12px 12px; position: relative; margin-top: 6px; }
.scis { position: absolute; top: -9px; left: 18px; background: #F6F6F2; padding: 0 8px; font-size: 10.5px; font-weight: 700; color: #6A6C75; letter-spacing: .04em; }
.scard { background: #fff; border-radius: 10px; box-shadow: 0 12px 28px -18px rgba(21,23,28,.45); overflow: hidden; background-image: repeating-linear-gradient(#fff 0 39px, #DCE5F1 39px 40px); }
.sc-h { display: flex; align-items: center; gap: 10px; padding: 10px 14px; border-bottom: 2px solid #E3A9A0; background: #fff; }
.sc-h i { font-style: normal; background: #15171C; color: #C5F82A; border-radius: 6px; padding: 2px 8px; font-size: 10px; font-weight: 760; letter-spacing: .08em; text-transform: uppercase; }
.sc-h b { font-size: 15px; letter-spacing: -0.01em; }
.sc-r { display: grid; grid-template-columns: 37mm 1fr; gap: 10px; align-items: start; padding: 8px 14px; border-bottom: 1px solid #DCE5F1; background: #fff; }
.sc-tag { justify-self: start; background: #C5F82A; border: 1.5px solid #15171C; border-radius: 999px; padding: 2px 9px; font-size: 11px; font-weight: 760; white-space: nowrap; }
.sc-cue { display: block; background: none; padding: 0; font-size: 11px; color: #6A6C75; font-weight: 600; }
.sc-r p { font-size: 13px; line-height: 1.4; font-weight: 650; margin-top: 1px; }
.sc-f { padding: 7px 14px; font-size: 11.5px; color: #464852; background: #F6F6F2; }
.stats { display: flex; align-items: stretch; gap: 10px; margin: 4px 0 4px; }
.st { flex: 1; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 14px; padding: 12px 16px; }
.st b { display: block; font-size: 40px; line-height: 1; font-weight: 800; letter-spacing: -0.04em; }
.st span { display: block; font-size: 12.5px; font-weight: 650; color: #464852; margin-top: 4px; }
.st em { display: inline-block; margin-top: 8px; background: #EEEEE8; padding: 2px 9px; border-radius: 999px; font-size: 12.5px; font-weight: 720; }
.st.hl { background: #C5F82A; border-color: #15171C; }
.st.hl em { background: #15171C; color: #C5F82A; }
.st-vs { align-self: center; font-style: normal; font-weight: 800; color: #6A6C75; font-size: 14px; }
.vsg { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 16px; padding: 12px; }
.vs-top { display: grid; grid-template-columns: 1fr 44px 1fr; align-items: stretch; gap: 8px; }
.vs-h { position: relative; text-align: center; border: 1.5px solid #E4E4DE; border-radius: 12px; padding: 12px 8px 9px; }
.vs-h b { display: block; font-size: 16px; }
.vs-h span { font-size: 11.5px; color: #6A6C75; font-weight: 600; }
.vs-h.pick { border: 2px solid #15171C; background: rgba(197,248,42,.25); }
.vs-h i { position: absolute; top: -9px; left: 50%; transform: translateX(-50%); white-space: nowrap; font-style: normal; background: #15171C; color: #C5F82A; border-radius: 999px; padding: 1px 9px; font-size: 10.5px; font-weight: 760; }
.vs-x { align-self: center; justify-self: center; width: 36px; height: 36px; border-radius: 50%; background: #C5F82A; border: 1.5px solid #15171C; display: grid; place-items: center; font-weight: 800; font-size: 12px; }
.vs-same { display: flex; flex-wrap: wrap; align-items: center; gap: 5px; background: #F3F3EE; border-radius: 10px; padding: 7px 10px; margin: 8px 0 6px; }
.vs-same span { font-size: 10px; font-weight: 760; letter-spacing: .08em; text-transform: uppercase; color: #6A6C75; margin-right: 4px; }
.vs-same em { background: #fff; border: 1px solid #15171C; border-radius: 999px; padding: 1px 8px; font-size: 11.5px; font-weight: 650; }
.vs-r { display: grid; grid-template-columns: 1fr 120px 1fr; gap: 8px; align-items: center; padding: 3px 0; }
.vs-r div { text-align: center; border: 1.5px solid #E4E4DE; border-radius: 9px; padding: 5px; font-size: 13.5px; font-weight: 700; }
.vs-r div.on { background: #C5F82A; border-color: #15171C; }
.vs-r span { text-align: center; font-size: 11.5px; color: #464852; font-weight: 650; }
.gg { display: flex; gap: 16px; align-items: center; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 16px; padding: 10px 16px; }
.gg svg { flex: none; }
.gg-g { flex: 1; display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.gg-g b { display: block; font-size: 10.5px; letter-spacing: .1em; text-transform: uppercase; color: #6A6C75; margin-bottom: 4px; }
.gg-g span { display: block; font-size: 12.5px; line-height: 1.35; padding: 3px 0 3px 12px; position: relative; font-weight: 600; }
.gg-g span::before { content: ''; position: absolute; left: 0; top: 9px; width: 6px; height: 6px; border-radius: 50%; background: #C5F82A; border: 1px solid #15171C; }
.spx { position: relative; height: 196px; margin: 6px 0 4px; }
.spx-bar { position: absolute; left: 0; right: 0; top: 92px; height: 10px; border-radius: 5px; background: linear-gradient(90deg, #B4492F, #E6B422 50%, #C5F82A); }
.spx-l, .spx-r { position: absolute; top: 108px; font-size: 10px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; border-radius: 999px; padding: 1px 8px; }
.spx-l { left: 0; background: #B4492F; color: #fff; }
.spx-r { right: 0; background: #C5F82A; border: 1px solid #15171C; top: 72px; }
.spx-pin { position: absolute; top: 89px; width: 16px; height: 16px; margin-left: -8px; border-radius: 50%; background: #fff; border: 3px solid #15171C; box-sizing: border-box; }
.spx-c { position: absolute; width: 38%; background: #fff; border-radius: 10px; padding: 6px 9px; border: 1.5px solid #15171C; }
.spx-c.up { bottom: 116px; }
.spx-c.dn { top: 128px; }
.spx-c.bad { border-color: #B4492F; }
.spx-c p { font-size: 12px; font-weight: 700; line-height: 1.3; }
.spx-c em { display: inline-block; margin-top: 3px; font-size: 10.5px; font-weight: 760; border-radius: 999px; padding: 0 7px; background: #C5F82A; }
.spx-c.bad em { background: #fff; color: #B4492F; border: 1px solid #B4492F; }
.trio { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
.tr { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 14px; padding: 11px 12px; display: flex; flex-direction: column; }
.tr-n { width: 24px; height: 24px; border-radius: 7px; background: #C5F82A; border: 1.5px solid #15171C; display: grid; place-items: center; font-size: 12px; font-weight: 800; }
.tr b { font-size: 15px; margin-top: 7px; }
.tr p { font-size: 12px; line-height: 1.4; color: #464852; margin: 3px 0 8px; }
.tr q { margin-top: auto; display: block; background: #15171C; color: #fff; border-radius: 10px; padding: 8px 10px; font-size: 12.5px; font-weight: 650; line-height: 1.35; quotes: '"' '"'; }
.ann { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 16px; padding: 14px 16px 10px; }
.ann-s { display: flex; flex-wrap: wrap; gap: 8px 8px; font-size: 16px; }
.ap { display: flex; flex-direction: column; align-items: flex-start; line-height: 1.3; }
.ap b { font-weight: 720; padding: 4px 8px; border-radius: 8px; }
.ap i { font-style: normal; font-size: 10px; font-weight: 760; letter-spacing: .08em; text-transform: uppercase; color: #6A6C75; margin: 4px 0 0 4px; }
.ap.c0 b { background: #C5F82A; }
.ap.c1 b { background: #E4ECF6; }
.ap.c2 b { background: #15171C; color: #fff; }
.csw { display: flex; gap: 14px; align-items: center; }
.cs { background: #fff; border: 2px solid #15171C; border-radius: 16px; overflow: hidden; width: 58%; flex: none; }
.cs-h { background: #15171C; color: #fff; font-size: 13px; font-weight: 720; padding: 7px 12px; display: flex; align-items: center; gap: 7px; }
.cs-h i { width: 8px; height: 8px; border-radius: 50%; background: #C5F82A; }
.cs-b { padding: 9px 12px 11px; display: grid; gap: 6px; }
.cs-f span { font-size: 10px; color: #6A6C75; font-weight: 700; }
.cs-f div { border: 1.5px solid #15171C; border-radius: 8px; padding: 4px 8px; font-size: 12.5px; font-weight: 700; }
.cs-p { display: flex; align-items: center; gap: 6px; background: rgba(197,248,42,.35); border: 1px solid #15171C; border-radius: 8px; padding: 4px 8px; font-size: 11.5px; font-weight: 650; }
.cs-c { display: flex; justify-content: space-between; align-items: center; border: 1px solid #D6D6CF; border-radius: 8px; padding: 4px 8px; font-size: 11.5px; font-weight: 650; }
.cs-c em { background: #15171C; color: #C5F82A; border-radius: 999px; padding: 1px 8px; font-size: 10px; font-weight: 760; }
.cs-k { display: flex; align-items: center; gap: 7px; font-size: 12px; font-weight: 700; }
.cs-k b { width: 18px; height: 18px; border-radius: 5px; background: #C5F82A; border: 1.5px solid #15171C; display: grid; place-items: center; font-size: 11px; }
.cs-n { display: grid; gap: 10px; flex: 1; }
.cs-n div { display: flex; gap: 8px; font-size: 12.5px; line-height: 1.4; }
.cs-n b { flex: none; width: 20px; height: 20px; border-radius: 6px; background: #15171C; color: #C5F82A; display: grid; place-items: center; font-size: 11px; }
.vd { display: grid; gap: 6px; }
.vdi { display: grid; grid-template-columns: 1fr auto; gap: 2px 10px; background: #fff; border: 1.5px solid #E4E4DE; border-left: 6px solid #B4492F; border-radius: 12px; padding: 7px 12px; }
.vdi.ok { border-left-color: #C5F82A; }
.vdi p { font-size: 13px; font-weight: 700; line-height: 1.35; }
.vdi span { grid-row: span 2; align-self: center; font-size: 11.5px; font-weight: 800; border-radius: 999px; padding: 2px 10px; color: #B4492F; border: 1.5px solid #B4492F; white-space: nowrap; }
.vdi.ok span { color: #15171C; background: #C5F82A; border-color: #15171C; }
.vdi em { font-style: normal; background: none; padding: 0; font-size: 11.5px; color: #464852; }
.cyc { display: flex; gap: 14px; align-items: center; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 16px; padding: 10px 14px; }
.cyc svg { flex: none; }
.cyc-l { flex: 1; display: grid; grid-template-columns: 1fr 1fr; gap: 8px 14px; }
.cyc-l b { display: flex; align-items: center; gap: 6px; font-size: 13.5px; }
.cyc-l b span { width: 18px; height: 18px; border-radius: 50%; background: #15171C; color: #C5F82A; font-size: 10px; display: grid; place-items: center; }
.cyc-l p { font-size: 11.5px; line-height: 1.4; color: #464852; margin-top: 2px; }
.brk { display: grid; grid-template-columns: 1.5fr 1fr; gap: 14px; align-items: end; }
.brk-w { display: flex; flex-direction: column; gap: 4px; }
.bk { background: #C5F82A; border: 1.5px solid #15171C; border-radius: 9px; padding: 6px 12px; display: flex; justify-content: space-between; gap: 10px; align-items: baseline; }
.bk.alt { background: #fff; margin: 0 14px; }
.bk b { font-size: 13px; white-space: nowrap; }
.bk span { font-size: 11px; color: #33353D; text-align: right; }
.brk-g { height: 5px; border-radius: 3px; background: #15171C; margin-top: 2px; }
.brk-x { background: rgba(180,73,47,.06); border: 1.5px dashed #B4492F; border-radius: 12px; padding: 10px 12px; display: grid; gap: 5px; }
.brk-x b { display: flex; align-items: center; gap: 6px; color: #B4492F; font-size: 13px; }
.brk-x span { font-size: 12px; line-height: 1.35; padding-left: 10px; position: relative; }
.brk-x span::before { content: '×'; position: absolute; left: 0; color: #B4492F; font-weight: 800; }
.cc2 { background: #FFFDF7; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 12px 14px; }
.cc2-h { display: flex; align-items: center; gap: 8px; padding-bottom: 8px; border-bottom: 2px solid #15171C; margin-bottom: 8px; }
.cc2-h i { width: 26px; height: 26px; border-radius: 50%; background: #C5F82A; border: 1.5px solid #15171C; }
.cc2-h b { font-size: 15px; flex: 1; }
.cc2-h em { background: #15171C; color: #C5F82A; padding: 1px 9px; border-radius: 999px; font-size: 10.5px; font-weight: 760; }
.cc2-g { display: grid; grid-template-columns: 1fr 1fr; gap: 9px 16px; }
.cc2-g div.w { grid-column: span 2; }
.cc2-g span { display: block; font-size: 10.5px; font-weight: 760; letter-spacing: .06em; text-transform: uppercase; color: #6A6C75; }
.cc2-g i { display: block; height: 18px; border-bottom: 1.5px dashed #9A9CA3; }
.cc2-c { display: flex; flex-wrap: wrap; gap: 6px 16px; margin-top: 10px; padding-top: 8px; border-top: 1.5px dashed #D6D6CF; font-size: 12px; font-weight: 650; }
.cc2-c span { display: flex; align-items: center; gap: 6px; }
.cc2-c u { width: 14px; height: 14px; border: 1.5px solid #15171C; border-radius: 4px; display: inline-block; }
.pm { position: relative; background: #E6DED2; border-radius: 14px; padding: 18px 18px 14px; margin-bottom: 10px; }
.pm-sheet { background: #fff; border-radius: 4px; padding: 12px 16px 10px; transform: rotate(-0.8deg); box-shadow: 0 14px 26px -18px rgba(0,0,0,.5); }
.pm-h { background: #15171C; color: #C5F82A; font-size: 13px; font-weight: 800; letter-spacing: .08em; padding: 6px 10px; border-radius: 4px; margin-bottom: 6px; }
.pm-l { display: flex; align-items: baseline; gap: 8px; padding: 5px 0; font-size: 13px; font-weight: 650; flex-wrap: wrap; }
.pm-l i { width: 7px; height: 7px; border-radius: 50%; background: #15171C; flex: none; transform: translateY(-1px); }
.pm-l.on span:not(.pm-n) { background: linear-gradient(transparent 20%, rgba(197,248,42,.7) 20%, rgba(197,248,42,.7) 92%, transparent 92%); padding: 0 3px; }
.pm-n { font-style: italic; font-weight: 700; color: #B4492F; font-size: 12px; }
.tbl.ws td { height: 58px; vertical-align: top; }
.pm-tag { position: absolute; right: 14px; top: 8px; font-size: 9.5px; font-weight: 800; letter-spacing: .1em; text-transform: uppercase; background: rgba(21,23,28,.7); color: #fff; padding: 2px 8px; border-radius: 4px; }
.dr { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 10px; }
.dr-c { border-radius: 12px; padding: 10px 12px; border: 1.5px solid #E4E4DE; background: #fff; }
.dr-c.no { border-top: 5px solid #D9534F; }
.dr-c.ok { border-top: 5px solid #C5F82A; }
.dr-h { display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 800; margin-bottom: 6px; }
.dr-i { font-size: 16px; line-height: 1; }
.dr-c.no .dr-i { color: #D9534F; }
.dr-c.ok .dr-i { color: #7FB069; }
.dr-c p { margin: 0; padding: 5px 0; border-top: 1px dashed #E4E4DE; font-size: 12px; font-weight: 650; line-height: 1.4; }
.tk { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 10px; }
.tk-c { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 12px; overflow: hidden; display: flex; flex-direction: column; }
.tk-clap { height: 12px; background: repeating-linear-gradient(115deg, #15171C 0 12px, #F4F4F0 12px 24px); }
.tk-h { display: flex; align-items: center; gap: 8px; padding: 8px 12px 0; }
.tk-h b { font-size: 15px; }
.tk-h em { font-style: normal; font-size: 10.5px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; padding: 2px 9px; border-radius: 999px; }
.tk-c.no .tk-h em { background: #D9534F; color: #fff; }
.tk-c.ok .tk-h em { background: #C5F82A; color: #15171C; }
.tk-l { margin: 8px 12px 6px; font-size: 13px; font-weight: 700; line-height: 1.4; padding: 8px 10px; border-radius: 8px; background: #F6F6F2; }
.tk-c.no .tk-l { border-left: 4px solid #D9534F; }
.tk-c.ok .tk-l { border-left: 4px solid #C5F82A; }
.tk-c ul { margin: 0 12px 10px; padding-left: 16px; font-size: 11.5px; line-height: 1.5; color: #33353D; }
.pk2 { display: flex; flex-direction: column; gap: 6px; margin-bottom: 10px; }
.pk2-r { display: grid; grid-template-columns: 1fr 18px 1.15fr; align-items: center; gap: 6px; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 10px; padding: 7px 10px; }
.pk2-s { font-size: 12px; line-height: 1.4; color: #33353D; }
.pk2-a { font-weight: 800; color: #8E9098; text-align: center; }
.pk2-c { font-size: 12px; font-weight: 700; line-height: 1.35; }
.pk2-c i { display: inline-block; font-style: normal; font-size: 9.5px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; padding: 1px 8px; border-radius: 999px; margin-right: 6px; vertical-align: 1px; }
.pk2-c.k-thanks i { background: #C5F82A; color: #15171C; }
.pk2-c.k-sorry i { background: #15171C; color: #C5F82A; }
.heat { display: flex; flex-direction: column; gap: 6px; margin: 2px 0 10px; }
.ht-r { display: grid; grid-template-columns: 112px 1fr 1fr; gap: 0; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 12px; overflow: hidden; }
.ht-l { background: var(--c); display: flex; align-items: center; gap: 8px; padding: 8px 10px; }
.ht-l b { width: 22px; height: 22px; border-radius: 50%; background: rgba(255,255,255,.85); display: grid; place-items: center; font-size: 12px; flex: none; }
.ht-l span { font-size: 12.5px; font-weight: 800; color: #15171C; line-height: 1.2; }
.ht-s, .ht-d { padding: 7px 11px; font-size: 11.5px; line-height: 1.4; color: #33353D; }
.ht-d { font-weight: 650; color: #15171C; border-left: 1.5px dashed #E4E4DE; }
.ht-k { display: block; font-style: normal; font-size: 9.5px; font-weight: 760; letter-spacing: .08em; text-transform: uppercase; color: #8E9098; margin-bottom: 2px; }
.swl { display: flex; flex-direction: column; gap: 8px; margin-bottom: 10px; }
.sw-r { display: grid; grid-template-columns: 1fr 22px 1.25fr; align-items: center; gap: 6px; }
.sw-b { position: relative; background: #15171C; border: 2px solid #D9534F; border-radius: 6px; padding: 7px 30px 7px 10px; }
.sw-b span { font-size: 12px; font-weight: 700; color: rgba(255,255,255,.88); text-decoration: line-through; text-decoration-color: #D9534F; text-decoration-thickness: 2px; }
.sw-b i { position: absolute; right: 9px; top: 50%; transform: translateY(-50%); font-style: normal; color: #D9534F; font-weight: 800; }
.sw-a { text-align: center; font-weight: 800; color: #6A6C75; }
.sw-g { background: #fff; border-left: 4px solid #C5F82A; border-radius: 0 8px 8px 0; padding: 7px 10px; font-size: 12.5px; font-weight: 700; line-height: 1.35; box-shadow: 0 6px 16px -12px rgba(21,23,28,.4); }
.sw-g small { display: block; font-size: 10.5px; font-weight: 600; color: #6A6C75; margin-top: 2px; }
.stc { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 10px; }
.stc-c { position: relative; background: #fff; border: 1.5px solid #E4E4DE; border-radius: 14px; padding: 8px 10px 4px; background-image: radial-gradient(#E4E4DE 1px, transparent 1px); background-size: 14px 14px; }
.stc-c span { position: absolute; left: 10px; top: 8px; font-size: 10.5px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; padding: 2px 9px; border-radius: 999px; }
.stc-c.no span { background: #D9534F; color: #fff; }
.stc-c.ok span { background: #C5F82A; color: #15171C; }
.stc-n { grid-column: span 2; margin: 0; font-size: 11.5px; color: #6A6C75; }
.tlog { position: relative; margin: 2px 0 8px; }
.tlog::before { content: ''; position: absolute; left: 66px; top: 8px; bottom: 8px; width: 2px; background: #D6D6CF; }
.tl-r { display: grid; grid-template-columns: 50px 26px 1fr; gap: 0 4px; align-items: start; padding: 5px 0; }
.tl-r time { font-size: 12.5px; font-weight: 800; font-variant-numeric: tabular-nums; text-align: right; padding: 2px 4px 0 0; }
.tl-r > i { width: 12px; height: 12px; border-radius: 50%; background: #C5F82A; border: 2px solid #15171C; margin: 4px 0 0 7px; position: relative; z-index: 1; }
.tl-s { display: inline-block; background: #15171C; color: #C5F82A; font-size: 10px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; border-radius: 999px; padding: 1px 9px; }
.tl-r p { margin: 3px 0 0; font-size: 12.5px; line-height: 1.45; color: #33353D; }
.s4 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 8px; }
.s4c { background: #fff; border: 1.5px solid #D6D6CF; border-radius: 14px; padding: 11px 13px 10px; display: flex; flex-direction: column; gap: 6px; }
.s4h { display: flex; align-items: center; gap: 8px; }
.s4h b { width: 26px; height: 26px; border-radius: 50%; background: #C5F82A; border: 1.5px solid #15171C; display: grid; place-items: center; font-size: 13px; flex: none; }
.s4h span { font-size: 17px; font-weight: 800; letter-spacing: -.02em; }
.s4c p { margin: 0; font-size: 12px; line-height: 1.45; color: #33353D; }
.s4c q { display: block; font-size: 12px; font-weight: 700; line-height: 1.4; background: #F1F5E2; border-left: 3px solid #C5F82A; padding: 5px 8px; border-radius: 0 6px 6px 0; quotes: none; }
.s4x { font-size: 11.5px; line-height: 1.4; color: #8A3A26; font-weight: 650; margin-top: auto; }
.s4x::before { content: '✕  Bachiye: '; font-weight: 800; }
.pk { border: 1.5px dashed #9A9CA3; border-radius: 18px; padding: 16px 12px 12px; position: relative; margin: 10px 0 8px; }
.pk-cut { position: absolute; top: -9px; left: 16px; background: #F6F6F2; padding: 0 6px; font-size: 11px; font-weight: 700; color: #6A6C75; }
.pk-in { display: grid; grid-template-columns: 1fr 2px 1fr; background: #fff; border-radius: 12px; overflow: hidden; box-shadow: 0 12px 28px -18px rgba(21,23,28,.45); }
.pk-fold { background: repeating-linear-gradient(#9A9CA3 0 6px, transparent 6px 11px); }
.pk-f, .pk-b { padding: 12px 14px; }
.pk-top { display: flex; align-items: center; gap: 8px; padding-bottom: 8px; border-bottom: 2px solid #15171C; margin-bottom: 6px; }
.pk-top i { width: 16px; height: 16px; border-radius: 5px; background: #C5F82A; border: 1.5px solid #15171C; }
.pk-top b { font-size: 14px; }
.pk-s { display: flex; gap: 9px; padding: 5px 0; border-bottom: 1px dashed #D6D6CF; }
.pk-s:last-child { border-bottom: none; }
.pk-s > b { width: 22px; height: 22px; flex: none; border-radius: 50%; background: #15171C; color: #C5F82A; display: grid; place-items: center; font-size: 11.5px; }
.pk-s strong { display: block; font-size: 13.5px; }
.pk-s span { display: block; font-size: 11.5px; color: #464852; line-height: 1.4; }
.pk-b ul { list-style: none; padding: 0; margin: 0; }
.pk-b li { font-size: 12px; padding: 4px 0 4px 20px; position: relative; line-height: 1.35; }
.pk-b li::before { content: ''; position: absolute; left: 0; top: 5px; width: 11px; height: 11px; border: 1.5px solid #15171C; border-radius: 3px; }
.pk-n { margin-top: 8px; }
.pk-n span { font-size: 10px; font-weight: 760; letter-spacing: .06em; text-transform: uppercase; color: #6A6C75; }
.pk-n i { display: block; height: 18px; border-bottom: 1.5px dashed #9A9CA3; }
.pk-brand { margin-top: 10px; font-size: 10px; font-weight: 760; color: #9A9CA3; text-align: right; }
.cf { position: relative; background: #FFFDF6; border: 1.5px solid #D6D6CF; border-radius: 6px 16px 16px 16px; padding: 14px 16px 12px; box-shadow: 0 14px 30px -22px rgba(21,23,28,.5); margin-bottom: 8px; }
.cf::before { content: ''; position: absolute; left: -1.5px; top: -14px; width: 120px; height: 14px; background: #FFFDF6; border: 1.5px solid #D6D6CF; border-bottom: none; border-radius: 8px 8px 0 0; }
.cf-h { display: flex; align-items: center; gap: 10px; border-bottom: 2px solid #15171C; padding-bottom: 8px; }
.cf-h b { font-size: 15px; letter-spacing: .04em; text-transform: uppercase; }
.cf-h span { font-size: 11.5px; color: #6A6C75; font-weight: 650; flex: 1; }
.cf-h i { font-style: normal; border: 2px solid #B4492F; color: #B4492F; border-radius: 6px; padding: 1px 8px; font-size: 11px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; transform: rotate(-4deg); }
.cf-g { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin: 10px 0; }
.cf-g span { display: block; font-size: 10px; font-weight: 760; letter-spacing: .08em; text-transform: uppercase; color: #6A6C75; }
.cf-g b { font-size: 13px; }
.cf p { font-size: 13.5px; line-height: 1.55; color: #33353D; }
/* cover variants */
.cv-lime { background: #C5F82A !important; color: #15171C; }
.cv-lime .kicker { color: #15171C; opacity: .7; }
.cv-lime .sub { color: #33353D; }
.cv-lime .cat { background: #15171C; color: #C5F82A; }
.cv-lime .cat i { background: #C5F82A; }
.cv-lime .learn { background: #15171C; color: #fff; }
.cv-lime .learn-h { color: #C5F82A; }
.cv-lime .learn-i span { background: #C5F82A; color: #15171C; }
.cv-lime .cover-foot { color: #33353D; }
.cv-lime .brand b { color: #15171C; }
.cv-card { position: absolute; right: 16mm; top: 34mm; width: 92mm; background: #fff; border-radius: 16px; overflow: hidden; box-shadow: 0 30px 50px -28px rgba(21,23,28,.55); transform: rotate(4deg); }
.cv-row { display: flex; justify-content: space-between; padding: 6px 14px; font-size: 13px; border-top: 1px solid #F0F0EA; }
.cv-row span { color: #464852; font-weight: 600; }
.cv-row b { font-variant-numeric: tabular-nums; }
.cv-lime .cover-main { margin-top: auto; }
/* thank-you page */
.thanks { background: #15171C !important; color: #fff; padding: 16mm; display: flex; flex-direction: column; }
.thanks .brand b { color: #fff; }
.thanks .ring { position: absolute; right: -60mm; top: auto; bottom: -70mm; width: 160mm; height: 160mm; border-radius: 50%; border: 14mm solid #C5F82A; }
.thanks .dots { position: absolute; inset: 0; background-image: radial-gradient(rgba(255,255,255,.07) 1.5px, transparent 1.5px); background-size: 7mm 7mm; }
.th-main { position: relative; margin-top: 22mm; }
.thanks .kicker { color: #C5F82A; }
.thanks h1 { font-size: 72px; }
.th-lead { font-size: 18px; line-height: 1.45; color: #C9CBD2; margin-top: 12px; max-width: 150mm; }
.th-about { margin-top: 14mm; background: rgba(255,255,255,.06); border: 1.5px solid rgba(255,255,255,.12); border-radius: 18px; padding: 16px 18px; }
.th-about > b { font-size: 15px; }
.th-about p { font-size: 13.5px; line-height: 1.55; color: #C9CBD2; margin-top: 6px; }
.th-tiles { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 12px; }
.th-tiles div { background: rgba(255,255,255,.05); border-radius: 12px; padding: 10px 12px; }
.th-tiles b { display: block; font-size: 13.5px; margin-top: 6px; }
.th-tiles span { font-size: 11.5px; color: #9A9CA3; }
.th-cta { position: relative; margin-top: auto; display: flex; align-items: center; gap: 16px; background: #fff; color: #15171C; border-radius: 18px; padding: 14px 18px; width: 128mm; }
.qr { width: 30mm; height: 30mm; flex: none; }
.qr svg { width: 100%; height: 100%; display: block; }
.th-cta span { display: block; font-size: 12px; font-weight: 650; color: #6A6C75; }
.th-cta a { display: inline-block; margin-top: 5px; background: #C5F82A; color: #15171C; text-decoration: none; font-weight: 780; font-size: 19px; letter-spacing: -0.02em; border-radius: 10px; padding: 6px 12px; }
.th-cta .next { display: block; font-style: normal; font-size: 11.5px; color: #464852; margin-top: 7px; font-weight: 600; }
.thanks .cover-foot { color: #9A9CA3; margin-top: 10mm; }
.psm { margin-bottom: 10px; }
.psm-g { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
.psm-c { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 12px; padding: 9px 11px; }
.psm-h { display: flex; align-items: center; gap: 6px; margin-bottom: 5px; }
.psm-h i { font-style: normal; font-size: 10px; font-weight: 800; background: #D9534F; color: #fff; border-radius: 999px; padding: 1px 9px; }
.psm-h span { font-size: 11px; font-weight: 800; color: #8A3A26; }
.psm-c p { margin: 0; font-size: 12px; line-height: 1.4; color: #6A6C75; text-decoration: line-through; text-decoration-color: rgba(217,83,79,.6); }
.psm-own { margin-top: 8px; background: #15171C; border-radius: 12px; padding: 10px 14px; }
.psm-own .psm-h i { background: #C5F82A; color: #15171C; }
.psm-own .psm-h span { color: #C5F82A; }
.psm-own p { margin: 0; color: #fff; font-size: 13.5px; font-weight: 700; line-height: 1.4; }
.pod { background: #15171C; border-radius: 14px; padding: 14px 18px 12px; margin-bottom: 10px; }
.pod-row { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px; align-items: end; }
.pod-c { display: flex; flex-direction: column; align-items: center; text-align: center; }
.pod-l { color: #fff; font-size: 12.5px; line-height: 1.25; margin-bottom: 3px; }
.pod-c.r1 .pod-l { color: #C5F82A; font-size: 14px; }
.pod-s { color: rgba(255,255,255,.55); font-size: 10.5px; line-height: 1.3; margin-bottom: 6px; }
.pod-b { width: 100%; border-radius: 8px 8px 0 0; background: #2E3036; display: flex; justify-content: center; }
.pod-c.r1 .pod-b { height: 74px; background: #C5F82A; }
.pod-c.r2 .pod-b { height: 54px; }
.pod-c.r3 .pod-b { height: 38px; }
.pod-n { font-weight: 820; font-size: 24px; color: rgba(255,255,255,.75); margin-top: 6px; }
.pod-c.r1 .pod-n { color: #15171C; }
.pod-cap { color: #fff; font-size: 12.5px; font-weight: 650; line-height: 1.45; margin: 10px 0 0; border-top: 1px solid rgba(255,255,255,.15); padding-top: 8px; }
.pod-src { color: rgba(255,255,255,.5); font-size: 10px; margin: 4px 0 0; }
.lg { background: #FFFDF5; border: 1.5px solid #E4DCC8; border-radius: 12px; padding: 12px 16px 10px 30px; margin: 12px 0 10px; position: relative; background-image: repeating-linear-gradient(#FFFDF5 0 27px, #DCE5F1 27px 28px); }
.lg::before { content: ''; position: absolute; left: 18px; top: 0; bottom: 0; width: 2px; background: #E7A9A0; }
.lg-h { display: flex; align-items: center; justify-content: space-between; margin-bottom: 4px; }
.lg-h b { font-size: 16px; border-bottom: 4px solid #C5F82A; }
.lg-h i { font-style: normal; font-size: 10.5px; font-weight: 860; letter-spacing: .08em; text-transform: uppercase; background: #C5F82A; border: 2px solid #15171C; border-radius: 6px; padding: 1px 8px; transform: rotate(-4deg); }
.lg-g { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.lg-k { display: block; font-size: 10px; font-weight: 800; letter-spacing: .1em; text-transform: uppercase; line-height: 28px; }
.lg-k.no { color: #B4492F; }
.lg-k.ok { color: #3E6B12; }
.lg-g p { margin: 0; font-size: 12.5px; font-weight: 700; line-height: 28px; }
.lg-g p.no { color: #8A3A26; }
.lg-g p.lg-ex { color: #8E9098; }
.lg-g p.lg-exn { font-size: 11px; font-style: italic; color: #B4492F; font-weight: 750; }
.lg-src { font-size: 10px; color: #8E9098; text-align: right; line-height: 1.3; margin-top: 4px; }
.sopc { position: relative; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 16px 14px 12px; margin: 6px 0 12px; }
.sop-in { background: #fff; border-radius: 12px; overflow: hidden; border: 1.5px solid #15171C; }
.sop-h { background: #15171C; display: flex; align-items: center; gap: 8px; padding: 8px 12px; }
.sop-h i { width: 12px; height: 12px; border-radius: 3px; background: #C5F82A; }
.sop-h b { color: #fff; font-size: 12.5px; letter-spacing: .08em; text-transform: uppercase; }
.sop-r { display: flex; align-items: center; gap: 10px; padding: 8px 12px; border-bottom: 1px solid #ECEAE3; font-size: 13px; font-weight: 650; position: relative; }
.sop-r b { width: 22px; height: 22px; border-radius: 50%; background: #EEEEE8; display: grid; place-items: center; font-size: 11.5px; flex: none; }
.sop-r.new { background: #C5F82A; font-weight: 800; }
.sop-r.new b { background: #15171C; color: #C5F82A; }
.sop-r em { margin-left: auto; font-style: normal; font-size: 10.5px; font-weight: 860; letter-spacing: .12em; text-transform: uppercase; color: #D9534F; border: 2px solid #D9534F; border-radius: 6px; padding: 0 7px; background: rgba(255,255,255,.7); transform: rotate(-6deg); }
.sop-f { font-size: 9.5px; font-weight: 700; color: #8E9098; padding: 5px 12px; text-align: right; }
.fxn { background: #fff; border: 1.5px solid #E4E4DE; border-left: 6px solid #15171C; border-radius: 12px; padding: 11px 16px 10px; margin-bottom: 10px; }
.fxn-h { display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 4px; }
.fxn-h b { font-size: 14.5px; }
.fxn-h span { font-size: 10.5px; font-weight: 700; color: #8E9098; }
.fxn-f { padding: 6px 0 2px; }
.fxn-f span { display: block; font-size: 10.5px; font-weight: 780; letter-spacing: .06em; text-transform: uppercase; color: #6A6C75; }
.fxn-f i { display: block; height: 22px; border-bottom: 1.5px dashed #9A9CA3; }
.fxn-ft { margin: 8px 0 0; font-size: 11px; color: #6A6C75; font-style: italic; }
.lmp { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 10px; }
.lmp-c { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 12px; padding: 10px 12px; }
.lmp-h { display: flex; align-items: center; gap: 8px; margin-bottom: 4px; }
.lmp-h i { width: 14px; height: 14px; border-radius: 50%; background: var(--c); box-shadow: 0 0 0 4px color-mix(in srgb, var(--c) 22%, transparent); flex: none; }
.lmp-h b { font-size: 13.5px; }
.lmp-c p { margin: 0 0 6px; font-size: 11.5px; line-height: 1.4; color: #33353D; }
.lmp-d { display: inline-block; font-size: 10.5px; font-weight: 800; letter-spacing: .04em; background: #15171C; color: #C5F82A; border-radius: 999px; padding: 2px 10px; }
.efl { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 14px; padding: 12px 14px; margin-bottom: 10px; }
.efl-r { display: grid; grid-template-columns: 1.35fr 54px 1fr; align-items: center; gap: 6px; }
.efl-q { display: flex; align-items: center; gap: 10px; background: #15171C; color: #fff; font-size: 13px; font-weight: 750; padding: 9px 12px; border-radius: 10px; clip-path: polygon(0 0, 94% 0, 100% 50%, 94% 100%, 0 100%); }
.efl-q span { width: 22px; height: 22px; border-radius: 50%; background: #C5F82A; color: #15171C; display: grid; place-items: center; font-size: 11.5px; font-weight: 850; flex: none; }
.efl-a { font-size: 11.5px; font-weight: 800; color: #3E6B12; text-align: center; }
.efl-y { background: #C5F82A; color: #15171C; font-size: 12px; font-weight: 800; padding: 8px 10px; border-radius: 10px; line-height: 1.3; }
.efl-n { font-size: 11px; font-weight: 800; color: #8E9098; padding: 3px 0 3px 18px; }
.efl-end { display: inline-block; border: 2px solid #5DBB63; color: #2F7A35; font-size: 13px; font-weight: 800; padding: 8px 14px; border-radius: 10px; }
.efl-f { margin-top: 10px; padding-top: 9px; border-top: 1.5px dashed #D6D6CF; font-size: 12px; line-height: 1.45; color: #33353D; }
.efl-f b { display: block; font-size: 10.5px; letter-spacing: .1em; text-transform: uppercase; color: #6A6C75; margin-bottom: 2px; }
.hof { display: grid; grid-template-columns: 1fr 18px 1fr 18px 1fr; gap: 4px; align-items: stretch; margin-bottom: 10px; }
.hof-ar { align-self: center; text-align: center; font-weight: 800; color: #8E9098; }
.hof-c { background: #fff; border: 1.5px solid #E4E4DE; border-top: 5px solid #C5F82A; border-radius: 12px; padding: 9px 11px; display: flex; flex-direction: column; gap: 4px; }
.hof-n { width: 22px; height: 22px; border-radius: 50%; background: #15171C; color: #C5F82A; display: grid; place-items: center; font-size: 11.5px; }
.hof-t { font-size: 13px; }
.hof-c p { margin: 0; font-size: 11px; line-height: 1.4; color: #33353D; }
.hof-c q { margin-top: auto; font-size: 11px; font-weight: 700; line-height: 1.35; background: #F6F6F2; border-radius: 8px; padding: 6px 8px; }
.hsl { position: relative; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 16px 14px 12px; margin: 18px 0 12px; }
.hsl-in { background: #FFF8D6; border-radius: 10px; padding: 10px 14px 8px; }
.hsl-h { display: flex; align-items: baseline; justify-content: space-between; gap: 10px; border-bottom: 2.5px solid #15171C; padding-bottom: 6px; }
.hsl-h b { font-size: 14px; letter-spacing: .12em; text-transform: uppercase; }
.hsl-h span { font-size: 10.5px; font-weight: 650; color: #6A6C75; }
.hsl-r { display: flex; align-items: flex-end; gap: 10px; padding: 9px 0 3px; }
.hsl-r span { font-size: 11px; font-weight: 800; letter-spacing: .06em; text-transform: uppercase; color: #8A6A12; white-space: nowrap; }
.hsl-r i { flex: 1; border-bottom: 1.5px dashed #B8A970; height: 14px; }
.hsl-f { font-size: 10px; font-weight: 700; color: #8E9098; text-align: right; padding-top: 6px; }
.hg { display: grid; grid-template-columns: 1fr 70px 1fr; align-items: center; gap: 8px; background: #15171C; border-radius: 14px; padding: 14px 16px; margin-bottom: 10px; }
.hg-c p { margin: 0; padding: 6px 0; border-bottom: 1px solid rgba(255,255,255,.1); font-size: 13px; font-weight: 750; color: #fff; }
.hg-c.l { text-align: right; }
.hg-c.l p { color: #F0A58A; }
.hg-k { display: block; font-size: 10px; font-weight: 800; letter-spacing: .12em; text-transform: uppercase; color: #8E9098; margin-bottom: 2px; }
.hg-c.r .hg-k { color: #C5F82A; }
.hg-i { justify-self: center; }
.hg-s { grid-column: 1 / -1; font-size: 10px; color: rgba(255,255,255,.5); text-align: center; margin-top: 4px; }
.lm { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 10px; }
.lm-c { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 12px; padding: 9px 12px; }
.lm-c.no { border-top: 5px solid #D9534F; }
.lm-c.ok { border-top: 5px solid #C5F82A; }
.lm-c span { font-size: 12.5px; font-weight: 800; }
.lm-c.no span { color: #B4492F; }
.lm-c p { margin: 4px 0 0; font-size: 11.5px; line-height: 1.4; color: #33353D; }
.qc { position: relative; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 16px 14px 12px; margin: 14px 0 12px; }
.qc-in { background: #fff; border: 1.5px solid #15171C; border-radius: 12px; overflow: hidden; }
.qc-h { background: #C5F82A; display: flex; align-items: center; gap: 8px; padding: 8px 12px; }
.qc-h i { width: 12px; height: 12px; border-radius: 3px; background: #15171C; }
.qc-h b { font-size: 12.5px; letter-spacing: .08em; text-transform: uppercase; }
.qc-r { display: grid; grid-template-columns: 1fr 1.25fr; gap: 10px; padding: 8px 12px; border-bottom: 1px solid #ECEAE3; font-size: 12px; line-height: 1.4; }
.qc-r b { font-weight: 800; }
.qc-f { font-size: 10px; font-weight: 700; color: #8E9098; padding: 6px 12px; text-align: right; }
.wk { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 12px; overflow: hidden; margin-bottom: 10px; }
.wk-h, .wk-r { display: grid; grid-template-columns: 96px repeat(5, 1fr); }
.wk-h b { font-size: 10.5px; letter-spacing: .1em; text-transform: uppercase; color: #6A6C75; padding: 6px 6px; border-left: 1px solid #ECEAE3; }
.wk-r { border-top: 1px solid #ECEAE3; min-height: 54px; }
.wk-r > span { font-size: 11px; font-weight: 800; padding: 8px 8px; display: flex; align-items: center; }
.wk-r.no > span { color: #B4492F; }
.wk-r.ok > span { color: #3E6B12; }
.wk-r > div { border-left: 1px solid #ECEAE3; padding: 5px; }
.wk-r em { display: block; font-style: normal; font-size: 10.5px; font-weight: 750; line-height: 1.3; padding: 4px 6px; border-radius: 6px; background: #F6F6F2; }
.wk-r.no em { background: #FBE1D9; }
.wk-r.ok em { background: #E9F8B8; }
.ts { position: relative; background: #15171C; border-radius: 14px; padding: 74px 24px 14px; margin-bottom: 10px; }
.ts-bar { height: 8px; border-radius: 4px; background: linear-gradient(90deg, #E08A6B, #5A5C66 50%, #C5F82A); }
.ts-pin { position: absolute; top: calc(74px - var(--h)); transform: translateX(-50%); display: flex; flex-direction: column; align-items: center; }
.ts-pin i { order: 2; width: 2px; height: var(--h); background: currentColor; }
.ts-pin span { order: 1; font-size: 11.5px; font-weight: 800; padding: 3px 9px; border-radius: 6px; white-space: nowrap; }
.ts-pin.red { color: #E08A6B; } .ts-pin.red span { background: #E08A6B; color: #15171C; }
.ts-pin.lime { color: #C5F82A; } .ts-pin.lime span { background: #C5F82A; color: #15171C; }
.ts-pin.grey { color: #9A9CA3; } .ts-pin.grey span { background: #5A5C66; color: #fff; }
.ts-e { position: absolute; top: 92px; font-size: 10.5px; font-weight: 800; }
.ts-e.l { left: 24px; color: #E08A6B; } .ts-e.r { right: 24px; color: #C5F82A; }
.ts-n { margin: 26px 0 0; color: #fff; font-size: 12.5px; font-weight: 650; line-height: 1.45; }
.ts-s { margin: 4px 0 0; color: rgba(255,255,255,.5); font-size: 10px; }
.cfl { display: grid; grid-template-columns: 40px repeat(4, 1fr); gap: 6px; align-items: stretch; margin-bottom: 10px; }
.cfl-ph { display: grid; place-items: center; background: #15171C; color: #C5F82A; border-radius: 10px; font-size: 20px; }
.cfl-c { background: #fff; border: 1.5px solid #E4E4DE; border-radius: 10px; padding: 8px 9px; display: flex; flex-direction: column; gap: 5px; }
.cfl-c b { font-size: 12px; display: flex; align-items: center; gap: 6px; }
.cfl-c b span { width: 18px; height: 18px; border-radius: 50%; background: #C5F82A; display: grid; place-items: center; font-size: 10px; flex: none; }
.cfl-c q { font-size: 11px; font-weight: 650; line-height: 1.35; color: #33353D; }
.plg { position: relative; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 16px 12px 10px; margin: 14px 0 12px; }
.plg table { width: 100%; border-collapse: collapse; font-size: 11px; }
.plg th { background: #15171C; color: #fff; font-size: 10px; letter-spacing: .06em; text-transform: uppercase; padding: 6px 6px; text-align: left; }
.plg td { border: 1px solid #E4E4DE; height: 30px; padding: 4px 6px; font-weight: 650; }
.plg tr.plg-ex td { background: #F2FBD3; font-style: italic; }
.cmap { display: grid; grid-template-columns: 1.15fr 1fr; gap: 16px; align-items: center; margin: 10px 0 14px; }
.cmap ol { list-style: none; padding: 0; margin: 0; counter-reset: cm; display: grid; gap: 7px; }
.cmap li { counter-increment: cm; display: grid; grid-template-columns: 24px 1fr; column-gap: 8px; font-size: 11.5px; line-height: 1.35; }
.cmap li::before { content: counter(cm); grid-row: span 2; width: 22px; height: 22px; border-radius: 50%; background: #C5F82A; border: 1.5px solid #15171C; display: grid; place-items: center; font-weight: 800; font-size: 11px; }
.cmap li b { font-size: 12.5px; }
.cmap li span { color: #464852; }
.fsh { position: relative; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 16px 14px 12px; margin: 14px 0 10px; }
.fsh-h { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px; }
.fsh-h b { font-size: 15px; }
.fsh-h span { font-size: 10.5px; color: #6A6C75; font-weight: 600; }
.fsh table { width: 100%; border-collapse: collapse; font-size: 11px; }
.fsh th { background: #15171C; color: #fff; font-size: 9.5px; letter-spacing: .05em; text-transform: uppercase; padding: 5px 6px; text-align: left; }
.fsh th.fs-ex { background: #464852; }
.fsh td { border: 1px solid #E4E4DE; height: 21px; padding: 2px 6px; font-weight: 600; }
.fsh td.fs-ex { background: #F2FBD3; font-style: italic; color: #464852; }
.fsh tr.tot td { font-weight: 800; border-top: 1.5px solid #15171C; }
.fsh-s { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-top: 18px; }
.fsh-s i { display: block; border-bottom: 1.5px solid #464852; height: 18px; }
.fsh-s span { font-size: 10px; color: #6A6C75; font-weight: 700; letter-spacing: .05em; text-transform: uppercase; }
.fsh-n { font-size: 10.5px; color: #6A6C75; margin: 8px 0 0; }
.ock { position: relative; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 16px 14px 12px; margin: 14px 0 12px; }
.ock-h { display: flex; align-items: center; gap: 8px; background: #15171C; color: #fff; border-radius: 9px; padding: 8px 12px; }
.ock-h i { width: 12px; height: 12px; border-radius: 3px; background: #C5F82A; }
.ock-h b { font-size: 14px; }
.ock-h span { margin-left: auto; font-size: 10.5px; color: #C9CBD1; }
.ock-g { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 16px; margin-top: 10px; }
.ock-c { border: 1px solid #E4E4DE; border-radius: 10px; padding: 8px 10px; }
.ock-t { display: flex; align-items: center; gap: 7px; font-weight: 800; font-size: 12.5px; margin-bottom: 4px; }
.ock-t b { width: 20px; height: 20px; border-radius: 50%; background: #C5F82A; border: 1.5px solid #15171C; display: grid; place-items: center; font-size: 10.5px; }
.ock-c p { margin: 3px 0; font-size: 11px; line-height: 1.35; display: flex; gap: 6px; }
.ock-c p span { font-size: 13px; line-height: 1; }
.ock-f { display: flex; justify-content: space-between; margin-top: 10px; font-size: 10.5px; font-weight: 700; color: #464852; }
.scr { margin: 10px 0 14px; }
.scr-n { display: grid; grid-template-columns: 1.6fr .6fr .8fr; gap: 8px; margin-bottom: 6px; }
.scr-n span { font-size: 10.5px; line-height: 1.35; color: #464852; border-left: 3px solid #C5F82A; padding-left: 7px; }
.scr-n b { display: block; font-size: 11.5px; color: #15171C; }
.scr-s { background: #1F2633; border-radius: 12px; padding: 8px 12px; color: #fff; }
.scr-h, .scr-r { display: grid; grid-template-columns: 1.6fr .6fr .8fr; gap: 8px; align-items: center; position: relative; }
.scr-h { font-size: 9.5px; letter-spacing: .1em; text-transform: uppercase; color: #8E9AAD; font-weight: 700; padding-bottom: 4px; }
.scr-r { font-size: 12.5px; font-weight: 650; padding: 6px 0; border-top: 1px solid rgba(255,255,255,.1); }
.scr-r span:nth-child(n+2), .scr-h span:nth-child(n+2) { text-align: right; }
.scr-r.bad { background: rgba(229,72,77,.28); margin: 0 -12px; padding: 6px 12px; }
.scr-r em { position: absolute; right: 30%; font-style: normal; font-size: 10px; font-weight: 800; background: #E5484D; color: #fff; border-radius: 99px; padding: 1px 8px; }
.scr-f { font-size: 11px; color: #464852; margin: 6px 0 0; }
.lka { border: 1px solid #E4E4DE; border-radius: 12px; overflow: hidden; margin: 10px 0 14px; }
.lka-h, .lka-r { display: grid; grid-template-columns: 1.5fr 1fr 1.2fr; gap: 10px; padding: 7px 12px; align-items: center; }
.lka-h { background: #15171C; color: #fff; font-size: 9.5px; letter-spacing: .08em; text-transform: uppercase; font-weight: 700; }
.lka-r { border-top: 1px solid #E4E4DE; font-size: 11.5px; }
.lka-r p { margin: 0; line-height: 1.35; color: #464852; }
.lka-r p.lka-d { color: #15171C; font-weight: 650; }
.lka-p { display: flex; align-items: center; gap: 5px; flex-wrap: wrap; }
.lka-p i { width: 12px; height: 16px; border-radius: 3px; border: 1.5px solid #15171C; }
.lka-p b { font-size: 11.5px; }
.lka-p span { color: #E5484D; font-weight: 800; }
.bca { display: grid; grid-template-columns: 1fr 1.1fr; gap: 16px; align-items: center; margin: 10px 0 14px; }
.bca-l { border: 1.5px solid #D6D6CF; border-radius: 12px; padding: 12px 14px 10px; background: #fff; }
.bca-d { font-family: ui-monospace, Menlo, monospace; font-size: 15px; font-weight: 700; letter-spacing: .12em; text-align: center; background: rgba(197,248,42,.35); border: 1.5px solid #15171C; border-radius: 6px; margin-top: 6px; padding: 2px 0; }
.bca-t { display: block; font-size: 10.5px; font-weight: 700; color: #464852; margin-top: 5px; text-align: center; }
.bca-s { display: flex; align-items: center; gap: 8px; border: 1px solid #E4E4DE; border-radius: 9px; padding: 6px 9px; font-size: 11.5px; font-weight: 650; }
.bca-s b { width: 20px; height: 20px; border-radius: 50%; background: #C5F82A; border: 1.5px solid #15171C; display: grid; place-items: center; font-size: 10px; flex-shrink: 0; }
.bca-ar { text-align: center; color: #9A9CA3; font-size: 12px; line-height: 1.1; }
.bca-x { margin-top: 8px; background: #FBEDEC; border: 1px solid #E5484D; border-radius: 9px; padding: 6px 10px; font-size: 11px; color: #8A2B2E; display: flex; flex-direction: column; gap: 2px; }
.bca-x b { font-size: 10px; letter-spacing: .08em; text-transform: uppercase; }
.sck { position: relative; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 16px 14px 12px; margin: 14px 0 12px; }
.sck-in { border: 2px solid #15171C; border-radius: 10px; padding: 10px 14px; background: #fff; }
.sck-h { font-size: 17px; font-weight: 800; letter-spacing: -.01em; margin: 6px 0 8px; }
.sck-g { display: grid; grid-template-columns: 1fr 1fr; gap: 8px 16px; }
.sck-g div { display: grid; grid-template-columns: 26px 1fr; column-gap: 6px; }
.sck-g b { grid-row: span 2; font-family: ui-monospace, Menlo, monospace; font-size: 12px; color: #6A6C75; padding-top: 1px; }
.sck-g strong { font-size: 12.5px; }
.sck-g span { font-size: 10.5px; color: #464852; line-height: 1.35; }
.sck-f { display: flex; justify-content: space-between; margin-top: 9px; padding-top: 6px; border-top: 1px solid #E4E4DE; font-size: 10px; font-weight: 700; color: #6A6C75; }
.mdc { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 10px 0 14px; }
.mdc-c { border: 1.5px solid #15171C; border-radius: 12px; overflow: hidden; display: flex; flex-direction: column; background: #fff; }
.mdc-h { display: flex; align-items: center; gap: 8px; background: #15171C; color: #fff; padding: 8px 10px; }
.mdc-h b { font-size: 14px; }
.mdc-c ol { margin: 8px 10px 8px 26px; padding: 0; font-size: 11px; line-height: 1.4; flex: 1; }
.mdc-c li { margin-bottom: 4px; }
.mdc-x { background: #FBEDEC; color: #8A2B2E; font-size: 10.5px; line-height: 1.35; padding: 7px 10px; border-top: 1px solid #E5484D; }
.mdc-x b { display: block; font-size: 9.5px; letter-spacing: .08em; text-transform: uppercase; }
.rct { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 10px 0 8px; }
.rct-t { border-radius: 12px; padding: 8px 10px 6px; border: 1.5px solid #E5484D; background: #FFF8F7; }
.rct-t.ok { border-color: #15171C; background: #F7FCE9; }
.rct-k { display: inline-block; font-size: 10px; font-weight: 800; letter-spacing: .06em; text-transform: uppercase; border-radius: 99px; padding: 2px 9px; margin-bottom: 6px; background: #E5484D; color: #fff; }
.rct-t.ok .rct-k { background: #C5F82A; color: #15171C; }
.rct table { width: 100%; border-collapse: collapse; font-size: 11px; }
.rct th { text-align: right; font-size: 9px; letter-spacing: .06em; text-transform: uppercase; color: #6A6C75; padding: 3px 4px; border-bottom: 1px solid #D6D6CF; }
.rct th:first-child, .rct td:first-child { text-align: left; }
.rct td { text-align: right; padding: 4px; border-bottom: 1px solid #EEEEE8; font-weight: 650; }
.rct td.m { color: #C0392B; font-weight: 800; }
.rct td.p { color: #B9770E; font-weight: 800; }
.rct td.z { color: #2F8F4E; font-weight: 800; }
.rct-n { font-size: 11px; color: #464852; margin: 4px 0 12px; }
.pfs { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 10px 0 14px; }
.pfs-c { border-radius: 12px; padding: 10px 12px; border: 1.5px solid #E5484D; background: #FFF8F7; display: flex; flex-direction: column; }
.pfs-c.ok { border-color: #15171C; background: #F7FCE9; }
.pfs-h { display: flex; align-items: center; gap: 8px; margin-bottom: 6px; }
.pfs-h span { width: 22px; height: 22px; border-radius: 50%; display: grid; place-items: center; font-weight: 800; font-size: 12px; background: #E5484D; color: #fff; }
.pfs-c.ok .pfs-h span { background: #C5F82A; color: #15171C; border: 1.5px solid #15171C; }
.pfs-h b { font-size: 13px; }
.pfs-c p { margin: 3px 0; font-size: 11.5px; line-height: 1.35; padding-left: 10px; border-left: 2px solid #D6D6CF; }
.pfs-c .pfs-f { margin-top: auto; padding-top: 8px; font-style: normal; font-size: 11px; font-weight: 750; color: #8A2B2E; }
.pfs-c.ok .pfs-f { color: #2F6B1E; }
.stf { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 10px 0 14px; }
.stf-c { border: 1.5px solid #D6D6CF; border-radius: 12px; padding: 10px; background: #fff; display: flex; flex-direction: column; gap: 6px; }
.stf-p { align-self: flex-start; font-size: 11px; font-weight: 850; letter-spacing: .08em; border-radius: 99px; padding: 3px 10px; }
.stf-c.green .stf-p { background: #2F8F4E; color: #fff; }
.stf-c.amber .stf-p { background: #E9A23B; color: #15171C; }
.stf-c.red .stf-p { background: #E5484D; color: #fff; }
.stf-s { display: flex; gap: 7px; font-size: 11px; line-height: 1.35; }
.stf-s b { width: 17px; height: 17px; border-radius: 50%; background: #EEEEE8; display: grid; place-items: center; font-size: 9.5px; flex-shrink: 0; }
.stf-c q { font-size: 10.5px; font-weight: 650; color: #464852; margin-top: auto; border-top: 1px dashed #D6D6CF; padding-top: 6px; }
.upc { position: relative; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 16px 14px 12px; margin: 14px 0 12px; }
.upc-in { border: 2px solid #15171C; border-radius: 16px; padding: 12px 14px; background: #fff; }
.upc-h { display: flex; align-items: center; gap: 10px; padding-bottom: 8px; border-bottom: 1.5px solid #15171C; }
.upc-h i { font-style: normal; background: #15171C; color: #C5F82A; font-weight: 850; font-size: 12px; border-radius: 6px; padding: 3px 8px; }
.upc-h b { font-size: 16px; }
.upc-g { display: grid; grid-template-columns: 1.2fr 1fr; gap: 14px; margin-top: 8px; }
.upc-k { display: block; font-size: 9.5px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #6A6C75; margin-bottom: 4px; }
.upc-g p { margin: 4px 0; font-size: 11.5px; display: flex; gap: 6px; line-height: 1.35; }
.upc-g p span { font-size: 13px; line-height: 1; }
.upc-x p { color: #8A2B2E; }
.upc-f { margin-top: 8px; background: #FFF1D6; border-radius: 8px; padding: 6px 10px; font-size: 11px; }
.upc-b { margin-top: 6px; text-align: right; font-size: 9.5px; font-weight: 700; color: #9A9CA3; }
.tp { display: flex; flex-direction: column; gap: 10px; margin: 10px 0 14px; }
.tp-r { border-radius: 12px; padding: 10px 12px; border: 1.5px solid #E5484D; background: #FFF8F7; }
.tp-r.ok { border-color: #15171C; background: #F7FCE9; }
.tp-l { display: block; font-size: 10px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #8A2B2E; margin-bottom: 6px; }
.tp-r.ok .tp-l { color: #2F6B1E; }
.tp-c { display: flex; align-items: center; flex-wrap: wrap; gap: 6px; }
.tp-c span { background: #fff; border: 1px solid #D6D6CF; border-radius: 8px; padding: 4px 8px; font-size: 11.5px; line-height: 1.3; }
.tp-c i { font-style: normal; font-weight: 800; color: #6A6C75; }
.tp-c b { border-radius: 8px; padding: 4px 9px; font-size: 11.5px; background: #E5484D; color: #fff; }
.tp-r.ok .tp-c b { background: #C5F82A; color: #15171C; border: 1.5px solid #15171C; }
.ss5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px; margin: 10px 0 14px; }
.ss5-c { border: 1.5px solid #15171C; border-radius: 12px; padding: 9px; background: #fff; display: flex; flex-direction: column; gap: 6px; }
.ss5-h { display: flex; align-items: center; gap: 6px; }
.ss5-h b { width: 22px; height: 22px; border-radius: 50%; background: #15171C; color: #C5F82A; display: grid; place-items: center; font-size: 11px; }
.ss5-h span { font-size: 14px; font-weight: 800; }
.ss5-c p { margin: 0; font-size: 10.8px; line-height: 1.35; }
.ss5-c q { margin-top: auto; font-size: 10.5px; font-weight: 650; color: #464852; border-top: 1px dashed #D6D6CF; padding-top: 5px; }
.cl { display: flex; flex-direction: column; gap: 7px; margin: 10px 0 14px; }
.cl-r { display: grid; grid-template-columns: 96px 1fr 100px; align-items: center; gap: 8px; border: 1.5px solid #D6D6CF; border-radius: 10px; padding: 7px 10px; background: #fff; }
.cl-b { font-size: 12px; font-weight: 800; display: flex; flex-direction: column; }
.cl-b .cl-m { font-weight: 600; font-size: 10.5px; color: #6A6C75; }
.cl-h { display: flex; align-items: center; flex-wrap: nowrap; gap: 4px; }
.cl-n { font-size: 12.5px; font-weight: 800; }
.cl-a { font-size: 9.8px; font-weight: 700; background: #EEEEE8; border-radius: 99px; padding: 2px 5px; white-space: nowrap; }
.cl-t { justify-self: end; font-size: 12px; font-weight: 800; background: #C5F82A; border: 1.5px solid #15171C; border-radius: 8px; padding: 3px 8px; }
.cl-k { font-size: 10px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #6A6C75; margin-top: 4px; }
.cl-p { background: #FAFAF7; border-style: dashed; }
.cl-p .cl-t { background: #fff; border-style: dashed; }
.cl-x { color: #B9BBC2; font-weight: 600; font-size: 11px; }
.itn { border: 1.5px solid #D6D6CF; border-radius: 12px; overflow: hidden; margin: 10px 0 14px; }
.itn-hd, .itn-r { display: grid; grid-template-columns: 1.05fr 1.35fr 1.15fr; gap: 10px; padding: 7px 11px; }
.itn-hd { background: #15171C; color: #fff; font-size: 10px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; }
.itn-r { border-top: 1px solid #E6E6E0; align-items: start; }
.itn-r:nth-child(odd) { background: #FAFAF7; }
.itn-r b { font-size: 11.5px; line-height: 1.35; }
.itn-r p { margin: 0; font-size: 11px; line-height: 1.4; }
.itn-r q { font-size: 10.8px; font-weight: 650; color: #464852; line-height: 1.4; }
.tcd { position: relative; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 16px 14px 12px; margin: 14px 0 12px; }
.tcd-in { border: 2px solid #15171C; border-radius: 16px; padding: 12px 14px; background: #fff; }
.tcd-h { display: flex; align-items: center; gap: 10px; padding-bottom: 8px; border-bottom: 1.5px solid #15171C; }
.tcd-h i { font-style: normal; width: 26px; height: 26px; border-radius: 50%; background: #C5F82A; border: 1.5px solid #15171C; display: grid; place-items: center; font-weight: 850; font-size: 13px; }
.tcd-h b { font-size: 16px; }
.tcd-g { display: grid; grid-template-columns: 1.3fr 1fr; gap: 14px; margin-top: 8px; }
.tcd-g p { margin: 4px 0; font-size: 11.5px; display: flex; gap: 7px; align-items: baseline; line-height: 1.35; }
.tcd-g p span { width: 18px; height: 18px; border-radius: 50%; background: #15171C; color: #C5F82A; font-size: 10px; font-weight: 800; display: grid; place-items: center; flex-shrink: 0; }
.tcd-g p b { min-width: 52px; }
.tcd-k { display: block; font-size: 9.5px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #6A6C75; margin-bottom: 4px; }
.tcd-x p { color: #8A2B2E; }
.tcd-f { margin-top: 8px; background: #F2F7E3; border-radius: 8px; padding: 6px 10px; font-size: 11px; }
.tcd-b { margin-top: 6px; text-align: right; font-size: 9.5px; font-weight: 700; color: #9A9CA3; }
.tc3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 10px 0 14px; }
.tc3-c { border: 1.5px solid #15171C; border-radius: 12px; padding: 10px 11px; background: #fff; }
.tc3-h { display: flex; align-items: center; gap: 7px; margin-bottom: 4px; }
.tc3-h b { font-size: 13.5px; }
.tc3-w { display: block; font-size: 10px; font-weight: 700; color: #6A6C75; margin-bottom: 4px; }
.tc3-c p { margin: 4px 0; font-size: 11px; line-height: 1.35; padding-left: 9px; border-left: 2px solid #C5F82A; }
.fp { position: relative; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 16px 14px 12px; margin: 12px 0; }
.fp-in { border: 2px solid #15171C; border-radius: 16px; padding: 12px 14px; background: #fff; }
.fp-h { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2px solid #15171C; padding-bottom: 6px; }
.fp-h b { font-size: 20px; letter-spacing: -.02em; }
.fp-h span { font-size: 10px; font-weight: 800; letter-spacing: .1em; color: #6A6C75; text-transform: uppercase; }
.fp-card { position: relative; width: 64%; margin: 10px auto 6px; }
.fp-svg { width: 100%; display: block; }
.fp-pin { position: absolute; width: 22px; height: 22px; margin: -11px 0 0 -11px; border-radius: 50%; background: #15171C; color: #C5F82A; border: 2px solid #C5F82A; display: grid; place-items: center; font-size: 11px; font-weight: 800; }
.fp-l { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 6px; }
.fp-k { display: block; font-size: 10px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #15171C; background: #C5F82A; border-radius: 6px; padding: 2px 7px; width: fit-content; margin-bottom: 4px; }
.fp-l p { margin: 3px 0; font-size: 10.6px; line-height: 1.35; display: flex; gap: 6px; }
.fp-l p i { font-style: normal; width: 16px; height: 16px; border-radius: 50%; background: #15171C; color: #C5F82A; font-size: 9px; font-weight: 800; display: grid; place-items: center; flex-shrink: 0; }
.fp-f { margin-top: 8px; background: #FFF4E0; border-radius: 8px; padding: 6px 10px; font-size: 10.8px; }
.fp-b { margin-top: 6px; text-align: right; font-size: 9px; font-weight: 700; color: #9A9CA3; }
.dnt { width: 100%; border-collapse: collapse; margin: 8px 0 4px; font-size: 11px; }
.dnt th { background: #15171C; color: #fff; text-align: left; padding: 6px 9px; font-size: 10.5px; }
.dnt td { border-bottom: 1px solid #E6E6E0; padding: 6px 9px; vertical-align: top; }
.dnt td:first-child { font-weight: 750; width: 34%; }
.dnt-n { font-size: 10px; color: #6A6C75; margin: 2px 0 10px; }
.dbf { display: flex; flex-direction: column; gap: 6px; margin: 10px 0 12px; }
.dbf-s { display: flex; gap: 10px; align-items: flex-start; border: 1.5px solid #D6D6CF; border-radius: 10px; padding: 7px 10px; background: #fff; }
.dbf-s.no { border-color: #E5484D; background: #FFF8F7; }
.dbf-s > b { width: 22px; height: 22px; border-radius: 50%; background: #15171C; color: #C5F82A; display: grid; place-items: center; font-size: 11px; flex-shrink: 0; }
.dbf-s.no > b { background: #E5484D; color: #fff; }
.dbf-s strong { display: block; font-size: 12px; }
.dbf-s q { display: block; font-size: 11px; font-weight: 650; color: #464852; margin-top: 2px; }
.dbf-s span { display: block; font-size: 10.5px; color: #6A6C75; margin-top: 2px; }
.cbx { display: flex; flex-direction: column; gap: 6px; margin: 8px 0 10px; }
.cbx-r { display: grid; grid-template-columns: 150px 1fr; gap: 12px; align-items: center; border: 1.5px solid #D6D6CF; border-radius: 12px; padding: 8px 12px; background: #fff; }
.cbx-n { display: flex; align-items: baseline; gap: 6px; }
.cbx-n span { font-size: 12px; font-weight: 700; color: #8A2B2E; }
.cbx-n i { font-style: normal; color: #9A9CA3; }
.cbx-n b { font-size: 19px; font-weight: 850; letter-spacing: -0.02em; }
.cbx-t strong { display: block; font-size: 11.5px; line-height: 1.35; }
.cbx-t span { display: block; font-size: 10px; color: #6A6C75; margin-top: 2px; }
.cbx-x { font-size: 10px; color: #6A6C75; margin: 2px 0 0; }
.rch { display: flex; align-items: stretch; gap: 6px; margin: 8px 0 12px; }
.rch-a { font-style: normal; align-self: center; font-weight: 800; color: #6A6C75; }
.rch-c { flex: 1; border: 1.5px solid #15171C; border-radius: 12px; padding: 8px 10px; background: #fff; }
.rch-c.me { background: #F2FBD6; }
.rch-c > span { display: block; font-size: 9.5px; font-weight: 800; letter-spacing: .08em; color: #6A6C75; }
.rch-c > b { display: block; font-size: 13px; margin: 2px 0 4px; }
.rch-c p { margin: 2px 0; font-size: 10.5px; line-height: 1.35; color: #464852; }
.ban { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; align-items: start; margin: 8px 0 10px; }
.ban-b { background: #1E2530; color: #E6EAF0; border-radius: 12px; padding: 10px 12px; font-size: 11.5px; }
.ban-h { font-size: 9.5px; font-weight: 800; letter-spacing: .1em; color: #8E9AAD; border-bottom: 1px solid #2E3A4D; padding-bottom: 5px; margin-bottom: 4px; }
.ban-r { display: flex; justify-content: space-between; padding: 3px 0; }
.ban-r span { display: flex; align-items: center; gap: 6px; }
.ban-r i { font-style: normal; width: 16px; height: 16px; border-radius: 50%; background: #C5F82A; color: #15171C; font-size: 9.5px; font-weight: 850; display: grid; place-items: center; }
.ban-r.offer { color: #C5F82A; font-weight: 750; }
.ban-r.total { border-top: 1px dashed #3A4558; margin-top: 4px; padding-top: 6px; font-size: 14px; font-weight: 800; color: #fff; }
.ban-r.save { justify-content: center; background: #C5F82A; color: #15171C; border-radius: 999px; font-weight: 800; margin-top: 6px; }
.ban-r.void { color: #7E8899; }
.ban-r.void b { text-decoration: line-through; }
.ban-r.void span::after { content: 'VOID'; background: #E5484D; color: #fff; font-size: 8.5px; font-weight: 850; letter-spacing: 0.06em; padding: 1px 6px; border-radius: 4px; }
.ban-r.why { color: #AFC0D6; font-size: 10.5px; font-style: italic; padding: 0 0 3px 22px; }
.ban-l p { display: flex; gap: 7px; margin: 0 0 6px; font-size: 11px; line-height: 1.35; }
.ban-l i { font-style: normal; width: 17px; height: 17px; border-radius: 50%; background: #15171C; color: #C5F82A; font-size: 9.5px; font-weight: 850; display: grid; place-items: center; flex-shrink: 0; margin-top: 1px; }
.ctc { display: grid; grid-template-columns: 150px 1fr; gap: 12px; align-items: start; margin: 8px 0 4px; }
.ctc-t { border: 2px solid #15171C; border-radius: 12px; padding: 10px 11px; background: #fff; display: flex; flex-direction: column; gap: 3px; position: relative; }
.ctc-t b { font-size: 20px; font-weight: 850; letter-spacing: -0.02em; border-bottom: 3px solid #C5F82A; padding-bottom: 3px; margin-bottom: 3px; }
.ctc-t span { font-size: 10px; color: #464852; }
.ctc-t em { font-style: normal; font-size: 10.5px; font-weight: 800; letter-spacing: .18em; border-top: 1.5px dashed #9A9CA3; margin-top: 5px; padding-top: 5px; text-align: center; }
.ctc-g { width: 100%; border-collapse: collapse; font-size: 10.5px; }
.ctc-g th { background: #15171C; color: #fff; text-align: left; padding: 5px 7px; font-size: 10px; }
.ctc-g td { border-bottom: 1px solid #E6E6E0; padding: 5px 7px; vertical-align: top; line-height: 1.3; }
.ctc-g td:first-child { font-weight: 750; width: 24%; }
.ctc-g q { color: #464852; font-weight: 600; }
.ctc-n { font-size: 10px; color: #6A6C75; margin: 4px 0 10px; }
.oft { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; margin: 8px 0 10px; }
.oft-c { border: 1.5px solid #D6D6CF; border-radius: 10px; padding: 7px 9px; background: #fff; display: flex; flex-direction: column; gap: 3px; }
.oft-c > b { font-size: 12px; }
.oft-c span { font-size: 10px; line-height: 1.3; color: #464852; }
.oft-c span i { display: block; font-style: normal; font-size: 8.5px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #9A9CA3; }
.oft-w { background: #F2FBD6; border-radius: 6px; padding: 3px 5px; }
.rdl { display: grid; grid-template-columns: 1fr 1fr; gap: 5px 12px; margin: 8px 0 10px; }
.rdl-r { display: flex; gap: 7px; align-items: flex-start; font-size: 11px; line-height: 1.35; border-bottom: 1px dashed #F0C9C9; padding: 4px 0; }
.rdl-r svg { flex-shrink: 0; margin-top: 1px; }
.ofc { position: relative; border: 1.5px dashed #9A9CA3; border-radius: 14px; padding: 16px 14px 12px; margin: 14px 0 12px; }
.ofc-in { border: 2px solid #15171C; border-radius: 16px; padding: 12px 14px; background: #fff; }
.ofc-h { display: flex; align-items: center; gap: 10px; padding-bottom: 8px; border-bottom: 1.5px solid #15171C; }
.ofc-h i { font-style: normal; width: 26px; height: 26px; border-radius: 50%; background: #C5F82A; border: 1.5px solid #15171C; display: grid; place-items: center; font-weight: 850; font-size: 13px; }
.ofc-h b { font-size: 16px; }
.ofc-g { display: grid; grid-template-columns: 1.35fr 1fr; gap: 14px; margin-top: 8px; }
.ofc-g p { margin: 4px 0; font-size: 11.5px; display: flex; gap: 7px; align-items: baseline; line-height: 1.35; }
.ofc-g p span { width: 18px; height: 18px; border-radius: 50%; background: #15171C; color: #C5F82A; font-size: 10px; font-weight: 800; display: grid; place-items: center; flex-shrink: 0; }
.ofc-g p b { min-width: 58px; }
.ofc-m { margin-top: 6px; background: #FFF4E0; border: 1.5px solid #E9A23B; border-radius: 8px; padding: 5px 9px; font-size: 11px; }
.ofc-k { display: block; font-size: 9.5px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #6A6C75; margin-bottom: 4px; }
.ofc-x p { font-size: 11px; }
.ofc-x .ofc-box { width: 11px; height: 11px; border-radius: 3px; background: #fff; border: 1.5px solid #15171C; }
.ofc-b { margin-top: 6px; text-align: right; font-size: 9.5px; font-weight: 700; color: #9A9CA3; }
.mtb { display: flex; flex-direction: column; gap: 5px; margin: 8px 0 12px; }
.mtb-r { display: grid; grid-template-columns: 1fr 1.2fr; gap: 10px; border-bottom: 1px dashed #D6D6CF; padding: 5px 0; font-size: 11px; line-height: 1.35; }
.mtb-q { font-weight: 700; }
.mtb-a { color: #2F6B1E; font-weight: 650; }
`;

const html = e.pages
  ? `<!doctype html><html><head><meta charset="utf-8"><style>${BASE}${THEME.editorial}${BLOCKS_CSS}${ENDS_CSS}</style></head><body>${await blocksBook()}</body></html>`
  : await (async () => {
    // legacy books: the chosen cover and the closing page too
    const qr = await QRCode.toString(SITE, { type: 'svg', margin: 0, color: { dark: '#15171C', light: '#FFFFFF' } });
    const ctx = { e, esc, logo: file('public/brand/logo.png'), meta: META, hero: HERO, course, qr, site: SITE };
    return `<!doctype html><html><head><meta charset="utf-8"><style>${BASE}${THEME[style]}${ENDS_CSS}</style></head><body>${COVER === 'classic' ? cover() : coverX(COVER, ctx)}${p2()}${p3()}${p4()}${p5()}${CLOSING === 'thanks' ? '' : closingX(CLOSING, ctx)}</body></html>`;
  })();

mkdirSync(join(ROOT, 'out'), { recursive: true });
const base = join(ROOT, 'out', process.env.EBOOK_OUT ?? `${slug}-ebook-${style}`);
writeFileSync(`${base}.html`, html);
const common = ['--no-sandbox', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars', '--virtual-time-budget=3000'];
execFileSync(chrome, [...common, `--print-to-pdf=${base}.pdf`, '--no-pdf-header-footer', pathToFileURL(`${base}.html`).href], { stdio: 'ignore' });
execFileSync('pdftoppm', ['-png', '-r', '110', `${base}.pdf`, `${base}-p`]);
const pages = execFileSync('pdfinfo', [`${base}.pdf`]).toString().match(/Pages:\s+(\d+)/)?.[1];
console.log(`✓ out/${slug}-ebook-${style}.pdf (${pages} pages) + page PNGs`);
