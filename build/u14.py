from dsl import *
U = 14
# Exam Challenge: the HARD test unit. print sep/end/escapes, // % **, precedence, swaps,
# input traps, int()/float()/round() traps, error names, multi-step programs.

# ================= print: sep= / end= / escapes =================
out(U, 'print("Hi", end="!")\nprint("Bye")', ['Hi!\nBye', 'Hi Bye!', 'Hi\n!Bye'],
    'end="!" replaces the line break after Hi. So the next print continues on the SAME line: Hi!Bye.', skill='print', level=2)
out(U, 'print(1, 2, sep="+", end="=")\nprint(3)', ['1+2=\n3', '1 2 = 3', '1+2+=3'],
    'sep="+" goes between 1 and 2, end="=" replaces the line break, and the next print adds 3 on the same line: 1+2=3.', skill='print', level=3)
out(U, 'print("A", end="")\nprint()\nprint("B")', ['A\n\nB', 'AB', 'A B'],
    'print("A", end="") stays on the line. The empty print() just finishes that line (it prints only its end, a line break). So B starts on the very next line: no blank line.', skill='print', level=3)
out(U, r'print("She said \"hi\"")', ['She said \\"hi\\"', 'She said hi', 'Error: SyntaxError'],
    r'\" means "a real quote mark, not the end of the text". The backslashes are not printed, so you see: She said "hi".', skill='print', level=2)
out(U, r'print("C:\new")', ['C:\\new', 'C:new', 'Error: SyntaxError'],
    r'\n means new line, even in the middle of a folder name! Python prints C:, jumps to a new line, then prints ew.', skill='print', level=3)
typed(U, 'print("A", end="-")\nprint("B", end="-")\nprint("C")',
      'The first two prints end with "-" instead of a line break, so everything stays on one line: A-B-C. Only the last print ends the line.', skill='print', level=2)
typed(U, r'print("1\n22\n333")',
      r'Each \n starts a new line, so one print shows three lines: 1, then 22, then 333.', skill='print', level=1)
fill(U, 'print(1, 2, 3, ___)', ['sep="-"', 'end="-"', '"-"'], '1-2-3',
     'sep= sets what goes BETWEEN values. end="-" would give 1 2 3- and a plain "-" is just a 4th value: 1 2 3 -.', skill='print', level=2)
fill(U, 'print("Loading", end=___)\nprint("done")', ['"..."', '"\\n..."', '"...\\n"'], 'Loading...done',
     'end="..." puts the dots after Loading and NO line break, so done follows on the same line. Any \\n would push done to a new line.', skill='print', level=2)
know(U, 'What does end= change in a print()?',
     ['What is printed after the last value', 'What is printed between the values', 'Which line the print starts on', 'How many values print can show'],
     'end= is what print adds at the very END. Normally it is a line break, which is why each print starts a new line. sep= is the one that goes between values.', skill='print', level=1)

# ================= join: str(), +, text repetition =================
out(U, 'print("a" * 2.0)', ['aa', 'a2.0', 'aa.0'],
    'Text can only be repeated a WHOLE number of times. 2.0 is a float, so "a" * 2.0 is a TypeError, even though 2.0 equals 2.', skill='join', level=2)
out(U, 'print(str(2) + str(3) * 2)', ['2323', '8', '2 33'],
    '* comes before + even with text: str(3) * 2 is "33", then "2" + "33" glues to 233. You would need brackets to get 2323.', skill='join', level=3)
typed(U, 'x = 7\nprint("x=" + str(x) + ";", "y=" + str(x * 2))',
      'The + parts glue with no spaces: "x=7;" and "y=14". The comma between them adds ONE space: x=7; y=14.', skill='join', level=2)
typed(U, 'print("ab" * 2, "c" * 3, sep="|")',
      '"ab" * 2 is abab, "c" * 3 is ccc, and sep="|" puts a bar between them instead of a space: abab|ccc.', skill='join', level=2)
