"""This file makes the exam-style recipes: logic questions, and set/relation/function/counting questions told as short stories."""
import itertools as it
import math

from more_tests import NAMES, RECIPES, good_question, show
from questions import ask

# Each story: (p, not p, q, not q), written so it also reads well after "if"
STORIES = [
    ("the form is approved", "the form is not approved", "access is granted", "access is not granted"),
    ("the student scores at least 60%", "the student scores below 60%", "a badge is issued", "no badge is issued"),
    ("the fee is paid", "the fee is not paid", "the seat is booked", "the seat is not booked"),
    ("the password is correct", "the password is wrong", "the login succeeds", "the login fails"),
    ("the sensor is hot", "the sensor is not hot", "the alarm sounds", "the alarm stays silent"),
    ("the file is uploaded", "the file is not uploaded", "a receipt is sent", "no receipt is sent"),
    ("the parcel is scanned", "the parcel is not scanned", "the customer is texted", "the customer is not texted"),
    ("the bus is late", "the bus is on time", "the class starts late", "the class starts on time"),
    ("the backup finishes", "the backup does not finish", "the light is green", "the light is not green"),
]
# Each group: (thing, what it has, the group with none of it)
GROUPS = [("submitted assignment", "a filename"), ("student", "a laptop"), ("parcel", "a label"), ("computer", "a password"),
          ("room", "a fire exit"), ("bus", "a driver"), ("invoice", "a date"), ("phone", "a charger")]
CLUBS = [("Python", "Maths"), ("AI", "Robotics"), ("Chess", "Drama"), ("Football", "Netball"), ("Music", "Art"), ("Science", "Debate")]
# Each formula: how it is written, and how Python works it out
FORMULAS = {"p ∧ q": lambda p, q: p and q, "p ∨ q": lambda p, q: p or q, "p → q": lambda p, q: not p or q, "p ↔ q": lambda p, q: p == q,
            "p ∧ ¬q": lambda p, q: p and not q, "¬p ∧ q": lambda p, q: not p and q, "¬p ∨ q": lambda p, q: not p or q, "p ∨ ¬q": lambda p, q: p or not q,
            "¬(p ∧ q)": lambda p, q: not (p and q), "¬(p ∨ q)": lambda p, q: not (p or q)}
RULES = {"p ∧ q": "AND is true only when both sides are true.", "p ∨ q": "OR is false only when both sides are false.",
         "p → q": "If-then is false only when p is true and q is false.", "p ↔ q": "If and only if is true when both sides are the same.",
         "p ∧ ¬q": "This needs p true AND q false.", "¬p ∧ q": "This needs p false AND q true.",
         "¬p ∨ q": "This is false only when p is true and q is false. It is the same as p → q.", "p ∨ ¬q": "This is false only when p is false and q is true.",
         "¬(p ∧ q)": "Work out p ∧ q first, then flip it.", "¬(p ∨ q)": "Work out p ∨ q first, then flip it."}
ROWS = [(True, True), (True, False), (False, True), (False, False)]


def letter(value):
    """This function writes True as T and False as F."""
    return "T" if value else "F"


def column(name):
    """This function writes the truth table column of a formula for the rows TT, TF, FT, FF."""
    return ", ".join(letter(FORMULAS[name](p, q)) for p, q in ROWS)


def capital(text):
    """This function makes the first letter a capital."""
    return text[0].upper() + text[1:]


def plural(noun):
    """This function writes a group name in the plural."""
    return noun + ("es" if noun.endswith("s") else "s")


# ---------- Logic ----------
def spot_proposition(r):
    """This recipe asks which sentence is a proposition."""
    count = r.randint(12, 60)
    noun, extra = r.choice(GROUPS)
    right = f"There are {count} {plural(noun)} on the list."
    return ask("Which of these is a proposition (a statement that is true or false)?", right,
               [(f"Please count the {plural(noun)}.", "A command is not true or false."), (f"Does every {noun} have {extra}?", "A question is not true or false."),
                (f"Let n be the number of {plural(noun)}.", "This only names something. It does not claim anything.")],
               "Ask: can I check it and say 'true' or 'false'?",
               ["Commands, questions and 'let n be' are out.", f"'{right}' can be checked against the list.", "It is true or it is false, so it is a proposition."])


