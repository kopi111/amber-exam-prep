# ---------- UNIT 3 ----------
x(61, ["mark is seventy five.",
       "The if asks whether seventy five is at least eighty. It is not, so Grade A is skipped.",
       "The elif asks whether seventy five is at least seventy. It is, so Grade B is printed.",
       "Once one block runs, the rest of the chain, including else, is skipped."])
x(62, ["mark is eighty five.",
       "The first test asks whether eighty five is at least fifty. It is, so D is printed.",
       "The elif for A is never checked, because the chain stops at the first True condition.",
       "Testing mark greater than or equal to eighty first lets high marks reach A before the lower test catches them."],
  code='mark = 85\nif mark >= 50:\n    print("D")\nelif mark >= 80:\n    print("A")',
  s="Nicole's grading code gives a student with 85 a D.")
x(63, ["mark is sixty five.",
       "The outer if asks whether sixty five is at least fifty. It is, so Python goes inside.",
       "The inner if asks whether sixty five is at least seventy five. It is not, so the inner else prints Pass.",
       "The last line is not indented under any if, so Done always prints."])
x(64, ["att is sixty seven and grade is fifty five.",
       "The first test asks whether att is below sixty or grade is below fifty. Both are False, so it is not CRITICAL.",
       "The elif asks whether att is below seventy five or grade is below sixty. Sixty seven is below seventy five, so it is True.",
       "WARNING is printed and the else is skipped."])
x(65, ["att is eighty eight and grade is sixty two.",
       "Neither is below the CRITICAL limits of sixty and fifty.",
       "Neither is below the WARNING limits of seventy five and sixty.",
       "Both tests are False, so the else block prints SAFE."])
x(66, ["att is fifty eight and grade is forty nine.",
       "The first test asks whether att is below seventy five or grade below sixty. That is True, so WARNING prints.",
       "The elif for CRITICAL is never checked, even though her values meet it.",
       "The narrower, more serious CRITICAL rule must come first in the chain."],
  code='att, grade = 58, 49\nif att < 75 or grade < 60:\n    print("WARNING")\nelif att < 60 or grade < 50:\n    print("CRITICAL")',
  s="A student wrote the alert rules with WARNING first. Aaliyah Brown has attendance 58 and grade 49.")
x(67, ["score is ninety.",
       "The first if asks whether ninety is at least fifty. True, so Pass prints.",
       "The second if is a separate statement, not an elif, so it is also checked.",
       "Ninety is at least eighty, so Merit prints too."])
x(68, ["The first line stores twenty in age.",
       "The if line has no colon at the end.",
       "Python requires a colon before an indented block, so it stops with a SyntaxError.",
       "Adding a colon after eighteen fixes it."],
  code='age = 20\nif age >= 18\n    print("Adult")', expect="SyntaxError",
  s="Sasha typed this code in her eligibility checker and Python reported invalid syntax.")
x(69, ["The first line correctly stores one hundred in score with one equals sign.",
       "The if line also uses one equals sign, which means store, not compare.",
       "Python does not allow an assignment inside an if condition this way, so it reports a SyntaxError.",
       "Writing score double equals one hundred compares the values."],
  code='score = 100\nif score = 100:\n    print("Perfect")', expect="SyntaxError",
  s="A student wrote this code to check for a perfect score.")
x(70, ["is banned is set to False.",
       "not reverses a Boolean, so not False becomes True, which is stored in allowed.",
       "print shows Allowed colon True."])
x(71, ["p is False, q is True and r is True.",
       "The brackets are worked out first: False and True gives False.",
       "Then False or True gives True, which is printed."])
x(72, ["The outer loop gives p the values True and then False, and the inner loop does the same for q.",
       "Each line prints p, q, and the result of p or q.",
       "Only the last row, where both are False, shows False. Every other row shows True."],
  code='for p in [True, False]:\n    for q in [True, False]:\n        print(p, q, p or q)')
x(73, ["The two loops print all four combinations of p and q.",
       "The third value on each line is p and q.",
       "Only the first row, where both are True, gives True. The other three rows give False."],
  code='for p in [True, False]:\n    for q in [True, False]:\n        print(p, q, p and q)')
