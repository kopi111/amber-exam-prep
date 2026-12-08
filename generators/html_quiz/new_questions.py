# New Python exam questions for the HTML quiz, added to fill each revision area to 50+.
# Each entry: unit, question, code, right answer, three wrong answers, explanation,
# and (for code questions) the exact output or error the code must produce when run.

NEW = []


# This function records one multiple-choice question.
def q(unit, question, answer, wrong, explain, code="", out=None, err=None, inp=None, scenario=""):
    NEW.append(dict(unit=unit, question=question, code=code, answer=answer, wrong=wrong,
                    explain=explain, out=out, err=err, inp=inp, scenario=scenario))


# ---------------- Unit 1: Introduction to Programming ----------------
U = "u1"
q(U, "In a flowchart, which shape shows a decision such as 'Is mark >= 50?'", "A diamond",
  ["An oval", "A parallelogram", "A rectangle"],
  "A diamond has two exits (Yes/No), so it is used for decisions. Ovals are start/stop, parallelograms are input/output, rectangles are processes.")
q(U, "In a flowchart, which shape shows 'Input price' or 'Display total'?", "A parallelogram",
  ["A diamond", "An oval", "A rectangle"],
  "Input and output steps are drawn as parallelograms.")
q(U, "In a flowchart, what does an oval show?", "The start or the end of the algorithm",
  ["A calculation", "A decision", "Reading input from the user"],
  "Every flowchart begins and finishes with an oval (terminator) labelled Start or Stop.")
q(U, "In pseudocode, what does  total ← price + tax  mean?", "Work out price + tax and store it in total",
  ["Check whether total equals price + tax", "Print total, price and tax", "Move total to the left of the screen"],
  "The left arrow in pseudocode means 'store the value'. In Python it is written total = price + tax.")
q(U, "What does this program print?", "A-B-C", ["A B C", "ABC", "A, B, C"],
  "sep sets what goes between the values. With sep=\"-\" a dash is placed between them instead of a space.",
  code='print("A", "B", "C", sep="-")', out="A-B-C")
q(U, "What does this program print?", "Hello World (on one line)", ["Hello and World on two lines", "HelloWorld", "An error"],
  "end=\" \" replaces the usual new line with a space, so the next print carries on on the same line.",
  code='print("Hello", end=" ")\nprint("World")', out="Hello World")
q(U, "What does this program print?", "5 apples", ["5apples", "An error, because 5 is a number", "\"5\" \"apples\""],
  "print() can show a number and text together when they are separated by a comma. It puts one space between them.",
  code='print(5, "apples")', out="5 apples")
q(U, "The user types Ann and presses Enter. What is printed after the prompt?", "Hi Ann!", ["Hi name!", "Hi + Ann + !", "An error"],
  "input() returns the text Ann, and + joins the three pieces of text together.",
  code='name = input("Name: ")\nprint("Hi " + name + "!")', out="Hi Ann!", inp=["Ann"])
q(U, "The user types 12 and then 8. What is printed?", "128", ["20", "12 8", "An error"],
  "input() always returns text, so + joins \"12\" and \"8\" into \"128\". Use int(input(...)) to add them as numbers.",
  code='a = input("First: ")\nb = input("Second: ")\nprint(a + b)', out="128", inp=["12", "8"])
q(U, "What does this program print?", "6", ["4", "5", "2"],
  "Python runs lines from top to bottom (sequence). x becomes 2, then 3, and 3 * 2 is 6.",
  code="x = 2\nx = x + 1\nprint(x * 2)", out="6")
q(U, "Which line is a comment that Python ignores?", "# work out the total",
  ['print("# total")', '"total" = 0', "total = 0 #"],
  "A comment starts with #. Inside quotes, # is just a character in the text.")
q(U, "What happens when this line runs?", "The program stops with a SyntaxError",
  ["It prints Hello", "It prints nothing", "The program stops with a NameError"],
  "The closing bracket is missing. Python checks the grammar first and refuses to run code with a syntax error.",
  code='print("Hello"', err="SyntaxError")
