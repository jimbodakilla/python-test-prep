from dsl import *
U = 16
S = 'tloops'
LOOP = [[r'\b(for|while)\b', 'Use a for loop or a while loop here - do not write every line by hand.']]

# ================================================================== out (predict the output)
# ---- level 1: the basics
out(U, 'for k in range(2):\n    print("Hip")\nprint("Hooray!")', ['Hip\nHooray!\nHip\nHooray!', 'Hip\nHip\nHip\nHooray!', 'Hip\nHooray!'],
    'range(2) makes 2 rounds, so the indented print("Hip") runs twice. print("Hooray!") is NOT indented, so it is not part of the loop and runs once, at the end.', skill=S, level=1)
out(U, 'for n in range(2, 6):\n    print(n)', ['2\n3\n4\n5\n6', '3\n4\n5\n6', '0\n1\n2\n3\n4\n5'],
    'range(2, 6) starts AT 2 and stops just BEFORE 6, so n is 2, 3, 4, 5. The stop number 6 is never reached.', skill=S, level=1)
out(U, 'for letter in "cat":\n    print(letter)', ['cat', 'c a t', '0\n1\n2'],
    'A for loop over a string visits it one letter at a time: letter is "c", then "a", then "t". Each print starts a new line.', skill=S, level=1)
out(U, 'for i in range(3):\n    print("*", end="")', ['*\n*\n*', '* * *', '*'],
    'The loop prints a star 3 times. end="" means "do not go to a new line afterwards", so the 3 stars stick together: ***.', skill=S, level=1)
out(U, 'x = 5\nwhile x < 8:\n    print(x)\n    x += 1', ['5\n6\n7\n8', '6\n7\n8', '5'],
    'x is 5, 6, 7 and each one is printed. Then x becomes 8, the test 8 < 8 is False, and the loop stops before printing 8.', skill=S, level=1)
out(U, 'for i in range(1, 4):\n    print(i * 10)', ['0\n10\n20', '10\n20\n30\n40', '1\n2\n3'],
    'range(1, 4) gives i = 1, 2, 3. Each round prints i * 10, which is 10, 20, 30.', skill=S, level=1)
out(U, 'count = 0\nfor ch in "banana":\n    count += 1\nprint(count)', ['5', '1', 'banana'],
    '"banana" has 6 letters, so the loop runs 6 times and count += 1 adds 1 each time: count ends at 6.', skill=S, level=1)
out(U, 'for i in range(3):\nprint("Hello")', ['Hello\nHello\nHello', 'Hello', 'Error: NameError'],
    'The line after for ...: must be indented to be the loop body. Here it is not, so Python refuses to start and reports IndentationError.', skill=S, level=1)
# ---- level 2
out(U, 'print("start")\nfor i in range(0):\n    print(i)\nprint("end")', ['start\n0\nend', 'start\n0\n1\nend', 'end'],
    'range(0) is empty (it starts at 0 and must stop before 0), so the loop body runs 0 times. Only start and end are printed.', skill=S, level=2)
out(U, 'for i in range(10, 0, -3):\n    print(i)', ['10\n7\n4\n1\n-2', '10\n7\n4', '7\n4\n1'],
    'Start at 10 and add -3 each time: 10, 7, 4, 1. The next number, -2, is past the stop 0, so the loop ends after 1.', skill=S, level=2)
out(U, 'for i in range(1, 10, 2):\n    print(i, end=" ")', ['1 3 5 7 9 11', '2 4 6 8', '1\n3\n5\n7\n9'],
    'Start at 1, step +2: 1, 3, 5, 7, 9. The next one, 11, is past 10. end=" " puts a space instead of a new line, so all of them are on one line.', skill=S, level=2)
out(U, 'total = 0\nfor x in range(2, 9, 2):\n    total += x\nprint(total)', ['30', '12', '8'],
    'range(2, 9, 2) gives 2, 4, 6, 8 (10 would be past 9). total goes 0, 2, 6, 12, 20, so it prints 20.', skill=S, level=2)
