# delhischoolofretail.com

An AI-powered learning platform built for retail employees in India, on two addresses served by **one Cloudflare Pages project** from this repo:

| Address | What lives there |
|---|---|
| **delhischoolofretail.com** (the website) | Home, about, contact, campus hiring, blog, policies, certificate and resume verification. No sign-in and no Firebase library: it reads public course and certificate data directly. |
| **app.delhischoolofretail.com** (the app) | Sign-in, courses and lessons, certificates, the learner's Me page, leaderboard, resume builder, practice lab, instructor portal. The installable app (PWA) lives here. |

- **Which page lives where:** `js/sites.js` (one list, used by the browser and the server).
- **The app never sends people to the website.** Help, about, campus hiring, policies and certificate or resume checks (`SHARED_PAGES` in `js/sites.js`) open on both addresses, each with that address's own menu and footer; their canonical link names the website, so Google keeps one copy. Only the website's home page and the blog are website-only, and the app doesn't link to them: `index.html` on the app is the app's own front door. The links learners send to employers (certificate and resume checks) still use the website address.
- **Routing:** `functions/_middleware.js` sends a page asked for on the wrong address to the right one (old links and bookmarks keep working), opens the courses at `app.delhischoolofretail.com/`, rewrites links between the two to full addresses, and keeps personal app pages out of search results. `_routes.json` keeps images, CSS and JS from going through it.
- **Anywhere else** (your computer, `*.pages.dev` preview links) everything is served from one address, as before.
- **Sign-in** happens only on the app. Learners signed in before the split sign in once more on the app. The app leaves a small `dsr_app` cookie (role only) on `.delhischoolofretail.com` so the website can show "Open my learning" instead of "Sign in".
- **Firebase** handles sign-in and the database; **Mux** hosts videos; **Cloudflare R2** hosts images and PDFs.

### Switching on app.delhischoolofretail.com (one time)
The split is **off** until step 3, so the live site keeps working on one address while you set this up.
1. **Cloudflare** → Workers & Pages → this project → **Custom domains** → **Set up a custom domain** → `app.delhischoolofretail.com` → Activate. (DNS on Cloudflare: the record is created for you.)
2. **Firebase console** → Authentication → **Settings** → **Authorized domains** → **Add domain** → `app.delhischoolofretail.com`. Without this, Google sign-in on the app fails with `auth/unauthorized-domain`.
3. **The switch:** Cloudflare → this project → **Settings** → **Variables and Secrets** → **Add** → type **Text**, name `APP_HOST`, value `app.delhischoolofretail.com` (Production) → Save → **Deployments** → **Retry deployment** on the latest one.
4. Check: `delhischoolofretail.com/courses.html` should now open on `app.delhischoolofretail.com`, and `app.delhischoolofretail.com/` should open the courses. To undo, delete the `APP_HOST` variable and retry the deployment.

## Folder structure

