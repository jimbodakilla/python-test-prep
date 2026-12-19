from dsl import *
U = 15
S = 'algo'

# =====================================================================
# OUT: predict the output (nested loops, patterns, accumulators, search, digits, swaps, sorting)
# =====================================================================
out(U, 'count = 0\nfor i in range(3):\n    for j in range(4):\n        count += 1\nprint(count)', ['7', '4', '3'],
    'The outer loop runs 3 times and EACH time the inner loop runs 4 times, so count += 1 happens 3 x 4 = 12 times (not 3 + 4 = 7).', skill=S, level=1)
out(U, 'for i in range(2):\n    for j in range(3):\n        print("*", end="")\n    print()', ['**\n**\n**', '******', '*\n*\n*\n*\n*\n*'],
    'The inner loop prints 3 stars on the same line (end=""), then the bare print() ends the row. The outer loop does that 2 times: 2 rows of ***.', skill=S, level=1)
out(U, 'for i in range(2):\n    for j in range(2):\n    print(i, j)', ['0 0\n0 1\n1 0\n1 1', '0 1\n1 1', 'Error: NameError'],
    'The line after for j in range(2): must be indented more than the for line. print(i, j) is at the same level, so Python stops with an IndentationError before running anything.', skill=S, level=1)
out(U, 'nums = [5, 3, 8, 1, 4]\nsmall = nums[0]\nfor n in nums:\n    if n < small:\n        small = n\nprint(small)', ['5', '4', '3'],
    'small starts as the first item, 5. It is replaced by 3 (3 < 5), stays for 8, is replaced by 1 (1 < 3), and stays for 4. The smallest is 1.', skill=S, level=1)
out(U, 'nums = [3, 9, 5]\ntemp = nums[0]\nnums[0] = nums[2]\nnums[2] = temp\nprint(nums)', ['[5, 9, 5]', '[3, 9, 3]', '[3, 9, 5]'],
    'temp saves the 3 first. Then position 0 gets the 5, and position 2 gets the saved 3. The two ends swapped: [5, 9, 3].', skill=S, level=1)
out(U, 'grid = [[1, 2, 3], [4, 5, 6]]\nprint(grid[1][0])', ['2', '1', 'Error: IndexError'],
    'grid[1] is the SECOND row, [4, 5, 6] (counting starts at 0). Then [0] picks the first item of that row: 4.', skill=S, level=1)
out(U, 'for i in range(1, 4):\n    for j in range(1, i + 1):\n        print(j, end="")\n    print()', ['1\n22\n333', '123\n12\n1', '0\n01\n012'],
    'The inner range depends on i. For i = 1, j is just 1. For i = 2, j is 1, 2. For i = 3, j is 1, 2, 3. Each row counts up from 1: 1, 12, 123.', skill=S, level=1)

out(U, 'nums = [-4, -2, -7]\nbig = 0\nfor n in nums:\n    if n > big:\n        big = n\nprint(big)', ['-2', '-4', '-7'],
    'big starts at 0, and every number in the list is negative, so n > big (for example -2 > 0) is never True. big stays 0. Start from nums[0] instead to get -2.', skill=S, level=2)
out(U, 'names = ["Ana", "Ben", "Cleo", "Ben"]\npos = -1\nfor i in range(len(names)):\n    if names[i] == "Ben":\n        pos = i\n        break\nprint(pos)', ['3', '2', '-1'],
    'The first Ben is at position 1 (Ana is 0). pos becomes 1 and break stops the loop right away, so the second Ben at position 3 is never reached.', skill=S, level=2)
out(U, 'n = 472\ntotal = 0\nwhile n > 0:\n    total += n % 10\n    n = n // 10\nprint(total)', ['2', '472', '4'],
    'n % 10 is the last digit and n // 10 removes it. The loop adds 2 (n becomes 47), then 7 (n becomes 4), then 4 (n becomes 0): 2 + 7 + 4 = 13.', skill=S, level=2)
out(U, 'n = 40\nsteps = 0\nwhile n > 1:\n    n = n // 2\n    steps += 1\nprint(n, steps)', ['1 4', '0 6', '2 5'],
    'n is halved each round: 40, 20, 10, 5, 2, 1 (5 // 2 is 2). That is 5 halvings. When n is 1 the test 1 > 1 is False, so it prints 1 5.', skill=S, level=2)
out(U, 'nums = [3, 9, 5]\nnums[0] = nums[2]\nnums[2] = nums[0]\nprint(nums)', ['[5, 9, 3]', '[3, 9, 3]', '[3, 9, 5]'],
    'No temp! Line 2 puts 5 into position 0, so the 3 is lost. Line 3 copies position 0 (now 5) into position 2. Both ends are 5: [5, 9, 5].', skill=S, level=2)
out(U, 'n = 12\nfor d in range(1, n + 1):\n    if n % d == 0:\n        print(d, end=" ")', ['1 2 3 4 6', '2 3 4 6', '12 6 4 3 2 1'],
    'd goes from 1 to 12 (range stops before 13). d divides 12 when 12 % d == 0: that is 1, 2, 3, 4, 6 and 12 itself, all on one line.', skill=S, level=2)
