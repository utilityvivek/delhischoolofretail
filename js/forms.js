// Sends the site's forms to our server (/api/lead), which saves them for the
// team. Before the server is set up, the person's email app opens instead
// with everything filled in, so no message is lost.
import { toast } from './util.js?v=20261222-b';

/**
 * POST one form. Returns { ok } or { notConfigured: true }; throws with a readable message.
 * user: the signed-in Firebase user on app pages (adds their account); none on the public website.
 */
export async function sendLead(type, data, user = null) {
  const headers = { 'Content-Type': 'application/json' };
  if (user) headers.Authorization = `Bearer ${await user.getIdToken()}`;
  let res;
  try {
    res = await fetch('/api/lead', { method: 'POST', headers, body: JSON.stringify({ ...data, type, page: location.pathname }) });
  } catch {
    throw new Error('No connection. Check your internet and try again.');
  }
  const body = await res.json().catch(() => null);
  if ((res.status === 503 && body?.error === 'not-configured') || (!body && [404, 405, 501].includes(res.status))) return { notConfigured: true };
  if (!res.ok) throw new Error(body?.error || `Something went wrong (${res.status})`);
  return body;
}

/** Read a form: named inputs, plus [data-field] inputs collected into `fields` (ticked boxes joined). */
export function readForm(form) {
  const val = (n) => form.elements[n]?.value?.trim?.() || '';
  const fields = {};
  form.querySelectorAll('[data-field]').forEach(el => {
    const k = el.dataset.field;
    if (el.type === 'checkbox' || el.type === 'radio') {
      if (!el.checked) return;
      fields[k] = fields[k] ? `${fields[k]}, ${el.value}` : el.value;
    } else if (el.value.trim()) fields[k] = el.value.trim();
  });
  return {
    name: val('name'), email: val('email'), phone: val('phone'), company: val('company'),
    message: val('message'), website: val('website'),
    consent: !!form.elements.consent?.checked,
    fields
  };
}

function mailtoFor(to, subject, data) {
  const lines = [
    data.name && `Name: ${data.name}`, data.email && `Email: ${data.email}`, data.phone && `Phone: ${data.phone}`,
    data.company && `Organisation: ${data.company}`,
    ...Object.entries(data.fields || {}).map(([k, v]) => `${k}: ${v}`),
    '', data.message
  ].filter(l => l !== undefined && l !== '' && l !== false);
  return `mailto:${to}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join('\n'))}`;
}

/**
 * Wire a form: validate, send, then swap in the thank-you block
 * (the element named by data-done, or the form's next sibling .form-done).
 * options: { type, mailto, subject, before(data) -> data | throws }
 */
export function wireLeadForm(form, { type, mailto, subject, before } = {}) {
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (!form.reportValidity()) return;
    let data = readForm(form);
    try { if (before) data = before(data) || data; } catch (err) { toast(err.message, 'error'); return; }
    const btn = form.querySelector('button[type="submit"]');
    const label = btn?.innerHTML;
    if (btn) { btn.disabled = true; btn.innerHTML = '<span class="spinner" style="width:16px;height:16px;border-width:2px"></span> Sending'; }
    try {
      const r = await sendLead(type, data);
      if (r.notConfigured) {
        location.href = mailtoFor(mailto, subject || 'Message from delhischoolofretail.com', data);
        toast('Opening your email app to send this', 'info');
        return;
      }
      const done = document.getElementById(form.dataset.done || '') || form.parentElement.querySelector('.form-done');
      form.hidden = true;
      if (done) { done.hidden = false; done.focus?.(); }
      else toast('Sent. We’ll get back to you soon.', 'success');
    } catch (err) {
      toast(err.message, 'error');
    } finally {
      if (btn) { btn.disabled = false; btn.innerHTML = label; }
    }
  });
}