out(U, 'for i in range(4):\n    print(i, end=",")', ['0,1,2,3', '0, 1, 2, 3,', '0\n1\n2\n3'],
    'Each print ends with a comma instead of a new line, so you get 0, then 1, then 2, then 3, each followed by a comma: 0,1,2,3, (the last comma is printed too).', skill=S, level=2)
out(U, 'for i in range(1, 4):\n    print("ha" * i)', ['ha\nha\nha', 'hahaha', 'ha\nhaha'],
    'Text times a number repeats the text. i is 1, 2, 3, so the lines are "ha" * 1, "ha" * 2 and "ha" * 3: ha, haha, hahaha.', skill=S, level=2)
out(U, 'x = 3\nfor i in range(4):\n    x = x * 2\nprint(x)', ['24', '96', '12'],
    'x is doubled 4 times: 3, 6, 12, 24, 48. range(4) means 4 rounds, so the answer is 48.', skill=S, level=2)
out(U, 'n = input()\nfor i in range(n):\n    print(i)', ['0\n1\n2', '3', 'Error: ValueError'],
    'input() always gives text, so n is "3", not 3. range("3") does not work: Python stops with TypeError. Use n = int(input()).', stdin=['3'], skill=S, level=2)
out(U, 't = 3\nwhile t >= 0:\n    print(t)\n    t -= 1', ['3\n2\n1', '2\n1\n0', '3\n2\n1\n0\n-1'],
    'The test is t >= 0, so 0 still counts: t is 3, 2, 1, 0 and all four are printed. When t becomes -1, -1 >= 0 is False and the loop stops.', skill=S, level=2)
# ---- level 3
out(U, 'word = ""\nfor ch in "abc":\n    word = ch + word\nprint(word)', ['abc', 'c', 'a'],
    'The new letter is put in FRONT each time: "a", then "b" + "a" = "ba", then "c" + "ba" = "cba". The word comes out backwards.', skill=S, level=3)
out(U, 'n = 20\nwhile n > 1:\n    n = n // 2\n    print(n)', ['20\n10\n5\n2\n1', '10\n5\n2', '10\n5\n2\n1\n0'],
    'n // 2 halves n and drops the remainder: 20 -> 10 -> 5 -> 2 -> 1, and each new value is printed. Now 1 > 1 is False, so the loop stops.', skill=S, level=3)
out(U, 'for i in range(3):\n    total = 0\n    total += 5\nprint(total)', ['15', '0', 'Error: NameError'],
    'total = 0 is INSIDE the loop, so every round resets it to 0 and then adds 5. After the last round it is just 5, not 15.', skill=S, level=3)
out(U, 'for i in range(2):\n    for j in range(3):\n        print("#", end="")\n    print()', ['######', '##\n##\n##', '###'],
    'The outer loop makes 2 rows. In each row the inner loop prints 3 # on one line, then the empty print() ends the row: ### and ###.', skill=S, level=3)
out(U, 'total = 0\nfor i in range(5):\n    total += 2\nprint(i, total)', ['5 10', '4 8', '5 12'],
    'i goes 0, 1, 2, 3, 4, so after the loop i keeps its LAST value, 4 (range(5) never reaches 5). The loop ran 5 times, so total is 5 x 2 = 10.', skill=S, level=3)
out(U, 'n = int(input())\nfor i in range(n):\n    print(input() * 2)', ['ab\n7', '2\nab\n7', 'abab\n14'],
    'The first input says 2 rounds. Each round reads a NEW line of text and prints it twice: "ab" * 2 is abab and "7" * 2 is 77 (text, not 14!).', stdin=['2', 'ab', '7'], skill=S, level=3)
out(U, 'i = 0\nwhile i < 10:\n    i += 3\nprint(i)', ['9', '10', '3'],
    'i goes 0, 3, 6, 9. At 9 the test 9 < 10 is still True, so it adds 3 once more and i becomes 12. Then 12 < 10 is False.', skill=S, level=3)