x(74, ["temp is twenty.",
       "The if asks whether twenty is greater than thirty. It is not, so the indented print is skipped.",
       "The last print is not indented, so it runs anyway and shows Done."])
x(75, ["age is seventeen and has license is True.",
       "The condition needs age at least eighteen and has license.",
       "Seventeen is not at least eighteen, so the and gives False.",
       "The else block runs and prints You cannot drive."])
x(76, ["The loop takes two ticket numbers, fourteen and fifteen.",
       "Each line prints the ticket and its remainder after dividing by two, using the percent sign.",
       "Fourteen leaves remainder zero and fifteen leaves remainder one.",
       "So an even ticket is one where ticket percent two double equals zero."],
  code='for ticket in [14, 15]:\n    print(ticket, ticket % 2)')
x(77, ["The input line reads the user's answer. Here the user types Yes with a capital Y.",
       "The if compares it with lowercase yes using the double equals sign.",
       "Capital Yes is not equal to lowercase yes, so the else prints Stopped.",
       "Adding dot lower after input turns Yes into yes first, so the test would pass."],
  code='answer = input("Continue? ")\nif answer == "yes":\n    print("Continuing")\nelse:\n    print("Stopped")', inp=["Yes"],
  s="A survey asks 'Continue? (yes/no)'. Users type Yes, YES or yes, but only the lowercase answer is accepted. Here the user types Yes.")
x(78, ["age is the string two zero, the kind of value input returns.",
       "The if tries to check whether that string is greater than or equal to the number eighteen.",
       "Python cannot compare a string with an integer this way, so it raises a TypeError.",
       "Using int around input converts the text into a number first."],
  code='age = "20"\nif age >= 18:\n    print("You can vote")',
  s="A voting check reads an age with input() and compares it with 18. To show the problem, the typed value \"20\" is written in directly.")
x(79, ["mark is one hundred and five, which is not a valid mark.",
       "The expression asks whether mark is at least zero, or at most one hundred.",
       "The first part is True, so or gives True and the bad mark is accepted.",
       "A chained comparison, zero less than or equal to mark less than or equal to one hundred, needs both limits to hold."],
  code='mark = 105\nprint(mark >= 0 or mark <= 100)',
  q="This check wrongly prints True for 105. Which condition is True only for a valid mark?")
x(80, ["a, b and c are four, nine and seven, and largest starts as four.",
       "The first if asks whether nine is greater than four. It is, so largest becomes nine.",
       "The second if asks whether seven is greater than nine. It is not, so largest stays nine.",
       "The program prints nine."])
x(81, ["age is twenty and has id is True.",
       "The outer if checks age, and only if that is True does the inner if check has id.",
       "Both are True, so Enter is printed.",
       "Because both must be True, the same decision can be written as one if with and."],
  code='age = 20\nhas_id = True\nif age >= 18:\n    if has_id:\n        print("Enter")',
  s="A gate program uses the nested check below.")
x(82, ["total is six thousand.",
       "The if asks whether six thousand is at least five thousand. It is, so the discount line runs.",
       "Six thousand times ten divided by one hundred is six hundred point zero, and six thousand minus that is five thousand four hundred point zero.",
       "The single slash makes the result a float, so it prints five four zero zero point zero."])
x(83, ["temp is thirty.",
       "Thirty greater than thirty two is False, so Hot is skipped.",
       "Thirty greater than or equal to twenty five is True, so Warm is printed and the else is skipped."])
x(84, ["a is True and b is False.",
       "In the first expression the brackets come first: True and False is False, and not False is True.",
       "In the second expression not applies only to a, giving False, and False and False is False.",
       "print shows True False."])
x(85, ["y is nineteen hundred.",
       "Nineteen hundred divides by four, but it also divides by one hundred, so the first bracket is False.",
       "Nineteen hundred does not divide by four hundred, so the last part is False too.",
       "False or False gives False, which is printed."])
x(86, ["score is six hundred and fifty.",
       "The chain tests the bands from highest to lowest and stops at the first True condition.",
       "Six fifty is not at least seven fifty, but it is at least six hundred, so Band B prints.",
       "Choosing one band out of several is exactly what if, elif, else is for."],
  code='score = 650\nif score >= 750:\n    print("Band A")\nelif score >= 600:\n    print("Band B")\nelif score >= 500:\n    print("Band C")\nelse:\n    print("Band D")')
