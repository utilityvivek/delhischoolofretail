// Counts a display value such as "₹92,000", "20%" or "2.1" up from zero,
// keeping its prefix, suffix, decimals and Indian digit grouping.
export function countUp(v: string, t: number) {
  if (t >= 1) return v;
  const m = v.match(/^([^\d]*)(\d[\d,]*(?:\.\d+)?)(.*)$/);
  if (!m) return v;
  const [, pre, num, post] = m;
  const n = parseFloat(num.replace(/,/g, ''));
  const dec = num.includes('.') ? num.split('.')[1].length : 0;
  const cur = n * Math.max(0, t);
  const s = num.includes(',') ? Math.round(cur).toLocaleString('en-IN') : cur.toFixed(dec);
  return pre + s + post;
}