fix(U, 'Type a whole number of goals. It should print e.g. <b>You scored 30 points</b> for 3 goals (10 points each), but it crashes with a TypeError.',
    'goals = int(input())\nprint("You scored " + goals * 10 + " points")',
    'goals = int(input())\nprint("You scored " + str(goals * 10) + " points")', [['3'], ['0'], ['12']],
    'goals * 10 is a number and you cannot + text and a number. Wrap it in str(), or use commas: print("You scored", goals * 10, "points").',
    skill='join', level=2, alts=['goals = int(input())\nprint("You scored", goals * 10, "points")'])
know(U, 'Why does "ha" * 2.5 crash with a TypeError?',
     ['Text can only repeat a whole number of times', 'Text can never be used with the * sign', 'You must put quotes around the 2.5', 'Python cannot multiply decimal numbers'],
     '"ha" * 2 is fine (haha), but half a repeat makes no sense. Text * needs an int. Even "ha" * 2.0 crashes because 2.0 is a float.', skill='join', level=2)

# ================= math: // % ** precedence, variables =================
out(U, 'print(7 // 2, 7 % 2)', ['3.5 1', '3 0.5', '3.5 0'],
    '7 // 2 is how many whole 2s fit in 7: 3. 7 % 2 is what is left over: 7 - 6 = 1. Both are ints.', skill='math', level=1)
out(U, 'print(int(-7 / 2), -7 // 2)', ['-4 -4', '-3 -3', '-4 -3'],
    '-7 / 2 is -3.5. int() CHOPS toward zero: -3. // rounds DOWN: -4. With negative numbers they disagree!', skill='math', level=3)
out(U, 'print(2 ** 3 ** 2)', ['64', '36', '18'],
    '** is worked out from RIGHT to left: 3 ** 2 = 9 first, then 2 ** 9 = 512. (Left to right would give 8 ** 2 = 64.)', skill='math', level=3)
out(U, 'print(-3 ** 2)', ['9', '-6', '6'],
    '** happens BEFORE the minus sign: 3 ** 2 = 9, then the minus makes it -9. Write (-3) ** 2 to get 9.', skill='math', level=3)
out(U, 'print(1 + 7 % 3 * 2)', ['4', '2', '5'],
    '% and * come before +, left to right: 7 % 3 = 1, then 1 * 2 = 2, then 1 + 2 = 3.', skill='math', level=3)
out(U, 'a = 3\nb = 5\na = b\nb = a\nprint(a, b)', ['5 3', '3 5', '3 3'],
    'After a = b, a is 5 and the old 3 is gone forever. Then b = a copies that 5 back into b, so both are 5. A real swap needs a temp variable.', skill='math', level=2)
typed(U, 'a = 4\nb = 9\ntemp = a\na = b\nb = temp\nprint(a, b)',
      'temp keeps a copy of 4. a becomes 9, then b gets the saved 4 from temp. The values swapped: 9 4.', skill='math', level=1)
typed(U, 'a = 1\nb = a + 1\na = b * 3\nb = a - b\nprint(a, b)',
      'Line by line: a=1, b=1+1=2, a=2*3=6, b=6-2=4. Always use the NEWEST value of each variable: 6 4.', skill='math', level=3)
typed(U, 'print(2 ** 3, 3 ** 2, 2 * 3, sep=",")',
      '2 ** 3 = 2*2*2 = 8, 3 ** 2 = 3*3 = 9, 2 * 3 = 6. sep="," puts commas with no spaces: 8,9,6.', skill='math', level=2)
typed(U, 'print(-7 // 2, -7 % 2)',
      '-7 // 2 rounds DOWN to -4. Then the remainder must make it add up: -4 * 2 = -8, and -7 - (-8) = 1. So: -4 1.', skill='math', level=3)
typed(U, 'n = int(input())\nprint("tens:", n // 10)\nprint("ones:", n % 10)',
      '83 // 10 = 8 (how many whole tens) and 83 % 10 = 3 (what is left). This trick splits any 2-digit number.', stdin=['83'], skill='math', level=2)