x(87, ["age is sixteen.",
       "The if checks whether sixteen is at least eighteen, which is False, so the else prints Minor.",
       "Choosing one of two paths like this is selection. Sequence is running lines in order, and iteration is repeating with loops."],
  code='age = 16\nif age >= 18:\n    print("Adult")\nelse:\n    print("Minor")')
x(88, ["logged in is False.",
       "The two indented prints belong to the if, so both are skipped.",
       "The last print is at the same level as the if, so it is outside the block and always runs.",
       "Only Goodbye is printed."])
x(89, ["mark is fifty.",
       "The condition uses greater than, not greater than or equal.",
       "Fifty greater than fifty is False, so the else prints Fail.",
       "To include fifty as a pass, the condition should be mark greater than or equal to fifty."])
x(90, ["age is twenty and mark is forty five.",
       "eligible stores the result of age at least eighteen and mark at least fifty.",
       "Age passes but mark does not, so eligible is False.",
       "The if uses the Boolean directly, so the else prints Not eligible."])

# ---------- UNIT 4 ----------
x(91, ["total starts at zero.",
       "range of one to six gives one, two, three, four and five.",
       "Each pass adds n to total: one, three, six, ten, fifteen.",
       "After the loop, fifteen is printed."])
x(92, ["range of zero to ten in steps of three starts at zero.",
       "It adds three each time: zero, three, six, nine.",
       "Twelve would pass the stop value of ten, so it stops at nine, and list shows the four numbers."])
x(93, ["range of five to zero with a step of minus one counts down.",
       "It gives five, four, three, two and one.",
       "The stop value zero is never included."])
x(94, ["count starts at one.",
       "The while checks count less than or equal to three. One passes, so one is printed and count becomes two.",
       "The same happens for two and three.",
       "When count becomes four the condition is False and the loop ends."])
x(95, ["count starts at one.",
       "The while condition count less than or equal to five is True.",
       "The body prints a line but never changes count, so the condition stays True forever.",
       "Adding count equals count plus one inside the loop lets count reach six and stop the loop. Do not run this version, because it never ends."],
  norun="infinite loop by design (the bug the question is about)",
  s="Jordan's attendance counter below never stops running.")
x(96, ["The loop takes n from one up to nine.",
       "For one, two and three, the if is False, so each is printed.",
       "When n is four, break ends the loop immediately, before the print.",
       "So the output is one, two, three."])
x(97, ["seat takes the values one to five.",
       "When seat is three, continue skips the print and jumps to the next value.",
       "Every other seat is printed, so the output is one, two, four, five."])
x(98, ["The outer loop runs with i equal to one and then two.",
       "For each i, the inner loop runs j as one and then two.",
       "When i is one it prints one and two. When i is two it prints two and four."])
x(99, ["The outer loop runs three times, once for each class.",
       "For every class, the inner loop runs four times, once for each period.",
       "So the inner print runs three times four, which is twelve times."],
  code='for c in range(1, 4):\n    for p in range(1, 5):\n        print("Class", c, "Period", p)')
x(100, ["total starts at zero.",
        "The loop takes each price: two fifty, one seventy five, three hundred.",
        "total grows to two fifty, then four twenty five, then seven twenty five.",
        "print shows Total colon seven twenty five."])
x(101, ["count starts at zero.",
        "The loop checks the numbers one to ten.",
        "Each time n percent two is zero, the number is even and count goes up by one.",
        "Two, four, six, eight and ten are even, so five is printed."])
x(102, ["x starts at one.",
        "While x is less than twenty, x is multiplied by three: it becomes three, then nine, then twenty seven.",
        "When x is twenty seven, x less than twenty is False, so the loop stops.",
        "print shows twenty seven."],
   code="x = 1\nwhile x < 20:\n    x = x * 3\nprint(x)", s="Using a trace table, Ashani follows x through this loop.",
   q="What does this program print?")
x(103, ["total starts at zero, and the first input, five, is read before the loop.",
        "Five is not zero, so it is added and the next input, seven, is read.",
        "Seven is added, making twelve, and then zero is read.",
        "Zero is the sentinel, so the loop stops without adding it, and twelve is printed."])
