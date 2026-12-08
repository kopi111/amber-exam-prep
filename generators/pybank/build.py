import io, json, random, sys, contextlib, builtins
HERE = sys.argv[1]
OUT = "/home/kopi/projects/amber-exam-prep/app/assets/banks/python.json"
ns = {}
for f in ["q1", "q2", "q3", "q4", "q5", "q6", "extra1", "extra2", "extra3", "examples"]:
    exec(open(f"{HERE}/{f}.py").read(), ns)
Q, EX, EXAMPLES = ns["Q"], ns["EX"], ns["EXAMPLES"]
assert len(Q) == 180 and sorted(EX) == list(range(1, 181)), (len(Q), len(EX))

def run(code, inp=None):
    feed = iter(inp or [])
    buf = io.StringIO()
    err = None
    real_input = builtins.input
    builtins.input = lambda prompt="": next(feed)
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(code, "<q>", "exec"), {})
    except Exception as e:
        err = type(e).__name__
    finally:
        builtins.input = real_input
    return buf.getvalue(), err

def bars(out):
    return " | ".join(out.rstrip("\n").split("\n"))

problems, norun = [], []
built = []
for n, x in enumerate(Q, 1):
    e = EX[n]
    embedded = x["s"].split("\n\n", 1)[1] if "\n\n" in x["s"] else None
    scenario = e["s"] or x["s"].split("\n\n", 1)[0]
    assert "\n\n" not in scenario
    question = e["q"] or x["q"]
    if "\n\n" in question:
        question, emb2 = question.split("\n\n", 1)
        embedded = embedded or emb2
    code = e["code"] or x["c"] or embedded
    if not code:
        problems.append((n, "no code")); continue
    inp = e["inp"] or x["inp"]
    expect = e["expect"]
    # 1. original output/err check on x["c"]
    if x["c"]:
        out, err = run(x["c"], x["inp"])
        if x["err"]:
            if not err or err not in x["a"]:
                problems.append((n, "c expected error", err))
        elif err or bars(out) != x["a"]:
            problems.append((n, "c output mismatch", bars(out), x["a"], err))
    # 2. display code must run, or raise the expected error
    if e["norun"]:
        norun.append((n, e["norun"]))
    else:
        out, err = run(code, inp)
        want = expect or (err if x["err"] and err and err in x["a"] else None)
        if x["err"] and not expect and not (err and err in x["a"]):
            problems.append((n, "display code should raise error named in answer", err))
        elif err != want:
            problems.append((n, "display code error", err, "expected", want))
        if question.startswith("What does this program print") and not err and bars(out) != x["a"]:
            problems.append((n, "printed answer mismatch", bars(out), x["a"]))
    if code.count("\n") + 1 > 12:
        problems.append((n, "code too long"))
    for vcode, exp in (x["verify"] or []):
        out, err = run(vcode)
        if out.rstrip("\n") != exp:
            problems.append((n, "verify mismatch", out, exp, err))
    if not 2 <= len(e["walk"]) <= 6:
        problems.append((n, "walk length"))
    opts = [x["a"]] + x["w"]
    if len(set(opts)) != 4:
        problems.append((n, "dup options"))
    built.append(dict(x=x, scenario=scenario, question=question, code=code, walk=e["walk"]))

examples = {}
for t, exs in EXAMPLES.items():
    if not 6 <= len(exs) <= 8:
        problems.append((t, "example count", len(exs)))
    examples[t] = []
    for ex in exs:
        if "input(" in ex["code"]:
            problems.append((t, ex["title"], "uses input"))
        out, err = run(ex["code"])
        if err:
            problems.append((t, ex["title"], "example error", err))
        out = out.rstrip("\n")
        out2, _ = run(ex["code"])
        if out2.rstrip("\n") != out:
            problems.append((t, ex["title"], "non-deterministic output"))
        if ex["code"].count("\n") + 1 > 12:
            problems.append((t, ex["title"], "example code too long"))
        examples[t].append({"title": ex["title"], "code": ex["code"], "output": out, "explanation": ex["explanation"]})

