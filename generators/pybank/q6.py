# ---------------- UNIT 6 ----------------
U = "u6"
q(U, "A delivery app in St. Catherine stores the parishes it serves in a list.",
  "What does this program print?\n\nparishes = [\"Kingston\", \"St. Andrew\", \"St. Catherine\"]\nprint(parishes[1])", "St. Andrew", ["Kingston", "St. Catherine", "An IndexError"],
  "List indexes start at 0, so index 1 is the second item, St. Andrew.",
  c='parishes = ["Kingston", "St. Andrew", "St. Catherine"]\nprint(parishes[1])')
q(U, "A market basket list grows as a customer shops in Coronation Market.",
  "What does this program print?\n\nbasket = [\"yam\"]\nbasket.append(\"plantain\")\nprint(basket)", "['yam', 'plantain']", ["['plantain', 'yam']", "['yam']", "['yamplantain']"],
  "append adds the new item to the end of the existing list.",
  c='basket = ["yam"]\nbasket.append("plantain")\nprint(basket)')
q(U, "A queue of numbers is missing the value 2 in position 1.",
  "What does this program print?\n\nitems = [1, 3, 4]\nitems.insert(1, 2)\nprint(items)", "[1, 2, 3, 4]", ["[2, 1, 3, 4]", "[1, 3, 4, 2]", "[1, 1, 3, 4]"],
  "insert(1, 2) places the value 2 at index 1 and shifts the later items right.",
  c="items = [1, 3, 4]\nitems.insert(1, 2)\nprint(items)")
q(U, "A teacher removes a student who left the class list.",
  "What does this program print?\n\nclass_list = [\"Ana\", \"Ben\", \"Cara\"]\nclass_list.remove(\"Ben\")\nprint(class_list)", "['Ana', 'Cara']", ["['Ana', 'Ben']", "['Ben']", "['Ana', 'Ben', 'Cara']"],
  "remove deletes the first item that matches the given value.",
  c='class_list = ["Ana", "Ben", "Cara"]\nclass_list.remove("Ben")\nprint(class_list)')
q(U, "A stock list removes an item by position and keeps the removed value.",
  "What does this program print?\n\nitems = [10, 20, 30]\npopped = items.pop(1)\nprint(items, popped)", "[10, 30] 20", ["[10, 20] 30", "[20, 30] 10", "[10, 30] 1"],
  "pop(1) removes the item at index 1, which is 20, and returns it.",
  c="items = [10, 20, 30]\npopped = items.pop(1)\nprint(items, popped)")
q(U, "A scoreboard sorts results before display.",
  "What does this program print?\n\nscores = [4, 1, 3, 2]\nscores.sort()\nprint(scores)", "[1, 2, 3, 4]", ["[4, 3, 2, 1]", "[4, 1, 3, 2]", "None"],
  "sort arranges the list in ascending order in place.",
  c="scores = [4, 1, 3, 2]\nscores.sort()\nprint(scores)")
q(U, "A map program stores a fixed location as a tuple and later tries to change it.\n\npoint = (4, 5)\npoint[0] = 9",
  "What happens?", "A TypeError, because tuples cannot be changed", ["point becomes (9, 5)", "point becomes (4, 5, 9)", "An IndexError, because index 0 does not exist"],
  "Tuples are immutable. To change a value you would create a new tuple or use a list instead.",
  c="point = (4, 5)\npoint[0] = 9", err=True)
q(U, "Marcia checks the types of two values that look almost the same.",
  "What does this program print?\n\na = (42)\nb = (42,)\nprint(type(a), type(b))", "<class 'int'> <class 'tuple'>", ["<class 'tuple'> <class 'tuple'>", "<class 'int'> <class 'int'>", "<class 'tuple'> <class 'int'>"],
  "Brackets alone just group an expression, so (42) is an int. The trailing comma is what makes a single-item tuple.",
  c="a = (42)\nb = (42,)\nprint(type(a), type(b))")
q(U, "A car dealership in Kingston stores a vehicle record in a dictionary.",
  "What does this program print?\n\ncar = {\"brand\": \"Toyota\", \"year\": 2020}\nprint(car[\"brand\"])", "Toyota", ["brand", "{'brand': 'Toyota'}", "2020"],
  "A dictionary value is accessed with its key in square brackets.",
  c='car = {"brand": "Toyota", "year": 2020}\nprint(car["brand"])')
