Q = []
def q(t, s, question, a, w, e, c=None, inp=None, err=False, verify=None):
    Q.append(dict(t=t, s=s, q=question, a=a, w=w, e=e, c=c, inp=inp, err=err, verify=verify))

# ---------------- UNIT 1 ----------------
U = "u1"
q(U, "Marlon is drawing a flowchart for a canteen app at his college in Mandeville. One step asks whether the customer has enough money before the sale goes through.",
  "Which flowchart symbol should he use for that step?", "Diamond", ["Rectangle", "Oval", "Parallelogram"],
  "A yes-or-no question is a decision, and decisions use the diamond. The rectangle is for a process step such as a calculation.")
q(U, "Tanisha's flowchart for a rectangle-area program must show the step where the user types in the length and the width.",
  "Which symbol represents that input step?", "Parallelogram", ["Diamond", "Rectangle", "Oval"],
  "Input and output steps use the parallelogram. The rectangle is reserved for processing such as area equals length times width.")
q(U, "A lecturer at a Kingston college reviews a student's flowchart and notices the START and STOP labels are drawn in rectangles.",
  "Which symbol should START and STOP use?", "Oval (terminator)", ["Diamond (decision)", "Parallelogram (input/output)", "Arrow (flow line)"],
  "Start and stop are terminators, drawn as ovals. Arrows only show the direction of flow between symbols.")
q(U, "In a flowchart for a student average program, Kemar must show the step that adds three marks and divides the total by 3.",
  "Which symbol fits this step?", "Rectangle", ["Parallelogram", "Diamond", "Oval"],
  "Calculations are processing steps and use the rectangle. The parallelogram is only for reading input or displaying output.")
q(U, "A Spanish Town grocery wants a program that reads the prices of three items, adds them, and shows the bill. Andre is writing the IPO chart before coding.",
  "Which item belongs in the Processing row?", "Adding the three prices together", ["The three item prices", "The total bill shown on screen", "The cashier who types the prices"],
  "Processing is the work the program does with the input. The prices are the input and the displayed total is the output.")
q(U, "Shanice wrote an algorithm whose last step says 'Go back to step 2' with no condition, so the steps repeat forever and never reach Stop.",
  "Which characteristic of a good algorithm does this break?", "Finiteness: it must end after a limited number of steps", ["Input: it must accept at least one value", "Readability: it must use simple words", "Generality: it must work for many problems"],
  "An algorithm must terminate after a finite number of steps. Repeating forever with no exit breaks finiteness, even if each step is clear.")
q(U, "Javier tests the difference between text and numbers during his first lab at a Montego Bay college.",
  "What does this program print?\n\nprint(\"10 + 25\")\nprint(10 + 25)", "10 + 25 | 35", ["35 | 35", "10 + 25 | 10 + 25", "35 | 10 + 25"],
  "Text in quotation marks is printed exactly as written, while the unquoted expression is calculated first. So the first line shows the text and the second shows 35.",
  c='print("10 + 25")\nprint(10 + 25)')
q(U, "A student calculator in Ocho Rios asks for two numbers. The user types 12 and then 8.",
  "What does the program print?\n\na = input(\"First number: \")\nb = input(\"Second number: \")\nprint(a + b)", "128", ["20", "20.0", "12 8"],
  "input() returns text, so a + b joins the two strings into 128. Converting with int() or float() would be needed to get 20.",
  c='a = input("First number: ")\nb = input("Second number: ")\nprint(a + b)', inp=["12", "8"])
q(U, "Rushane's program crashes with a TypeError on the second line when the user enters 19.\n\nage = input(\"Enter your age: \")\nprint(age + 1)",
  "Which change fixes the program?", "age = int(input(\"Enter your age: \"))", ["print(age + \"1\")", "age = input(int(\"Enter your age: \"))", "print(int(age) + \"1\")"],
  "Wrapping input() in int() converts the typed text to a whole number before adding 1. Putting int() inside input() tries to convert the prompt itself and fails.")
q(U, "Kadian wants to leave a note in her garden-area program explaining what the formula does, without Python trying to run the note.",
  "Which line is a valid Python comment?", "# Calculate the area of the school garden", ["// Calculate the area of the school garden", "/* Calculate the area of the school garden */", "<!-- Calculate the area of the school garden -->"],
  "Python comments begin with the hash symbol. The double slash and slash-star forms belong to languages such as Java and C.")
