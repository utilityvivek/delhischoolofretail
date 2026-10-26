// PDF lessons as swipe cards: one page per screen, progress bars on top, tap,
// swipe or arrow keys to turn, and a "done" screen at the end. Pages are drawn
// with PDF.js (js/vendor/pdfjs, Apache-2.0), so nothing is downloaded or handed
// to another viewer. The PDF must come from this site or from a host that sends
// CORS headers (Bunny: Pull Zone → "Add CORS headers", with pdf in the list).
const LIB = '/js/vendor/pdfjs/';
let pdfjs = null;
async function lib() {
  if (!pdfjs) {
    pdfjs = await import(`${LIB}pdf.min.mjs`);
    pdfjs.GlobalWorkerOptions.workerSrc = `${LIB}pdf.worker.min.mjs`;
  }
  return pdfjs;
}

const MAX_PIXELS = 6e6; // per canvas, so low-end phones don't run out of memory
const icon = (d, s = 20) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
const PREV = icon('<path d="M15 6l-6 6 6 6"/>'), NEXT = icon('<path d="M9 6l6 6-6 6"/>');

let current = null; // the reader on screen, for the arrow keys
document.addEventListener('keydown', (e) => {
  if (!current || !document.contains(current.el) || e.target.closest?.('input, textarea, select, [contenteditable]')) return;
  if (e.key === 'ArrowRight') { e.preventDefault(); current.go(1); }
  if (e.key === 'ArrowLeft') { e.preventDefault(); current.go(-1); }
});

/**
 * el: an empty element to draw into.
 * opts: { url, title, done (already completed), doneLabel, xp, onDone, fallback(html) }
 */
