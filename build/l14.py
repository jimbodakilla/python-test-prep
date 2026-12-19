from lessons import L
L(14, 'Exam Challenge: traps & pro moves', '🏆', 30,
  'Beat the hardest test questions: //, %, ** and their order, print with sep= and end=, escape characters, swaps, and every int() / float() / round() trap.',
  ['I can work out //, % and ** - even with negative numbers', 'I know the order: brackets, **, * / // %, then + -',
   'I can predict print with sep=, end= and \\n', 'I can name the error for every classic mistake before I run the code'],
  [
  ('p', 'You already know <code>print</code>, <code>input</code>, <code>int</code> and <code>float</code>. The hard exam questions use the <b>same</b> tools, but hide a trap in every line. This lesson shows you every trap, so you spot it first.'),
  ('try', 'print(7 / 2)\nprint(7 // 2)\nprint(7 % 2)\nprint(2 ** 3)\nprint(-7 // 2)', [],
   'Write down what you think EACH line prints. Then press <b>Run</b>. Which one surprised you?'),
  ('table', ['Symbol', 'Name', 'Example', 'Result', 'Think of it as'], [
     ['<code>/</code>', 'divide', '<code>7 / 2</code>', '3.5', 'always a float, even <code>8 / 2</code> is 4.0'],
     ['<code>//</code>', 'whole-number divide', '<code>7 // 2</code>', '3', 'how many whole 2s fit into 7. Rounds <b>DOWN</b>'],
     ['<code>%</code>', 'remainder', '<code>7 % 2</code>', '1', 'what is left over: 7 - 3 * 2 = 1'],
     ['<code>**</code>', 'power', '<code>2 ** 3</code>', '8', '2 * 2 * 2'],
     ['<code>//</code> with a negative', '', '<code>-7 // 2</code>', '-4', '-3.5 rounded DOWN is -4 (not -3!)'],
     ['<code>%</code> with a negative', '', '<code>-7 % 2</code>', '1', '// gave -4, and -4 * 2 = -8, so what is left is -7 - (-8) = 1. With a positive number after %, the remainder is never negative'],
     ['<code>//</code> and <code>%</code> with a float', '', '<code>7.5 // 2</code>', '3.0', 'a float in, a float out']]),
  ('rule', 'The order of operations (memorise the ladder)',
   '1) <b>Brackets</b> <code>( )</code> &nbsp;→&nbsp; 2) <b>power</b> <code>**</code> &nbsp;→&nbsp; 3) a <b>minus sign</b> in front, like <code>-3</code> &nbsp;→&nbsp; 4) <code>*</code> <code>/</code> <code>//</code> <code>%</code> &nbsp;→&nbsp; 5) <code>+</code> <code>-</code><br>'
   'Same step? Go <b>left to right</b>: <code>18 / 3 * 2</code> is 6.0 * 2 = 12.0. The one exception: <code>**</code> goes <b>right to left</b>.'),
  ('show', 'print(2 + 3 * 4 ** 2)\nprint(18 / 3 * 2)\nprint(10 - 7 % 4)\nprint(2 ** 2 ** 3)\nprint(-4 ** 2, (-4) ** 2)\nprint(-9 // 2, int(-9 / 2))\nprint(9.5 // 2, 9.5 % 2)', []),
  ('trap', '<b>Three exam favourites.</b> 1) <code>-4 ** 2</code> is <b>-16</b>: the <code>**</code> happens before the minus. Use brackets: <code>(-4) ** 2</code> is 16. '
           '2) <code>//</code> rounds <b>DOWN</b> to the smaller number, but <code>int()</code> <b>chops toward zero</b>. For positive numbers they agree. For <code>-9 / 2 = -4.5</code>: <code>-9 // 2</code> is -5 but <code>int(-9 / 2)</code> is -4. '
           '3) Dividing by zero crashes with <b>ZeroDivisionError</b> for <code>/</code>, <code>//</code> <b>and</b> <code>%</code>.'),
  ('h', 'Print pro moves: sep=, end= and escape characters'),
  ('show', r'''print(1, 2, 3)
print(1, 2, 3, sep="-")
print("a", "b", sep="")
print("Loading", end="...")
print("done")
print("Line 1\nLine 2")
print("She said \"hi\"")
print("C:\\games")''', []),
  ('table', ['You write', 'What it does', 'Example', 'Prints'], [
     ['<code>sep="-"</code>', 'what goes <b>between</b> the values (normally one space)', '<code>print(1, 2, sep="-")</code>', '1-2'],
     ['<code>end="!"</code>', 'what goes <b>after the last</b> value (normally a new line)', '<code>print("Hi", end="!")</code>', 'Hi! and the next print continues on the same line'],
     ['<code>print()</code>', 'prints nothing, then its end: an empty line', '<code>print()</code>', '(an empty line)'],
     ['<code>\\n</code>', 'a new line, inside text', '<code>print("a\\nb")</code>', 'a, then b on the next line'],
     ['<code>\\t</code>', 'a tab (a wide jump to the right)', '<code>print("a\\tb")</code>', 'a&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;b'],
     ['<code>\\"</code>', 'a quote mark that does NOT end the text', '<code>print("say \\"hi\\"")</code>', 'say "hi"'],
     ['<code>\\\\</code>', 'one backslash', '<code>print("a\\\\b")</code>', 'a\\b']]),
  ('try', 'print("Name", "Age", sep=" | ")\nprint("Ana", 11, sep=" | ")\nprint(3, end=" ")\nprint(2, end=" ")\nprint(1, end=" ")\nprint("Go!")', [],
   'Run it. Then change the sep and the end values. What happens with <code>end=""</code>? With <code>sep="\\n"</code>?'),
  ('trap', '<b>sep only goes BETWEEN values:</b> <code>print("x", sep="*")</code> prints just <code>x</code>. '
           '<b>end="" glues the NEXT print</b> onto the same line; a bare <code>print()</code> after it only finishes that line (no blank line). '
           '<b>Backslash surprise:</b> <code>"C:\\new"</code> contains <code>\\n</code>, so it prints C: and ew on two lines! Write <code>"C:\\\\new"</code>.'),
  ('rule', 'Swap two variables with a temp',
   '<code>a = b</code> throws the old value of a away <b>forever</b>. So save it first: <code>temp = a</code>, then <code>a = b</code>, then <code>b = temp</code>.<br>'
   'Also: <code>y = x</code> copies the <b>value</b>. If you change x later, y does NOT change.'),
  ('trace', 'a = 3\nb = 8\ntemp = a\na = b\nb = temp\nprint(a, b)', []),
  ('h', 'Conversion and round() traps'),
  ('table', ['Code', 'Result', 'Why'], [
     ['<code>int(" 7 ")</code>', '7', 'spaces at the start and end are ignored'],
     ['<code>int("7 0")</code>', 'ValueError', 'a space in the middle is not allowed'],
     ['<code>int("3.5")</code> and <code>int("3.0")</code>', 'ValueError', 'int() only reads whole-number text: no dot allowed'],
     ['<code>int(float("3.5"))</code>', '3', 'two steps: float() reads 3.5, then int() chops it'],
     ['<code>int("")</code>', 'ValueError', 'the user just pressed Enter: there is no number'],
     ['<code>float("3")</code>', '3.0', 'a float always shows its point'],
     ['<code>int(3.99)</code> and <code>int(-3.99)</code>', '3 and -3', 'int() CHOPS toward zero, it never rounds'],
     ['<code>round(7.6)</code>', '8', 'nearest whole number; the answer is an <b>int</b>'],
     ['<code>round(3.14159, 2)</code>', '3.14', 'keeps 2 decimals; the answer is a <b>float</b>'],
     ['<code>round(9.96, 1)</code>', '10.0', 'the 6 rounds 9.9 up, and it carries over'],
     ['<code>round(2.5)</code> and <code>round(3.5)</code>', '2 and 4', 'only for an exact .5: Python picks the EVEN neighbour'],
     ['<code>"ab" * 3</code>', 'ababab', 'text repeated 3 times'],
     ['<code>"ab" * 0</code>', '(empty text)', 'repeated 0 times: still a str, just empty'],
     ['<code>"ab" * 2.0</code>', 'TypeError', 'text can only repeat a WHOLE number (int) of times']]),
  ('try', 'text = input("Type a number: ")\nprint(float(text))\nprint(int(float(text)))\nprint(round(float(text)))\nprint(int(text))', ['3.7'],
   'Run it with 3.7: the last line crashes. Why? Then try <code>8</code>, <code>-3.7</code> and <code>0.5</code>.'),
  ('table', ['Mistake', 'Example', 'What happens'], [
     ['missing bracket or quote', '<code>print("A")</code><br><code>print("B"</code>', 'SyntaxError - and <b>nothing</b> prints, not even A. Python reads the whole program first.'],
     ['spaces at the start of a line', '<code>x = 5</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;print(x)</code>', 'IndentationError'],
     ['value on the left of =', '<code>5 = x</code>', 'SyntaxError'],
     ['missing comma before sep', '<code>print("a", "b" sep="-")</code>', 'SyntaxError'],
     ['wrong capital letter', '<code>name = "Ana"</code><br><code>print(Name)</code>', 'NameError'],
     ['text + number', '<code>"Age: " + 11</code>', 'TypeError'],
     ['text minus anything', '<code>"5" - 2</code>', 'TypeError'],
     ['text * float', '<code>"ha" * 2.0</code>', 'TypeError'],
     ['int() of decimal or empty text', '<code>int("3.5")</code>, <code>int("")</code>', 'ValueError'],
     ['divide by zero', '<code>7 / 0</code>, <code>7 // 0</code>, <code>7 % 0</code>', 'ZeroDivisionError - lines before it already printed']]),
  ('quick', 'What does print(-9 // 2) show?', ['-5', '-4', '-4.5', '4'], 0, '-9 / 2 is -4.5 and // rounds DOWN to the smaller whole number: -5.'),
  ('quick', 'Which line prints 1-2-3 ?', ['print(1, 2, 3, sep="-")', 'print(1, 2, 3, end="-")', 'print("1", "2", "3")', 'print(1 - 2 - 3)'], 0,
   'sep goes BETWEEN the values. end="-" gives 1 2 3- and 1 - 2 - 3 is math: -4.'),
  ('quick', 'The user types 4.0 into x = int(input()). What happens?', ['ValueError', 'x is 4', 'x is 4.0', 'TypeError'], 0,
   'The TEXT "4.0" has a dot, so int() cannot read it: ValueError. int(float(input())) would give 4.'),
  ])
