# ---------- UNIT 5 ----------
x(121, ["def greet defines a function with one parameter, name.",
        "The return line joins Hello and a space with name and sends the result back.",
        "The call greet of Kemar passes Kemar into name, so the function returns Hello Kemar.",
        "print displays the returned text."])
x(122, ["def show defines a function that prints Hi but has no return line.",
        "x equals show calls the function, so Hi is printed.",
        "A function with no return gives back None, so x holds None.",
        "The last line prints None."])
x(123, ["def area has two parameters, length and width, listed in the brackets.",
        "The call area of twelve and eight passes two arguments, the actual values.",
        "Twelve goes into length and eight into width, so the function returns ninety six, which is printed."],
   code='def area(length, width):\n    return length * width\n\nprint(area(12, 8))',
   s="A garden program defines and calls an area function.")
x(124, ["def total has a parameter qty with a default value of one.",
        "total of two fifty leaves out qty, so the default one is used and the result is two fifty.",
        "total of two fifty and three replaces the default with three, giving seven fifty.",
        "print shows both: two fifty and seven fifty."])
x(125, ["def describe has parameters name and age in that order.",
        "The call uses keyword arguments, age equals nineteen and name equals Andre.",
        "Keyword arguments are matched by name, not by position, so name is Andre and age is nineteen.",
        "The function prints Andre is nineteen."])
x(126, ["Inside calc, result is set to fifty. That makes result a local variable.",
        "The call calc runs the function, and when it ends, result disappears.",
        "The last line tries to print result outside the function, where it does not exist.",
        "Python raises a NameError. Returning the value and storing it would fix this."])
x(127, ["x is set to five outside any function, so it is global.",
        "Inside change, x equals ten creates a new local x, separate from the global one.",
        "Calling change does not touch the global x.",
        "So the last line prints five."])
x(128, ["count starts at zero as a global variable.",
        "Inside visit, the global keyword tells Python to use that same count.",
        "count equals count plus one changes the global value to one.",
        "After the call, print shows one."])
x(129, ["check of five: five greater than zero is True, so the function returns positive and stops.",
        "check of zero: the if is False, so Python reaches the second return and gives not positive.",
        "print shows both results on one line."])
x(130, ["stats returns two values, a plus b and a times b, separated by a comma.",
        "For three and four, that is seven and twelve, packed together as a tuple.",
        "s comma p equals unpacks them, so s is seven and p is twelve.",
        "print shows seven twelve."])
x(131, ["The program uses len, print and int, which come built into Python.",
        "calculate average is created by the programmer with def, so it is user-defined.",
        "It returns two hundred and forty divided by three, eighty point zero, and int turns that into eighty."],
   code='def calculate_average(marks):\n    return sum(marks) / len(marks)\n\nmarks = [70, 80, 90]\nprint(len(marks))\nprint(int(calculate_average(marks)))',
   s="A student's grade program uses the functions len, print, calculate_average and int.")
x(132, ["The first line calls area before Python has reached the def.",
        "Python runs from top to bottom, so at that moment area does not exist yet.",
        "It raises a NameError. Moving the def above the call fixes it."])
x(133, ["def bill needs three arguments: price, quantity and discount.",
        "The call passes only five hundred and two.",
        "discount has no default value, so Python raises a TypeError saying an argument is missing."])
x(134, ["square returns a number times itself.",
        "sum squares calls square of two, which is four, and square of three, which is nine.",
        "It returns four plus nine, thirteen, which is printed."])
x(135, ["add prints a plus b, so calling add of two and three prints five.",
        "add has no return line, so result holds None.",
        "The last line tries None times two, which is not allowed.",
        "Python raises a TypeError after printing five. Changing print to return inside add fixes it."])
x(136, ["get fees returns the list of fees.",
        "total fees adds them with sum, giving eight thousand.",
        "print receipt displays the total.",
        "Each function has one job, so each can be tested and reused on its own."],
   code='def get_fees():\n    return [5000, 3000]\n\ndef total_fees(fees):\n    return sum(fees)\n\ndef print_receipt(total):\n    print("Total fees:", total)\n\nprint_receipt(total_fees(get_fees()))')
x(137, ["import math loads the math module.",
        "math dot sqrt of sixteen finds the square root, four.",
        "sqrt always returns a float, so it prints four point zero."])
x(138, ["add item appends rice to the list it receives.",
        "items starts as a list holding flour.",
        "Passing items gives the function the same list object, not a copy.",
        "So after the call, items holds flour and rice."])
