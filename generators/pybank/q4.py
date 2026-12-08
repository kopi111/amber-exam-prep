# ---------------- UNIT 4 ----------------
U = "u4"
q(U, "A fundraiser in Mandeville adds up the numbers one to five for a raffle prize draw.",
  "What does this program print?\n\ntotal = 0\nfor n in range(1, 6):\n    total = total + n\nprint(total)", "15", ["10", "21", "5"],
  "range(1, 6) gives 1, 2, 3, 4 and 5, stopping before 6. Their sum is 15.",
  c="total = 0\nfor n in range(1, 6):\n    total = total + n\nprint(total)")
q(U, "A bus schedule lists every third stop number starting from zero.",
  "What does this program print?\n\nprint(list(range(0, 10, 3)))", "[0, 3, 6, 9]", ["[0, 3, 6, 9, 12]", "[3, 6, 9]", "[0, 3, 6]"],
  "The third argument is the step. Starting at 0 and adding 3 each time gives 0, 3, 6 and 9; 12 would pass the stop value of 10.",
  c="print(list(range(0, 10, 3)))")
q(U, "A rocket-launch demo at a science fair counts down.",
  "What does this program print?\n\nprint(list(range(5, 0, -1)))", "[5, 4, 3, 2, 1]", ["[5, 4, 3, 2, 1, 0]", "[]", "[1, 2, 3, 4, 5]"],
  "A negative step counts down, and the stop value 0 is not included.",
  c="print(list(range(5, 0, -1)))")
q(U, "A queue system at a Kingston clinic calls patient numbers with a while loop.",
  "What does this program print?\n\ncount = 1\nwhile count <= 3:\n    print(count)\n    count = count + 1", "1 | 2 | 3", ["1 | 2 | 3 | 4", "0 | 1 | 2", "1 | 2"],
  "The loop runs while count is 1, 2 and 3. When count becomes 4, the condition is False and the loop stops.",
  c="count = 1\nwhile count <= 3:\n    print(count)\n    count = count + 1")
q(U, "Jordan's attendance counter never stops running.\n\ncount = 1\nwhile count <= 5:\n    print(\"Student\", count)",
  "Which fix stops the infinite loop?", "Add count = count + 1 inside the loop", ["Change while to if", "Change <= to <", "Add break before the print"],
  "The condition depends on count, but count never changes, so it stays True forever. Updating the counter inside the loop lets it end.")
q(U, "A ticket scanner stops as soon as it reaches ticket number 4.",
  "What does this program print?\n\nfor n in range(1, 10):\n    if n == 4:\n        break\n    print(n)", "1 | 2 | 3", ["1 | 2 | 3 | 4", "4", "1 | 2 | 3 | 5 | 6 | 7 | 8 | 9"],
  "break ends the loop immediately when n is 4, before the print for 4 runs.",
  c="for n in range(1, 10):\n    if n == 4:\n        break\n    print(n)")
q(U, "A seat-numbering program skips seat 3 because it is broken.",
  "What does this program print?\n\nfor seat in range(1, 6):\n    if seat == 3:\n        continue\n    print(seat)", "1 | 2 | 4 | 5", ["1 | 2", "1 | 2 | 3 | 4 | 5", "3"],
  "continue skips the rest of the body for that one pass and moves to the next value. Unlike break, the loop keeps going.",
  c="for seat in range(1, 6):\n    if seat == 3:\n        continue\n    print(seat)")
q(U, "A small multiplication grid uses nested loops.",
  "What does this program print?\n\nfor i in range(1, 3):\n    for j in range(1, 3):\n        print(i * j)", "1 | 2 | 2 | 4", ["1 | 2 | 3 | 4", "1 | 4", "2 | 4 | 6 | 8"],
  "For each value of i, the inner loop runs fully. i = 1 gives 1 and 2; i = 2 gives 2 and 4.",
  c="for i in range(1, 3):\n    for j in range(1, 3):\n        print(i * j)")
q(U, "A school timetable program has an outer loop over 3 classes and an inner loop over 4 periods, with one print in the inner loop.",
  "How many times does the inner print run?", "12", ["7", "4", "3"],
  "The inner loop runs completely for every pass of the outer loop, so 3 times 4 gives 12 prints.",
  verify=[("n = 0\nfor c in range(3):\n    for p in range(4):\n        n += 1\nprint(n)", "12")])
q(U, "A shop bill adds the prices in a list using an accumulator.",
  "What does this program print?\n\ntotal = 0\nfor price in [250, 175, 300]:\n    total += price\nprint(\"Total:\", total)", "Total: 725", ["Total: 300", "Total: 250175300", "Total: 0"],
  "The accumulator starts at 0 and each price is added in turn: 250, then 425, then 725.",
  c='total = 0\nfor price in [250, 175, 300]:\n    total += price\nprint("Total:", total)')