fill(U, 'print(___ * 2)', ['(2 + 3)', '2 + 3', '"2 + 3"'], '10',
     'Brackets go first: (2 + 3) * 2 = 5 * 2 = 10. Without brackets, * goes first: 2 + 3 * 2 = 8.', skill='math', level=1)
fill(U, 'a = 3\nb = 7\ntemp = a\na = b\nb = ___\nprint(a, b)', ['temp', 'a', 'b'], '7 3',
     'temp still holds the OLD a (3). a is already 7 by then, so b = a would give 7 7. b = temp finishes the swap: 7 3.', skill='math', level=2)
fix(U, 'Type minutes (a whole number). It should print hours and minutes, e.g. 135 gives <b>2 h 15 min</b>. Right now it prints 2.25 h 15 min.',
    'm = int(input())\nprint(m / 60, "h", m % 60, "min")',
    'm = int(input())\nprint(m // 60, "h", m % 60, "min")', [['135'], ['60'], ['59'], ['0']],
    '/ gives a float with decimals (2.25). // gives the whole number of hours (2), and % gives the leftover minutes (15).',
    skill='math', level=2, alts=['m = int(input())\nprint(int(m / 60), "h", m % 60, "min")'])
fix(U, 'Type two words. The program should SWAP them and print them, e.g. cat then dog prints <b>dog cat</b>. Right now it prints dog dog.',
    'a = input()\nb = input()\na = b\nb = a\nprint(a, b)',
    'a = input()\nb = input()\ntemp = a\na = b\nb = temp\nprint(a, b)', [['cat', 'dog'], ['3', '8'], ['hi', 'hi']],
    'a = b throws away the old a. Save it first: temp = a, then a = b, then b = temp.', skill='math', level=2,
    alts=['a = input()\nb = input()\ntemp = b\nb = a\na = temp\nprint(a, b)'])
fix(U, 'Type three whole numbers. It should print their average: 3, 6 and 9 give <b>6.0</b>. Right now it prints 12.0.',
    'a = int(input())\nb = int(input())\nc = int(input())\nprint(a + b + c / 3)',
    'a = int(input())\nb = int(input())\nc = int(input())\nprint((a + b + c) / 3)', [['3', '6', '9'], ['1', '2', '3'], ['5', '5', '5'], ['0', '0', '0']],
    '/ happens before +, so only c was divided: 3 + 6 + 3.0 = 12.0. Brackets make Python add first: (3 + 6 + 9) / 3 = 6.0.', skill='math', level=3)
know(U, 'In which order does Python work out 2 + 3 * 4 ** 2 ?',
     ['** first, then *, then +', 'Left to right: +, then *, then **', '* first, then **, then +', '+ first, then **, then *'],
     '** is strongest: 4 ** 2 = 16. Then * : 3 * 16 = 48. Then + : 2 + 48 = 50.', skill='math', level=2)
know(U, '// and int() both get rid of decimals. When do they give DIFFERENT answers?',
     ['Negative numbers that do not divide evenly', 'Never: the two always give the same answer', 'Big numbers, like anything over 1000', 'Whole numbers that are already even'],
     'int() chops toward zero, // rounds down. For -7 / 2 = -3.5: int(-7 / 2) gives -3, -7 // 2 gives -4. For -8 / 2 = -4.0 they agree (-4), and for positive numbers they always agree.', skill='math', level=3)

# ================= input() is always text =================
out(U, 'x = input()\nprint(type(x))', ["<class 'float'>", "<class 'int'>", 'float'],
    'The user typed 3.5, but input() ALWAYS gives text, so the type is str.', stdin=['3.5'], skill='input', level=2)
out(U, 'a = input()\nb = input()\nprint(a * 2 + b)', ['10', '3434', 'Error: TypeError'],
    'Both are TEXT. a * 2 repeats "3" into "33", then + glues "4" on: 334. No real math happens at all.', stdin=['3', '4'], skill='input', level=3)
