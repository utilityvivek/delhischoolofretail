# delhischoolofretail.com

Learning for India's retail workforce, on two addresses served by **one Cloudflare Pages project** from this repo:

| Address | What lives there |
|---|---|
| **delhischoolofretail.com** (the website) | Home, about, contact, campus hiring, blog, policies, certificate and resume verification. No sign-in and no Firebase library: it reads public course and certificate data directly. |
| **app.delhischoolofretail.com** (the app) | Sign-in, courses and lessons, learner home, My learning, leaderboard, resume builder, practice lab, instructor portal. The installable app (PWA) lives here. |

- **Which page lives where:** `js/sites.js` (one list, used by the browser and the server).
- **Routing:** `functions/_middleware.js` sends a page asked for on the wrong address to the right one (old links and bookmarks keep working), opens the learner home at `app.delhischoolofretail.com/`, rewrites links between the two to full addresses, and keeps personal app pages out of search results. `_routes.json` keeps images, CSS and JS from going through it.
- **Anywhere else** (your computer, `*.pages.dev` preview links) everything is served from one address, as before.
- **Sign-in** happens only on the app. Learners signed in before the split sign in once more on the app. The app leaves a small `dsr_app` cookie (role only) on `.delhischoolofretail.com` so the website can show "Open my learning" instead of "Sign in".
- **Firebase** handles sign-in and the database; **Mux** hosts lesson videos; **Bunny.net** hosts PDFs (and videos uploaded before Mux); **Cloudflare R2** hosts course images.

### Switching on app.delhischoolofretail.com (one time)
The split is **off** until step 4, so the live site keeps working on one address while you set this up.
1. **Cloudflare** → Workers & Pages → this project → **Custom domains** → **Set up a custom domain** → `app.delhischoolofretail.com` → Activate. (DNS on Cloudflare: the record is created for you.)
2. **Firebase console** → Authentication → **Settings** → **Authorized domains** → **Add domain** → `app.delhischoolofretail.com`. Without this, Google sign-in on the app fails with `auth/unauthorized-domain`.
3. **Bunny.net** (only if you set allowed referrers/domains on the storage zone or the old video library): add `app.delhischoolofretail.com` there too, or PDFs and pre-Mux videos won't load on the app. Mux needs nothing: its videos play wherever the server hands out a pass.
4. **The switch:** Cloudflare → this project → **Settings** → **Variables and Secrets** → **Add** → type **Text**, name `APP_HOST`, value `app.delhischoolofretail.com` (Production) → Save → **Deployments** → **Retry deployment** on the latest one.
5. Check: `delhischoolofretail.com/courses.html` should now open on `app.delhischoolofretail.com`, and `app.delhischoolofretail.com/` should open the learner home. To undo, delete the `APP_HOST` variable and retry the deployment.

## Folder structure

```
delhischoolofretail/
├── index.html, about.html, contact.html, hire.html, blog.html, blog/  # website
├── terms.html, privacy.html, refund.html, shipping.html, data-protection.html
├── verify.html, resume-view.html, 404.html                           # website (public checks)
├── learn.html, login.html, instructor-login.html, courses.html, course.html,
├── dashboard.html, leaderboard.html, resume.html, practice.html, instructor.html, offline.html   # app
├── assets/  (style.css, blog.css, icons/, screens/, blog/ covers, og/ share image)
├── js/      (sites.js, util.js, theme.js, pdf-reader.js, vendor/pdfjs/, firebase.js, public-db.js, game.js, forms.js, business.js, blog-posts.js, ...)
├── functions/  (_middleware.js router, api/ server code, sitemap.xml.js, ads.txt.js)
├── _headers, _redirects, _routes.json, manifest.webmanifest, sw.js, robots.txt, favicon.ico
├── .claude/  (Claude Code skills; never served by the website)
├── firestore.rules
└── README.md
```

The whole repo is published as-is, so don't commit anything secret here.

---

## Deploying

### Static files → Cloudflare Pages (automatic)

Every push to `main` goes live on https://delhischoolofretail.com within about a minute. Pushes to any other branch get their own preview URL (`<branch>.<project>.pages.dev`) so you can check before merging.

**One-time setup:**

1. Cloudflare dashboard → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
2. Pick the GitHub repo `utilityvivek/delhischoolofretail`.
3. Build settings:
   - **Production branch:** `main`
   - **Framework preset:** None
   - **Build command:** *(leave empty)*
   - **Build output directory:** *(leave empty — the site is at the repo root)*
