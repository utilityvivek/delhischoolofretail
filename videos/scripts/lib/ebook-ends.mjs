// First and last pages of the mini ebooks, in three designs each, picked with EBOOK_COVER and EBOOK_CLOSING
// (or "coverStyle" / "closingStyle" in ebook.json). Covers: course · hero · magazine. Closings (the "Get
// certified" CTA page): certificate · ladder · badge. Each returns { html, css }.

const LIME = '#C5F82A', INK = '#15171C', GOLD = '#C9A13B';

export const SKILLS = [
  { k: 'Retail skills', d: 'Store operations, VM, inventory, billing' },
  { k: 'Communication skills', d: 'Customer, team aur manager se sahi baat' },
  { k: 'Technical skills', d: 'POS, KPIs, reports aur stock systems' },
];
export const BENEFITS = ['Behtar job paane mein madad', 'Promotion ke liye taiyaari', 'Interview mein certificate dikhaiye'];

const certificate = (x, esc, logo, course) => `
<div class="cert">
  <div class="cert-in">
    <img class="cert-logo" src="${logo}">
    <div class="cert-k">CERTIFICATE OF ACHIEVEMENT</div>
    <div class="cert-t">Certified Retail Professional</div>
    <div class="cert-s">${esc(course)}</div>
    <div class="cert-name">Aapka naam</div>
    <div class="cert-row"><span>Delhi School of Retail</span><span class="cert-sig">Director</span></div>
    <div class="seal"><span>DSR</span><i>CERTIFIED</i></div>
  </div>
</div>`;

export function cover(kind, c) {
  const { e, esc, logo, meta, hero, course, qr } = c;
  const lessonTag = meta ? `Course ${meta.courseNo} · Lesson ${meta.topicNo}/${meta.topicCount}` : 'Micro-lesson';
  if (kind === 'course') return `
<section class="page cv2 cv2-course">
  <div class="cc-band">
    <div class="cc-top"><div class="brand"><img src="${logo}"><div><b>Delhi School of Retail</b><span>Mini ebook</span></div></div><span class="cc-chip">${esc(lessonTag)}</span></div>
    <div class="cc-course">${esc(meta?.courseTitle ?? course)}</div>
  </div>
  <div class="cc-main">
    <div class="kicker2">Mini ebook · ${esc(e.readTime)} padhai</div>
    <h1>${esc(e.title)}</h1>
    <p class="sub2">${esc(e.subtitle)}</p>
  </div>
  <div class="cc-learn-h">Is ebook mein aap seekhenge</div>
  <div class="cc-learn">${e.learn.map((l, i) => `<div><b>0${i + 1}</b><span>${esc(l)}</span></div>`).join('')}</div>
  <div class="cc-foot">
    ${meta ? `<div class="cc-prog"><span>Course progress</span><div>${Array.from({ length: meta.topicCount }, (_, i) => `<i class="${i + 1 === meta.topicNo ? 'on' : i + 1 < meta.topicNo ? 'done' : ''}"></i>`).join('')}</div></div>` : '<div></div>'}
    <div class="cc-qr"><div class="qr">${qr}</div><div><span>Video + course</span><b>delhischoolofretail.com</b></div></div>
  </div>
</section>`;
  if (kind === 'hero') return `
<section class="page cv2 cv2-hero">
  <div class="hh-top"><div class="brand"><img src="${logo}"><div><b>Delhi School of Retail</b><span>${esc(course)}</span></div></div><span class="hh-chip">${esc(lessonTag)}</span></div>
  <div class="hh-img">${hero ? `<img src="${hero}">` : '<div class="hh-ph"></div>'}<span class="hh-badge">▶ Video lesson ke saath</span></div>
  <div class="hh-main">
    <div class="kicker2">Mini ebook · ${esc(e.readTime)} padhai</div>
    <h1>${esc(e.title)}</h1>
    <p class="sub2">${esc(e.subtitle)}</p>
  </div>
  <div class="hh-learn">${e.learn.map((l) => `<div><i>✓</i>${esc(l)}</div>`).join('')}</div>
  <div class="hh-foot"><span>Building India's retail professionals.</span><span>delhischoolofretail.com</span></div>
</section>`;
  // magazine
  return `
<section class="page cv2 cv2-mag">
  <div class="mg-strip"><span>${esc(meta?.courseTitle ?? course)}</span></div>
  <div class="mg-top"><div class="brand"><img src="${logo}"><div><b>Delhi School of Retail</b><span>Mini ebook</span></div></div><span>${esc(e.readTime)} padhai</span></div>
  <div class="mg-num">${meta ? String(meta.topicNo).padStart(2, '0') : '01'}</div>
  <div class="mg-lbl">${esc(lessonTag)}</div>
  <h1>${esc(e.title)}</h1>
  <div class="mg-rule"></div>
  <p class="sub2">${esc(e.subtitle)}</p>
  <div class="mg-learn"><div class="mg-lh">Is ebook mein</div>${e.learn.map((l, i) => `<div class="mg-li"><b>${i + 1}</b><span>${esc(l)}</span></div>`).join('')}</div>
  <div class="mg-foot"><span>Building India's retail professionals.</span><b>delhischoolofretail.com</b></div>
</section>`;
}

