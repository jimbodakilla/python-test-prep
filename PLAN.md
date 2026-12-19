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

Counts are in the README. Every answer is still computed by real Python.

### Mock tests
| Test | Questions | Time | Pool |
|---|---|---|---|
| Warm-up | 10 or 20 | 12 / 25 min | easy and medium only |
| Standard | 10 or 20 | 15 / 30 min | all test lessons, loops included |
| Challenge | 10 or 20 | 18 / 35 min | medium and hard only, Exam Challenge questions first |
| Final exam | 30 | 50 min | test lessons + Level Up, mixed |

After every test: an Easy/Medium/Hard breakdown and one "Your next step" link (warm-up → standard → challenge → final).

### For kids
- **Python words explained** (`#/words`): 36 words in 5 groups, each with a plain meaning, a tiny example, what it prints (checked by `tests/words_check.py`) and a "careful" tip. Searchable. Plus "How to study smart".
- **Cheat sheet**: new sections "Loops (on the test!)" and "Exam traps (for an A+)".
- **3-day plan**: Day 3 = loops lesson + drill, Exam Challenge + drill, Challenge test, one more weak-spot rescue.
- **Hard mode** practice (`#/hard`): only medium and hard questions.
- **New badges**: Loop Hero, Trap Spotter, A+ Material, Final Boss, Algorithm Ace.

## 4. Next ideas (not done yet)
- A teacher view: share a set of question IDs as a link, so the whole class takes the same test.
- Print a mock test to paper (some teachers test on paper).
- Ask the teacher for a copy of the "little test" and match its question styles 1-to-1.