def negate_every(r):
    """This recipe asks for the opposite of an 'every' sentence."""
    noun, extra = r.choice(GROUPS)
    return ask(f"p: 'Every {noun} has {extra}.' Which one is ¬p (the opposite of p)?", f"At least one {noun} does not have {extra}.",
               [(f"No {noun} has {extra}.", "This goes too far. One without it is enough to break 'every'."), (f"At least one {noun} has {extra}.", "This can be true while p is also true, so it is not the opposite."),
                (f"Every {noun} has {extra} or something better.", "This is still true when p is true, so it is not the opposite.")],
               "The opposite of 'every one has it' is 'at least one does not have it'.",
               ["Ask: what is the smallest thing that makes p false?", f"Just one {noun} without {extra}.", "So ¬p says 'at least one does not'."])


def negate_some(r):
    """This recipe asks for the opposite of an 'at least one' sentence."""
    noun, extra = r.choice(GROUPS)
    return ask(f"p: 'At least one {noun} has {extra}.' Which one is ¬p?", f"No {noun} has {extra}.",
               [(f"At least one {noun} does not have {extra}.", "This can be true at the same time as p, so it is not the opposite."), (f"Every {noun} has {extra}.", "If every one has it, p is true, not false."),
                (f"Exactly one {noun} has {extra}.", "Then at least one has it, so p is still true.")],
               "The opposite of 'at least one' is 'none'.", ["p is true as soon as there is one.", "To make p false there must be none at all.", f"So ¬p is 'No {noun} has {extra}.'"])


def words_to_symbols(r):
    """This recipe turns a sentence into p and q symbols."""
    p, not_p, q, not_q = r.choice(STORIES)
    forms = {"p ∧ ¬q": f"{p}, but {not_q}", "¬p ∧ q": f"{not_p}, but {q}", "p ∧ q": f"{p} and {q}", "¬p ∧ ¬q": f"{not_p} and {not_q}"}
    right = r.choice(list(forms))
    return ask(f"p: {p}. q: {q}. How do you write '{capital(forms[right])}'?", right,
               [(name, f"This says '{words}'.") for name, words in forms.items() if name != right],
               "'And' and 'but' are both ∧. 'Not' is ¬.",
               ["Do the first half: is it p, or not p?", "Do the second half: is it q, or not q?", f"Join them with ∧: {right}."])


def formula_value(r):
    """This recipe works out one formula when p and q are given."""
    name = r.choice(list(FORMULAS))
    p, q = r.choice(ROWS)
    value = FORMULAS[name](p, q)
    others = r.sample([n for n in FORMULAS if n != name and FORMULAS[n](p, q) != value], 3)
    return ask(f"p is {str(p).lower()} and q is {str(q).lower()}. Which formula is {str(value).upper()}?", name,
               [(n, f"{RULES[n]} Here it comes out {str(not value).lower()}.") for n in others],
               "Put T or F in place of each letter, then work out one small step at a time.",
               [f"Write p = {letter(p)} and q = {letter(q)}.", RULES[name], f"So {name} is {str(value).lower()}."])


def table_column(r):
    """This recipe fills the last column of a truth table."""
    name = r.choice(list(FORMULAS))
    right = column(name)
    others = r.sample([n for n in FORMULAS if column(n) != right], 6)
    wrong = list({column(n): n for n in others}.items())[:3]
    return ask(f"The rows of a truth table are TT, TF, FT, FF (p first, then q). What is the column for {name}?", right,
               [(text, f"That is the column for {n}.") for text, n in wrong], RULES[name],
               [f"Row {letter(p)}{letter(q)}: {name} is {letter(FORMULAS[name](p, q))}." for p, q in ROWS])


def false_when(r):
    """This recipe finds the one row where a formula is false."""
    name = r.choice([n for n in FORMULAS if sum(FORMULAS[n](p, q) for p, q in ROWS) == 3])
    story = r.choice(STORIES)
    say = lambda p, q: f"p = {str(p).lower()}, q = {str(q).lower()}"
    bad = next(row for row in ROWS if not FORMULAS[name](*row))
    return ask(f"p: {story[0]}. q: {story[2]}. When is {name} FALSE?", say(*bad),
               [(say(*row), f"Here {name} is true.") for row in ROWS if row != bad], RULES[name],
               ["Try all four rows: TT, TF, FT, FF.", "Three of them come out true.", f"Only {say(*bad)} comes out false."])


