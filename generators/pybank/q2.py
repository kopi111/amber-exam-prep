# ---------------- UNIT 2 ----------------
U = "u2"
q(U, "A college registration system stores a student's height as 19.0 after a measurement.",
  "What does this program print?\n\nheight = 19.0\nprint(type(height))", "<class 'float'>", ["<class 'int'>", "<class 'str'>", "<class 'decimal'>"],
  "Any number written with a decimal point is a float, even when the decimal part is zero.",
  c="height = 19.0\nprint(type(height))")
q(U, "A Portmore shop app reads quantities as text. Andrea compares joining text with adding numbers.",
  "What does this program print?\n\nx = \"7\"\ny = \"3\"\nprint(x + y, int(x) + int(y))", "73 10", ["10 10", "73 73", "10 73"],
  "With strings, + joins them into 73. After int() converts both to numbers, + adds them to give 10.",
  c='x = "7"\ny = "3"\nprint(x + y, int(x) + int(y))')
q(U, "A gas station display in Linstead converts a price of 9.99 to a whole number for a quick estimate.",
  "What does this program print?\n\nprice = 9.99\nprint(int(price))", "9", ["10", "9.99", "9.0"],
  "int() drops the decimal part rather than rounding, so 9.99 becomes 9.",
  c="price = 9.99\nprint(int(price))")
q(U, "Ten patties are being shared among 4 friends after a match in Spanish Town.",
  "What does this program print?\n\ntotal = 10\nparts = 4\nprint(total / parts, total // parts)", "2.5 2", ["2.5 2.5", "2 2", "2 2.5"],
  "The / operator gives true division with a float result, 2.5. Floor division // keeps only the whole part, 2.",
  c="total = 10\nparts = 4\nprint(total / parts, total // parts)")
q(U, "Shawn checks whether 17 students can be split evenly into groups of 5 for a lab.",
  "What does this program print?\n\nprint(17 % 5)", "2", ["3", "3.4", "0"],
  "The modulus operator gives the remainder after division. 17 divided by 5 is 3 groups with 2 left over.",
  c="print(17 % 5)")
q(U, "A maths revision program in Mandeville raises a base number to a power.",
  "What does this program print?\n\nbase = 2\nexponent = 5\nprint(base ** exponent)", "32", ["10", "25", "7"],
  "The double star operator means exponent, so 2 to the power 5 is 32. 10 would be 2 times 5.",
  c="base = 2\nexponent = 5\nprint(base ** exponent)")
q(U, "Toni-Ann predicts the result of a mixed expression before running it in the lab.",
  "What does this program print?\n\nprint(2 + 3 * 4)", "14", ["20", "24", "9"],
  "Multiplication is done before addition, so 3 times 4 is 12 and adding 2 gives 14. Brackets would be needed to get 20.",
  c="print(2 + 3 * 4)")
q(U, "A banner program in Negril builds a pattern by repeating text.",
  "What does this program print?\n\nsymbol = \"ab\"\nprint(symbol * 3)", "ababab", ["ab3", "ab ab ab", "An error, because text cannot be multiplied"],
  "The * operator repeats a string the given number of times, with no spaces added between copies.",
  c='symbol = "ab"\nprint(symbol * 3)')
q(U, "A geography quiz app works with the word JAMAICA using indexes.",
  "What does this program print?\n\nword = \"JAMAICA\"\nprint(word[2], word[-2])", "M C", ["A I", "M I", "A C"],
  "Indexing starts at 0, so index 2 is M. Negative indexes count from the end, so minus 2 is the second-last letter, C.",
  c='word = "JAMAICA"\nprint(word[2], word[-2])')
q(U, "A text-message counter at a Kingston call centre measures the length of a greeting.",
  "What does this program print?\n\nmessage = \"Good morning\"\nprint(len(message))", "12", ["11", "2", "13"],
  "len() counts every character, including the space between the two words. That gives 11 letters plus 1 space.",
  c='message = "Good morning"\nprint(len(message))')