4. **Save and Deploy.** You get a `*.pages.dev` URL straight away.
5. Project → **Custom domains** → add `delhischoolofretail.com` and `www.delhischoolofretail.com`. If the domain's DNS is already on Cloudflare the records are created for you; otherwise move the domain's nameservers to Cloudflare first.
6. Redirect `www` to the bare domain: domain → **Rules** → **Redirect Rules** → template *"Redirect from WWW to root"* (301, preserve query string).
7. Domain → **SSL/TLS** → **Edge Certificates** → turn on **Always Use HTTPS**.

No cache-busting step is needed: `_headers` makes browsers revalidate HTML/CSS/JS on every visit, so a new deploy shows up on the next page load.

### Firestore rules → Firebase

Cloudflare doesn't deploy these — the static site won't work until they're deployed to Firebase. Do this once (and again whenever `firestore.rules` changes):

```bash
npm install -g firebase-tools
firebase login
cd delhischoolofretail
firebase deploy --only firestore:rules --project retail-learning-marketplace
```

If you skip this step, you'll see "missing or insufficient permissions" errors everywhere — even for things that should work like signing up. **This is the most common cause of the permission error.**

---

## Domain checklist (delhischoolofretail.com)

1. **Cloudflare Pages custom domains** — `delhischoolofretail.com`, `www.delhischoolofretail.com` and `app.delhischoolofretail.com` (see above). The router already sends `www` to the bare domain.
2. **Firebase Auth** — add `app.delhischoolofretail.com` and your `*.pages.dev` domain under Authorized domains, otherwise Google sign-in fails with `auth/unauthorized-domain`.
3. **Mailboxes** — the site links to `hello@`, `partners@`, `teach@`, `press@`, `privacy@`, `security@delhischoolofretail.com`. Cloudflare **Email Routing** (free) can forward all of them to your Gmail.

---

## Instructor uploads (Mux, Bunny.net and R2)

Instructors can upload videos, PDFs and course images straight from the course editor.

- **Videos** go from the browser straight to **Mux**, in 8 MB pieces (a piece that fails on a bad connection is sent again). `/api/upload/video` only hands out a one-time upload address, then returns the lesson's link (`https://player.mux.com/<playbackId>`) and a key that ties the video to the instructor who uploaded it (saved with the lesson as `videoKey`).
- **Videos are locked.** Every Mux video is uploaded with a *signed* playback policy, so its link plays nothing on its own. The lesson page asks `/api/media/video-token` for a player link that works for 6 hours, and the server gives one only to the course's instructor or a learner enrolled in the course (who has paid or has a sponsor, if the course has a price). It also refuses a video whose key doesn't match the course's instructor, so nobody can borrow another instructor's video into their course. In the editor, **Preview** opens the instructor's own upload the same way.
- **Playback is capped at 720p**: plenty on a phone, and cheaper to deliver. Mux stores what it is sent, so a 720p upload is stored at the 720p rate and a 1080p one at the higher 1080p rate. Ask instructors to export lessons at 720p.
- **Viewing statistics (Mux Data)**: each play is tagged with the lesson (`courseId/lessonId`) and the learner's account id (no name or email). See them in the Mux dashboard → Data.
- **Lessons made before Mux** keep playing from Bunny Stream (the old player), unlocked, until their video is re-uploaded. New uploads always go to Mux.
- **PDFs** go through `/api/upload/file` into a **Bunny Storage** zone and are served from its Pull Zone (up to 50 MB).
- **Images** (course hero images and company logos, up to 10 MB) go through the same endpoint into the **Cloudflare R2** bucket bound as `COURSE_IMAGES`, served from its custom domain. Until that binding exists they go to Bunny Storage like PDFs. Images uploaded earlier stay on Bunny and keep working.
- **Deleting**: instructors can delete or replace what they uploaded. `/api/upload/delete` removes the video from Mux (or Bunny Stream) or the file from Bunny Storage or R2, and only for files the same instructor uploaded. Saved files are deleted only after the change is saved; deleting a lesson or course deletes its media too.
- Every upload checks the caller's Firebase sign-in **and** that `users/{uid}.role == "instructor"`.
- Server code lives in `functions/` (Cloudflare Pages Functions); the Mux calls and signing are in `functions/_lib/mux.js`. Mux and Bunny keys are **never** in the website code.