q(U, "A program reads two prices, adds them and shows the total. In the IPO model, which step is the Processing?",
  "total = price1 + price2", ['price1 = float(input("Price 1: "))', 'print("Total:", total)', 'price2 = float(input("Price 2: "))'],
  "Input reads the data, Processing works on it (the calculation), Output shows the result.")
q(U, "What translates Python code into instructions the computer runs, one line at a time?", "The interpreter",
  ["The flowchart", "The keyboard", "The pseudocode"],
  "Python is an interpreted language: the interpreter reads and runs the program line by line.")
q(U, "Which file name is a Python program file?", "marks.py", ["marks.txt", "marks.exe", "marks.docx"],
  "Python source files end in .py.")
q(U, "Which of these is NOT a property of a good algorithm?", "It must be written in Python",
  ["It must finish after a limited number of steps", "Each step must be clear", "The steps must be in a logical order"],
  "An algorithm is a plan of steps. It can be written in English, pseudocode or a flowchart before any code exists.")
q(U, "What does this program print?", "Total: 30", ["Total:30", "Total: 1020", "An error"],
  "a and b are numbers, so + adds them. print() puts a space between \"Total:\" and 30.",
  code='a = 10\nb = 20\nprint("Total:", a + b)', out="Total: 30")
q(U, "What does this program print?", "3 lines: Line 1, a blank line, Line 2", ["Line 1 Line 2", "Line 1 and Line 2 on two lines", "An error"],
  "print() with nothing inside prints an empty line.",
  code='print("Line 1")\nprint()\nprint("Line 2")', out="Line 1\n\nLine 2")

# ---------------- Unit 3: Decision Structures ----------------
U = "u3"
q(U, "What does this program print?", "B", ["A", "Nothing", "A then B"],
  "15 > 10 is True, so Python goes into the outer block. Inside, 15 > 20 is False, so the inner else prints B.",
  code='x = 15\nif x > 10:\n    if x > 20:\n        print("A")\n    else:\n        print("B")', out="B")
q(U, "What does this program print?", "Too young", ["Enter", "Need ID", "Nothing"],
  "16 >= 18 is False, so the inner if (has_id) is never checked. The outer else runs.",
  code='age = 16\nhas_id = True\nif age >= 18:\n    if has_id:\n        print("Enter")\n    else:\n        print("Need ID")\nelse:\n    print("Too young")', out="Too young")
q(U, "What does this program print?", "Go out", ["Stay in", "Go out then Stay in", "An error"],
  "or needs only one side True. sunny is True, so the if block runs.",
  code='raining = False\nsunny = True\nif raining or sunny:\n    print("Go out")\nelse:\n    print("Stay in")', out="Go out")
q(U, "What does this program print?", "Denied", ["Welcome", "Welcome then Denied", "An error"],
  "and needs both sides True. The user name matches but \"123\" is not \"1234\", so the else runs.",
  code='user = "admin"\npw = "123"\nif user == "admin" and pw == "1234":\n    print("Welcome")\nelse:\n    print("Denied")', out="Denied")
q(U, "What happens when this program runs?", "The program stops with a SyntaxError",
  ["It prints five", "It prints nothing", "x is set to 5 and five is printed"],
  "A condition needs == to compare. A single = stores a value and is not allowed in an if line.",
  code='x = 5\nif x = 5:\n    print("five")', err="SyntaxError")
q(U, "What does this program print?", "Pass", ["Pass - warning", "Fail", "Pass then Pass - warning"],
  "72 >= 50 is True, so Python goes into the outer block. 90 >= 80 is also True, so the inner if prints Pass.",
  code='score = 72\nattendance = 90\nif score >= 50:\n    if attendance >= 80:\n        print("Pass")\n    else:\n        print("Pass - warning")\nelse:\n    print("Fail")', out="Pass")