# ================================================================== typed (type the exact output)
typed(U, 'for i in range(2, 5):\n    print(i * i)', 'i is 2, 3, 4 (5 is the stop and is not included). i * i gives 4, 9, 16, one per line.', skill=S, level=1)
typed(U, 'n = 0\nfor i in range(4):\n    n += 3\nprint(n)', 'range(4) means 4 rounds, and each round adds 3: 3, 6, 9, 12. The print is after the loop, so only 12 appears.', skill=S, level=1)
typed(U, 'for i in range(3):\n    print("Round", i + 1)\nprint("Game over")', 'i is 0, 1, 2, so i + 1 is 1, 2, 3. "Game over" is not indented, so it prints once after the loop.', skill=S, level=1)
typed(U, 'for i in range(1, 4):\n    print(i, "x 2 =", i * 2)', 'range(1, 4) stops BEFORE 4, so i is only 1, 2, 3: three lines. Each line is i, then "x 2 =", then i * 2: 1 x 2 = 2, 2 x 2 = 4, 3 x 2 = 6.', skill=S, level=1)
typed(U, 'for ch in "Hi!":\n    print(ch, ch)', 'The loop visits "H", "i" and "!" (yes, ! is a character too). Each round prints the letter twice with a space between.', skill=S, level=2)
typed(U, 'for i in range(5, 0, -2):\n    print(i)', 'Start at 5 and step -2: 5, 3, 1. The next would be -1, which is past the stop 0, so the loop ends.', skill=S, level=2)
typed(U, 'text = ""\nfor i in range(3):\n    text = text + str(i)\nprint(text)', 'str(i) turns 0, 1, 2 into text, and + glues text together: "" -> "0" -> "01" -> "012". Glued text, not the sum 3.', skill=S, level=2)
typed(U, 'n = int(input())\ntotal = 0\nfor i in range(n):\n    total += float(input())\nprint(total)',
      'n is 3, so the loop reads 3 numbers: 1.5 + 2.0 + 0.5 = 4.0. float() makes decimals, so the answer is 4.0, not 4.',
      stdin=['3', '1.5', '2', '0.5'], skill=S, level=3)
typed(U, 'a = 1\nb = 1\nfor i in range(4):\n    c = a + b\n    a = b\n    b = c\n    print(c, end=" ")',
      'Each round c is the sum of the last two numbers: 1 + 1 = 2, 1 + 2 = 3, 2 + 3 = 5, 3 + 5 = 8. end=" " keeps them on one line.', skill=S, level=3)
typed(U, 'for i in range(1, 4):\n    print(i, end=": ")\n    for j in range(i):\n        print("o", end="")\n    print()',
      'Row i first prints "i: ", then the inner loop prints i letters o (range(i) runs i times), then print() ends the line: 1: o, 2: oo, 3: ooo.', skill=S, level=3)
typed(U, 'k = 100\nwhile k > 10:\n    k = k // 3\n    print(k)',
      '100 // 3 = 33 (33 > 10, keep going), 33 // 3 = 11 (11 > 10, keep going), 11 // 3 = 3. Now 3 > 10 is False and the loop stops.', skill=S, level=3)

# ================================================================== ty (what type?)
C3 = ['int', 'float', 'str']
ty(U, 'count', 'count starts as the whole number 0 and += 1 adds a whole number each round, so it stays an int (it ends at 3).',
   setup='count = 0\nfor ch in "abc":\n    count += 1', skill=S, level=1, choices=C3)
ty(U, 'ch', 'A for loop over a string gives you one character at a time, and each one is text. "3" is a str even though it looks like a number.',
   setup='for ch in "123":\n    x = 1', skill=S, level=2, choices=C3)
ty(U, 'word', 'word starts as the empty text "" and each round glues on str(i), so it is text the whole time: "012" is a str.',
   setup='word = ""\nfor i in range(3):\n    word = word + str(i)', skill=S, level=2, choices=C3)
ty(U, 'total', 'total starts as the int 0, but i / 2 uses /, which always gives a float. int + float is a float, so total ends as 3.0.',
   setup='total = 0\nfor i in range(4):\n    total = total + i / 2', skill=S, level=3, choices=C3)

