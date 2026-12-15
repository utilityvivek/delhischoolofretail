// Direct uploads for instructors.
//  - Videos go straight from the browser to Mux, to a one-time upload address
//    from /api/upload/video (keys stay on the server).
//  - Images and PDFs go through /api/upload/file (images to R2, PDFs to Bunny Storage).
// Usage in markup:
//   <input id="x"> <div data-upload="video|pdf|image" data-target="x"
//        data-title-from="lf-title" data-duration-target="lf-duration"></div>
import { auth } from './firebase.js?v=20261016-a';
import { toast } from './util.js?v=20261027-a';

// Mux takes a file in pieces that are a multiple of 256 KB
const CHUNK = 32 * 256 * 1024;  // 8 MB

const ACCEPT = {
  video: 'video/*',
  pdf: 'application/pdf',
  image: 'image/jpeg,image/png,image/webp'
};
const LIMIT_MB = { video: 4096, pdf: 50, image: 10 };

async function idToken() {
  if (!auth.currentUser) throw new Error('Sign in again to upload');
  return auth.currentUser.getIdToken();
}

async function apiError(res) {
  const body = await res.json().catch(() => ({}));
  if (res.status === 404) return new Error('Uploads are not set up on the server yet');
  return new Error(body.error || `Upload failed (${res.status})`);
}

function xhr(method, url, { headers = {}, body, onProgress } = {}) {
  return new Promise((resolve, reject) => {
    const r = new XMLHttpRequest();
    r.open(method, url);
    Object.entries(headers).forEach(([k, v]) => r.setRequestHeader(k, v));
    if (onProgress) r.upload.onprogress = (e) => e.lengthComputable && onProgress(e.loaded);
    r.onload = () => resolve(r);
    r.onerror = () => reject(new Error('Network error during upload'));
    r.send(body);
  });
}

const wait = (ms) => new Promise(res => setTimeout(res, ms));

/** Upload a video to Mux. Returns { url, key } (the key proves who uploaded it, to play and delete it). */
export async function uploadVideo(file, title, onProgress) {
  if (!file.size) throw new Error('That video file is empty');
  const res = await fetch('/api/upload/video', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${await idToken()}` },
    body: JSON.stringify({ title })
  });
  if (!res.ok) throw await apiError(res);
  const { uploadId, uploadUrl } = await res.json();

  // 1. Send the file in pieces; a piece that fails on a bad connection is sent again
  let offset = 0;
  let failures = 0;
  while (offset < file.size) {
    const chunk = file.slice(offset, offset + CHUNK);
    const end = offset + chunk.size - 1;
    let r = null;
    try {
      r = await xhr('PUT', uploadUrl, {
        headers: { 'Content-Type': file.type || 'video/mp4', 'Content-Range': `bytes ${offset}-${end}/${file.size}` },
        body: chunk,
        onProgress: (loaded) => onProgress?.((offset + loaded) / file.size)
      });
    } catch (err) {
      r = null;  // network error: try this piece again
    }
    if (r && [200, 201, 202, 204, 308].includes(r.status)) {
      // 308 means "send the next piece"; its Range header says how much arrived
      const got = r.status === 308 && (r.getResponseHeader('Range') || '').match(/bytes=\d+-(\d+)/);
      offset = got ? Math.min(Number(got[1]) + 1, end + 1) : end + 1;
      failures = 0;
      continue;
    }
    const retriable = !r || r.status === 408 || r.status === 429 || r.status >= 500;
    if (!retriable || ++failures > 4) throw new Error(r ? `Mux refused the upload (${r.status})` : 'Network error during upload');
    await wait(1500 * failures);
  }
  onProgress?.(1);

  // 2. Mux makes the video's link a few seconds after the last piece arrives
  for (let i = 0; i < 30; i++) {
    const r = await fetch(`/api/upload/video?id=${encodeURIComponent(uploadId)}`, { headers: { Authorization: `Bearer ${await idToken()}` } });
    if (!r.ok) throw await apiError(r);
    const body = await r.json();
    if (body.ready) return { url: body.url, key: body.key || '' };
    await wait(2000);
  }
  throw new Error('Mux has the video but has not confirmed it yet. Upload it again in a few minutes.');
}

const isMux = (url) => /^https:\/\/(player|stream)\.mux\.com\//.test(url || '');

/** Open an uploaded Mux video in a new tab with a short-lived pass (Mux videos don't play without one). */
async function previewVideo(url, key) {
  const tab = window.open('', '_blank');  // open now, before the await, so it isn't blocked as a pop-up
  if (tab) tab.opener = null;
  try {
    const res = await fetch('/api/media/video-token', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${await idToken()}` },
      body: JSON.stringify({ url, key })
    });
    if (!res.ok) throw await apiError(res);
    const { src } = await res.json();
    if (tab) tab.location.href = src;
    else window.open(src, '_blank', 'noopener');
  } catch (err) {
    tab?.close();
    toast(err.message, 'error');
  }
}