export function closing(kind, c) {
  const { esc, logo, qr, site, course, meta } = c;
  const courseTitle = meta?.courseTitle ?? course;
  const skills = SKILLS.map((s, i) => `<div class="sk"><b>${['🛒', '💬', '🖥️'][i]} ${esc(s.k)}</b><span>${esc(s.d)}</span></div>`).join('');
  const bens = BENEFITS.map((b) => `<div class="bn"><i>✓</i>${esc(b)}</div>`).join('');
  const cta = (dark) => `<div class="cta ${dark ? 'cta-d' : ''}"><div class="qr">${qr}</div><div class="cta-t"><span>Course poora kijiye, certificate paaiye</span><a href="${site}">delhischoolofretail.com</a></div><a class="cta-b" href="${site}">Get Certified →</a></div>`;
  if (kind === 'certificate') return `
<section class="page gc cl-cert">
  <div class="dots"></div>
  <div class="cl-top"><div class="brand"><img src="${logo}"><div><b>Delhi School of Retail</b><span>${esc(course)}</span></div></div></div>
  <div class="kicker2">Get certified</div>
  <h1>Ab waqt hai apna <em>retail career</em> aage badhane ka.</h1>
  <p class="lead">Certified baniye aur strong retail, communication aur technical skills seekhiye, jo aapko retail mein aage badhne aur behtar job paane mein madad karti hain.</p>
  ${certificate(c, esc, logo, courseTitle)}
  <div class="skills">${skills}</div>
  <div class="bens">${bens}</div>
  ${cta(false)}
</section>`;
  if (kind === 'ladder') {
    const steps = ['Sales Associate', 'Senior Associate', 'Team Lead', 'Store Manager'];
    return `
<section class="page gc cl-ladder">
  <div class="cl-top"><div class="brand"><img src="${logo}"><div><b>Delhi School of Retail</b><span>${esc(course)}</span></div></div><span class="ld-chip">Get certified</span></div>
  <h1>Certified ho kar, career ki <em>agli seedhi</em> chadhiye.</h1>
  <p class="lead">Ab waqt hai apna retail career aage badhane ka. Certificate ke saath aap dikhate hain ki aapke paas strong retail, communication aur technical skills hain.</p>
  <div class="ld-grid">
    <div class="ld-steps">${steps.map((s, i) => `<div class="ld-s" style="height:${30 + i * 20}mm"><span>${esc(s)}</span>${i === steps.length - 1 ? '<i class="ld-medal">★</i>' : ''}</div>`).join('')}</div>
    <div class="ld-right"><div class="ld-h">Kya seekhenge</div><div class="skills">${skills}</div><div class="ld-h">Certificate se kya milega</div><div class="bens">${bens}</div></div>
  </div>
  ${cta(true)}
</section>`;
  }
  // badge
  return `
<section class="page gc cl-badge">
  <div class="cl-top"><div class="brand"><img src="${logo}"><div><b>Delhi School of Retail</b><span>${esc(course)}</span></div></div></div>
  <div class="bd-row">
    <div class="rosette"><div class="ro-in"><img src="${logo}"><b>DSR CERTIFIED</b><span>Retail Professional</span></div><i class="ro-l"></i><i class="ro-r"></i></div>
    <div><div class="kicker2">Get certified</div><h1>Get certified.<br><em>Grow faster.</em></h1></div>
  </div>
  <p class="lead">Ab waqt hai apna retail career aage badhane ka. Strong retail, communication aur technical skills seekhiye, certificate paaiye, aur behtar job ki taraf kadam badhaiye.</p>
  <div class="skills three">${skills}</div>
  <div class="bd-steps"><div><b>1</b>Course chuniye</div><i>→</i><div><b>2</b>Lessons + quiz poore kijiye</div><i>→</i><div><b>3</b>Certificate paaiye</div></div>
  <div class="bens">${bens}</div>
  ${cta(true)}
</section>`;
}