out(U, 'grid = [[1, 2], [3, 4], [5, 6]]\ntotal = 0\nfor row in grid:\n    for x in row:\n        total += x\nprint(total)', ['6', '9', '12'],
    'The outer loop takes each row, the inner loop takes each number in that row. All six numbers are added: 1 + 2 + 3 + 4 + 5 + 6 = 21.', skill=S, level=2)

out(U, 'for i in range(1, 4):\n    total = 0\n    for j in range(1, i + 1):\n        total += j\n    print(total)', ['1\n4\n10', '6', '1\n2\n3'],
    'total = 0 is INSIDE the outer loop, so each row starts again from 0. Row 1 adds 1, row 2 adds 1 + 2 = 3, row 3 adds 1 + 2 + 3 = 6.', skill=S, level=3)
out(U, 'for i in range(3):\n    for j in range(3):\n        if j == 1:\n            break\n        print(i, j)', ['0 0', '0 0\n0 1\n1 0\n1 1\n2 0\n2 1', '0 0\n0 2\n1 0\n1 2\n2 0\n2 2'],
    'break leaves ONLY the inner loop. For every i, j = 0 prints, then j = 1 breaks the inner loop, and the outer loop goes on to the next i: 0 0, 1 0, 2 0.', skill=S, level=3)
out(U, 'n = 123\nrev = 0\nwhile n > 0:\n    rev = rev * 10 + n % 10\n    n = n // 10\nprint(rev)', ['123', '6', '3'],
    'Each round moves rev one place left (* 10) and adds the last digit of n. rev goes 3, then 30 + 2 = 32, then 320 + 1 = 321, while n goes 12, 1, 0.', skill=S, level=3)
out(U, 'n = 6\nsteps = 0\nwhile n != 1:\n    if n % 2 == 0:\n        n = n // 2\n    else:\n        n = 3 * n + 1\n    steps += 1\nprint(steps)', ['7', '9', '3'],
    'Even: halve it. Odd: 3n + 1. n goes 6, 3, 10, 5, 16, 8, 4, 2, 1. Count the arrows: 8 steps. The start (6) is not a step.', skill=S, level=3)
out(U, 'nums = [4, 2, 5, 1]\nfor i in range(len(nums) - 1):\n    if nums[i] > nums[i + 1]:\n        temp = nums[i]\n        nums[i] = nums[i + 1]\n        nums[i + 1] = temp\nprint(nums)', ['[1, 2, 4, 5]', '[2, 4, 5, 1]', '[2, 1, 4, 5]'],
    'ONE pass compares neighbours: 4 > 2 so swap ([2, 4, 5, 1]); 4 > 5 is False; 5 > 1 so swap ([2, 4, 1, 5]). The biggest (5) reached the end, but one pass does not sort everything.', skill=S, level=3)
out(U, 'n = 9\nprime = True\nfor d in range(2, n):\n    if n % d == 0:\n        prime = False\n        break\nprint(prime, d)', ['False 8', 'True 8', 'False 9'],
    'd = 2: 9 % 2 is 1, keep going. d = 3: 9 % 3 is 0, so prime becomes False and break stops the loop. d is still 3 after the loop: False 3.', skill=S, level=3)
out(U, 'i = 0\nj = 0\nwhile i < 3:\n    while j < 2:\n        print(i, j)\n        j += 1\n    i += 1', ['0 0\n0 1\n1 0\n1 1\n2 0\n2 1', '0 0\n1 0\n2 0', '0 0\n0 1\n0 2'],
    'j = 0 is set only ONCE, before both loops. After i = 0, j is 2 and is never reset, so for i = 1 and i = 2 the test j < 2 is False at once. Only 0 0 and 0 1 print.', skill=S, level=3)
out(U, 'word = "rotor"\nleft = 0\nright = len(word) - 1\nsame = True\nwhile left < right:\n    if word[left] != word[right]:\n        same = False\n    left += 1\n    right -= 1\nprint(same, left)', ['True 5', 'True 3', 'False 2'],
    'right starts at 4. Compare 0 and 4 (r, r), then 1 and 3 (o, o). Now left and right are both 2, so 2 < 2 is False and the loop stops: True 2. The middle letter never needs checking.', skill=S, level=3)

# =====================================================================
# TYPED: type the exact output
# =====================================================================
typed(U, 'for r in range(2):\n    for c in range(4):\n        print(c, end="")\n    print()',
      'For each of the 2 rows, the inner loop prints c = 0, 1, 2, 3 side by side, then print() ends the row. c starts from 0 again in every row.', skill=S, level=1)
typed(U, 'for i in range(3, 0, -1):\n    for j in range(i):\n        print("*", end="")\n    print()',
      'i counts down 3, 2, 1, and the inner loop prints i stars each time. So the rows have 3, then 2, then 1 star: an upside-down triangle.', skill=S, level=1)
typed(U, 'names = ["Ana", "Ben", "Cleo", "Ben"]\npos = -1\nfor i in range(len(names)):\n    if names[i] == "Ben":\n        pos = i\nprint(pos)',
      'There is no break, so the loop checks every name. pos is set to 1 at the first Ben, then overwritten with 3 at the second Ben. Without break you get the LAST match.', skill=S, level=2)
