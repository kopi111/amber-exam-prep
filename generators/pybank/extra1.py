EX = {}
def x(n, walk, code=None, q=None, s=None, expect=None, inp=None, norun=None):
    EX[n] = dict(walk=walk, code=code, q=q, s=s, expect=expect, inp=inp, norun=norun)

# ---------- UNIT 1 ----------
x(1, ["The first line stores the customer's money, two hundred dollars, and the second stores the price.",
      "The if line asks a yes or no question: is money greater than or equal to price?",
      "In a flowchart, that question is drawn as a diamond with a Yes arrow and a No arrow.",
      "Here two hundred is not at least two hundred and fifty, so the No path runs and Not enough money is printed."],
  code='money = 200\nprice = 250\nif money >= price:\n    print("Sale complete")\nelse:\n    print("Not enough money")')
x(2, ["The first two lines use input to read the length and the width typed by the user, here twelve and eight.",
      "In a flowchart, reading these values is drawn as a parallelogram, the input and output shape.",
      "The third line multiplies them, which is a process step drawn as a rectangle.",
      "The print line shows Area equals ninety six point zero, another parallelogram step."],
  code='length = float(input("Enter length: "))\nwidth = float(input("Enter width: "))\narea = length * width\nprint("Area =", area)', inp=["12", "8"],
  q="Which flowchart symbol represents the step where the length and width are typed in?")
x(3, ["This program matches a flowchart that begins at START and finishes at STOP.",
      "The two assignments and the multiplication are process steps, drawn as rectangles.",
      "The print line is an output step, drawn as a parallelogram.",
      "The START and STOP terminators around the whole program are drawn as ovals."],
  code='length = 12\nwidth = 5\narea = length * width\nprint("Area:", area)')
x(4, ["The first line stores the three marks: seventy, eighty and ninety.",
      "The second line adds the marks and divides by three. This calculation is the process step, drawn as a rectangle.",
      "The last line displays Average colon eighty point zero, which is an output step drawn as a parallelogram."],
  code='m1, m2, m3 = 70, 80, 90\naverage = (m1 + m2 + m3) / 3\nprint("Average:", average)')
x(5, ["The three price lines are the input: two fifty, one seventy five and three hundred.",
      "The total line adds the prices together. That addition is the processing.",
      "The print line shows Total bill seven hundred and twenty five, which is the output."],
  code='price1 = 250\nprice2 = 175\nprice3 = 300\ntotal = price1 + price2 + price3\nprint("Total bill:", total)')
x(6, ["This corrected version uses a counter that starts at zero.",
      "The while line repeats only while count is less than three, and count goes up by one on every pass.",
      "After three passes the condition becomes False, the loop ends, and Stop is printed.",
      "Shanice's version had no such exit, so it never finished, which breaks finiteness."],
  code='count = 0\nwhile count < 3:\n    print("Read a mark")\n    count = count + 1\nprint("Stop")',
  s="Shanice wrote an algorithm whose last step says 'Go back to step 2' with no condition, so the steps repeat forever and never reach Stop. Her lecturer shows a corrected Python version.")
x(7, ["The first print has quotation marks around ten plus twenty five, so it is a string and is shown exactly as typed.",
      "The second print has no quotation marks, so Python first calculates ten plus twenty five, which is thirty five.",
      "Each print starts a new line, so the output is the text on one line and thirty five on the next."])
x(8, ["The first input line waits for the user and stores the text one two in a.",
      "The second input line stores the text eight in b.",
      "Because both values are strings, the plus sign joins them instead of adding.",
      "So the program prints one two eight, written as one hundred and twenty eight."])
x(9, ["The first line reads the age, but input always gives back text, so age holds the string one nine.",
      "The second line tries to add the number one to that string.",
      "Python cannot add a string and an integer, so it stops with a TypeError.",
      "Wrapping the input call in int turns the text into the number nineteen, and then age plus one gives twenty."],
  expect="TypeError", inp=["19"])
