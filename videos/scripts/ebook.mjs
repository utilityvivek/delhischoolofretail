// Builds a 5-page mini ebook (A4) for a lesson from
// public/lessons/<slug>/ebook.json, in one of three designs, plus a PNG of
// every page.
//
//   npm run ebook -- <slug> [editorial|tag|workbook]   (editorial = owner's choice, default)
//   → out/<slug>-ebook-<style>.pdf, out/<slug>-ebook-<style>-p<n>.png
//
// Uses the same headless Chrome as the renders (REMOTION_BROWSER_EXECUTABLE).

import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { ROOT, lessonDir, readLesson } from './lib/lesson.mjs';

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
const N = 5;
// section labels; an ebook can override any of them with "labels" (e.g. a more formal register)
const LB = { s1: 'Shuruaat', why: 'Kyun zaroori hai?', terms: 'Kuch shabd, aasaan bhasha mein', s2: 'Kya karein', s2t: 'Teen kadam, har baar', say: 'Aise bolo', tip: 'Dhyaan rakho:',
  s3: 'Example', s3t: 'Ek hi customer, do tarike', bad: 'Pehli baar', good: 'Doosri baar', s4: 'Ready lines', s4t: 'Floor pe bolne ke liye 8 lines',
  s5: 'Practice', s5t: 'Ab khud karke dekho', role: 'Role-play (2 minute)', keep: 'Yaad rakhne layak', dont: 'Yeh mat bolo', care: 'Dhyaan rakho', check: 'Apni checklist', write: 'Likh kar socho', writeLines: 2, ...(e.labels ?? {}) };

const foot = (n) => `<footer><span>© Delhi School of Retail · delhischoolofretail.com</span><span>${esc(e.title)} · ${n}/${N}</span></footer>`;
const sec = (num, label, title) => `<div class="sec"><span class="num">${num}</span><span class="lbl">${esc(label)}</span></div><h2>${esc(title)}</h2>`;
const side = (label, n) => `<aside class="side"><img src="${file('public/brand/logo.png')}"><span class="vlabel">${esc(label)}</span><span class="pn">${n}</span></aside>`;

const cover = `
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

const p2 = `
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

const p3 = `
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
const p4 = `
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

const p5 = `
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

const html = `<!doctype html><html><head><meta charset="utf-8"><style>${BASE}${THEME[style]}</style></head><body>${cover}${p2}${p3}${p4}${p5}</body></html>`;

mkdirSync(join(ROOT, 'out'), { recursive: true });
const base = join(ROOT, 'out', `${slug}-ebook-${style}`);
writeFileSync(`${base}.html`, html);
const common = ['--no-sandbox', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars', '--virtual-time-budget=3000'];
execFileSync(chrome, [...common, `--print-to-pdf=${base}.pdf`, '--no-pdf-header-footer', pathToFileURL(`${base}.html`).href], { stdio: 'ignore' });
execFileSync('pdftoppm', ['-png', '-r', '110', `${base}.pdf`, `${base}-p`]);
const pages = execFileSync('pdfinfo', [`${base}.pdf`]).toString().match(/Pages:\s+(\d+)/)?.[1];
console.log(`✓ out/${slug}-ebook-${style}.pdf (${pages} pages) + page PNGs`);