def table_rows(r):
    """This recipe counts the rows of a truth table."""
    n, thing = r.choice([3, 5, 6, 7]), r.choice(["door rule", "alarm rule", "refund rule", "login rule", "safety rule"])
    rows = len(list(it.product("TF", repeat=n)))
    return ask(f"A {thing} uses {n} separate true/false conditions. How many rows does its truth table need?", str(rows),
               [(str(n * 2), f"This is {n} × 2. Each new condition DOUBLES the rows, so multiply 2s together."),
                (str(n * n), f"This comes from {n} × {n}. The 2 is the bottom number: 2 to the power {n}."), (str(rows * 2), "This is one doubling too many.")],
               "Rows = 2ⁿ: 2 choices (T or F) for each condition.", ["1 condition needs 2 rows.", "Each extra condition doubles that.", f"{' × '.join(['2'] * n)} = {rows}."])


def promise_kept(r):
    """This recipe asks for the value of an if-then rule when the 'if' part did not happen."""
    p, not_p, q, not_q = r.choice(STORIES)
    ending = r.choice([q, not_q])
    return ask(f"Rule: 'If {p}, then {q}.' On Monday {not_p}, and {ending}. Is the rule true or false for Monday?", "True, because the 'if' part is false",
               [("False, because the 'if' part is false", "It is the other way round. A false 'if' part can never break the promise."), ("False, because of what happened to the 'then' part", "The 'then' part only matters when the 'if' part is true."),
                ("It has no truth value", "Every if-then statement is either true or false.")],
               "If-then is false ONLY for true → false.", [f"Look at the 'if' part: {not_p}, so it is false.", "The promise was never tested, so it was not broken.", "The rule is true for that day."])


def promise_broken(r):
    """This recipe asks what breaks an if-then rule."""
    p, not_p, q, not_q = r.choice(STORIES)
    return ask(f"Rule: 'If {p}, then {q}.' Which case shows the rule is FALSE?", f"{capital(p)}, and {not_q}.",
               [(f"{capital(p)}, and {q}.", "This is the rule working."), (f"{capital(not_p)}, and {q}.", "The 'if' part is false, so the rule is not broken."), (f"{capital(not_p)}, and {not_q}.", "The 'if' part is false, so the rule is not broken.")],
               "To break a promise, the 'if' part must happen and the 'then' part must not.", ["Make the 'if' part true.", "Make the 'then' part false.", f"{capital(p)}, and {not_q}."])


def both_ways(r):
    """This recipe asks what breaks an 'if and only if' rule."""
    p, not_p, q, not_q = r.choice(STORIES)
    first, second = r.choice([(p, not_q), (not_p, q)])
    return ask(f"Rule: '{capital(q)} if and only if {p}.' Which case makes the rule FALSE?", f"{capital(first)}, and {second}.",
               [(f"{capital(p)}, and {q}.", "Both sides are true. They match, so the rule holds."), (f"{capital(not_p)}, and {not_q}.", "Both sides are false. They match, so the rule holds."),
                ("No case can make it false", "It is false whenever the two sides are different.")],
               "'If and only if' needs both sides to be the same.", ["Check each case: do the two sides match?", "True with true matches. False with false matches.", "One true and one false does not match, so the rule is false."])


def flip_brackets(r):
    """This recipe uses De Morgan's law on a sentence."""
    p, not_p, q, not_q = r.choice(STORIES)
    joined, other = r.choice([("and", "or"), ("or", "and")])
    return ask(f"It is NOT true that ({p} {joined} {q}). What does that mean?", f"{capital(not_p)} {other} {not_q}.",
               [(f"{capital(not_p)} {joined} {not_q}.", f"'{joined}' must flip to '{other}' when NOT goes inside."), (f"{capital(p)} {other} {q}.", "Each part must be flipped to its opposite."), (f"{capital(not_p)} {other} {q}.", "The second part must be flipped too.")],
               "De Morgan: flip each part, and swap AND with OR.", ["Flip the first part.", f"Swap '{joined}' for '{other}'.", "Flip the second part."])


def contrapositive(r):
    """This recipe asks for the statement that always matches an if-then rule."""
    p, not_p, q, not_q = r.choice(STORIES)
    return ask(f"Which one always means the same as 'If {p}, then {q}'?", f"If {not_q}, then {not_p}.",
               [(f"If {q}, then {p}.", "This is the converse. Swapping alone can change the meaning."), (f"If {not_p}, then {not_q}.", "This is the inverse. Flipping alone can change the meaning."), (f"If {p}, then {not_q}.", "This says the opposite result happens.")],
               "Swap the two parts AND flip both. That is the contrapositive.", ["Swap them: the 'then' part goes first.", "Flip both parts to their opposites.", f"If {not_q}, then {not_p}."])