x(104, ["The for loop takes each character of a b c in turn.",
        "upper turns each one into a capital letter.",
        "end equals empty quotes stops print from starting a new line, so the letters appear together as A B C."])
x(105, ["range with one argument, three, starts at zero.",
        "It stops before three, so it gives zero, one and two.",
        "list shows them in square brackets."])
x(106, ["This loop uses range of one to ten.",
        "The stop value is never included, so it prints one to nine only.",
        "To include ten, the stop value must be eleven."],
   code='for n in range(1, 10):\n    print(n, end=" ")',
   q="This loop stops at 9. Which loop header prints 1 to 10?")
x(107, ["The list holds the PINs the customer will type, and the correct PIN is one two three four.",
        "The while loop keeps going as long as pin is not equal to the correct PIN.",
        "Each pass takes the next attempt and adds one to i.",
        "It stops on the third try. Because the number of tries is not known in advance, a while loop is the natural choice."],
   code='attempts = ["1111", "2580", "1234"]\npin = ""\ni = 0\nwhile pin != "1234":\n    pin = attempts[i]\n    i = i + 1\nprint("Unlocked after", i, "tries")')
x(108, ["range of one to four gives one, two and three.",
        "On each pass the f-string inserts i and five times i.",
        "So three lines print: five times one is five, five times two is ten, five times three is fifteen."])
x(109, ["range of one to four gives i as one, two and three.",
        "The star string is repeated i times.",
        "The lines have one, two and three stars."])
x(110, ["The loop allows attempts one, two and three.",
        "On attempt one the user types wrong, which does not match, so the loop continues.",
        "On attempt two the user types secret, so Access on try two is printed.",
        "break then ends the loop, so there is no third attempt."])
x(111, ["result starts at one.",
        "range of one to five gives one, two, three and four.",
        "result is multiplied by each: one, two, six, twenty four.",
        "Twenty four is printed."])
x(112, ["n starts at seven.",
        "Inside the loop, two is subtracted before printing, so five is printed, then three, then one.",
        "When n is one the condition n greater than zero is still True, so it becomes minus one and is printed.",
        "Now minus one is not greater than zero, so the loop stops."])
x(113, ["names has two items, Ana and Ben.",
        "len of names is two, so range gives the indexes zero and one.",
        "Each pass prints the index and the name at that index: zero Ana, then one Ben."])
x(114, ["largest starts as the first score, forty five.",
        "The loop compares each score with largest.",
        "Ninety one is bigger, so largest becomes ninety one. Sixty is not bigger.",
        "Ninety one is printed."])
x(115, ["range of two to eleven in steps of two starts at two.",
        "It gives two, four, six, eight and ten, one per line.",
        "Eleven is the stop value and is never reached, so there are five numbers."],
   code='for t in range(2, 11, 2):\n    print(t)')
x(116, ["range of four gives zero, one, two and three.",
        "pass means do nothing, so the loop just runs.",
        "After the loop, i keeps its last value, three, which is printed."])
x(117, ["The outer loop goes through rows one and two.",
        "For each row, the inner loop starts with seat one and prints it.",
        "When seat is two, break leaves only the inner loop.",
        "The outer loop carries on with the next row, so the output is row one seat one, then row two seat one."],
   code='for row in range(1, 3):\n    for seat in range(1, 4):\n        if seat == 2:\n            break\n        print(row, seat)')
x(118, ["stock is ten.",
        "The while asks whether ten is less than five. It is False straight away.",
        "The loop body never runs, so Reorder is never printed.",
        "The line after the loop prints Done."])
x(119, ["n is four seven two and total is zero.",
        "n percent ten takes the last digit, two, and n double slash ten removes it, leaving forty seven.",
        "Next seven is added and n becomes four, then four is added and n becomes zero.",
        "Two plus seven plus four is thirteen, which is printed."])
x(120, ["marks holds seventy, eighty and ninety, and total starts at zero.",
        "The loop adds each mark, so total becomes two hundred and forty.",
        "len of marks is three, and two forty divided by three is eighty point zero, which is printed."])