q(U, "A lab exercise counts how many even numbers are between 1 and 10.",
  "What does this program print?\n\ncount = 0\nfor n in range(1, 11):\n    if n % 2 == 0:\n        count += 1\nprint(count)", "5", ["10", "4", "30"],
  "The even numbers 2, 4, 6, 8 and 10 each add 1 to the counter. 30 would be their sum, not their count.",
  c="count = 0\nfor n in range(1, 11):\n    if n % 2 == 0:\n        count += 1\nprint(count)")
q(U, "Using a trace table, Ashani follows x through this loop.\n\nx = 1\nwhile x < 20:\n    x = x * 3",
  "What is the value of x after the loop ends?", "27", ["9", "20", "81"],
  "x takes the values 1, 3, 9 and 27. When x is 27 the condition x < 20 is False, so the loop stops at 27.",
  verify=[("x = 1\nwhile x < 20:\n    x = x * 3\nprint(x)", "27")])
q(U, "A cashier enters item prices until she types 0 to finish. She types 5, 7 and then 0.",
  "What does this program print?\n\ntotal = 0\nprice = int(input())\nwhile price != 0:\n    total += price\n    price = int(input())\nprint(total)", "12", ["0", "5", "7"],
  "0 is the sentinel that ends the loop and is not added. 5 plus 7 gives 12.",
  c="total = 0\nprice = int(input())\nwhile price != 0:\n    total += price\n    price = int(input())\nprint(total)", inp=["5", "7", "0"])
q(U, "A sign-maker program loops through each letter of a word.",
  "What does this program print?\n\nfor ch in \"abc\":\n    print(ch.upper(), end=\"\")", "ABC", ["A | B | C", "abc", "A B C"],
  "A for loop over a string visits each character. end=\"\" stops print from moving to a new line, so the letters join on one line.",
  c='for ch in "abc":\n    print(ch.upper(), end="")')
q(U, "A student is unsure what range with one argument produces.",
  "What does this program print?\n\nprint(list(range(3)))", "[0, 1, 2]", ["[1, 2, 3]", "[0, 1, 2, 3]", "[3]"],
  "With one argument, range starts at 0 and stops before that number.",
  c="print(list(range(3)))")
q(U, "Brittany wants a loop to print the numbers 1 to 10 for a classroom roll call.",
  "Which loop header is correct?", "for n in range(1, 11):", ["for n in range(1, 10):", "for n in range(10):", "for n in range(0, 10):"],
  "The stop value is excluded, so it must be 11 to include 10. range(10) and range(0, 10) give 0 to 9.")
q(U, "An ATM keeps asking for a PIN until the correct one is typed, and nobody knows in advance how many tries a customer will need.",
  "Which loop is the most suitable?", "A while loop", ["A for loop over range(3)", "An if-else statement", "A nested for loop"],
  "A while loop repeats as long as a condition holds, which suits an unknown number of repetitions. A for loop suits a known count or a sequence.")
q(U, "A Grade 7 revision tool prints part of the five times table.",
  "What does this program print?\n\nfor i in range(1, 4):\n    print(f\"5 x {i} = {5 * i}\")", "5 x 1 = 5 | 5 x 2 = 10 | 5 x 3 = 15", ["5 x 1 = 5 | 5 x 2 = 10 | 5 x 3 = 15 | 5 x 4 = 20", "5 x i = 5i", "5 x 0 = 0 | 5 x 1 = 5 | 5 x 2 = 10"],
  "range(1, 4) gives 1, 2 and 3, and the f-string inserts i and the product each time.",
  c='for i in range(1, 4):\n    print(f"5 x {i} = {5 * i}")')
q(U, "A pattern-printing exercise builds a small triangle of stars.",
  "What does this program print?\n\nfor i in range(1, 4):\n    print(\"*\" * i)", "* | ** | ***", ["*** | ** | *", "* | * | *", "** | *** | ****"],
  "On each pass the star is repeated i times, so the lines have 1, 2 and 3 stars.",
  c='for i in range(1, 4):\n    print("*" * i)')
q(U, "A login screen allows at most 3 attempts. The user types wrong, then secret.",
  "What does this program print?\n\nfor attempt in range(1, 4):\n    pin = input()\n    if pin == \"secret\":\n        print(\"Access on try\", attempt)\n        break", "Access on try 2", ["Access on try 1", "Access on try 3", "Access on try 2 | Access on try 3"],
  "The first try fails, the second matches, and break stops the loop so no third prompt happens.",
  c='for attempt in range(1, 4):\n    pin = input()\n    if pin == "secret":\n        print("Access on try", attempt)\n        break', inp=["wrong", "secret"])
