# ---------------- UNIT 3 ----------------
U = "u3"
q(U, "A college grading tool classifies marks into letter grades. A student scores 75.",
  "What does this program print?\n\nmark = 75\nif mark >= 80:\n    print(\"Grade A\")\nelif mark >= 70:\n    print(\"Grade B\")\nelse:\n    print(\"Grade C\")", "Grade B", ["Grade A", "Grade B | Grade C", "Grade C"],
  "75 >= 80 is False, 75 >= 70 is True, so Grade B prints and the rest of the chain is skipped. Only one block in an if-elif-else chain runs.",
  c='mark = 75\nif mark >= 80:\n    print("Grade A")\nelif mark >= 70:\n    print("Grade B")\nelse:\n    print("Grade C")')
q(U, "Nicole's grading code gives a student with 85 a D.\n\nif mark >= 50:\n    print(\"D\")\nelif mark >= 80:\n    print(\"A\")",
  "What is the best fix?", "Check the highest threshold first: test mark >= 80 before mark >= 50", ["Change elif to else", "Change >= to > in both lines", "Add a second if mark >= 50 at the end"],
  "85 already satisfies mark >= 50, so the chain stops at D. Ordering the conditions from highest to lowest lets each mark reach the right grade.",
  verify=[('mark = 85\nif mark >= 50:\n    print("D")\nelif mark >= 80:\n    print("A")', 'D')])
q(U, "A course result program uses a nested decision. The student scores 65.",
  "What does this program print?\n\nmark = 65\nif mark >= 50:\n    if mark >= 75:\n        print(\"Distinction\")\n    else:\n        print(\"Pass\")\nprint(\"Done\")", "Pass | Done", ["Distinction | Done", "Done", "Pass"],
  "65 >= 50 is True, so the inner test runs; 65 >= 75 is False, so the inner else prints Pass. Done is outside both ifs and always prints.",
  c='mark = 65\nif mark >= 50:\n    if mark >= 75:\n        print("Distinction")\n    else:\n        print("Pass")\nprint("Done")')
q(U, "The Smart Classroom Alert System checks Kimberly Chen, who has attendance 67 and grade 55.",
  "What does this program print?\n\natt, grade = 67, 55\nif att < 60 or grade < 50:\n    print(\"CRITICAL\")\nelif att < 75 or grade < 60:\n    print(\"WARNING\")\nelse:\n    print(\"SAFE\")", "WARNING", ["CRITICAL", "SAFE", "CRITICAL | WARNING"],
  "Neither 67 < 60 nor 55 < 50 is True, so she is not CRITICAL. 67 < 75 is True, so the WARNING branch runs.",
  c='att, grade = 67, 55\nif att < 60 or grade < 50:\n    print("CRITICAL")\nelif att < 75 or grade < 60:\n    print("WARNING")\nelse:\n    print("SAFE")')
q(U, "The same alert system now checks Devon Grant, who has attendance 88 and grade 62.",
  "What does this program print?\n\natt, grade = 88, 62\nif att < 60 or grade < 50:\n    print(\"CRITICAL\")\nelif att < 75 or grade < 60:\n    print(\"WARNING\")\nelse:\n    print(\"SAFE\")", "SAFE", ["WARNING", "CRITICAL", "Nothing is printed"],
  "88 and 62 fail every risk test: neither is below the CRITICAL or WARNING thresholds. So the else branch prints SAFE.",
  c='att, grade = 88, 62\nif att < 60 or grade < 50:\n    print("CRITICAL")\nelif att < 75 or grade < 60:\n    print("WARNING")\nelse:\n    print("SAFE")')
q(U, "A student wrote the alert rules with WARNING first. Aaliyah Brown has attendance 58 and grade 49.\n\nif att < 75 or grade < 60:\n    print(\"WARNING\")\nelif att < 60 or grade < 50:\n    print(\"CRITICAL\")",
  "What does the program print for Aaliyah, and why is it wrong?", "WARNING, because the broader rule is checked before CRITICAL", ["CRITICAL, because her values are the lowest", "WARNING | CRITICAL, because both conditions are True", "Nothing, because elif never runs"],
  "Her values satisfy the WARNING test first, so the chain stops there and CRITICAL is never reached. The more serious, narrower rule must be checked first.",
  verify=[('att, grade = 58, 49\nif att < 75 or grade < 60:\n    print("WARNING")\nelif att < 60 or grade < 50:\n    print("CRITICAL")', 'WARNING')])
q(U, "Kevin used two separate if statements instead of if-elif for a score of 90.",
  "What does this program print?\n\nscore = 90\nif score >= 50:\n    print(\"Pass\")\nif score >= 80:\n    print(\"Merit\")", "Pass | Merit", ["Pass", "Merit", "Merit | Pass"],
  "Separate if statements are each tested on their own, so both conditions are True and both lines print. With elif, only Pass would print.",
  c='score = 90\nif score >= 50:\n    print("Pass")\nif score >= 80:\n    print("Merit")')