typed(U, 'a = input()\nb = input()\nprint(a + b, int(a) + int(b), float(a) + float(b))',
      'Text + text glues: 25. int + int adds: 7. float + float adds but keeps the point: 7.0.', stdin=['2', '5'], skill='input', level=3)
ty(U, 'input() * 3', 'input() gives the text "7", and text * 3 repeats it into "777" - still text (str), not the number 21.', stdin=['7'], skill='input', level=2)
ty(U, 'input() + 10', 'input() gives the TEXT "5". Text + the number 10 cannot work, so this crashes with a TypeError.', stdin=['5'], skill='input', level=2)
ty(U, 'int(input()) / 2', 'int() makes the number 8, but / ALWAYS gives a float: 8 / 2 = 4.0.', stdin=['8'], skill='input', level=2)
line(U, 'a = input()\nb = int(input())\nc = a + b\nprint(c)',
     'b was converted with int() but a was not. Line 3 tries "3" + 4: text + number, which is a TypeError.', stdin=['3', '4'], skill='input', level=2)

# ================= int() / float() / round() =================
out(U, 'print(float("3"), int("3"))', ['3 3', '3.0 3.0', 'Error: ValueError'],
    'float("3") makes 3.0 (a float always shows its point). int("3") makes 3. Printed with a space: 3.0 3.', skill='convert', level=1)
out(U, 'print(int(float("3.5")))', ['4', '3.5', 'Error: ValueError'],
    'float("3.5") reads the text as 3.5 (that works). Then int(3.5) chops it to 3. Two steps avoid the ValueError of int("3.5").', skill='convert', level=2)
out(U, 'x = int(" 7 ")\nprint(x + 1)', ['71', ' 7 1', 'Error: ValueError'],
    'The text has spaces around the 7. int() ignores spaces at the START and END, so " 7 " becomes 7 and 7 + 1 = 8. (Spaces in the middle, like "7 0", are a ValueError.)', skill='convert', level=3)
out(U, 'x = int(input())\nprint(x)', ['3', '3.0', 'Error: TypeError'],
    'The TEXT "3.0" has a dot, and int() only reads whole-number text: ValueError. int(float("3.0")) would work.', stdin=['3.0'], skill='convert', level=2)
out(U, 'print(round(7.6), int(7.6))', ['8 8', '7 7', '8.0 7'],
    'round() goes to the NEAREST whole number: 7.6 is closer to 8. int() just chops: 7. Both give ints.', skill='convert', level=2)
out(U, 'print(round(9.96, 1))', ['9.9', '10', '9.10'],
    'Keep 1 decimal: the 6 rounds 9.9 up, which carries over to 10.0. It stays a float, so the .0 shows.', skill='convert', level=3)
ty(U, 'round(7.6)', 'round(x) with no second number gives a whole number: 8, an int (no .0).', skill='convert', level=2)
ty(U, 'round(7.64, 1)', 'round(x, 1) keeps one decimal, so the answer is still a float.', skill='convert', level=2)
ty(U, 'int("3.5")', 'int() cannot read text with a dot in it. That is a ValueError, so the answer is Error.', skill='convert', level=2)
fill(U, 'x = ___(" 3.5 ")\nprint(x * 2)', ['float', 'int', 'str'], '7.0',
     'float() ignores the spaces around the number and reads 3.5, so 3.5 * 2 = 7.0. int() crashes on the dot, and str would just repeat the text.', skill='convert', level=2)
fill(U, 'print(___(3.14159, 2))', ['round', 'int', 'float'], '3.14',
     'Only round() takes a second number for how many decimals to keep: 3.14. int() and float() with two values crash.', skill='convert', level=1)
know(U, 'int("3.5") crashes. Which error is it, and why?',
     ['ValueError: the text is not whole', 'TypeError: text mixed with numbers', 'SyntaxError: a dot is not allowed', 'NameError: Python does not know 3.5'],
     'int() got the right TYPE (text), but the VALUE "3.5" is not whole-number text. Wrong value = ValueError. Use int(float("3.5")) to get 3.', skill='convert', level=2)