x(139, ["letter of seventy two starts by checking seventy two greater than or equal to eighty, which is False.",
        "The elif checks seventy two greater than or equal to seventy, which is True, so it returns B.",
        "return ends the function at once, so the final return C never runs.",
        "print shows B."])
x(140, ["with gct receives a price of one thousand.",
        "One thousand times fifteen divided by one hundred is one hundred and fifty point zero.",
        "Adding that to one thousand gives one thousand one hundred and fifty point zero, which is returned and printed."])
x(141, ["The perimeter function starts with def, then the name, then the parameters in brackets, then a colon.",
        "Its body is indented and returns two times length plus width.",
        "Calling it with ten and six prints thirty two.",
        "An area function must start the same way: def, name, parameters in brackets, and a colon."],
   code='def perimeter(length, width):\n    return 2 * (length + width)\n\nprint(perimeter(10, 6))',
   q="Following the same pattern, which first line correctly starts a function that calculates area?")
x(142, ["len of Jamaica counts seven characters.",
        "max of four, nine and two returns the largest, nine.",
        "print shows seven nine."])
x(143, ["x is set to three outside the function.",
        "double receives three, sets its own local x to six, and returns six.",
        "The returned six is not stored anywhere.",
        "The outer x is unchanged, so three is printed."])
x(144, ["first even loops through three, seven, eight and ten.",
        "Three and seven are odd, so nothing happens.",
        "Eight percent two is zero, so the function returns eight immediately.",
        "Ten is never checked, and eight is printed."])
x(145, ["is adult returns the result of age greater than or equal to eighteen.",
        "For seventeen, that comparison is False.",
        "So False is returned and printed."])
x(146, ["Inside calc, result is set to fifty and printed, so inside colon fifty appears.",
        "result is a local variable that belongs to calc.",
        "When the function finishes, result no longer exists, so it cannot be used outside."],
   code='def calc():\n    result = 10 * 5\n    print("inside:", result)\n\ncalc()')
x(147, ["def main creates a function but does not run it.",
        "The last line, main with brackets, calls the function.",
        "Only then does the print inside main run and show Fees program started."],
   code='def main():\n    print("Fees program started")\n\nmain()',
   s="A program has a def main(): block followed by a final line main().")
x(148, ["average holds eighty one point six six six.",
        "round with one as the second argument keeps one decimal place.",
        "The next digit is six, so it rounds up to eighty one point seven."])
x(149, ["tri area returns zero point five times base times height.",
        "tri area of ten and six is thirty point zero, and tri area of four and two is four point zero.",
        "Adding them gives thirty four point zero, which is printed."])
x(150, ["to f has one parameter, c, and returns c times nine divided by five plus thirty two.",
        "The call to f with empty brackets gives no value for c.",
        "Python raises a TypeError for the missing argument.",
        "Calling to f of twenty five would return seventy seven point zero."],
   expect="TypeError")

# ---------- UNIT 6 ----------
x(151, ["parishes is a list of three strings.",
        "Indexes start at zero, so Kingston is zero, St. Andrew is one and St. Catherine is two.",
        "parishes of one is St. Andrew, which is printed."])
x(152, ["basket starts with one item, yam.",
        "append adds plantain to the end.",
        "The list now holds yam and plantain, in that order."])
x(153, ["items holds one, three and four.",
        "insert with one and two puts the value two at index one.",
        "Three and four shift right, giving one, two, three, four."])
x(154, ["class list holds Ana, Ben and Cara.",
        "remove of Ben deletes the first item equal to Ben.",
        "The list printed is Ana and Cara."])
x(155, ["items holds ten, twenty and thirty.",
        "pop of one removes the item at index one, which is twenty, and returns it into popped.",
        "items is now ten and thirty, and print shows the list then twenty."])
x(156, ["scores holds four, one, three and two.",
        "sort rearranges the same list in ascending order.",
        "print shows one, two, three, four."])
x(157, ["point is a tuple holding four and five.",
        "The second line tries to change the item at index zero to nine.",
        "Tuples are immutable, so Python raises a TypeError."])
x(158, ["a equals forty two in brackets. The brackets only group, so a is an integer.",
        "b has a comma after forty two, which makes a one-item tuple.",
        "type shows class int for a and class tuple for b."])
x(159, ["car is a dictionary with two keys, brand and year.",
        "car with the key brand in square brackets looks up that key's value.",
        "So Toyota is printed."])
