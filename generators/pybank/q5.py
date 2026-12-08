# ---------------- UNIT 5 ----------------
U = "u5"
q(U, "A welcome kiosk at a Kingston college greets students by name using a function.",
  "What does this program print?\n\ndef greet(name):\n    return \"Hello \" + name\n\nprint(greet(\"Kemar\"))", "Hello Kemar", ["Hello name", "greet(Kemar)", "None"],
  "The argument Kemar is passed into the parameter name, and the function returns the joined string, which print displays.",
  c='def greet(name):\n    return "Hello " + name\n\nprint(greet("Kemar"))')
q(U, "Chantel's function prints a message but has no return statement.",
  "What does this program print?\n\ndef show():\n    print(\"Hi\")\n\nx = show()\nprint(x)", "Hi | None", ["Hi | Hi", "None", "Hi"],
  "Calling show() prints Hi. A function without return gives back None, which is stored in x and then printed.",
  c='def show():\n    print("Hi")\n\nx = show()\nprint(x)')
q(U, "A garden program has def area(length, width): and later the call area(12, 8).",
  "Which statement is correct?", "length and width are parameters; 12 and 8 are arguments", ["12 and 8 are parameters; length and width are arguments", "All four are arguments", "All four are parameters"],
  "Parameters are the names in the function definition. Arguments are the actual values passed in when the function is called.")
q(U, "A juice stand function has a default quantity so most calls only need the price.",
  "What does this program print?\n\ndef total(price, qty=1):\n    return price * qty\n\nprint(total(250), total(250, 3))", "250 750", ["250 250", "750 750", "An error, because qty is missing"],
  "When qty is not given, the default value 1 is used. In the second call 3 replaces the default.",
  c="def total(price, qty=1):\n    return price * qty\n\nprint(total(250), total(250, 3))")
q(U, "A registration function is called with keyword arguments in a different order from the definition.",
  "What does this program print?\n\ndef describe(name, age):\n    print(name, \"is\", age)\n\ndescribe(age=19, name=\"Andre\")", "Andre is 19", ["19 is Andre", "name is age", "An error, because the order is wrong"],
  "Keyword arguments are matched by name, not position, so name gets Andre and age gets 19.",
  c='def describe(name, age):\n    print(name, "is", age)\n\ndescribe(age=19, name="Andre")')
q(U, "Rohan creates a variable inside a function and tries to print it afterwards.\n\ndef calc():\n    result = 10 * 5\n\ncalc()\nprint(result)",
  "What happens?", "A NameError, because result is local to calc", ["It prints 50", "It prints None", "It prints 0"],
  "Variables created inside a function exist only inside it. To use the value outside, the function must return it.",
  c="def calc():\n    result = 10 * 5\n\ncalc()\nprint(result)", err=True)
q(U, "A game sets a global score, and a function assigns to a variable with the same name.",
  "What does this program print?\n\nx = 5\ndef change():\n    x = 10\n\nchange()\nprint(x)", "5", ["10", "None", "15"],
  "The x inside change is a new local variable, so the global x is untouched and stays 5.",
  c="x = 5\ndef change():\n    x = 10\n\nchange()\nprint(x)")
q(U, "A visitor counter uses the global keyword inside a function.",
  "What does this program print?\n\ncount = 0\ndef visit():\n    global count\n    count = count + 1\nvisit()\nprint(count)", "1", ["0", "None", "An error, because count is local"],
  "global tells Python to use the module-level count, so the function updates it from 0 to 1.",
  c="count = 0\ndef visit():\n    global count\n    count = count + 1\nvisit()\nprint(count)")
q(U, "A sign checker returns early when the number is positive.",
  "What does this program print?\n\ndef check(n):\n    if n > 0:\n        return \"positive\"\n    return \"not positive\"\n\nprint(check(5), check(0))", "positive not positive", ["positive positive", "not positive not positive", "positive | not positive"],
  "return ends the function immediately. For 5 the first return runs; for 0 the condition fails and the second return runs.",
  c='def check(n):\n    if n > 0:\n        return "positive"\n    return "not positive"\n\nprint(check(5), check(0))')
q(U, "A geometry helper returns two results at once.",
  "What does this program print?\n\ndef stats(a, b):\n    return a + b, a * b\n\ns, p = stats(3, 4)\nprint(s, p)", "7 12", ["12 7", "(7, 12)", "7"],
  "Returning two values separated by a comma gives a tuple, which is unpacked into s and p.",
  c="def stats(a, b):\n    return a + b, a * b\n\ns, p = stats(3, 4)\nprint(s, p)")