```
delhischoolofretail/
├── index.html, about.html, contact.html, hire.html, blog.html, blog/  # website
├── terms.html, privacy.html, refund.html, shipping.html, data-protection.html
├── verify.html, resume-view.html, 404.html                           # website (public checks)
├── learn.html, login.html, instructor-login.html, courses.html, course.html,
├── dashboard.html, leaderboard.html, resume.html, practice.html, instructor.html, offline.html   # app
├── assets/  (style.css, kit.css, blog.css, icons/, screens/, blog/ covers, og/ share image)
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

Cloudflare doesn't deploy these. After a change to `firestore.rules` is live on the site, publish it:

```bash
curl -X POST https://app.delhischoolofretail.com/api/rules
```

The server (`functions/api/rules.js`) sends the live site's `firestore.rules` to Firebase, using the `FIREBASE_SERVICE_ACCOUNT` key. Google refuses rules with mistakes in them, so the working ones stay. Opening that address in a browser only reports whether the published rules match (`"same": true`). To go back to older rules: Firebase console → Firestore → Rules → history. Claude does this after every rules change (see `CLAUDE.md`).

If you skip this step, you'll see "missing or insufficient permissions" errors everywhere — even for things that should work like signing up. **This is the most common cause of the permission error.**

---

## Domain checklist (delhischoolofretail.com)

1. **Cloudflare Pages custom domains** — `delhischoolofretail.com`, `www.delhischoolofretail.com` and `app.delhischoolofretail.com` (see above). The router already sends `www` to the bare domain.
2. **Firebase Auth** — add `app.delhischoolofretail.com` and your `*.pages.dev` domain under Authorized domains, otherwise Google sign-in fails with `auth/unauthorized-domain`.
3. **Mailboxes** — the site links to `hello@`, `partners@`, `teach@`, `press@`, `privacy@`, `security@delhischoolofretail.com`. Cloudflare **Email Routing** (free) can forward all of them to your Gmail.

---

## Instructor uploads (Mux + Cloudflare R2)

Instructors can upload videos, PDFs and course images straight from the course editor.

- **Videos** go from the browser directly to **Mux** (sent in chunks, up to 4 GB). The server only hands out a one-time upload address that works for 6 hours. The lesson stores `mux:<asset ID>`, which plays nothing by itself.
- **PDFs** (up to 50 MB) and **images** (course hero images and company logos, up to 10 MB) go through `/api/upload/file` into the **Cloudflare R2** bucket bound as `COURSE_IMAGES`, in the folders `pdfs/` and `course-images/`. They are served from the bucket's custom domain.
- **Deleting**: instructors can delete or replace what they uploaded. `/api/upload/delete` removes the file from Mux or R2, and only for files the same instructor uploaded. Saved files are deleted only after the change is saved; deleting a lesson or course deletes its media too.
- Every upload checks the caller's Firebase sign-in **and** that `users/{uid}.role == "instructor"`.
- Server code lives in `functions/` (Cloudflare Pages Functions). The Mux keys are **never** in the website code.

**Setup (once):** Cloudflare dashboard → Workers & Pages → your Pages project → **Settings → Variables and Secrets** → add these for *Production* and *Preview* (use "Encrypt" for the ones marked secret), then redeploy:

| Name | Where to find it |
|---|---|
| `MUX_TOKEN_ID` | Mux → Settings → **Access Tokens** → Generate new token, with Mux Video **Read** and **Write** |
| `MUX_TOKEN_SECRET` *(secret)* | Shown once, with the token ID |
| `MUX_SIGNING_KEY` | Mux → Settings → **Signing Keys** → Generate new key, for Video, in the same Mux environment as the token. This is the key's ID |
| `MUX_PRIVATE_KEY` *(secret)* | Shown once, with the signing key. Paste all of it (the long base64 text, or the contents of the `.pem` file) |
| `FIREBASE_PROJECT_ID` | Optional; defaults to `retail-learning-marketplace` |

If a variable is missing, the upload shows "Server is missing settings: …" naming it.

**Images and PDFs on R2 (once):**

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
- **Leaderboards** (`leaderboard.html`): people and stores, this week (resets Monday) or all time. Learners set their store in Me → Settings, and can hide themselves.
- Learners who joined before XP existed get 10 XP per finished lesson and 100 per finished course the first time they open the site.

Rules live in `js/game-rules.js`, shared by the browser and the server.

### Progress is recorded by the server

Once set up, only the server writes lesson progress, quiz scores, XP, streaks, badges, certificates and leaderboard rows (`functions/api/progress/lesson.js`, `functions/api/game/sync.js`, `functions/api/certificate/issue.js`). It checks the learner is enrolled, grades quizzes itself, counts each lesson once (in a transaction, so a double tap can't count twice), and refuses a lesson finished within 10 seconds of the previous one. The Firestore rules block browsers from writing any of this.

**One-time setup (about 5 minutes):**
1. Google Cloud console → project **retail-learning-marketplace** → **IAM & Admin → Service accounts → Create service account**. Name it `dsr-progress`, give it the roles **Cloud Datastore User** and **Firebase Rules Admin** (nothing else), finish. (A key from Firebase console → Project settings → Service accounts works too, but can do much more.)
2. Open it → **Keys → Add key → Create new key → JSON**. A `.json` file downloads.
3. Open the file in Notepad/TextEdit, select all, copy.
4. Cloudflare → Workers & Pages → the project → **Settings → Variables and Secrets → Add**: type **Secret**, name `FIREBASE_SERVICE_ACCOUNT`, paste, save. Then **Deployments → Retry deployment** on the latest one.
5. Open `https://delhischoolofretail.com/api/status`. It should say **Server progress is on**.
6. Publish the rules: see *Firestore rules → Firebase* above.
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
| Visitor (signed out) | `index.html` on the website; `courses.html` at `app.delhischoolofretail.com/` | `index.html` on the website; `courses.html` in the app |
| Learner | `courses.html`: courses in progress first, then new ones | `courses.html` |
| Instructor | `instructor.html`: numbers, one next step, courses with Live/Draft status | `instructor.html` |

`index.html` (the website) looks the same for everyone and has no sign-in. On the app, `login.html` sends learners to `courses.html` and instructors to `instructor.html` after sign-in (or back to the page they came from); `app.delhischoolofretail.com/` opens the Courses page (with Sign in and Join free in the menu) for visitors and learners, and `instructor.html` for instructors. It tells them apart by the `dsr_app` cookie set at sign-in; each page still checks sign-in itself.