def count_records(r):
    """This recipe counts the records that satisfy a formula."""
    name = r.choice(["p ∧ q", "p ∨ q", "p → q", "p ∧ ¬q", "¬p ∧ q"])
    records = [r.choice(ROWS) for _ in range(6)]
    hits = [FORMULAS[name](p, q) for p, q in records]
    total = sum(hits)
    listed = "; ".join(f"{code}: {letter(p)}{letter(q)}" for code, (p, q) in zip("ABCDEF", records))
    wrong = r.sample([n for n in range(7) if n != total], 3)
    return ask(f"Six records show p then q. {listed}. How many satisfy {name}?", str(total),
               [(str(n), "Check each record again. " + RULES[name]) for n in wrong], RULES[name],
               [f"{code}: {letter(p)}{letter(q)} gives {letter(hit)}." for code, (p, q), hit in zip("ABCDEF", records, hits)] + [f"Count the T answers: {total}."])


# ---------- Sets told as stories ----------
def club_words(r):
    """This recipe picks the set operation that matches the words."""
    a, b = r.choice(CLUBS)
    meanings = {f"{a} ∪ {b}": (f"in {a} or {b}, including anyone in both", "∪ means in one or the other or both."), f"{a} ∩ {b}": (f"in both {a} and {b}", "∩ means in both."),
                f"{a} − {b}": (f"in {a} but not in {b}", f"This keeps {a} and takes {b} away."), f"{b} − {a}": (f"in {b} but not in {a}", f"This keeps {b} and takes {a} away.")}
    right = r.choice(list(meanings))
    return ask(f"A teacher wants the students {meanings[right][0]}. Which expression gives them?", right,
               [(name, why) for name, (_, why) in meanings.items() if name != right], "OR is ∪. AND/BOTH is ∩. BUT NOT is −.",
               ["Find the key word: or, both, or 'but not'.", meanings[right][1], f"The answer is {right}."])


def club_lists(r):
    """This recipe finds who is in at least one club or in both clubs."""
    people = sorted(r.sample(NAMES, 5))
    a_name, b_name = r.choice(CLUBS)
    a, b = set(people[:3]), set(people[2:])
    words, right = r.choice([("at least one club", a | b), ("both clubs", a & b), (f"{a_name} only", a - b)])
    choices = [(a | b, "That is everyone in either club (union)."), (a & b, "That is only the people in both (intersection)."), (a - b, f"That is {a_name} without the shared people."), (b - a, f"That is {b_name} without the shared people.")]
    return ask(f"{a_name} = {show(a)} and {b_name} = {show(b)}. Who is in {words}?", show(right), [(show(s), why) for s, why in choices if s != right],
               "At least one = union. Both = intersection. Only = take the shared ones out.", [f"The shared people are {show(a & b)}.", f"Now read the words again: '{words}'.", f"That gives {show(right)}."])


def write_as_set(r):
    """This recipe turns a list with a repeat into a correct set."""
    codes = r.sample(["AI", "PY", "DM", "CE", "ET", "ML"], 3)
    text = ", ".join(codes)
    return ask(f"A list has the codes {codes[0]}, {codes[1]}, {codes[0]}, {codes[2]}. Which one writes it correctly as a set?", f"{{{text}}}",
               [(f"{{{codes[0]}, {codes[1]}, {codes[0]}, {codes[2]}}}", "A set lists each item once. Cross out the repeat."), (f"({text})", "Round brackets show an ordered list, not a set."), (f"[{text}]", "Square brackets are not set brackets in maths.")],
               "A set uses curly brackets { } and has no repeats.", [f"Cross out the second {codes[0]}.", "Put curly brackets around what is left.", f"{{{text}}}"])


def outside_count(r):
    """This recipe counts the people outside a set."""
    everyone, done = r.randint(30, 60), r.randint(12, 28)
    return ask(f"A class has {everyone} students. Set A is the {done} who finished the quiz. How many are in the complement of A?", str(everyone - done),
               [(str(done), "Those are the ones IN A."), (str(everyone), "That is the whole class."), (str(everyone + done), "Take away, do not add.")],
               "Complement means everyone who is NOT in A.", [f"Start with everyone: {everyone}.", f"Take away A: {done}.", f"{everyone} − {done} = {everyone - done}."])


