"""This file makes the recipes for averages, spread and charts, probability, and the extra logic words."""
import itertools as it
import statistics as st
from fractions import Fraction

from exam_style import FORMULAS, LOGIC, ROWS, STORIES, STORY_RECIPES, capital, pick_questions
from more_tests import RECIPES
from questions import ask

THINGS = ["test marks", "daily sales", "parcel weights in kg", "bus delays in minutes", "ages at a club", "goals in a season"]


def listed(numbers):
    """This function writes numbers with commas between them."""
    return ", ".join(f"{number:g}" for number in numbers)


def spread_out(r, how_many, low=2, high=30):
    """This function picks different numbers in mixed-up order."""
    return r.sample(range(low, high), how_many)


def distinct(right, candidates):
    """This function keeps the first three wrong choices that differ from the answer and from each other."""
    kept = {}
    for text, why in candidates:
        if text != right:
            kept.setdefault(text, why)
    return list(kept.items())[:3]


# ---------- Averages ----------
def mean_value(r):
    """This recipe works out a mean that comes to a whole number."""
    numbers = spread_out(r, 5)
    if sum(numbers) % 5 or st.median(numbers) == st.mean(numbers):
        return mean_value(r)
    mean, middle = sum(numbers) // 5, st.median(numbers)
    return ask(f"These are {r.choice(THINGS)}: {listed(numbers)}. What is the mean?", str(mean),
               distinct(str(mean), [(str(middle), "This is the median, the middle one after sorting."), (str(sum(numbers)), "This is the total. You still have to divide."), (str(max(numbers) - min(numbers)), "This is the range."), (str(mean + 1), "Check the adding again.")]),
               "Mean = total ÷ how many.", [f"Add them all: {sum(numbers)}.", "There are 5 numbers.", f"{sum(numbers)} ÷ 5 = {mean}."])


def median_value(r):
    """This recipe finds the median of an odd or an even list."""
    numbers = spread_out(r, r.choice([5, 6, 7]))
    ordered, size = sorted(numbers), len(numbers)
    right = f"{st.median(numbers):g}"
    found = f"The middle one is {right}." if size % 2 else f"Two are in the middle: ({ordered[size // 2 - 1]} + {ordered[size // 2]}) ÷ 2 = {right}."
    return ask(f"These are {r.choice(THINGS)}: {listed(numbers)}. What is the median?", right,
               distinct(right, [(f"{numbers[size // 2]:g}", "This is in the middle of the mixed-up list. Sort first."), (f"{ordered[size // 2 - 1]:g}", "This is just below the middle."), (f"{max(numbers):g}", "This is the biggest value."), (f"{min(numbers):g}", "This is the smallest value.")]),
               "Sort first, then take the middle.", [f"Sort: {listed(ordered)}.", found])


def mode_value(r):
    """This recipe finds the mode."""
    base = spread_out(r, 4)
    numbers = base + [base[0], base[0], base[1]]
    r.shuffle(numbers)
    biggest = max(base) if max(base) != base[0] else min(base)
    right = str(base[0])
    return ask(f"These are {r.choice(THINGS)}: {listed(numbers)}. What is the mode?", right,
               distinct(right, [(str(base[1]), "This comes twice, but another value comes more often."), ("3", "This is how MANY times the mode appears, not the mode itself."), (str(biggest), "Being big or small does not make it the mode."), (str(base[2]), "This comes only once."), (str(base[3]), "This comes only once.")]),
               "Mode = the value that comes most often.", ["Count each value.", f"{base[0]} comes 3 times. Nothing else comes that often."])


def missing_value(r):
    """This recipe finds a missing number from the mean."""
    known, mean = spread_out(r, 3, 40, 90), r.randint(55, 75)
    missing = mean * 4 - sum(known)
    if not 20 <= missing <= 100:
        return missing_value(r)
    right = str(missing)
    return ask(f"The mean of 4 marks is {mean}. Three of them are {listed(known)}. What is the fourth mark?", right,
               distinct(right, [(str(mean), "That is the mean, not the missing mark."), (str(sum(known)), "That is the total of the three you know."), (str(mean * 4), "That is the total of all four."), (str(missing + 5), "Check the subtraction again.")]),
               "Turn the mean back into a total: mean × how many.", [f"All four must add up to {mean} × 4 = {mean * 4}.", f"The three you know add up to {sum(known)}.", f"{mean * 4} − {sum(known)} = {missing}."])