x(160, ["data has one key, a.",
        "get looks for the key b, which is missing.",
        "Instead of crashing, get returns the default value given, Not Found."])
x(161, ["prices has only one key, bread.",
        "Square brackets with the key milk look for a key that does not exist.",
        "Python raises a KeyError. The get method would avoid the crash."])
x(162, ["profile starts with status set to pending.",
        "Assigning to the existing key status replaces its value with active.",
        "Looking up status now prints active."])
x(163, ["ids is a set written with one zero two twice.",
        "A set keeps only unique values, so the duplicate is dropped.",
        "There are three different IDs, so len prints three."])
x(164, ["s1 holds one, two, three and s2 holds two, three, four.",
        "intersection keeps only the values in both sets.",
        "Two and three are shared, so it prints the set two, three."])
x(165, ["football holds one, two, three and cricket holds three, four.",
        "difference keeps values in football that are not in cricket.",
        "Three is in both, so it is removed, leaving one and two."])
x(166, ["passengers is a dictionary. Each key is a TRN and each value is a name.",
        "Square brackets with a TRN look up that passenger's name directly.",
        "Here it prints Shanice Brown. A dictionary is built for this kind of fast lookup by a unique key."],
   code='passengers = {"123456789": "Shanice Brown", "987654321": "Andre Smith"}\nprint(passengers["123456789"])')
x(167, ["parishes starts as an empty set.",
        "add is called for St. Ann twice and Kingston once.",
        "The set ignores the repeat, so len shows two parishes.",
        "That automatic removal of duplicates is why a set suits this job."],
   code='parishes = set()\nparishes.add("St. Ann")\nparishes.add("Kingston")\nparishes.add("St. Ann")\nprint(len(parishes))')
x(168, ["office is a tuple holding a latitude and a longitude.",
        "The second line unpacks the tuple into lat and lon.",
        "print shows the two numbers. Because a tuple cannot be changed, the location stays fixed."],
   code='office = (18.0179, -76.8099)\nlat, lon = office\nprint(lat, lon)')
x(169, ["queue is a list in arrival order, and it can hold the name Ana twice.",
        "append adds a new patient to the end.",
        "pop of zero removes the first patient, Ana, when she is seen.",
        "The list prints the remaining patients in order, so a list fits a changing, ordered queue."],
   code='queue = ["Ana", "Ben", "Ana"]\nqueue.append("Cara")\nqueue.pop(0)\nprint(queue)')
x(170, ["prices is a dictionary of two items and their costs.",
        "items gives each key and value pair, and the loop unpacks them into item and cost.",
        "Each pass prints one pair: patty two fifty, then coco bread one twenty."])
x(171, ["books holds A, B, C and D at indexes zero to three.",
        "The slice one to three starts at index one and stops before index three.",
        "So it gives B and C in a new list."])
x(172, ["names holds three names.",
        "Index minus one always means the last item.",
        "So Tyrese is printed."])
x(173, ["rows is a list of three smaller lists.",
        "len of rows counts the three inner lists.",
        "rows of two is the third row, five and six, and index zero of it is five.",
        "print shows three five."])
x(174, ["marks holds eighty, seventy five and eighty five.",
        "sum adds them to two hundred and forty, and len counts three.",
        "Two forty divided by three with a single slash is eighty point zero."])
x(175, ["user is a dictionary with keys name and age.",
        "The in operator on a dictionary checks the keys.",
        "name is a key, so the first result is True. Bob is only a value, so the second is False."])
x(176, ["vals is a tuple: one, two, three, two, two.",
        "count of two finds three twos.",
        "index of three finds the first three at position two.",
        "print shows three two."])
x(177, ["users is a list of two dictionaries.",
        "users of one is the second dictionary, with id two.",
        "Its tags key holds a list with user, and index zero of that list is user, which is printed."])
x(178, ["a holds one, two, three.",
        "b equals a does not copy the list; b and a now name the same list.",
        "Appending four through b changes that one list.",
        "So printing a shows one, two, three, four."])
x(179, ["colours is a set of three strings.",
        "colours of zero tries to get the item at position zero.",
        "Sets have no positions, so Python raises a TypeError."])
x(180, ["votes is a list of four votes, and count starts as an empty dictionary.",
        "For each vote, get returns the current count or zero if the candidate is new, and one is added.",
        "A gets three votes and B gets one.",
        "The dictionary printed is A colon three, B colon one."])