# ================================================================== line (which line crashes?)
line(U, 'for i in range(3)\n    print(i)\nprint("done")',
     'Line 1 has no colon at the end of the for line. Python cannot read the program, so it reports SyntaxError on line 1.', skill=S, level=1)
line(U, 'print("Counting")\nfor i in range(1, 4):\n    print(i)\n        print(i * 2)',
     'Line 4 is indented MORE than line 3 for no reason. Lines in the same loop body must line up, so Python stops with IndentationError on line 4.', skill=S, level=1)
line(U, 'word = "abc"\nfor ch in word:\n    print(ch + 1)',
     'ch is the text "a". Text + a number is not allowed, so line 3 crashes with TypeError on the very first round.', skill=S, level=2)
line(U, 'n = 5\nwhile n > 0:\n    print(100 // (n - 2))\n    n -= 1',
     'n is 5, 4, 3 and the division works (33, 50, 100). On the 4th round n is 2, so n - 2 is 0 and line 3 crashes with ZeroDivisionError.', skill=S, level=2)
line(U, 'x = 10\nfor i in range(4):\n    print(x)\n    x = x // (2 - i)',
     'Round 1: 10 // 2 = 5. Round 2: 5 // 1 = 5. Round 3: i is 2, so 2 - i is 0 and line 4 crashes with ZeroDivisionError. Lines that worked before can crash later!', skill=S, level=3)
line(U, 'n = int(input())\ntotal = 0\nfor i in range(n):\n    x = int(input())\n    total += x\nprint(total)',
     'The loop reads 4 fine, but on the 2nd round the input is "2.5". int() cannot turn text with a decimal point into a whole number, so line 4 crashes with ValueError.',
     stdin=['3', '4', '2.5', '1'], skill=S, level=3)

# ================================================================== fill (one blank)
fill(U, 'for i in range(1, ___):\n    print(i)', ['6', '5', '4'], '1\n2\n3\n4\n5',
     'To print 1 to 5 the stop must be 6, because range never reaches the stop. range(1, 5) would stop at 4.', skill=S, level=1)
fill(U, 'count = 0\nfor ch in "pizza":\n    ___\nprint(count)', ['count += 1', 'count = 1', 'count += ch'], '5',
     '"pizza" has 5 letters. count += 1 adds 1 every round, giving 5. count = 1 just sets it to 1 again, and count += ch tries to add text to a number.', skill=S, level=1)
fill(U, 'for i in range(10, 0, ___):\n    print(i)', ['-2', '2', '-1'], '10\n8\n6\n4\n2',
     'To count DOWN by 2 the step must be -2: 10, 8, 6, 4, 2. A step of 2 would try to count up from 10 to 0, so nothing is printed.', skill=S, level=2)
fill(U, 'total = ___\nfor i in range(1, 5):\n    total *= i\nprint(total)', ['1', '0', 'i'], '24',
     'We multiply 1 x 2 x 3 x 4 = 24, so the product must start at 1. Starting at 0 gives 0 forever (0 times anything is 0), and i does not exist yet.', skill=S, level=2)
fill(U, 'n = 3\nwhile n ___ 0:\n    print(n)\n    n -= 1', ['>', '>=', '<'], '3\n2\n1',
     'We want 3, 2, 1 and then stop. n > 0 is False once n is 0. With >= the 0 is printed too, and with < the test 3 < 0 is False at once, so nothing prints.', skill=S, level=2)
fill(U, 'for i in range(3):\n    for j in range(___):\n        print("*", end="")\n    print()', ['i + 1', 'i', '3'], '*\n**\n***',
     'i is 0, 1, 2 but we want 1, 2, 3 stars, so the inner loop must run i + 1 times. range(i) gives 0, 1, 2 stars, and range(3) gives 3 stars every row.', skill=S, level=3)

