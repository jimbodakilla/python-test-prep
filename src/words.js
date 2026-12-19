/* "Python words explained": a kid-friendly glossary + how-to-study page. Every example output is checked against CPython by tests/words_check.py */
'use strict';
const GLOSSARY = [
  // [group, word, plain meaning, example code, what it shows, careful tip]
  ['Basics', 'program', 'A list of instructions the computer follows, from the top line to the bottom line.', 'print("one")\nprint("two")', 'one\ntwo', 'Order matters: Python never skips ahead.'],
  ['Basics', 'print()', 'Shows something on the screen. Every print starts a new line.', 'print("Hi", 5)', 'Hi 5', 'The quotes are never shown.'],
  ['Basics', 'string (str)', 'Text. Anything inside quotes is a string, even digits.', 'print("7" + "7")', '77', '"7" is text, 7 is a number.'],
  ['Basics', 'variable', 'A name tag on a box that holds a value. = puts a value in the box.', 'score = 10\nscore = score + 5\nprint(score)', '15', 'The right side is worked out first, then stored.'],
  ['Basics', 'input()', 'Stops and waits for the user to type something. It ALWAYS gives text (str).', 'age = input()\nprint(age + "1")', '121  (if you type 12)', 'Convert with int() or float() before doing math.'],
  ['Basics', 'comment', 'A note for humans. Python ignores everything after #.', '# this line is ignored\nprint("ok")', 'ok', 'Great for explaining your code to your teacher.'],
  ['Basics', 'sep= and end=', 'sep is what print puts BETWEEN things (normally a space). end is what it puts at the END (normally a new line).', 'print(1, 2, 3, sep="-")\nprint("a", end="")\nprint("b")', '1-2-3\nab', 'end="" keeps the next print on the same line.'],
  ['Numbers & types', 'int', 'A whole number, no decimal point: 3, 0, -12.', 'print(type(42))', "<class 'int'>", 'int("12") turns text into the number 12.'],
  ['Numbers & types', 'float', 'A number with a decimal point: 2.5, 3.0, -0.75.', 'print(10 / 4)', '2.5', '/ ALWAYS gives a float: 8 / 2 is 4.0.'],
  ['Numbers & types', 'type', 'The kind of value: int, float, str, bool... It decides what you can do with it.', 'print(type("5"), type(5))', "<class 'str'> <class 'int'>", 'Same digit, different type.'],
  ['Numbers & types', 'convert', 'Change a value into another type with int(), float() or str().', 'print(int("8") + 2)\nprint(str(8) + "2")', '10\n82', 'int("3.5") crashes. Use float first.'],
  ['Numbers & types', '// (floor division)', 'Divides and chops off the decimal part.', 'print(17 // 5)', '3', '17 / 5 is 3.4, // keeps only the 3.'],
  ['Numbers & types', '% (remainder)', 'What is LEFT OVER after dividing.', 'print(17 % 5)', '2', 'n % 2 is 0 for even numbers, 1 for odd.'],
  ['Numbers & types', '** (power)', 'Multiply a number by itself again and again.', 'print(2 ** 4)', '16', '2 ** 4 means 2 × 2 × 2 × 2, not 2 × 4.'],
  ['Numbers & types', 'order of operations', '** first, then * / // %, then + -. Brackets beat everything.', 'print(2 + 3 * 4)\nprint((2 + 3) * 4)', '14\n20', 'When in doubt, add brackets.'],
  ['Numbers & types', 'round()', 'Rounds a number. round(x, 1) keeps one decimal place.', 'print(round(3.14159, 2))', '3.14', 'int() chops, round() rounds: int(2.9) is 2, round(2.9) is 3.'],
  ['Loops', 'loop', 'Code that repeats. The indented lines under the loop are the body; they run every round.', 'for i in range(3):\n    print("hip")\nprint("hooray")', 'hip\nhip\nhip\nhooray', 'Not indented = runs once, after the loop.'],
  ['Loops', 'for', 'Repeats once for each value. The loop variable gets the next value every round.', 'for letter in "abc":\n    print(letter)', 'a\nb\nc', 'The loop variable is a normal variable you can print or use.'],
  ['Loops', 'range()', 'Makes a row of whole numbers for a for loop. It stops BEFORE the stop number.', 'for i in range(2, 10, 3):\n    print(i)', '2\n5\n8', 'range(5) is 0, 1, 2, 3, 4: five numbers, no 5.'],
  ['Loops', 'while', 'Repeats AS LONG AS a condition is True. Checks the condition before every round.', 'n = 3\nwhile n > 0:\n    print(n)\n    n = n - 1', '3\n2\n1', 'If nothing changes n, it never stops (an infinite loop).'],
  ['Loops', 'accumulator', 'A variable that collects a result round by round, like a running total.', 'total = 0\nfor n in range(1, 5):\n    total += n\nprint(total)', '10', 'Set it to 0 BEFORE the loop, not inside it.'],
  ['Loops', 'iteration', 'One round of a loop.', 'for i in range(4):\n    print("round", i)', 'round 0\nround 1\nround 2\nround 3', 'range(4) = 4 iterations.'],
  ['Loops', 'break', 'Jumps out of the loop right now. The rest of the rounds never happen.', 'n = 1\nwhile n < 100:\n    print(n)\n    n = n * 3\n    break\nprint("done")', '1\ndone', 'Later you will pair break with if, to stop only when something happens.'],
  ['Loops', 'nested loop', 'A loop inside a loop. The inner loop runs completely for EVERY round of the outer loop.', 'for r in range(2):\n    for c in range(3):\n        print(r, c, end="  ")\n    print()', '0 0  0 1  0 2\n1 0  1 1  1 2', '2 rounds × 3 rounds = 6 inner runs.'],
  ['Errors', 'SyntaxError', 'Python cannot even read the code: a missing quote, bracket or colon.', 'print("hi)', '💥 SyntaxError', 'Look at the end of the line it points to.'],
  ['Errors', 'NameError', 'Python does not know that name. A typo, a capital letter, or text without quotes.', 'print(Hello)', '💥 NameError', 'Print("x") with a capital P is a NameError too.'],
  ['Errors', 'TypeError', 'Two types that do not mix, like text + number.', 'print("Age: " + 12)', '💥 TypeError', 'Use a comma, or str(12).'],
  ['Errors', 'ValueError', 'The type is right but the value cannot be converted.', 'print(int("ten"))', '💥 ValueError', 'int("3.5") is a ValueError too.'],
  ['Errors', 'ZeroDivisionError', 'You divided by zero. Not even Python can do that.', 'print(5 / 0)', '💥 ZeroDivisionError', '5 // 0 and 5 % 0 crash the same way.'],
  ['Errors', 'IndentationError', 'The spaces at the start of a line are wrong (missing or uneven).', 'for i in range(2):\nprint(i)', '💥 IndentationError', 'Use 4 spaces under every line that ends with a colon.'],
  ['Errors', 'bug', 'A mistake that makes a program crash or give the wrong answer.', 'price = input()\nprint(price * 2)', '55  (if you type 5)', 'No crash, still wrong: "5" * 2 repeats the text.'],
  ['Level Up', 'Boolean (bool)', 'A True-or-False value. Comparisons make Booleans.', 'print(7 > 3, 2 == 5)', 'True False', 'One = stores, two == compares.'],
  ['Level Up', 'if / else', 'Runs a block only when a condition is True; else runs when it is False.', 'x = 4\nif x % 2 == 0:\n    print("even")\nelse:\n    print("odd")', 'even', 'Only ONE branch ever runs.'],
  ['Level Up', 'list', 'A row of values in one variable, in square brackets. Positions start at 0.', 'nums = [5, 8, 2]\nprint(nums[0], len(nums))', '5 3', 'nums[3] is an IndexError: there is no 4th box.'],
  ['Level Up', 'function', 'Your own command. def makes it, return hands back an answer.', 'def double(n):\n    return n * 2\nprint(double(6))', '12', 'Making a function does nothing until you call it.'],
  ['Level Up', 'algorithm', 'A step-by-step recipe that solves a problem, like finding the biggest number.', 'best = 4\nfor n in [4, 9, 1]:\n    if n > best:\n        best = n\nprint(best)', '9', 'Start best at the first value, not at 0 (think of negative numbers).'],
];
const STUDY_TIPS = [
  ['Predict first, then run', 'Before you press Run, say out loud what it will print. Being wrong and seeing why is how your brain learns fastest.'],
  ['Trace on paper', 'For loops, draw a little table: one row per round, one column per variable. Most test mistakes are off-by-one, and a table catches them.'],
  ['Little and often', 'Three 20-minute sessions beat one 60-minute cram. Sleep is when your brain saves what you practised.'],
  ['Mistakes are gold', 'Every red error is a clue. Read the LAST line of the error first: it names the problem.'],
  ['Explain it to someone', 'If you can explain why "5" + "5" is 55 to a friend or parent, you really know it.'],
  ['Practise like the test', 'Do a mock test with the timer on and no help. Then fix every miss before trying again.'],
];
function WordsView() {
  Store.data.visited.words = 1; Store.save();
  const root = h('div', { class: 'words' }, h('div', { class: 'page-h' }, h('h1', null, 'Python words explained'), h('p', { class: 'muted' }, 'Every word you will meet, in plain English, with a tiny example and what it prints.')));
  const q = h('input', { type: 'search', class: 'w-search', placeholder: 'Find a word…', 'aria-label': 'Find a word' });
  const count = h('p', { class: 'muted small', 'aria-live': 'polite' });
  const groups = [...new Set(GLOSSARY.map(w => w[0]))];
  const body = h('div');
  const draw = () => {
    const t = q.value.trim().toLowerCase(); body.textContent = ''; let n = 0;
    for (const g of groups) {
      const ws = GLOSSARY.filter(w => w[0] === g && (!t || (w[1] + ' ' + w[2] + ' ' + w[3]).toLowerCase().includes(t)));
      if (!ws.length) continue; n += ws.length;
      body.append(h('h2', { class: 'sec-t' }, g), h('div', { class: 'w-grid' }, ws.map(w => h('section', { class: 'card w-card' },
        h('h3', null, h('code', null, w[1])), h('p', null, w[2]),
        h('div', { class: 'w-ex' }, h('pre', { class: 'cs-code' }, w[3]), h('div', { class: 'show-out w-out' }, h('span', { class: 'show-l' }, 'Shows'), h('pre', null, w[4]))),
        h('p', { class: 'w-tip' }, icon('bulb'), ' ', w[5])))));
    }
    count.textContent = t ? `${n} word${n === 1 ? '' : 's'} found` : `${GLOSSARY.length} words`;
    if (!n) body.append(h('p', { class: 'muted' }, 'No word matches that. Try a shorter search.'));
  };
  q.addEventListener('input', draw); draw();
  const jump = h('nav', { class: 'chips w-jump', 'aria-label': 'Jump to a group' }, groups.map(g => h('a', { class: 'chip', href: '#/words', onclick: ev => { ev.preventDefault(); const t = [...$$('.words h2.sec-t')].find(x => x.textContent === g); if (t) t.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); } }, g)));
  root.append(h('div', { class: 'card w-tools' }, q, count, jump), body,
    h('section', { class: 'card tips' }, h('h2', null, 'How to study smart'), h('ol', null, STUDY_TIPS.map(([t, d]) => h('li', null, h('b', null, t + '. '), d)))),
    h('p', { class: 'muted center' }, h('a', { href: '#/cheat' }, 'Cheat sheet'), ' · ', h('a', { href: '#/test' }, 'Mock tests')));
  return root;
}
