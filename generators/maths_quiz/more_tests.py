"""This file makes extra maths tests: each recipe writes one kind of question with new numbers and works out the answer in Python."""
import itertools as it
import math

from questions import ask

NAMES = ["Ann", "Bob", "Cy", "Dee", "Eve", "Finn"]


def show(items):
    """This function writes a set with its items in order."""
    return "{" + ", ".join(str(item) for item in sorted(items)) + "}" if items else "∅"


def pairs_text(pairs):
    """This function writes a relation as a set of pairs."""
    return "{" + ", ".join(f"({a},{b})" for a, b in sorted(pairs)) + "}"


def gap(items):
    """This function writes items with spaces, for inside a picture."""
    return "  ".join(str(item) for item in sorted(items))


def times(numbers):
    """This function writes numbers with × between them."""
    return " × ".join(str(number) for number in numbers)


def down(start, how_many):
    """This function lists numbers counting down, like 5, 4, 3."""
    return [start - i for i in range(how_many)]


def slots(labels, numbers):
    """This function describes the picture of boxes multiplied together."""
    return {"kind": "slots", "boxes": [[label, f"{number:,}"] for label, number in zip(labels, numbers)], "sign": "×"}


def two_sets(r):
    """This function picks two sets that overlap, each with something of its own."""
    numbers = r.sample(range(1, 10), r.choice([5, 6]))
    only_a, both, only_b = set(numbers[:2]), set(numbers[2:-2]), set(numbers[-2:])
    return only_a | both, only_b | both


def venn(a, b, on):
    """This function describes the Venn picture for two sets."""
    return {"kind": "venn", "left": gap(a - b), "mid": gap(a & b), "right": gap(b - a), "on": on}


# ---------- Sets ----------
def member(r):
    """This recipe asks which 'is in' statement is true."""
    items = sorted(r.sample(range(1, 20), 4))
    inside, other, outside = items[1], items[3], r.choice([n for n in range(1, 20) if n not in items])
    return ask(f"A = {show(items)}. Which statement is true?", f"{inside} ∈ A",
               [(f"{outside} ∈ A", f"{outside} is not in the list."), (f"{other} ∉ A", f"∉ means 'is not in', but {other} is in the list."),
                (f"{{{inside}}} ∈ A", f"{inside} is a member, but {{{inside}}} is a set holding {inside}. It is a subset, not a member.")],
               "∈ means 'is in the set'. ∉ means 'is not in the set'.",
               [f"Read {inside} ∈ A as '{inside} is in A'.", f"Look in the list: {show(items)}.", f"{inside} is there, so it is true."])


def repeats(r):
    """This recipe asks for the size of a set written with repeats."""
    base = sorted(r.sample(range(1, 10), r.choice([3, 4, 5])))
    written = sorted(base + r.sample(base, 2))
    size = len(set(written))
    return ask(f"How many elements are in the set {{{', '.join(map(str, written))}}}?", str(size),
               [(str(size + 2), "This counts the repeats. A set counts each item once only."), (str(size + 1), "One repeat is still being counted."),
                (str(size - 2), "This throws away the repeated numbers completely. Keep one of each.")],
               "A set never counts the same thing twice.",
               [f"Cross out the repeats: {show(base)}.", f"Count what is left: {size} elements."])


def union(r):
    """This recipe asks for A ∪ B."""
    a, b = two_sets(r)
    return ask(f"A = {show(a)} and B = {show(b)}. What is A ∪ B?", show(a | b),
               [(show(a & b), "That is the intersection: only what they share."), (show(a ^ b), "This leaves out the shared items. Union keeps them."),
                (show(a - b), "That is A − B: in A but not in B.")],
               "∪ means 'in A or in B or in both': put everything together.",
               [f"Start with all of A: {show(a)}.", f"Add what is new from B: {show(b - a)}.", f"A ∪ B = {show(a | b)}. Write shared items once."], venn(a, b, "lmr"))


def intersection(r):
    """This recipe asks for A ∩ B."""
    a, b = two_sets(r)
    return ask(f"A = {show(a)} and B = {show(b)}. What is A ∩ B?", show(a & b),
               [(show(a | b), "That is the union: everything together."), (show(a - b), "Those are only in A."), (show(b - a), "Those are only in B.")],
               "∩ means 'in both sets'.",
               [f"Go through A: {show(a)}.", "Keep an item only if it is in B too.", f"A ∩ B = {show(a & b)}."], venn(a, b, "m"))


def difference(r):
    """This recipe asks for B − A, or A − B."""
    a, b = two_sets(r)
    if r.random() < .5:
        return ask(f"A = {show(a)} and B = {show(b)}. What is B − A?", show(b - a),
                   [(show(a - b), "That is A − B. The order matters."), (show(a & b), "That is what they share. Those get taken away."),
                    (show(a ^ b), "This also keeps items that are only in A.")],
                   "B − A means 'start with B, then take away anything that is in A'.",
                   [f"Start with B: {show(b)}.", f"Take out what is also in A: {show(a & b)}.", f"What is left is {show(b - a)}."], venn(a, b, "r"))
    return ask(f"A = {show(a)} and B = {show(b)}. What is A − B?", show(a - b),
               [(show(b - a), "That is B − A. The order matters."), (show(a & b), "That is what they share. Those get taken away."),
                (show(a ^ b), "This also keeps items that are only in B.")],
               "A − B means 'start with A, then take away anything that is in B'.",
               [f"Start with A: {show(a)}.", f"Take out what is also in B: {show(a & b)}.", f"What is left is {show(a - b)}."], venn(a, b, "l"))


def complement(r):
    """This recipe asks for A′."""
    top = r.choice([6, 7, 8])
    everything = set(range(1, top + 1))
    a = set(r.sample(sorted(everything), 3))
    return ask(f"U = {show(everything)} and A = {show(a)}. What is A′?", show(everything - a),
               [(show(a), "That is A itself."), (show(everything), "That is all of U, including A."), ("∅", "The complement is empty only when A is the whole of U.")],
               "The complement A′ is everything in U that is NOT in A.",
               [f"Write U: {show(everything)}.", f"Cross out everything in A: {show(a)}.", f"What is left is {show(everything - a)}."])


def subset(r):
    """This recipe asks which set is a subset."""
    letters = r.sample("abcdefgh", 6)
    big, strangers = sorted(letters[:4]), letters[4:]
    good = set(r.sample(big, 2))
    return ask(f"Which set is a subset of {show(big)}?", show(good),
               [(show({big[0], strangers[0]}), f"{strangers[0]} is not in the big set."), (show(set(big) | {strangers[1]}), f"This has an extra item, {strangers[1]}."),
                (show(set(strangers)), "Neither of these is in the big set.")],
               "A subset uses only items from the bigger set. It brings in nothing new.",
               [f"Check each item in {show(good)}.", f"Both are in {show(big)}.", "Nothing new came in, so it is a subset."])


def subset_count(r):
    """This recipe asks how many subsets a set has."""
    size = r.choice([2, 4, 5])
    items = sorted(r.sample("abcdefgh", size))
    total = sum(1 for n in range(size + 1) for _ in it.combinations(items, n))
    return ask(f"How many subsets does {show(items)} have, counting the empty set and the set itself?", str(total),
               [(str(total - 1), "This leaves one out. Count both the empty set and the whole set."), (str(size * 2 + (2 if size == 2 else 0)), "Do not multiply by 2 just once or add on. Multiply 2 by itself, once for each item."),
                (str(size), "That is how many elements it has.")],
               "Each item is in or out: 2 choices. With n items the answer is 2ⁿ.",
               [f"There are {size} items.", f"Each one has 2 choices: {times([2] * size)}.", f"That makes {total}."], slots(items, [2] * size) if size <= 4 else None)