q(U, "A parish search tool checks whether a letter appears in a place name.",
  "What does this program print?\n\nplace = \"jamaica\"\nprint(\"J\" in place, \"m\" in place)", "False True", ["True True", "True False", "False False"],
  "Membership with in is case-sensitive. A capital J is not in the lowercase word, but m is.",
  c='place = "jamaica"\nprint("J" in place, "m" in place)')
q(U, "Janelle tries to correct a typo in a name by changing its first letter directly.\n\nname = \"Janelle\"\nname[0] = \"K\"",
  "What happens when this runs?", "A TypeError, because strings are immutable", ["name becomes Kanelle", "name becomes K", "A NameError, because name is not defined"],
  "Strings cannot be changed one character at a time. To change the value, assign a whole new string to the variable.",
  c='name = "Janelle"\nname[0] = "K"', err=True)
q(U, "A team is choosing variable names for a student records program.",
  "Which is a valid Python variable name?", "average_grade", ["2students", "student grade", "if"],
  "Names may use letters, digits and underscores but cannot start with a digit, contain spaces, or be a keyword such as if.")
q(U, "A tax program in Kingston uses the General Consumption Tax rate of 15 percent, which should never change while the program runs.",
  "How should the programmer show that this value is a constant?", "Name it in capitals, for example GCT_RATE = 0.15", ["Put it in quotation marks, for example gct = \"0.15\"", "Use the keyword const before the name", "Write it as gct == 0.15"],
  "Python has no const keyword; by convention a name in all capitals tells other programmers the value should not be changed.")
q(U, "Rayon tests how Python treats different values as True or False.",
  "What does this program print?\n\nprint(bool(\"0\"), bool(0))", "True False", ["False False", "True True", "False True"],
  "Any non-empty string, even \"0\", is True. The number zero is False.",
  c='print(bool("0"), bool(0))')
q(U, "A profile page joins text and a number to show a student's age.\n\nage = 25\nprint(\"Age is \" + age)",
  "Which change fixes the TypeError?", "print(\"Age is \" + str(age))", ["print(\"Age is \" + int(age))", "print(\"Age is \" + \"age\")", "print(\"Age is \" - age)"],
  "You cannot join a string and an int with +. str() converts the number to text first; quoting \"age\" would print the word age, not 25.",
  verify=[('age = 25\nprint("Age is " + str(age))', 'Age is 25')])
q(U, "A course code generator takes the first four letters of the word Programming.",
  "What does this program print?\n\nphrase = \"Programming\"\nprint(phrase[0:4])", "Prog", ["Progr", "rogr", "Pro"],
  "A slice from 0 to 4 includes indexes 0, 1, 2 and 3 and stops before 4, giving four characters.",
  c='phrase = "Programming"\nprint(phrase[0:4])')
q(U, "A parish label printer in St. Ann needs town names in capital letters.",
  "What does this program print?\n\ntown = \"ocho rios\"\nprint(town.upper())", "OCHO RIOS", ["Ocho Rios", "ocho rios", "OCHO rios"],
  "The upper() method returns a copy of the string with every letter in capitals.",
  c='town = "ocho rios"\nprint(town.upper())')
q(U, "A market stall receives an order line separated by commas.",
  "What does this program print?\n\norder = \"ackee,saltfish,breadfruit\"\nprint(order.split(\",\"))", "['ackee', 'saltfish', 'breadfruit']", ["ackee saltfish breadfruit", "('ackee', 'saltfish', 'breadfruit')", "['ackee,saltfish,breadfruit']"],
  "split() breaks a string at each separator and returns a list of the pieces.",
  c='order = "ackee,saltfish,breadfruit"\nprint(order.split(","))')
q(U, "Okeno evaluates a combined condition in his logic revision.",
  "What does this program print?\n\ncheck = (5 > 2) and (10 < 5)\nprint(check)", "False", ["True", "5", "None"],
  "and is True only if both sides are True. 5 > 2 is True but 10 < 5 is False, so the result is False.",
  c="check = (5 > 2) and (10 < 5)\nprint(check)")