# ================================================================== fix (find the bug)
fix(U, 'It should print the numbers 1 to N, one per line (N = 3 prints 1, 2, 3). It prints 0, 1, 2 instead. Fix it.',
    'n = int(input())\nfor i in range(n):\n    print(i)',
    'n = int(input())\nfor i in range(1, n + 1):\n    print(i)',
    [['3'], ['1'], ['5']],
    'range(n) starts at 0 and stops before n, so it gives 0 to n - 1. range(1, n + 1) starts at 1 and includes n.', skill=S, level=1,
    alts=['n = int(input())\nfor i in range(n):\n    print(i + 1)'])
fix(U, 'It should print <b>Hello!</b> N times, but Python will not even start. Fix it.',
    'n = int(input())\nfor i in range(n)\n    print("Hello!")',
    'n = int(input())\nfor i in range(n):\n    print("Hello!")',
    [['3'], ['1'], ['4']],
    'Every for line must end with a colon. Without it Python stops with SyntaxError before running anything.', skill=S, level=1)
fix(U, 'It should read a number N and print N stars, one per line. It crashes. Fix it.',
    'n = input()\nfor i in range(n):\n    print("*")',
    'n = int(input())\nfor i in range(n):\n    print("*")',
    [['3'], ['1'], ['5']],
    'input() gives text like "3", and range() needs a whole number. int(input()) turns "3" into 3.', skill=S, level=2)
fix(U, 'It should print the squares 1, 4, 9 ... up to N x N, one per line. It gets stuck and never stops. Fix it.',
    'n = int(input())\ni = 1\nwhile i <= n:\n    print(i * i)',
    'n = int(input())\ni = 1\nwhile i <= n:\n    print(i * i)\n    i += 1',
    [['3'], ['1'], ['5']],
    'Nothing inside the loop changes i, so i <= n stays True forever. Add i += 1 at the end of the loop body so i grows and the loop can end.', skill=S, level=2)
fix(U, 'It should count down from N to 1 and then print <b>Liftoff!</b> But it prints only Liftoff! Fix it.',
    'n = int(input())\nfor i in range(n, 0, 1):\n    print(i)\nprint("Liftoff!")',
    'n = int(input())\nfor i in range(n, 0, -1):\n    print(i)\nprint("Liftoff!")',
    [['3'], ['1'], ['5']],
    'A step of 1 counts UP, but the stop 0 is below n, so the range is empty. Counting down needs a negative step: range(n, 0, -1).', skill=S, level=2)
fix(U, 'It should read a word and print it <b>backwards</b> (cat -> tac). It prints the word the normal way. Fix it.',
    'word = input()\nrev = ""\nfor ch in word:\n    rev = rev + ch\nprint(rev)',
    'word = input()\nrev = ""\nfor ch in word:\n    rev = ch + rev\nprint(rev)',
    [['cat'], ['a'], ['Python']],
    'rev + ch puts each new letter at the END, which rebuilds the same word. ch + rev puts each new letter in FRONT, so the word comes out reversed.', skill=S, level=3)
fix(U, 'It should read N, then N prices (they can have decimals), and print the total. 3 prices 1.5, 2, 0.25 give 3.75. It is broken. Fix BOTH bugs.',
    'n = int(input())\nfor i in range(n):\n    total = 0\n    total += int(input())\nprint(total)',
    'n = int(input())\ntotal = 0\nfor i in range(n):\n    total += float(input())\nprint(total)',
    [['3', '1.5', '2', '0.25'], ['2', '10', '5'], ['1', '0.5']],
    'Bug 1: total = 0 inside the loop resets the total every round - move it above the loop. Bug 2: prices like 1.5 need float(input()), int() crashes on them.',
    skill=S, level=3,
    alts=['n = int(input())\ntotal = 0\ni = 0\nwhile i < n:\n    total += float(input())\n    i += 1\nprint(total)'])