def proper_subsets(r):
    """This recipe asks how many proper subsets a set has."""
    size = r.choice([2, 3, 4, 5])
    total = 2 ** size
    return ask(f"A set has {size} elements. How many PROPER subsets does it have? (Proper means not the whole set itself.)", str(total - 1),
               [(str(total), "That is all the subsets. A proper subset cannot be the whole set."), (str(total - 2), "This also removes the empty set. The empty set IS a proper subset here."),
                (str(total + 1), "Take away 1; do not add 1.")],
               "Count all the subsets with 2ⁿ, then take away 1 for the set itself.",
               [f"All subsets: {times([2] * size)} = {total}.", "One of those is the whole set, which is not proper.", f"{total} − 1 = {total - 1}."])


def group_numbers(r):
    """This function picks sizes for two groups that overlap."""
    both, only_a, only_b = r.randint(3, 9), r.randint(5, 15), r.randint(4, 14)
    subjects = r.choice([("Python", "Maths"), ("football", "cricket"), ("tea", "coffee"), ("Spanish", "French"), ("swimming", "running")])
    return both, only_a, only_b, subjects


def at_least_one(r):
    """This recipe uses the union counting rule."""
    both, only_a, only_b, (x, y) = group_numbers(r)
    a, b, total = only_a + both, only_b + both, only_a + only_b + both
    return ask(f"In a group, {a} people like {x}, {b} like {y}, and {both} like both. How many like at least one of them?", str(total),
               [(str(a + b), f"{a} + {b} counts the {both} 'both' people two times."), (str(a + b + both), f"This adds the {both} again. Take it away."),
                (str(only_a + only_b), f"This is exactly one. It leaves out the {both} who like both.")],
               "Add the two groups, then take away the overlap once.",
               [f"Add: {a} + {b} = {a + b}.", f"The {both} who like both were counted twice, so take away {both} once.", f"{a + b} − {both} = {total}.",
                f"Check with the picture: {only_a} + {both} + {only_b} = {total}."],
               {"kind": "venn", "left": str(only_a), "mid": str(both), "right": str(only_b), "on": "lmr", "names": [x.capitalize(), y.capitalize()]})


def only_one_group(r):
    """This recipe asks how many are in the first group only."""
    both, only_a, only_b, (x, y) = group_numbers(r)
    a, b = only_a + both, only_b + both
    return ask(f"In a group, {a} people like {x}, {b} like {y}, and {both} like both. How many like {x} but NOT {y}?", str(only_a),
               [(str(a), f"This still includes the {both} who like both."), (str(only_b), f"Those like {y} but not {x}."), (str(both), "Those like both.")],
               "'Only' means take away the people who like both.",
               [f"{a} people like {x}.", f"{both} of them also like {y}.", f"{a} − {both} = {only_a}."],
               {"kind": "venn", "left": str(only_a), "mid": str(both), "right": str(only_b), "on": "l", "names": [x.capitalize(), y.capitalize()]})


def neither(r):
    """This recipe asks how many are in neither group."""
    both, only_a, only_b, (x, y) = group_numbers(r)
    a, b, inside, out = only_a + both, only_b + both, only_a + only_b + both, r.randint(2, 9)
    return ask(f"There are {inside + out} people. {a} like {x}, {b} like {y}, and {both} like both. How many like NEITHER?", str(out),
               [(str(inside), "Those like at least one. You want the people left over."), (str(out + both), f"The {both} who like both do like something, so they are not 'neither'."),
                (str(inside + out - a), f"This takes away only the {x} group.")],
               "First find how many like at least one. Everyone else likes neither.",
               [f"At least one: {a} + {b} − {both} = {inside}.", f"Everyone: {inside + out}.", f"{inside + out} − {inside} = {out}."])


def de_morgan(r):
    """This recipe asks for (A ∪ B)′ or (A ∩ B)′."""
    everything, (a, b) = set(range(1, 10)), two_sets(r)
    if r.random() < .5:
        return ask(f"U = {show(everything)}, A = {show(a)} and B = {show(b)}. What is (A ∪ B)′?", show(everything - (a | b)),
                   [(show(a | b), "That is A ∪ B. You still have to take the complement."), (show(everything - (a & b)), "That is (A ∩ B)′: 'both' instead of 'or'."), (show(a & b), "That is A ∩ B.")],
                   "Do the brackets first. Then ′ means 'everything else in U'.",
                   [f"Brackets first: A ∪ B = {show(a | b)}.", f"Everything in U that is not there: {show(everything - (a | b))}.", "De Morgan's law says this is the same as A′ ∩ B′."])
    return ask(f"U = {show(everything)}, A = {show(a)} and B = {show(b)}. What is (A ∩ B)′?", show(everything - (a & b)),
               [(show(a & b), "That is A ∩ B. You still have to take the complement."), (show(everything - (a | b)), "That is (A ∪ B)′: 'or' instead of 'both'."), (show(a | b), "That is A ∪ B.")],
               "Do the brackets first. Then ′ means 'everything else in U'.",
               [f"Brackets first: A ∩ B = {show(a & b)}.", f"Everything in U that is not there: {show(everything - (a & b))}.", "De Morgan's law says this is the same as A′ ∪ B′."])


def symmetric_difference(r):
    """This recipe asks for items in exactly one set."""
    a, b = two_sets(r)
    return ask(f"A = {show(a)} and B = {show(b)}. Which items are in exactly ONE of the sets? (This is A △ B, the symmetric difference.)", show(a ^ b),
               [(show(a | b), "This includes the shared items, which are in two sets."), (show(a & b), "Those are in both sets."), (show(a - b), "This forgets the items that are only in B.")],
               "Keep what is only in A and what is only in B. Throw away what they share.",
               [f"Only in A: {show(a - b)}.", f"Only in B: {show(b - a)}.", f"Put them together: {show(a ^ b)}."], venn(a, b, "lr"))


def set_builder(r):
    """This recipe turns set-builder form into a list."""
    low = r.randint(1, 6)
    high = low + r.choice([4, 5])
    inside = [n for n in range(low, high + 1) if low < n < high]
    return ask(f"Which list is the same as {{x : x is a whole number and {low} < x < {high}}}?", show(inside),
               [(show(range(low, high + 1)), f"This includes {low} and {high}. The sign < leaves the ends out."), (show(range(low, high)), f"{low} is not greater than {low}."),
                (show(range(low + 1, high + 1)), f"{high} is not less than {high}.")],
               "Read it as 'all x such that…'. < means strictly less than, so the end numbers are left out.",
               [f"x must be bigger than {low}, so start at {low + 1}.", f"x must be smaller than {high}, so stop at {high - 1}.", f"The set is {show(inside)}."])