# ---------- Relations, functions and counting told as stories ----------
def relation_story(r):
    """This recipe names the property of an everyday relation."""
    right, story, why = r.choice([
        ("Symmetric", "'is sitting beside'", "If Ann is beside Bob, then Bob is beside Ann."), ("Symmetric", "'is married to'", "It always goes both ways."),
        ("Symmetric", "'shares a desk with' (two different people)", "If Ann shares with Bob, Bob shares with Ann."), ("Transitive", "'is taller than'", "Taller than someone taller means taller still."),
        ("Transitive", "'was born before'", "Before someone who was before means before."), ("Transitive", "'finished the race ahead of'", "Ahead of someone who is ahead means ahead.")])
    meaning = {"Reflexive": "Reflexive needs everyone to be linked to themselves. That does not happen here.", "Symmetric": "Symmetric needs every link to go back. It does not go back here.",
               "Transitive": "Transitive needs a → b and b → c to always give a → c. It can fail here.", "A function": "One person can be linked to many others or to none, so it is not a function."}
    return ask(f"A relation on a group of people is {story}. Which word MUST be true of it?", right, [(name, text) for name, text in meaning.items() if name != right],
               "Reflexive = to yourself. Symmetric = goes back. Transitive = a chain has a shortcut.", ["Does everyone link to themselves?", "Does every link go back? Does every chain have a shortcut?", why])


def relation_check(r):
    """This recipe tests a small relation for all three properties."""
    points = (1, 2, 3)
    pairs = {pair for pair in it.product(points, repeat=2) if r.random() < 0.5}
    tests = {"Reflexive": all((a, a) in pairs for a in points), "Symmetric": all((b, a) in pairs for a, b in pairs),
             "Transitive": all((a, d) in pairs for a, b in pairs for c, d in pairs if b == c)}
    have = [name for name, passed in tests.items() if passed]
    if len(have) != 1:
        return relation_check(r)
    reasons = {"Reflexive": lambda: f"({next(a for a in points if (a, a) not in pairs)},{next(a for a in points if (a, a) not in pairs)}) is missing.",
               "Symmetric": lambda: "({0},{1}) is there but ({1},{0}) is missing.".format(*min((a, b) for a, b in pairs if (b, a) not in pairs)),
               "Transitive": lambda: "({0},{1}) and ({1},{2}) are there but ({0},{2}) is missing.".format(*min((a, b, d) for a, b in pairs for c, d in pairs if b == c and (a, d) not in pairs))}
    wrong = [(name, reasons[name]()) for name in tests if name not in have] + [("None of these", f"It does pass one test: {have[0].lower()}.")]
    listed = "{" + ", ".join(f"({a},{b})" for a, b in sorted(pairs)) + "}"
    return ask(f"R = {listed} on the set {{1, 2, 3}}. Which property does R have?", have[0], wrong, "Look for one missing pair. One missing pair is enough to fail a test.",
               ["Reflexive needs (1,1), (2,2) and (3,3).", "Symmetric needs every pair to have its reverse.", "Transitive needs a shortcut for every chain.", f"Only the {have[0].lower()} test passes."])


def function_story(r):
    """This recipe spots an everyday rule that is a function."""
    owner, item = r.choice([("student", "ID number"), ("car", "licence plate"), ("country", "capital city"), ("parcel", "tracking number"), ("book", "ISBN"), ("house", "street address")])
    return ask(f"Each {owner} is matched with its one {item}. Why is this a function?", f"Every {owner} has exactly one {item}",
               [(f"Every {item} is a number", "What the outputs look like does not matter."), (f"There are more {plural(owner) if owner != 'country' else 'countries'} than rules", "Counting them does not make it a function."),
                (f"Some {owner} has two of them", "Two outputs for one input would BREAK the function rule.")],
               "A function gives every input exactly one output.", [f"The input is the {owner}. The output is the {item}.", "Does every input have an output? Yes.", "Does any input have two? No. So it is a function."])