q(U, "What does this program print?", "Free delivery", ["J$500 delivery", "Nothing", "Free delivery then J$500 delivery"],
  "not member is False, but total >= 5000 is True. False or True is True.",
  code='member = True\ntotal = 6000\nif not member and total < 5000:\n    print("J$500 delivery")\nelse:\n    print("Free delivery")', out="Free delivery")

# ---------------- Unit 4: Iteration Structures ----------------
U = "u4"
q(U, "What does this program print?", "16", ["8", "10", "32"],
  "n doubles while it is below 10: 1, 2, 4, 8, 16. At 16 the condition is False and the loop stops.",
  code="n = 1\nwhile n < 10:\n    n = n * 2\nprint(n)", out="16")
q(U, "Which numbers does this program print?", "0, 1, 2", ["0, 1, 2, 3", "3, 4", "0, 1, 2, 4"],
  "break ends the whole loop as soon as i is 3, before 3 is printed.",
  code="for i in range(5):\n    if i == 3:\n        break\n    print(i)", out="0\n1\n2")
q(U, "Which numbers does this program print?", "0, 1, 3, 4", ["0, 1", "0, 1, 2, 3, 4", "2"],
  "continue skips the rest of that pass only. When i is 2 nothing is printed, then the loop carries on.",
  code="for i in range(5):\n    if i == 2:\n        continue\n    print(i)", out="0\n1\n3\n4")
q(U, "How many stars does this program print?", "6", ["5", "3", "2"],
  "The inner loop runs 3 times for each of the 2 passes of the outer loop: 2 × 3 = 6.",
  code='for i in range(2):\n    for j in range(3):\n        print("*")', out="*\n*\n*\n*\n*\n*")
q(U, "Why does this loop never end?", "x never changes, so x > 0 stays True",
  ["while cannot use >", "print() stops the loop", "x starts below 0"],
  "A while loop needs something inside it that will make the condition False, such as x = x - 1.",
  code="x = 5\nwhile x > 0:\n    print(x)")
q(U, "What is the last value this program prints?", "6", ["3", "8", "9"],
  "The last pass has i = 3 and j = 2 (range(1, 3) stops before 3), so it prints 3 × 2 = 6.",
  code="for i in range(1, 4):\n    for j in range(1, 3):\n        print(i * j)", out="1\n2\n2\n4\n3\n6")

# ---------------- Unit 5: Functions & Modular Programming ----------------
U = "u5"
q(U, "What does this program print?", "Hi on two lines", ["Hi once", "Nothing", "An error"],
  "The function is defined once and called twice, so its body runs twice.",
  code='def greet():\n    print("Hi")\n\ngreet()\ngreet()', out="Hi\nHi")
q(U, "What does this program print?", "5", ["23", "a + b", "None"],
  "2 and 3 are passed in as a and b, and return sends back 2 + 3.",
  code="def add(a, b):\n    return a + b\n\nprint(add(2, 3))", out="5")
q(U, "What does this program print?", "x then None", ["x then x", "x only", "None only"],
  "Calling f() prints x. The function has no return, so it gives back None, which is then printed.",
  code='def f():\n    print("x")\n\nresult = f()\nprint(result)', out="x\nNone")
q(U, "What does this program print?", "13", ["10", "25", "94"],
  "square(3) is 9 and square(2) is 4, and 9 + 4 is 13.",
  code="def square(n):\n    return n * n\n\nprint(square(3) + square(2))", out="13")
q(U, "In  def area(width, height):  and the call  area(3, 4),  what are 3 and 4?", "Arguments",
  ["Parameters", "Return values", "Global variables"],
  "Parameters are the names in the def line (width, height). Arguments are the actual values passed in the call (3, 4).")
q(U, "What does this program print?", "10", ["5", "15", "An error"],
  "x = 5 inside the function makes a new local variable. The global x is not changed, so it is still 10.",
  code="x = 10\n\ndef change():\n    x = 5\n\nchange()\nprint(x)", out="10")