x(10, ["These four lines calculate and print the area of a garden that is twelve by eight.",
       "A comment above them would explain the purpose of the code to a human reader.",
       "In Python a comment starts with the hash symbol, and Python ignores the rest of that line.",
       "Double slashes and slash star are comment styles from other languages and would cause an error here."],
  code='length = 12\nwidth = 8\narea = length * width\nprint("Area =", area)',
  q="Which line is a valid Python comment to put above this code?")
x(11, ["The first line stores the text Andre in the variable name.",
       "The print line has two values separated by a comma: the label Name colon and the variable.",
       "print puts one space between the values and replaces name with its value, so it shows Name colon space Andre."])
x(12, ["The only line calls Print with a capital P.",
       "Python is case-sensitive, so it looks for something called Print, which does not exist.",
       "It stops with a NameError. Changing it to lowercase print fixes the program."],
  code='Print("Hello")', expect="NameError")
x(13, ["The line passes Hello to print without quotation marks.",
       "Without quotes Python treats Hello as the name of a variable.",
       "No variable called Hello was created, so Python raises a NameError. Writing it in quotes makes it a string."])
x(14, ["The first line stores nineteen in age.",
       "The if line ends with a colon, so Python expects the next line to be indented.",
       "The print line starts at the left edge, so Python cannot tell it belongs to the if.",
       "Python refuses to run the program and reports an IndentationError."],
  expect="IndentationError")
x(15, ["This is the Python version of the pseudocode line sum gets first plus second.",
       "first and second are given the values five and seven.",
       "The third line adds them and stores twelve in sum value, which is what the left arrow means in pseudocode.",
       "The print line shows twelve."],
  code='first = 5\nsecond = 7\nsum_value = first + second\nprint(sum_value)')
x(16, ["The first line stores four, nine and seven in a, b and c.",
       "largest starts as a, which is four.",
       "Nothing has compared b or c yet, so printing now would show four, which is wrong.",
       "The next step must ask whether b is greater than largest, and if so store b in largest."],
  code='a, b, c = 4, 9, 7\nlargest = a\n# next step goes here\nprint(largest)',
  q="This partial program prints 4, which is wrong. What is the correct next step?")
x(17, ["celsius is set to thirty.",
       "Thirty times nine is two hundred and seventy, and dividing by five gives fifty four point zero, a float because of the single slash.",
       "Adding thirty two gives eighty six point zero, which is printed."])
x(18, ["number is set to twenty nine.",
       "Twenty nine double slash five is floor division, which gives the whole number five.",
       "Twenty nine percent five is the remainder, four.",
       "print shows both values with a space between them: five four."])
x(19, ["minutes is set to one hundred and thirty five.",
       "One thirty five double slash sixty gives two whole hours.",
       "One thirty five percent sixty gives the fifteen minutes left over.",
       "print joins all four values with spaces, so it shows two h fifteen m."])
x(20, ["The first line divides two hundred and forty five by three, giving eighty one point six six six and so on.",
       "The f-string puts the average inside curly braces with colon point two f.",
       "That format rounds the display to two decimal places, so the output is Average colon eighty one point six seven."])
x(21, ["The first line stores Aaliyah Brown in name.",
       "The print line has curly braces but no letter f before the opening quote.",
       "Without the f, Python treats the braces as normal characters, so it prints Student colon, then name in curly braces, exactly as typed."])
x(22, ["There is a single print statement with one string.",
       "Inside the string, backslash n is the newline escape sequence.",
       "Python prints STUDENT REPORT, moves to a new line at the backslash n, and then prints Name colon Devon."])
x(23, ["The first print shows Name colon Shanice.",
       "The second line is print with empty brackets, which outputs nothing but a newline.",
       "So there is a blank line before Age colon nineteen is printed."],
  code='print("Name: Shanice")\nprint()\nprint("Age: 19")')
x(24, ["This one readable line is a complete Python program.",
       "You do not need to write any binary or machine instructions yourself.",
       "The Python interpreter translates the statement for the computer, which is why Python is called a high-level language."],
  code='print("Hello, Jamaica!")')
x(25, ["a starts as five.",
       "The second line adds two, so a becomes seven.",
       "The print runs next and shows seven.",
       "Only after printing is a changed to ten, so that change never appears in the output."])
