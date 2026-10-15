// Direct uploads for instructors.
//  - Videos go straight from the browser to Bunny Stream over TUS, using a
//    short-lived signature from /api/upload/video (keys stay on the server).
//  - Images and PDFs go through /api/upload/file into Bunny Storage.
// Usage in markup:
//   <input id="x"> <div data-upload="video|pdf|image" data-target="x"
//        data-title-from="lf-title" data-duration-target="lf-duration"></div>
import { auth } from './firebase.js?v=20261014-c';
import { toast } from './util.js?v=20261014-c';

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

/** Upload a video to Bunny Stream. Returns the embed URL. */
export async function uploadVideo(file, title, onProgress) {
  const res = await fetch('/api/upload/video', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${await idToken()}` },
    body: JSON.stringify({ title })
  });
  if (!res.ok) throw await apiError(res);
  const { libraryId, videoId, expires, signature, embedUrl } = await res.json();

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
  return embedUrl;
}

/** Upload an image or PDF to Bunny Storage. Returns its public URL. */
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

/** Render upload controls into every [data-upload] slot inside root. Safe to call repeatedly. */
export function mountUploaders(root = document) {
  root.querySelectorAll('[data-upload]:not([data-mounted])').forEach((slot) => {
    slot.dataset.mounted = '1';
    const kind = slot.dataset.upload;
    const label = { video: 'Upload video', pdf: 'Upload PDF', image: 'Upload image' }[kind];
    slot.classList.add('uploader');
    slot.innerHTML = `
      <label class="btn btn-light btn-sm uploader-btn">
        <input type="file" accept="${ACCEPT[kind]}" hidden />
        <span>${label}</span>
      </label>
      <span class="uploader-or">or paste a link above</span>
      <div class="uploader-progress" hidden><span></span></div>
      <span class="uploader-status" role="status"></span>`;

    const input = slot.querySelector('input[type=file]');
    const btnText = slot.querySelector('.uploader-btn span');
    const bar = slot.querySelector('.uploader-progress');
    const fill = bar.querySelector('span');
    const status = slot.querySelector('.uploader-status');

    input.addEventListener('change', async () => {
      const file = input.files?.[0];
      input.value = '';
      if (!file) return;
      if (file.size > LIMIT_MB[kind] * 1024 * 1024) {
        toast(`That file is over ${LIMIT_MB[kind] >= 1024 ? LIMIT_MB[kind] / 1024 + ' GB' : LIMIT_MB[kind] + ' MB'}`, 'error');
        return;
      }
      const target = document.getElementById(slot.dataset.target);
      const setProgress = (p) => {
        fill.style.width = `${Math.round(p * 100)}%`;
        status.textContent = p < 1 ? `Uploading ${file.name}: ${Math.round(p * 100)}%` : 'Finishing…';
      };

      slot.classList.add('is-busy');
      input.disabled = true;
      btnText.textContent = 'Uploading…';
      bar.hidden = false;
      setProgress(0);

      // Warn before leaving mid-upload
      const guard = (e) => { e.preventDefault(); e.returnValue = ''; };
      window.addEventListener('beforeunload', guard);

      try {
        let url;
        if (kind === 'video') {
          const titleEl = document.getElementById(slot.dataset.titleFrom || '');
          const title = titleEl?.value.trim() || file.name.replace(/\.[^.]+$/, '');
          const [embed, minutes] = await Promise.all([uploadVideo(file, title, setProgress), videoMinutes(file)]);
          url = embed;
          const dur = document.getElementById(slot.dataset.durationTarget || '');
          if (dur && !dur.value && minutes) dur.value = minutes;
          status.textContent = 'Uploaded. Bunny is processing the video; it will play in a few minutes.';
        } else {
          url = await uploadFile(file, kind, setProgress);
          status.textContent = `Uploaded ${file.name}`;
        }
        if (target) {
          target.value = url;
          target.dispatchEvent(new Event('input', { bubbles: true }));
        }
        toast('Upload complete', 'success');
      } catch (err) {
        console.error('[upload]', err);
        status.textContent = err.message;
        toast(err.message, 'error');
      } finally {
        window.removeEventListener('beforeunload', guard);
        slot.classList.remove('is-busy');
        input.disabled = false;
        btnText.textContent = label;
        bar.hidden = true;
      }
    });
  });
}