export async function mountPdfReader(el, { url, title = 'PDF', done = false, doneLabel = 'Mark as done', xp = 0, onDone, fallback }) {
  el.innerHTML = `
    <div class="pdfr" tabindex="-1">
      <div class="pdfr-head">
        <div class="pdfr-bars" aria-hidden="true"></div>
        <div class="pdfr-row"><span class="pdfr-count" aria-live="polite">Opening the PDF…</span><span class="pdfr-hint">← → keys work too</span></div>
      </div>
      <div class="pdfr-body">
        <div class="pdfr-thumbs" aria-label="Pages"></div>
        <button class="pdfr-arrow prev" type="button" aria-label="Previous page" disabled>${PREV}</button>
        <div class="pdfr-stage"><div class="pdfr-spin" aria-hidden="true"></div></div>
        <button class="pdfr-arrow next" type="button" aria-label="Next page" disabled>${NEXT}</button>
      </div>
      <div class="pdfr-foot">
        <button class="pdfr-btn back" type="button" aria-label="Previous page" disabled>${PREV}</button>
        <button class="pdfr-btn go" type="button" disabled>Next page ${NEXT}</button>
      </div>
    </div>`;
  const $ = (s) => el.querySelector(s);
  const root = $('.pdfr'), stage = $('.pdfr-stage'), bars = $('.pdfr-bars'), count = $('.pdfr-count'), thumbs = $('.pdfr-thumbs');

  let doc;
  try {
    const { getDocument } = await lib();
    doc = await getDocument({ url, isEvalSupported: false, standardFontDataUrl: `${LIB}standard_fonts/` }).promise;
  } catch (err) {
    console.warn('[pdf-reader]', err);
    el.innerHTML = fallback ? fallback() : '';
    return null;
  }

  const total = doc.numPages;
  let page = 1;      // 1..total; total + 1 is the "done" screen
  let task = null, seq = 0;
  const segmented = total <= 20;
  bars.innerHTML = segmented ? Array.from({ length: total }, () => '<i></i>').join('') : '<b><i></i></b>';

  async function draw(n, dir) {
    const my = ++seq; // a newer turn wins over one still loading
    const p = await doc.getPage(n);
    if (my !== seq) return;
    const base = p.getViewport({ scale: 1 });
    const box = stage.getBoundingClientRect();
    const fit = Math.min(box.width / base.width, box.height / base.height) || 1;
    let ratio = Math.max(window.devicePixelRatio || 1, 2); // sharp enough to pinch-zoom a little
    if (base.width * base.height * (fit * ratio) ** 2 > MAX_PIXELS) ratio = Math.sqrt(MAX_PIXELS / (base.width * base.height)) / fit;
    const vp = p.getViewport({ scale: fit * ratio });
    const canvas = document.createElement('canvas');
    canvas.className = 'pdfr-page' + (dir ? (dir > 0 ? ' in-next' : ' in-prev') : '');
    canvas.width = Math.floor(vp.width); canvas.height = Math.floor(vp.height);
    canvas.style.width = `${Math.floor(vp.width / ratio)}px`; canvas.style.height = `${Math.floor(vp.height / ratio)}px`;
    canvas.setAttribute('role', 'img');
    canvas.setAttribute('aria-label', `${title}, page ${n} of ${total}`);
    task?.cancel();
    task = p.render({ canvasContext: canvas.getContext('2d'), viewport: vp });
    try { await task.promise; } catch (e) { if (e?.name === 'RenderingCancelledException') return; throw e; }
    if (my !== seq) return;
    stage.querySelectorAll('.pdfr-page, .pdfr-spin, .pdfr-done').forEach(x => x.remove());
    stage.appendChild(canvas);
    if (n < total) doc.getPage(n + 1); // fetch the next page early
  }

  function showDone() {
    stage.querySelectorAll('.pdfr-page, .pdfr-done').forEach(x => x.remove());
    const d = document.createElement('div');
    d.className = 'pdfr-done';
    d.innerHTML = `
      <div class="pdfr-tick">${icon('<path d="M5 12.5l4.5 4.5L19 7"/>', 38)}</div>
      <b>${done ? 'You’ve read this before' : 'Handout done!'}</b>
      <p>${total} page${total === 1 ? '' : 's'} read.</p>
      ${!done && xp ? `<span class="pdfr-xp">+${xp} XP</span>` : ''}
      <div class="pdfr-done-actions">
        ${onDone ? `<button class="btn btn-accent btn-lg" type="button" data-act="done">${doneLabel} ${NEXT}</button>` : ''}
        <button class="btn btn-lg pdfr-again" type="button" data-act="again">Read it again</button>
      </div>`;
    d.querySelector('[data-act="again"]').addEventListener('click', () => go(1 - page));
    d.querySelector('[data-act="done"]')?.addEventListener('click', (e) => { e.currentTarget.disabled = true; onDone(); });
    stage.appendChild(d);
  }

  function paint() {
    const onDoneScreen = page > total;
    if (segmented) bars.querySelectorAll('i').forEach((b, i) => b.classList.toggle('on', i < page));
    else bars.querySelector('i').style.width = `${Math.min(page, total) / total * 100}%`;
    count.textContent = onDoneScreen ? `${title} · done` : `${title} · ${page} / ${total}`;
    root.querySelectorAll('.prev, .back').forEach(b => { b.disabled = page <= 1; });
    root.querySelectorAll('.next, .go').forEach(b => { b.disabled = onDoneScreen; });
    $('.go').innerHTML = page === total ? `Finish ${NEXT}` : `Next page ${NEXT}`;
    thumbs.querySelectorAll('button').forEach((t, i) => t.setAttribute('aria-current', String(i + 1 === page)));
    const t = thumbs.querySelector('[aria-current="true"]');
    if (t) thumbs.scrollTop = t.offsetTop - (thumbs.clientHeight - t.offsetHeight) / 2;
  }

  async function go(step) {
    const to = Math.max(1, Math.min(total + 1, page + step));
    if (to === page) return;
    page = to;
    paint();
    if (page > total) { seq++; showDone(); return; }
    try { await draw(page, step); } catch (e) { console.warn('[pdf-reader]', e); count.textContent = `${title} · page ${page} couldn’t be shown`; }
  }

  // Tap the left third to go back, anywhere else to go on; swipe either way
  let start = null, pointers = 0;
  stage.addEventListener('pointerdown', (e) => { pointers++; if (pointers === 1 && !e.target.closest('.pdfr-done')) start = { x: e.clientX, y: e.clientY }; else start = null; });
  stage.addEventListener('pointercancel', () => { pointers = 0; start = null; });
  stage.addEventListener('pointerup', (e) => {
    pointers = Math.max(0, pointers - 1);
    if (!start) return;
    const dx = e.clientX - start.x, dy = e.clientY - start.y;
    start = null;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) go(dx < 0 ? 1 : -1);
    else if (Math.abs(dx) < 10 && Math.abs(dy) < 10) {
      const r = stage.getBoundingClientRect();
      go(e.clientX - r.left < r.width / 3 ? -1 : 1);
    }
  });
  root.querySelectorAll('.prev, .back').forEach(b => b.addEventListener('click', () => go(-1)));
  root.querySelectorAll('.next, .go').forEach(b => b.addEventListener('click', () => go(1)));

  // Redraw at the new size after rotating the phone or entering full screen
  let resizeTimer, size = '';
  new ResizeObserver(([e]) => {
    const now = `${Math.round(e.contentRect.width)}x${Math.round(e.contentRect.height)}`;
    if (now === size) return;
    const first = !size; size = now;
    if (first) return;
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => { if (page <= total && document.contains(el)) draw(page, 0).catch(() => {}); }, 150);
  }).observe(stage);

  current = { el, go };
  paint();
  await draw(1, 0);

  // Small page pictures down the side on wide screens
  if (getComputedStyle(thumbs).display !== 'none') {
    for (let n = 1; n <= Math.min(total, 60); n++) {
      if (!document.contains(el)) break;
      const p = await doc.getPage(n);
      const vp = p.getViewport({ scale: 1 });
      const sc = 120 / vp.width;
      const c = document.createElement('canvas');
      c.width = 120; c.height = Math.round(vp.height * sc);
      await p.render({ canvasContext: c.getContext('2d'), viewport: p.getViewport({ scale: sc }) }).promise;
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', `Page ${n}`);
      b.setAttribute('aria-current', String(n === page));
      b.innerHTML = `<span>${n}</span>`;
      b.appendChild(c);
      b.addEventListener('click', () => go(n - page));
      thumbs.appendChild(b);
    }
  }
  return { go, total };
}
