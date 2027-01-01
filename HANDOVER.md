# SAT AIS: handover guide

**Created and developed by [Aamer Bashir](https://www.linkedin.com/in/aamer-b-9b3575126/)**, Mathematics Department, American International School.

A free Digital SAT practice website for students of the American International School (AIS), built by the Mathematics Department.

- **Live site:** https://aamermath-ai.github.io/ais-sat/
- **Code:** https://github.com/aamermath-ai/ais-sat
- **Download everything as a ZIP:** https://github.com/aamermath-ai/ais-sat/archive/refs/heads/main.zip

---

## Careers page (careers.html)

- **What it is:** a one-stop guide for American curriculum students in the UAE after Grade 12: secure UAE careers (with sources), majors, AP courses, first jobs, certificates, job-ready routes, 16 UAE universities with entry rules and scholarship criteria, a scholarship finder (type your % / GPA / SAT), a Grade 9–12 timeline, Emirati routes and the Golden Visa.
- **How students reach it:** the fourth card, **Careers**, on the home screen next to Worksheets, SAT and ACT.
- **Editing:** `source/careers.html`. Universities are in the `U` list, career fields in `F`, the Funded projects topic (`#projects`: competitions and funding in `PJ`, yearly calendar, how-to steps and project ideas), the Research & Development topic (`#rnd`: headline numbers in `RS`, nine research areas in `RD`, career ladder, school research tips), mixed Maths + Finance / Maths + Computer Science degrees in `MX`, verified online certificates in `CT`, job-ready routes in `R`, sources in `S`; the finder rules are in `find()`. The animated background (aeroplanes between cities, falling code for ethical hacking, floating accounting symbols, a flower meadow, and on wide screens Kashmiri-embroidery side panels with paisley vines and chinar branches where birds fly to nests and feed their chicks) is the first `<script>` in the page; it pauses when the tab is hidden and shows a still picture for users who turn off motion. Each career card in the Career explorer opens with its own animated anime-style picture (drawn in code as SVG, so nothing extra downloads): the `ART` block just above "explorer" in the page script holds one scene per field key (`math`, `fin`, `tech`, `eng`, `health`, `avi`, `bus`, `energy`, `rnd`, `edu`); The 9 R&D area cards use the scenes named `r_` plus the area key (for example `r_space`), and each of the 13 sticky notes on the topic board shows a small anime picture from `NOTEART` (keyed by the note's link, e.g. `finder`). its animations stop for users who turn off motion. The page opens on a board of 11 sticky notes (one per topic, `#topics`); tapping a note opens only that topic (the URL hash is the section id, e.g. `careers.html#finder`), with "← All topics" and Previous/Next buttons. The router is the "sticky-note board" block in the page script. On phones the top menu scrolls sideways, the university table turns into cards, and the animated background is switched off. Scholarship bands change every year: re-check them each autumn. Rebuild with `python3 source/build.py`.

## Recalculating boost on worksheets

- **What it is:** a 7-second "energy drink" that bursts onto every worksheet after **3 wrong answers in a row** (at most once every 90 seconds). A night road with a GPS shows OFF ROUTE → RECALCULATING → NEW ROUTE FOUND, with big punchy lines ("Your GPS doesn't yell. It just recalculates."). It ends with a quick check (− signs, quick maths, read the question again, open the hint) and a **Recalculate** button that closes it and puts the student straight back on the question. Four message sets rotate so it stays fresh. It is not a separate page.
- **Editing:** `source/worksheet-kit.html` (search `Recalculating" boost`; messages are in `RB_SETS`). Rebuild with `python3 source/build.py`.

## Future Ready page (future.html)

- **What it is:** a student page on world news, the big problems ahead, and step-by-step career paths with free courses, projects and UAE universities.
- **How students reach it:** a red **Future Ready** band under the Worksheets, SAT and ACT cards.
- **Editing:** the page is `source/future.html` (problems in the `P` list, pathways in `PW`). Its poster and video are in `source/media/future/`. Rebuild with `python3 source/build.py`.

## MAP Mastery (mastery.html), formerly Omega Mastery

- **What it is:** free adaptive practice for **MAP Growth Math 6+** (Grades 6–9), merged with the earlier Omega Mastery course skills. Students sign in to their class, and a personal **feed** gives them rounds of 10 questions chosen for them. Each new skill opens with a **30-second lesson** (a worked example revealed step by step, read aloud), and they move up **one RIT level at a time** in each of the four MAP areas by passing a **level test**. Every round is saved on the school's Google Sheet as evidence for parents.
- **Levels:** six per area, by RIT band: L1 below 191, L2 191–200, L3 201–210, L4 211–220, L5 221–230, L6 231–240. Students start at the band of their MAP score in each area (overall score if an area is blank). Students with no MAP score take a 5-question warm-up per area.
- **Skills:** 50 skills, 2–4 per area per level (`source/mastery/mapskills.js`), each tagged with its Common Core standard and prerequisites, plus the HMH course skills (Grade 8, Grade 9 Algebra 1, Calculus). Questions are generated with random numbers, so they never run out. All text appears in Persian, Russian, Arabic, Urdu or Hindi under the English (`i18n.js`, `i18n_map.js`; every new key needs all six languages). This is our own skill list placed in RIT bands from NWEA's 2025 national norms; it does not copy NWEA's learning continuum or MAP items.
- **How mastery works (`model.js`):** Bayesian Knowledge Tracing per skill. *Proficient* = 85% likely known and at least 4 answers; *Mastered* = 95% and passed a later review (or the level test). The level test (10 questions, no hints, 8 to pass) unlocks when 80% of the level's skills are proficient. Each round mixes the weakest area, a second area and 2 "comeback" review questions (spaced after 1, 3 and 6 sessions). After 3 wrong answers in a row the feed goes back to the prerequisite skill. Answers faster than 4 seconds that are wrong count as rapid guesses: they earn no XP, and three in a row show a "slow down" card (MAP itself pauses tests for rapid guessing).
- **Engagement (research-based, no compulsive mechanics):** full-screen cards that slide up like reels, instant feedback with sound and a short animation, combo streaks, XP for learning (not speed), a weekly streak (weeks, not days), the narrated 30-second lessons, and a clear stopping point after every 10 questions. No endless scroll, random prizes, ads or class rankings.
- **Teachers (`mastery.html#teacher`, same login as `teacher.html`):**
  1. **+ New MAP class**: class name, grade, MAP term, then paste from Excel (Name, Overall RIT, Algebra, Number, Geometry, Statistics) or upload the MAP export. Each student gets a 4-digit PIN; the class gets a 6-letter code and a QR code.
  2. **Roster & PINs → Print PIN cards** (one card per student with the QR code, class code and PIN). **Show on the board** shows the code and QR full screen.
  3. **Live lesson** (refreshes every 20 seconds): who is working, questions and accuracy today, fast guesses, levels, and **Pull a small group** (skills that two or more students keep getting wrong today).
  4. **Progress**: RIT, distance from the national average, percentile, group, level per area, skills proficient and mastered, questions, accuracy, minutes, level tests; **Download CSV**.
  5. **Parent reports**: one page per student (or all students) with MAP scores, next-MAP target, levels, practice totals, questions per week, skills mastered, level tests and a dated record of every round, plus a teacher comment box. **Print / Save as PDF**.
- **Records (Google Sheet, tabs made automatically):** `MapClasses` (code, name, grade, term, teacher), `MapStudents` (one row per student: PIN, RIT scores, saved progress and totals), `MapRounds` (one row per round: date and time, student, activity, area, questions, correct, hints, seconds, XP, rapid guesses, every question as `skill:difficulty:correct:hint:seconds:review`, and level-test results). Students' progress also stays on their device and is uploaded when the connection returns.
- **One-time setup after this update:** paste the new `source/analytics/Code.gs` into Apps Script and **Deploy → Manage deployments → Edit → New version → Deploy** (same URL). Until then, students can only practise on their own device and the teacher dashboard asks for the update.
- **Editing:** `source/mastery.html` (page and styles) and `source/mastery/`: `engine.js` (course skills), `mapskills.js` (MAP skills and levels), `model.js` (mastery, levels, feed, XP), `app.js` (student screens), `teacher.js` (dashboard and reports), `i18n.js` and `i18n_map.js` (languages). Rebuild with `python3 source/build.py`.
- **Next:** more skills per level (aim for 4–6), level 7 (241+), house teams, and teacher-assigned skills.

## Translate button on worksheets (ELL support)

- **What it is:** every worksheet (lesson worksheets, builder worksheets `w.html` and term revision) has a blue **Translate** button at the bottom left. Students choose **Persian, Russian, Arabic, Urdu or Hindi**, or **English** to go back to the original.
- **How it works:** Google Translate is loaded only after a student picks a language. Maths (KaTeX), graphs and answer boxes are not translated. The choice is remembered on that device for every worksheet.
- **Editing:** `source/translate.html` (languages are the buttons and `includedLanguages`). `source/build.py` adds it to every worksheet page, so new worksheets get it automatically. Keep it on all Omega worksheets.

## Worksheet builder (contributors)

- **Giving someone access:**
  1. Add them on `admin.html` → **Teacher logins**.
  2. Tick the grades they may build for under **"Can build worksheets for"**.
  3. They log in on `teacher.html` and see a **Worksheet builder** card (`build.html`).
- **Their steps:**
  1. Upload a lesson file (PDF, Word, PowerPoint or a photo, up to 15 MB) with its grade, term, module, lesson number and title.
  2. A Claude session builds the worksheet.
  3. They check the draft, edit the questions, answers, hints and steps, preview it, then **Send for approval**.
- **Building the queue:** start a Claude session and say **"Build the queued Omega worksheets"**. The rules for the session are in `source/worksheets/BUILDER.md`.
  - Uploads are saved in your Google Drive folder **Omega uploads**.
  - Drafts come back through the folder **Omega drafts**.
- **Approving:** go to `admin.html` → **Worksheet requests** and press **Preview**, then **Approve** (or **Request changes**).
  - Approved worksheets are live at once at `worksheets/w.html?id=…`.
  - They appear on the Worksheets page and in the teachers' Assign list.
  - They include the game, the QR code and Send to my teacher.
  - **Unpublish** takes one off the site.
- **Setup:**
  1. Paste in the new `Code.gs`.
  2. Run **testEmail** once: Google asks for the new **Drive** permission (the script saves uploads to your Drive). Click Allow.
  3. Deploy a **New version**.

## Exams in lockdown mode (exam.html)

- **The paper is never in the public website.** The exam (questions, answer key and model answers) lives in your Google Drive (folder **Omega exams**) and in the Apps Script. Students receive the questions without answers, and only while the exam is open and they have typed the exam code.
- **Adding an exam:**
  1. On `admin.html` → **Exams**, upload the paper (PDF or Word) and ask Claude to "build the queued exam". Claude follows the section "Exams" in `source/worksheets/BUILDER.md`.
  2. The exam appears as **Ready**. Use **Preview** (or **Preview with answers**) to check it.
- **Running it:**
  1. Set the **duration**, an optional **opening and closing time**, and **auto-submit after N exits** (0 = never).
  2. Press **Open now**, and give students the **exam code** (or the student link).
  3. Students go to `exam.html`, type the code, and see the paper's cover (logos, details, standards, marks, instructions). They type their name and class, tick "I have read the instructions" and press **Start**.
- **Lockdown:** the exam runs full screen. Leaving it (another tab, another app, leaving full screen, reloading) shows a red warning, records the exit with its time, and can auto-submit after the number of exits you set. Copy, paste, right-click and print shortcuts are blocked. **Limits:** this is "detect and warn". It cannot stop a second device, and phones (iPhone Safari) do not support full screen, so only tab switches are detected there. Supervise the room as usual.
- **Saving and time:**
  - Answers save every few seconds and are kept on the device if the connection drops.
  - The timer comes from the server, and time up = automatic submit.
  - A student who reloads, or moves to another device, continues the same attempt.
  - **+10 min** gives one student more time, and also reopens a submitted exam.
- **Results:**
  - **Results** shows each student's status, their auto-marked multiple-choice score and their exits.
  - **Download CSV** gives every answer.
  - **Print scripts** gives one page per student, with answers, ✓/✗ for multiple choice, model answers and mark lines; save it as PDF or print it.
- **Setup:** paste the new `Code.gs`, run **testEmail** if Google asks for permissions again, then deploy a **New version**.

## Free and Pro plans

- **Students** always use everything for free.
- **Free plan (any teacher):**
  - teacher login;
  - up to **2 open class codes** with a QR code and link;
  - each student's **score** and the score distribution.
- **Pro plan:**
  - unlimited class codes;
  - Share to Teams and the board view with live joining;
  - question analysis, Re-teach flags, results by part and class, right-first-time;
  - CSV download;
  - the **Worksheet builder**.
- **The server enforces Pro**, not just the page: the class-code limit, the question-by-question data and the builder.
- **Giving Pro:**
  - **One teacher:** tick **Pro** on their row in `admin.html`.
  - **A whole school:** add its email domain to the `PRO_DOMAINS` script property, e.g. `aisschool.net` (comma-separated for several).
  - Owners (`OWNER_EMAILS`) are always Pro.
- **Requests:** schools ask for Pro with the form on `teacher.html`. Requests appear on `admin.html` → **Pro requests**, and owners get an email.
- **Payment:** there is none on the site. Agree the price with the school, then switch Pro on.

## Speed (every page)

`source/perf.py` runs at the end of `build.py` and makes every page open fast:
- **Fonts come from this site** (`fonts/`, copied from `source/vendor/fonts/`, Open Font Licence in `OFL.txt`) instead of Google Fonts: no extra connections and nothing blocks the first paint. Text shows at once and the font swaps in. To use a new Google font, add its woff2 files and a `fonts.json` entry (the files come from the `@fontsource-variable/<name>` npm package).
- **Inline code is minified** with esbuild (`tools/minify.mjs`; the build installs esbuild into `tools/node_modules` the first time, and skips this step if npm is not available). The CSP script hashes are recomputed afterwards, so edit `source/`, never the built pages.
- **Service worker** (`sw.js`, rewritten each build with a new version): the main pages (home, Worksheets, ACT, Careers, Future Ready) are kept on the device, so repeat visits open instantly. Pages are shown from the device and refreshed in the background; after a new build, an open page reloads itself once if the student has not touched it yet. `admin.html`, `build.html`, videos and other websites always use the network.
- **Future Ready** shows 1200-px WebP pictures (the full PNGs are still the download links) and the video loads only when played.

Measured on a slow phone connection (1.6 Mbps, 150 ms latency, 4× slower CPU): first paint went from about 0.8–1.1 s to 0.3–0.5 s; repeat visits come from the device in about 0.1 s.

## Omega Live (live quizzes on the board, like Wayground)

- **Teachers:** `teacher.html` → **Host a live quiz** (or open `live.html`; the teacher must be logged in on the teacher page). Pick one or more worksheets (their multiple-choice questions only), untick any questions, type the class, then choose:
  - **I control it:** everyone sees the same question. The board shows the question, its picture and the options, plus how many students have answered. **Show answers as they come in** shows the live count on each option. The answer is shown automatically when time runs out or everyone has answered (or press **Show answer**). Then come the leaderboard and **Next**.
  - **Students' own pace:** each student moves on alone; the board is a live leaderboard with every student's answer strip, class accuracy and accuracy by question.
  - Timer (none, 20, 30, 60 or 90 s), shuffled questions and options, leaderboard on or off.
- **Students** scan the QR code (opens `play.html#PIN`), or type the 6-number PIN on `join.html`, write their name and play on their phones. A PIN always contains a 0 or 1, so it never looks like a class code.
- **Results** (at the end): podium, Summary (class accuracy, needs attention, all correct, re-teach), Students × Questions (the letter each student chose), Questions (every option's count, the most common wrong answer, who still needs it), **Observer report** (print / PDF) and CSV. Earlier quizzes are listed on the set-up screen to open again.
- **Speed:** answers travel through Google Firebase (Realtime Database) as pushes, so the board updates within a fraction of a second. No Firebase SDK is loaded (`source/live/fb.js` uses Firebase's REST and streaming API).
- **Files:** `source/live/live.html` (host), `source/live/play.html` (students), `source/live/fb.js`, `source/live/live.css`, `source/live/bank.json` (questions), `source/live/firebase.json` (project keys), `source/live/database.rules.json` (security rules).
- **New worksheets:** run `python3 tools/live_bank.py` (needs Playwright + Chromium) to add their multiple-choice questions (with pictures drawn by each worksheet's own `draw()`), then rebuild.

**One-time Firebase set-up (owner, about 5 minutes, free Spark plan):**
1. Open https://console.firebase.google.com → **Create a project** (e.g. *omega-live*). Google Analytics is not needed.
2. **Build → Authentication → Get started → Sign-in method → Anonymous → Enable → Save.**
3. **Build → Realtime Database → Create database.** Location: **Singapore (asia-southeast1)** (closest to the UAE). Start in **locked mode**.
4. In the database, open the **Rules** tab, replace everything with the contents of `source/live/database.rules.json`, and press **Publish**.
5. **Project settings (gear) → General → Your apps → Web (`</>`)**, register an app called *Omega*. Copy `apiKey`, and copy the database address shown at the top of the Realtime Database page (e.g. `https://omega-live-default-rtdb.asia-southeast1.firebasedatabase.app`).
6. Put both in `source/live/firebase.json` as `{"apiKey": "…", "databaseURL": "https://…"}` and rebuild (`python3 source/build.py`). The web API key is not a secret; the security rules protect the data (students can only write their own name and one answer per question while it is open; only the teacher who made a quiz can read its answers).
- Free-plan limits (100 students connected at once, 1 GB stored) are far more than a class needs. Old quizzes can be deleted in the Firebase console (Realtime Database → `live`).

## Hosting

- **Now:** GitHub Pages (`aamermath-ai.github.io/ais-sat`). GitHub does not allow Pages to be used to run a business or SaaS, so move before charging schools.
- `_headers` (repository root) adds security and caching headers on Cloudflare Pages.
- **Recommended:** **Cloudflare Pages**, free with unlimited bandwidth. It connects to this GitHub repository and redeploys on every push.
  - Build command: none.
  - Output folder: `/`.
- **After a move:**
  1. Set `SITE_URL` in `source/build.py` (or the `OMEGA_SITE_URL` environment variable) to the new address and rebuild, so QR codes point there.
  2. Add a `SITE_URL` script property in Apps Script, so links in emails point there.

## Brand: Omega

- **Name:** Omega. The sections are **Omega SAT**, **Omega ACT** and **Omega Worksheets**.
- **Tagline:** *The last word in math.* (Ω is the last letter of the Greek alphabet.) Second line: *From algebra to calculus*.
- **Logo:** source files are in `source/brand/`.
  - `omega-tile.svg`: the full logo, a glowing Ω on a navy graph-paper tile, with a gold point and a tangent line as a calculus nod. Use it for large sizes and app icons.
  - `omega-favicon.svg`: a simplified, bolder version for small sizes (browser tab, sidebar).
  - `omega-logo-1024.png`: a high-resolution PNG for documents and slides.
- **Where they are used:**
  - `source/logo-512.png` becomes the site's `logo.png`.
  - `source/logo-180.png` becomes `apple-touch-icon.png`.
  - The marks inside the pages are embedded in `source/emir.html`, and the build copies them to every page.
- **What still names the school:** the creator page keeps your job title and the thank-you note to Ms. Shahnaz Nawaz as written. The ACT "AIST Math 1" mode keeps its name.

## 1. What the website does

| Section | What students get |
|---|---|
| **Summary** | Animated daily rings (questions, correct answers, minutes), an estimated SAT score, a progress graph, streaks, awards, a test-day countdown and a "Dream big" card with a motivating quote |
| **Practice** | Timed adaptive sets (whole syllabus, Math or Reading & Writing; by domain or skill). Each set opens in its own **test window** (full screen on computers) that warns students if they leave it and records each time in the results. All served questions are SAT Hard level, with the hardest first. Built-in Desmos calculator and reference sheet, as on test day. Step-by-step solutions after every wrong answer |
| **Formulas** | The SAT Math formula sheet with geometry diagrams, plus a mind map of every Math subtopic |
| **Desmos Practice** | The *Full SAT Desmos Guide* video, plus three tools that each open in their own window: 27 Desmos techniques with worked solutions (each with a "Try it in Desmos" calculator window beside it), the Desmos Speed Trainer and the Desmos calculator |
| **SAT guide** | Test format, timing, adaptive modules, scoring, content domains with percentages, strategies, SAT vs ACT, and official College Board resources |
| **Universities** | SAT ranges and scholarships at 50 universities (20 US, 20 UK, 10 UAE), with a score slider, a nationality filter for 10 countries and links to every official website |
| **Question Bank** | Browse every question by skill |

Themes: **Omega** (default: a live WebGL field of ~50,000 points that draws mathematical surfaces: torus, spherical harmonic, trefoil knot, saddle, Möbius strip, ripple; each section has its own surface, the pointer pushes the points away; a slim bar at the top of the page names the surface and its equation: click it for the next surface, × to close it, and choosing Omega under Appearance shows it again), Night (animated beach video), Auto, Light, Dark. Sounds can be switched off.

**Home screen:** clicking the Omega logo or name (top left, on the SAT, ACT and Worksheets pages) opens the home screen (`index.html#home`) with the three choices: Worksheets, SAT and ACT. It also appears on a student's first visit in each session. In the top right corner (it stays there while scrolling) it shows only **Appearance** and a **Sounds** switch. Moving the mouse onto Appearance (or tapping it on a phone) opens the themes: Omega, Night, Auto, Light, Dark; they stay in step with the same settings in the SAT sidebar (`#gate-theme`, `#gate-snd` in `source/emir.html`).

**Omega theme files:** the effect (canvas, top bar and script) is `source/omega-fx.html`; `build.py` adds it to `index.html`, `act.html` and `worksheets.html`. Its styles are in `source/emir.html` under `OMEGA theme`. It pauses in test windows, when the tab is hidden and under reduced motion, and phones draw fewer points.

## 2. How it works (technical summary)

- **A static website**: plain HTML, CSS and JavaScript in one file (`index.html`), with no server, database or build framework. It can be hosted anywhere that serves files (GitHub Pages, the school's web server, Netlify, Cloudflare Pages, Azure Static Web Apps…).
- **No accounts, no personal data collected.** Optional anonymous usage counts can be switched on (section 7). Each student's progress, profile name and goals are stored only in their own browser (`localStorage`). Progress does not follow a student to another device or browser, and clearing browser data deletes it.
- **Cost:** free. GitHub Pages hosting is free for a public repository.

## 3. What is in this repository

```
index.html               the website (generated from source/emir.html; do not edit by hand)
worksheets.html          the Worksheets page (generated from source/worksheets.html)
worksheets/              the interactive worksheets (generated from source/worksheets/)
admin.html               private usage dashboard (needs your admin key; see section 7)
questions.json           questions served to students (Hard level only: 2,956; 2,845 Math, 111 R&W)
data/questions-all.json  the full bank: 3,782 questions (3,562 Math, 220 R&W; easy, medium, hard)
assets/                  background video (720p and 1080p) and its poster image
logo.png, apple-touch-icon.png
tools/                   copies of the Math question generator and the figure builder
source/                  EVERYTHING NEEDED TO EDIT AND REBUILD THE SITE
  emir.html              the master source of the app (edit this one)
  build.py               rebuilds the website from source/
  bank/                  334 hand-written questions, one JSON file each
  rw_batch3a.py, rw_batch3b.py   the latest 60 SAT-Hard Reading & Writing questions (they write into bank/)
  generated_math.json    955 generated Math questions (easy, medium, hard)
  generated_math_hard2.json  2,493 more SAT-Hard Math questions (made by gen_more_math.py)
  gen_math.py            the Math question generator (exact answers, worked steps)
  gen_more_math.py       makes extra Hard Math questions without repeating existing ones
  figures.py             attaches geometry diagrams to questions
  admin.html             source of the usage dashboard
  analytics/Code.gs      the statistics backend (Google Apps Script)
  logo-512.png, logo-180.png
```

## 4. How to make changes

You need Python 3 (free) on any computer.

1. Edit `source/emir.html` (design, text, features, university data) or the questions in `source/bank/`.
2. From the repository folder, run:
   ```
   python3 source/build.py
   ```
3. Open `index.html` in a browser to check it. To test fully, serve the folder locally, for example with `python3 -m http.server`, and open http://localhost:8000.
4. Upload or commit the changed files. GitHub Pages republishes in a few minutes.

**Adding a question:** add a JSON file to `source/bank/` (format in `README.md`), then rebuild. Only questions with `"difficulty": 3` are served to students, because of the student feedback asking for Hard-only practice. To serve all levels, remove the line marked `the website serves Hard-level questions only` in `source/build.py`.

**More Math questions:** `python3 source/gen_more_math.py` makes another set of Hard questions with no repeats (change `TARGET` and `seed` inside it), or use `source/gen_math.py` for all levels.

**About the test window:** a website cannot physically stop students switching apps, so the test window works by *detecting and warning*. Leaving the window, switching tabs or apps, or exiting full screen shows a warning and is counted in the results. For real exams, a locked-down browser on school-managed devices (for example Safe Exam Browser, or Bluebook for official SAT practice) is the only true lockdown.

**University and scholarship data:** it is the `const UNIS=[...]` list in `source/emir.html`. It was checked in November 2026 and **should be reviewed every year** (for example each September), because score ranges, testing policies, scholarships and deadlines change.

**Video solutions:** the step-by-step solution shows a "Watch … in Desmos" button on questions that match a video on the Aamir Maths YouTube channel. The video plays inside Omega with YouTube's player. The list is `SOLVID` in `source/emir.html`: `id` is the YouTube video id, `from` is when the video goes public (the button stays hidden until then), `ids` are the exact questions solved in the video and `re` matches other questions with the same method. Add a line there for each new video, then rebuild.

**Home-screen video pop-up:** opening the site shows a video from the Aamir Maths channel (now "Riemann Hypothesis Decrypted"), once a day per device. It plays inside Omega with YouTube's player. To change it, edit `POPVID` and the `#frpop` text in `source/emir.html`, replace the poster in `source/media/popup/`, then rebuild.

**Night theme:** a starry night sky drawn with CSS only (no video), in `source/emir.html` (`.nightbg`).

## 5. Moving it to the school (options)

1. **Keep GitHub, give the school ownership (easiest).** The repository owner can use *Settings → General → Transfer ownership* to move it to a school GitHub account or organisation. The site keeps working at the new account's GitHub Pages address.
2. **Use a school web address** (for example `sat.ais.sch.ae`): the school's IT team adds a DNS `CNAME` record pointing to `<account>.github.io` and enters the domain under *Settings → Pages → Custom domain*.
3. **Host it on the school's own server:** copy the files in the repository root (everything except `source/` and `tools/`, which are only needed for editing) to any web folder. No server software is needed.

**Security:** see [SECURITY.md](SECURITY.md) for what has been checked, the protections built in, and the account steps the owner must take.

## 6. Things the school should review before making it official

- **Third-party content shown inside the site:**
  - The *Full SAT Desmos Guide* is a YouTube video by another creator, embedded with YouTube's privacy-enhanced player.
  - The Desmos Speed Trainer (sceptrell.github.io) is embedded with an iframe. Consider asking its author for permission and crediting them.
  - The Desmos calculator is embedded from desmos.com. For an official, high-traffic school site, Desmos offers an API with a free key for educational use, which is the recommended way to embed it.
  - Fonts load from Google Fonts.
- **Questions:** all questions are original practice items written to College Board's published Digital SAT specifications. They are not official SAT questions. "SAT" is a registered trademark of College Board, which is not affiliated with this website. The README explains that the questions are original. Before launch, add a one-line notice to the site saying the SAT is a College Board trademark and that College Board is not affiliated with the site.
- **University and scholarship information** is a guide for students. Every card links to the official website, and the page tells students to confirm details there.
- **Student data:** nothing personal is collected. The optional usage statistics (section 7) are anonymous; students should be told about them. If the school later wants teachers to see student progress, that needs logins and a database (a larger project).
- **Accessibility:** the site works on phones, tablets and computers. It supports keyboard use, light/dark modes and reduced motion.

## Feedback, reviews and "Coming soon"

- **Feedback button (every SAT, ACT and Worksheets page):** the glowing round button above the Calculator. Students, parents and teachers choose **Feedback** (with 1–5 stars), **Idea** or **Concern**, write their name (class optional) and a message.
- **Where it goes:** the "Feedback" tab of the statistics Google Sheet, and an email to `FEEDBACK_EMAIL` (Script property; comma-separated), or `OWNER_EMAILS`, or the Google account that owns the script.
- **Approving:** `admin.html` → **Feedback**. **Approve** shows a review on the home screen ("What our community says") with the name and stars, within 5 minutes. **Hide** takes it off; **Delete** removes it. Only *Feedback* whose writer ticked "Show my review… on the website" can be approved; concerns, ideas and private feedback are never shown publicly.
- **Limits:** 5 messages per device per hour and 300 per day for the whole site; text is cleaned of markup before it is saved or shown.
- **Files:** `source/feedback.html` (button, form, review wall; added to the pages by `build.py`), `source/analytics/Code.gs` (`feedbackSubmit_`, `feedbackPublic_`, `adminFeedback_`), `source/admin.html` (Feedback card).
- **After changing Code.gs:** paste it into Apps Script, then **Deploy → Manage deployments → Edit → Version: New version → Deploy** (same web-app URL).
- **Coming soon:** the home screen lists MAP Growth, CAT4 and PISA interventions and practice sets as "In development". Edit or remove the `<section class="soon">` block in `source/emir.html` when they launch.

## ACT preparation (act.html)

Opening the site shows a welcome screen once per visit, where students choose **SAT** or **ACT**; each side links to the other.

- **What it is:** a separate ACT page with the same design, theme and statistics. Practice runs in the same kind of test window as the SAT, with the same leave-the-window warnings.
- **Real test conditions:**
  - fixed sections in ACT order: English 50 Q / 35 min, Math 45 Q / 50 min, the 10-minute break, Reading 36 Q / 40 min, and optional Science 40 Q / 40 min;
  - a countdown with a five-minute warning, and automatic submission when time runs out;
  - passages beside the questions, with numbered underlined portions in English;
  - A–D / F–J answer letters, an answer eliminator, flag for review and a question navigator;
  - Desmos in Math, and no formula sheet (as on the ACT);
  - answers and explanations only after the test.
- **Scores:** estimated 1–36 per section from typical ACT conversion curves. Composite = average of English, Math and Reading; STEM = average of Math and Science.
- **Content** (all original, written to the enhanced ACT specifications):
  - Practice Form 1: English 5 passages / 50 Q, Reading 4 passages / 36 Q, Science 6 passages / 40 Q;
  - Math: a pool of 1,105 questions (SAT-bank multiple-choice items plus 330 ACT-only items: matrices, logarithms, complex numbers, sequences, exact trig values, counting and probability, circle equations, composition). A fresh 45-question set is drawn for each test, ordered easier to harder.
- **Source files:** `source/act.html` (the page), and in `source/act/`: `english_form1.py`, `reading_form1.py`, `science_form1.py`, `gen_act_math.py` and `build_act.py`. `python3 source/build.py` builds `act.html` and `act-questions.json` together with the SAT site.
- **AIST Math 1 practice (ACT International Subject Test):** 50 questions in 60 minutes, algebra and geometry heavy, with a calculator. Results are shown as a percentage, because ACT publishes no 1–36 conversion for subject tests. The questions come from `source/act/gen_aist.py`: 534 original items modelled on the topics and difficulty of the department's AIST notes and question banks, which are not copied. Each has worked steps, and many geometry questions have drawn figures.
- **ACT Math sets** follow the approximate official reporting-category mix (number and quantity, algebra, functions, geometry, statistics and probability, essential skills) and are ordered easier to harder.
- **Step-by-step solutions:**
  - every ACT question (English, Reading, Science and Math) has numbered solution steps, shown in the review after a test;
  - in **learning mode** (a drill option), the solution appears right after each answer.
- **Adding another full ACT form:** write `english_form2.py`, `reading_form2.py` and `science_form2.py` in the same format, and add them to `forms` in `build_act.py`.

## Worksheets (worksheets.html)

The welcome screen offers three choices, with **Worksheets** first, then SAT and ACT. Each page links to the other two.

- **What it is:** interactive class worksheets for Grades 6–10, organised grade → term → module. Students answer on screen, check each answer, get a hint after a wrong answer and the worked steps after a second one, and see a score they can copy or screenshot for Microsoft Teams.
- **Now on the site:** Grade 9 Algebra 1 → Term 1 → Module 3 → 3.1 Linear Equations in Standard Form (quiz, Eid Al Etihad edition), and Grade 10 Geometry → Term 1 → Module 13 → 13.1 Tangent Ratio (Eid Al Etihad edition). Grades 6–8 show "coming soon".
- **Adding a worksheet:**
  1. Put the worksheet's HTML file in `source/worksheets/` (one self-contained file; give it a "← All worksheets" link to `../worksheets.html`).
  2. Add an item to `source/worksheets-catalog.js` (grade → term → module → `{code, ws, title, sub, file}`). This one list feeds both the Worksheets page and the teacher's "Assign" picker. `ws` must equal the id in the worksheet's `window.AISWS`.
  - To let students send results to teachers, the worksheet needs three small additions (copy them from an existing worksheet): `<div id="ais-report"></div>` in its result box, `window.AISWS={id,title,grade,parts,get}`, and `document.dispatchEvent(new Event('ais-ws-change'))` at the end of its `score()` function. The build adds the "Send to my teacher" button (`source/ws-report.html`) automatically.
  3. Run `python3 source/build.py`. It builds `worksheets.html` and copies every worksheet into `worksheets/` with the same security policy as the rest of the site.
- **Scientific calculator (on every page):** the SAT, ACT and Worksheets pages and every worksheet have a "Calculator" button at the bottom right (above the tab bar on phones). It opens an iPhone-style scientific calculator beside the work (a bottom sheet on phones): degrees by default, 2nd for inverse trig and hyperbolics, powers and roots, logs, x!, nCr, nPr, |x|, π, e, EE, %, memory, Ans, S⇔D (fraction or decimal), history and keyboard input. It uses its own parser (no `eval`) and is hidden inside test windows, so SAT and ACT practice keep test-day rules (Desmos only). The build adds it from `source/calculator.html`, so new pages and worksheets get it automatically.
- **QR codes:** every worksheet gets its own QR code (`worksheets/qr/<worksheet>.svg`), made by the build with the `segno` library (`pip install segno`). Teachers show it from the QR button beside each worksheet in the list, or from the QR button inside the worksheet, and students scan it to open the worksheet straight away. The address comes from `SITE_URL` in `source/build.py`: change it if the site moves.
- **City Missions game (`source/worksheet-kit.html`, added to every worksheet by the build):** a start screen, then each part of the worksheet is a "mission" in a Dubai district on a city map. Students earn XP (+100 per correct answer, +50 on the first try, combo bonus for answers in a row), stars per mission and ranks (Rookie → Explorer → Navigator → Pro → City Legend), with sounds that can be muted. It reads the worksheet's own right/wrong feedback, so new worksheets need no extra code. The rank and XP appear in the result box and in "Copy my result". Name and class are required: the START button stays locked until both are filled in, students who clear them later get a reminder when 2 questions are left and again when they finish, and "Copy my result" asks for them first.
  - *Content rules (UAE school setting):* original artwork only, no commercial game brands or characters, no violence, weapons, crime, gambling or chance-based rewards, respectful use of the UAE flag and landmarks, and no personal data sent anywhere (progress stays in the student's browser). Keep to these rules when changing the game.
- **How-to video:** `assets/calculator-howto.mp4` (68 s, with captions; poster `assets/calculator-howto.jpg`) plays from the calculator's "How to use" button and on the Worksheets page. `source/media/calculator_howto_film.py` films it again from the live calculator if the design changes (then encode with ffmpeg as in the script's notes).

## Teacher sign-in and worksheet results (teacher.html)

- **Students** press **Send to my teacher** at the end of a worksheet. Their name, class and per-question results go to the **Worksheets** tab of the statistics Google Sheet. After the first send, new answers are sent automatically.
- **Teachers** open `teacher.html` (link on the Worksheets page) and press **Sign up** or **Log in**, which open Google's account window. Their Gmail address is their username. No passwords are stored by the site.
- **Approval:** new teachers wait until an owner approves them on `teacher.html` (Teachers panel). Owners get an email for each new request, and teachers get an email when approved. Emails in a domain listed in `TEACHER_DOMAINS` are approved automatically.
- **Dashboard:** students, average score, finished, right first time, score distribution, by part, by class, per-question analysis with "Re-teach" flags, a student table (sortable, searchable) and CSV download.
- **Wayground-style views (tabs above the dashboard, Pro):**
  - **Overview:** the tiles and charts above, plus a class-accuracy ring with *Needs attention* (below 50%), *Star performers* (all right first time) and *Re-teach* (questions below 60%).
  - **Students × Questions:** a colour grid of every student and question (green right first time, amber right after more tries with the number of wrong tries, red tried but not yet right, dashed not answered), with student scores and per-question class accuracy. Sort by score or name; click a question to highlight it.
  - **Questions:** one card per question (hardest first or worksheet order) with accuracy, a first-time / more tries / not yet / no answer bar and the names of students who still need it.
  - **Observer report:** a one-page lesson report (teacher, class, date, learning objective, results, key findings, support / nearly there / extension groups, results by part, the grid, next steps). The dashed boxes are typed in by the teacher and saved in the browser; **Print / Save as PDF** prints only the report.
  - **Live board:** a full-screen projector view that refreshes every 10 seconds: class accuracy, finished, right first time, accuracy per question and a ranked list with each student's coloured answer strip. **Hide names** shows "Student 1, 2…".
  - All of this is in `source/teacher.html` (block "Wayground-style analysis"); it uses only the data the dashboard already loads.

**Class codes, QR codes and Microsoft Teams:**
- On `teacher.html` a teacher picks a worksheet and a class (e.g. 9B4), with an optional due date, and presses **Create class code**. This makes a 6-character code (no 0/O or 1/I/L, so it is easy to read aloud) and a QR code.
- **Share** gives four ways to send it:
  - **Share to Teams:** Microsoft's own "Share to Teams" window opens. The teacher picks the class team and posts the link in a channel, or turns it into a Teams **Assignment** (Teams for Education).
  - **Show on the board:** a full-screen QR code and code for the projector. Students' names appear as they join.
  - **Copy link**.
  - **Download QR code** (a PNG to print or paste anywhere).
- Students scan the QR code, or open `join.html` and type the code. They see the teacher's name and the class, press Start, and the worksheet opens with the class filled in and locked. Their answers are sent automatically and appear under that class code in the dashboard.
- **Close** stops a code; **Reopen** starts it again. Class codes are stored in the **Assignments** tab of the Google Sheet.
- The look of the signed-out teacher page and `join.html` is in `source/landing.css` and `source/landing-ill.html` (original illustrations).
- The QR codes on the teacher page are drawn in the browser by `source/vendor/qrcode.js`, Kazuhiko Arase's QR Code Generator (MIT licence; its notice is kept at the top of the file).

**How teachers log in (no passwords):** a teacher presses **Log in**, types their email (school, Outlook/Microsoft or Gmail), and gets a 6-digit code by email. They type the code and they are in for 7 days. Codes last 10 minutes; 5 wrong tries cancel a code; a code is only emailed to approved teachers. The emails are sent from the Google account that owns the Apps Script (Gmail allows about 100 a day, which is plenty).

**Giving a teacher a login:** open `admin.html` (your admin key), go to **Teacher logins**, type the teacher's name and email, and press **Add teacher**. They get an email telling them how to log in. Teachers can also press **Sign up** on the teacher page; their request appears on `admin.html` with **Approve** / **Decline**. **Remove** logs a teacher out at once. (Emails listed in the optional `OWNER_EMAILS` property can also do this from `teacher.html`.)

**One-time setup (owner, about 3 minutes):**
1. Open the Apps Script project (the Google Sheet → **Extensions → Apps Script**). Open https://raw.githubusercontent.com/aamermath-ai/ais-sat/main/source/analytics/Code.gs in another tab, select all (Ctrl+A / Cmd+A) and copy. In Apps Script, click inside `Code.gs`, select all, paste, and save (Ctrl+S / Cmd+S).
2. **Deploy → Manage deployments → Edit (pencil) → Version: New version → Deploy.** Keep the same deployment so the web-app URL does not change. Google asks you to authorize again (the script now sends login emails): choose your account → **Advanced → Go to (project name) (unsafe) → Allow**. "Unsafe" only means Google has not reviewed your own script.
3. Still in Apps Script, choose **testEmail** in the list next to **▷ Run**, press **Run**, then **Review permissions → your account → Advanced → Go to (project) (unsafe) → Allow**. You get a test email. (Deploying does not ask for this permission; without it, login codes cannot be sent.)
4. Open `admin.html`, enter the admin key (16+ characters), and add yourself and your colleagues under **Teacher logins**.
5. Open `teacher.html`, press **Log in**, type your email, and use the code from your inbox.

If the login page says "the school server needs the latest Code.gs", step 1 or 3 has not been done yet. No Google Cloud or Microsoft (Azure) setup is needed.

Change the link in the approval emails with `siteUrl_()` in `Code.gs` if the site moves.

## 7. Usage statistics (your private backend)

The site can count anonymous usage: **daily visitors, questions practised, accuracy, practice sets, minutes, and which sections are used**. The data goes into a Google Sheet that you own, and you read it on a private dashboard at **`admin.html`** (for example https://aamermath-ai.github.io/ais-sat/admin.html), which needs your admin key.

**What is sent:** a random device ID (to count unique visitors), the date, which sections were opened (once per day), and for each practice set the number of questions, correct answers and minutes. **No names, emails, profile details or IP addresses are stored.** Tell students and parents this before switching it on, in line with the school's privacy policy.

### One-time setup (about 10 minutes, free)
1. Signed in to Google, open **sheets.new** and name the sheet *SAT AIS statistics*.
2. In the sheet: **Extensions → Apps Script**. Delete the sample code, paste the whole of `source/analytics/Code.gs`, and click **Save**.
3. Click the gear icon (**Project Settings**) → **Script properties** → **Add script property**: name `ADMIN_KEY`, value a long password only you know. Save.
4. Click **Deploy → New deployment** → gear icon → **Web app**. Set *Execute as:* **Me**, *Who has access:* **Anyone**. Click **Deploy**, allow the permissions, and copy the **Web app URL** (it ends in `/exec`).
5. Put that URL in `source/emir.html` at `const STATS_URL="";` (between the quotes), run `python3 source/build.py`, and publish. Statistics start from that moment.
6. Open `admin.html`, paste the same URL and your admin key, and click **Show statistics**. Use **Download CSV** for reports, or open the Google Sheet for every raw event.

### Notes
- "Anyone" access is needed so students' browsers can send counts without signing in. Anyone can send data, but only someone with the admin key can read the totals.
- A *visitor* is one browser on one device, so a student who uses a phone and a laptop counts twice.
- After editing `Code.gs`, choose **Deploy → Manage deployments → Edit → New version** so the same URL keeps working.
- To pause collection, set `STATS_URL` back to `""` and rebuild.
- Free Google limits are far above what a school needs (each student sends only a few events a day).

## 8. Contact

Mathematics Department, American International School.

## Term revision worksheets (worksheets/revision.html?g=9 / ?g=10)

- **Page:** `source/revision.html`, built to `worksheets/revision.html`. Questions, answers and step-by-step solutions: `source/worksheets/revision/g9-term1.json` and `g10-term1.json` (same questions as the school's intervention worksheets). The PDFs in that folder are copied next to the page for the "Download the worksheet" button.
- **Exam mode:** full screen, timer (45/60/90/120 min or none), one question per screen, question map, flags, typed answers with a symbol keypad. Leaving the screen shows a warning and is counted (not punished). Results: multiple choice and numbers are marked automatically; written answers are self-marked against the solutions. Per-part bars and a "skills to revise" list.
- **Practice by skill:** key concept, worked example, 3 questions, Check my answer, Show the solution.
- **On paper:** students upload photos/PDF of the corrected worksheet. Apps Script `rev-upload` saves them in the Drive folder "Omega revision uploads" and the "RevisionUploads" tab; admin.html → **Revision uploads** lists them.
- **Send to my teacher / class codes:** worksheet ids `rev-g9-t1` and `rev-g10-t1` (one item per question). Listed under each grade's Term 1 → Revision.
- **Adding Term 2:** add a JSON file (same shape, new `id` and `grade`), and extend `revision.html` to pick it by `?t=` if two terms share a grade.