def best_average(r):
    """This recipe picks the best measure for a story."""
    story, right, why = r.choice([
        ("Four workers earn $80k, $85k, $90k and $95k. The boss earns $900k. Which one best shows a typical pay?", "Median", "The $900k is an outlier. It pulls the mean up, but not the median."),
        ("A shop wants to know which shoe size to stock most. Which one should it use?", "Mode", "The mode is the size that sells most often."),
        ("Which one can be used for words, such as favourite colour?", "Mode", "You cannot add or sort colours, but you can count them."),
        ("House prices on a street are all close, except one mansion. Which one best shows a typical price?", "Median", "One huge price changes the mean a lot, but hardly moves the median."),
        ("Test marks are all close together, with no odd ones out. Which one uses EVERY mark in its sum?", "Mean", "The mean adds every value and divides."),
        ("Which measure of the CENTRE changes the most when one very big value is added?", "Mean", "The big value goes into the total, so the mean jumps."),
        ("Which one is the middle value after sorting?", "Median", "Median means middle."), ("Which one means 'the total shared out equally'?", "Mean", "Add them all, then divide by how many.")])
    reasons = {"Mean": "The mean is the total ÷ how many. It does not fit here.", "Median": "The median is the middle value after sorting. It does not fit here.", "Mode": "The mode is the most common value. It does not fit here.",
               "Range": "The range shows spread, not a typical value."}
    return ask(story, right, [(name, text) for name, text in reasons.items() if name != right], "Mean = share out. Median = middle. Mode = most often.", ["Say what each word means.", why])