q(U, "Sasha typed this line in her eligibility checker and Python reported invalid syntax.\n\nif age >= 18\n    print(\"Adult\")",
  "What is missing?", "A colon at the end of the if line", ["Brackets around age >= 18", "An else block", "A semicolon after print"],
  "Every if, elif and else line must end with a colon before its indented block. else is optional and brackets are not required.")
q(U, "A student wrote if score = 100: to check for a perfect score.",
  "Why does Python reject this line?", "= is assignment; a comparison needs ==", ["100 must be written as 100.0", "if cannot test numbers", "The colon should be a semicolon"],
  "Inside a condition you must compare with ==. A single = tries to assign and causes a SyntaxError.")
q(U, "A restricted-area gate at a Kingston data centre uses the not operator.",
  "What does this program print?\n\nis_banned = False\nallowed = not is_banned\nprint(\"Allowed:\", allowed)", "Allowed: True", ["Allowed: False", "Allowed: not False", "Allowed: None"],
  "not reverses a Boolean value, so not False is True.",
  c='is_banned = False\nallowed = not is_banned\nprint("Allowed:", allowed)')
q(U, "A programme admits students who are 18 or older with a passing mark, or who have special approval: (p and q) or r.",
  "What does this program print?\n\np = False\nq = True\nr = True\nprint((p and q) or r)", "True", ["False", "None", "p"],
  "p and q is False because p is False, but r is True, so False or True gives True.",
  c="p = False\nq = True\nr = True\nprint((p and q) or r)")
q(U, "Using the OR truth table from Discrete Mathematics, a student studies when entry with an ID card or passport is denied.",
  "When does p or q produce False?", "Only when p and q are both False", ["When exactly one of them is False", "When both are True", "Whenever p is False"],
  "Disjunction is True if at least one part is True. It is False only in the single row where both are False.")
q(U, "A driving eligibility rule says a person needs to be 18 or older and have a driver's licence (p and q).",
  "In the truth table for p and q, how many of the four rows give True?", "One", ["Two", "Three", "Four"],
  "Conjunction is True only when both p and q are True, which happens in one row out of four.")
q(U, "A temperature check for a server room runs with temp equal to 20.",
  "What does this program print?\n\ntemp = 20\nif temp > 30:\n    print(\"Too hot\")\nprint(\"Done\")", "Done", ["Too hot | Done", "Too hot", "Nothing is printed"],
  "The condition is False so the indented line is skipped. print(\"Done\") is not indented, so it runs regardless.",
  c='temp = 20\nif temp > 30:\n    print("Too hot")\nprint("Done")')
q(U, "A driving school checks a 17-year-old who already holds a learner's licence.",
  "What does this program print?\n\nage = 17\nhas_license = True\nif age >= 18 and has_license:\n    print(\"You can drive.\")\nelse:\n    print(\"You cannot drive.\")", "You cannot drive.", ["You can drive.", "You can drive. | You cannot drive.", "An error, because has_license is not a number"],
  "With and, both conditions must be True. age >= 18 is False, so the else block runs.",
  c='age = 17\nhas_license = True\nif age >= 18 and has_license:\n    print("You can drive.")\nelse:\n    print("You cannot drive.")')
q(U, "A raffle program in Montego Bay gives a prize to even ticket numbers.",
  "Which condition correctly tests that ticket is even?", "ticket % 2 == 0", ["ticket / 2 == 0", "ticket // 2 == 1", "ticket % 2 == 1"],
  "An even number leaves remainder 0 when divided by 2. Remainder 1 means odd, and ticket / 2 is only 0 when ticket is 0.")
q(U, "A survey asks 'Continue? (yes/no)'. Users type Yes, YES or yes, but only the lowercase answer is accepted.\n\nanswer = input(\"Continue? \")\nif answer == \"yes\":",
  "Which change makes all three spellings work?", "answer = input(\"Continue? \").lower()", ["if answer = \"yes\":", "if answer == \"Yes\" or \"YES\":", "answer = int(input(\"Continue? \"))"],
  "Calling lower() turns any capitals into lowercase before comparing, as the course notes do for yes and no questions.",
  verify=[('answer = "YES".lower()\nprint(answer == "yes")', 'True')])
q(U, "A voting check reads an age and compares it with 18, but crashes with a TypeError.\n\nage = input(\"Age: \")\nif age >= 18:\n    print(\"You can vote\")",
  "What is the cause?", "A TypeError, because input() returns a string, which cannot be compared with the int 18", ["A SyntaxError, because 18 must be written in quotes", "A NameError, because age is not defined", "A ValueError, because >= cannot be used with input"],
  "A string and an integer cannot be ordered with >=. Converting with int(input(...)) fixes it.",
  c='age = "20"\nif age >= 18:\n    print("You can vote")', err=True)
q(U, "An exam entry form must reject marks outside 0 to 100.",
  "Which condition is True only for a valid mark?", "0 <= mark <= 100", ["mark >= 0 or mark <= 100", "mark < 0 and mark > 100", "not (mark >= 0)"],
  "The chained comparison requires both limits to hold. Using or would accept every number, because every number is either at least 0 or at most 100.")
