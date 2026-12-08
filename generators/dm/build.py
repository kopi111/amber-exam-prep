import json, random, sys
sys.path.insert(0, sys.argv[1])
import rel, pc, sets
NOTES = {
"relfun": [
"A relation from set A to set B is any subset of the Cartesian product A cross B. It picks out which elements of A are connected to which elements of B.",
"The Cartesian product A cross B is the set of all ordered pairs a comma b, with a from A and b from B. If A has 3 elements and B has 4, the product has 3 times 4, which is 12 pairs.",
"An ordered pair a comma b is not the same as b comma a. The first position and the second position have different meanings, so the order gives the direction of the relationship.",
"For example, the pair student S1 comma AI means student S1 studies AI. Reversing it to AI comma S1 does not carry the same meaning.",
"A relation can be shown three ways: as a list of ordered pairs, as a relation matrix of ones and zeros, or as a graph with nodes and arrows.",
"In a relation matrix, a one in row i and column j means the pair i comma j is in the relation, and a zero means it is not. The number of ones equals the number of pairs.",
"In the graph of a relation, the elements become nodes and each ordered pair becomes an arrow. A pair like three comma three is drawn as a self-loop.",
"A relation on a set A is reflexive if every element is related to itself, meaning the pair a comma a is present for every a in A. Extra pairs are allowed.",
"To prove a relation is not reflexive, one missing self-pair is enough. For example, on the set one, two, three, the relation is not reflexive if the pair three comma three is missing.",
"A relation is symmetric if whenever a comma b is in the relation, b comma a is also in it. Friendship is symmetric, but following someone on social media is not.",
"A similarity matrix is symmetric when it equals its own transpose, meaning the value from item i to item j equals the value from item j to item i. Ones on the diagonal show reflexive self-similarity.",
"A relation is transitive if whenever a comma b and b comma c are in the relation, a comma c is also in it. Think of it as a chain: a to b, b to c, so a to c.",
"The relation one comma two, two comma three is not transitive, because the pair one comma three is missing. Self-loops alone do not make a relation transitive.",
"Transitivity lets an AI knowledge graph infer new facts. If brain cancer is a cancer, and cancer is a disease, the system can infer that brain cancer is a disease.",
"Memory trick: reflexive means a relates to a. Symmetric means a relates to b gives b relates to a. Transitive means a relates to b and b relates to c gives a relates to c.",
"An equivalence relation is one that is reflexive, symmetric and transitive all at once, such as lives in the same parish as. It splits a set into separate groups called equivalence classes.",
"A function from A to B is a special relation in which every element of A has exactly one output in B. Two inputs may share the same output, but one input may never have two outputs.",
"The relation one comma A, one comma B, two comma C is not a function, because input one has two outputs. The set one comma A, two comma B, three comma B is a function.",
"The domain is the set of all inputs. The codomain is the set of all possible outputs. The range is the set of outputs actually produced, so the range is always a subset of the codomain.",
"For f of x equals two x, with domain one, two, three, four and codomain two, four, six, eight, ten, the range is two, four, six, eight. Ten is in the codomain but not in the range.",
"A function is one-to-one, also called injective, when different inputs always give different outputs. f of x equals x squared on negative two to two is not one-to-one, because negative two and two both give four.",
"A function is onto, also called surjective, when every element of the codomain is actually produced, so the range equals the codomain. A function that is both one-to-one and onto is a bijection.",
"Only a bijection has an inverse function. To undo f of x equals two x plus three at the output eleven, subtract three and divide by two to get four.",
"The inverse of a relation reverses every ordered pair, so a comma b becomes b comma a. Composition chains two mappings: g of f of x means apply f first, then g, and the order matters.",
"Every function is a relation, but not every relation is a function. In AI, a relation is a connection, such as users linked to movies, and a function is a mapping, such as an image mapped to one class label."
],
"permcomb": [
"Counting principles are rules for finding how many choices, arrangements or selections are possible without listing every one.",
"The addition principle: if a task can be done in one of several separate ways, add the numbers of choices. The key word is OR, so OR means add.",
"For example, with four books or three pens to choose from, there are four plus three, which is seven, choices.",
"The addition principle applies directly when the alternatives are mutually exclusive, meaning you pick from one group or the other, not both.",
"The multiplication principle: if a task has several steps done one after another, multiply the number of choices for each step. The key word is AND, so AND means multiply.",
"For example, two kinds of rice and three kinds of meat give two times three, which is six, different lunches.",
"Codes and passwords with repetition allowed use multiplication for each position. A four digit PIN using digits zero to nine has ten to the power four, which is ten thousand, possibilities.",
"n factorial is the product of all whole numbers from n down to one. Five factorial is five times four times three times two times one, which equals one hundred and twenty.",
"Zero factorial is defined to be one. Factorials grow very fast: ten factorial is over three point six million.",
"The number of ways to arrange n different objects in a row is n factorial. Six students can line up in six factorial, which is seven hundred and twenty, ways.",
"A permutation is an arrangement where order matters, such as president, vice-president and secretary, or gold, silver and bronze.",
"The number of permutations of r items chosen from n is n P r, which equals n factorial divided by n minus r factorial. For example, ten P three is ten times nine times eight, which is seven hundred and twenty.",
"A combination is a selection where order does not matter, such as a committee, a team, or a handful of pizza toppings.",
"The number of combinations, n choose r, is n factorial divided by r factorial times n minus r factorial. Ten choose three is one hundred and twenty.",
"n choose r equals n P r divided by r factorial, because each group of r items can be ordered in r factorial ways. That is why permutation answers are always at least as big as combination answers.",
"Ask yourself: if I swap two of the chosen items, do I get a different result? If yes, order matters and you use permutations. If no, use combinations.",
"n choose r equals n choose n minus r. Choosing eight people to go is the same as choosing two people to stay, so ten choose eight equals ten choose two, which is forty-five.",
"When letters repeat, divide by the factorial of each repeat count. BANANA has six letters with three As and two Ns, so it has six factorial divided by three factorial times two factorial, which is sixty, arrangements.",
"A common mistake is to forget to divide by the repeats. JAMAICA has seven letters with three As, so it has seven factorial divided by three factorial, which is eight hundred and forty, arrangements, not five thousand and forty.",
"For people who must sit together, treat them as one block, arrange the blocks, then multiply by the ways to arrange people inside the block.",
"For people who must not sit together, count all arrangements and subtract the arrangements where they are together.",
"For at least one questions, it is often easiest to subtract: total selections minus the selections that have none of the required kind.",
"For committees with conditions, such as two men and two women, choose each group separately and multiply, for example four choose two times five choose two.",
"Handshakes and round-robin matches are combinations of two. Twelve people shaking hands once each make twelve choose two, which is sixty-six, handshakes.",
"Around a circular table, fix one person and arrange the others, so n people can be seated in n minus one factorial ways."
],
"sets": [
"A set is a well-defined collection of distinct objects, called elements or members, written inside curly brackets. Repeated elements are written only once, and order does not matter.",
"The cardinality of a set is the number of distinct elements in it. The empty set has cardinality zero, while the set containing just zero has cardinality one.",
"A set can be written in roster form, by listing elements, or in set-builder form, by giving a rule, such as the set of all x such that x is a natural number less than five.",
"Types of sets include the empty set with no elements, a singleton set with exactly one element, finite and infinite sets, and equal sets that contain exactly the same elements.",
"The universal set, called U, contains all the elements being considered in a problem, such as all students in a class.",
"The union of A and B contains everything in A or B or both. Think of union as OR.",
"The intersection of A and B contains only the elements in both sets. Think of intersection as AND.",
"The difference A minus B contains the elements in A but not in B. Difference has a direction, so A minus B is usually not the same as B minus A.",
"The complement of A contains everything in the universal set that is not in A. A set together with its complement gives U, and they share no elements.",
"For two sets, the number in A union B equals the number in A plus the number in B minus the number in both, because the overlap was counted twice. Neither equals the total minus at least one.",
"De Morgan's laws say that not A or B is the same as not A and not B, and not A and B is the same as not A or not B.",
"In Python, the bar symbol gives union, the ampersand gives intersection, the minus sign gives difference, and U minus A gives the complement."
]}
def verify(c, v):
    r = v()
    if isinstance(r, int):
        import re; assert int(re.match(r'[0-9,]+', c).group().replace(',', '')) == r, (c, r)
    else:
        assert c == r, (c, r)