**Mux setup (once):**

1. Mux dashboard → **Settings → Access Tokens → Generate new token**: environment *Production*, permission **Mux Video: Read and Write**. Copy the *Token ID* and *Token Secret* (the secret is shown only once).
2. Mux dashboard → **Settings → Signing Keys → Generate new key**, for **Video**, in the same environment. Copy the *Signing Key ID* and the *Private Key* (shown only once; paste it exactly as Mux shows it).
3. Make up a long random text (40+ characters, e.g. from a password manager) for `VIDEO_KEY_SECRET`. **Never change it**: every Mux lesson's key is made with it, and changing it stops those videos playing until they are uploaded again.
4. Cloudflare dashboard → Workers & Pages → your Pages project → **Settings → Variables and Secrets** → add these five for *Production* (and *Preview* if you test there), type **Secret**, then redeploy:

| Name | What it is |
|---|---|
| `MUX_TOKEN_ID` | Access token → *Token ID* |
| `MUX_TOKEN_SECRET` | Access token → *Token Secret* |
| `MUX_SIGNING_KEY_ID` | Signing key → *Signing Key ID* |
| `MUX_SIGNING_KEY` | Signing key → *Private Key* |
| `VIDEO_KEY_SECRET` | The random text from step 3 |

The video pass also reads the course and the learner's enrolment from the database, so `FIREBASE_SERVICE_ACCOUNT` (see *Progress is recorded by the server*) must be set too.

**Bunny setup (PDFs, and deleting videos uploaded before Mux):** same place, use "Encrypt" for the keys:

| Name | Where to find it in Bunny |
|---|---|
| `BUNNY_STORAGE_ZONE` | Storage → your zone's name |
| `BUNNY_STORAGE_PASSWORD` *(secret)* | Storage → your zone → FTP & API Access → *Password* |
| `BUNNY_STORAGE_REGION` | Storage zone's main region code, e.g. `sg`, `uk`, `ny`. Leave empty for Falkenstein (DE). |
| `BUNNY_CDN_HOST` | The Pull Zone hostname connected to the storage zone, e.g. `dsr-files.b-cdn.net` |
| `BUNNY_STREAM_LIBRARY_ID` | Stream → your library → API → *Video Library ID*. Only needed to delete pre-Mux videos; remove once Bunny Stream is closed. |
| `BUNNY_STREAM_API_KEY` *(secret)* | Stream → your library → API → *API Key*. Same as above. |
| `FIREBASE_PROJECT_ID` | Optional; defaults to `retail-learning-marketplace` |