q(U, "A maths club computes 4 factorial with a loop.",
  "What does this program print?\n\nresult = 1\nfor i in range(1, 5):\n    result *= i\nprint(result)", "24", ["10", "120", "0"],
  "result becomes 1, 2, 6 and finally 24. Starting result at 0 would make the answer 0, which is why it starts at 1.",
  c="result = 1\nfor i in range(1, 5):\n    result *= i\nprint(result)")
q(U, "Davian traces a countdown loop that subtracts 2 before printing.",
  "What does this program print?\n\nn = 7\nwhile n > 0:\n    n = n - 2\n    print(n)", "5 | 3 | 1 | -1", ["7 | 5 | 3 | 1", "5 | 3 | 1", "7 | 5 | 3 | 1 | -1"],
  "The value is printed after it is reduced. When n is 1 the loop still runs, prints -1, and then the condition fails.",
  c="n = 7\nwhile n > 0:\n    n = n - 2\n    print(n)")
q(U, "A class list prints each student's position and name.",
  "What does this program print?\n\nnames = [\"Ana\", \"Ben\"]\nfor i in range(len(names)):\n    print(i, names[i])", "0 Ana | 1 Ben", ["1 Ana | 2 Ben", "Ana | Ben", "0 Ben | 1 Ana"],
  "range(len(names)) gives the indexes 0 and 1, and names[i] looks up the item at each index.",
  c='names = ["Ana", "Ben"]\nfor i in range(len(names)):\n    print(i, names[i])')
q(U, "A sports day program finds the top score without using max().",
  "What does this program print?\n\nscores = [45, 91, 60]\nlargest = scores[0]\nfor s in scores:\n    if s > largest:\n        largest = s\nprint(largest)", "91", ["45", "60", "196"],
  "largest starts at 45, changes to 91, and 60 is not bigger, so 91 is printed.",
  c="scores = [45, 91, 60]\nlargest = scores[0]\nfor s in scores:\n    if s > largest:\n        largest = s\nprint(largest)")
q(U, "A raffle uses range(2, 11, 2) to choose ticket numbers.",
  "How many numbers does this range produce?", "5", ["4", "6", "10"],
  "It gives 2, 4, 6, 8 and 10. The stop value 11 is excluded, but 10 is below it, so it is included.",
  verify=[("print(len(range(2, 11, 2)))", "5")])
q(U, "Keisha wonders what value the loop variable keeps after a for loop ends.",
  "What does this program print?\n\nfor i in range(4):\n    pass\nprint(i)", "3", ["4", "0", "An error, because i only exists inside the loop"],
  "range(4) ends at 3, and the loop variable keeps its last value after the loop finishes.",
  c="for i in range(4):\n    pass\nprint(i)")
q(U, "In a nested loop that searches a seating chart, a break statement is placed inside the inner loop.",
  "What does that break do?", "It exits only the inner loop; the outer loop continues", ["It exits both loops and ends the program", "It skips just one value of the outer loop", "It restarts the inner loop from the beginning"],
  "break affects only the loop it is directly inside. The outer loop goes on to its next value.")
q(U, "A reorder alert loop is tested with a stock level that is already high.",
  "What does this program print?\n\nstock = 10\nwhile stock < 5:\n    print(\"Reorder\")\n    stock += 1\nprint(\"Done\")", "Done", ["Reorder | Done", "Reorder", "Nothing is printed"],
  "The condition 10 < 5 is False at the start, so the loop body never runs. Only the line after the loop prints.",
  c='stock = 10\nwhile stock < 5:\n    print("Reorder")\n    stock += 1\nprint("Done")')
q(U, "A check-digit routine adds the digits of the number 472.",
  "What does this program print?\n\nn = 472\ntotal = 0\nwhile n > 0:\n    total += n % 10\n    n = n // 10\nprint(total)", "13", ["472", "7", "274"],
  "n % 10 takes the last digit and n // 10 removes it, so the loop adds 2, 7 and 4 to get 13.",
  c="n = 472\ntotal = 0\nwhile n > 0:\n    total += n % 10\n    n = n // 10\nprint(total)")
q(U, "A teacher calculates the class average from a list of marks with a loop.",
  "What does this program print?\n\nmarks = [70, 80, 90]\ntotal = 0\nfor m in marks:\n    total += m\nprint(total / len(marks))", "80.0", ["80", "240", "240.0"],
  "The loop adds the marks to 240, and dividing by 3 with / gives the float 80.0.",
  c="marks = [70, 80, 90]\ntotal = 0\nfor m in marks:\n    total += m\nprint(total / len(marks))")
