// GET /pdfs/<uid>/<file>.pdf
// An instructor's uploaded PDF, read from the R2 bucket. The lesson reader may
// only open files from the page's own address, so it gets them from here and
// the bucket needs no CORS rules. Sends byte ranges: a big PDF opens without
// downloading all of it. (PDFs kept in the repo are /pdfs/<file>.pdf, and
// don't come through here.)
export async function onRequestGet({ request, env, params }) {
  const refuse = (status) => new Response(null, { status, headers: { 'Cache-Control': 'no-store' } });
  if (!env.COURSE_IMAGES) return refuse(404);
  let file;
  try {
    file = await env.COURSE_IMAGES.get(`pdfs/${params.uid}/${params.file}`, { range: request.headers });
  } catch {
    return refuse(416);  // a range past the end of the file
  }
  if (!file) return refuse(404);

  const headers = new Headers({
    'Content-Type': 'application/pdf',
    'Accept-Ranges': 'bytes',
    'Cache-Control': 'public, max-age=31536000, immutable',  // every upload gets a new name
    ETag: file.httpEtag
  });
  if (!request.headers.has('Range')) {
    headers.set('Content-Length', file.size);
    return new Response(file.body, { headers });
  }
  const { offset = file.size - file.range.suffix, length = file.size - offset } = file.range;
  headers.set('Content-Length', length);
  headers.set('Content-Range', `bytes ${offset}-${offset + length - 1}/${file.size}`);
  return new Response(file.body, { status: 206, headers });
}