# ================= types =================
ty(U, '9 // 4', '// with two ints gives an int: 9 // 4 is 2 (4 fits twice into 9). It does NOT make a float like / does.', skill='types', level=1)
ty(U, '7.0 // 2', '7.0 is a float, so even // gives a float: 3.0.', skill='types', level=2)
ty(U, '2 ** -1', 'A negative power means "divide": 2 ** -1 is 1 / 2 = 0.5, a float.', skill='types', level=3)
ty(U, '"ab" * 0', 'Text repeated 0 times is the EMPTY text "". It is still text (str), not 0 and not an error.', skill='types', level=3)
out(U, 'x = "5"\nx = x * 2\nx = int(x) + 1\nprint(x)', ['11', '551', 'Error: TypeError'],
    'x starts as TEXT "5". x * 2 repeats it: "55". int("55") is the number 55, plus 1 is 56.', skill='types', level=3)

# ================= errors =================
out(U, 'age = 11\n    print(age + 1)', ['12', '    12', 'Error: NameError'],
    'Line 2 starts with spaces for no reason. Python is strict about spaces at the start of a line: IndentationError.', skill='errors', level=2)
out(U, 'print("A")\nprint("B"', ['A\nError: SyntaxError', 'A\nB', 'A'],
    'Python READS the whole program before running anything. The missing ) on line 2 is a SyntaxError, so not even line 1 runs.', skill='errors', level=3)
out(U, 'x = 10 - 2 * 5\nprint(7 / x)', ['0.175', '7.0', 'Error: TypeError'],
    '* goes first: 2 * 5 = 10, and 10 - 10 = 0. Then 7 / 0 is a ZeroDivisionError. (0.175 would need brackets.)', skill='errors', level=3)
line(U, 'total = 10\ncount = 0\nprint("Start")\naverage = total / count\nprint(average)',
     'Lines 1-3 run fine. Line 4 divides 10 by count, which is 0: ZeroDivisionError.', skill='errors', level=2)
line(U, 'price = float(input())\nqty = int(input())\nprint(price * qty)',
     'float("2.5") works on line 1. On line 2, int("1.5") cannot read text with a dot: ValueError.', stdin=['2.5', '1.5'], skill='errors', level=2)
line(U, 'x = 5\ny = x * 2\nprint("y is " + y)\nprint(y)',
     'y is the number 10. Line 3 tries "y is " + 10: text + number is a TypeError.', skill='errors', level=1)
line(U, 'name = input()\nage = int(input())\nprint(Name, age)',
     'The variable is name (small n). Line 3 uses Name with a capital N, which was never created: NameError.', stdin=['Ana', '11'], skill='errors', level=2)
line(U, 'a = int(input())\nb = int(input())\nprint(a // b)\nprint(a % (b - 2))',
     'Line 3 is fine: 9 // 2 = 4. On line 4, b - 2 = 0, and % by zero is a ZeroDivisionError too.', stdin=['9', '2'], skill='errors', level=3)
know(U, 'Which error stops the program BEFORE any line runs?',
     ['SyntaxError', 'ValueError', 'ZeroDivisionError', 'NameError'],
     'Python reads the whole file first. If it cannot read it (SyntaxError), nothing runs. The others happen while running, after earlier lines already printed.', skill='errors', level=3)

# ================= whole programs =================
fix(U, 'Type the date as day, month, year. It should print e.g. <b>19/12/2026</b>, but it prints 19 12 2026.',
    'd = input()\nm = input()\ny = input()\nprint(d, m, y)',
    'd = input()\nm = input()\ny = input()\nprint(d, m, y, sep="/")', [['19', '12', '2026'], ['1', '1', '2000'], ['31', '7', '1999']],
    'A comma puts a space between values. sep="/" puts a slash there instead. Gluing with + and "/" also works.',
    skill='programs', level=1, alts=['d = input()\nm = input()\ny = input()\nprint(d + "/" + m + "/" + y)'])