# ---------- Relations ----------
def product_size(r):
    """This recipe asks for the size of A × B."""
    m, n = r.sample(range(3, 9), 2)
    return ask(f"A has {m} elements and B has {n} elements. How many ordered pairs are in A × B?", str(m * n),
               [(str(m + n), f"This adds {m} + {n}. Multiply, because every A item meets every B item."), (str(m * m), f"This is {m} × {m}. B has {n}."), (str(n * n), f"This is {n} × {n}. A has {m}.")],
               "A × B makes every possible pair: one from A, one from B.",
               [f"Each element of A makes {n} pairs.", f"There are {m} elements in A.", f"{m} × {n} = {m * n}."], slots(["from A", "from B"], [m, n]))


def product_pair(r):
    """This recipe asks which pair is in A × B."""
    numbers, letters = sorted(r.sample(range(1, 10), 2)), sorted(r.sample("pqrstxyz", 2))
    a, b = r.choice(numbers), r.choice(letters)
    return ask(f"A = {show(numbers)} and B = {show(letters)}. Which pair is in A × B?", f"({a}, {b})",
               [(f"({b}, {a})", "This is backwards. The A item must come first."), (f"({numbers[0]}, {numbers[1]})", "Both items are from A. The second must be from B."), (f"({letters[0]}, {letters[1]})", "Both items are from B. The first must be from A.")],
               "In A × B the first place is from A and the second place is from B.",
               [f"First place: {a} is in A.", f"Second place: {b} is in B.", f"So ({a}, {b}) is in A × B."])


def list_relation(r):
    """This recipe asks for the pairs of a 'bigger' or 'smaller' relation."""
    items = sorted(r.sample(range(1, 10), 3))
    less = r.random() < .4
    word = "is less than" if less else "is greater than"
    good = {(a, b) for a in items for b in items if (a < b if less else a > b)}
    missing = sorted(good)[1]
    return ask(f"On the set {show(items)}, R is '{word}'. Which set of pairs is R?", pairs_text(good),
               [(pairs_text({(b, a) for a, b in good}), "Every pair is backwards."), (pairs_text({(a, a) for a in items}), f"No number {word} itself."),
                (pairs_text(good - {missing}), f"This forgets ({missing[0]},{missing[1]}), and {missing[0]} {word} {missing[1]}.")],
               f"Read (a, b) as 'a {word} b'. Keep the pair only if that is true.",
               [f"{a} {word} {b}: keep ({a},{b})." for a, b in sorted(good)] + [f"R = {pairs_text(good)}."])


def missing_reflexive(r):
    """This recipe asks which pair makes a relation reflexive."""
    items = sorted(r.sample(range(1, 10), 3))
    lost = r.choice(items)
    others = [n for n in items if n != lost]
    relation = {(n, n) for n in others} | {(others[0], lost)}
    return ask(f"On the set {show(items)}, R = {pairs_text(relation)}. Which pair must be added to make R reflexive?", f"({lost},{lost})",
               [(f"({lost},{others[0]})", "That would help make it symmetric."), (f"({others[0]},{others[1]})", "Reflexive is only about pairs like (a, a)."), ("None, it is already reflexive", f"{lost} has no pair with itself yet.")],
               "Reflexive means everybody is paired with themselves.",
               ["We need " + ", ".join(f"({n},{n})" for n in items) + ".", "R has " + " and ".join(f"({n},{n})" for n in others) + ".", f"({lost},{lost}) is missing, so add it."])


def missing_symmetric(r):
    """This recipe asks which pair makes a relation symmetric."""
    a, b, c = r.sample(range(1, 10), 3)
    relation = {(a, b), (b, a), (a, c)}
    return ask(f"R = {pairs_text(relation)}. Which pair must be added to make R symmetric?", f"({c},{a})",
               [(f"({a},{a})", "That is for reflexive."), (f"({b},{c})", "This is not the reverse of any pair in R."), (f"({c},{c})", "That is for reflexive too.")],
               "Symmetric means if (a, b) is there, its reverse (b, a) must be there too.",
               [f"({a},{b}) has its reverse ({b},{a}). Good.", f"({a},{c}) needs its reverse, ({c},{a}).", f"({c},{a}) is missing, so add it."])


def missing_transitive(r):
    """This recipe asks which pair makes a relation transitive."""
    a, b, c = r.sample(range(1, 10), 3)
    return ask(f"R = {{({a},{b}), ({b},{c})}}. Which pair must be added to make R transitive?", f"({a},{c})",
               [(f"({c},{a})", f"This goes backwards. Follow the arrows: {a} → {b} → {c}."), (f"({b},{a})", "That is a reverse pair, which is for symmetric."), (f"({a},{a})", "That is for reflexive.")],
               "Transitive is a shortcut rule: if a → b and b → c, then a → c.",
               [f"({a},{b}) says {a} → {b}.", f"({b},{c}) says {b} → {c}.", f"So there must be a shortcut {a} → {c}, which is ({a},{c})."], {"kind": "chain", "items": [str(a), str(b), str(c)]})


def equivalence(r):
    """This recipe asks which everyday relation is an equivalence relation."""
    good = r.choice(["has the same birthday as", "lives in the same parish as", "has the same first letter in their name as", "is in the same class group as"])
    bad = r.sample([("is older than", "Not reflexive: you are not older than yourself."), ("is the mother of", "Not symmetric: your mother is not your child."),
                    ("has met", "Not always transitive: Ann met Bob and Bob met Cy, but Ann may not have met Cy."), ("is shorter than", "Not symmetric: if Ann is shorter than Bob, Bob is not shorter than Ann."),
                    ("lives within one mile of", "Not always transitive: two short steps can add up to more than a mile.")], 3)
    return ask("Which relation on a group of people is an equivalence relation? (Each person is in one parish and one class group.)", good, bad,
               "It must pass three tests: reflexive, symmetric and transitive. Look for 'the same as'.",
               [f"Reflexive: a person {good} themselves. Yes.", "Symmetric: it works both ways round. Yes.", "Transitive: if Ann matches Bob and Bob matches Cy, Ann matches Cy. Yes.", "All three pass."])


def matrix_entry(r):
    """This recipe asks what a matrix entry means."""
    row, column = r.sample(range(1, 5), 2)
    value = r.choice([0, 1])
    yes, no = f"({row},{column}) is in the relation", f"({row},{column}) is not in the relation"
    return ask(f"In a relation matrix for {{1, 2, 3, 4}}, row {row}, column {column} is {value}. What does that tell you?", yes if value else no,
               [(no if value else yes, f"{value} means {'yes, it is in' if value else 'no, it is not in'} the relation."), (f"({column},{row}) is in the relation", f"That would be row {column}, column {row}. Row comes first."),
                (f"The relation has {row + column} pairs", "One entry is about one pair only.")],
               "Row is the first number. Column is the second. 1 means yes and 0 means no.",
               [f"Row {row} gives the first number, column {column} gives the second: ({row},{column}).", f"The entry is {value}, which means {'yes' if value else 'no'}.", f"So {yes if value else no}."])


def matrix_ones(r):
    """This recipe asks how many ones a relation's matrix has."""
    pairs = set(r.sample(list(it.product(range(1, 4), repeat=2)), r.choice([4, 5])))
    return ask(f"On {{1, 2, 3}}, R = {pairs_text(pairs)}. How many 1s are in its 3 × 3 matrix?", str(len(pairs)),
               [(str(9 - len(pairs)), "That is how many 0s there are."), ("9", "That is all the boxes, 1s and 0s together."), ("3", "That is the number of rows.")],
               "Each pair in R puts one 1 in the matrix. Every other box is 0.",
               [f"Count the pairs in R: {len(pairs)}.", "Each pair fills one box with a 1.", f"So there are {len(pairs)} ones and {9 - len(pairs)} zeros."])


