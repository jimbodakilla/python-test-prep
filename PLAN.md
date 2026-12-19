# Improvement plan: Python Test Prep

What the site had before this round, what it needed for the big test, and what changed.
Scores are 1-10 and come from four points of view: **teacher**, **UX/UI designer**, **developer** and **student (12 years old)**.

## 1. What it had (before this round)

| Area | What was there | Score | Main gap |
|---|---|---|---|
| Test topics (print, input, int, float) | 6 lessons, ~430 questions, live code, step-through | 8 | Strong, but almost all easy |
| Difficulty range | Test track: 352 of 397 questions were level 1 (easy) | **3** | Nothing hard enough to prepare for a big test |
| Loops | 1 lesson in the optional "Level Up" track, tied to `if/else` | **3** | Loops are on the teacher's test but were "not on the test" here |
| Advanced path | Level Up 1-7 (if, loops, strings, lists, functions, projects) | 7 | No final, advanced "thinking" unit (nested loops, algorithms) |
| Mock tests | One difficulty, 10 or 20 questions | 6 | No warm-up for nervous kids, no stretch for strong kids, no final exam |
| Feedback after a test | Score + by-skill bars + full review | 7 | No "what next" step, no easy/medium/hard breakdown |
| Reference info for kids | Cheat sheet | 5 | No glossary for words like "accumulator", "ValueError", "iteration"; no study tips |
| Correctness | Every answer computed by real Python, browser re-checks | 10 | Keep it |
| Design and accessibility | Mascot, game layer, WCAG AA, phone-first, offline | 9 | Keep it; new pages must match |

## 2. What it needed

1. **Loops in the test track**, from basic (`for i in range(3)`) to advanced (nested loops, while with input, accumulators).
2. **Harder test questions**: traps that cost points on real tests (`//`, `%`, `**`, order of operations, `sep=`/`end=`, `int("3.5")` crashes, `int()` chops, `round()`).
3. **An advanced capstone**: nested loops and real algorithms (find the biggest without `max()`, search, digit tricks, one pass of bubble sort).
4. **Mock tests as a ladder**: Warm-up, Standard, Challenge, Final exam, with clear "what next" advice.
5. **More information for kids**: a plain-English glossary with checked examples, study tips, and cheat sheet sections for loops and exam traps.

## 3. What changed (this round)

### New lessons and questions
| New | Track | Shown as | What it teaches |
|---|---|---|---|
| Loops for the test (unit 16) | Test | Lesson 7 | `for`, `range(start, stop, step)`, counting down, loops over text, accumulators, `while`, loops with `input()`, `end=" "`, simple nested loops, `break`, loop errors |
| Exam Challenge (unit 14) | Test | Lesson 8 | `sep`/`end`, escapes, `//` `%` `**`, order of operations, conversion traps, `round()`, multi-input programs |
| Nested loops & algorithms (unit 15) | Level Up | Level Up 8 | nested loops, patterns, max/min by hand, search, digit tricks, prime check, bubble sort pass, palindromes |

Questions: 816 → **1,036**. Test track: 524 questions, now 271 basic / 157 medium / 96 hard (before: almost all basic). Every answer is still computed by real Python.

### Mock tests
| Test | Questions | Time | Pool |
|---|---|---|---|
| Warm-up | 10 or 20 | 12 / 25 min | easy and medium only |
| Standard | 10 or 20 | 15 / 30 min | all test lessons, loops included |
| Challenge | 10 or 20 | 18 / 35 min | medium and hard only, Exam Challenge questions first |
| Final exam | 30 | 50 min | test lessons + Level Up, mixed |

After every test: an Easy/Medium/Hard breakdown and one "Your next step" link (warm-up → standard → challenge → final).

### Coach: adaptive tests (added after your request)
Every answer is remembered per question (right/wrong, how many times in a row, when).
- **Missed questions come back** in the next tests.
- **Questions right twice in a row rest**, and return later as a spaced review, so nothing is forgotten.
- **Weak skills get more questions.** Standard tests only tilt gently, so their score stays an honest "am I ready" number. **My focus test** goes all in on weak spots.
- **Difficulty follows the kid**: a shaky skill gets easier questions first, a solid one gets harder ones.

Measured (`tests/coach_check.js`), for a kid who got 25 of 50 right:

| Next test | Already-known questions | Missed questions back | Weak skills |
|---|---|---|---|
| Before Coach (random) | 4.8% | random | 29% |
| Standard test | 0.1% | ~16% | ~48% |
| My focus test | 0.1% | ~24% | ~60% |

