// Direct uploads for instructors.
//  - Videos go straight from the browser to Mux, using a one-time address
//    from /api/upload/video (keys stay on the server).
//  - Images and PDFs go through /api/upload/file into Cloudflare R2.
// Usage in markup:
//   <input id="x"> <div data-upload="video|pdf|image" data-target="x"
//        data-title-from="lf-title" data-duration-target="lf-duration"></div>
import { auth } from './firebase.js?v=20261016-a';
import { toast, icon } from './util.js?v=20261226-a';
import { isMux, mountVideo } from './video.js?v=20261223-b';

const CHUNK = 8 * 1024 * 1024;  // Mux needs a multiple of 256 KB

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

async function videoApi(body) {
  const res = await fetch('/api/upload/video', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${await idToken()}` },
    body: JSON.stringify(body)
  });
  if (!res.ok) throw await apiError(res);
  return res.json();
}

/** Upload a video to Mux. Returns "mux:<asset ID>", which is what the lesson stores. */
export async function uploadVideo(file, title, onProgress) {
  const { uploadId, uploadUrl } = await videoApi({ title });

  // Send the file in chunks; a chunk that fails is sent again
  let offset = 0;
  let failures = 0;
  while (offset < file.size) {
    const chunk = file.slice(offset, offset + CHUNK);
    const end = offset + chunk.size;
    try {
      const r = await xhr('PUT', uploadUrl, {
        headers: { 'Content-Type': file.type || 'video/mp4', 'Content-Range': `bytes ${offset}-${end - 1}/${file.size}` },
        body: chunk,
        onProgress: (loaded) => onProgress?.(Math.min(offset + loaded, file.size) / file.size)
      });
      // 308: "got it, send the next one". Its Range header says how much arrived.
      if (r.status !== 308 && !(r.status >= 200 && r.status < 300)) throw new Error(`Mux refused the upload (${r.status})`);
      const got = r.status === 308 && /bytes=0-(\d+)/.exec(r.getResponseHeader('Range') || '');
      const next = got ? Math.min(Number(got[1]) + 1, end) : end;
      if (next <= offset) throw new Error('The upload stopped partway');
      offset = next;
      failures = 0;
    } catch (err) {
      if (++failures > 4) throw err;
      await wait(1500 * failures);
    }
  }
  onProgress?.(1);

  // The file is sent: ask for the video's ID, which Mux makes within seconds
  for (let i = 0; i < 30; i++) {
    const { url } = await videoApi({ uploadId });
    if (url) return url;
    await wait(2000);
  }
  throw new Error('Mux is taking too long to accept the video. Try uploading it again.');
}

/** Upload an image or PDF. Returns its public URL. */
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
export async function deleteMedia(url) {
  if (!url) return;
  const res = await fetch('/api/upload/delete', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${await idToken()}` },
    body: JSON.stringify({ url })
  });
  if (!res.ok) throw await apiError(res);
}

/** Best-effort delete for clean-up paths (lesson or course deleted). */
export function deleteMediaQuietly(url) {
  return deleteMedia(url).catch(err => console.warn('[upload] could not delete', url, err.message));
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
    s.pending.forEach(url => deleteMediaQuietly(url));
    s.pending = [];
    s.savedUrl = s.target.value;
  });
}