typed(U, 'n = 5070\ncount = 0\nwhile n > 0:\n    n = n // 10\n    count += 1\nprint(count)',
      'Each // 10 chops off one digit: 5070, 507, 50, 5, 0. That is 4 chops, so count is 4. The zeros inside the number still count as digits.', skill=S, level=2)
typed(U, 'nums = [1, 2, 3]\nback = []\nfor x in nums:\n    back.insert(0, x)\nprint(back)',
      'insert(0, x) puts each new item at the FRONT. back grows [1], then [2, 1], then [3, 2, 1]. The list comes out reversed.', skill=S, level=2)
typed(U, 'for i in range(4, 9):\n    if i % 2 == 0 and i % 3 == 0:\n        print("PingPong")\n    elif i % 2 == 0:\n        print("Ping")\n    else:\n        print(i)',
      'i goes 4 to 8. 4 and 8 are even (Ping). 6 is even AND a multiple of 3, and that test comes first, so it prints PingPong. 5 and 7 print as numbers.', skill=S, level=2)
typed(U, 'grid = [[1, 2, 3], [4, 5, 6]]\nfor row in grid:\n    total = 0\n    for x in row:\n        total += x\n    print(total)',
      'total restarts at 0 for each row because it is inside the outer loop. Row [1, 2, 3] adds to 6, row [4, 5, 6] adds to 15.', skill=S, level=2)
typed(U, 'for i in range(1, 4):\n    for j in range(1, 4):\n        if j <= i:\n            print(i * j, end=" ")\n    print()',
      'The inner loop always runs 3 times, but it prints only when j <= i. Row 1 prints 1. Row 2 prints 2 4. Row 3 prints 3 6 9: a times-table triangle.', skill=S, level=3)
typed(U, 'nums = [1, 2, 3, 4, 5]\nleft = 0\nright = len(nums) - 1\nwhile left < right:\n    temp = nums[left]\n    nums[left] = nums[right]\n    nums[right] = temp\n    left += 1\n    right -= 1\nprint(nums)',
      'Two pointers swap the ends and walk inwards: swap 0 and 4, then 1 and 3. Then both are at 2 and the loop stops; the middle 3 stays. Result: [5, 4, 3, 2, 1].', skill=S, level=3)
typed(U, 'scores = [7, 12, 3, 12, 9]\nbest = scores[0]\nwhere = 0\nfor i in range(len(scores)):\n    if scores[i] > best:\n        best = scores[i]\n        where = i\nprint(best, where)',
      'best becomes 12 at position 1. The second 12 at position 3 is NOT bigger (12 > 12 is False), so where stays 1. A strict > keeps the first winner.', skill=S, level=3)

# =====================================================================
# TY: what type?
# =====================================================================
CH = ['bool', 'int', 'str', 'list']
ty(U, 'grid[0]', 'grid is a list of lists, so one index gives a whole row: [1, 2] is itself a list.', setup='grid = [[1, 2], [3, 4]]', skill=S, level=1, choices=CH)
ty(U, 'grid[1][0]', 'Two indexes: grid[1] is the row [3, 4], then [0] picks the number 3 inside it, an int.', setup='grid = [[1, 2], [3, 4]]', skill=S, level=1, choices=CH)
ty(U, 'found', 'found is a flag. It starts as False and becomes True when 7 is seen. Either way it holds True or False, so it is a bool.',
   setup='found = False\nfor x in [3, 7, 5]:\n    if x == 7:\n        found = True', skill=S, level=1, choices=CH)
ty(U, 'rev', 'rev starts as the empty string "" and each round glues a letter to its front, so it ends as the text "cba", a str.',
   setup='rev = ""\nfor ch in "abc":\n    rev = ch + rev', skill=S, level=2, choices=CH)

# =====================================================================
# LINE: which line crashes?
# =====================================================================
line(U, 'nums = []\nprint(len(nums))\nbest = nums[0]\nprint(best)',
     'An empty list has no item at position 0. Line 2 works and prints 0, but nums[0] on line 3 crashes with an IndexError. Find-the-biggest needs at least one item.', skill=S, level=1)
line(U, 'grid = [[1, 2], [3, 4]]\nprint(grid[1][1])\nprint(grid[0][2])\nprint(grid[2][0])',
     'Each row has 2 items, at positions 0 and 1. grid[1][1] is 4 (fine), but grid[0][2] asks for a third item in row 0, so line 3 crashes with IndexError.', skill=S, level=2)
line(U, 'n = 345\ntotal = 0\nfor d in str(n):\n    total = total + d\nprint(total)',
     'str(n) is the text "345", so d is the text "3", not the number 3. total + d is int + str, so line 4 crashes with a TypeError. Use int(d).', skill=S, level=2)
line(U, 'n = 8\nhalf = n / 2\nfor i in range(half):\n    print(i)',
     'n / 2 always gives a float: 4.0. range() needs a whole number (int), so line 3 crashes with a TypeError. n // 2 gives the int 4.', skill=S, level=2)
