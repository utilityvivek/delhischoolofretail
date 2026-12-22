// Plays a Mux video. Videos have no public link: the server checks who is
// asking (functions/api/video/play.js) and returns a player address that stops
// working after a few hours. Used by the lesson player and the course editor.
import { auth } from './firebase.js?v=20261016-a';

export const isMux = (url) => String(url || '').startsWith('mux:');

/** Show the player inside `box`. `what` is { courseId, lessonId } or, in the editor, { url }. */
export async function mountVideo(box, what, title = 'Video') {
  const say = (text) => {
    const note = document.createElement('div');
    note.style.cssText = 'height:100%;display:grid;place-content:center;padding:24px;text-align:center;color:#fff';
    note.setAttribute('role', 'status');
    note.textContent = text;
    box.replaceChildren(note);
  };
  say('Loading the video…');

  let data;
  try {
    if (!auth.currentUser) throw new Error('Sign in again to watch this video.');
    const res = await fetch('/api/video/play', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${await auth.currentUser.getIdToken()}` },
      body: JSON.stringify(what)
    });
    data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data.error || `The video couldn't be loaded (${res.status}).`);
  } catch (err) {
    say(err.message);
    return;
  }
  if (!box.isConnected) return;

  if (data.processing) {
    say('This video is still being prepared. It will appear here in a few minutes.');
    setTimeout(() => { if (box.isConnected) mountVideo(box, what, title); }, 15000);
    return;
  }

  box.classList.toggle('is-tall', !!data.tall);  // filmed upright: a taller box
  const frame = document.createElement('iframe');
  frame.src = data.src;
  frame.title = title;
  frame.allow = 'accelerometer; autoplay; encrypted-media; fullscreen; gyroscope; picture-in-picture';
  frame.allowFullscreen = true;
  frame.style.cssText = 'width:100%;height:100%;border:0;display:block';
  box.replaceChildren(frame);

  // Coming back to a tab left open past the time limit: get a fresh player
  const onReturn = () => {
    if (document.hidden || (box.isConnected && Date.now() < data.expires)) return;
    document.removeEventListener('visibilitychange', onReturn);
    if (box.isConnected) mountVideo(box, what, title);
  };
  document.addEventListener('visibilitychange', onReturn);
}