fix(U, 'Type your name and your age. It should print TWO lines, e.g. <b>Name: Ana</b> and then <b>Next year: 12</b>. There are TWO bugs.',
    'name = input()\nage = input()\nprint("Name:", name, end="")\nprint("Next year:", age + 1)',
    'name = input()\nage = int(input())\nprint("Name:", name)\nprint("Next year:", age + 1)', [['Ana', '11'], ['Leo', '9'], ['Mia', '0']],
    'Bug 1: end="" removes the line break, so both lines stick together. Bug 2: age is text, so age + 1 is a TypeError: use int(input()).',
    skill='programs', level=3)
write(U, 'Type a number of minutes (whole number). Print it as hours and minutes: <b>135</b> prints <b>2 h 15 min</b>.',
      'm = int(input())\nprint(m // 60, "h", m % 60, "min")', [['135'], ['60'], ['59'], ['0'], ['600']],
      ['Whole hours: m // 60. Leftover minutes: m % 60.', 'print(m // 60, "h", m % 60, "min")'],
      '// counts the whole hours, % gives the minutes left over. 135 = 2 * 60 + 15.', skill='programs', level=2,
      alts=['m = int(input())\nh = m // 60\nmins = m % 60\nprint(h, "h", mins, "min")', 'm = int(input())\nh = m // 60\nprint(h, "h", m - h * 60, "min")'],
      must=[[r'//', 'Use // to count the whole hours.']])
write(U, 'Type three whole test scores. Print their average rounded to <b>1 decimal</b>: 7, 8 and 10 print <b>8.3</b>.',
      'a = int(input())\nb = int(input())\nc = int(input())\nprint(round((a + b + c) / 3, 1))', [['7', '8', '10'], ['3', '3', '3'], ['1', '2', '2'], ['0', '0', '5']],
      ['Brackets: (a + b + c) / 3', 'round(..., 1) keeps 1 decimal.'],
      '(7 + 8 + 10) / 3 = 8.333..., and round(x, 1) keeps one decimal: 8.3. Without brackets only c would be divided.', skill='programs', level=3,
      alts=['a = int(input())\nb = int(input())\nc = int(input())\navg = (a + b + c) / 3\nprint(round(avg, 1))',
            'a = float(input())\nb = float(input())\nc = float(input())\nprint(round((a + b + c) / 3, 1))'],
      must=[[r'\bround\s*\(', 'Use round(..., 1) to keep 1 decimal.']])
write(U, 'Type an amount of cents (0 to 99). Print how many coins to give back, biggest first, on 4 lines: <b>Quarters: 3</b>, <b>Dimes: 1</b>, <b>Nickels: 0</b>, <b>Pennies: 2</b> (for 87). Quarter = 25, dime = 10, nickel = 5, penny = 1.',
      'c = int(input())\nprint("Quarters:", c // 25)\nc = c % 25\nprint("Dimes:", c // 10)\nc = c % 10\nprint("Nickels:", c // 5)\nprint("Pennies:", c % 5)',
      [['87'], ['0'], ['99'], ['25'], ['41']],
      ['c // 25 = how many quarters. c % 25 = what is still left to pay.', 'Repeat with 10, then 5. What is left at the end are pennies.'],
      '87 // 25 = 3 quarters, 87 % 25 = 12 left. 12 // 10 = 1 dime, 2 left. 2 // 5 = 0 nickels, 2 pennies.', skill='programs', level=3,
      alts=['c = int(input())\nq = c // 25\nc = c - q * 25\nd = c // 10\nc = c - d * 10\nn = c // 5\np = c - n * 5\nprint("Quarters:", q)\nprint("Dimes:", d)\nprint("Nickels:", n)\nprint("Pennies:", p)',
            'c = int(input())\nprint("Quarters:", c // 25)\nprint("Dimes:", c % 25 // 10)\nprint("Nickels:", c % 25 % 10 // 5)\nprint("Pennies:", c % 5)'],
      must=[[r'//', 'Use // to count the coins.']], starter='c = int(input())\nprint("Quarters:", c // 25)\n')