# ================================================================== write (write the program)
write(U, 'Read a whole number <b>N</b> and print <b>I love Python</b> N times, one per line. (For 0 nothing is printed.)',
      'n = int(input())\nfor i in range(n):\n    print("I love Python")',
      [['3'], ['1'], ['0'], ['5']],
      ['range(n) makes exactly n rounds.', 'Put the print inside the loop (indented).'],
      'for i in range(n) runs the indented print exactly n times. For n = 0 the range is empty, so nothing is printed.', skill=S, level=1,
      alts=['n = int(input())\ni = 0\nwhile i < n:\n    print("I love Python")\n    i += 1'],
      must=LOOP, starter='n = int(input())\n')
write(U, 'Read a word and print each of its letters on its own line. If the user types Python, your program prints P, y, t, h, o and n, one per line.',
      'word = input()\nfor ch in word:\n    print(ch)',
      [['Python'], ['a'], ['loop'], ['Hi there']],
      ['for ch in word: gives you one letter at a time.', 'print(ch) inside the loop.'],
      'A for loop over a string visits every character in order, including spaces, and print(ch) shows each on its own line.', skill=S, level=1,
      alts=['word = input()\nfor i in range(len(word)):\n    print(word[i])'],
      must=LOOP)
write(U, 'Read a whole number <b>N</b> and print all the <b>even</b> numbers from 2 up to N, one per line. (N = 7 prints 2, 4, 6. N = 8 also prints 8.)',
      'n = int(input())\nfor i in range(2, n + 1, 2):\n    print(i)',
      [['7'], ['8'], ['2'], ['1'], ['12']],
      ['Start at 2 and step by 2.', 'The stop must be n + 1 so that N itself is included when it is even.'],
      'range(2, n + 1, 2) starts at 2 and jumps by 2. The + 1 makes sure N is included when it is even, because range never reaches its stop.', skill=S, level=2,
      alts=['n = int(input())\ni = 2\nwhile i <= n:\n    print(i)\n    i += 2',
            'n = int(input())\nfor i in range(1, n // 2 + 1):\n    print(i * 2)'],
      must=LOOP)
write(U, 'Read a whole number <b>N</b> and print the <b>sum of the odd numbers</b> from 1 to N. (N = 5: 1 + 3 + 5 = 9. N = 0 prints 0.)',
      'n = int(input())\ntotal = 0\nfor i in range(1, n + 1, 2):\n    total += i\nprint(total)',
      [['5'], ['1'], ['10'], ['0'], ['6']],
      ['Loop with range(1, n + 1, 2): it gives 1, 3, 5 ... and the + 1 lets N itself in.', 'Inside the loop: total += i', 'print(total) AFTER the loop, not indented.'],
      'An accumulator with a step: start total at 0, add 1, 3, 5 ... up to N, then print once. For N = 10 the odd numbers 1 + 3 + 5 + 7 + 9 make 25.', skill=S, level=2,
      alts=['n = int(input())\ntotal = 0\ni = 1\nwhile i <= n:\n    total += i\n    i += 2\nprint(total)'],
      must=LOOP, starter='n = int(input())\ntotal = 0\n')
write(U, 'Read a whole number <b>N</b> and print the squares 1, 4, 9 ... up to N x N on <b>one line</b> with a space between them. (N = 4 prints 1 4 9 16.)',
      'n = int(input())\nfor i in range(1, n + 1):\n    print(i * i, end=" ")\nprint()',
      [['4'], ['1'], ['6'], ['10']],
      ['for i in range(1, n + 1):', 'print(i * i, end=" ") stays on the same line.'],
      'i goes from 1 to N and each round prints i * i. end=" " puts a space instead of a new line, so all the squares are on one line.', skill=S, level=2,
      alts=['n = int(input())\ni = 1\nwhile i <= n:\n    print(i * i, end=" ")\n    i += 1\nprint()',
            'n = int(input())\nfor i in range(1, n + 1):\n    print(i ** 2, end=" ")'],
      must=LOOP)