DROP = ["A Digicel help desk", "A school relation 'is a sibling of'", "A Caribbean Airlines booking", "The same hotel lets a light eater", "A juice bar offers 5 fruits", "A Ludo player rolls"]
allq = [x for x in rel.Q + pc.Q + sets.Q if not any(x[1].startswith(p) for p in DROP)]
cnt = {}
for t, *_ in allq: cnt[t] = cnt.get(t, 0) + 1
print(cnt)
assert cnt == {"relfun": 70, "permcomb": 70, "sets": 20}
nver = 0
for t, s, qq, c, d, e, v in allq:
    assert len(d) == 3 and len({c, *d}) == 4, (qq, c, d)
    if v: verify(c, v); nver += 1
print("verified numerically/programmatically:", nver)
rng = random.Random(20261210)
pos = [0, 1, 2, 3] * 40
rng.shuffle(pos)
out = []; longest = 0
for i, ((t, s, qq, c, d, e, v), p) in enumerate(zip(allq, pos), 1):
    ds = d[:]; rng.shuffle(ds)
    opts = ds[:p] + [c] + ds[p:]
    if len(c) == max(map(len, opts)) and sum(len(o) == len(c) for o in opts) == 1: longest += 1
    out.append({"id": f"dm-{i:03d}", "topic": t, "scenario": s, "question": qq, "options": opts, "answer": p, "explanation": e})
bank = {"id": "discrete_math", "name": "Discrete Mathematics", "examDate": "2026-12-10", "examTime": "9:00 AM – 12:00 PM",
        "topics": [{"id": "relfun", "name": "Relations and Functions", "notes": NOTES["relfun"]},
                   {"id": "permcomb", "name": "Permutations and Combinations", "notes": NOTES["permcomb"]},
                   {"id": "sets", "name": "Set Theory (foundation for relations)", "notes": NOTES["sets"]}],
        "questions": out}
json.dump(bank, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print("correct option uniquely longest:", longest, "of", len(out))