def function_kind(r):
    """This recipe decides between one-to-one, onto, both and neither."""
    size_a, size_b = r.choice([(3, 3), (3, 4), (4, 3), (4, 4)])
    outputs = [r.choice("wxyz"[:size_b]) for _ in range(size_a)]
    injective, onto = len(set(outputs)) == size_a, len(set(outputs)) == size_b
    names = {(True, True): "Both one-to-one and onto", (True, False): "One-to-one but not onto", (False, True): "Onto but not one-to-one", (False, False): "Neither one-to-one nor onto"}
    right = names[(injective, onto)]
    first = "every output is used by one input only, so it IS one-to-one" if injective else "two inputs share an output, so it is NOT one-to-one"
    second = "every output is used, so it IS onto" if onto else "an output is left over, so it is NOT onto"
    figure = {"kind": "map", "left": [str(i + 1) for i in range(size_a)], "right": list("wxyz"[:size_b]), "links": [[i, "wxyz".index(o)] for i, o in enumerate(outputs)]}
    listed = ", ".join(f"f({i + 1}) = {o}" for i, o in enumerate(outputs))
    return ask(f"f goes from {show(range(1, size_a + 1))} to {show('wxyz'[:size_b])} with {listed}. What kind of function is it?", right,
               [(name, f"Look again: {first}; {second}.") for name in names.values() if name != right], "One-to-one: no sharing. Onto: nothing left over.",
               [capital(first) + ".", capital(second) + ".", f"So the answer is: {right.lower()}."], figure)


def order_or_not(r):
    """This recipe asks for a permutation or a combination and its value."""
    n, k = r.randint(6, 10), r.choice([2, 3])
    ordered = r.random() < 0.5
    arranged, chosen = math.perm(n, k), math.comb(n, k)
    group = r.choice(["students", "songs", "books", "runners"])
    words = f"put {k} of them in order: first, second{', third' if k == 3 else ''}" if ordered else f"pick a group of {k} of them, in no order"
    right = f"{n}P{k} = {arranged}" if ordered else f"{n}C{k} = {chosen}"
    wrong = [(f"{n}C{k} = {chosen}", "This ignores the order, but first and second are different places.") if ordered else (f"{n}P{k} = {arranged}", "This counts the same group again in every order."),
             (f"{n} × {k} = {n * k}", "Do not just multiply the two numbers."), (f"{n}^{k} = {n ** k}", "This lets the same one be picked twice.")]
    return ask(f"There are {n} {group}. You must {words}. How many ways?", right, wrong, "Order matters: P. Order does not matter: C.",
               ["Ask: if I swap two of them, is it a different answer?", "Yes, so use P." if ordered else "No, so use C.",
                f"{' × '.join(str(n - i) for i in range(k))} = {arranged}" + ("." if ordered else f", then divide by {math.factorial(k)} to get {chosen}.")])


def outfit(r):
    """This recipe multiplies choices in a daily-life story."""
    shirts, trousers, shoes = r.randint(3, 7), r.randint(2, 5), r.randint(2, 4)
    total = len(list(it.product(range(shirts), range(trousers), range(shoes))))
    return ask(f"You have {shirts} shirts, {trousers} trousers and {shoes} pairs of shoes. How many different outfits can you make?", str(total),
               [(str(shirts + trousers + shoes), "You wear one of EACH, so multiply, do not add."), (str(shirts * trousers), "This leaves out the shoes."), (str(shirts * trousers + shoes), "The shoes must be multiplied too.")],
               "AND means multiply.", ["Shirt AND trousers AND shoes: three choices, one after the other.", f"{shirts} × {trousers} × {shoes} = {total}."],
               {"kind": "slots", "boxes": [["shirts", str(shirts)], ["trousers", str(trousers)], ["shoes", str(shoes)]], "sign": "×"})


LOGIC = [spot_proposition, negate_every, negate_some, words_to_symbols, formula_value, table_rows, table_column, count_records, promise_broken, promise_kept, both_ways, false_when, flip_brackets, contrapositive]
PER_TOPIC = 5
STORY_RECIPES = [[club_words, club_lists, write_as_set, outside_count], [relation_story, relation_check], [function_story, function_kind], [outfit], [order_or_not]]


def pick_questions(recipes, how_many, r, seen):
    """This function takes questions from different recipes, and skips a recipe that has no new question left."""
    questions = []
    for recipe in r.sample(recipes, len(recipes)):
        if len(questions) == how_many:
            break
        try:
            questions.append(good_question(recipe, r, seen))
        except ValueError:
            continue
    return questions


def make_exam_style_test(r, seen):
    """This function makes one 30-question test in study order: sets, logic, relations, functions, counting, permutations and combinations."""
    test = []
    for basics, stories in zip(RECIPES, STORY_RECIPES):
        told = pick_questions(stories, 2, r, seen)
        test.append(pick_questions(basics, PER_TOPIC - len(told), r, seen) + told)
    test.insert(1, pick_questions(LOGIC, PER_TOPIC, r, seen))
    return test