q(U, "A student lists functions used in a grade program: len, print, calculate_average and int.",
  "Which one is user-defined?", "calculate_average", ["len", "print", "int"],
  "len, print and int come built into Python. calculate_average must be written by the programmer with def.")
q(U, "Okeno calls a function on the first line and defines it below.\n\nprint(area(3, 4))\ndef area(l, w):\n    return l * w",
  "What happens?", "A NameError, because area is not defined yet when it is called", ["It prints 12", "It prints None", "A TypeError, because 3 and 4 are ints"],
  "Python runs from top to bottom, so the function must be defined before the line that calls it.",
  c="print(area(3, 4))\ndef area(l, w):\n    return l * w", err=True)
q(U, "A billing function needs three values but is called with only two.\n\ndef bill(price, qty, discount):\n    return price * qty - discount\n\nbill(500, 2)",
  "What happens?", "A TypeError, because the discount argument is missing", ["It returns 1000", "discount becomes 0 automatically", "A NameError, because bill is undefined"],
  "Every parameter without a default must receive an argument. Python raises a TypeError naming the missing argument.",
  c="def bill(price, qty, discount):\n    return price * qty - discount\n\nbill(500, 2)", err=True)
q(U, "One function calls another to build a result.",
  "What does this program print?\n\ndef square(x):\n    return x * x\n\ndef sum_squares(a, b):\n    return square(a) + square(b)\n\nprint(sum_squares(2, 3))", "13", ["25", "10", "36"],
  "square(2) is 4 and square(3) is 9, and their sum is 13. Functions can call other functions to break a task into parts.",
  c="def square(x):\n    return x * x\n\ndef sum_squares(a, b):\n    return square(a) + square(b)\n\nprint(sum_squares(2, 3))")
q(U, "Tash wrote an add function that prints instead of returning, then used its result.\n\ndef add(a, b):\n    print(a + b)\n\nresult = add(2, 3)\nprint(result * 2)",
  "What happens when this runs?", "It prints 5, then raises a TypeError because result is None", ["It prints 5, then 10", "It prints 10 only", "It prints 5, then None"],
  "print only displays the value; the function returns None. Multiplying None by 2 is not allowed, so a TypeError follows.",
  c="def add(a, b):\n    print(a + b)\n\nresult = add(2, 3)\nprint(result * 2)", err=True)
q(U, "A team splits its school fees program into functions for input, calculations and the receipt.",
  "What is the main benefit of this modular design?", "Each part can be written, tested and reused on its own", ["The program no longer needs variables", "Functions make the program run without errors", "It removes the need for input()"],
  "Modular design breaks a problem into small functions that are easier to test, fix and reuse. It does not guarantee the code has no errors.")
q(U, "A geometry program uses the math module from the standard library.",
  "What does this program print?\n\nimport math\nprint(math.sqrt(16))", "4.0", ["4", "16", "256"],
  "math.sqrt always returns a float, so the square root of 16 is shown as 4.0.",
  c="import math\nprint(math.sqrt(16))")
q(U, "A shopping helper function adds an item to the list it receives.",
  "What does this program print?\n\ndef add_item(basket):\n    basket.append(\"rice\")\n\nitems = [\"flour\"]\nadd_item(items)\nprint(items)", "['flour', 'rice']", ["['flour']", "['rice']", "None"],
  "The list is passed by reference, so append changes the same list object that items refers to.",
  c='def add_item(basket):\n    basket.append("rice")\n\nitems = ["flour"]\nadd_item(items)\nprint(items)')
q(U, "A grading function converts a mark into a letter. It is called with 72.",
  "What does this program print?\n\ndef letter(mark):\n    if mark >= 80:\n        return \"A\"\n    elif mark >= 70:\n        return \"B\"\n    return \"C\"\nprint(letter(72))", "B", ["A", "C", "B | C"],
  "72 is not at least 80 but is at least 70, so the function returns B and stops. The final return is never reached.",
  c='def letter(mark):\n    if mark >= 80:\n        return "A"\n    elif mark >= 70:\n        return "B"\n    return "C"\nprint(letter(72))')
