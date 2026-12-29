"""This script checks the answers in Python, mixes the choices and writes the maths tests page.

Run: python3 build.py <output.html>
"""
import itertools as it
import json
import math
import random
import sys
from pathlib import Path

from more_tests import make_test
from questions import BANK
from statistics_style import make_exam_style_test

EXTRA_TESTS = 4
EXAM_STYLE_TESTS = 10
TOPICS = ["Sets", "Logic", "Relations", "Functions", "Counting", "Permutations and combinations", "Averages", "Spread and charts", "Probability"]
BASIC_TOPICS = [0, 2, 3, 4, 5]

U5 = {1, 2, 3, 4, 5}
BITS = list(it.product("01", repeat=3))
PEOPLE = ["m1", "m2", "m3", "w1", "w2"]


def show(items):
    """This function writes a Python set the way the quiz shows it."""
    return "{" + ", ".join(str(item) for item in sorted(items)) + "}"


def circle_count(size):
    """This function counts seatings round a table, treating turns as the same."""
    return len({min(p[i:] + p[:i] for i in range(size)) for p in it.permutations(range(size))})


# Question number -> the answer worked out by brute force wherever it can be counted.
CHECKS = {
    2: len({1, 2, 2, 3}), 3: show({1, 2, 3} | {3, 4, 5}), 4: show({1, 2, 3, 4} & {3, 4, 5}),
    5: show({1, 2, 3, 4} - {3, 4, 5}), 6: show({1, 2, 3, 4, 5, 6} - {2, 4, 6}),
    8: sum(1 for n in range(4) for _ in it.combinations("abc", n)),
    9: len(set(range(18)) | set(range(10, 25))), 10: show(U5 - ({1, 2} | {2, 3})),
    11: len(list(it.product("abc", "xy"))),
    13: "{" + ", ".join(f"({a},{b})" for a in (1, 2, 3) for b in (1, 2, 3) if a < b) + "}",
    20: 2 ** len(list(it.product("ab", "xy"))), 24: 2 * 4 + 3, 29: 3 * (4 + 2),
    30: len(list(it.product("abc", repeat=2))), 31: 3 + 4, 32: len(list(it.product(range(4), range(3)))),
    33: len(list(it.product(range(2), range(3), range(2)))), 34: len(list(it.product(range(2), range(3)))) + 4,
    35: math.factorial(5), 36: math.factorial(0), 37: math.factorial(6) // math.factorial(4),
    38: f"{len(list(it.product(range(10), repeat=3))):,}", 39: len(list(it.permutations(range(10), 3))),
    40: sum("1" in code for code in BITS), 42: len(list(it.permutations(range(5), 2))),
    43: len(list(it.combinations(range(5), 2))), 44: len(list(it.permutations(range(8), 3))),
    45: len(list(it.combinations(range(6), 3))), 46: f"Use 10C2 = {math.comb(10, 8)}",
    47: len(set(it.permutations("BOOK"))), 48: circle_count(5),
    49: len(list(it.product(it.combinations(range(4), 2), range(3)))),
    50: sum(any(p[0] == "w" for p in pair) for pair in it.combinations(PEOPLE, 2)),
}


def pack(test, mixer):
    """This function mixes the choices of one test and returns it ready for the page. The first tests have only the five basic topics."""
    topics = BASIC_TOPICS if len(test) == len(BASIC_TOPICS) else range(len(TOPICS))
    assert sum(map(len, test)) in (50, 60), [len(questions) for questions in test]
    packed = []
    for topic_index, questions in zip(topics, test, strict=True):
        for question in questions:
            options = [[question["right"], ""]] + [list(choice) for choice in question["wrong"]]
            assert len({text for text, _ in options}) == 4, question["q"]
            mixer.shuffle(options)
            answer = next(i for i, option in enumerate(options) if option[0] == question["right"])
            packed.append({"t": topic_index, "q": question["q"], "o": options, "a": answer,
                           "h": question["hint"], "s": question["steps"], "f": question["fig"]})
    return packed


def build_tests():
    """This function checks the hand-written test, then adds the extra tests."""
    first = [questions for _, questions in BANK]
    for number, question in enumerate((q for questions in first for q in questions), 1):
        assert question["right"] == str(CHECKS.get(number, question["right"])), (number, question["right"])
    seen = {q["q"] + q["right"] for questions in first for q in questions}
    tests = [pack(first, random.Random(50))]
    for number in range(2, EXTRA_TESTS + 2):
        tests.append(pack(make_test(random.Random(number), seen), random.Random(100 + number)))
    for number in range(EXTRA_TESTS + 2, EXTRA_TESTS + 2 + EXAM_STYLE_TESTS):
        tests.append(pack(make_exam_style_test(random.Random(number), seen), random.Random(100 + number)))
    return tests


if __name__ == "__main__":
    built = build_tests()
    page = Path(__file__).with_name("page.html").read_text()
    page = page.replace("/*DATA*/[]", json.dumps(built, ensure_ascii=False)).replace("/*TOPICS*/[]", json.dumps(TOPICS))
    Path(sys.argv[1]).write_text(page)
    print(len(built), "tests,", sum(map(len, built)), "questions")