line(U, 'nums = [2, 4, 7]\nfor i in range(len(nums)):\n    diff = nums[i + 1] - nums[i]\n    print(diff)',
     'i goes 0, 1, 2. The first two rounds print 2 and 3. When i is 2, nums[i + 1] is nums[3], but the last position is 2, so line 3 crashes with an IndexError. Use range(len(nums) - 1).', skill=S, level=3)
line(U, 'nums = [5, 1, 4]\nlast = len(nums)\ntemp = nums[0]\nnums[0] = nums[last]\nnums[last] = temp',
     'len(nums) is 3, but the positions are 0, 1, 2. nums[3] does not exist, so line 4 crashes with an IndexError. The last position is len(nums) - 1.', skill=S, level=3)

# =====================================================================
# FILL: pick the missing piece
# =====================================================================
fill(U, 'word = "star"\nrev = ""\nfor ch in word:\n    rev = ___\nprint(rev)', ['ch + rev', 'rev + ch', 'ch'], 'rats',
     'ch + rev puts each new letter in FRONT of what we have: s, ts, ats, rats. rev + ch would add it at the back and rebuild star unchanged.', skill=S, level=1)
fill(U, 'nums = [4, 9, 2, 9]\npos = -1\nfor i in range(len(nums)):\n    if nums[i] == 9:\n        pos = i\n        ___\nprint(pos)', ['break', 'continue', 'pass'], '1',
     'We want the FIRST 9, at position 1. break stops the loop as soon as it is found. With continue or pass the loop goes on and pos becomes 3, the last 9.', skill=S, level=1)
fill(U, 'for i in range(1, 4):\n    for j in range(___):\n        print("*", end="")\n    print()', ['i', 'i + 1', '3'], '*\n**\n***',
     'Row i must have i stars, so the inner loop runs range(i) times: 1, 2, 3. range(i + 1) gives 2, 3, 4 stars and range(3) makes every row 3 stars.', skill=S, level=2)
fill(U, 'nums = [-3, -8, -1, -5]\nbig = ___\nfor n in nums:\n    if n > big:\n        big = n\nprint(big)', ['nums[0]', '0', 'len(nums)'], '-1',
     'Start from a real item, nums[0] = -3. Then -1 replaces it and -1 is the answer. Starting from 0 or from len(nums) = 4 is bigger than every item, so it would never be replaced.', skill=S, level=2)
fill(U, 'word = "abca"\nleft = 0\nright = len(word) - 1\nsame = True\nwhile left ___ right:\n    if word[left] != word[right]:\n        same = False\n    left += 1\n    right -= 1\nprint(same)', ['<', '>', '=='], 'False',
     'With < the loop compares a/a (equal) then b/c (different), so same becomes False. With > or == the test is False at the start (0 vs 3), the loop never runs, and same wrongly stays True.', skill=S, level=3)

# =====================================================================
# FIX: find the bug (hidden tests)
# =====================================================================
fix(U, 'It should print the <b>sum of the digits</b> of a whole number (472 gives 13). But it prints the wrong number. Fix it.',
    'n = int(input())\nwhile n > 0:\n    total = 0\n    total += n % 10\n    n = n // 10\nprint(total)',
    'n = int(input())\ntotal = 0\nwhile n > 0:\n    total += n % 10\n    n = n // 10\nprint(total)',
    [['472'], ['9'], ['1005'], ['0'], ['999']],
    'total = 0 was inside the loop, so it was reset every round and only the last digit added (the 4 of 472) survived. Move it above the loop. That also fixes 0, where the loop never runs and total would not exist.',
    skill=S, level=2)
fix(U, 'It reads how many temperatures <b>N</b> there are, then N whole numbers, and should print the <b>lowest</b>. For 3, 5, 2, 8 it prints 0! Fix it.',
    'n = int(input())\nlow = 0\nfor i in range(n):\n    t = int(input())\n    if t < low:\n        low = t\nprint(low)',
    'n = int(input())\nlow = int(input())\nfor i in range(n - 1):\n    t = int(input())\n    if t < low:\n        low = t\nprint(low)',
    [['3', '5', '2', '8'], ['1', '7'], ['4', '-3', '6', '-9', '0'], ['2', '4', '4']],
    'low started at 0, which is lower than 5, 2 and 8, so nothing ever replaced it. Start low from the FIRST temperature, then compare the other N - 1.',
    skill=S, level=2,
    alts=['n = int(input())\nlow = 1000000\nfor i in range(n):\n    t = int(input())\n    if t < low:\n        low = t\nprint(low)',
          'n = int(input())\nfor i in range(n):\n    t = int(input())\n    if i == 0 or t < low:\n        low = t\nprint(low)'])