q(U, "A lookup must not crash when a student ID is missing.",
  "What does this program print?\n\ndata = {\"a\": 1}\nprint(data.get(\"b\", \"Not Found\"))", "Not Found", ["None", "A KeyError", "b"],
  "get returns the default value when the key is missing instead of raising an error.",
  c='data = {"a": 1}\nprint(data.get("b", "Not Found"))')
q(U, "A price list program looks up an item that is not in the dictionary using square brackets.\n\nprices = {\"bread\": 250}\nprint(prices[\"milk\"])",
  "What happens?", "A KeyError, because milk is not a key", ["It prints None", "It prints 0", "It prints milk"],
  "Square-bracket access with a missing key raises KeyError. get() is the safe alternative.",
  c='prices = {"bread": 250}\nprint(prices["milk"])', err=True)
q(U, "An admin panel changes a user's account status.",
  "What does this program print?\n\nprofile = {\"user\": \"admin\", \"status\": \"pending\"}\nprofile[\"status\"] = \"active\"\nprint(profile[\"status\"])", "active", ["pending", "['pending', 'active']", "A KeyError"],
  "Assigning to an existing key replaces its value. Dictionaries are mutable.",
  c='profile = {"user": "admin", "status": "pending"}\nprofile["status"] = "active"\nprint(profile["status"])')
q(U, "A sign-up sheet records student IDs, and some students signed twice.",
  "What does this program print?\n\nids = {101, 102, 102, 103}\nprint(len(ids))", "3", ["4", "2", "102"],
  "A set keeps only unique values, so the repeated 102 is stored once.",
  c="ids = {101, 102, 102, 103}\nprint(len(ids))")
q(U, "Two clubs compare their member numbers to see who belongs to both.",
  "What does this program print?\n\ns1 = {1, 2, 3}\ns2 = {2, 3, 4}\nprint(s1.intersection(s2))", "{2, 3}", ["{1, 2, 3, 4}", "{1}", "{1, 4}"],
  "intersection keeps only the values found in both sets.",
  c="s1 = {1, 2, 3}\ns2 = {2, 3, 4}\nprint(s1.intersection(s2))")
q(U, "A coach finds players who are on the football team but not the cricket team.",
  "What does this program print?\n\nfootball = {1, 2, 3}\ncricket = {3, 4}\nprint(football.difference(cricket))", "{1, 2}", ["{4}", "{3}", "{1, 2, 3, 4}"],
  "difference keeps values in the first set that are not in the second.",
  c="football = {1, 2, 3}\ncricket = {3, 4}\nprint(football.difference(cricket))")
q(U, "A JUTC fare system must store each passenger's TRN and quickly find the passenger's name from it.",
  "Which data structure is the best choice?", "A dictionary with TRN as key and name as value", ["A tuple of names", "A set of names", "A list of TRNs only"],
  "A dictionary links each unique key to a value and allows direct lookup by key.")
q(U, "An event app must record which parishes have registered at least one guest, and a parish should be counted only once.",
  "Which data structure is the best choice?", "A set", ["A list", "A tuple", "A string"],
  "A set automatically discards duplicates, so each parish appears only once.")
q(U, "A survey program stores the latitude and longitude of the Kingston office, which must never change during the run.",
  "Which data structure is the best choice?", "A tuple", ["A list", "A set", "A dictionary"],
  "A tuple is an ordered, immutable group of values, which suits fixed coordinates.")
q(U, "A clinic's waiting list must keep patients in arrival order, allow duplicates of common names, and let staff add and remove people.",
  "Which data structure is the best choice?", "A list", ["A tuple", "A set", "A frozenset"],
  "A list is ordered, changeable and allows duplicates. Tuples cannot change and sets do not keep order or duplicates.")
q(U, "A menu board loops over a dictionary of prices.",
  "What does this program print?\n\nprices = {\"patty\": 250, \"coco bread\": 120}\nfor item, cost in prices.items():\n    print(item, cost)", "patty 250 | coco bread 120", ["patty | coco bread", "250 | 120", "('patty', 250) ('coco bread', 120)"],
  "items() gives each key and value pair, which the loop unpacks into item and cost.",
  c='prices = {"patty": 250, "coco bread": 120}\nfor item, cost in prices.items():\n    print(item, cost)')
q(U, "A reading list takes a slice of the books.",
  "What does this program print?\n\nbooks = [\"A\", \"B\", \"C\", \"D\"]\nprint(books[1:3])", "['B', 'C']", ["['B', 'C', 'D']", "['A', 'B', 'C']", "['C', 'D']"],
  "The slice starts at index 1 and stops before index 3.",
  c='books = ["A", "B", "C", "D"]\nprint(books[1:3])')
