// Builds a shareable one-page PDF (A4) for a lesson from
// public/lessons/<slug>/pdf.json, in the site's brand, plus a PNG preview
// sized for WhatsApp.
//
//   npm run pdf -- <slug>   → out/<slug>.pdf and out/<slug>-pdf-preview.png
//
// Uses the same headless Chrome as the renders (REMOTION_BROWSER_EXECUTABLE).

import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { ROOT, lessonDir, readLesson } from './lib/lesson.mjs';

const slug = process.argv[2];
if (!slug) {
  console.error('usage: npm run pdf -- <slug>');
  process.exit(1);
}
const chrome = process.env.REMOTION_BROWSER_EXECUTABLE;
if (!chrome) {
  console.error('Set REMOTION_BROWSER_EXECUTABLE to a Chrome/Chromium binary (see README).');
  process.exit(1);
}
const lesson = readLesson(slug);
const spec = JSON.parse(readFileSync(join(lessonDir(slug), 'pdf.json'), 'utf8'));

// Reuse the video's line icons so the PDF matches the lesson.
const iconSrc = readFileSync(join(ROOT, 'src/components/Icon.tsx'), 'utf8');
const PATHS = Function(`return ${iconSrc.slice(iconSrc.indexOf('const PATHS = ') + 14, iconSrc.indexOf(' as const;'))}`)();
const icon = (name, color = '#15171C') =>
  `<svg viewBox="0 0 24 24" width="22" height="22" fill="none">${(PATHS[name] ?? PATHS.check)
    .map((d) => `<path d="${d}" stroke="${color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>`).join('')}</svg>`;
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const file = (p) => pathToFileURL(join(ROOT, p)).href;

const columns = spec.columns.map((c) => `
  <section class="tag ${c.tone === 'lime' ? 'lime' : 'ink'}">
    <span class="hole"></span>
    <div class="head">${esc(c.head)}</div>
    <ul class="signals">${c.items.map((it) => `<li><span class="ic">${icon(it.icon)}</span><span>${esc(it.text)}</span></li>`).join('')}</ul>
    <div class="do">
      <div class="do-title">${esc(c.doTitle)}</div>
      ${c.do.map((d) => `<div class="do-item">${esc(d)}</div>`).join('')}
    </div>
  </section>`).join('');