def relation_count(r):
    """This recipe asks how many relations there are between two sets."""
    m, n = r.choice([(1, 3), (2, 3), (3, 1), (3, 2), (1, 2), (2, 1), (1, 4), (4, 1)])
    cells = m * n
    total = 2 ** cells
    return ask(f"A has {m} element{'s' * (m > 1)} and B has {n} element{'s' * (n > 1)}. How many different relations are there from A to B?", str(total),
               [(str(cells), "That is the number of pairs. Each pair can be in or out."), (str(total // 2), "This is one 2 short. Use a 2 for every pair."), (str(total * 2), "This has one 2 too many.")],
               "First count the pairs. Then each pair has 2 choices: in or out.",
               [f"Number of pairs: {m} × {n} = {cells}.", f"Each pair is in or out: {times([2] * cells)}.", f"That makes {total}."])


def which_symmetric(r):
    """This recipe asks which relation is symmetric."""
    a, b, c = sorted(r.sample(range(1, 10), 3))
    return ask("Which relation is symmetric?", pairs_text({(a, b), (b, a), (c, c)}),
               [(pairs_text({(a, b), (b, c)}), f"({a},{b}) is there but ({b},{a}) is not."), (pairs_text({(a, a), (a, c)}), f"({a},{c}) is there but ({c},{a}) is not."),
                (pairs_text({(a, b), (b, a), (b, c)}), f"({b},{c}) is there but ({c},{b}) is not.")],
               "Symmetric: every pair must have its reverse. A pair like (3,3) is its own reverse.",
               [f"({a},{b}) has its reverse ({b},{a}).", f"({c},{c}) is its own reverse.", "Nothing is missing, so it is symmetric."])


def which_partial_order(r):
    """This recipe asks which relation is a partial order."""
    good = r.choice(["≤ on numbers", "≥ on numbers", "⊆ on sets", "= on numbers"])
    bad = r.sample([("< on numbers", "Not reflexive: 3 < 3 is false."), ("≠ on numbers", "Not reflexive: 3 ≠ 3 is false."), ("'is the same age as' on people", "Not antisymmetric: two different people can be the same age."),
                    ("'is a friend of' on people", "Not antisymmetric: two different people can be friends with each other.")], 3)
    sign = good[0]
    return ask("Which of these is a partial order?", good, bad,
               "A partial order is reflexive, antisymmetric and transitive.",
               [f"Reflexive: x {sign} x is always true.", f"Antisymmetric: if x {sign} y and y {sign} x, they are the same.", f"Transitive: if x {sign} y and y {sign} z, then x {sign} z.", "All three pass."])


def reflexive_minimum(r):
    """This recipe asks for the fewest pairs in a reflexive relation."""
    size = r.randint(3, 8)
    return ask(f"A set has {size} elements. What is the SMALLEST number of pairs a reflexive relation on it can have?", str(size),
               [("0", "With no pairs, nobody is paired with themselves."), ("1", "One pair covers only one element. Every element needs its own."), (str(size * size), "That is every possible pair: the largest number, not the smallest.")],
               "Reflexive means every element must have its own (a, a) pair.",
               [f"There are {size} elements.", "Each one needs one pair with itself.", f"So at least {size} pairs are needed, and {size} is enough."])


# ---------- Functions ----------
def which_function(r):
    """This recipe asks which set of pairs is a function."""
    x, y, z = sorted(r.sample(range(1, 10), 3))
    p, q = sorted(r.sample("abcdef", 2))
    return ask(f"Which set of pairs is a function from {show([x, y, z])} to {show([p, q])}?", pairs_text({(x, q), (y, p), (z, q)}),
               [(pairs_text({(x, p), (x, q), (y, p), (z, p)}), f"Input {x} has two outputs, {p} and {q}."), (pairs_text({(x, p), (y, q)}), f"Input {z} has no output."),
                (pairs_text({(x, p), (z, p), (z, q)}), f"Input {z} has two outputs, and {y} has none.")],
               "In a function every input has exactly one output. Two inputs MAY share an output.",
               [f"{x} goes to {q} only.", f"{y} goes to {p} only.", f"{z} goes to {q} only. Sharing {q} is allowed.", "Every input has exactly one arrow."],
               {"kind": "map", "left": [str(x), str(y), str(z)], "right": [p, q], "links": [[0, 1], [1, 0], [2, 1]]})


def domain_or_range(r):
    """This recipe asks for the domain or the range of a list of pairs."""
    xs, ys = sorted(r.sample(range(1, 6), 3)), r.sample(range(6, 15), 2)
    pairs = {(xs[0], ys[0]), (xs[1], ys[1]), (xs[2], ys[0])}
    want_range = r.random() < .5
    good, other = (set(ys), set(xs)) if want_range else (set(xs), set(ys))
    name, place = ("range", "second") if want_range else ("domain", "first")
    return ask(f"f = {pairs_text(pairs)}. What is the {name} of f?", show(good),
               [(show(other), "That is the domain: the inputs." if want_range else "That is the range: the outputs."), (show(set(xs) | set(ys)), "This mixes inputs and outputs."), (pairs_text(pairs), "That is the whole function.")],
               "Domain = the inputs (first numbers). Range = the outputs that are used (second numbers).",
               [f"Take the {place} number of each pair.", f"They are {', '.join(str(p[1 if want_range else 0]) for p in sorted(pairs))}.", f"Write each once: {show(good)}."])


def evaluate(r):
    """This recipe asks for f(n) with a straight-line rule."""
    m, c, n = r.randint(2, 6), r.randint(1, 9), r.randint(2, 9)
    value = m * n + c
    return ask(f"f(x) = {m}x + {c}. What is f({n})?", str(value),
               [(str(m * (n + c)), f"This adds first: {m} × ({n} + {c}). Multiply before you add."), (str(m + n + c), f"This adds everything. {m}x means {m} TIMES x."), (str(m * n), f"This forgets to add {c}.")],
               f"Put {n} where you see x. {m}x means {m} times x.",
               [f"f({n}) = {m} × {n} + {c}.", f"Multiply first: {m} × {n} = {m * n}.", f"Then add: {m * n} + {c} = {value}."])


def evaluate_square(r):
    """This recipe asks for f(n) with a square."""
    n, c = r.randint(3, 9), r.randint(1, 9)
    return ask(f"f(x) = x² + {c}. What is f({n})?", str(n * n + c),
               [(str(2 * n + c), f"{n}² is {n} × {n}, not {n} × 2."), (str((n + c) ** 2), f"This adds first, then squares. Only the {n} is squared."), (str(n * n), f"This forgets to add {c}.")],
               "x² means x times x. Do the square before you add.",
               [f"f({n}) = {n}² + {c}.", f"{n}² = {n} × {n} = {n * n}.", f"{n * n} + {c} = {n * n + c}."])


def solve_input(r):
    """This recipe asks which input gives a known output."""
    m, c, x = r.randint(2, 6), r.randint(1, 9), r.randint(2, 9)
    y = m * x + c
    return ask(f"f(x) = {m}x + {c}. Which x gives f(x) = {y}?", str(x),
               [(str(m * y + c), f"This puts {y} in as the input. {y} is the output."), (str(y - c), f"You took away {c}, but still have to divide by {m}."), (str(x + c), f"You forgot to take away the {c}.")],
               "You know the answer and want the input. Work backwards.",
               [f"{m}x + {c} = {y}.", f"Take away {c}: {m}x = {y - c}.", f"Divide by {m}: x = {x}.", f"Check: {m} × {x} + {c} = {y}."])


def one_to_one(r):
    """This recipe asks which function is one-to-one."""
    x, y, z = sorted(r.sample(range(1, 10), 3))
    p, q, s = sorted(r.sample("abcdefgh", 3))

    def rule(*outputs):
        """This function writes the arrows of one function."""
        return ", ".join(f"{i} → {o}" for i, o in zip((x, y, z), outputs))

    return ask(f"Which function from {show([x, y, z])} is one-to-one?", rule(q, s, p),
               [(rule(p, q, p), f"{x} and {z} share the output {p}."), (rule(q, q, s), f"{x} and {y} share the output {q}."), (rule(p, s, s), f"{y} and {z} share the output {s}.")],
               "One-to-one means no two inputs share an output.",
               [f"Look at the outputs: {q}, {s}, {p}.", "They are all different.", "Nobody is sharing, so it is one-to-one."],
               {"kind": "map", "left": [str(x), str(y), str(z)], "right": [p, q, s], "links": [[0, 1], [1, 2], [2, 0]]})


def not_onto(r):
    """This recipe asks why a function is not onto."""
    x, y, z = sorted(r.sample(range(1, 10), 3))
    out = sorted(r.sample("abcdefgh", 4))
    return ask(f"f goes from {show([x, y, z])} to {show(out)}. The arrows are {x} → {out[0]}, {y} → {out[2]}, {z} → {out[3]}. Which is true?", "It is one-to-one but not onto",
               [("It is onto but not one-to-one", f"Nobody hits {out[1]}, so it is not onto. And no output is shared."), ("It is both one-to-one and onto", f"Nobody hits {out[1]}, so it is not onto."), ("It is not a function", "Each input has exactly one arrow, so it is a function.")],
               "Onto: every output gets hit. One-to-one: no output gets hit twice.",
               [f"Is any output hit twice? {out[0]}, {out[2]}, {out[3]} are all different. So it is one-to-one.", f"Is every output hit? Nobody hits {out[1]}. So it is not onto."],
               {"kind": "map", "left": [str(x), str(y), str(z)], "right": out, "links": [[0, 0], [1, 2], [2, 3]]})


def too_many_inputs(r):
    """This recipe uses the pigeonhole idea."""
    n = r.randint(3, 6)
    m = n + r.randint(1, 3)
    return ask(f"{m} students are each given one of {n} desks. Can this function (student → desk) be one-to-one?", "No, because at least two students must share a desk",
               [("Yes, because every student has one desk", "That makes it a function. One-to-one also needs nobody to share."), (f"Yes, if all {n} desks are used", "That makes it onto, not one-to-one."), ("No, because a desk might be empty", "An empty desk means it is not onto. It does not stop one-to-one.")],
               "One-to-one needs a different output for every input. Are there enough outputs?",
               [f"There are {m} students but only {n} desks.", f"After {n} students sit alone, {m - n} still need{'s' * (m - n == 1)} a desk.", "Somebody must share, so it cannot be one-to-one."])


def inverse(r):
    """This recipe asks for the inverse of a straight-line rule."""
    m, c, x = r.randint(2, 7), r.randint(1, 9), r.randint(2, 6)
    y = m * x - c
    return ask(f"f(x) = {m}x − {c}. What is the inverse, f⁻¹(x)?", f"(x + {c}) ÷ {m}",
               [(f"x ÷ {m} + {c}", "This undoes the steps in the wrong order. Undo the last step first."), (f"{m}x + {c}", f"This undoes the − {c} but not the × {m}."), (f"(x − {c}) ÷ {m}", f"The opposite of − {c} is + {c}.")],
               "The inverse undoes the function. Work backwards with opposite steps.",
               [f"f does this: multiply by {m}, then subtract {c}.", f"Undo the last step first: add {c}.", f"Then divide by {m}.", f"f⁻¹(x) = (x + {c}) ÷ {m}.", f"Check: f({x}) = {y}, and ({y} + {c}) ÷ {m} = {x}. Back to the start."])


def compose(r):
    """This recipe asks for g(f(n)) or f(g(n))."""
    add, m, n = r.randint(1, 7), r.randint(2, 5), r.randint(2, 7)
    gf, fg = m * (n + add), m * n + add
    if r.random() < .5:
        return ask(f"f(x) = x + {add} and g(x) = {m}x. What is g(f({n}))?", str(gf),
                   [(str(fg), f"That is f(g({n})): it does g first. The inside goes first."), (str(m * n), f"That is only g({n}). f was skipped."), (str(n + add), f"That is only f({n}). You still have to do g.")],
                   "Always start from the inside: f first, then g.",
                   [f"Inside first: f({n}) = {n} + {add} = {n + add}.", f"Put {n + add} into g: {m} × {n + add} = {gf}."], {"kind": "chain", "items": [str(n), str(n + add), str(gf)], "labels": [f"+ {add}", f"× {m}"]})
    return ask(f"f(x) = x + {add} and g(x) = {m}x. What is f(g({n}))?", str(fg),
               [(str(gf), f"That is g(f({n})): it does f first. The inside goes first."), (str(n + add), f"That is only f({n}). g was skipped."), (str(m * n), f"That is only g({n}). You still have to do f.")],
               "Always start from the inside: g first, then f.",
               [f"Inside first: g({n}) = {m} × {n} = {m * n}.", f"Put {m * n} into f: {m * n} + {add} = {fg}."], {"kind": "chain", "items": [str(n), str(m * n), str(fg)], "labels": [f"× {m}", f"+ {add}"]})


def function_count(r):
    """This recipe asks how many functions, or one-to-one functions, there are."""
    m, n = r.choice([(2, 4), (2, 5), (3, 4), (3, 5), (2, 6)])
    every, single = len(list(it.product(range(n), repeat=m))), len(list(it.permutations(range(n), m)))
    labels = [f"input {i + 1}" for i in range(m)]
    if r.random() < .5:
        return ask(f"How many different functions are there from a set of {m} elements to a set of {n} elements?", str(every),
                   [(str(single), "That counts only one-to-one functions. Sharing is allowed here."), (str(m ** n), f"This is {m} multiplied by itself {n} times: the wrong way round."), (str(m + n), "The choices happen together, so do not add.")],
                   "Give each input its choices. Each input can go to any output.",
                   [f"Each input has {n} choices.", f"There are {m} inputs, so multiply: {times([n] * m)}.", f"That makes {every}."], slots(labels, [n] * m))
    return ask(f"How many ONE-TO-ONE functions are there from a set of {m} elements to a set of {n} elements?", str(single),
               [(str(every), "That counts every function, even those where inputs share."), (str(math.comb(n, m)), "That only chooses which outputs are used. It matters who gets which."), (str(m * n), f"This is just {m} × {n}.")],
               "One-to-one means no sharing, so the choices go down by 1 each time.",
               [f"First input: {n} choices.", "Each next input has one fewer.", f"{times(down(n, m))} = {single}."], slots(labels, down(n, m)))


# ---------- Counting ----------
def add_rule(r):
    """This recipe uses OR."""
    a, b = r.sample(range(3, 10), 2)
    x, y, one = r.choice([("buses", "taxis", "one ride"), ("cakes", "pies", "one dessert"), ("red pens", "blue pens", "one pen"), ("novels", "comics", "one book")])
    return ask(f"There are {a} different {x} and {b} different {y}. You pick {one}. How many choices do you have?", str(a + b),
               [(str(a * b), "Multiply only when you take one of each. You pick just one."), (str(a), f"This counts only the {x}."), (str(b), f"This counts only the {y}.")],
               "OR means add. AND means multiply.",
               [f"You pick one of the {x} OR one of the {y}.", "OR means add.", f"{a} + {b} = {a + b}."])


def multiply_rule(r):
    """This recipe uses AND with two or three choices."""
    names = r.choice([["shirt", "skirt", "hat"], ["bread", "filling", "drink"], ["phone", "case", "colour"], ["starter", "main", "dessert"]])
    numbers = [r.randint(2, 6) for _ in names]
    total = math.prod(numbers)
    listed = f"{numbers[0]} kinds of {names[0]}, {numbers[1]} kinds of {names[1]} and {numbers[2]} kinds of {names[2]}"
    return ask(f"You must choose one {names[0]}, one {names[1]} and one {names[2]}. There are {listed}. How many different sets can you make?", str(total),
               [(str(sum(numbers)), "This adds. You take one of each, so multiply."), (str(numbers[0] * numbers[1]), f"The {names[2]} was left out."), (str(numbers[0] * numbers[1] + numbers[2]), f"The {names[2]} is chosen as well, so multiply by {numbers[2]}; do not add.")],
               f"You need the {names[0]} AND the {names[1]} AND the {names[2]}.",
               ["AND means multiply.", f"{numbers[0]} × {numbers[1]} = {numbers[0] * numbers[1]}.", f"{numbers[0] * numbers[1]} × {numbers[2]} = {total}."], slots(names, numbers))


def mixed_rule(r):
    """This recipe uses AND, then OR."""
    a, b, c = r.randint(2, 6), r.randint(2, 6), r.randint(2, 6)
    place = r.choice(["Montego Bay", "Ocho Rios", "Mandeville", "Negril"])
    return ask(f"To reach {place} you can take one of {a} buses and then one of {b} taxis. Or you can take one of {c} direct buses. How many ways are there?", str(a * b + c),
               [(str(a + b + c), "This adds everything. The bus-then-taxi trip needs both, so multiply those."), (str(a * b * c), "This multiplies everything. The direct bus is a separate choice."), (str(a * b), "This leaves out the direct buses.")],
               "Multiply inside a trip, then add the trips.",
               [f"Bus AND taxi: {a} × {b} = {a * b}.", f"Direct bus: {c}.", f"One trip OR the other: {a * b} + {c} = {a * b + c}."])


def factorial(r):
    """This recipe asks for a small factorial."""
    n = r.choice([4, 6, 7, 8])
    return ask(f"What is {n}! ?", f"{math.factorial(n):,}",
               [(str(n * n), f"This is {n} × {n}. Factorial counts down to 1."), (str(sum(range(1, n + 1))), "This adds the numbers. Factorial multiplies."), (str(n * (n - 1)), f"This stops at {n} × {n - 1}. Keep going down to 1.")],
               "The ! means multiply all the way down to 1.",
               [f"{n}! = {times(down(n, n))}.", f"Multiply them together to get {math.factorial(n):,}."])


def factorial_divide(r):
    """This recipe asks for a factorial divided by a smaller one."""
    n, k = r.randint(5, 10), r.choice([2, 3])
    total = math.perm(n, k)
    return ask(f"What is {n}! ÷ {n - k}! ?", f"{total:,}",
               [(str(k), f"This does {n} − {n - k}. You cannot just take the numbers away."), (str(n), f"This keeps only the {n}. Keep every number above {n - k}."), (f"{total * (n - k):,}", f"This also keeps the {n - k}, which should cancel.")],
               "Do not work out the big numbers. Cancel what is the same on top and bottom.",
               [f"{n}! = {times(down(n, k))} × {n - k}!.", f"The {n - k}! cancels on the top and bottom.", f"{times(down(n, k))} = {total:,}."])


def arrange_people(r):
    """This recipe asks how many ways people can stand in a line."""
    n = r.choice([3, 4, 5, 6])
    what = r.choice(["people stand in a line", "different books go on a shelf", "songs go in a playlist"])
    total = len(list(it.permutations(range(n))))
    return ask(f"In how many orders can {n} {what}?", str(total),
               [(str(n), f"That is only how many there are."), (str(n ** n), "This lets the same one be used again and again."), (str(math.factorial(n - 1)), f"This is {n - 1}!, which is for a circle. This is a straight line.")],
               "Fill the places one at a time. One fewer is left each time.",
               [f"First place: {n} choices. Then {n - 1}, and so on down to 1.", f"{times(down(n, n))} = {total}.", f"That is {n}!."])


def code_repeat(r):
    """This recipe counts codes where repeats are allowed."""
    symbols, size = r.choice([(5, 3), (6, 3), (10, 4), (8, 2), (4, 3), (26, 2)])
    total, unique = symbols ** size, math.perm(symbols, size)
    return ask(f"A code has {size} places. Each place is one of {symbols} symbols, and symbols MAY repeat. How many codes are there?", f"{total:,}",
               [(f"{unique:,}", "That is when symbols may NOT repeat."), (str(symbols * size), f"This is {symbols} × {size}. Multiply {symbols} by itself, once for each place."), (f"{size ** symbols:,}", f"This is the wrong way round: {size} multiplied by itself {symbols} times.")],
               "If repeats are allowed, the number of choices stays the same each time.",
               [f"Every place has {symbols} choices.", f"{times([symbols] * size)} = {total:,}."], slots(["1st", "2nd", "3rd", "4th"], [symbols] * size))


def code_unique(r):
    """This recipe counts codes where repeats are not allowed."""
    symbols, size = r.choice([(5, 3), (6, 3), (10, 2), (8, 3), (7, 3), (9, 2)])
    total = len(list(it.permutations(range(symbols), size)))
    return ask(f"A code has {size} places. Each place is one of {symbols} symbols, and symbols may NOT repeat. How many codes are there?", str(total),
               [(f"{symbols ** size:,}", "That is when repeats ARE allowed."), (str(math.perm(symbols - 1, size)), f"This starts at {symbols - 1}. The first place still has all {symbols} choices."), (str(sum(down(symbols, size))), "This adds. You fill every place, so multiply.")],
               "No repeats means the choices go down by 1 each time.",
               [f"First place: {symbols} choices.", "One is used up each time, so count down.", f"{times(down(symbols, size))} = {total}."], slots(["1st", "2nd", "3rd"], down(symbols, size)))


def true_false(r):
    """This recipe counts ways to answer a true/false quiz."""
    n = r.choice([3, 4, 5, 6])
    return ask(f"A quiz has {n} true-or-false questions. In how many ways can you fill in all the answers?", str(2 ** n),
               [(str(2 * n + (2 if n == 2 else 0)), f"This is 2 × {n}. Multiply 2 by itself, once for each question."), (str(n ** 2 + (1 if n == 4 else 0)), "The 2 choices go on the bottom: 2 multiplied by itself, not the number of questions."), (str(2 ** n - 1), "This leaves one out. Every way of answering counts.")],
               "Each question has 2 choices, and you answer question 1 AND question 2 AND so on.",
               [f"{n} questions with 2 choices each.", f"{times([2] * n)} = {2 ** n}."])


def at_least_one_bit(r):
    """This recipe counts coin results with at least one head."""
    n = r.choice([2, 4, 5, 6])
    total = sum("H" in flips for flips in it.product("HT", repeat=n))
    return ask(f"You flip a coin {n} times and write down the results in order. How many results have AT LEAST ONE head?", str(total),
               [(str(2 ** n), "That is every result, including all tails."), (str(n), "That is results with EXACTLY one head."), ("1", "That is the one result with NO heads.")],
               "At least one = everything − none.",
               [f"All results: {times([2] * n)} = {2 ** n}.", "Results with no heads: only all tails, so 1.", f"{2 ** n} − 1 = {total}."])


def plates(r):
    """This recipe counts labels made of letters then digits."""
    letters, digits = r.choice([3, 4, 5]), r.choice([6, 8, 10])
    return ask(f"A label is 1 letter (from {letters} letters) followed by 2 digits (from {digits} digits, and they may repeat). How many labels are there?", str(letters * digits * digits),
               [(str(letters * digits), "This uses only one digit. There are two."), (str(letters + 2 * digits), "This adds. You need the letter AND both digits."), (str(letters * digits * (digits - 1)), "This does not allow the digits to repeat, but they may.")],
               "Letter AND digit AND digit. Repeats are allowed, so both digits have all the choices.",
               [f"Letter: {letters}. First digit: {digits}. Second digit: {digits}.", f"{letters} × {digits} × {digits} = {letters * digits * digits}."], slots(["letter", "digit", "digit"], [letters, digits, digits]))


# ---------- Permutations and combinations ----------
ORDERED = [("Choosing a captain and a vice-captain", "swapping the two jobs changes the result"), ("Making a 4-digit PIN", "1234 and 4321 are different PINs"), ("Seating 4 people in a row of chairs", "swapping two people changes the row"), ("Putting 5 songs in a playing order", "a different order is a different playlist")]
UNORDERED = [("Choosing 3 toppings for a pizza", "the same toppings make the same pizza"), ("Picking 5 students for a trip", "the same 5 students are the same group"), ("Choosing 2 books to borrow", "the same 2 books are the same pick"), ("Picking 6 lottery numbers", "only which numbers you have matters"), ("Dealing a hand of 5 cards", "the same cards make the same hand")]


def spot_permutation(r):
    """This recipe asks where order matters."""
    good, why = r.choice(ORDERED)
    return ask("In which situation does ORDER matter, so that it is a permutation?", good, [(text, f"Order does not matter: {reason}.") for text, reason in r.sample(UNORDERED, 3)],
               "Ask: if I swap two of them, do I get something different?", [f"Here {why}.", "So order matters.", "Order matters = permutation."])


def spot_combination(r):
    """This recipe asks where order does not matter."""
    good, why = r.choice(UNORDERED)
    return ask("In which situation does order NOT matter, so that it is a combination?", good, [(text, f"Order matters: {reason}.") for text, reason in r.sample(ORDERED, 3)],
               "Ask: if I swap two of them, is it still the same thing?", [f"Here {why}.", "So order does not matter.", "Order does not matter = combination."])


def permutation_value(r):
    """This recipe asks for nPr."""
    n, k = r.randint(5, 9), r.choice([2, 3])
    total = len(list(it.permutations(range(n), k)))
    return ask(f"What is {n}P{k}?", str(total),
               [(str(math.comb(n, k)), f"That is {n}C{k}, where order does not matter."), (str(n * k), f"This is {n} × {k}."), (str(n ** k), "This does not go down by 1 each time.")],
               "nPr: start at n and multiply r numbers going down.",
               [f"Start at {n} and write {k} numbers going down: {times(down(n, k))}.", f"That makes {total}."])


def combination_value(r):
    """This recipe asks for nCr."""
    n, k = r.randint(5, 9), r.choice([2, 3])
    total, ordered = len(list(it.combinations(range(n), k))), math.perm(n, k)
    return ask(f"What is {n}C{k}?", str(total),
               [(str(ordered), f"That is {n}P{k}. You still have to divide by {k}!."), (str(n * k), f"This is {n} × {k}."), (str(total * 2 if k == 3 else total + n), f"You have to divide {ordered} by exactly {k}! = {math.factorial(k)}.")],
               "nCr = nPr ÷ r!. Count with order, then divide out the repeats.",
               [f"With order: {times(down(n, k))} = {ordered}.", f"Divide by {k}! = {math.factorial(k)}.", f"{ordered} ÷ {math.factorial(k)} = {total}."])


def officers(r):
    """This recipe gives out different jobs or prizes."""
    n = r.randint(6, 12)
    jobs = r.choice([["president", "secretary", "treasurer"], ["1st prize", "2nd prize", "3rd prize"], ["goalie", "captain", "coach"]])
    total = math.perm(n, 3)
    return ask(f"From {n} people, choose a {jobs[0]}, a {jobs[1]} and a {jobs[2]}. Nobody gets two. How many ways are there?" if "prize" not in jobs[0] else f"{n} people enter a contest. In how many ways can 1st, 2nd and 3rd prize be given, if nobody gets two?", f"{total:,}",
               [(str(math.comb(n, 3)), f"That is {n}C3. But the three are different, so order matters."), (str(n * 3), f"This is {n} × 3."), (f"{n ** 3:,}", "This lets one person take more than one.")],
               "The three are different, so order matters.",
               [f"{jobs[0].capitalize()}: {n} choices.", f"{jobs[1].capitalize()}: {n - 1} left. {jobs[2].capitalize()}: {n - 2} left.", f"{times(down(n, 3))} = {total:,}."], slots(jobs, down(n, 3)))


def team(r):
    """This recipe chooses a group with no jobs."""
    n, k = r.choice([(7, 3), (8, 3), (7, 2), (9, 2), (6, 4), (10, 3)])
    total, ordered = math.comb(n, k), math.perm(n, k)
    who = r.choice(["students for a team", "people for a committee", "players for a side"])
    return ask(f"In how many ways can you choose {k} of {n} {who}, with no special jobs?", str(total),
               [(f"{ordered:,}", f"That is {n}P{k}. It counts the same group many times, in different orders."), (str(n * k), f"This is {n} × {k}."), (str(total - 1), "Close, but every group counts. Divide exactly and leave none out.")],
               f"No jobs means order does not matter. Use {n}C{k}.",
               [f"With order: {times(down(n, k))} = {ordered:,}.", f"Each group can be lined up {k}! = {math.factorial(k)} ways.", f"{ordered:,} ÷ {math.factorial(k)} = {total}."])


def choose_symmetry(r):
    """This recipe uses nCr = nC(n − r)."""
    n, left = r.randint(8, 15), 2
    total = math.comb(n, left)
    return ask(f"{n}C{n - left} is the same as {n}C{left}. What is the value?", str(total),
               [(str(n * (n - 1)), f"This is {n} × {n - 1}. You forgot to divide by 2."), (str(n * 2), f"This is {n} × 2."), (str(math.comb(n - 1, 2)), f"This uses {n - 1} people. The total stays {n}.")],
               f"Choosing {n - left} to take is the same as choosing {left} to leave behind.",
               [f"{n} − {n - left} = {left}, so use {n}C{left}.", f"({n} × {n - 1}) ÷ 2 = {n * (n - 1)} ÷ 2.", f"That makes {total}."])


def word_letters(r):
    """This recipe arranges a word with one repeated letter."""
    word, letter, count = r.choice([("BALL", "L", 2), ("MOON", "O", 2), ("TREE", "E", 2), ("APPLE", "P", 2), ("HELLO", "L", 2), ("MANGA", "A", 2), ("GEESE", "E", 3), ("DADDY", "D", 3), ("SCHOOL", "O", 2)])
    size, total = len(word), len(set(it.permutations(word)))
    every = math.factorial(size)
    return ask(f"How many different arrangements are there of the letters in {word}?", str(total),
               [(str(every), f"This is {size}!. It treats the {letter}'s as different, but they look the same."), (str(every // size), f"This is {size - 1}!. The repeated letter decides what to divide by, not the circle rule."), (str(size), "That is just the number of letters.")],
               f"Arrange all the letters, then divide because the {count} {letter}'s look the same.",
               [f"{size} letters: {size}! = {every}.", f"{letter} appears {count} times, so divide by {count}! = {math.factorial(count)}.", f"{every} ÷ {math.factorial(count)} = {total}."])


def round_table(r):
    """This recipe seats people in a circle."""
    n = r.choice([4, 6, 7, 8])
    total = math.factorial(n - 1)
    return ask(f"In how many ways can {n} people sit around a round table, if turning the table does not count as new?", str(total),
               [(f"{math.factorial(n):,}", f"This is {n}!, for a straight line. A circle has no first seat."), (str(n), "That is the number of people."), (f"{math.factorial(n - 2)}", f"This is {n - 2}!. Fix one person only, not two.")],
               "For a circle use (n − 1)!. Fix one person, then arrange the rest.",
               ["Sit one person down anywhere. That fixes the circle.", f"{n - 1} people are left: {n - 1}!.", f"{times(down(n - 1, n - 1))} = {total}."])


def two_kinds(r):
    """This recipe chooses from two kinds of people."""
    m, w = r.randint(4, 7), r.randint(3, 6)
    men, total = math.comb(m, 2), math.comb(m, 2) * w
    return ask(f"A committee needs 2 men from {m} and 1 woman from {w}. How many committees are possible?", str(total),
               [(str(men + w), f"This adds {men} + {w}. You need the men AND the woman, so multiply."), (str(math.comb(m + w, 3)), f"This is any 3 of the {m + w} people, ignoring the rule."), (str(total * 2), f"This counts the 2 men in order. Order does not matter, so it is {men}.")],
               "Do the men, do the women, then multiply.",
               [f"Men: {m}C2 = ({m} × {m - 1}) ÷ 2 = {men}.", f"Women: {w}C1 = {w}.", f"{men} × {w} = {total}."], slots(["men", "woman"], [men, w]))


def at_least_one_girl(r):
    """This recipe counts pairs with at least one girl."""
    boys, girls = r.randint(3, 6), r.randint(2, 5)
    people = ["b"] * boys + ["g"] * girls
    total = sum("g" in pair for pair in it.combinations(people, 2))
    every, none = math.comb(boys + girls, 2), math.comb(boys, 2)
    return ask(f"Choose 2 children from {boys} boys and {girls} girls. How many choices have AT LEAST ONE girl?", str(total),
               [(str(every), "That is every choice, including only boys."), (str(none), "That is the choices with NO girls."), (str(boys * girls), "That is exactly one girl. It leaves out the choices with two girls.")],
               "At least one = everything − none.",
               [f"All choices: {boys + girls}C2 = {every}.", f"No girls: {boys}C2 = {none}.", f"{every} − {none} = {total}."])


def keep_together(r):
    """This recipe keeps two people side by side in a line."""
    n = r.choice([4, 5, 6])
    a, b = r.sample(NAMES, 2)
    total = sum(abs(p.index(0) - p.index(1)) == 1 for p in it.permutations(range(n)))
    return ask(f"{n} people stand in a line. {a} and {b} must be side by side. How many lines are possible?", str(total),
               [(str(math.factorial(n)), "This ignores the rule about standing side by side."), (str(math.factorial(n - 1)), f"You glued them together, but {a}-{b} and {b}-{a} are both allowed. Multiply by 2."), (str(math.factorial(n) - total), "That is the lines where they are NOT side by side.")],
               "Glue the two people into one block. Then remember the block can be turned round.",
               [f"Treat {a} and {b} as one block, so there are {n - 1} things: {n - 1}! = {math.factorial(n - 1)}.", "Inside the block there are 2 orders.", f"{math.factorial(n - 1)} × 2 = {total}."])


def handshakes(r):
    """This recipe counts handshakes."""
    n = r.randint(5, 12)
    total = len(list(it.combinations(range(n), 2)))
    return ask(f"{n} people are in a room. Everyone shakes hands once with everyone else. How many handshakes are there?", str(total),
               [(str(n * (n - 1)), "This counts each handshake twice, once for each person."), (str(n * n), "This has people shaking their own hand."), (str(total + n), "This adds one extra for every person.")],
               "A handshake is a choice of 2 people. Order does not matter.",
               [f"Each of the {n} people shakes {n - 1} hands: {n} × {n - 1} = {n * (n - 1)}.", "Each handshake was counted twice, so divide by 2.", f"{n * (n - 1)} ÷ 2 = {total}."])


RECIPES = [
    [member, repeats, union, intersection, set_builder, difference, complement, subset, symmetric_difference, subset_count, proper_subsets, only_one_group, at_least_one, neither, de_morgan],
    [product_size, product_pair, list_relation, missing_reflexive, missing_symmetric, missing_transitive, matrix_entry, matrix_ones, which_symmetric, reflexive_minimum, equivalence, which_partial_order, relation_count],
    [which_function, domain_or_range, evaluate, evaluate_square, solve_input, one_to_one, not_onto, too_many_inputs, inverse, compose, function_count],
    [add_rule, multiply_rule, factorial, arrange_people, factorial_divide, true_false, code_repeat, code_unique, plates, mixed_rule, at_least_one_bit],
    [spot_permutation, spot_combination, permutation_value, combination_value, officers, team, handshakes, choose_symmetry, word_letters, round_table, two_kinds, at_least_one_girl, keep_together],
]


def good_question(recipe, r, seen):
    """This function retries a recipe until its four choices differ and the question is new."""
    for _ in range(400):
        question = recipe(r)
        texts = [question["right"]] + [text for text, _ in question["wrong"]]
        key = question["q"] + question["right"]
        if len(set(texts)) == 4 and key not in seen:
            seen.add(key)
            return question
    raise ValueError(f"no new question from {recipe.__name__}")


def make_test(r, seen):
    """This function makes one test: ten kinds of question per topic, kept in easy-to-hard order."""
    test = []
    for recipes in RECIPES:
        chosen = sorted(r.sample(range(len(recipes)), 10))
        test.append([good_question(recipes[index], r, seen) for index in chosen])
    return test