export const ENDS_CSS = `
.cv2, .gc { padding: 16mm; display: flex; flex-direction: column; box-sizing: border-box; height: 297mm; }
.cv2 .brand b, .gc .brand b { font-size: 16px; }
.cv2 .brand span, .gc .brand span { font-size: 11.5px; font-weight: 650; opacity: .75; }
.kicker2 { font-size: 12px; font-weight: 800; letter-spacing: .16em; text-transform: uppercase; margin-bottom: 10px; }
.sub2 { font-size: 15.5px; line-height: 1.5; margin-top: 12px; }
.qr svg { width: 100%; height: 100%; display: block; }
/* brand text colour per design */
.cv2-mag .brand b, .cl-ladder .brand b, .cl-badge .brand b { color: ${INK}; }
.cc-band .brand b, .cv2-hero .brand b, .cl-cert .brand b { color: #fff; }
/* cover: course */
.cv2-course { background: #FBFBF8 !important; padding: 0; }
.cc-band { background: ${INK}; color: #fff; padding: 14mm 16mm 12mm; position: relative; }
.cc-band::after { content: ''; position: absolute; left: 0; right: 0; bottom: -4mm; height: 4mm; background: ${LIME}; }
.cc-top { display: flex; justify-content: space-between; align-items: center; }
.cc-chip { background: ${LIME}; color: ${INK}; font-weight: 800; font-size: 12px; padding: 6px 12px; border-radius: 999px; letter-spacing: .04em; }
.cc-course { margin-top: 14mm; font-size: 13px; font-weight: 800; letter-spacing: .18em; text-transform: uppercase; color: ${LIME}; }
.cc-main { padding: 16mm 16mm 0; }
.cc-main h1 { font-size: 54px; }
.cc-main .kicker2 { color: #6A6C75; }
.cc-main .sub2 { color: #33353D; max-width: 165mm; }
.cc-learn-h { margin: 12mm 16mm 4mm; font-size: 11.5px; font-weight: 800; letter-spacing: .14em; text-transform: uppercase; color: #6A6C75; }
.cc-learn { display: grid; grid-template-columns: repeat(3, 1fr); gap: 4mm; padding: 0 16mm; }
.cc-learn div { border: 2px solid ${INK}; border-radius: 14px; padding: 12px 12px 14px; background: #fff; }
.cc-learn b { display: block; font-size: 26px; font-weight: 800; color: ${INK}; background: ${LIME}; width: max-content; padding: 0 8px; border-radius: 8px; margin-bottom: 8px; }
.cc-learn span { font-size: 13.5px; font-weight: 700; line-height: 1.3; }
.cc-foot { margin-top: auto; padding: 0 16mm 14mm; display: flex; justify-content: space-between; align-items: flex-end; }
.cc-prog span { font-size: 11px; font-weight: 800; letter-spacing: .12em; text-transform: uppercase; color: #6A6C75; }
.cc-prog div { display: flex; gap: 5px; margin-top: 6px; }
.cc-prog i { width: 18px; height: 8px; border-radius: 4px; background: #E3E3DC; }
.cc-prog i.done { background: #9BC13A; }
.cc-prog i.on { background: ${INK}; width: 32px; }
.cc-qr { display: flex; align-items: center; gap: 10px; }
.cc-qr .qr { width: 22mm; height: 22mm; background: #fff; padding: 2mm; border: 1.5px solid #E3E3DC; border-radius: 8px; }
.cc-qr span { display: block; font-size: 11px; color: #6A6C75; font-weight: 700; }
.cc-qr b { font-size: 14px; }
/* cover: hero */
.cv2-hero { background: ${INK} !important; color: #fff; }
.hh-top { display: flex; justify-content: space-between; align-items: center; }
.hh-chip { border: 1.5px solid ${LIME}; color: ${LIME}; font-weight: 800; font-size: 12px; padding: 6px 12px; border-radius: 999px; }
.hh-img { position: relative; margin-top: 10mm; border-radius: 18px; overflow: hidden; height: 98mm; box-shadow: 0 0 0 3px ${LIME}; }
.hh-img img { width: 100%; height: 100%; object-fit: cover; display: block; }
.hh-ph { width: 100%; height: 100%; background: linear-gradient(135deg, #2A2E36, #464B55); }
.hh-badge { position: absolute; left: 12px; bottom: 12px; background: ${LIME}; color: ${INK}; font-size: 13px; font-weight: 850; padding: 6px 12px; border-radius: 999px; }
.hh-main { margin-top: 10mm; }
.hh-main .kicker2 { color: ${LIME}; }
.hh-main h1 { font-size: 50px; }
.hh-main .sub2 { color: #C9CBD2; }
.hh-learn { margin-top: 8mm; display: flex; flex-direction: column; gap: 6px; }
.hh-learn div { display: flex; align-items: center; gap: 10px; font-size: 15px; font-weight: 700; }
.hh-learn i { font-style: normal; width: 24px; height: 24px; border-radius: 50%; background: ${LIME}; color: ${INK}; display: grid; place-items: center; font-size: 13px; font-weight: 900; }
.hh-foot { margin-top: auto; display: flex; justify-content: space-between; font-size: 12px; font-weight: 600; color: #9A9CA3; }
/* cover: magazine */
.cv2-mag { background: #F6F6F2 !important; padding-left: 34mm; }
.mg-strip { position: absolute; left: 0; top: 0; bottom: 0; width: 20mm; background: ${LIME}; display: flex; align-items: center; justify-content: center; }
.mg-strip span { transform: rotate(-90deg); white-space: nowrap; font-size: 12px; font-weight: 850; letter-spacing: .2em; text-transform: uppercase; }
.mg-top { display: flex; justify-content: space-between; align-items: center; font-size: 12px; font-weight: 700; color: #6A6C75; }
.mg-num { margin-top: 14mm; font-size: 150px; font-weight: 800; line-height: .85; color: transparent; -webkit-text-stroke: 2.5px ${INK}; letter-spacing: -0.04em; }
.mg-lbl { margin-top: 4mm; font-size: 12px; font-weight: 800; letter-spacing: .16em; text-transform: uppercase; color: #6A6C75; }
.cv2-mag h1 { font-size: 56px; margin-top: 6mm; }
.mg-rule { height: 3px; background: ${INK}; margin: 8mm 0 0; width: 40mm; }
.cv2-mag .sub2 { color: #33353D; max-width: 150mm; }
.mg-learn { margin-top: 10mm; border-top: 1.5px solid #D6D6CF; }
.mg-lh { font-size: 11.5px; font-weight: 800; letter-spacing: .14em; text-transform: uppercase; color: #6A6C75; margin: 6mm 0 2mm; }
.mg-li { display: flex; gap: 14px; align-items: baseline; padding: 8px 0; border-bottom: 1.5px solid #E3E3DC; }
.mg-li b { font-size: 22px; font-weight: 800; color: #9BC13A; width: 22px; }
.mg-li span { font-size: 16px; font-weight: 700; }
.mg-foot { margin-top: auto; display: flex; justify-content: space-between; font-size: 12px; font-weight: 600; color: #464852; }
/* closing: shared */
.gc h1 { font-size: 44px; line-height: 1.02; }
.gc h1 em { font-style: normal; background: ${LIME}; color: ${INK}; padding: 0 6px; border-radius: 6px; }
.gc .lead { font-size: 14.5px; line-height: 1.5; margin-top: 8px; max-width: 170mm; }
.cl-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 9mm; }
.skills { display: grid; grid-template-columns: 1fr; gap: 6px; }
.skills.three, .cl-cert .skills { grid-template-columns: repeat(3, 1fr); }
.sk { border-radius: 12px; padding: 9px 11px; }
.sk b { display: block; font-size: 13px; }
.sk span { font-size: 11px; line-height: 1.35; }
.bens { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 8px; }
.bn { display: flex; align-items: center; gap: 6px; font-size: 12px; font-weight: 750; border-radius: 999px; padding: 5px 11px 5px 6px; }
.bn i { font-style: normal; width: 18px; height: 18px; border-radius: 50%; display: grid; place-items: center; font-size: 11px; font-weight: 900; background: ${LIME}; color: ${INK}; }
.cta { margin-top: auto; display: flex; align-items: center; gap: 14px; border-radius: 18px; padding: 12px 14px; background: #fff; color: ${INK}; }
.cta .qr { width: 24mm; height: 24mm; flex: none; }
.cta-t { flex: 1; }
.cta-t span { display: block; font-size: 12px; font-weight: 700; color: #6A6C75; }
.cta-t a { font-size: 19px; font-weight: 850; color: ${INK}; text-decoration: none; }
.cta-b { background: ${LIME}; color: ${INK}; font-weight: 850; font-size: 17px; padding: 12px 18px; border-radius: 999px; text-decoration: none; border: 2px solid ${INK}; white-space: nowrap; }
.cta-d { background: ${INK}; color: #fff; }
.cta-d .qr { background: #fff; padding: 2mm; border-radius: 8px; }
.cta-d .cta-t span { color: #9A9CA3; }
.cta-d .cta-t a { color: #fff; }
/* certificate mockup */
.cert { margin: 6mm auto 5mm; width: 140mm; transform: rotate(-2.5deg); background: #FFFCF2; border-radius: 6px; padding: 4mm; box-shadow: 0 24px 40px -18px rgba(0,0,0,.7); }
.cert-in { position: relative; border: 2px solid ${GOLD}; outline: 1px solid ${GOLD}; outline-offset: -5px; padding: 8mm 10mm 7mm; text-align: center; color: ${INK}; }
.cert-logo { width: 34px; height: 34px; }
.cert-k { font-size: 10px; font-weight: 800; letter-spacing: .3em; color: ${GOLD}; margin-top: 4px; }
.cert-t { font-size: 24px; font-weight: 800; letter-spacing: -0.02em; margin-top: 4px; }
.cert-s { font-size: 11px; font-weight: 650; color: #6A6C75; margin-top: 2px; }
.cert-name { margin: 6mm auto 0; width: 80mm; border-bottom: 1.5px solid #9A9CA3; font-size: 16px; font-style: italic; color: #9A9CA3; padding-bottom: 2px; }
.cert-row { display: flex; justify-content: space-between; margin-top: 6mm; font-size: 10px; font-weight: 700; color: #464852; }
.cert-sig { border-top: 1px solid #9A9CA3; padding-top: 2px; width: 34mm; }
.seal { position: absolute; right: -6mm; bottom: -8mm; width: 26mm; height: 26mm; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #F2D36B, ${GOLD} 60%, #9C7A22); display: flex; flex-direction: column; align-items: center; justify-content: center; color: #3B2A05; box-shadow: 0 6px 10px rgba(0,0,0,.35); border: 2px dashed rgba(255,255,255,.6); }
.seal span { font-size: 15px; font-weight: 900; }
.seal i { font-style: normal; font-size: 7px; font-weight: 900; letter-spacing: .12em; }
/* closing: certificate */
.cl-cert { background: ${INK} !important; color: #fff; }
.cl-cert .dots { position: absolute; inset: 0; background-image: radial-gradient(rgba(255,255,255,.06) 1.5px, transparent 1.5px); background-size: 7mm 7mm; }
.cl-cert > * { position: relative; }
.cl-cert .kicker2 { color: ${LIME}; }
.cl-cert .lead { color: #C9CBD2; }
.cl-cert .sk { background: rgba(255,255,255,.06); border: 1.5px solid rgba(255,255,255,.12); }
.cl-cert .sk span { color: #B5B8C0; }
.cl-cert .bn { background: rgba(255,255,255,.08); }
.cl-cert .cta { margin-top: 8mm; }
/* closing: ladder */
.cl-ladder { background: ${LIME} !important; color: ${INK}; }
.cl-ladder h1 em { background: ${INK}; color: ${LIME}; }
.ld-chip { background: ${INK}; color: ${LIME}; font-weight: 850; font-size: 12px; padding: 6px 12px; border-radius: 999px; letter-spacing: .08em; text-transform: uppercase; }
.ld-grid { display: grid; grid-template-columns: 1fr 1.15fr; gap: 8mm; margin-top: 8mm; }
.ld-steps { display: flex; align-items: flex-end; gap: 3mm; height: 96mm; }
.ld-s { flex: 1; background: ${INK}; border-radius: 10px 10px 4px 4px; position: relative; display: flex; align-items: flex-start; justify-content: center; padding-top: 8px; }
.ld-s span { color: #fff; font-size: 10.5px; font-weight: 800; text-align: center; line-height: 1.15; padding: 0 3px; }
.ld-s:last-child { background: #fff; border: 2px solid ${INK}; }
.ld-s:last-child span { color: ${INK}; }
.ld-medal { position: absolute; top: -14mm; left: 50%; transform: translateX(-50%); width: 12mm; height: 12mm; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #F2D36B, ${GOLD}); display: grid; place-items: center; font-style: normal; font-size: 18px; color: #3B2A05; border: 2px solid ${INK}; }
.ld-h { font-size: 11.5px; font-weight: 850; letter-spacing: .12em; text-transform: uppercase; margin: 2mm 0 2mm; }
.cl-ladder .sk { background: #fff; border: 2px solid ${INK}; }
.cl-ladder .sk span { color: #464852; }
.cl-ladder .bens { flex-direction: column; align-items: flex-start; gap: 5px; }
.cl-ladder .bn { background: rgba(21,23,28,.08); }
.cl-ladder .bn i { background: ${INK}; color: ${LIME}; }
.cl-ladder .cta { margin-top: auto; }
/* closing: badge */
.cl-badge { background: #FBFBF8 !important; color: ${INK}; }
.bd-row { display: flex; align-items: center; gap: 10mm; }
.rosette { position: relative; width: 58mm; height: 58mm; flex: none; }
.ro-in { position: absolute; inset: 0; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #F6DE84, ${GOLD} 62%, #8E6C1A); border: 3px solid #fff; box-shadow: 0 0 0 3px ${GOLD}, 0 18px 30px -10px rgba(0,0,0,.4); display: flex; flex-direction: column; align-items: center; justify-content: center; color: #3B2A05; z-index: 2; }
.ro-in img { width: 40px; height: 40px; }
.ro-in b { font-size: 15px; font-weight: 900; letter-spacing: .06em; margin-top: 4px; }
.ro-in span { font-size: 10px; font-weight: 800; }
.ro-l, .ro-r { position: absolute; bottom: -16mm; width: 14mm; height: 26mm; background: ${INK}; z-index: 1; clip-path: polygon(0 0, 100% 0, 100% 100%, 50% 82%, 0 100%); }
.ro-l { left: 14mm; transform: rotate(14deg); }
.ro-r { right: 14mm; transform: rotate(-14deg); background: #2E8B57; }
.cl-badge .kicker2 { color: #6A6C75; }
.cl-badge h1 { font-size: 52px; }
.cl-badge .lead { color: #33353D; margin-top: 22mm; }
.cl-badge .skills { margin-top: 6mm; }
.cl-badge .sk { background: #fff; border: 1.5px solid #E3E3DC; border-top: 4px solid ${LIME}; }
.cl-badge .sk span { color: #464852; }
.bd-steps { display: flex; align-items: center; gap: 8px; margin-top: 7mm; }
.bd-steps div { flex: 1; background: ${INK}; color: #fff; border-radius: 12px; padding: 9px 10px; font-size: 12.5px; font-weight: 750; display: flex; gap: 8px; align-items: center; }
.bd-steps b { width: 22px; height: 22px; border-radius: 50%; background: ${LIME}; color: ${INK}; display: grid; place-items: center; font-size: 12px; flex: none; }
.bd-steps i { font-style: normal; font-weight: 900; }
.cl-badge .bn { background: #EEF6D6; }
`;