### For kids
- **Python words explained** (`#/words`): 36 words in 5 groups, each with a plain meaning, a tiny example, what it prints (checked by `tests/words_check.py`) and a "careful" tip. Searchable. Plus "How to study smart".
- **Cheat sheet**: new sections "Loops (on the test!)" and "Exam traps (for an A+)".
- **3-day plan**: Day 3 = loops lesson + drill, Exam Challenge + drill, Challenge test, one more weak-spot rescue.
- **Hard mode** practice (`#/hard`): only medium and hard questions.
- **New badges**: Loop Hero, Trap Spotter, A+ Material, Final Boss, Algorithm Ace.

## 4. Review panel (4 points of view) and what was fixed
First round scores: Teacher 7, UX/UI 7, Developer 7.5, Student 6 (average 6.9).

| Found by | Problem | Fixed |
|---|---|---|
| UX, Student | Trace tables were one round ahead inside loops (wrong values in the loops lesson) | Interpreter fix + test |
| Student | Quick-check questions showed raw `<code>` tags | Rendered as code + test |
| Teacher | Loops were only ~15% of a mock test | Loops get about 1 in 4 questions |
| Teacher | "Keep reading until the user types 0" was never taught | New trace, rule and 3 questions |
| Teacher | `-7 % 2` was tested but not taught; a SyntaxError option that a teacher might mark correct; a misleading answer about `//` vs `int()` | Lesson row, new option, reworded |
| Developer | A 10/10 warm-up earned "Test Ready"; tiers leaked into Level Up tests; old progress data had no streak | Rules fixed + tests |
| Developer | Standard tests were almost focus tests | Gentle tilt only; focus test does the heavy lifting |
| UX | Home still said the test is "four commands"; duplicate buttons on results; no "start here" | Copy and layout fixed |
| Student | Round size grew after every miss ("the finish line runs away") | Total stays fixed, retries shown separately |
| Bug hunt | `25 ** -2` printed `0.0015999999999999999` instead of `0.0016` | Interpreter fix |

Known and left alone: divide-by-zero error *messages* are worded slightly differently from Python 3.13 (the error name is the same); `1e-7 ** -2` differs in the 17th digit.

### Final check: a fresh 12-year-old review (phone)
Score **7/10** (first round: 6). Liked: drill feedback, code that really runs, the mock test feels real, the glossary.
Fixed from it: raw `<b>` tags in test review titles, `&gt;` in a quick-check answer, a swipe hint and narrower trace tables on phones,
quick checks spread through the loops lesson instead of piled at the end, a "You missed this before" tag,
no "Ctrl+Enter" hint on phones, and **Coach**: skills a kid never tried no longer steal focus-test slots
(a kid who bombed loops now gets ~47% loop questions in a focus test instead of ~15%).

### Last check: one more fresh 12-year-old review (after the bug hunt)
Score **6/10**. This kid was stricter: the bugs were small, but they noticed every one. Fixed from it:
- **Coach bug**: a question you only got right after hints/retries counted as "known" and was rested. It now stays on the missed list.
- Concept questions showed raw `<code>` tags; they now show real code.
- The "First Steps" badge appeared after a *wrong* answer; it now needs a right one.
- Short "Why" explanations ("Python prints 3.5.") now add the rule behind it (e.g. "Remember: / always gives a float"), with error-specific rules for TypeError, ValueError, NameError and divide-by-zero.
- Long review titles now end with "…" instead of being cut mid-word.
- Mock and focus tests no longer show 6 questions of the same type in a row (max 2), still easy to hard, code questions last.
- The trace table on phones is stacked (one small card per step), so nothing is cut off.
- Two loop-question fixes: a hint that repeated the starter code, and a "Why" about commas that should have been about range stopping before 4.

## 5. Honest score now
| Point of view | First round | Now (estimate after fixes) | What still holds it back |
|---|---|---|---|
| Teacher | 7 | 8.5 | Not matched yet to the teacher's actual test |
| UX/UI | 7 | 8 | Loops lesson is still long on a phone |
| Developer | 7.5 | 8.5 | Error-message wording vs Python 3.13 |
| 12-year-old | 6 → 7 → 6 (stricter kid) | 7.5 | Long loops lesson on a phone; badge pop-up can cover a question for a few seconds |

## 6. Next ideas (not done yet)
- A teacher view: share a set of question IDs as a link, so the whole class takes the same test.
- Print a mock test to paper (some teachers test on paper).
- Ask the teacher for a copy of the "little test" and match its question styles 1-to-1.