fix(U, 'It should print a triangle of <b>#</b> with N rows: row 1 has 1 #, the last row has N. For N = 3 it prints an empty first line and only goes up to ##. Fix it.',
    'n = int(input())\nfor i in range(n):\n    for j in range(i):\n        print("#", end="")\n    print()',
    'n = int(input())\nfor i in range(1, n + 1):\n    for j in range(i):\n        print("#", end="")\n    print()',
    [['3'], ['1'], ['5']],
    'range(n) gives i = 0, 1, 2, so the first row has 0 # and the last has only 2. range(1, n + 1) gives i = 1, 2, 3: one # more in every row.',
    skill=S, level=2,
    alts=['n = int(input())\nfor i in range(n):\n    for j in range(i + 1):\n        print("#", end="")\n    print()',
          'n = int(input())\nfor i in range(n):\n    for j in range(0, i + 1):\n        print("#", end="")\n    print()'])
fix(U, 'It reads N, then N whole numbers, and should print <b>Sorted</b> if the numbers never go down (equal neighbours are fine) and <b>Not sorted</b> otherwise. It says Not sorted for 1, 2, 2, 3! Fix it.',
    'n = int(input())\nnums = []\nfor i in range(n):\n    nums.append(int(input()))\nok = True\nfor i in range(n - 1):\n    if nums[i] >= nums[i + 1]:\n        ok = False\nif ok:\n    print("Sorted")\nelse:\n    print("Not sorted")',
    'n = int(input())\nnums = []\nfor i in range(n):\n    nums.append(int(input()))\nok = True\nfor i in range(n - 1):\n    if nums[i] > nums[i + 1]:\n        ok = False\nif ok:\n    print("Sorted")\nelse:\n    print("Not sorted")',
    [['4', '1', '2', '2', '3'], ['3', '1', '5', '4'], ['3', '7', '7', '7'], ['1', '9'], ['3', '3', '2', '1']],
    'Going down means nums[i] > nums[i + 1]. With >= the equal neighbours 2, 2 counted as going down. One character fixes it: use > instead of >=.',
    skill=S, level=2)
fix(U, 'It reads the width W and the height H and should print a <b>rectangle</b> of stars, H rows of W stars. For W = 3, H = 2 it prints only ONE row of ***. Fix it.',
    'w = int(input())\nh = int(input())\nrow = 0\ncol = 0\nwhile row < h:\n    while col < w:\n        print("*", end="")\n        col += 1\n    print()\n    row += 1',
    'w = int(input())\nh = int(input())\nrow = 0\nwhile row < h:\n    col = 0\n    while col < w:\n        print("*", end="")\n        col += 1\n    print()\n    row += 1',
    [['3', '2'], ['1', '1'], ['4', '3'], ['5', '1']],
    'col = 0 was set only once, before both loops. After the first row col is already 3, so col < 3 is False in every later row and those rows are empty. Reset col = 0 at the start of EACH row, inside the outer loop.',
    skill=S, level=3,
    alts=['w = int(input())\nh = int(input())\nfor row in range(h):\n    for col in range(w):\n        print("*", end="")\n    print()',
          'w = int(input())\nh = int(input())\nrow = 0\ncol = 0\nwhile row < h:\n    while col < w:\n        print("*", end="")\n        col += 1\n    print()\n    col = 0\n    row += 1'])
fix(U, 'It should print <b>Found</b> if the typed name is in the list, otherwise <b>Not found</b>. It only works for "sam", the last name! Fix it.',
    'names = ["mia", "leo", "ava", "sam"]\ntarget = input()\nfound = False\nfor name in names:\n    if name == target:\n        found = True\n    else:\n        found = False\nif found:\n    print("Found")\nelse:\n    print("Not found")',
    'names = ["mia", "leo", "ava", "sam"]\ntarget = input()\nfound = False\nfor name in names:\n    if name == target:\n        found = True\nif found:\n    print("Found")\nelse:\n    print("Not found")',
    [['leo'], ['sam'], ['zoe'], ['mia']],
    'The else switched the flag back to False for every name that did not match, so only the LAST name decided the answer. A flag should only ever switch one way: remove the else (or add break after found = True).',
    skill=S, level=3,
    alts=['names = ["mia", "leo", "ava", "sam"]\ntarget = input()\nfound = False\nfor name in names:\n    if name == target:\n        found = True\n        break\n    else:\n        found = False\nif found:\n    print("Found")\nelse:\n    print("Not found")'])
fix(U, 'It reads 4 whole numbers into a list and should do <b>ONE pass of bubble sort</b> (swap neighbours that are in the wrong order, from left to right), then print the list. '
       'It crashes, and the swap loses a number. Fix BOTH bugs. (4, 2, 5, 1 should print [2, 4, 1, 5].)',
    'nums = []\nfor i in range(4):\n    nums.append(int(input()))\nfor i in range(len(nums)):\n    if nums[i] > nums[i + 1]:\n        nums[i] = nums[i + 1]\n        nums[i + 1] = nums[i]\nprint(nums)',
    'nums = []\nfor i in range(4):\n    nums.append(int(input()))\nfor i in range(len(nums) - 1):\n    if nums[i] > nums[i + 1]:\n        temp = nums[i]\n        nums[i] = nums[i + 1]\n        nums[i + 1] = temp\nprint(nums)',
    [['4', '2', '5', '1'], ['1', '2', '3', '4'], ['9', '7', '5', '3'], ['3', '3', '1', '2']],
    'Bug 1: range(len(nums)) reaches i = 3, and nums[4] does not exist (IndexError); stop at len(nums) - 1. Bug 2: without temp, the first assignment overwrites nums[i], so both places end with the same number.',
    skill=S, level=3,
    alts=['nums = []\nfor i in range(4):\n    nums.append(int(input()))\nfor i in range(3):\n    if nums[i] > nums[i + 1]:\n        temp = nums[i + 1]\n        nums[i + 1] = nums[i]\n        nums[i] = temp\nprint(nums)',
          'nums = []\nfor i in range(4):\n    nums.append(int(input()))\nfor i in range(len(nums) - 1):\n    if nums[i] > nums[i + 1]:\n        big = nums[i]\n        small = nums[i + 1]\n        nums[i] = small\n        nums[i + 1] = big\nprint(nums)'])

