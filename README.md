# delhischoolofretail.com

Free learning marketplace for India's retail workforce.

Static site (HTML + CSS + vanilla JS modules). Hosted on **DirectAdmin shared hosting**.
**Firebase** handles auth + database (called from the browser via SDK CDN — no backend code).

- **Videos:** Bunny.net Stream
- **PDFs:** DirectAdmin (same server as the site)
- **Course hero images:** DirectAdmin (same server as the site)

---

## Folder structure

```
delhischoolofretail/
├── index.html              # landing
├── login.html              # learner signin/signup
├── instructor-login.html   # instructor-only signin
├── courses.html            # browse + search + filter courses
├── course.html             # course detail + lesson player
├── dashboard.html          # learner dashboard
├── instructor.html         # instructor portal
├── assets/
│   └── style.css
├── js/
│   ├── firebase.js
│   └── util.js
├── .htaccess               # Apache config (HTTPS, caching, security)
├── firestore.rules         # security rules — deploy via Firebase CLI
└── README.md
```

---

## Deploying

### Static files → DirectAdmin

**Before uploading, run the cache-bust script** so browsers fetch fresh CSS/JS:

```bash
cd delhischoolofretail
./bump-version.sh
```

This appends a fresh `?v=YYYYMMDD-HHMMSS` to every `style.css`, `firebase.js`, and `util.js` reference across all HTML files. Skip this step and your users will keep seeing stale code from their browser cache for up to 7 days (per the `.htaccess` rules).

Then upload everything in this folder to `public_html/` via DirectAdmin's File Manager or FTP.

```
public_html/
├── index.html
├── courses.html
├── ... (all .html files)
├── assets/style.css
├── js/firebase.js
├── js/util.js
└── .htaccess
```

The `.htaccess` file forces HTTPS, sets cache headers, and adds basic security headers. Make sure DirectAdmin's File Manager shows hidden files so you can see and upload it.

### Firestore rules → Firebase

The static site won't work without the Firestore rules being deployed. Even if you've never deployed via CLI before, do this once:

```bash
npm install -g firebase-tools
firebase login
cd delhischoolofretail
firebase deploy --only firestore:rules --project retail-learning-marketplace
```

If you skip this step, you'll see "missing or insufficient permissions" errors everywhere — even for things that should work like signing up. **This is the most common cause of the permission error.**

---

## Domain setup (delhischoolofretail.com)

1. **DNS** — point `delhischoolofretail.com` and `www.delhischoolofretail.com` (A record / CNAME) to your DirectAdmin server.
2. **DirectAdmin** — add the domain, enable **Let's Encrypt SSL** for both `delhischoolofretail.com` and `www.delhischoolofretail.com`. The `.htaccess` forces HTTPS and redirects `www` to the bare domain, so SSL must work first.
3. **Upload** — everything in this repo (except `README.md`, `firestore.rules`, `bump-version.sh`, `retailschool.zip`) goes into `public_html/`.
4. **Firebase Auth** — add both domains under Authorized domains (see below), otherwise Google sign-in fails with `auth/unauthorized-domain`.
5. **Mailboxes** — the site links to `hello@`, `partners@`, `teach@`, `press@`, `privacy@`, `security@delhischoolofretail.com`. Create them (or forwarders) in DirectAdmin → E-mail Accounts / Forwarders.

---

## First-time Firebase setup

1. https://console.firebase.google.com → project `retail-learning-marketplace`.
2. **Authentication** → Sign-in method → enable **Google**. Email/Password can be left disabled (or enabled but unused — the UI only surfaces Google).
3. **Authentication** → Settings → **Authorized domains** → add:
   - `delhischoolofretail.com`
   - `www.delhischoolofretail.com`
   - any other domain you serve from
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

### Video lessons → Bunny.net Stream

Paste **either** format — the player auto-converts:

- **Share/play URL:** `https://player.mediadelivery.net/play/<library>/<video>`
- **Iframe embed URL:** `https://iframe.mediadelivery.net/embed/<library>/<video>`

### PDF lessons → DirectAdmin

Direct URL to the PDF:
```
https://delhischoolofretail.com/pdfs/your-document.pdf
```

### Course hero image → DirectAdmin

Optional. Direct URL to a JPG/PNG, recommended 1600×600px:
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
  heroImageUrl,                  // optional, DirectAdmin URL
  instructorId, instructorName,
  lessons: [
    { id, type: 'video'|'pdf'|'quiz', title,
      bunnyUrl?, duration?,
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