The website shows the full footer. The app shows a one-line footer to everyone, and its own short menu (Courses, Practice lab, Help) to people who aren't signed in (`IN_APP` in `js/util.js`). To avoid the menu switching a moment after each page loads, pages draw it from a small note in the browser (`dsr-nav` in localStorage: name, email, photo, role, streak and XP) that's saved when someone signs in and cleared when they sign out. The menu stays hidden until it's drawn, and is corrected if sign-in turns out to have changed.

Courses with no lessons are drafts: they're hidden from the Courses page and from paths until a lesson is added. Instructor numbers (learners and certificates per course) come from `/api/instructor/stats`, which returns counts only.

## Installable app (PWA) and app stores

- `manifest.webmanifest`: name, colours, start page (`/courses.html`), icons (`assets/icons/`, including maskable ones for Android), screenshots (`assets/screens/`) and shortcuts.
- `sw.js`: pages load from the network first and fall back to the last saved copy or `offline.html`; our CSS, JS and images load from the saved copy and refresh in the background. It never touches other websites (Firebase, videos, payments) or `/api/`. Bump `VERSION` in `sw.js` to clear old saved files.
- App pages link the manifest and set the iPhone home-screen tags; the website has none, and removes any service worker left from before the split. The Courses page shows signed-in learners an "Install" strip when the browser offers it (on iPhone it explains Share → Add to Home Screen).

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
Instructors set **Price (₹)** on a course (0 = free). Paid courses show the price on cards and the course page; "Buy" opens a sheet that, until Razorpay is live, offers "Tell me when I can buy" and "Ask my employer to pay for it", which hands the learner a ready-made message for their manager (the phone's share sheet, or copied to the clipboard) with the course link and the "Pay for my team's courses" contact form. An employer who pays gets the seat unlocked by us (the enrollment's `sponsorId`). Firestore rules stop browsers enrolling in a course with a price, and the progress server refuses lessons in a paid course unless the enrollment has `paidAt` or `sponsorId` (set only by the server, after payment or sponsorship). Lesson videos are locked (see *Video lessons → Mux*); a paid course's PDF links are still readable from the public course data.

### Practice lab (`practice.html`)
The page for the POS, stockroom, CRM and work-email practice tools: the flow, who can use what (first task free; full lab with a paid plan or a seat paid for by your employer), and an early-access list. The tools themselves aren't built yet.

## The learner app

Three tabs: **Courses**, **Certificates** and **Me**. On a phone each screen fits without scrolling where it can, and has one main button at the thumb (`.dock` in `assets/style.css`).

- **The look** is `assets/kit.css`, in our own colours from the tokens in `assets/style.css`. Three rules: lime is only for the one main button and "you are here"; one big thing per screen; related rows share one box. A page uses it with `<html class="kit">` and the two extra stylesheet links. The website and blog use `assets/style.css` alone.
- **Fonts** (Poppins in the app, Bricolage Grotesque on the website) are our own files in `assets/fonts/`. Don't link a font or stylesheet from another server: the page stays blank until that server answers.
- **Courses** (`courses.html`): the learner's next step is the big card (carry on, start here, or see the certificate), the other courses follow. Search, filters and the cards/list switch appear from five courses (`MANY`). `learn.html`, the old home, only forwards here.
- **A course** (`course.html`): the *journey* (every lesson as one line of steps, ending in the certificate), then the *lesson* (`&lesson=<id>`: video, PDF or quick check), then the *results* with the certificate. Back goes from a lesson to the journey.
- **Certificates and Me** (`dashboard.html`, with `?tab=completed`, `badges` or `settings`): level, streak, badges, resume, leaderboard, practice lab, settings and sign out.
- **Course pictures** are store scenes in `assets/scenes/`, picked from the course's category (`SCENES` in `js/course-look.js`). An instructor's course image replaces the scene.

## The instructor app

`instructor.html` is one page with a screen per address, so the phone's Back button works: nothing (my courses), `?course=ID` (lessons and details), `&lesson=new-video|new-pdf|new-quiz` or a lesson's ID, `?me` and `?me=profile`. Tabs: **My courses**, **Catalogue**, **Me**.

- **Details** of a course are short rows; each opens a sheet that saves only its own field (`FIELDS`).
- **A lesson** is saved in one go. Leaving a changed one asks first, and uploads that were never saved are deleted (`dropForm`). Files replaced or removed in the form are deleted only after saving.
- **Change order** shows each move at once and saves it behind the screen, one after the other.

## Menu, dark mode and motion

- **Menu:** desktop shows the links with the current page in a soft pill, a moon/sun button, and (signed in) a profile menu with Light / Dark / Auto. Phones get a full-screen menu (☰) with the same choice, Sign in next to ☰ for visitors, and a bottom tab bar when signed in. All drawn by `applyAuthToNav` in `js/util.js`.
- **Dark mode:** `js/theme.js` runs in every page's `<head>` before anything is drawn, so there's no flash. It follows the phone or computer until someone picks Light or Dark, and remembers that choice on the device (`dsr-theme` in localStorage; Auto clears it). Colours are the variables at the top of `assets/style.css`; dark values are under `:root[data-theme="dark"]`. Panels drawn in ink or lime (footer, toasts, badges, lime buttons) keep their light-theme colours in dark mode through one rule per stylesheet: add a new panel's selector to that rule if it should stay as it is.
- **Motion:** menus fade and slide, taps give a small press, the buy sheet rises (from the bottom on phones). Everything is switched off for people who turn on "reduce motion" on their device.

## Blog

`blog.html` lists the posts, newest first, with topic buttons to filter them. Each post is a plain HTML file in `blog/` (address `/blog/<name>`), with its own illustration in `assets/blog/<name>.png` (1200×630, also the share image). Posts carry their own title, description, canonical link, share tags, dates, article data for Google and a **Sources** list at the end. `js/blog-posts.js` lists them for the sitemap (with dates), and `blog/feed.xml` is an RSS feed.

Some posts are in Hindi: their page says `lang="hi"`, they show in the **हिंदी** topic, and the Hindi font (Noto Sans Devanagari, in `assets/fonts/`, open font licence) is self-hosted and only downloads on pages with Hindi text.

To add a post: copy an existing post, change the text, title, description, dates, sources and cover, then add a card to `blog.html` (keep its `data-cat` topic), a line to `js/blog-posts.js` and an item to `blog/feed.xml`. Link to two or three related posts and get two older posts to link back. Give every post its own publish date. (Or ask Claude to generate it the same way the others were.)

**Story posts** (the first three: `right-to-sit-shop-workers-india`, `big-bazaar-messy-on-purpose`, `toffee-instead-of-change-india`) tell one true story instead of explaining a topic. No contents box, no summary at the end. Use named people and places, real quotes, jumps in time, and say so when the facts are mixed or unknown. Never invent a person, a quote or a visit: every fact needs a source in the list.

## SEO, AdSense and the favicon

- `/sitemap.xml` (`functions/sitemap.xml.js`) lists the website pages, blog posts, Courses, Practice lab and every live course, and is linked from `robots.txt`. Submit it in Google Search Console (verify the domain there through Cloudflare DNS).
- Website pages have a canonical link and share tags (`og:`/Twitter, image `assets/og/default.png`); the home page describes the organisation for Google. Personal pages (dashboard, resume, sign-in, instructor) are marked `noindex`.
- **Course pages** get their own title, description, canonical link and course data from `functions/_middleware.js` (`withCourse`), read from the course itself, so search results and WhatsApp previews name the course. Lookups are kept for 5 minutes; if one takes over 1.5 seconds the page keeps its general tags. Give every course a description: it becomes the search snippet.
- **Positioning line** ("AI-powered learning for India's retail employees"): `index.html`, `about.html`, the footer in `js/util.js`, `manifest.webmanifest`, the share image and the two home screenshots in `assets/screens/`. Change them together.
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

Upload them in the course editor. Videos are **private**: when a learner opens a lesson, `/api/video/play` checks they are enrolled (and have paid, if the course has a price) and returns a player address that works for 6 hours. Instructors can watch their own videos without enrolling. The access rules are in that file and `functions/_lib/mux.js`.

- **Who owns a video** is stored on Mux (the asset's *passthrough* field holds the uploader's uid), so an instructor can't show or delete someone else's.
- **Video quality** follows your Mux account's default: *basic* on new accounts, which is free to upload. Change it in Mux → Settings.
- **Making a new signing key?** Update both `MUX_SIGNING_KEY` and `MUX_PRIVATE_KEY` and redeploy before deleting the old one, or videos stop playing.

### PDF lessons

Learners read PDFs as swipe cards inside the lesson: one page per screen, progress bars on top, tap / swipe / arrow keys to turn, page pictures down the side on wide screens, and a "Handout done!" screen that marks the lesson done (+XP) and opens the next lesson. Pages are drawn by PDF.js (`js/vendor/pdfjs`, Apache-2.0) in `js/pdf-reader.js`, so there's no download button and no outside viewer. If a PDF can't be opened in the page, an "Open the PDF" link is shown instead.

Where the PDF can live:
- **Uploaded by instructors:** works with no setup. The file is in R2, and the reader gets it through this site (`functions/pdfs/[uid]/[file].js`), so the bucket needs no CORS rules. Anyone with a PDF's link can open it, unlike videos.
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
      bunnyUrl?, duration?,       // video: mux:<asset ID>; pdf: file URL (the name is from when files were on Bunny)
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