q(U, "A sensor reading of 7 is tested with two Boolean expressions.",
  "What does this program print?\n\nx = 7\nprint(x > 5 or x < 0, not x > 5)", "True False", ["True True", "False False", "False True"],
  "x > 5 is True, so the or expression is True. not reverses x > 5, giving False.",
  c="x = 7\nprint(x > 5 or x < 0, not x > 5)")
q(U, "A tuck shop counter updates its sales count several times.",
  "What does this program print?\n\ncount = 5\ncount = count + 1\ncount = count * 2\nprint(count)", "12", ["11", "6", "10"],
  "count becomes 6 after the first update and then 6 times 2 is 12. Each line uses the current value of count.",
  c="count = 5\ncount = count + 1\ncount = count * 2\nprint(count)")
q(U, "Two queue numbers need to be exchanged in a clinic booking program.",
  "What does this program print?\n\na = 10\nb = 20\na, b = b, a\nprint(a, b)", "20 10", ["10 20", "20 20", "10 10"],
  "Multiple assignment evaluates the right side first, then assigns, so the two values swap without a temporary variable.",
  c="a = 10\nb = 20\na, b = b, a\nprint(a, b)")
q(U, "A juice bar converts a typed price into a number and doubles it.",
  "What does this program print?\n\nprice = float(\"2.50\")\nprint(price * 2)", "5.0", ["5", "2.502.50", "5.00"],
  "float() turns the text into the number 2.5, and doubling a float gives the float 5.0. Python does not keep trailing zeros.",
  c='price = float("2.50")\nprint(price * 2)')
q(U, "A science lab reports a value of pi to two decimal places.",
  "What does this program print?\n\npi_val = 3.14159\nprint(f\"Pi: {pi_val:.2f}\")", "Pi: 3.14", ["Pi: 3.15", "Pi: 3.1", "Pi: 3.14159"],
  "The :.2f format shows two digits after the decimal point, rounding 3.14159 to 3.14.",
  c='pi_val = 3.14159\nprint(f"Pi: {pi_val:.2f}")')
q(U, "Shamar's code has the lines grade = 60 and print(grade == 60).",
  "Which statement about these two lines is correct?", "= stores 60 in grade, and == checks whether grade equals 60", ["Both lines store 60 in grade", "== stores the value, and = compares it", "Both lines compare grade with 60"],
  "A single equals sign is assignment. The double equals sign is the comparison operator and produces True or False.")
q(U, "A form field stores the word True typed by a user, while another stores the Boolean value directly.",
  "What does this program print?\n\na = \"True\"\nb = True\nprint(type(a), type(b))", "<class 'str'> <class 'bool'>", ["<class 'bool'> <class 'bool'>", "<class 'str'> <class 'str'>", "<class 'bool'> <class 'str'>"],
  "Anything in quotes is a string, even the word True. The Boolean True has no quotation marks.",
  c='a = "True"\nb = True\nprint(type(a), type(b))')
q(U, "A ticket kiosk repeats a digit to build a code.",
  "What does this program print?\n\ncode = \"5\" * 3\nprint(code)", "555", ["15", "5 5 5", "53"],
  "Because \"5\" is a string, * repeats it three times. With the number 5 the result would be 15.",
  c='code = "5" * 3\nprint(code)')
q(U, "A bank statement shows a loss stored as a negative value, and the program needs its size.",
  "What does this program print?\n\nloss = -10.5\nprint(abs(loss))", "10.5", ["-10.5", "10", "-10"],
  "abs() returns the absolute value, the distance from zero without the sign, and keeps the float type.",
  c="loss = -10.5\nprint(abs(loss))")
q(U, "A points tracker uses shortcut assignment operators.",
  "What does this program print?\n\npoints = 10\npoints += 5\npoints *= 2\nprint(points)", "30", ["25", "20", "15"],
  "+= 5 makes points 15, then *= 2 doubles it to 30.",
  c="points = 10\npoints += 5\npoints *= 2\nprint(points)")