if problems:
    for p in problems:
        print(p)
    sys.exit(1)

TOPICS = [
 ("u1", "Unit 1 – Introduction to Programming"),
 ("u2", "Unit 2 – Variables, Data Types & Operators"),
 ("u3", "Unit 3 – Decision Structures"),
 ("u4", "Unit 4 – Iteration Structures"),
 ("u5", "Unit 5 – Functions & Modular Programming"),
 ("u6", "Unit 6 – Python Data Structures"),
]
NOTES = json.load(open(f"{HERE}/notes.json"))

rng = random.Random(20261208)
positions = [0, 1, 2, 3] * 45
rng.shuffle(positions)
questions = []
for i, b in enumerate(built):
    x = b["x"]
    wrongs = x["w"][:]
    rng.shuffle(wrongs)
    pos = positions[i]
    opts = wrongs[:pos] + [x["a"]] + wrongs[pos:]
    expl = x["e"]
    if any(" | " in o for o in opts):
        expl += " In the options, a vertical bar separates lines of output."
    questions.append({"id": f"py-{i+1:03d}", "topic": x["t"], "scenario": b["scenario"], "question": b["question"],
                      "code": b["code"], "options": opts, "answer": pos, "explanation": expl, "walkthrough": b["walk"]})

bank = {"id": "python", "name": "Python Programming", "examDate": "2026-12-08", "examTime": "9:00 AM – 12:00 PM",
        "topics": [{"id": t, "name": nm, "notes": NOTES[t], "examples": examples[t]} for t, nm in TOPICS],
        "questions": questions}
json.dump(bank, open(OUT, "w"), ensure_ascii=False, indent=1)

# ---- validation of the written file ----
b = json.load(open(OUT))
ids = [qq["id"] for qq in b["questions"]]
valid_topics = {t["id"] for t in b["topics"]}
assert len(b["questions"]) == 180 and len(set(ids)) == 180
counts = {}
for qq in b["questions"]:
    assert set(qq) == {"id", "topic", "scenario", "question", "code", "options", "answer", "explanation", "walkthrough"}
    assert isinstance(qq["code"], str) and qq["code"].strip()
    assert "\n\n(Separate" not in qq["question"] and "vertical bar" not in qq["question"]
    assert len(qq["options"]) == 4 and len(set(qq["options"])) == 4
    assert qq["answer"] in range(4) and qq["topic"] in valid_topics
    assert 2 <= len(qq["walkthrough"]) <= 6
    for o in qq["options"]:
        assert "all of the above" not in o.lower() and "none of the above" not in o.lower()
    counts[qq["topic"]] = counts.get(qq["topic"], 0) + 1
assert len({qq["scenario"] for qq in b["questions"]}) == 180
for t in b["topics"]:
    assert 12 <= len(t["notes"]) <= 20, (t["id"], len(t["notes"]))
    assert 6 <= len(t["examples"]) <= 8
    for ex in t["examples"]:
        out, err = run(ex["code"])
        assert err is None and out.rstrip("\n") == ex["output"], ex["title"]
pos = [0, 0, 0, 0]
longest = 0
for qq in b["questions"]:
    pos[qq["answer"]] += 1
    L = [len(o) for o in qq["options"]]
    if L[qq["answer"]] == max(L) and L.count(max(L)) == 1:
        longest += 1
print("per topic", counts)
print("questions with code", sum(1 for qq in b["questions"] if qq["code"].strip()))
print("answer positions", pos)
print("correct is uniquely longest:", longest, "of 180")
print("notes per topic", {t["id"]: len(t["notes"]) for t in b["topics"]})
print("examples per topic", {t["id"]: len(t["examples"]) for t in b["topics"]})
print("walkthrough sentences", sum(len(qq["walkthrough"]) for qq in b["questions"]))
print("not executed:", norun)
