# Lesson deck builder (Mr Aamer's AIS 4E lesson PPT standard)

Reference deck: **4.2 Linear Functions** (Grade 9 Algebra 1, Dec 2026), 16 slides. Every new lesson deck follows it in everything except content.

One lesson request = all of these:
1. **Lesson PPT**: `deck42.py` is the reference; copy it and change only the content. Built with `deck_core.py` + `common.py` (python-pptx).
2. **Narrated step-by-step video**: `video42.py` + `video_core.py` (HTML frames rendered in Chrome, Kokoro TTS voice `af_heart` at speed 0.85), embedded in the Watch & Learn slide.
3. **Omega worksheet** on this site: `site_ws.py` (15 questions, parts A–E). Add it to `source/worksheets-catalog.js`, copy the video to `assets/video/`, then run `python3 source/build.py`.
4. **QR codes in the deck**: the video (Watch & Learn), the Omega worksheet (Differentiated Tasks and Self Assessment), and Desmos with a "Type: …" card on the I Do, We Do and AfL slides where students graph or check.
5. **PDF worksheets**: `ws42.py` + `ws_core.py` (Reteach, ELL with pictures and minimal words, Challenge, and one Answer Key PDF).

Slide sequence (16): Title · Before We Start · Learning Objective & Success Criteria · Vocabulary · Watch & Learn (video + QR) · Entry Ticket (2:00) · Career Readiness · Your Toolkit · I Do (+ Desmos QR) · We Do with Find the Error (+ Desmos QR) · Assessment for Learning (3:00) · You Do It Together A/B/C (5:00) · You Do It Alone A/B/C, UAE problem in tier C (5:00) · Exit Ticket (3:00) · Differentiated Tasks (+ worksheet QR) · Self Assessment (+ worksheet QR).

Rules: small left sidebar, header coloured by section, Keywords / Standard / LO footer, answers hidden until click, click-to-start countdown timers, stacked fractions, very simple language, teacher name "Mr Aamer".

The scripts use paths under `/home/claude/` (the Claude workspace): copy this folder to `/home/claude/build` before running.