If a variable is missing, the upload (or the lesson's player) shows "Server is missing settings: …" naming it.

**Course images on R2 (once):**

1. Cloudflare dashboard → **R2 Object Storage** → **Create bucket**, e.g. `dsr-course-images` (location: Automatic).
2. The bucket → **Settings → Custom Domains → Add**: `images.delhischoolofretail.com`. Cloudflare adds the DNS record; wait until it shows *Active*. Don't use the `r2.dev` link: it is rate-limited and meant for testing.
3. Workers & Pages → your Pages project → **Settings → Bindings → Add → R2 bucket**: variable name `COURSE_IMAGES`, bucket `dsr-course-images`.
4. Same project → **Settings → Variables and Secrets → Add**: `R2_IMAGES_HOST` = `images.delhischoolofretail.com` (plain text).
5. Do steps 3–4 for both *Production* and *Preview*, then redeploy (Deployments → latest → Retry deployment).

No R2 API keys are needed: the binding gives the server direct access. No CORS or `_headers` change either: images load in `<img>` tags, which the site's CSP already allows from any https address.

---

## Gamification (XP, levels, badges, leaderboards)

Code: `js/game.js`. Learners earn XP the first time they finish something:

| Action | XP |
|---|---|
| Lesson finished | 10 |
| Quiz answer right on the first try | 5 each, +10 if all right |
| Course finished | 100 |
| First lesson of the day (streak) | 5 |

- **Levels:** Trainee (0), Floor Pro (200), Store Star (600), Shift Lead (1200), Store Captain (2000), Retail Legend (3500).
- **Badges:** First step, Certified, Hat-trick, Five star, Sharp shooter, Week warrior, Month master, Specialist, Path finisher.
- **Streak freezes:** one is added every Monday (up to 2 banked). A missed day uses one automatically.
- **Leaderboards** (`leaderboard.html`): people and stores, this week (resets Monday) or all time. Learners set their store in My learning → Profile, and can hide themselves.
- Learners who joined before XP existed get 10 XP per finished lesson and 100 per finished course the first time they open the site.

Rules live in `js/game-rules.js`, shared by the browser and the server.

### Progress is recorded by the server

Once set up, only the server writes lesson progress, quiz scores, XP, streaks, badges, certificates and leaderboard rows (`functions/api/progress/lesson.js`, `functions/api/game/sync.js`, `functions/api/certificate/issue.js`). It checks the learner is enrolled, grades quizzes itself, counts each lesson once (in a transaction, so a double tap can't count twice), and refuses a lesson finished within 10 seconds of the previous one. The Firestore rules block browsers from writing any of this.

**One-time setup (about 5 minutes):**
1. Google Cloud console → project **retail-learning-marketplace** → **IAM & Admin → Service accounts → Create service account**. Name it `dsr-progress`, give it the role **Cloud Datastore User** (nothing else), finish.
2. Open it → **Keys → Add key → Create new key → JSON**. A `.json` file downloads.
3. Open the file in Notepad/TextEdit, select all, copy.
4. Cloudflare → Workers & Pages → the project → **Settings → Variables and Secrets → Add**: type **Secret**, name `FIREBASE_SERVICE_ACCOUNT`, paste, save. Then **Deployments → Retry deployment** on the latest one.
5. Open `https://delhischoolofretail.com/api/status`. It should say **Server progress is on**.
6. Publish the updated `firestore.rules` in Firebase (Firestore → Rules → Publish).
7. Delete the downloaded `.json` file. The key now lives only in Cloudflare.

Until step 4, the server answers "not-configured" and the site saves progress the older, in-browser way, so nothing breaks during the switch. If the key ever leaks, delete it under Service accounts → Keys and create a new one.

## Resumes (verifiable by employers)

- `resume.html`: learners build a resume. Their Delhi School of Retail certificates are added automatically; they add summary, work experience, education, skills, languages and job preferences. Three A4 templates (Classic, Modern, Minimal) in `assets/resume.css`, rendered by `js/resume.js`. **Download PDF** uses the browser's print dialog ("Save as PDF"), so text stays sharp and selectable; the preview shows where pages break and warns past 2 pages.
- Each saved resume gets a **Resume ID** (`R` + 8 characters, e.g. `RVP-7EM-5YJ`), printed with a QR code on the PDF.
- `resume-view.html?id=…` is the employer view: it checks every listed certificate live against `certificates/{id}` (same owner) and marks it Verified; work history, education and contact details are labelled as written by the learner. `verify.html` accepts Resume IDs too.
- Data: `resumes/{resumeId}` (public by ID, never listable) and `users/{uid}.resumeId` + `resumeContact`. Certificates are issued only by the server, so a Verified certificate on a resume is trustworthy. Phone and email are stored on the public doc only if the learner turns on "Show my phone and email"; the rules enforce this. **Publish the updated `firestore.rules`.**

## Who lands where

| Who | Home | Logo, "Home" link and app start go to |
|---|---|---|
| Visitor (signed out) | `index.html` on the website; `courses.html` at `app.delhischoolofretail.com/` | `index.html` |
| Learner | `learn.html`: next lesson, streak, level, shortcuts, next courses | `learn.html` |
| Instructor | `instructor.html`: numbers, getting-started checklist, courses with Live/Draft status | `instructor.html` |

`index.html` (the website) looks the same for everyone and has no sign-in. On the app, `login.html` sends learners to `learn.html` and instructors to `instructor.html` after sign-in (or back to the page they came from); `app.delhischoolofretail.com/` opens the Courses page (with Sign in and Join free in the menu) for new visitors, `learn.html` for learners and `instructor.html` for instructors. It tells them apart by the `dsr_app` cookie set at sign-in; each page still checks sign-in itself.

The website always shows the full footer; app pages show a slim footer to signed-in people. To avoid the menu switching a moment after each page loads, pages draw it from a small note in the browser (`dsr-nav` in localStorage: name, email, photo, role, streak and XP) that's saved when someone signs in and cleared when they sign out. The menu stays hidden until it's drawn, and is corrected if sign-in turns out to have changed.

Courses with no lessons are drafts: they're hidden from the Courses page and from paths until a lesson is added. Instructor numbers (learners and certificates per course) come from `/api/instructor/stats`, which returns counts only.

## Installable app (PWA) and app stores

- `manifest.webmanifest`: name, colours, start page (`/learn.html`), icons (`assets/icons/`, including maskable ones for Android), screenshots (`assets/screens/`) and shortcuts.
- `sw.js`: pages load from the network first and fall back to the last saved copy or `offline.html`; our CSS, JS and images load from the saved copy and refresh in the background. It never touches other websites (Firebase, videos, payments) or `/api/`. Bump `VERSION` in `sw.js` to clear old saved files.
- App pages link the manifest and set the iPhone home-screen tags; the website has none, and removes any service worker left from before the split. The learner home shows an "Install" card when the browser offers it (on iPhone it explains Share → Add to Home Screen).

**Making store apps with PWABuilder**
1. Open [pwabuilder.com](https://www.pwabuilder.com), enter `https://app.delhischoolofretail.com` (the app, not the website) and start. The manifest, service worker and security checks should all pass.
2. Choose **Package for stores → Android**. Use a package ID like `com.delhischoolofretail.app`. Download the zip; it has the app bundle (`.aab`), a **signing key** and `assetlinks.json`.
3. Keep the signing key and its passwords somewhere safe and private. You need them for every future update, and they must never go into this repo or a chat.
4. Put `assetlinks.json` in this repo at `.well-known/assetlinks.json` and deploy (it's then served at `app.delhischoolofretail.com/.well-known/assetlinks.json`), so the Android app opens without a browser bar. (`_headers` already serves it as JSON.)
5. Upload the `.aab` in Google Play Console. PWABuilder can also make Microsoft Store and iOS packages.

To refresh the screenshots or icons after a redesign, regenerate the PNGs at the same sizes (phone 1080×1920, wide 1920×1080; icons 96, 192, 512, 1024 and maskable 192/512 with the logo inside the middle 80%).

## Payments, policies and company pages

### Business details (fill these in before applying to Razorpay)
`js/business.js` holds the legal name, address, phone, GSTIN, Grievance Officer and support emails. Every policy page, the contact page and the footer read from it, and anything left empty stays hidden. Use the same legal name and address as on your PAN, GST and bank account.

### Policy pages
`terms.html`, `privacy.html` (written for the DPDP Act, 2023), `refund.html` (cancellation and refunds), `shipping.html` (digital delivery), `data-protection.html` (data rights and requests, Grievance Officer), plus `about.html` and `contact.html`. They link to each other at the top. **Have a lawyer review them** before you rely on them: refund windows, the 12-month access period, the 18+ age limit and New Delhi courts are defaults to confirm.

### Forms → `leads` collection
Contact (including "Pay for my team's courses"), campus hiring (`hire.html`), data requests, practice-lab waitlist and "tell me when I can buy" all post to `/api/lead` (`functions/api/lead.js`), which saves them to the `leads` collection with `status: "new"`. Read them in Firebase console → Firestore → `leads`. Browsers can't read or write that collection. The endpoint checks fields, requires the consent box, ignores bots (hidden `website` field), only accepts posts from this site, and allows 5 messages per visitor every 10 minutes (the IP is stored only as a hash in `rate/`). It needs `FIREBASE_SERVICE_ACCOUNT`; without it, forms open the visitor's email app instead.

### Paid courses
Instructors set **Price (₹)** on a course (0 = free). Paid courses show the price on cards and the course page; "Buy" opens a sheet that, until Razorpay is live, offers "Tell me when I can buy" and "Ask my employer to pay for it", which hands the learner a ready-made message for their manager (the phone's share sheet, or copied to the clipboard) with the course link and the "Pay for my team's courses" contact form. An employer who pays gets the seat unlocked by us (the enrollment's `sponsorId`). Firestore rules stop browsers enrolling in a course with a price, and the progress server refuses lessons in a paid course unless the enrollment has `paidAt` or `sponsorId` (set only by the server, after payment or sponsorship). Lesson videos uploaded to Mux are locked: a priced course's videos play only for learners whose enrollment has `paidAt` or `sponsorId` (`/api/media/video-token`). **Before charging for a course**, re-upload any lesson video it still has on Bunny Stream: those links are still readable from the public course data and play for anyone.

### Practice lab (`practice.html`)
The page for the POS, stockroom, CRM and work-email practice tools: the flow, who can use what (first task free; full lab with a paid plan or a seat paid for by your employer), and an early-access list. The tools themselves aren't built yet.

## Menu, dark mode and motion

- **Menu:** desktop shows the links with the current page in a soft pill, a moon/sun button, and (signed in) a profile menu with Light / Dark / Auto. Phones get a full-screen menu (☰) with the same choice, Sign in next to ☰ for visitors, and a bottom tab bar when signed in. All drawn by `applyAuthToNav` in `js/util.js`.
- **Dark mode:** `js/theme.js` runs in every page's `<head>` before anything is drawn, so there's no flash. It follows the phone or computer until someone picks Light or Dark, and remembers that choice on the device (`dsr-theme` in localStorage; Auto clears it). Colours are the variables at the top of `assets/style.css`; dark values are under `:root[data-theme="dark"]`. Panels drawn in ink or lime (footer, toasts, badges, lime buttons) keep their light-theme colours in dark mode through one rule per stylesheet: add a new panel's selector to that rule if it should stay as it is.
- **Motion:** menus fade and slide, taps give a small press, the buy sheet rises (from the bottom on phones). Everything is switched off for people who turn on "reduce motion" on their device.

## Blog

`blog.html` lists the posts, newest first, with topic buttons to filter them. Each post is a plain HTML file in `blog/` (address `/blog/<name>`), with its own illustration in `assets/blog/<name>.png` (1200×630, also the share image). Posts carry their own title, description, canonical link, share tags, dates, article data for Google and a **Sources** list at the end. `js/blog-posts.js` lists them for the sitemap (with dates), and `blog/feed.xml` is an RSS feed.

Some posts are in Hindi: their page says `lang="hi"`, they show in the **हिंदी** topic, and the Hindi font (Noto Sans Devanagari, in `assets/fonts/`, open font licence) is self-hosted and only downloads on pages with Hindi text.

To add a post: copy an existing post, change the text, title, description, dates, sources and cover, then add a card to `blog.html` (keep its `data-cat` topic), a line to `js/blog-posts.js` and an item to `blog/feed.xml`. Link to two or three related posts and get two older posts to link back. Give every post its own publish date. (Or ask Claude to generate it the same way the others were.)

## SEO, AdSense and the favicon

- `/sitemap.xml` (`functions/sitemap.xml.js`) lists the website pages, blog posts, Courses, Practice lab and every live course, and is linked from `robots.txt`. Submit it in Google Search Console (verify the domain there through Cloudflare DNS).
- Website pages have a canonical link and share tags (`og:`/Twitter, image `assets/og/default.png`); the home page describes the organisation for Google. Personal pages (learner home, dashboard, resume, sign-in, instructor) are marked `noindex`.
- Favicon: `favicon.ico` (16/32/48 px) plus the SVG logo.
- **AdSense, once approved:** in Cloudflare Pages → Settings → Variables, add `ADSENSE_CLIENT` = your publisher ID (`ca-pub-…`) and redeploy. Then the ownership tag appears on every website page, Auto ads load on the blog only (never in the app or courses), and `/ads.txt` is served automatically. The blog pages have their own, looser security policy in `_headers` so Google's ad scripts can load. The privacy policy already explains ad cookies. If visitors from Europe or the UK matter, turn on Google's consent message in AdSense → Privacy & messaging.

## First-time Firebase setup

1. https://console.firebase.google.com → project `retail-learning-marketplace`.
2. **Authentication** → Sign-in method → enable **Google**. Email/Password can be left disabled (or enabled but unused — the UI only surfaces Google).
3. **Authentication** → Settings → **Authorized domains** → add:
   - `delhischoolofretail.com`
   - `www.delhischoolofretail.com`
   - your `<project>.pages.dev` domain (and any other domain you serve from)
   - Without this, sign-in fails with `auth/unauthorized-domain`. Localhost is included by default.
4. **Firestore Database** → create database in production mode → region `asia-south1`.
5. Deploy rules (see above).

---

## Creating an instructor account

No public instructor signup — manual provisioning only.

1. Have the person sign in at `/login.html` with Google. This creates `users/{uid}` with `role: "learner"`.
2. Firebase Console → Firestore → `users` → find their doc by email.
3. Edit the `role` field from `learner` to `instructor`. Save.
4. They can now sign in at `/instructor-login.html`.

The Firestore rules prevent users from promoting themselves — role changes only via the Firebase Console.

---

## Sign-in flow notes

- **Google-only auth.** No password, no email verification.
- **Popup-first with redirect fallback.** On most browsers, Google sign-in opens in a popup. On in-app browsers (Instagram, Facebook, WhatsApp web view) where popups are blocked, the flow falls back to full-page redirect automatically.
- **First-time sign-in** auto-creates `users/{uid}` with `role: 'learner'` and stores `email`, `displayName`, `photoURL` from Google.
- **Existing users** signing in again don't get their user doc overwritten — `ensureUserDoc()` is idempotent.

---

## Lesson content URLs

### Video lessons → Mux

Instructors upload the video in the course editor; there is no link to paste. The lesson saves `https://player.mux.com/<playbackId>` and its `videoKey`, and plays only through `/api/media/video-token` (see *Instructor uploads*).

Lessons saved before the move keep their Bunny Stream link (`https://iframe.mediadelivery.net/embed/<library>/<video>`, or the `player.mediadelivery.net/play/...` form) and play in the Bunny player as before.

### PDF lessons

Learners read PDFs as swipe cards inside the lesson: one page per screen, progress bars on top, tap / swipe / arrow keys to turn, page pictures down the side on wide screens, and a "Handout done!" screen that marks the lesson done (+XP) and opens the next lesson. Pages are drawn by PDF.js (`js/vendor/pdfjs`, Apache-2.0) in `js/pdf-reader.js`, so there's no download button and no outside viewer. If a PDF can't be opened in the page, an "Open the PDF" link is shown instead.

Where the PDF can live:
- **Uploaded by instructors (Bunny Storage):** works once Bunny sends CORS headers. In Bunny → your Pull Zone → Headers, turn on **Add CORS headers** and make sure `pdf` is in the extension list. Without it, learners get the "Open the PDF" link.
- **This repo:** put the file in `pdfs/`, push, and use its URL (Cloudflare Pages limit: 25 MB per file). Works on both addresses with no setup.
```
https://delhischoolofretail.com/pdfs/your-document.pdf
```
A PDF on any other host must send CORS headers and be added to `connect-src` in `_headers`.

### Course hero image → this repo

Optional. Put it in `course-images/`, push, and use its URL to a JPG/PNG, recommended 1600×600px:
```
https://delhischoolofretail.com/course-images/your-image.jpg
```
Renders as the dark course header background. If empty, the header is solid black.

### Quiz lessons

No URL needed. Add the question + 2 options + which is correct. Marked done after the learner answers (correctness doesn't gate progress).

---

## Firestore schema

```
users/{uid} {
  email, phone, city,
  role: 'learner' | 'instructor',
  createdAt
}

courses/{courseId} {
  title, description, category, emoji,
  heroImageUrl,                  // optional, e.g. /course-images/... URL
  instructorId, instructorName,
  lessons: [
    { id, type: 'video'|'pdf'|'quiz', title,
      bunnyUrl?, videoKey?, duration?,   // bunnyUrl: the video or PDF link (named before Mux); videoKey: who uploaded the video
      quiz?: { question, optionA, optionB, correct } }
  ],
  createdAt
}

enrollments/{uid}_{courseId} {
  userId, courseId,
  courseTitle, courseCategory, courseEmoji,
  enrolledAt,
  completedLessons: [lessonId, ...],
  completed: bool,
  completedAt?
}
```

---

## Local development

```bash
cd delhischoolofretail
python3 -m http.server 8000
```

Open http://localhost:8000. Firebase works against the live project — `localhost` is in the Authorized domains list by default.

---

## Debugging "missing or insufficient permissions"

Most common causes, in order:

1. **Firestore rules not deployed.** Run `firebase deploy --only firestore:rules`.
2. **Domain not authorized in Firebase Auth.** Add `delhischoolofretail.com` under Authentication → Settings → Authorized domains.
3. **User doc doesn't exist for that auth user.** Old test accounts that were created outside the signup flow won't have a `users/{uid}` doc. Delete those auth accounts in Firebase Console → Authentication → Users, and have the person sign up fresh.

Open the browser DevTools Console (F12). Errors are now logged with the exact Firestore error code and which call failed (`[dashboard load]`, `[signup error]`, `[instructor load]`, etc).
