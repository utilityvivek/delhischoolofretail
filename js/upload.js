// Direct uploads for instructors.
//  - Images, PDFs and videos go through /api/upload/file into the R2 bucket.
//  - Until R2 is set up on the server, images and PDFs go to Bunny Storage the
//    same way, and videos go straight from the browser to Bunny Stream over
//    TUS, using a short-lived signature from /api/upload/video.
// Usage in markup:
//   <input id="x"> <div data-upload="video|pdf|image" data-target="x"
//        data-title-from="lf-title" data-duration-target="lf-duration"></div>
import { auth } from './firebase.js?v=20261016-a';
import { toast } from './util.js?v=20261025-b';

const TUS_ENDPOINT = 'https://video.bunnycdn.com/tusupload';
const CHUNK = 8 * 1024 * 1024;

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

const b64 = (s) => btoa(unescape(encodeURIComponent(s)));

const R2_VIDEO_MB = 90;
const CODEC_NAMES = { hvc1: 'HEVC (H.265)', hev1: 'HEVC (H.265)', dvh1: 'Dolby Vision', dvhe: 'Dolby Vision', av01: 'AV1', vp09: 'VP9', mp4v: 'MPEG-4' };

/** The format codes of an MP4's video tracks (e.g. 'avc1' for H.264, 'hvc1' for HEVC), read from its header. */
export async function mp4VideoCodecs(file) {
  const read = async (pos, len) => new DataView(await file.slice(pos, pos + len).arrayBuffer());
  const tag = (dv, at) => String.fromCharCode(dv.getUint8(at), dv.getUint8(at + 1), dv.getUint8(at + 2), dv.getUint8(at + 3));
  const box = (dv, at, end) => {
    let size = dv.getUint32(at), head = 8;
    if (size === 1) { size = Number(dv.getBigUint64(at + 8)); head = 16; } else if (size === 0) size = end - at;
    return { type: tag(dv, at + 4), size, head };
  };
  // The header ('moov') can be at the start or the end; skip the media data without reading it
  let pos = 0, moov = null;
  while (pos + 16 <= file.size) {
    const b = box(await read(pos, 16), 0, file.size - pos);
    if (b.size < b.head) break;
    if (b.type === 'moov') { moov = await read(pos, b.size); break; }
    pos += b.size;
  }
  if (!moov) return [];
  const codes = [];
  let handler = '';
  const walk = (start, end, parent) => {
    for (let at = start; at + 8 <= end;) {
      const b = box(moov, at, end);
      if (b.size < b.head || at + b.size > end) break;
      if (b.type === 'trak') handler = '';
      if (b.type === 'hdlr' && parent === 'mdia') handler = tag(moov, at + b.head + 8);
      if (b.type === 'stsd' && handler === 'vide') codes.push(tag(moov, at + b.head + 12));
      if (['moov', 'trak', 'mdia', 'minf', 'stbl'].includes(b.type)) walk(at + b.head, at + b.size, b.type);
      at += b.size;
    }
  };
  walk(0, moov.byteLength);
  return codes;
}

/** Throws if the video won't play on every phone: R2 serves the file as it is, so it must be MP4 with H.264. */
async function checkPlayableVideo(file) {
  if (file.size > R2_VIDEO_MB * 1024 * 1024) throw new Error(`Videos can be up to ${R2_VIDEO_MB} MB. Export a smaller file (720p is plenty for phones).`);
  if (file.type !== 'video/mp4' && !/\.mp4$/i.test(file.name)) throw new Error('Upload the video as an MP4 file (H.264).');
  const codecs = await mp4VideoCodecs(file).catch(() => []);
  if (codecs.length && !codecs.some(c => c === 'avc1' || c === 'avc3')) {
    const name = CODEC_NAMES[codecs[0]] || codecs[0];
    throw new Error(`This video is saved as ${name}, which many phones can't play. Export it as MP4 with H.264 and upload again.`);
  }
}