write(U, 'Type a 3-digit whole number. Print the SUM of its digits: <b>472</b> prints <b>13</b> (4 + 7 + 2).',
      'n = int(input())\nprint(n // 100 + n // 10 % 10 + n % 10)', [['472'], ['100'], ['999'], ['505']],
      ['Hundreds: n // 100. Ones: n % 10.', 'Tens: n // 10 % 10 (472 // 10 = 47, 47 % 10 = 7).'],
      '472 // 100 = 4, 472 // 10 % 10 = 7, 472 % 10 = 2. Add them: 13.', skill='math', level=3,
      alts=['n = int(input())\na = n // 100\nb = n // 10 % 10\nc = n % 10\nprint(a + b + c)', 'n = int(input())\nprint(n // 100 + n % 100 // 10 + n % 10)'],
      must=[[r'%', 'Use % (and //) to get the digits - do not type the answer in.']])
write(U, 'Type an item name, its price (decimal) and how many you buy (whole number). Print one line like <b>3 x pen = 4.5</b> (for pen, 1.5, 3).',
      'item = input()\nprice = float(input())\nqty = int(input())\nprint(qty, "x", item, "=", price * qty)',
      [['pen', '1.5', '3'], ['book', '12', '2'], ['gum', '0.25', '4'], ['cap', '9.99', '0']],
      ['price needs float(), qty needs int().', 'Commas put the spaces in for you.'],
      'Convert first: 1.5 * 3 = 4.5. Commas put one space between every piece: 3 x pen = 4.5.', skill='programs', level=2,
      alts=['item = input()\nprice = float(input())\nqty = int(input())\ntotal = price * qty\nprint(qty, "x", item, "=", total)',
            'item = input()\nprice = float(input())\nqty = int(input())\nprint(str(qty) + " x " + item + " = " + str(price * qty))'])
write(U, 'Type a temperature in Fahrenheit (decimals allowed). Print it in Celsius, rounded to 1 decimal. Formula: C = (F - 32) * 5 / 9. <b>100</b> prints <b>37.8</b>.',
      'f = float(input())\nprint(round((f - 32) * 5 / 9, 1))', [['100'], ['212'], ['32'], ['0'], ['98.6']],
      ['Brackets around F - 32!', 'round(c, 1)'],
      '(100 - 32) * 5 / 9 = 37.777..., rounded to 1 decimal is 37.8. Without the brackets, 32 * 5 / 9 would be done first.', skill='programs', level=3,
      alts=['f = float(input())\nc = (f - 32) * 5 / 9\nprint(round(c, 1))', 'f = float(input())\nprint(round((f - 32) / 9 * 5, 1))', 'f = float(input())\nprint(round(5 / 9 * (f - 32), 1))'],
      must=[[r'\bround\s*\(', 'Use round(..., 1).']])
write(U, 'A pizza has 8 slices. Type how many pizzas, then how many people. Share the slices fairly. Print 2 lines: <b>Each: 4</b> and <b>Left: 4</b> (for 3 pizzas and 5 people).',
      'p = int(input())\npeople = int(input())\nslices = p * 8\nprint("Each:", slices // people)\nprint("Left:", slices % people)',
      [['3', '5'], ['1', '8'], ['2', '20'], ['0', '3']],
      ['Total slices = pizzas * 8.', 'Each: slices // people. Left: slices % people.'],
      '3 pizzas = 24 slices. 24 // 5 = 4 each (20 slices), 24 % 5 = 4 left over.', skill='programs', level=3,
      alts=['p = int(input())\nn = int(input())\nprint("Each:", p * 8 // n)\nprint("Left:", p * 8 % n)'],
      must=[[r'%', 'Use % for the leftover slices.']])