def table_mean(r):
    """This recipe works out the mean from a frequency table."""
    values, counts = [10, 20, 30], [r.randint(1, 6) for _ in range(3)]
    total, people = sum(v * c for v, c in zip(values, counts)), sum(counts)
    if total % people or total // people in (10, 20, 30):
        return table_mean(r)
    right = str(total // people)
    parts = " + ".join(f"{v}×{c}" for v, c in zip(values, counts))
    return ask("Mark (how many students got it): " + ", ".join(f"{v} ({c})" for v, c in zip(values, counts)) + ". What is the mean mark?", right,
               distinct(right, [("20", "This ignores how many students got each mark."), (str(total), "This is the total of all the marks. Divide by the number of students."), (str(people), "This is how many students there are.")]),
               "Multiply each mark by how many got it, add up, then divide by the number of students.", [f"Total marks: {parts} = {total}.", f"Students: {' + '.join(map(str, counts))} = {people}.", f"{total} ÷ {people} = {right}."])


# ---------- Spread and charts ----------
def range_value(r):
    """This recipe finds the range."""
    numbers = spread_out(r, 6, 10, 99)
    big, small = max(numbers), min(numbers)
    right = str(big - small)
    return ask(f"These are {r.choice(THINGS)}: {listed(numbers)}. What is the range?", right,
               distinct(right, [(str(big), "This is only the biggest value."), (str(abs(numbers[-1] - numbers[0])), "This is last and first in the list. Use biggest and smallest."), (str(big + small), "Take away, do not add."), (str(small), "This is only the smallest value.")]),
               "Range = biggest − smallest.", [f"Biggest: {big}.", f"Smallest: {small}.", f"{big} − {small} = {right}."])


def variance_value(r):
    """This recipe works out a small population variance."""
    middle, step = r.randint(5, 40), r.choice([2, 3, 4, 5, 6])
    numbers = [middle - step, middle - step, middle + step, middle + step]
    r.shuffle(numbers)
    variance = st.pvariance(numbers)
    right = str(variance)
    return ask(f"Four marks are {listed(numbers)}. The mean is {middle}. What is the population variance?", right,
               distinct(right, [(str(step), "This is the standard deviation. The variance is its square."), ("0", "The distances cancel out only if you forget to square them."), (str(variance * 4), "This is the total of the squares. Divide by 4."), (str(variance + 1), "Check the squares again.")]),
               "Variance = the mean of the SQUARED distances from the mean.", [f"Every mark is {step} away from {middle}.", f"Square it: {step} × {step} = {variance}.", f"All four squares are {variance}, so their mean is {variance}."])


def deviation_from_variance(r):
    """This recipe turns a variance into a standard deviation."""
    root = r.randint(3, 15)
    square = root * root
    return ask(f"The variance of some {r.choice(THINGS)} is {square}. What is the standard deviation?", str(root),
               distinct(str(root), [(f"{square / 2:g}", "This is half. You need the square root."), (str(square * square), "This squares it again. Go the other way."), (str(square), "This is still the variance."), ]),
               "Standard deviation = the square root of the variance.", [f"What number times itself makes {square}?", f"{root} × {root} = {square}, so it is {root}."])


def compare_spread(r):
    """This recipe reads two standard deviations."""
    small, big, mean = r.randint(2, 5), r.randint(11, 18), r.randint(55, 75)
    first, second = r.choice([(small, big), (big, small)])
    close, far = ("A", "B") if first < second else ("B", "A")
    return ask(f"Two classes both have a mean of {mean}. The standard deviation is {first} in Class A and {second} in Class B. What does this tell you?", f"Class {close}'s marks are closer together",
               [(f"Class {far}'s marks are closer together", "A bigger standard deviation means MORE spread out."), (f"Class {close} has the higher average", f"Both means are {mean}."), (f"Class {far} has more students", "Standard deviation says nothing about how many students there are.")],
               "Small standard deviation = close together. Big = spread out.", ["The means are the same, so look at the spread.", f"{small} is smaller than {big}.", f"So Class {close} is closer together."])


def quartile_range(r):
    """This recipe finds the interquartile range."""
    low, width = r.randint(20, 45), r.randint(8, 30)
    high = low + width
    return ask(f"A box plot has Q1 = {low} and Q3 = {high}. What is the interquartile range (IQR)?", str(width),
               distinct(str(width), [(str(low + high), "Take away, do not add."), (f"{(low + high) / 2:g}", "This is halfway between them, not the distance."), (str(high), "This is only Q3."), (str(low), "This is only Q1.")]),
               "IQR = Q3 − Q1. It is the width of the box.", [f"{high} − {low} = {width}.", "The middle half of the data is inside the box."])


def outlier_check(r):
    """This recipe finds the outlier with the 1.5 × IQR rule."""
    low, width = r.randint(40, 60), r.choice([10, 12, 14, 16, 20])
    high, reach = low + width, width * 3 // 2
    bottom, top = low - reach, high + reach
    right = str(r.choice([bottom - r.randint(1, 5), top + r.randint(1, 5)]))
    inside = [str(bottom + 1), str(top - 1), str(low + 1)]
    return ask(f"Q1 = {low} and Q3 = {high}. By the 1.5 × IQR rule, which value is an outlier?", right, [(n, f"This is between {bottom} and {top}, so it is not an outlier.") for n in inside],
               "Go 1.5 × IQR below Q1 and above Q3. Outside that is an outlier.", [f"IQR = {high} − {low} = {width}. 1.5 × {width} = {reach}.", f"Limits: {low} − {reach} = {bottom} and {high} + {reach} = {top}.", f"{right} is outside the limits."])


def bin_width(r):
    """This recipe works out histogram group widths."""
    bins, width, start = r.choice([4, 5, 6, 8]), r.randint(3, 15), r.randint(0, 40)
    end = start + bins * width
    return ask(f"Values go from {start} to {end}. A histogram uses {bins} equal groups. How wide is each group?", str(width),
               distinct(str(width), [(str(end - start), "This is the whole range. Share it between the groups."), (f"{end / bins:.4g}", f"Take away {start} first."), (str(bins), "This is how many groups there are."), (str(width + 1), "Check the division again.")]),
               "Group width = range ÷ number of groups.", [f"Range: {end} − {start} = {end - start}.", f"{end - start} ÷ {bins} = {width}."])


def which_chart(r):
    """This recipe matches a chart to a job."""
    jobs = {"Histogram": ["heights of 200 students in groups such as 150 to 160 cm", "waiting times in groups of 5 minutes", "marks from 0 to 100 in groups of 10"], "Bar chart": ["votes for each favourite fruit", "how many students travel by bus, car or taxi", "sales of each phone brand"],
            "Box plot": ["the median, quartiles and outliers of two classes side by side", "the smallest, middle and biggest delays, with the quartiles"], "Venn diagram": ["who is in the chess club, the drama club, or both", "customers who buy tea, coffee, or both"]}
    why = {"Histogram": "A histogram is for numbers in groups, and its bars touch.", "Bar chart": "A bar chart is for names or categories.", "Box plot": "A box plot shows the smallest value, Q1, the median, Q3 and the biggest value.", "Venn diagram": "A Venn diagram shows overlap between groups."}
    right = r.choice(list(jobs))
    return ask(f"You want to show {r.choice(jobs[right])}. Which picture fits best?", right, [(name, text) for name, text in why.items() if name != right],
               "Names: bar chart. Numbers in groups: histogram. Quartiles: box plot. Overlap: Venn.", ["Ask what kind of data it is.", why[right]])


# ---------- Probability ----------
def simple_chance(r):
    """This recipe finds the chance of picking one colour."""
    red, blue, green = r.sample(range(2, 10), 3)
    total = red + blue + green
    write = lambda top, bottom: str(Fraction(top, bottom))
    right = write(red, total)
    return ask(f"A bag has {red} red, {blue} blue and {green} green balls. You pick one without looking. What is the chance it is red?", right,
               distinct(right, [(f"{red}/{blue + green}", "Divide by ALL the balls, and count the red ones too."), (write(total - red, total), "This is the chance it is NOT red."), ("1/3", "The three colours do not have the same number of balls."), (f"1/{total}", "This is the chance of one single ball."), ]),
               "Chance = the ones you want ÷ all of them.", [f"All the balls: {red} + {blue} + {green} = {total}.", f"Red: {red}.", f"{red}/{total}" + ("" if f"{red}/{total}" == right else f" = {right}") + "."])


def not_happen(r):
    """This recipe finds the chance that something does not happen."""
    percent = r.choice([n for n in range(5, 96, 5) if n != 50])
    event = r.choice(["it rains tomorrow", "the bus is late", "the email is spam", "the part is faulty", "the student is absent"])
    return ask(f"The chance that {event} is {percent}%. What is the chance that this does NOT happen?", f"{100 - percent}%",
               distinct(f"{100 - percent}%", [(f"{percent}%", "This is the chance that it does happen."), ("50%", "Two results do not have to be equally likely."), ("100%", "That would mean it can never happen."), ]),
               "Happens + does not happen = 100%.", [f"100% − {percent}% = {100 - percent}%."])


def both_happen(r):
    """This recipe counts two dice or coin results to get a chance."""
    faces = range(1, 7)
    target = r.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
    hits = [pair for pair in it.product(faces, repeat=2) if sum(pair) == target]
    right = str(Fraction(len(hits), 36))
    return ask(f"You roll two normal dice. What is the chance that they add up to {target}?", right,
               distinct(right, [("1/11", "There are 11 totals, but they are not equally likely."), (str(Fraction(len(hits) + 1, 36)), "This counts one pair too many."), (f"{len(hits)}/12", "Two dice have 6 × 6 = 36 results, not 12."), ("35/36", "This says it almost always happens.")]),
               "Count the pairs that work, then divide by 6 × 6 = 36.", ["All results: 6 × 6 = 36.", f"Pairs that make {target}: {', '.join(f'({a},{b})' for a, b in hits)}. That is {len(hits)}.", f"{len(hits)}/36" + ("" if f"{len(hits)}/36" == right else f" = {right}") + "."])


# ---------- The other logic words ----------
SHAPES = {"p ∨ ¬p": lambda p, q: True, "p ∧ ¬p": lambda p, q: False, "p → p": lambda p, q: True, "(p ∧ q) → p": lambda p, q: not (p and q) or p, "p → (p ∨ q)": lambda p, q: not p or (p or q),
          "(p ∧ q) ∧ ¬p": lambda p, q: (p and q) and not p, "¬(p ∨ ¬p)": lambda p, q: False, "q ∧ (p ∧ ¬q)": lambda p, q: q and (p and not q), "(p ∨ q) ∨ ¬q": lambda p, q: True}


def always_true(r):
    """This recipe sorts a formula into tautology, contradiction or contingency."""
    formulas = {**SHAPES, **{name: FORMULAS[name] for name in ("p ∧ q", "p ∨ q", "p → q", "p ↔ q")}}
    name = r.choice(list(formulas))
    column = [bool(formulas[name](p, q)) for p, q in ROWS]
    right = "Tautology" if all(column) else "Contradiction" if not any(column) else "Contingency"
    meaning = {"Tautology": "That needs T in every row.", "Contradiction": "That needs F in every row.", "Contingency": "That needs a mix of T and F.", "Not a statement": "It can be worked out as true or false, so it is a statement."}
    return ask(f"What kind of statement is {name}?", right, [(word, why) for word, why in meaning.items() if word != right], "Always true = tautology. Always false = contradiction. A mix = contingency.",
               ["Work out the rows TT, TF, FT, FF.", "They come out " + ", ".join("T" if value else "F" for value in column) + ".", f"So it is a {right.lower()}."])


def swap_or_flip(r):
    """This recipe names the converse, inverse or contrapositive of a rule."""
    p, not_p, q, not_q = r.choice(STORIES)
    forms = {"converse": (f"If {q}, then {p}.", "the converse: swapped only"), "inverse": (f"If {not_p}, then {not_q}.", "the inverse: flipped only"), "contrapositive": (f"If {not_q}, then {not_p}.", "the contrapositive: swapped and flipped"),
             "negation": (f"{capital(p)}, but {not_q}.", "the negation: the rule is broken")}
    word = r.choice(["converse", "inverse", "contrapositive"])
    return ask(f"Rule: 'If {p}, then {q}.' Which one is its {word.upper()}?", forms[word][0], [(text, f"This is {why}.") for name, (text, why) in forms.items() if name != word],
               "Converse = swap. Inverse = flip both. Contrapositive = swap AND flip both.", ["Start with: if p, then q.", {"converse": "Swap the two parts. Do not flip them.", "inverse": "Flip both parts. Do not swap them.", "contrapositive": "Swap the two parts and flip both."}[word], forms[word][0]])


def one_not_both(r):
    """This recipe tests exclusive or in a story."""
    first, second = r.choice([("tea", "coffee"), ("soup", "salad"), ("a cash refund", "a voucher"), ("the morning class", "the evening class"), ("a window seat", "an aisle seat"), ("rice", "bread"), ("a hat", "a mug")])
    return ask(f"'You may have {first} or {second}, but not both.' (exclusive or, ⊕) Which case BREAKS this rule?", f"Having {first} and also {second}",
               [(f"Having {first} only", "Exactly one is what the rule wants."), (f"Having {second} only", "Exactly one is what the rule wants."), ("Neither case can break it", "Taking both breaks 'but not both'.")],
               "p ⊕ q is true when exactly ONE of them is true.", ["Only one: allowed.", "Both together: not allowed."])


LOGIC_WORDS = [always_true, swap_or_flip, one_not_both]
AVERAGES = [mean_value, median_value, mode_value, missing_value, best_average, table_mean]
SPREAD = [range_value, variance_value, deviation_from_variance, compare_spread, quartile_range, outlier_check, bin_width, which_chart]
PROBABILITY = [simple_chance, not_happen, both_happen]


def join(parts, r, seen):
    """This function collects questions for one topic from (recipes, how many) parts."""
    return [question for recipes, how_many in parts for question in pick_questions(recipes, how_many, r, seen)]


def make_exam_style_test(r, seen):
    """This function makes one 30-question test on every exam topic, in study order. Topics named in Amber's notice get more questions."""
    (sets, relations, functions, counting, choosing), stories = RECIPES, STORY_RECIPES
    plan = [[(sets, 1), (stories[0], 2)], [(LOGIC, 3), (LOGIC_WORDS, 2)], [(relations, 3), (stories[1], 1)], [(functions, 3), (stories[2], 1)], [(counting, 1), (stories[3], 1)],
            [(choosing, 3), (stories[4], 1)], [(AVERAGES, 3)], [(SPREAD, 3)], [(PROBABILITY, 2)]]
    return [join(parts, r, seen) for parts in plan]