# =====================================================================
# WRITE: whole algorithms (hidden tests with edge cases)
# =====================================================================
LOOP = [r'\bfor\b|\bwhile\b', 'Use a loop (for or while): that is the skill this task trains.']

write(U, 'Read a width <b>W</b> and a height <b>H</b> (whole numbers). Print a rectangle of <b>#</b> that is H rows tall and W characters wide. '
         'W = 4, H = 2 prints <b>####</b> twice. If H is 0, nothing is printed.',
      'w = int(input())\nh = int(input())\nfor r in range(h):\n    for c in range(w):\n        print("#", end="")\n    print()',
      [['4', '2'], ['1', '1'], ['3', '3'], ['5', '0'], ['2', '4']],
      ['Two loops: the outer one makes the rows, the inner one prints the # of ONE row.', 'Inside a row use print("#", end=""); after the inner loop, a bare print() ends the row.'],
      'The outer loop runs H times (one per row). Inside, the inner loop prints W # on the same line, and print() moves to the next line. With H = 0 the outer loop never runs.',
      skill=S, level=2, must=[LOOP],
      alts=['w = int(input())\nh = int(input())\nfor r in range(h):\n    print("#" * w)',
            'w = int(input())\nh = int(input())\nr = 0\nwhile r < h:\n    line = ""\n    for c in range(w):\n        line = line + "#"\n    print(line)\n    r += 1'])

write(U, 'Read a whole number (0 or more). Print the <b>sum of its digits</b>. 472 prints 13 (4 + 7 + 2). 0 prints 0.',
      'n = int(input())\ntotal = 0\nwhile n > 0:\n    total += n % 10\n    n = n // 10\nprint(total)',
      [['472'], ['0'], ['9'], ['1005'], ['99999']],
      ['n % 10 is the last digit. n // 10 removes the last digit.', 'Accumulator: total = 0 BEFORE the loop, then while n > 0: add the last digit and chop it off.'],
      'n % 10 gives the last digit (472 % 10 = 2) and n // 10 chops it off (472 // 10 = 47). Repeat until n is 0, adding each digit: 2 + 7 + 4 = 13. For 0 the loop never runs, so 0 is printed.',
      skill=S, level=2, must=[LOOP],
      alts=['s = input()\ntotal = 0\nfor ch in s:\n    total += int(ch)\nprint(total)',
            'n = int(input())\ntotal = 0\nfor ch in str(n):\n    total = total + int(ch)\nprint(total)'])

write(U, 'Read a whole number <b>N</b> (1 or more). On the first line print all its <b>divisors</b> (the numbers that divide it with no remainder) from small to big, separated by spaces. '
         'On the second line print <b>Count: </b>and how many there are. N = 12 prints <b>1 2 3 4 6 12</b> and <b>Count: 6</b>.',
      'n = int(input())\ncount = 0\nfor d in range(1, n + 1):\n    if n % d == 0:\n        print(d, end=" ")\n        count += 1\nprint()\nprint("Count:", count)',
      [['12'], ['1'], ['7'], ['16'], ['30']],
      ['Try every d from 1 to N: range(1, n + 1).', 'd is a divisor when n % d == 0. Print it with end=" " and count it.'],
      'Every d from 1 up to and including N is tested with n % d == 0. For 12 that keeps 1, 2, 3, 4, 6, 12. The bare print() ends the first line before Count is printed. A prime like 7 has exactly 2 divisors.',
      skill=S, level=2, must=[LOOP],
      alts=['n = int(input())\nline = ""\ncount = 0\nfor d in range(1, n + 1):\n    if n % d == 0:\n        line = line + str(d) + " "\n        count += 1\nprint(line)\nprint("Count:", count)',
            'n = int(input())\ndivs = []\nfor d in range(1, n + 1):\n    if n % d == 0:\n        divs.append(str(d))\nprint(" ".join(divs))\nprint("Count:", len(divs))',
            'n = int(input())\ncount = 0\nd = 1\nwhile d <= n:\n    if n % d == 0:\n        print(d, end=" ")\n        count += 1\n    d += 1\nprint()\nprint("Count:", count)'])