write(U, 'Read a whole number <b>N</b>. Print the powers of 2 (1, 2, 4, 8, ...) that are <b>smaller than N</b>, one per line. (N = 20 prints 1, 2, 4, 8, 16. N = 1 prints nothing.) Use a <b>while</b> loop.',
      'n = int(input())\np = 1\nwhile p < n:\n    print(p)\n    p = p * 2',
      [['20'], ['2'], ['1'], ['100'], ['16']],
      ['Start with p = 1.', 'while p < n:', 'Inside: print(p), then p = p * 2 so the loop can end.'],
      'We do not know how many rounds we need, so while is the right loop. p doubles every round; once it reaches N or more, p < n is False and the loop stops. For N = 16, 16 itself is not printed.', skill=S, level=3,
      alts=['n = int(input())\np = 1\nwhile p < n:\n    print(p)\n    p *= 2'],
      must=[[r'\bwhile\b', 'This task asks for a while loop: keep doubling while the number is smaller than N.']], starter='n = int(input())\np = 1\n')
write(U, 'Read a word and print it <b>backwards</b>. (loop prints pool.) Build the answer in a loop.',
      'word = input()\nrev = ""\nfor ch in word:\n    rev = ch + rev\nprint(rev)',
      [['loop'], ['a'], ['Python'], ['racecar'], ['ab cd']],
      ['Start with an empty string: rev = "".', 'for ch in word:', 'Put each new letter in FRONT: rev = ch + rev'],
      'Each letter is glued to the FRONT of rev, so the last letter ends up first: l, ol, ool, pool.', skill=S, level=3,
      alts=['word = input()\nfor i in range(len(word) - 1, -1, -1):\n    print(word[i], end="")\nprint()',
            'word = input()\nrev = ""\ni = len(word) - 1\nwhile i >= 0:\n    rev = rev + word[i]\n    i -= 1\nprint(rev)'],
      must=LOOP, starter='word = input()\nrev = ""\n')
write(U, 'Read a whole number <b>N</b>, then read N whole numbers. After each one, print the <b>running total</b> so far, all on one line. (N = 3 with 3, 5, 1 prints 3 8 9.)',
      'n = int(input())\ntotal = 0\nfor i in range(n):\n    total += int(input())\n    print(total, end=" ")\nprint()',
      [['3', '3', '5', '1'], ['1', '7'], ['4', '10', '-2', '0', '5'], ['2', '0', '0']],
      ['total = 0 before the loop.', 'Inside the loop: read a number, add it, print total with end=" ".'],
      'The print is INSIDE the loop this time, because we want to see total after every number: 3, then 3 + 5 = 8, then 8 + 1 = 9.', skill=S, level=3,
      alts=['n = int(input())\ntotal = 0\ni = 0\nwhile i < n:\n    total = total + int(input())\n    print(total, end=" ")\n    i += 1\nprint()'],
      must=LOOP, starter='n = int(input())\ntotal = 0\n')
write(U, 'Read two whole numbers: <b>rows</b> and then <b>cols</b>. Print a grid: each row shows the numbers 1 to cols with a space between. (2 and 3 prints "1 2 3" two times.)',
      'rows = int(input())\ncols = int(input())\nfor r in range(rows):\n    for c in range(1, cols + 1):\n        print(c, end=" ")\n    print()',
      [['2', '3'], ['1', '1'], ['3', '5'], ['4', '2']],
      ['You need a loop inside a loop (nested).', 'The inner loop prints one row with end=" ".', 'An empty print() after the inner loop starts the next row.'],
      'The outer loop runs once per row. Inside it, the inner loop prints 1 to cols on one line, and the empty print() moves to the next line.', skill=S, level=3,
      alts=['rows = int(input())\ncols = int(input())\nr = 0\nwhile r < rows:\n    c = 1\n    while c <= cols:\n        print(c, end=" ")\n        c += 1\n    print()\n    r += 1'],
      must=[[r'\b(for|while)\b[\s\S]*\b(for|while)\b', 'Use two loops: one for the rows and one inside it for the numbers in a row.']], starter='rows = int(input())\ncols = int(input())\n')

# ================================================================== know (concept questions)
know(U, 'How many times does the body of <code>for i in range(2, 7):</code> run?', ['5 times', '6 times', '7 times', '4 times'],
     'range(2, 7) gives 2, 3, 4, 5, 6. That is 5 numbers (7 - 2 = 5), because the stop 7 is never included.', skill=S, level=1)