q(U, "A tax helper for a Jamaican shop adds 15 percent GCT to a price of 1000.",
  "What does this program print?\n\ndef with_gct(price):\n    return price + price * 15 / 100\n\nprint(with_gct(1000))", "1150.0", ["1150", "150.0", "1015"],
  "price times 15 divided by 100 is 150.0, a float because of /, and adding it to 1000 gives 1150.0.",
  c="def with_gct(price):\n    return price + price * 15 / 100\n\nprint(with_gct(1000))")
q(U, "Several students tried to start a function that calculates area.",
  "Which first line is written correctly?", "def area(length, width):", ["function area(length, width):", "def area(length, width)", "def area length, width:"],
  "A Python function starts with def, the name, parameters in brackets, and a colon at the end.")
q(U, "A quick test uses two built-in functions together.",
  "What does this program print?\n\nprint(len(\"Jamaica\"), max(4, 9, 2))", "7 9", ["6 9", "7 4", "7 2"],
  "len counts the 7 characters of Jamaica and max returns the largest argument, 9.",
  c='print(len("Jamaica"), max(4, 9, 2))')
q(U, "A function doubles its parameter, and the caller then prints its own variable.",
  "What does this program print?\n\ndef double(x):\n    x = x * 2\n    return x\n\nx = 3\ndouble(x)\nprint(x)", "3", ["6", "None", "9"],
  "The function changes its own local x, and the returned 6 is never stored. The outer x is still 3.",
  c="def double(x):\n    x = x * 2\n    return x\n\nx = 3\ndouble(x)\nprint(x)")
q(U, "A search function returns the first even number in a list.",
  "What does this program print?\n\ndef first_even(nums):\n    for n in nums:\n        if n % 2 == 0:\n            return n\n    return -1\nprint(first_even([3, 7, 8, 10]))", "8", ["10", "-1", "3"],
  "return inside the loop stops the function at the first match, 8, so 10 is never checked.",
  c="def first_even(nums):\n    for n in nums:\n        if n % 2 == 0:\n            return n\n    return -1\nprint(first_even([3, 7, 8, 10]))")
q(U, "An age check function returns a Boolean value.",
  "What does this program print?\n\ndef is_adult(age):\n    return age >= 18\n\nprint(is_adult(17))", "False", ["True", "17", "None"],
  "The function returns the result of the comparison 17 >= 18, which is False.",
  c="def is_adult(age):\n    return age >= 18\n\nprint(is_adult(17))")
q(U, "A student asks where a variable created inside a function can be used.",
  "Which statement about local variables is correct?", "They can only be used inside the function where they are created", ["They can be used anywhere in the program", "They keep their value between separate calls", "They must be declared with the global keyword"],
  "A local variable belongs to its function and disappears when the function finishes. global is only used to change a module-level variable.")
q(U, "A program ends with a def main(): block followed by a final line main().",
  "Why is the final main() line needed?", "Defining a function does not run it; main() calls it to start the program", ["It deletes the main function after use", "It imports the main module", "It is a comment for the reader"],
  "def only creates the function. Nothing inside it runs until it is called.")
q(U, "A results page rounds an average with a built-in function.",
  "What does this program print?\n\naverage = 81.666\nprint(round(average, 1))", "81.7", ["81.6", "82", "81.67"],
  "round with 1 as the second argument keeps one decimal place, and 81.666 rounds up to 81.7.",
  c="average = 81.666\nprint(round(average, 1))")
q(U, "A function to find the area of a triangle uses a return value in a larger calculation.",
  "What does this program print?\n\ndef tri_area(b, h):\n    return 0.5 * b * h\n\ntotal = tri_area(10, 6) + tri_area(4, 2)\nprint(total)", "34.0", ["30.0", "34", "4.0"],
  "The two calls return 30.0 and 4.0, and their sum is 34.0. A returned value can be used directly in an expression.",
  c="def tri_area(b, h):\n    return 0.5 * b * h\n\ntotal = tri_area(10, 6) + tri_area(4, 2)\nprint(total)")
q(U, "A temperature module has a function with a parameter that is never given a value in the call.\n\ndef to_f(c):\n    return c * 9 / 5 + 32\n\nprint(to_f())",
  "Which change makes the program run correctly for 25 degrees?", "Call it as print(to_f(25))", ["Change def to_f(c): to def to_f():", "Add return 25 before the formula", "Call it as print(to_f)"],
  "The parameter c needs an argument. Passing 25 makes the function return 77.0; printing to_f without brackets shows the function object.",
  verify=[("def to_f(c):\n    return c * 9 / 5 + 32\n\nprint(to_f(25))", "77.0")])