write(U, 'Read a word, then a single letter. Print the <b>position</b> (counting from 0) where that letter appears <b>first</b> in the word, or <b>-1</b> if it is not there. '
         'Search with a loop yourself: do not use <code>find</code> or <code>index</code>. For <b>banana</b> and <b>n</b> it prints 2.',
      'word = input()\nletter = input()\npos = -1\nfor i in range(len(word)):\n    if word[i] == letter:\n        pos = i\n        break\nprint(pos)',
      [['banana', 'n'], ['banana', 'b'], ['banana', 'z'], ['a', 'a'], ['level', 'l']],
      ['Start with pos = -1 (meaning not found yet).', 'Loop over the positions with range(len(word)). When word[i] == letter, save i and break.'],
      'pos starts at -1 for "not found". The loop checks the positions 0, 1, 2, ... and break stops at the FIRST match, so banana and n gives 2, not 4. If nothing matches pos stays -1.',
      skill=S, level=2,
      must=[LOOP, [r'^(?![\s\S]*\.(find|index)\s*\()', 'Do the search yourself: do not use .find() or .index().']],
      alts=['word = input()\nletter = input()\npos = -1\ni = 0\nwhile i < len(word):\n    if word[i] == letter:\n        pos = i\n        break\n    i += 1\nprint(pos)',
            'word = input()\nletter = input()\npos = -1\ni = 0\nwhile i < len(word) and pos == -1:\n    if word[i] == letter:\n        pos = i\n    i += 1\nprint(pos)',
            'word = input()\nletter = input()\npos = -1\nfor i in range(len(word) - 1, -1, -1):\n    if word[i] == letter:\n        pos = i\nprint(pos)'])

write(U, 'Read a whole number <b>N</b> (1 to 9). Print an N by N <b>times table</b>: row r holds r x 1, r x 2, ... r x N, separated by spaces. N = 3 prints <b>1 2 3</b>, <b>2 4 6</b>, <b>3 6 9</b> on three lines.',
      'n = int(input())\nfor r in range(1, n + 1):\n    for c in range(1, n + 1):\n        print(r * c, end=" ")\n    print()',
      [['3'], ['1'], ['4'], ['5']],
      ['Outer loop: the row number r from 1 to N. Inner loop: the column c from 1 to N.', 'Print r * c with end=" ", and a bare print() after the inner loop.'],
      'Both loops use range(1, n + 1) so they include N. For every row r the inner loop prints r * c for c = 1 to N on one line, then print() starts the next row. N = 3 gives 3 x 3 = 9 numbers.',
      skill=S, level=3, must=[[r'\b(for|while)\b[\s\S]*\b(for|while)\b', 'Use a loop inside a loop (a nested loop): one for the rows, one for the columns.']],
      starter='n = int(input())\n',
      alts=['n = int(input())\nfor r in range(1, n + 1):\n    line = ""\n    for c in range(1, n + 1):\n        line = line + str(r * c) + " "\n    print(line)',
            'n = int(input())\nr = 1\nwhile r <= n:\n    c = 1\n    while c <= n:\n        print(r * c, end=" ")\n        c += 1\n    print()\n    r += 1',
            'n = int(input())\nfor r in range(1, n + 1):\n    row = []\n    for c in range(1, n + 1):\n        row.append(str(r * c))\n    print(" ".join(row))'])

write(U, 'Read a whole number (0 or more) and print it <b>reversed</b> as a number. 123 prints 321, and 1200 prints 21 (a number cannot start with zeros). '
         'Use <code>//</code> and <code>%</code>, not strings.',
      'n = int(input())\nrev = 0\nwhile n > 0:\n    rev = rev * 10 + n % 10\n    n = n // 10\nprint(rev)',
      [['123'], ['1200'], ['7'], ['0'], ['90210']],
      ['rev starts at 0. Each round: rev = rev * 10 + (the last digit of n).', 'Then chop the last digit off n with n = n // 10. Stop when n is 0.'],
      'rev * 10 shifts the digits we have one place left and + n % 10 adds the next one: for 123, rev goes 3, 32, 321. For 1200 the first two rounds add 0 to 0, which is why the zeros disappear and you get 21.',
      skill=S, level=3, starter='n = int(input())\nrev = 0\n',
      must=[[r'%', 'Use % 10 to get the last digit.'], [r'//', 'Use // 10 to remove the last digit.'], [r'^(?![\s\S]*\[\s*:\s*:\s*-1\s*\])', 'Do it with math: no [::-1] in this task.']],
      alts=['n = int(input())\nrev = 0\nwhile n != 0:\n    last = n % 10\n    rev = rev * 10 + last\n    n = n // 10\nprint(rev)',
            'n = int(input())\nrev = 0\nfor i in range(len(str(n))):\n    rev = rev * 10 + n % 10\n    n = n // 10\nprint(rev)'])