know(U, 'How does Python know which lines belong to a loop?', ['They are indented under the loop line', 'They come right after the loop line', 'They each end with a colon at the end', 'They all use the loop variable i'],
     'The body of a loop is every line indented (moved right) under the for/while line. The first line that is not indented is after the loop and runs only once.', skill=S, level=1)
know(U, 'You must keep asking for numbers until the user types 0, and you do not know how many will come. Which loop fits best?',
     ['A while loop with a condition', 'A for loop with range(10)', 'A for loop over the word "0"', 'No loop, just ten input() lines'],
     'When you do not know the number of rounds in advance, use while: it keeps going as long as its condition is True (here: the number is not 0).', skill=S, level=2)
know(U, 'Why does this loop never stop?', ['n never changes, so n < 5 is always True', 'The test should use <= instead of <', 'print(n) cannot go inside a while loop', 'n = 1 should be written inside the loop'],
     'n starts at 1 and nothing in the body changes it, so 1 < 5 is True every time. Adding n += 1 in the body lets n reach 5 and stop the loop.', skill=S, level=2,
     code='n = 1\nwhile n < 5:\n    print(n)')
know(U, 'You multiply numbers together in a loop: <code>result *= i</code>. What should <code>result</code> start as?',
     ['1, so multiplying does not lose anything', '0, the same as when you add things up', 'Nothing, Python sets it up by itself', 'The last number you want to multiply'],
     'A product starts at 1 because 1 x anything = that number. If it started at 0, every multiplication would give 0 again.', skill=S, level=2)
know(U, 'What does <code>break</code> do inside a loop?', ['It leaves the loop right away', 'It skips only this one round', 'It starts the loop again at 0', 'It stops the program with an error'],
     'break ends the whole loop at once; Python continues with the first line after the loop. (It does not skip just one round, and it is not an error.)', skill=S, level=2)
know(U, 'How many lines does this print?', ['12 lines', '7 lines', '4 lines', '3 lines'],
     'The inner loop prints 4 lines, and the outer loop runs it 3 times: 3 x 4 = 12 lines. With nested loops you MULTIPLY the rounds, you do not add them.', skill=S, level=3,
     code='for i in range(3):\n    for j in range(4):\n        print(i, j)')

# ---- review additions: the sentinel loop ("until the user types 0") and range() with a float ----
out(U, 'total = 0\nx = int(input())\nwhile x != 0:\n    total += x\n    x = int(input())\nprint(total)', ['4', '0', '6\n0'],
    'The first input (4) is read BEFORE the loop. 4 != 0, so total becomes 4 and the next input (2) is read at the END of the body. Then 0 arrives, 0 != 0 is False, the loop stops and 6 is printed once.',
    stdin=['4', '2', '0'], skill=S, level=3)
line(U, 'n = float(input())\nfor i in range(n):\n    print(i)', 'float(input()) turns "4" into 4.0, a float. range() only takes whole numbers (int), so line 2 crashes with TypeError. Use int(input()) for a number of rounds.',
     stdin=['4'], skill=S, level=2)
write(U, 'Keep reading whole numbers until the user types <b>0</b>. Then print how many numbers were typed (do not count the 0). Example: 5, 8, 0 prints 2.',
      'count = 0\nx = int(input())\nwhile x != 0:\n    count += 1\n    x = int(input())\nprint(count)',
      [['5', '8', '0'], ['0'], ['7', '0'], ['1', '2', '3', '4', '0']],
      ['Read the first number BEFORE the loop.', 'while x != 0: keeps going until a 0 arrives.', 'At the END of the body read the next number, or the loop never ends.'],
      'Read once before the loop, then again at the end of every round. If the very first number is 0, the loop body never runs and 0 is printed.',
      skill=S, level=3, must=[[r'\bwhile\b', 'Use a while loop: you do not know how many numbers will come.']],
      starter='count = 0\nx = int(input())\n')
