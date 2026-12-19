# Python Test Prep (6th grade)

An interactive, no-install website that gets 6th graders ready for a Python test on **print, input, int, float and loops**, from basic to advanced.

**Live site:** https://jimbodakilla.github.io/python-test-prep/

## What is inside
Two tracks:
- **Test prep (lessons 1-8)**: `print`, variables and math, `input`, `int`/`float`, types and errors, whole programs, **loops for the test** (`for`, `range`, `while`, accumulators, read-until-0) and the **Exam Challenge** (`//` `%` `**`, order of operations, `sep`/`end`, conversion traps, `round`). This is what the test covers. 524 questions: 271 basic, 157 medium, 96 hard.
- **Level Up (8 lessons)**: `str()`/f-strings/`round`, decisions (`if`/`elif`/`else`), loops in depth, strings, lists, functions, mini projects, and **nested loops & algorithms**. For kids who want to keep going.

Both tracks have:
- **Live code boxes** with Run and **Step** (one line at a time with every variable, list boxes with indexes, and type badges), plus trace tables that follow loops and function calls line by line.
- **1,036 practice questions**: predict the output, type the output, name the type, find the crash, fill the blank, bug hunt, write the code.
- **Coding tasks graded by hidden tests**, with progressive hints.
- **Type Sprint** (60 s) and **Endless practice** (brand-new generated questions every time).
- **Mock tests as a ladder**: Warm-up, Standard, Challenge (hard questions only) and a 30-question Final exam. Timed, graded at the end with a question-by-question review, an easy/medium/hard breakdown and one concrete next step.
- **Coach: adaptive tests** (`src/coach.js`). Every answer is remembered per question. The next tests bring missed questions back, rest questions answered right twice in a row (they return later as spaced review), and give weak skills more slots. **My focus test** is built almost entirely from weak spots. Checked by `tests/coach_check.js`: for a kid who got 25 of 50 right, already-known questions drop from about 5% to under 0.5% of the next test, and a focus test is about 60% weak skills with a quarter of it re-asking missed questions.
- **Python words explained**: a searchable glossary of 36 words with tiny examples (outputs checked by real Python) and study tips.
- A 3-day study plan, hard mode, skill meters, weak-spot rescue, plain-English error explanations and a printable cheat sheet.
- Works on phones, tablets and Chromebooks. Single file, works offline. Progress is saved on the device only.

## Design
A game-like, tactile design system built for 11-12 year olds ("Pip & Daylight"):
- Original mascot **Pip** (an SVG snake with five moods) who reacts to answers, scores and milestones.
- Fredoka display type (embedded, SIL OFL, see `src/assets/Fredoka-OFL.txt`), system UI for reading, mono for code; chunky buttons that physically press; one consistent SVG icon set.
- Levels (11 named ranks), 19 badges, a daily streak, XP and short celebrations. Everything respects `prefers-reduced-motion`.
- Focus mode on phones (bottom nav hides during a round, the action bar sits at thumb height), light / dark / auto theme.
- WCAG AA: 0 axe violations in light and dark on every page (`tests/audit_a11y.js`).

## How the answers are guaranteed correct
The page runs a small Python interpreter written for this course (`src/interp.js`). It is not trusted blindly:
- Every answer key is computed by **real CPython** at build time (`build/build.py`), never typed by hand. The build fails if a distractor equals the real answer, a buggy program already passes, or alternate solutions disagree.
- The interpreter was fuzz-tested against CPython on 90,000+ random programs, including loops, lists, slicing, string methods and functions (stdout and error messages must match).
- All 1,036 questions, every reference solution, every alternative solution and 3,000 generated questions are re-checked inside a real browser (`tests/bank_check.js`).
- Infinite loops are caught (time limit plus a working Stop button) and output is capped, so a mistake can never freeze a Chromebook.

## Build and test
```
python3 build/build.py          # verifies with CPython, writes src/data.js and index.html
python3 tests/gen_fuzz.py 6000 1 tests/fuzz.json && node tests/fuzz.js tests/fuzz.json
node tests/bank_check.js        # needs Google Chrome
node tests/e2e.js /tmp          # clicks through the app in headless Chrome
node tests/e2e_level.js /tmp    # Level Up lessons, editor, loop safety
node tests/coach_check.js       # adaptive tests really adapt
node tests/bughunt.js           # every route, every test tier graded + resumed, Coach under odd data
python3 tests/words_check.py    # glossary examples vs CPython
```
The browser tests use Google Chrome on a Mac, or `/opt/pw-browsers/chromium` (override with `CHROME=...`).
Questions live in `build/u1.py` ... `build/u16.py`, lessons in `build/lessons.py` and `build/l8.py` ... `build/l16.py`. Unit ids are not display numbers: unit 16 is test Lesson 7 (loops), unit 14 is Lesson 8 (Exam Challenge), unit 15 is Level Up 8. See `PLAN.md` for what changed and why. To add a unit, read `build/AUTHORING.md` and check it with `python3 build/check_unit.py uN --show`.

## Mobile

Built phone-first and audited by three independent reviews (accessibility, device/performance, visual) on 7 screen sizes.

- Install it: "Add to Home Screen" gives a full-screen app that works offline (service worker, network-first with a 3 s fallback to the saved copy).
- Symbol keys (`" ( ) : =` ...) sit in one swipeable row docked above the keyboard; Enter keeps indentation on phone keyboards too.
- A mock test survives a closed tab, a phone call or a dead battery: the clock is wall-clock, answers are saved as you go, and "Resume my test" brings it back. A saved test is only offered back if it still matches this version of the questions.
- Progress is merged between tabs, so two open windows can never wipe each other. The Playground remembers your code.
- Keyboard and screen readers: answer choices behave like a radio group (arrows move, Enter picks), right/wrong is spoken as words, and focus never gets lost between questions.
- Tests: `node tests/e2e_mobile.js`, `node tests/e2e_review.js` (regressions for every review finding), `node tests/audit_mobile.js` (10 device profiles).

Not verifiable in headless Chrome, so worth a look on a real phone: the iOS and Android on-screen keyboard docking, and the Gboard Enter/Backspace behaviour.