/** Call before throwing a form away unsaved: deletes uploads in it that were never saved. */
export function discardMediaChanges(root = document) {
  slotsIn(root).forEach((s) => {
    if (s.target.value && s.target.value !== s.savedUrl) deleteMediaQuietly(s.target.value);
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

    const setValue = (url) => {
      target.value = url;
      target.dispatchEvent(new Event('input', { bubbles: true }));
      draw();
    };

    // Old file is going away: delete now if it was never saved, otherwise after Save
    const retire = async (url) => {
      if (!url) return;
      if (url === state.savedUrl) state.pending.push(url);
      else await deleteMedia(url);
    };

    function draw(statusText = '') {
      const url = target.value;
      const input = `<input type="file" accept="${ACCEPT[kind]}" class="sr-only" />`;
      const picker = (label, cls) => `<label class="btn ${cls} btn-sm uploader-btn">${input}<span>${label}</span></label>`;
      // data-hint: the big "choose a file" area, with what is allowed. data-keep: no Delete, only Replace.
      const drop = `<label class="uploader-btn uploader-drop">${input}<i>${icon('upload', 24)}</i><b>Choose a ${NOUN[kind]}</b><small>${slot.dataset.hint || ''}</small></label>`;
      const thumb = kind === 'image' && url
        ? `<img class="uploader-thumb" src="${url.replace(/"/g, '&quot;')}" alt="" />`
        : `<span class="uploader-icon">${icon(kind === 'video' ? 'play' : 'doc', 22)}</span>`;
      slot.innerHTML = url
        ? `<div class="uploader-file">
             ${thumb}
             <div class="uploader-meta">
               <strong></strong>
               <a href="${isMux(url) ? '#' : url.replace(/"/g, '&quot;')}" target="_blank" rel="noopener">Preview</a>
             </div>
             <div class="uploader-actions">
               ${picker('Replace', 'btn-light')}
               ${'keep' in slot.dataset ? '' : `<button type="button" class="btn btn-light btn-sm uploader-delete">${kind === 'image' ? 'Remove' : 'Delete'}</button>`}
             </div>
           </div>
           <div class="uploader-progress" hidden><span></span></div>
           <span class="uploader-status" role="status"></span>`
        : `${slot.dataset.hint ? drop : picker(kind === 'image' ? 'Choose a photo' : `Upload ${NOUN[kind]}`, 'btn-light')}
           <div class="uploader-progress" hidden><span></span></div>
           <span class="uploader-status" role="status"></span>`;
      const name = slot.querySelector('.uploader-meta strong');
      if (name) name.textContent = fileLabel(kind, url);
      slot.querySelector('.uploader-status').textContent = statusText;
      slot.querySelector('input[type=file]').addEventListener('change', onPick);
      slot.querySelector('.uploader-delete')?.addEventListener('click', onDelete);
      if (isMux(url)) slot.querySelector('.uploader-meta a').addEventListener('click', onPreview);
    }

    // Mux videos have no public link: play them here instead of in a new tab
    function onPreview(e) {
      e.preventDefault();
      if (slot.querySelector('.uploader-video')) return;
      const box = document.createElement('div');
      box.className = 'uploader-video';
      box.style.cssText = 'flex-basis:100%;aspect-ratio:16/9;background:#000;border-radius:10px;overflow:hidden';
      slot.querySelector('.uploader-file').after(box);
      mountVideo(box, { url: target.value }, 'Video preview');
    }

    async function onDelete() {
      if (busy) return;
      const url = target.value;
      const wasSaved = url === state.savedUrl;
      if (!confirm(`Delete this ${NOUN[kind]}?${wasSaved ? ' It will be removed for good when you save.' : ''}`)) return;
      busy = true;
      slot.classList.add('is-busy');
      try {
        await retire(url);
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
      const previous = target.value;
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
          done = await uploadFile(file, kind, setProgress);
        }
        // The form was closed meanwhile: nothing will ever use this file
        if (!slot.isConnected) { deleteMediaQuietly(done); return; }
        await retire(previous).catch(err => console.warn('[upload] old file kept', err.message));
        busy = false;
        setValue(done);
        draw(kind === 'video' ? 'Uploaded. The video is being prepared; it will play in a few minutes.' : '');
        toast('Upload complete', 'success');
      } catch (err) {
        console.error('[upload]', err);
        busy = false;
        draw(err.message);
        toast(err.message, 'error');
      } finally {
        window.removeEventListener('beforeunload', guard);
        slot.classList.remove('is-busy');
        slot.dispatchEvent(new Event('uploader-idle', { bubbles: true }));
      }
    }

    draw();
  });
}
