from lessons import L
L(16, 'Loops for the test: for, range, while', '🔁', 35,
  'Make Python repeat steps with for and while, know exactly which numbers range() makes, and add things up, count and build text inside a loop.',
  ['I can say exactly which numbers range(stop), range(start, stop) and range(start, stop, step) make, even counting down',
   'I can use an accumulator (total = 0 before the loop, total += x inside) to add up, count or build a string',
   'I can write a while loop with a counter and a condition, and make sure it ends',
   'I can read N numbers with input() in a loop and print on one line with end=" "'],
  [
  ('p', 'Your teacher asks you to print the numbers 1 to 100. You could type <code>print(1)</code>, <code>print(2)</code> ... 100 times. Or you could write <b>2 lines</b> and let Python do the repeating. That is a <b>loop</b>: you write the steps <b>once</b>, and Python runs them again and again. Watch it happen one step at a time:'),
  ('trace', 'for n in range(3):\n    print("n is", n)\nprint("after the loop")', []),
  ('rule', 'A for loop = "repeat this indented block"',
   '<code>for n in range(3):</code> &nbsp;must end with a <b>colon</b> <code>:</code>.<br>'
   'The lines <b>indented</b> (4 spaces) under it are the <b>body</b>. The body runs <b>once per round</b>.<br>'
   'The <b>loop variable</b> <code>n</code> gets a <b>new value every round</b>: 0, then 1, then 2.<br>'
   'The first line that is <b>not</b> indented is <b>after</b> the loop: it runs <b>once</b>, when the loop is finished.'),
  ('trap', '<b>Indentation decides what repeats.</b> Indented = inside the loop = runs every round. Not indented = after the loop = runs once. '
   'Forget to indent the body and Python stops with <b>IndentationError</b>. Forget the colon at the end of the <code>for</code> line and you get <b>SyntaxError</b>. (IndentationError is a special kind of SyntaxError: both stop Python before a single line runs.)'),
  ('h', 'range(): which numbers does it make?'),
  ('table', ['Code', 'Numbers it makes', 'How many rounds', 'Why'], [
     ['<code>range(4)</code>', '0 1 2 3', '4', 'starts at 0, stops BEFORE 4'],
     ['<code>range(2, 6)</code>', '2 3 4 5', '4 (6 - 2)', 'starts AT 2, stops BEFORE 6'],
     ['<code>range(1, 10, 3)</code>', '1 4 7', '3', 'step +3: the next one, 10, is not included'],
     ['<code>range(0, 11, 5)</code>', '0 5 10', '3', '10 is before 11, so it is in'],
     ['<code>range(5, 0, -1)</code>', '5 4 3 2 1', '5', 'a NEGATIVE step counts DOWN; 0 is the stop, never reached'],
     ['<code>range(10, 0, -4)</code>', '10 6 2', '3', 'count down by 4; -2 would be past the stop'],
     ['<code>range(3, 3)</code> or <code>range(0)</code>', '(nothing)', '0', 'start is already at the stop: the body never runs']]),
  ('rule', 'The stop is NEVER reached',
   '<code>range(start, stop, step)</code>: start is <b>included</b>, stop is <b>never included</b>.<br>'
   'Want 1 to 10? Write <code>range(1, 11)</code>. Want 1 to n? Write <code>range(1, n + 1)</code>.<br>'
   'With step 1, the number of rounds is <b>stop - start</b>: <code>range(2, 7)</code> runs 7 - 2 = 5 times.<br>'
   'To count <b>down</b>, the step must be <b>negative</b> and the start bigger than the stop: <code>range(10, 0, -1)</code>.'),
  ('try', 'for i in range(10, 0, -2):\n    print(i)\nprint("Ready or not, here I come!")', [],
   'Predict the numbers on paper first, then Run. Next, change the step to -3. Then try <code>range(10, 0, 2)</code>: why does it print no numbers at all?'),
  ('quick', 'Which numbers does <code>range(3, 12, 3)</code> make?', ['3, 6, 9', '3, 6, 9, 12', '0, 3, 6, 9', '3, 4, 5, ... 11'], 0,
   'Start at 3 and add 3: 3, 6, 9. The next one would be 12, but 12 is the stop and the stop is never included.'),
  ('h', 'Accumulators: adding up, counting, building text'),
  ('trace', 'total = 0\nfor x in range(1, 5):\n    total += x\nprint("Total:", total)', []),
  ('rule', 'The accumulator recipe',
   '1) <b>Before</b> the loop, create it: <code>total = 0</code> (sum), <code>count = 0</code> (counting), <code>word = ""</code> (text), <code>product = 1</code> (multiplying).<br>'
   '2) <b>Inside</b> the loop, update it: <code>total += x</code> means <code>total = total + x</code>. Also <code>count += 1</code>, <code>n -= 1</code>, <code>product *= x</code>.<br>'
   '3) <b>After</b> the loop (not indented), print the result once.'),
  ('trap', '<b>Two classic mistakes:</b><br>'
   '<code>total = 0</code> <b>inside</b> the loop resets the total to 0 every round, so you end up with only the last number.<br>'
   '<code>print(total)</code> <b>indented</b> prints the total after <b>every</b> round, not just the final answer.<br>'
   'And a product must start at <b>1</b>: 0 x anything = 0.'),
  ('try', 'count = 0\nbackwards = ""\nfor ch in "pizza":\n    print(ch, end=" ")\n    count += 1\n    backwards = ch + backwards\nprint()\nprint("letters:", count)\nprint("backwards:", backwards)', [],
   'A for loop can walk through a <b>string</b>: <code>ch</code> is one letter each round. <code>count</code> counts the rounds and <code>backwards</code> glues each letter to the FRONT. '
   'Change "pizza" to your name. Then change <code>ch + backwards</code> to <code>backwards + ch</code>: what happens?'),
  ('quick', '<code>total = 0</code>, then <code>for i in range(1, 4): total += i * 2</code>, then <code>print(total)</code>. What is printed?', ['12', '6', '20', '2'], 0,
   'i is 1, 2, 3, so we add 2, 4, 6: total goes 0, 2, 6, 12.'),
  ('h', 'while: repeat as long as a condition is True'),
  ('table', ['Comparison', 'Means', 'Example that is True'], [
     ['<code>&lt;</code>', 'smaller than', '<code>3 &lt; 5</code>'],
     ['<code>&gt;</code>', 'bigger than', '<code>5 &gt; 3</code>'],
     ['<code>&lt;=</code>', 'smaller than or equal', '<code>5 &lt;= 5</code>'],
     ['<code>&gt;=</code>', 'bigger than or equal', '<code>7 &gt;= 2</code>'],
     ['<code>==</code>', 'equal (two = signs!)', '<code>4 == 4</code>'],
     ['<code>!=</code>', 'not equal', '<code>4 != 9</code>']]),
  ('trace', 'n = 1\nwhile n < 20:\n    print(n)\n    n = n * 2\nprint("stopped at", n)', []),
  ('rule', 'A while loop needs 3 things',
   '1) a <b>start value</b> before the loop: <code>n = 1</code><br>'
   '2) a <b>condition</b> that is checked <b>before every round</b>: <code>while n &lt; 20:</code> (it keeps going while it is True, and stops the moment it is False)<br>'
   '3) a line <b>inside</b> the loop that <b>changes</b> the value: <code>n = n * 2</code><br>'
   'Use <b>for</b> when you know how many rounds you need. Use <b>while</b> when you do not (for example: "keep doubling until it is 20 or more").'),
  ('trap', '<b>Infinite loops:</b> if nothing inside the loop changes <code>n</code>, then <code>n &lt; 20</code> stays True forever and the program never ends (no error message, it just keeps going). '
   'Also watch <code>&lt;</code> vs <code>&lt;=</code>: <code>while n &lt; 5</code> stops before 5, <code>while n &lt;= 5</code> still runs when n is 5. '
   'And <code>while n = 5:</code> is a SyntaxError: comparing needs <code>==</code>.'),
  ('quick', '<code>n = 10</code>, then <code>while n &gt; 0: n -= 3</code>. What is n after the loop?', ['-2', '0', '1', '-3'], 0,
   'n goes 10, 7, 4, 1, -2. At 1 the test 1 &gt; 0 is still True, so 3 is taken away once more. Only at -2 is the test False.'),
  ('h', 'Keep going until the user types 0'),
  ('p', 'A favourite test question: "keep reading numbers until the user types 0, then print the total". You do not know how many numbers will come, so this is a job for <b>while</b>.'),
  ('trace', 'total = 0\nx = int(input())\nwhile x != 0:\n    total += x\n    x = int(input())\nprint("Total:", total)', ['5', '3', '0']),
  ('rule', 'Read twice: before the loop and at the end', 'Read the <b>first</b> value <b>before</b> the loop, so the condition has something to check. Read the <b>next</b> value as the <b>last line of the body</b>. Forget the second read and x never changes: an infinite loop.'),
  ('h', 'Loops with input(), one-line printing, nested loops and break'),
  ('try', 'n = int(input())\ntotal = 0\nfor i in range(n):\n    x = int(input())\n    total += x\n    print(total, end=" ")\nprint()\nprint("Final total:", total)', ['3', '10', '5', '20'],
   'The FIRST input (3) says how many numbers come next, then the loop reads one number per round. <code>end=" "</code> keeps the running totals on one line. '
   'Try 2, 7, 8. What does 0 do? Remember: <code>range()</code> needs a whole number, so use <code>int(input())</code>, never just <code>input()</code>.'),
  ('try', 'for row in range(1, 4):\n    for col in range(row):\n        print("*", end="")\n    print()\n\nfor i in range(1, 10):\n    print(i)\n    break\nprint("done")', [],
   'A <b>nested loop</b> is a loop inside a loop: for every round of <code>row</code>, the inner loop runs completely, and the empty <code>print()</code> ends the line. '
   'The second loop shows <b>break</b>: it leaves the loop at once, so only 1 is printed and the other 8 rounds never happen. Remember: break leaves the WHOLE loop, not just one round.'),
  ('table', ['Mistake', 'What happens'], [
     ['<code>for i in range(3)</code> (no colon)', 'SyntaxError'],
     ['Loop body not indented', 'IndentationError'],
     ['One body line indented more than the others', 'IndentationError'],
     ['<code>n = input()</code> then <code>range(n)</code>', 'TypeError (n is text) - use int(input())'],
     ['<code>range(2.5)</code> or a float from float(input())', 'TypeError - range needs a whole number'],
     ['<code>total += x</code> without <code>total = 0</code> before the loop', 'NameError'],
     ['<code>while n = 5:</code>', 'SyntaxError - use =='],
     ['<code>range(1, 5)</code> when you wanted 1 to 5', 'No error, but 5 is missing - use range(1, 6)'],
     ['<code>total = 0</code> inside the loop', 'No error, but the total is wrong (reset every round)'],
     ['A while loop that never changes its counter', 'No error - it never ends']]),
  ])
