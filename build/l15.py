from lessons import L

L(15, 'Nested loops & algorithms', '🧠', 35,
  'Think like a programmer: trace loops inside loops and build classic algorithms (find the best, search, digits, swap, sort) by hand.',
  ['I can say how many times the inside of a nested loop runs, and print patterns with end=""',
   'I can find the biggest or smallest item without max() or min(), and search with a flag and break',
   'I can take a number apart with // 10 and % 10',
   'I can swap two list items, trace one pass of bubble sort, and check a palindrome with two pointers'],
  [
  ('p', 'A cinema has <b>3 rows</b> with <b>4 seats</b> in each row. How do you print every seat? One loop goes through the rows. But for <b>each</b> row you also need to go through its seats... '
        'That is a <b>loop inside a loop</b>, called a <b>nested loop</b>. Nested loops and a handful of classic <b>algorithms</b> (step-by-step recipes) are what this level is about.'),
  ('try', 'for row in range(1, 4):\n    for seat in range(1, 5):\n        print(f"R{row}S{seat}", end=" ")\n    print()',
   [], 'Predict: how many seats will you see, and on how many lines? Run it. Then make the cinema 2 rows by 6 seats.'),
  ('rule', 'How a nested loop runs',
   'For <b>every single round</b> of the outer loop, the inner loop runs <b>all the way through</b>, starting again from the beginning.<br>'
   'So the inside runs <b>outer x inner</b> times: 3 rows x 4 seats = <b>12</b> (not 3 + 4 = 7).<br>'
   'Outer loop = <b>rows</b>. Inner loop = <b>what goes in one row</b>. <code>end=""</code> keeps printing on the same line, and a bare <code>print()</code> <b>after</b> the inner loop ends the row.'),
  ('trace', 'for i in range(2):\n    for j in range(3):\n        print(i, j)', []),
  ('try', 'n = 4\nfor i in range(1, n + 1):\n    for j in range(i):\n        print("*", end="")\n    print()',
   [], 'In the trace above, j went 0, 1, 2 and then <b>started again at 0</b> when i became 1. Here the inner loop depends on i, so row i gets i stars. Predict the picture, then Run. Challenges: make it upside down with <code>range(n, 0, -1)</code>; print <code>j + 1</code> instead of the star to get 1, 12, 123, 1234.'),
  ('trap', '<b>Where is the <code>print()</code>?</b> Indented under the inner loop, it would end the line after EVERY star (one star per line). Not indented at all, it runs once at the very end. '
           'It must line up with the inner <code>for</code>. And with <code>while</code> loops, set the inner counter (<code>col = 0</code>) <b>inside</b> the outer loop, or the inner loop only works in the first row.'),
  ('h', 'Classic algorithms: find the best, search, digits, sort'),
  ('rule', 'The "best so far" recipe',
   '1) Start from the <b>first item</b>: <code>big = nums[0]</code>.<br>2) Look at every item: <code>if x &gt; big: big = x</code>.<br>3) After the loop, <code>big</code> is the answer. No <code>max()</code> needed.<br>'
   'Same idea for smallest (<code>&lt;</code>), longest word (<code>len</code>), and counting (<code>count += 1</code> inside an <code>if</code>). Accumulators start <b>before</b> the loop: <code>0</code> for a sum, <code>1</code> for a product, <code>""</code> for building text.'),
  ('show', 'nums = [-4, -2, -7]\nbig = 0\nfor x in nums:\n    if x > big:\n        big = x\nprint("starting at 0:", big)\nbig = nums[0]\nfor x in nums:\n    if x > big:\n        big = x\nprint("starting at nums[0]:", big)', []),
  ('trap', '<b>Never start the biggest at 0.</b> If all the numbers are negative, nothing is bigger than 0, so 0 "wins" even though it is not in the list. Start from a real item: <code>nums[0]</code>.'),
  ('try', 'names = ["Ana", "Ben", "Cleo", "Ben"]\ntarget = "Ben"\npos = -1\nfor i in range(len(names)):\n    if names[i] == target:\n        pos = i\n        break\nprint("found at", pos)',
   [], 'pos = -1 means "not found yet". Run it: which Ben is found? Delete the <code>break</code> and run again: now you get the LAST match. Then search for "Zoe". (Good to know: in a nested loop, <code>break</code> leaves only the INNER loop. And a <code>found</code> flag should only switch one way: never reset it to False in an <code>else</code>.)'),
  ('trace', 'n = 472\ntotal = 0\nwhile n > 0:\n    total += n % 10\n    n = n // 10\nprint(total)', []),
  ('rule', 'Taking a number apart',
   '<code>n % 10</code> is the <b>last digit</b> (472 % 10 = 2). <code>n // 10</code> <b>chops it off</b> (472 // 10 = 47). Repeat <code>while n &gt; 0</code>.<br>'
   'Sum of digits: <code>total += n % 10</code>. Count digits: <code>count += 1</code>. Reverse: <code>rev = rev * 10 + n % 10</code> (123 becomes 321). '
   'Divisors and primes use the same <code>%</code>: <code>d</code> divides <code>n</code> when <code>n % d == 0</code>.'),
  ('p', 'To <b>swap</b> two list items you need a <b>temporary</b> variable, like swapping the drinks in two full glasses: you need a third glass. '
        '<b>Bubble sort</b> walks through the list and swaps every pair of neighbours that is in the wrong order. Watch ONE pass: the <b>biggest</b> number (5) bubbles to the end, but the list is not sorted yet, so more passes are needed. '
        'It uses <code>range(len(nums) - 1)</code> because the last <code>i</code> still needs a neighbour at <code>i + 1</code>.'),
  ('trace', 'nums = [4, 2, 5, 1]\nfor i in range(len(nums) - 1):\n    if nums[i] > nums[i + 1]:\n        temp = nums[i]\n        nums[i] = nums[i + 1]\n        nums[i + 1] = temp\nprint(nums)', []),
  ('try', 'word = "racecar"\nleft = 0\nright = len(word) - 1\nsame = True\nwhile left < right:\n    if word[left] != word[right]:\n        same = False\n    left += 1\n    right -= 1\nprint(same)',
   [], '<b>Two pointers</b> walk in from both ends at once, so you can check a palindrome without reversing anything. How many pairs get compared for "racecar" (7 letters)? Try "rotor", "abca" and "noon". Then try a Collatz run: <code>n = 6</code>, <code>while n != 1:</code> halve it if even, else <code>3 * n + 1</code>, and count the steps (6 takes 8).'),
  ('table', ['Mistake', 'What happens'], [
     ['<code>big = 0</code> to find the biggest of <code>[-4, -2, -7]</code>', 'No error, but it prints 0 (start from <code>nums[0]</code>)'],
     ['<code>total = 0</code> inside the loop', 'No error, but the total restarts every round'],
     ['inner <code>while</code> counter set only once, before both loops', 'No error, but only the first row is printed'],
     ['<code>for i in range(len(nums)):</code> using <code>nums[i + 1]</code>', 'IndexError on the last round'],
     ['swap without temp: <code>a[0] = a[2]</code> then <code>a[2] = a[0]</code>', 'No error, but one value is lost: [3, 9, 5] becomes [5, 9, 5]'],
     ['<code>n = n / 10</code> instead of <code>n // 10</code> in a digit loop', 'No error, but n becomes a float and the loop runs over 300 times: a wrong answer'],
     ['<code>total = total + d</code> where <code>d</code> comes from <code>str(n)</code>', 'TypeError (int + str); use <code>int(d)</code>'],
     ['<code>range(n / 2)</code>', 'TypeError (range needs an int; use <code>n // 2</code>)'],
     ['<code>grid[2][0]</code> on a grid with 2 rows', 'IndexError (rows are 0 and 1)']]),
  ('quick', 'How many times does <code>print</code> run?<br><code>for i in range(5):<br>&nbsp;&nbsp;&nbsp;&nbsp;for j in range(3):<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print(i, j)</code>',
   ['15', '8', '5', '3'], 0, 'For each of the 5 values of i, the inner loop runs all 3 rounds: 5 x 3 = 15.'),
  ('quick', 'What is <code>2024 % 10</code> and <code>2024 // 10</code>?', ['4 and 202', '202 and 4', '4 and 202.4', '2 and 024'], 0,
   '% 10 gives the last digit, 4. // 10 is whole-number division, so the last digit is chopped off: 202.'),
  ('quick', 'One pass of bubble sort on <code>[3, 1, 2]</code> gives...', ['[1, 2, 3]', '[1, 3, 2]', '[3, 1, 2]', '[2, 1, 3]'], 0,
   '3 > 1: swap to [1, 3, 2]. Then 3 > 2: swap to [1, 2, 3]. Here one pass happens to be enough, because the only problem was the big 3 at the front.'),
  ])