q(U, "A leaderboard shows the last entry in a list of names.",
  "What does this program print?\n\nnames = [\"Kemar\", \"Shanice\", \"Tyrese\"]\nprint(names[-1])", "Tyrese", ["Kemar", "Shanice", "An IndexError"],
  "Index minus 1 always refers to the last item in a list.",
  c='names = ["Kemar", "Shanice", "Tyrese"]\nprint(names[-1])')
q(U, "A seating chart is stored as a list of rows.",
  "What does this program print?\n\nrows = [[1, 2], [3, 4], [5, 6]]\nprint(len(rows), rows[2][0])", "3 5", ["6 5", "3 6", "2 3"],
  "The outer list has 3 rows. rows[2] is [5, 6] and index 0 of that row is 5.",
  c="rows = [[1, 2], [3, 4], [5, 6]]\nprint(len(rows), rows[2][0])")
q(U, "A teacher averages the marks in a list using built-in functions.",
  "What does this program print?\n\nmarks = [80, 75, 85]\nprint(sum(marks) / len(marks))", "80.0", ["80", "240", "3"],
  "sum gives 240 and len gives 3. The / operator returns the float 80.0.",
  c="marks = [80, 75, 85]\nprint(sum(marks) / len(marks))")
q(U, "A login system checks whether a word is in a dictionary.",
  "What does this program print?\n\nuser = {\"name\": \"Bob\", \"age\": 30}\nprint(\"name\" in user, \"Bob\" in user)", "True False", ["True True", "False True", "False False"],
  "The in operator on a dictionary checks its keys, not its values. name is a key, but Bob is only a value.",
  c='user = {"name": "Bob", "age": 30}\nprint("name" in user, "Bob" in user)')
q(U, "A tally of exam results is stored in a tuple.",
  "What does this program print?\n\nvals = (1, 2, 3, 2, 2)\nprint(vals.count(2), vals.index(3))", "3 2", ["2 3", "3 3", "1 2"],
  "count(2) finds three 2s, and index(3) gives the position of the first 3, which is index 2.",
  c="vals = (1, 2, 3, 2, 2)\nprint(vals.count(2), vals.index(3))")
q(U, "A list of user records holds a dictionary for each user.",
  "What does this program print?\n\nusers = [{\"id\": 1, \"tags\": [\"admin\"]}, {\"id\": 2, \"tags\": [\"user\"]}]\nprint(users[1][\"tags\"][0])", "user", ["admin", "2", "['user']"],
  "users[1] is the second dictionary, [\"tags\"] gets its list, and [0] gets the first item, user.",
  c='users = [{"id": 1, "tags": ["admin"]}, {"id": 2, "tags": ["user"]}]\nprint(users[1]["tags"][0])')
q(U, "Odane copies a list with b = a and then changes b.",
  "What does this program print?\n\na = [1, 2, 3]\nb = a\nb.append(4)\nprint(a)", "[1, 2, 3, 4]", ["[1, 2, 3]", "[4]", "[1, 2, 3, 4, 4]"],
  "b = a does not copy the list; both names refer to the same list, so changing b also changes a.",
  c="a = [1, 2, 3]\nb = a\nb.append(4)\nprint(a)")
q(U, "A student tries to get the first item of a set.\n\ncolours = {\"red\", \"gold\", \"green\"}\nprint(colours[0])",
  "What happens?", "A TypeError, because sets are unordered and cannot be indexed", ["It prints red", "It prints green", "An IndexError, because the set is empty"],
  "Sets have no positions, so indexing is not allowed. Convert to a list or loop over the set instead.",
  c='colours = {"red", "gold", "green"}\nprint(colours[0])', err=True)
q(U, "An election officer counts votes with a dictionary inside a loop.",
  "What does this program print?\n\nvotes = [\"A\", \"B\", \"A\", \"A\"]\ncount = {}\nfor v in votes:\n    count[v] = count.get(v, 0) + 1\nprint(count)", "{'A': 3, 'B': 1}", ["{'A': 1, 'B': 1}", "{'A': 4}", "['A', 'B', 'A', 'A']"],
  "get(v, 0) starts each new candidate at 0, and each vote adds 1, giving A three votes and B one.",
  c='votes = ["A", "B", "A", "A"]\ncount = {}\nfor v in votes:\n    count[v] = count.get(v, 0) + 1\nprint(count)')