/** Upload an image (to R2) or a PDF (to Bunny Storage). Returns its public URL. */
export async function uploadFile(file, kind, onProgress) {
  const r = await xhr('POST', `/api/upload/file?kind=${kind}&name=${encodeURIComponent(file.name)}`, {
    headers: { 'Content-Type': file.type, Authorization: `Bearer ${await idToken()}` },
    body: file,
    onProgress: (loaded) => onProgress?.(loaded / file.size)
  });
  let body = {};
  try { body = JSON.parse(r.responseText); } catch {}
  if (r.status === 404) throw new Error('Uploads are not set up on the server yet');
  if (r.status !== 200) throw new Error(body.error || `Upload failed (${r.status})`);
  onProgress?.(1);
  return body.url;
}

/** Read a local video's length in whole minutes (rounded up), or null. */
function videoMinutes(file) {
  return new Promise((resolve) => {
    const v = document.createElement('video');
    v.preload = 'metadata';
    v.onloadedmetadata = () => { URL.revokeObjectURL(v.src); resolve(v.duration ? Math.max(1, Math.ceil(v.duration / 60)) : null); };
    v.onerror = () => resolve(null);
    v.src = URL.createObjectURL(file);
  });
}

/** Delete an uploaded video or file. Throws on failure. */
export async function deleteMedia(url, key = '') {
  if (!url) return;
  const res = await fetch('/api/upload/delete', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${await idToken()}` },
    body: JSON.stringify({ url, key })
  });
  if (!res.ok) throw await apiError(res);
}

/** Best-effort delete for clean-up paths (lesson or course deleted). */
export function deleteMediaQuietly(url, key) {
  return deleteMedia(url, key).catch(err => console.warn('[upload] could not delete', url, err.message));
}

// Each slot remembers the file that is saved in the database. Saved files the
// instructor removes or replaces are deleted from storage only once the change is
// saved, so leaving without saving never breaks a lesson.
const slots = new Set();

function slotsIn(root) {
  const el = typeof root === 'string' ? document.getElementById(root) : root;
  return [...slots].filter(s => {
    if (!s.slot.isConnected) { slots.delete(s); return false; }
    return el?.contains(s.slot);
  });
}

/** Call after a form is saved: deletes the media it replaced and marks its current files as saved. */
export function commitMediaChanges(root = document) {
  slotsIn(root).forEach((s) => {
    s.pending.forEach(({ url, key }) => deleteMediaQuietly(url, key));
    s.pending = [];
    s.savedUrl = s.target.value;
  });
}

/** Call before throwing a form away unsaved: deletes uploads in it that were never saved. */
export function discardMediaChanges(root = document) {
  slotsIn(root).forEach((s) => {
    if (s.target.value && s.target.value !== s.savedUrl) deleteMediaQuietly(s.target.value, s.target.dataset.key);
    slots.delete(s);
  });
}

const NOUN = { video: 'video', pdf: 'PDF', image: 'image' };

function fileLabel(kind, url) {
  if (kind === 'video') return 'Video uploaded';
  const last = decodeURIComponent((url.split('?')[0].split('/').pop() || '')).replace(/^\d{10,}-/, '');
  return last || (kind === 'pdf' ? 'PDF uploaded' : 'Image uploaded');
}

/** Render upload controls into every [data-upload] slot inside root. Safe to call repeatedly. */
export function mountUploaders(root = document) {
  root.querySelectorAll('[data-upload]:not([data-mounted])').forEach((slot) => {
    const target = document.getElementById(slot.dataset.target);
    if (!target) return;
    slot.dataset.mounted = '1';
    const kind = slot.dataset.upload;
    const state = { slot, target, savedUrl: target.value, pending: [] };
    slots.add(state);
    slot.classList.add('uploader');

    let busy = false;

    const setValue = (url, key = '') => {
      target.value = url;
      target.dataset.key = key;
      target.dispatchEvent(new Event('input', { bubbles: true }));
      draw();
    };

    // Old file is going away: delete now if it was never saved, otherwise after Save
    const retire = async (url, key) => {
      if (!url) return;
      if (url === state.savedUrl) state.pending.push({ url, key });
      else await deleteMedia(url, key);
    };

    function draw(statusText = '') {
      const url = target.value;
      const picker = (label, cls) => `
        <label class="btn ${cls} btn-sm uploader-btn">
          <input type="file" accept="${ACCEPT[kind]}" hidden />
          <span>${label}</span>
        </label>`;
      const thumb = kind === 'image' && url
        ? `<img class="uploader-thumb" src="${url.replace(/"/g, '&quot;')}" alt="" />`
        : `<span class="uploader-icon">${kind === 'video' ? '▶' : kind === 'pdf' ? 'PDF' : ''}</span>`;
      slot.innerHTML = url
        ? `<div class="uploader-file">
             ${thumb}
             <div class="uploader-meta">
               <strong></strong>
               <a href="${url.replace(/"/g, '&quot;')}" target="_blank" rel="noopener">Preview</a>
             </div>
             <div class="uploader-actions">
               ${picker('Replace', 'btn-light')}
               <button type="button" class="btn btn-light btn-sm uploader-delete">Delete</button>
             </div>
           </div>
           <div class="uploader-progress" hidden><span></span></div>
           <span class="uploader-status" role="status"></span>`
        : `${picker(`Upload ${NOUN[kind]}`, 'btn-dark')}
           <div class="uploader-progress" hidden><span></span></div>
           <span class="uploader-status" role="status"></span>`;
      const preview = slot.querySelector('.uploader-meta a');
      if (preview && isMux(url)) preview.addEventListener('click', (e) => { e.preventDefault(); previewVideo(url, target.dataset.key || ''); });
      const name = slot.querySelector('.uploader-meta strong');
      if (name) name.textContent = fileLabel(kind, url);
      slot.querySelector('.uploader-status').textContent = statusText;
      slot.querySelector('input[type=file]').addEventListener('change', onPick);
      slot.querySelector('.uploader-delete')?.addEventListener('click', onDelete);
    }

    async function onDelete() {
      if (busy) return;
      const url = target.value;
      const key = target.dataset.key || '';
      const wasSaved = url === state.savedUrl;
      if (!confirm(`Delete this ${NOUN[kind]}?${wasSaved ? ' It will be removed for good when you save.' : ''}`)) return;
      busy = true;
      slot.classList.add('is-busy');
      try {
        await retire(url, key);
        setValue('');
        draw(wasSaved ? `Removed. Upload a new ${NOUN[kind]} or save to confirm.` : `${NOUN[kind][0].toUpperCase() + NOUN[kind].slice(1)} deleted`);
      } catch (err) {
        toast(err.message, 'error');
      } finally {
        busy = false;
        slot.classList.remove('is-busy');
      }
    }

    async function onPick(e) {
      const input = e.target;
      const file = input.files?.[0];
      input.value = '';
      if (!file || busy) return;
      if (file.size > LIMIT_MB[kind] * 1024 * 1024) {
        toast(`That file is over ${LIMIT_MB[kind] >= 1024 ? LIMIT_MB[kind] / 1024 + ' GB' : LIMIT_MB[kind] + ' MB'}`, 'error');
        return;
      }
      const previous = { url: target.value, key: target.dataset.key || '' };
      const bar = slot.querySelector('.uploader-progress');
      const fill = bar.querySelector('span');
      const status = slot.querySelector('.uploader-status');
      const setProgress = (p) => {
        fill.style.width = `${Math.round(p * 100)}%`;
        status.textContent = p < 1 ? `Uploading ${file.name}: ${Math.round(p * 100)}%` : 'Finishing…';
      };

      busy = true;
      slot.classList.add('is-busy');
      bar.hidden = false;
      setProgress(0);

      // Warn before leaving mid-upload
      const guard = (ev) => { ev.preventDefault(); ev.returnValue = ''; };
      window.addEventListener('beforeunload', guard);

      try {
        let done;
        if (kind === 'video') {
          const titleEl = document.getElementById(slot.dataset.titleFrom || '');
          const title = titleEl?.value.trim() || file.name.replace(/\.[^.]+$/, '');
          const [uploaded, minutes] = await Promise.all([uploadVideo(file, title, setProgress), videoMinutes(file)]);
          done = uploaded;
          const dur = document.getElementById(slot.dataset.durationTarget || '');
          if (dur && minutes) dur.value = minutes;
        } else {
          done = { url: await uploadFile(file, kind, setProgress), key: '' };
        }
        await retire(previous.url, previous.key).catch(err => console.warn('[upload] old file kept', err.message));
        busy = false;
        setValue(done.url, done.key);
        draw(kind === 'video' ? 'Uploaded. Mux is getting the video ready; it will play in a few minutes.' : '');
        toast('Upload complete', 'success');
      } catch (err) {
        console.error('[upload]', err);
        busy = false;
        draw(err.message);
        toast(err.message, 'error');
      } finally {
        window.removeEventListener('beforeunload', guard);
        slot.classList.remove('is-busy');
      }
    }

    draw();
  });
}
