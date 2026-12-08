# Builds the exam question bank inside the HTML quiz page.
# Usage: python3 -I build_html_bank.py <this folder> <quiz html file>
import builtins
import contextlib
import io
import json
import sys

HERE, HTML_PATH = sys.argv[1], sys.argv[2]
BANK_PATH = "/home/kopi/projects/amber-exam-prep/app/assets/banks/python.json"
START, END = "/* EXAM_BANK_START */", "/* EXAM_BANK_END */"


# This function runs a code sample with fake keyboard input and returns its output and error name.
def run(code, typed):
    answers = iter(typed or [])
    real_input = builtins.input
    builtins.input = lambda prompt="": next(answers)
    output = io.StringIO()
    error = None
    try:
        with contextlib.redirect_stdout(output):
            exec(compile(code, "<question>", "exec"), {})
    except Exception as problem:
        error = type(problem).__name__
    finally:
        builtins.input = real_input
    return output.getvalue().rstrip("\n"), error


# This function checks that every new question's code really gives the stated output or error.
def verify(new_questions):
    failures = []
    for number, item in enumerate(new_questions, 1):
        if item["out"] is None and item["err"] is None:
            continue
        output, error = run(item["code"], item["inp"])
        if item["err"] and error != item["err"]:
            failures.append((number, "expected", item["err"], "got", error))
        if item["out"] is not None and (error or output != item["out"]):
            failures.append((number, "expected", repr(item["out"]), "got", repr(output), error))
    return failures


# This function turns an Amber app bank question into the page's question format.
def from_bank(number, item):
    return {"id": 1000 + number, "type": "mcq", "unit": item["topic"], "source": "Amber bank",
            "scenario": item["scenario"], "q": item["question"], "code": item.get("code") or "",
            "options": item["options"], "answer": item["options"][item["answer"]],
            "explain": item["explanation"], "walkthrough": item.get("walkthrough") or []}


# This function turns a new question into the page's question format.
def from_new(number, item):
    return {"id": 2000 + number, "type": "mcq", "unit": item["unit"], "source": "New",
            "scenario": item["scenario"], "q": item["question"], "code": item["code"],
            "options": [item["answer"], *item["wrong"]], "answer": item["answer"],
            "explain": item["explain"], "walkthrough": []}


namespace = {}
exec(open(f"{HERE}/new_questions.py").read(), namespace)
new_questions = namespace["NEW"]
failures = verify(new_questions)
if failures:
    for failure in failures:
        print("FAIL", *failure)
    sys.exit(1)

bank = json.load(open(BANK_PATH))
exam_bank = [from_bank(n, item) for n, item in enumerate(bank["questions"], 1)]
exam_bank += [from_new(n, item) for n, item in enumerate(new_questions, 1)]

html = open(HTML_PATH).read()
before, rest = html.split(START)
_, after = rest.split(END)
block = START + "\nconst EXAM_BANK = " + json.dumps(exam_bank, ensure_ascii=False, indent=0) + ";\n" + END
open(HTML_PATH, "w").write(before + block + after)
checked = sum(1 for item in new_questions if item["out"] is not None or item["err"])
print(f"{len(new_questions)} new questions ({checked} code answers run and matched), {len(exam_bank)} bank questions written")