q(U, "Damion displays a student's name using print with a comma between the label and the variable.",
  "What does this program print?\n\nname = \"Andre\"\nprint(\"Name:\", name)", "Name: Andre", ["Name:Andre", "Name: name", "\"Name:\" Andre"],
  "print() places one space between values separated by commas. The variable name is replaced by its stored value, Andre.",
  c='name = "Andre"\nprint("Name:", name)')
q(U, "Tyrese typed Print(\"Hello\") in his first program and Python reported that the name Print is not defined.",
  "What is the best explanation?", "Python is case-sensitive, so Print is not the built-in print function", ["The text Hello needs single quotes instead of double quotes", "Print only works after an input() statement", "The line needs a semicolon at the end"],
  "Python treats Print and print as different names. Only lowercase print is the built-in output function, so the capital P causes a NameError.")
q(U, "Alicia wrote print(Hello) intending to display the word Hello, but the program stops with an error.",
  "Which error does Python raise?", "NameError, because Hello without quotes is treated as a variable name", ["SyntaxError, because print needs a colon", "TypeError, because Hello is a number", "No error; it prints Hello"],
  "Without quotation marks Python looks for a variable called Hello, which does not exist. Text must be enclosed in quotes to be a string.",
  c='print(Hello)', err=True)
q(U, "A student wrote this and Python refused to run it.\n\nage = 19\nif age >= 18:\nprint(\"You are an adult\")",
  "Which error will Python report?", "IndentationError, because the print line must be indented under the if", ["NameError, because age is not defined", "TypeError, because 19 is a number", "ValueError, because 18 is too small"],
  "Python uses indentation to mark which statements belong to the if block. A statement after the colon that is not indented triggers an IndentationError.")
q(U, "In class pseudocode, the lecturer wrote: sum ← first + second.",
  "What does the arrow mean in this pseudocode line?", "Store the result of first + second in sum", ["Check whether sum is greater than first + second", "Print sum on the screen", "Read sum from the keyboard"],
  "The left arrow in pseudocode means assignment, like the equals sign in Python. It does not compare or display anything.")
q(U, "For the past-paper question 'find the largest of three numbers', Brianna's algorithm reads a, b and c and then sets largest to a.",
  "What is the correct next step?", "If b is greater than largest, set largest to b", ["Display largest and stop", "Set largest to c without comparing", "Add a, b and c and divide by 3"],
  "Each remaining number must be compared with the current largest and replace it when bigger. Displaying immediately would always print a, even when b or c is larger.")
q(U, "A weather display in Kingston converts a Celsius reading into Fahrenheit.",
  "What does this program print?\n\ncelsius = 30\nfahrenheit = (celsius * 9/5) + 32\nprint(fahrenheit)", "86.0", ["86", "54.0", "86.5"],
  "30 times 9 divided by 5 is 54.0, a float because of the division, and adding 32 gives 86.0. The decimal point appears because the / operator always produces a float.",
  c='celsius = 30\nfahrenheit = (celsius * 9/5) + 32\nprint(fahrenheit)')
q(U, "A bus company in May Pen packs 29 passengers into minibuses that each hold 5 people.",
  "What does this program print?\n\nnumber = 29\nprint(number // 5, number % 5)", "5 4", ["5.8 4", "4 5", "6 4"],
  "Floor division // gives the whole number of full buses, 5, and modulus % gives the 4 passengers left over.",
  c='number = 29\nprint(number // 5, number % 5)')
q(U, "A study timer app converts 135 minutes into hours and minutes.",
  "What does this program print?\n\nminutes = 135\nprint(minutes // 60, \"h\", minutes % 60, \"m\")", "2 h 15 m", ["2.25 h 15 m", "2 h 75 m", "135 h 0 m"],
  "135 floor-divided by 60 is 2 whole hours and the remainder is 15 minutes. print() separates each value with a space.",
  c='minutes = 135\nprint(minutes // 60, "h", minutes % 60, "m")')
q(U, "Andre's report card program must show his average of 245 divided by 3 to two decimal places.",
  "What does this program print?\n\naverage = 245 / 3\nprint(f\"Average: {average:.2f}\")", "Average: 81.67", ["Average: 81.66", "Average: 81.666666666666", "Average: 82"],
  "The format :.2f rounds the value to two decimal places, so 81.666 becomes 81.67. It changes only how the number is displayed.",
  c='average = 245 / 3\nprint(f"Average: {average:.2f}")')