const html = `<!doctype html><html><head><meta charset="utf-8">
<style>
@font-face { font-family: 'Bricolage Grotesque'; src: url('${file('public/fonts/BricolageGrotesque.ttf')}'); font-weight: 200 800; }
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 210mm; height: 297mm; }
body { font-family: 'Bricolage Grotesque', sans-serif; background: #F6F6F2; color: #15171C; padding: 13mm 15mm 10mm; overflow: hidden; display: flex; flex-direction: column; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.top { display: flex; align-items: center; justify-content: space-between; }
.brand { display: flex; align-items: center; gap: 12px; }
.brand img { width: 46px; height: 46px; }
.brand b { font-size: 17px; font-weight: 720; letter-spacing: -0.02em; display: block; }
.cat { display: inline-flex; align-items: center; gap: 6px; background: #C5F82A; border-radius: 6px; padding: 2px 9px 2px 6px; font-size: 12px; font-weight: 650; margin-top: 3px; }
.cat i { width: 7px; height: 7px; border-radius: 50%; background: #F6F6F2; box-shadow: inset 0 0 0 1px rgba(21,23,28,.25); }
.kind { font-size: 12px; font-weight: 650; letter-spacing: .14em; text-transform: uppercase; color: #6A6C75; }
h1 { font-size: 40px; line-height: 1.04; letter-spacing: -0.035em; font-weight: 760; margin-top: 8mm; font-variation-settings: "opsz" 96; }
.sub { font-size: 16px; color: #464852; margin-top: 8px; line-height: 1.4; max-width: 150mm; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 7mm; margin-top: 7mm; }
.tag { position: relative; background: #fff; border: 1.5px solid #D6D6CF; border-radius: 16px; overflow: hidden; display: flex; flex-direction: column; }
.tag .head { padding: 12px 16px 12px 40px; font-size: 17px; font-weight: 700; }
.tag.lime .head { background: #C5F82A; }
.tag.ink .head { background: #15171C; color: #fff; }
.tag .hole { position: absolute; left: 14px; top: 15px; width: 14px; height: 14px; border-radius: 50%; background: #F6F6F2; box-shadow: inset 0 0 0 1.5px rgba(21,23,28,.2); z-index: 1; }
.tag.ink .hole { box-shadow: inset 0 0 0 1.5px rgba(255,255,255,.35); }
.signals { list-style: none; padding: 10px 16px 4px; }
.signals li { display: flex; align-items: center; gap: 11px; padding: 6px 0; font-size: 14.5px; font-weight: 560; line-height: 1.3; border-bottom: 1px solid #EEEEE8; }
.signals li:last-child { border-bottom: 0; }
.ic { width: 36px; height: 36px; flex-shrink: 0; border-radius: 10px; border: 1.5px solid #D6D6CF; display: grid; place-items: center; }
.do { margin: 6px 16px 16px; padding-top: 12px; border-top: 1.5px dashed #D6D6CF; }
.do-title { font-size: 11.5px; font-weight: 650; letter-spacing: .12em; text-transform: uppercase; color: #6A6C75; margin-bottom: 6px; }
.do-item { font-size: 14px; font-weight: 600; line-height: 1.35; padding: 4px 0 4px 14px; position: relative; }
.do-item::before { content: ''; position: absolute; left: 0; top: 11px; width: 6px; height: 6px; border-radius: 50%; background: #15171C; }
.rule { margin-top: 6mm; background: #15171C; color: #fff; border-radius: 16px; padding: 18px 22px; display: flex; align-items: center; justify-content: space-between; gap: 16px; }
.rule b { font-size: 24px; letter-spacing: -0.02em; font-weight: 720; }
.rule b em { font-style: normal; background: #C5F82A; color: #15171C; padding: 0 6px; border-radius: 6px; }
.rule span { font-size: 15px; color: #C9CBD2; }
.steps { margin-top: 6mm; }
.steps h2 { font-size: 12px; font-weight: 650; letter-spacing: .14em; text-transform: uppercase; color: #6A6C75; margin-bottom: 10px; }
.steps .row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5mm; }
.step { background: #fff; border: 1.5px solid #D6D6CF; border-radius: 14px; padding: 14px 16px; }
.step .n { width: 30px; height: 30px; border-radius: 9px; background: #15171C; color: #C5F82A; font-weight: 760; font-size: 15px; display: grid; place-items: center; margin-bottom: 10px; }
.step b { display: block; font-size: 16px; font-weight: 700; letter-spacing: -0.01em; }
.step p { font-size: 13px; color: #464852; line-height: 1.4; margin-top: 4px; }
.foot { margin-top: auto; display: flex; justify-content: space-between; align-items: flex-end; font-size: 12px; color: #6A6C75; padding-top: 5mm; }
.share { font-size: 13px; font-weight: 650; color: #15171C; }
</style></head><body>
<div class="top">
  <div class="brand"><img src="${file('public/brand/logo.png')}"><div><b>Delhi School of Retail</b><span class="cat"><i></i>${esc(lesson.course)}</span></div></div>
  <div class="kind">${esc(spec.kind)}</div>
</div>
<h1>${esc(spec.title)}</h1>
<p class="sub">${esc(spec.subtitle)}</p>
<div class="cols">${columns}</div>
<div class="rule"><b>${spec.ruleHighlight ? esc(spec.rule).replace(new RegExp('(' + spec.ruleHighlight.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'i'), '<em>$1</em>') : esc(spec.rule)}</b><span>${esc(spec.ruleSub)}</span></div>
${spec.steps ? `<div class="steps"><h2>${esc(spec.steps.title)}</h2><div class="row">${spec.steps.items.map(([t, d], i) => `<div class="step"><div class="n">${i + 1}</div><b>${esc(t)}</b><p>${esc(d)}</p></div>`).join('')}</div></div>` : ''}
<div class="foot">
  <div>© Delhi School of Retail · delhischoolofretail.com<br>${esc(spec.lesson ?? lesson.title)}</div>
  <div class="share">Apni team ke saath share karein</div>
</div>
</body></html>`;

mkdirSync(join(ROOT, 'out'), { recursive: true });
const htmlPath = join(ROOT, 'out', `${slug}-pdf.html`);
writeFileSync(htmlPath, html);
const pdf = join(ROOT, 'out', `${slug}.pdf`);
const png = join(ROOT, 'out', `${slug}-pdf-preview.png`);
const common = ['--no-sandbox', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars', '--virtual-time-budget=3000'];
execFileSync(chrome, [...common, `--print-to-pdf=${pdf}`, '--no-pdf-header-footer', pathToFileURL(htmlPath).href], { stdio: 'ignore' });
// A4 at 96 dpi is 794×1123; render at 2x for a crisp phone preview
execFileSync(chrome, [...common, '--force-device-scale-factor=2', '--window-size=794,1123', `--screenshot=${png}`, pathToFileURL(htmlPath).href], { stdio: 'ignore' });
console.log(`✓ out/${slug}.pdf\n✓ out/${slug}-pdf-preview.png`);
