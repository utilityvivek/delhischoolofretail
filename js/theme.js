// Light or dark, set before the page is drawn so it never flashes.
// A choice made with the toggle wins; otherwise it follows the phone or computer.
// data-theme-toggle switches light/dark; data-theme-set="light|dark|auto" picks one.
(function () {
  var KEY = 'dsr-theme', root = document.documentElement, mq = matchMedia('(prefers-color-scheme: dark)'), choice = null;
  try { choice = localStorage.getItem(KEY); } catch (e) {}
  function apply() {
    var t = choice || (mq.matches ? 'dark' : 'light');
    root.dataset.theme = t;
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = t === 'dark' ? '#0E1013' : '#F6F6F2';
    document.querySelectorAll('[data-theme-toggle]').forEach(function (b) { b.setAttribute('aria-pressed', String(t === 'dark')); });
    document.querySelectorAll('[data-theme-set]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.themeSet === (choice || 'auto'))); });
  }
  apply();
  mq.addEventListener('change', apply);
  document.addEventListener('click', function (e) {
    var set = e.target.closest('[data-theme-set]');
    if (!set && !e.target.closest('[data-theme-toggle]')) return;
    choice = set ? (set.dataset.themeSet === 'auto' ? null : set.dataset.themeSet) : (root.dataset.theme === 'dark' ? 'light' : 'dark');
    try { choice ? localStorage.setItem(KEY, choice) : localStorage.removeItem(KEY); } catch (e) {}
    apply();
  });
})();

// A script that didn't arrive (weak signal, or the first minute after an update) leaves the
// page empty. Try once more by itself; at most once a minute, so it can never loop.
window.addEventListener('error', function (e) {
  // Only the page's own scripts, and only while it first loads: never while someone is using it
  if (!e.target || e.target.type !== 'module' || document.readyState === 'complete') return;
  try {
    if (Date.now() - (Number(sessionStorage.getItem('dsr-retry')) || 0) < 60000) return;
    sessionStorage.setItem('dsr-retry', Date.now());
  } catch (err) { return; }
  setTimeout(function () { location.reload(); }, 2000);
}, true);