q(U, "Kimberly forgot something in her report line and the output looks wrong.\n\nname = \"Aaliyah Brown\"\nprint(\"Student: {name}\")",
  "What is printed?", "Student: {name}", ["Student: Aaliyah Brown", "Student: name", "An error message"],
  "Without the letter f before the quote, the braces are ordinary text and are printed exactly as typed. Adding f would insert Aaliyah Brown.",
  c='name = "Aaliyah Brown"\nprint("Student: {name}")')
q(U, "Devon wants one print statement to show a heading and a name on separate lines.",
  "What does this program print?\n\nprint(\"STUDENT REPORT\\nName: Devon\")", "STUDENT REPORT | Name: Devon", ["STUDENT REPORT\\nName: Devon", "STUDENT REPORT Name: Devon", "STUDENT REPORT/nName: Devon"],
  "The backslash n escape sequence starts a new line inside the string. It is not displayed as characters.",
  c='print("STUDENT REPORT\\nName: Devon")')
q(U, "In a Student Information program, the lecturer placed print() with nothing inside the brackets just before the heading line.",
  "What does that empty print() do?", "It prints a blank line", ["It prints the word None", "It causes a SyntaxError", "It repeats the previous line"],
  "Calling print() with no arguments outputs just a newline, giving a blank line that separates the prompts from the report.")
q(U, "A first-year student asks why Python is called a high-level language when the computer only understands binary.",
  "Which statement is correct?", "Python statements are closer to human language and are translated for the computer", ["Python code is written directly in binary instructions", "High-level means Python only runs on powerful computers", "High-level means Python cannot be used for beginners"],
  "High-level languages let programmers write readable statements without writing machine instructions by hand. The interpreter handles the translation.")
q(U, "Jada traces this program line by line, remembering that Python runs instructions in sequence.",
  "What does this program print?\n\na = 5\na = a + 2\nprint(a)\na = 10", "7", ["10", "5", "17"],
  "Statements run from top to bottom. When print runs, a has become 7; the later change to 10 happens after the output.",
  c='a = 5\na = a + 2\nprint(a)\na = 10')
q(U, "Rohan's program runs but shows the wrong total, and he wants to find the problem the way the course recommends.",
  "Which debugging habit should he use first?", "Test with known values and check each calculation against the expected output", ["Delete the program and start again", "Add more print statements with random text", "Change all int() calls to float()"],
  "The course advises using known values, reading the error or output carefully, and checking the smallest part of the program that may be wrong.")
q(U, "At the Python shell, the prompt shows three greater-than signs. Nadia types 2 + 3 and presses Enter.",
  "What does the interactive shell display?", "5", ["2 + 3", "Nothing until print() is used", "A SyntaxError"],
  "The interactive shell evaluates an expression and shows its value straight away. In a saved script, print() would be needed to see it.")
q(U, "Odane wants to save his rectangle program so he can run it again later as a Python script.",
  "Which file name is correct for a Python script?", "garden_area.py", ["garden_area.txt", "garden area.py", "garden_area.python"],
  "Python scripts use the .py extension. A space in the file name causes trouble when running it and .txt is not recognised as a script.")
q(U, "The notes show a total of a float and an integer. Sherece checks what Python really prints.",
  "What does this program print?\n\na = 15.1\nb = 25\nprint(\"Total:\", a + b)", "Total: 40.1", ["Total: 40", "Total: 40.0", "Total: 15.125"],
  "Adding a float and an int gives a float, and 15.1 plus 25 is 40.1. The decimal part is not dropped.",
  c='a = 15.1\nb = 25\nprint("Total:", a + b)')
q(U, "Kemar's average program prints 180.0 instead of 80.0 for marks 70, 80 and 90.\n\naverage = m1 + m2 + m3 / 3",
  "Which line fixes the bug?", "average = (m1 + m2 + m3) / 3", ["average = m1 + m2 + (m3 / 3)", "average = m1 + m2 + m3 // 3", "average = (m1 + m2 + m3) * 3"],
  "Division happens before addition, so only m3 was divided by 3. Brackets force the three marks to be added first.",
  verify=[('m1, m2, m3 = 70, 80, 90\naverage = m1 + m2 + m3 / 3\nprint(average)', '180.0'), ('m1, m2, m3 = 70, 80, 90\naverage = (m1 + m2 + m3) / 3\nprint(average)', '80.0')])