x(26, ["The program uses known test values: two fifty, one seventy five and three hundred.",
       "Working it out by hand, the correct total should be seven hundred and twenty five.",
       "The program prints seven twenty five, so the calculation is confirmed. If the numbers did not match, Rohan would know the bug is in the total line."],
  code='price1 = 250\nprice2 = 175\nprice3 = 300\ntotal = price1 + price2 + price3\nprint("Total:", total)')
x(27, ["In a saved script, this print statement is needed to show the result of two plus three.",
       "At the interactive shell, shown by three greater-than signs, you can type just two plus three.",
       "The shell evaluates the expression and displays five straight away, without print."],
  code='print(2 + 3)')
x(28, ["This is the rectangle program Odane wants to keep.",
       "Saved as a script, it can be run again at any time.",
       "Python script files end with dot p y, and using an underscore instead of a space keeps the file name easy to run."],
  code='length = 10\nwidth = 6\narea = length * width\nprint("Area:", area)')
x(29, ["a holds fifteen point one, a float, and b holds twenty five, an integer.",
       "Adding a float and an integer gives a float, so a plus b is forty point one.",
       "print shows Total colon forty point one. The decimal part is not dropped."])
x(30, ["The first line stores seventy, eighty and ninety in m1, m2 and m3.",
       "In the second line, division happens before addition, so only m3 is divided by three, giving thirty.",
       "Seventy plus eighty plus thirty is one hundred and eighty, so the program prints one eighty point zero.",
       "Putting brackets around the three marks makes Python add them first and then divide, giving eighty point zero."],
  code='m1, m2, m3 = 70, 80, 90\naverage = m1 + m2 + m3 / 3\nprint(average)',
  s="Kemar's average program prints 180.0 instead of 80.0 for marks 70, 80 and 90.")

# ---------- UNIT 2 ----------
x(31, ["height is assigned nineteen point zero, which is written with a decimal point.",
       "type of height asks Python what kind of value it is.",
       "Any number with a decimal point is a float, so Python prints class float."])
x(32, ["x and y are both strings, seven and three, because they are in quotation marks.",
       "x plus y joins the strings to give seven three.",
       "int of x plus int of y converts them to numbers first, so seven plus three gives ten.",
       "print shows both results: seventy three, then ten."])
x(33, ["price holds nine point nine nine.",
       "int of price converts the float to an integer by cutting off the decimal part.",
       "It does not round up, so the output is nine."])
x(34, ["total is ten and parts is four.",
       "Ten divided by four with a single slash is true division, giving two point five.",
       "Ten double slash four is floor division, which keeps only the whole part, two.",
       "print shows two point five and two."])
x(35, ["Seventeen divided by five is three groups with some left over.",
       "The percent sign is the modulus operator, which gives that remainder.",
       "Three times five is fifteen, and seventeen minus fifteen is two, so it prints two."])
x(36, ["base is two and exponent is five.",
       "The double star means raise to the power.",
       "Two times two times two times two times two is thirty two, which is printed."])
x(37, ["The expression mixes plus and times.",
       "Multiplication is done first, so three times four is twelve.",
       "Then two plus twelve gives fourteen, which is printed."])
x(38, ["symbol holds the string a b.",
       "The star operator with a string repeats it, here three times.",
       "No spaces are added, so the output is a b a b a b."])
x(39, ["word holds JAMAICA, with indexes zero to six.",
       "word of two is the third letter, M, because counting starts at zero.",
       "word of minus two counts from the end: minus one is A, minus two is C.",
       "print shows M and C separated by a space."])
x(40, ["message holds the words Good morning.",
       "len counts every character: four letters in Good, one space, and seven letters in morning.",
       "Four plus one plus seven is twelve, which is printed."])
x(41, ["place holds jamaica in lowercase letters.",
       "Capital J in place checks for an uppercase J, which is not there, so it gives False.",
       "Lowercase m in place is found, so it gives True.",
       "print shows False True."])