q(U, "What happens when this program runs?", "The program stops with a NameError",
  ["It prints 3", "It prints None", "It prints 0"],
  "y is local to f(). It only exists while f() runs, so it cannot be used outside.",
  code="def f():\n    y = 3\n\nf()\nprint(y)", err="NameError")
q(U, "What does this program print?", "2", ["0", "1", "An error"],
  "global count lets the function change the variable outside it. Two calls add 1 twice.",
  code="count = 0\n\ndef inc():\n    global count\n    count = count + 1\n\ninc()\ninc()\nprint(count)", out="2")
q(U, "What does this program print?", "Hi Guest Hi Ann", ["Hi Ann Hi Ann", "Hi  Hi Ann", "An error, because greet() needs an argument"],
  "name has a default value. With no argument it uses \"Guest\"; with an argument it uses that value.",
  code='def greet(name="Guest"):\n    return "Hi " + name\n\nprint(greet(), greet("Ann"))', out="Hi Guest Hi Ann")
q(U, "What does this program print?", "not pos", ["pos", "pos then not pos", "None"],
  "-2 > 0 is False, so the first return is skipped and the second return runs.",
  code='def check(n):\n    if n > 0:\n        return "pos"\n    return "not pos"\n\nprint(check(-2))', out="not pos")
q(U, "What does this program print?", "1", ["after then 1", "1 then after", "None"],
  "return ends the function at once. The print after it is never reached.",
  code='def f():\n    return 1\n    print("after")\n\nprint(f())', out="1")
q(U, "What does this program print?", "Kim is 30", ["30 is Kim", "An error, because the order is wrong", "name is age"],
  "Keyword arguments are matched by name, not by position, so the order in the call does not matter.",
  code='def info(name, age):\n    return name + " is " + str(age)\n\nprint(info(age=30, name="Kim"))', out="Kim is 30")
q(U, "What happens when this program runs?", "The program stops with a TypeError",
  ["It prints 2", "It prints 0", "It prints None"],
  "multiply needs two arguments but only one was given. A wrong number of arguments is a TypeError.",
  code="def multiply(a, b):\n    return a * b\n\nprint(multiply(2))", err="TypeError")
q(U, "Which of these is a built-in Python function?", "len()", ["greet()", "calculate_total()", "show_menu()"],
  "Built-in functions come with Python (print, input, len, int, max …). The others would have to be written with def.")
q(U, "What does this program print?", "7 9 7", ["7 4 -7", "6 9 7", "7 9 -7"],
  "len counts the 7 letters in Jamaica, max picks the biggest value 9, and abs removes the minus sign.",
  code='print(len("Jamaica"), max(4, 9, 2), abs(-7))', out="7 9 7")
q(U, "What does this program print?", "3.57", ["3.56", "3.5", "4"],
  "round(x, 2) keeps two decimal places. The third digit is 7, so the second rounds up from 6 to 7.",
  code="print(round(3.567, 2))", out="3.57")
q(U, "What does this program print?", "400", ["350", "100250 50", "None"],
  "The function adds each price in the list to s and returns the total: 100 + 250 + 50 = 400.",
  code="def total(prices):\n    s = 0\n    for p in prices:\n        s = s + p\n    return s\n\nprint(total([100, 250, 50]))", out="400")
q(U, "What happens when this program runs?", "The program stops with a NameError",
  ["It prints hi", "It prints nothing", "The program stops with a SyntaxError"],
  "Python runs top to bottom. hello() is called before the def line has run, so the name does not exist yet.",
  code='hello()\n\ndef hello():\n    print("hi")', err="NameError")
q(U, "Which keyword starts a function definition in Python?", "def", ["function", "func", "define"],
  "Every Python function begins with def, then its name, brackets and a colon.")