write(U, 'Read <b>N</b> (1 or more), then N whole numbers (they can be negative). Print the <b>biggest</b> number, and on the next line its <b>position</b> counting from <b>1</b>. '
         'If the biggest appears more than once, give the FIRST position. Find it yourself: no <code>max()</code>, no sorting. '
         'For 4 numbers 3, 8, -1, 8 it prints <b>8</b> and <b>2</b>.',
      'n = int(input())\nbest = int(input())\nwhere = 1\nfor i in range(2, n + 1):\n    x = int(input())\n    if x > best:\n        best = x\n        where = i\nprint(best)\nprint(where)',
      [['4', '3', '8', '-1', '8'], ['1', '5'], ['3', '-7', '-2', '-9'], ['3', '6', '6', '6'], ['5', '1', '2', '3', '4', '5']],
      ['Start best from the FIRST number (not 0, because all the numbers could be negative), and where = 1.', 'Use > (not >=) so a tie does not move the position.'],
      'best starts as the first number, so -7, -2, -9 correctly gives -2 (starting at 0 would wrongly print 0). Only a strictly bigger number (>) moves where, so for 6, 6, 6 the answer stays at position 1.',
      skill=S, level=3,
      must=[LOOP, [r'^(?![\s\S]*\bmax\s*\()', 'Find it yourself: do not use max().'], [r'^(?![\s\S]*\bsort)', 'Find it yourself: do not sort the numbers.']],
      alts=['n = int(input())\nnums = []\nfor i in range(n):\n    nums.append(int(input()))\nbest = nums[0]\nwhere = 0\nfor i in range(len(nums)):\n    if nums[i] > best:\n        best = nums[i]\n        where = i\nprint(best)\nprint(where + 1)',
            'n = int(input())\nfor i in range(1, n + 1):\n    x = int(input())\n    if i == 1 or x > best:\n        best = x\n        where = i\nprint(best)\nprint(where)'])

write(U, 'The <b>Collatz game</b>: read a whole number N (1 or more). While N is not 1: if N is even, halve it (<code>// 2</code>); if it is odd, make it <b>3 x N + 1</b>. '
         'Print how many <b>steps</b> it takes to reach 1. N = 6 goes 6, 3, 10, 5, 16, 8, 4, 2, 1, so it prints 8. N = 1 prints 0.',
      'n = int(input())\nsteps = 0\nwhile n != 1:\n    if n % 2 == 0:\n        n = n // 2\n    else:\n        n = 3 * n + 1\n    steps += 1\nprint(steps)',
      [['6'], ['1'], ['16'], ['7'], ['3']],
      ['You do not know how many rounds, so use while n != 1.', 'Inside: if n % 2 == 0 halve it, else 3 * n + 1. Then steps += 1.'],
      'A while loop fits because the number of steps is unknown in advance; the condition n != 1 changes as n changes. Count once per change: for 6 that is 8 changes. For 1 the loop never runs, so 0.',
      skill=S, level=3, must=[[r'\bwhile\b', 'Use a while loop: you do not know in advance how many steps there will be.']],
      starter='n = int(input())\nsteps = 0\n',
      alts=['n = int(input())\nsteps = 0\nwhile n > 1:\n    if n % 2 == 1:\n        n = 3 * n + 1\n    else:\n        n = n // 2\n    steps = steps + 1\nprint(steps)'])

# =====================================================================
# KNOW: concept questions
# =====================================================================
know(U, 'An outer loop runs 4 times. Inside it, an inner loop runs 5 times. How many times does the inner loop body run in total?',
     ['20 times', '9 times', '5 times', '4 times'],
     'For EACH of the 4 outer rounds the inner loop runs all its 5 rounds again, so it is 4 x 5 = 20, not 4 + 5 = 9.', skill=S, level=1)
know(U, 'To find the biggest number in a list by hand, why is <code>big = nums[0]</code> a better start than <code>big = 0</code>?',
     ['If every number is negative, 0 would wrongly win', 'Because nums[0] is always the biggest number', 'Because 0 is not allowed as a variable value', 'It makes the loop run faster on long lists'],
     'In [-4, -2, -7] no number is bigger than 0, so big = 0 would never change and print 0. Starting from a real item, -4, lets -2 win.', skill=S, level=2)
know(U, 'In a nested loop, <code>break</code> is inside the <b>inner</b> loop. What does it stop?',
     ['Only the inner loop; the outer one goes on', 'Both loops, and the program goes on after them', 'The whole program stops right there', 'Only the current round of the outer loop'],
     'break always leaves just the loop it is directly inside. The outer loop starts its next round, and the inner loop runs again from the beginning.', skill=S, level=2)
know(U, 'You do ONE pass of bubble sort (compare each pair of neighbours from left to right, swap if the left one is bigger). What is guaranteed afterwards?',
     ['The biggest number is now at the end', 'The whole list is sorted', 'The smallest number is now at the start', 'Nothing changes unless the list was sorted'],
     'The biggest number wins every comparison it is in, so it keeps getting swapped right until it reaches the end. [4, 2, 5, 1] becomes [2, 4, 1, 5]: 5 is last, but 1 is not first.', skill=S, level=3)
know(U, 'A two-pointer palindrome check compares letters from both ends and moves inwards while <code>left &lt; right</code>. How many comparisons for the 7-letter word <b>racecar</b>?',
     ['3', '7', '4', '6'],
     'The pairs are positions (0, 6), (1, 5), (2, 4). Then left and right are both 3, the middle e, and 3 < 3 is False. A letter never needs comparing with itself.', skill=S, level=3)