/** Upload a video to R2, or to Bunny Stream until R2 is set up. Returns { url, key } (key proves ownership of Bunny videos for deletes). */
export async function uploadVideo(file, title, onProgress) {
  const res = await fetch('/api/upload/video', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${await idToken()}` },
    body: JSON.stringify({ title })
  });
  if (!res.ok) throw await apiError(res);
  const ticket = await res.json();
  if (ticket.r2) {
    await checkPlayableVideo(file);
    const mp4 = file.type === 'video/mp4' ? file : new File([file], file.name, { type: 'video/mp4' });
    return { url: await uploadFile(mp4, 'video', onProgress), key: '' };
  }
  const { libraryId, videoId, expires, signature, embedUrl, deleteKey } = ticket;

  const authHeaders = {
    AuthorizationSignature: signature,
    AuthorizationExpire: String(expires),
    VideoId: videoId,
    LibraryId: String(libraryId),
    'Tus-Resumable': '1.0.0'
  };

  // 1. Create the TUS upload
  const create = await xhr('POST', TUS_ENDPOINT, {
    headers: {
      ...authHeaders,
      'Upload-Length': String(file.size),
      'Upload-Metadata': `filetype ${b64(file.type || 'video/mp4')},title ${b64(title || file.name)}`
    }
  });
  if (create.status !== 201) throw new Error(`Bunny refused the upload (${create.status})`);
  const location = new URL(create.getResponseHeader('Location'), TUS_ENDPOINT).toString();

  // 2. Send the file in chunks; on a failed chunk, ask Bunny where it got to and retry
  let offset = 0;
  let failures = 0;
  while (offset < file.size) {
    const chunk = file.slice(offset, offset + CHUNK);
    try {
      const r = await xhr('PATCH', location, {
        headers: { ...authHeaders, 'Upload-Offset': String(offset), 'Content-Type': 'application/offset+octet-stream' },
        body: chunk,
        onProgress: (loaded) => onProgress?.((offset + loaded) / file.size)
      });
      if (r.status !== 204) throw new Error(`Chunk rejected (${r.status})`);
      offset = Number(r.getResponseHeader('Upload-Offset')) || offset + chunk.size;
      failures = 0;
    } catch (err) {
      if (++failures > 4) throw err;
      await new Promise(res => setTimeout(res, 1500 * failures));
      const head = await xhr('HEAD', location, { headers: authHeaders }).catch(() => null);
      const serverOffset = Number(head?.getResponseHeader('Upload-Offset'));
      if (Number.isFinite(serverOffset)) offset = serverOffset;
    }
  }
  onProgress?.(1);
  return { url: embedUrl, key: deleteKey || '' };
}

/** Upload an image, PDF or video (R2) through the server. Returns its public URL. */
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

/** Delete an uploaded video or file from R2 or Bunny. Throws on failure. */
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
               <a href="${url.startsWith('r2:') ? '#' : url.replace(/"/g, '&quot;')}" target="_blank" rel="noopener" class="uploader-preview">Preview</a>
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
      const name = slot.querySelector('.uploader-meta strong');
      if (name) name.textContent = fileLabel(kind, url);
      slot.querySelector('.uploader-status').textContent = statusText;
      slot.querySelector('input[type=file]').addEventListener('change', onPick);
      slot.querySelector('.uploader-delete')?.addEventListener('click', onDelete);
      if (url.startsWith('r2:')) slot.querySelector('.uploader-preview')?.addEventListener('click', onPreview);
    }

    // Private R2 videos have no public link: play them here with a short-lived one
    async function onPreview(e) {
      e.preventDefault();
      if (slot.querySelector('.uploader-video')) return;
      try {
        const res = await fetch('/api/media/video-url', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${await idToken()}` },
          body: JSON.stringify({ key: target.value.slice(3) })
        });
        if (!res.ok) throw await apiError(res);
        const v = Object.assign(document.createElement('video'), { className: 'uploader-video', controls: true, playsInline: true, src: (await res.json()).url });
        v.setAttribute('controlslist', 'nodownload');
        v.style.cssText = 'width:100%;max-height:320px;margin-top:10px;border-radius:10px;background:#000';
        v.addEventListener('contextmenu', (ev) => ev.preventDefault());
        slot.querySelector('.uploader-file').after(v);
      } catch (err) {
        toast(err.message, 'error');
      }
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
        draw(done.url.includes('mediadelivery.net') ? 'Uploaded. Bunny is processing the video; it will play in a few minutes.' : '');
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