q(U, "What does this program print?", "1 8", ["8 1", "3 8", "(1, 8)"],
  "The function returns two values. They are unpacked into lo and hi in the same order.",
  code="def low_high(items):\n    return min(items), max(items)\n\nlo, hi = low_high([3, 8, 1])\nprint(lo, hi)", out="1 8")
q(U, "Why do programmers split a big program into small functions (modular design)?",
  "Each part can be reused, tested and fixed on its own",
  ["It makes the program run without an interpreter", "Python does not allow programs longer than 20 lines", "Functions stop all errors from happening"],
  "Modules and functions break a problem into manageable pieces that can be written, tested and reused separately.")
q(U, "What does this program print?", "4.0", ["4", "16", "An error"],
  "math.sqrt gives the square root, and it always returns a float.",
  code="import math\nprint(math.sqrt(16))", out="4.0")

# ---------------- Unit 6: Python Data Structures ----------------
U = "u6"
q(U, "What does this program print?", "3 3", ["3 1", "2 3", "An error, because tuples have no length"],
  "len counts the items (3). Index -1 is the last item, which is 3.",
  code="t = (1, 2, 3)\nprint(len(t), t[-1])", out="3 3")
q(U, "What does this program print?", "3", ["4", "2", "An error"],
  "A set keeps only one copy of each value, so the second 2 is dropped: {1, 2, 3}.",
  code="s = {1, 2, 2, 3}\nprint(len(s))", out="3")
q(U, "What does this program print?", "{2, 3}", ["{1, 2, 3, 4}", "{1, 4}", "{2, 3, 4}"],
  "& gives the intersection: only the values found in both sets.",
  code="a = {1, 2, 3}\nb = {2, 3, 4}\nprint(a & b)", out="{2, 3}")
q(U, "What does this program print?", "{1, 2, 3, 4}", ["{2, 3}", "{1, 2, 3, 2, 3, 4}", "{1, 4}"],
  "| gives the union: every value from either set, each kept once.",
  code="a = {1, 2, 3}\nb = {2, 3, 4}\nprint(a | b)", out="{1, 2, 3, 4}")
q(U, "What does this program print?", "{'a': 1, 'b': 2}", ["{'a': 1}", "{'b': 2}", "A KeyError"],
  "Assigning to a key that does not exist yet adds a new key-value pair.",
  code='d = {"a": 1}\nd["b"] = 2\nprint(d)', out="{'a': 1, 'b': 2}")
q(U, "What does this program print?", "9", ["5", "{'x': 9}", "An error"],
  "Assigning to an existing key replaces its value.",
  code='d = {"x": 5}\nd["x"] = 9\nprint(d["x"])', out="9")
q(U, "What does this program print?", "a and b on two lines", ["1 and 2 on two lines", "a 1 and b 2", "An error"],
  "Looping over a dictionary gives its keys.",
  code='d = {"a": 1, "b": 2}\nfor k in d:\n    print(k)', out="a\nb")
q(U, "What does this program print?", "a 1 and b 2 on two lines", ["a and b on two lines", "1 and 2 on two lines", "('a', 1) only"],
  "items() gives each key with its value, and they are unpacked into k and v.",
  code='d = {"a": 1, "b": 2}\nfor k, v in d.items():\n    print(k, v)', out="a 1\nb 2")
q(U, "What does this program print?", "[3, 1]", ["[3, 1, 2]", "[1, 2]", "[3]"],
  "A slice [0:2] takes index 0 and 1 and stops before 2.",
  code="nums = [3, 1, 2]\nprint(nums[0:2])", out="[3, 1]")
q(U, "What does this program print?", "30", ["20", "40", "An error"],
  "Negative indexes count from the end: -1 is 40, -2 is 30.",
  code="nums = [10, 20, 30, 40]\nprint(nums[-2])", out="30")
q(U, "What happens when this program runs?", "The program stops with an IndexError",
  ["It prints 3", "It prints None", "It prints 1"],
  "The indexes of a 3-item list are 0, 1 and 2. Index 3 does not exist.",
  code="nums = [1, 2, 3]\nprint(nums[3])", err="IndexError")