q(U, "The past paper asked for the largest of three numbers. Romario tests his solution with a = 4, b = 9, c = 7.",
  "What does this program print?\n\na, b, c = 4, 9, 7\nlargest = a\nif b > largest:\n    largest = b\nif c > largest:\n    largest = c\nprint(largest)", "9", ["7", "4", "20"],
  "largest starts as 4, becomes 9 because 9 > 4, and stays 9 because 7 is not greater than 9.",
  c="a, b, c = 4, 9, 7\nlargest = a\nif b > largest:\n    largest = b\nif c > largest:\n    largest = c\nprint(largest)")
q(U, "A nested check reads: if age >= 18: then inside it if has_id: print(\"Enter\").",
  "Which single condition makes the same decision?", "if age >= 18 and has_id:", ["if age >= 18 or has_id:", "if not age >= 18 and has_id:", "if age >= 18 == has_id:"],
  "The inner print only runs when both conditions are True, which is exactly what and expresses. or would admit someone with only one of them.")
q(U, "A supermarket in Half Way Tree gives 10 percent off bills of 5000 dollars or more.",
  "What does this program print?\n\ntotal = 6000\nif total >= 5000:\n    total = total - total * 10 / 100\nprint(total)", "5400.0", ["5400", "6000", "600.0"],
  "6000 qualifies, the discount is 600.0, and subtracting gives 5400.0. The division makes the result a float.",
  c="total = 6000\nif total >= 5000:\n    total = total - total * 10 / 100\nprint(total)")
q(U, "A weather app in Kingston labels the day based on the temperature of 30 degrees.",
  "What does this program print?\n\ntemp = 30\nif temp > 32:\n    print(\"Hot\")\nelif temp >= 25:\n    print(\"Warm\")\nelse:\n    print(\"Cool\")", "Warm", ["Hot", "Cool", "Warm | Cool"],
  "30 > 32 is False and 30 >= 25 is True, so Warm prints and the else is skipped.",
  c='temp = 30\nif temp > 32:\n    print("Hot")\nelif temp >= 25:\n    print("Warm")\nelse:\n    print("Cool")')
q(U, "A logic exercise combines not with and.",
  "What does this program print?\n\na = True\nb = False\nprint(not (a and b), not a and b)", "True False", ["False False", "True True", "False True"],
  "a and b is False, so not of it is True. In the second expression not applies to a first, giving False and False, which is False.",
  c="a = True\nb = False\nprint(not (a and b), not a and b)")
q(U, "A calendar program uses the leap-year rule and tests the year 1900.",
  "What does this program print?\n\ny = 1900\nleap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0\nprint(leap)", "False", ["True", "1900", "None"],
  "1900 divides by 4 but also by 100, so the first part is False, and it does not divide by 400, so the result is False.",
  c="y = 1900\nleap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0\nprint(leap)")
q(U, "A loan office needs to place customers into one of four risk bands based on a credit score.",
  "Which decision structure fits best?", "if-elif-else", ["A single if", "if-else", "A for loop"],
  "Choosing one outcome out of several alternatives is what an if-elif-else chain is for. if-else only gives two outcomes.")
q(U, "The lecturer described three forms of program control: sequence, selection and iteration.",
  "Which form does an if-elif-else statement belong to?", "Selection", ["Sequence", "Iteration", "Repetition"],
  "Selection chooses between alternatives using if, elif and else. Iteration means repeating with for or while.")
q(U, "Leon's code has a print statement at the same indent level as the if, not inside it.",
  "What does this program print?\n\nlogged_in = False\nif logged_in:\n    print(\"Welcome\")\n    print(\"Dashboard\")\nprint(\"Goodbye\")", "Goodbye", ["Welcome | Dashboard | Goodbye", "Dashboard | Goodbye", "Nothing is printed"],
  "Both indented lines belong to the if, which is False, so they are skipped. Goodbye is outside the block and always runs.",
  c='logged_in = False\nif logged_in:\n    print("Welcome")\n    print("Dashboard")\nprint("Goodbye")')
q(U, "A pass-mark program uses mark >= 50. A student scores exactly 50.",
  "What does this program print?\n\nmark = 50\nif mark > 50:\n    print(\"Pass\")\nelse:\n    print(\"Fail\")", "Fail", ["Pass", "Pass | Fail", "Nothing is printed"],
  "This code uses > instead of >=, so 50 > 50 is False and the student fails. The boundary value needs >= to be included.",
  c='mark = 50\nif mark > 50:\n    print("Pass")\nelse:\n    print("Fail")')
q(U, "A scholarship checker stores its decision in a Boolean variable and then uses it in an if statement.",
  "What does this program print?\n\nage = 20\nmark = 45\neligible = age >= 18 and mark >= 50\nif eligible:\n    print(\"Eligible\")\nelse:\n    print(\"Not eligible\")", "Not eligible", ["Eligible", "False", "Eligible | Not eligible"],
  "mark >= 50 is False, so eligible holds False and the else branch runs. A Boolean variable can be used directly as the condition.",
  c='age = 20\nmark = 45\neligible = age >= 18 and mark >= 50\nif eligible:\n    print("Eligible")\nelse:\n    print("Not eligible")')