x(42, ["The first line stores Janelle in name.",
       "The second line tries to replace the character at index zero with K.",
       "Strings are immutable, which means they cannot be changed in place, so Python raises a TypeError.",
       "The fix is to assign a whole new string, such as Kanelle, to name."])
x(43, ["Both names in this program follow the rules: lowercase words, joined by underscores, starting with a letter.",
       "The program stores Aaliyah and fifty eight and prints them.",
       "A valid name must not start with a digit, contain a space, or be a keyword such as if."],
  code='student_name = "Aaliyah"\nattendance_percentage = 58\nprint(student_name, attendance_percentage)',
  q="Which other name follows the same rules and is a valid Python variable name?")
x(44, ["This program works out the tax on a price of one thousand dollars.",
       "The tax rate zero point one five is typed directly into the calculation, so its meaning is hidden.",
       "It prints one thousand one hundred and fifty point zero.",
       "Storing the rate in a name written in capitals, such as G C T underscore RATE, shows other programmers it is a constant that should not change."],
  code='price = 1000\ntax = price * 0.15\nprint(price + tax)',
  q="The 0.15 should be stored as a named constant. How should the programmer show that it is a constant?")
x(45, ["bool of the string zero checks whether the string is empty.",
       "It is not empty, it contains one character, so the result is True.",
       "bool of the number zero gives False, because zero counts as false.",
       "print shows True False."])
x(46, ["age holds the integer twenty five.",
       "The print line tries to join the string Age is with the integer using plus.",
       "Python cannot join text and a number, so it raises a TypeError.",
       "str of age turns twenty five into text, and then the join works."],
  expect="TypeError")
x(47, ["phrase holds Programming.",
       "The slice zero to four starts at index zero and stops just before index four.",
       "It takes P, r, o and g, so the output is Prog."])
x(48, ["town holds ocho rios in lowercase.",
       "The upper method returns a copy with every letter in capitals.",
       "So it prints OCHO RIOS."])
x(49, ["order holds three foods separated by commas.",
       "split with a comma cuts the string at each comma.",
       "It returns a list of three strings, ackee, saltfish and breadfruit, which is printed with square brackets."])
x(50, ["Five greater than two is True.",
       "Ten less than five is False.",
       "and needs both sides to be True, so True and False gives False, which is stored in check and printed."])
x(51, ["x is seven.",
       "x greater than five is True, so the or expression is True whatever the second part is.",
       "not x greater than five reverses True to False.",
       "print shows True False."])
x(52, ["count starts at five.",
       "count equals count plus one makes it six.",
       "count equals count times two makes it twelve, which is printed."])
x(53, ["a is ten and b is twenty.",
       "The line a comma b equals b comma a works out the right side first, giving twenty and ten.",
       "Those values are then stored in a and b, so they swap.",
       "print shows twenty ten."])
x(54, ["float of the text two point five zero gives the number two point five.",
       "Multiplying by two gives five point zero, still a float.",
       "Python shows it as five point zero, without extra zeros."])
x(55, ["pi val holds three point one four one five nine.",
       "In the f-string, colon point two f shows the value with two decimal places.",
       "So it prints Pi colon three point one four."])
x(56, ["The first line uses one equals sign, which stores sixty in grade.",
       "The second line uses a double equals sign, which compares grade with sixty.",
       "Because grade is sixty, the comparison gives True, and True is printed."],
  code='grade = 60\nprint(grade == 60)',
  s="Shamar's code below has an assignment line and a comparison line.")
x(57, ["a holds the word True inside quotation marks, so it is a string.",
       "b holds True without quotation marks, so it is a Boolean.",
       "type shows class str for a and class bool for b."])
x(58, ["The five is in quotation marks, so it is a string.",
       "The star operator repeats the string three times.",
       "code becomes five five five, which is printed."])
x(59, ["loss holds minus ten point five.",
       "abs gives the absolute value, the distance from zero, which is never negative.",
       "So it prints ten point five."])
x(60, ["points starts at ten.",
       "plus equals five adds five, so points becomes fifteen.",
       "times equals two doubles it, so points becomes thirty, which is printed."])