q(U, "What does this program print?", "True False", ["False True", "True True", "x z"],
  "in checks whether a value is in the list.",
  code='letters = ["x", "y"]\nprint("x" in letters, "z" in letters)', out="True False")
q(U, "What happens when this program runs?", "The program stops with a KeyError",
  ["It prints None", "It prints 0", "It prints z"],
  "Square brackets need a key that exists. Use d.get(\"z\") to get None instead of an error.",
  code='d = {"a": 1}\nprint(d["z"])', err="KeyError")
q(U, "A gate system must keep each visitor ID only once, with no repeats. Which data structure fits best?", "A set",
  ["A list", "A tuple", "A string"],
  "A set automatically ignores duplicates, so each ID is stored only once.")
q(U, "A school wants to look up a student's mark by the student's name. Which data structure fits best?", "A dictionary",
  ["A set", "A tuple", "A list of numbers"],
  "A dictionary stores key-value pairs, so the name (key) gives the mark (value) directly.")
q(U, "A map program stores the fixed latitude and longitude of the Kingston office. They must never change. Which data structure fits best?",
  "A tuple", ["A list", "A set", "A dictionary"],
  "A tuple is ordered and cannot be changed (immutable), which protects fixed values.")
q(U, "What does this program print?", "APPLE and BANANA on two lines", ["apple and banana on two lines", "['APPLE', 'BANANA']", "An error"],
  "The loop visits each item, and upper() gives a capital-letter copy of each.",
  code='fruits = ["apple", "banana"]\nfor f in fruits:\n    print(f.upper())', out="APPLE\nBANANA")
q(U, "What does this program print?", "10.0", ["10", "30", "3"],
  "sum gives 30 and len gives 3. / always gives a float, so 30 / 3 is 10.0.",
  code="marks = [5, 10, 15]\nprint(sum(marks) / len(marks))", out="10.0")
q(U, "What does this program print?", "[1, 2, 3, 4]", ["[1, 2, 3]", "[4]", "An error"],
  "lst2 = lst does not copy the list. Both names point to the same list, so appending through lst2 changes lst too.",
  code="lst = [1, 2, 3]\nlst2 = lst\nlst2.append(4)\nprint(lst)", out="[1, 2, 3, 4]")
q(U, "What does this program print?", "3", ["2", "[3, 4]", "4"],
  "grid[1] is the second inner list [3, 4], and [0] picks its first item, 3.",
  code="grid = [[1, 2], [3, 4]]\nprint(grid[1][0])", out="3")
q(U, "What does this program print?", "[3, 5, 8] [5, 3, 8]", ["[3, 5, 8] [3, 5, 8]", "None [3, 5, 8]", "[5, 3, 8] [3, 5, 8]"],
  "sorted() returns a new sorted list and leaves the original alone. (nums.sort() would change nums itself.)",
  code="nums = [5, 3, 8]\nprint(sorted(nums), nums)", out="[3, 5, 8] [5, 3, 8]")
q(U, "What does this program print?", "[0, 1, 2]", ["[1, 2, 3]", "[0, 1, 2, 3]", "range(0, 3)"],
  "list() turns the range into a list. range(3) gives 0, 1, 2.",
  code="print(list(range(3)))", out="[0, 1, 2]")
q(U, "What does this program print?", "['a', 'b']", ["[1, 2]", "['a', 1, 'b', 2]", "{'a', 'b'}"],
  "keys() gives the dictionary's keys; list() puts them in a list.",
  code='d = {"a": 1, "b": 2}\nprint(list(d.keys()))', out="['a', 'b']")
q(U, "What does this program print?", "2", ["3", "1", "An error"],
  "count() returns how many times the value appears in the list.",
  code='votes = ["yes", "no", "yes"]\nprint(votes.count("yes"))', out="2")
