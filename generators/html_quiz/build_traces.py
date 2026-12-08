# Runs every quiz program line by line and writes a plain-English trace into the HTML quiz.
# Usage: python3 -I build_traces.py <questions.json exported from the page> <quiz html file>
import builtins
import contextlib
import io
import json
import re
import sys
import types

QUESTIONS_PATH, HTML_PATH = sys.argv[1], sys.argv[2]
START, END = "/* TRACES_START */", "/* TRACES_END */"
MAX_EVENTS = 150
SAMPLE_INPUT = {
    1: ["65"], 6: ["4"], 7: ["17.5"], 20: ["18"], 23: ["70"], 24: ["250.50", "2"], 25: ["70"],
    112: ["3"], 113: ["2.5"], 119: ["7"], 138: ["19"], 141: ["85"], 1002: ["5", "3"],
    1008: ["12", "8"], 1009: ["19"], 1077: ["Yes"], 1103: ["5", "7", "0"], 1110: ["wrong", "secret"],
    2008: ["Ann"], 2009: ["12", "8"],
}


class RunsForever(Exception):
    """Raised when a program goes past the step limit, such as an endless loop."""


class OutOfInput(Exception):
    """Raised when a program asks for more typed input than the sample gives."""


# This function returns the full program a question is about, with any gaps filled in.
def program_of(question):
    if question.get("template"):
        return re.sub(r"\{(\d+)\}", lambda m: question["answers"][int(m.group(1))], question["template"])
    if question.get("lines"):
        return "\n".join(question["lines"])
    return question.get("code") or ""


# This function describes a value the way a student would write it.
def show(value):
    if isinstance(value, types.FunctionType):
        return f"function {value.__name__}"
    if isinstance(value, types.ModuleType):
        return f"module {value.__name__}"
    text = repr(value)
    return text if len(text) <= 45 else text[:42] + "..."


# This class runs one program under a tracer and collects what each line did.
class Tracer:
    def __init__(self, code, typed):
        self.code = code
        self.typed = list(typed)
        self.events = []
        self.output = io.StringIO()
        self.globals = {"__name__": "__quiz__"}
        self.kept_frames = []

    # This method snapshots the variables the student can see at this moment.
    def variables(self, frame):
        seen = {k: show(v) for k, v in self.globals.items()
                if not k.startswith("__") and not isinstance(v, types.ModuleType)}
        if frame.f_code.co_name != "<module>":
            for name, value in frame.f_locals.items():
                seen[f"{name} (inside {frame.f_code.co_name})"] = show(value)
        return seen

    # This method is called by Python on every line, call and return inside the quiz program.
    def trace(self, frame, event, argument):
        if frame.f_code.co_filename != "<q>":
            return None
        if event in ("line", "return"):
            if len(self.events) >= MAX_EVENTS:
                raise RunsForever()
            self.kept_frames.append(frame)
            self.events.append({"kind": event, "line": frame.f_lineno, "frame": id(frame),
                                "function": frame.f_code.co_name, "vars": self.variables(frame),
                                "out": len(self.output.getvalue()),
                                "returned": show(argument) if event == "return" else None,
                                "caller": frame.f_back.f_lineno if event == "return" and frame.f_back else None})
        return self.trace

    # This method stands in for input(): it shows the prompt and "types" the next sample answer.
    def fake_input(self, prompt=""):
        if not self.typed:
            raise OutOfInput()
        answer = self.typed.pop(0)
        self.output.write(f"{prompt}{answer}\n")
        self.events[-1]["typed"] = answer
        return answer

    # This method runs the program and returns the error name and message, if any.
    def run(self):
        compiled = compile(self.code, "<q>", "exec")
        real_input = builtins.input
        builtins.input = self.fake_input
        sys.settrace(self.trace)
        try:
            with contextlib.redirect_stdout(self.output):
                exec(compiled, self.globals)
            return None
        except (RunsForever, OutOfInput):
            raise
        except Exception as problem:
            return f"{type(problem).__name__}: {problem}"
        finally:
            sys.settrace(None)
            builtins.input = real_input


# This function says what changed between two variable snapshots.
def changes(before, after):
    notes = []
    for name, value in after.items():
        if name not in before:
            notes.append(f"{name.split(' ')[0]} is defined" if value.startswith("function ")
                         else f"{name} is set to {value}")
        elif before[name] != value:
            notes.append(f"{name} changes from {before[name]} to {value}")
    return notes


# This function returns the indentation width of a line of code.
def indent(text):
    return len(text) - len(text.lstrip(" "))


# This function explains whether an if/elif/while/for line led into its block or past it.
def control_note(code_line, step_line, next_same_frame, source_lines):
    word = code_line.strip().split(" ")[0].rstrip(":")
    if word not in ("if", "elif", "while", "for"):
        return None
    went_inside = next_same_frame is not None and next_same_frame > step_line and \
        indent(source_lines[next_same_frame - 1]) > indent(code_line)
    if word == "for":
        return None if went_inside else "no values left, so the loop ends"
    if went_inside:
        return "the condition is True, so the indented lines run" + (" (again)" if word == "while" else "")
    return "the condition is False, so the indented lines are skipped" + (" and the loop ends" if word == "while" else "")


# This function returns the variables to compare against, treating a newly entered function call as fresh.
def vars_before(event, following):
    entering_call = following is not None and following["frame"] != event["frame"] and following["function"] != "<module>"
    if entering_call:
        return {name: value for name, value in event["vars"].items() if "(inside" not in name}
    return event["vars"]


# This function rewords the parameter notes of a function that is just being called.
def call_notes(event, following, notes):
    entering_call = following is not None and following["frame"] != event["frame"] and following["function"] != "<module>"
    if not entering_call:
        return notes
    reworded = []
    for note in notes:
        match = re.match(r"(\w+) \(inside (\w+)\) is set to (.+)", note)
        reworded.append(f"{match.group(2)}() is called with {match.group(1)} = {match.group(3)}" if match else note)
    if not any("is called" in note for note in reworded):
        reworded.insert(0, f"{following['function']}() is called")
    return reworded


# This function turns the raw tracer events into readable steps.
def build_steps(tracer, error, source_lines):
    output = tracer.output.getvalue()
    events = tracer.events
    steps = []
    for index, event in enumerate(events):
        following = events[index + 1] if index + 1 < len(events) else None
        after_vars = following["vars"] if following else tracer.variables_at_end
        out_end = following["out"] if following else len(output)
        printed = output[event["out"]:out_end]
        if event["kind"] == "return":
            if event["function"] == "<module>":
                if steps and printed:
                    steps[-1]["o"] = (steps[-1]["o"] + "\n" + printed).strip("\n")
                continue
            notes = [f"gives back {event['returned']}", f"Python goes back to line {event['caller']}"]
            notes += call_notes(event, following, changes(vars_before(event, following), after_vars))
            steps.append({"n": event["line"], "c": f"{event['function']}() finishes",
                          "t": notes, "o": printed.rstrip("\n")})
            continue
        code_line = source_lines[event["line"] - 1]
        next_same = next((e["line"] for e in events[index + 1:]
                          if e["frame"] == event["frame"] and e["kind"] == "line"), None)
        notes = []
        control = control_note(code_line, event["line"], next_same, source_lines)
        if control:
            notes.append(control)
        notes += call_notes(event, following, changes(vars_before(event, following), after_vars))
        if "typed" in event:
            notes.append(f"you type {event['typed']}")
        steps.append({"n": event["line"], "c": code_line.strip(), "t": notes, "o": printed.rstrip("\n")})
    if error:
        steps.append({"n": steps[-1]["n"] if steps else 1, "c": "Python stops", "t": [error], "o": "", "e": True})
    return steps


# This function traces one question's program and returns its steps, or None if it cannot be traced.
def trace_question(question):
    code = program_of(question)
    if not code.strip():
        return None
    source_lines = code.split("\n")
    try:
        compile(code, "<q>", "exec")
    except SyntaxError as problem:
        return {"steps": [{"n": problem.lineno or 1, "c": "Python checks the program before running it",
                           "t": [f"{type(problem).__name__} on line {problem.lineno}: {problem.msg}",
                                 "nothing runs at all, not even the lines before it"], "o": "", "e": True}],
                "input": [], "forever": False}
    tracer = Tracer(code, SAMPLE_INPUT.get(question["id"], []))
    forever = False
    try:
        error = tracer.run()
    except RunsForever:
        error, forever = None, True
    except OutOfInput:
        return None
    tracer.variables_at_end = {k: show(v) for k, v in tracer.globals.items()
                               if not k.startswith("__") and not isinstance(v, types.ModuleType)}
    steps = build_steps(tracer, error, source_lines)
    if forever:
        steps.append({"n": steps[-1]["n"], "c": "…and so on", "t": ["this never stops: nothing makes the loop condition False"], "o": "", "e": True})
    return {"steps": steps, "input": SAMPLE_INPUT.get(question["id"], []), "forever": forever}


questions = json.load(open(QUESTIONS_PATH))
traces, skipped = {}, []
for question in questions:
    result = trace_question(question)
    if result:
        traces[question["id"]] = result
    elif program_of(question).strip():
        skipped.append(question["id"])

html = open(HTML_PATH).read()
before, rest = html.split(START)
_, after = rest.split(END)
block = START + "\nconst TRACES = " + json.dumps(traces, ensure_ascii=False) + ";\n" + END
open(HTML_PATH, "w").write(before + block + after)
longest = max(len(t["steps"]) for t in traces.values())
print(f"{len(traces)} programs traced, skipped {skipped}, longest trace {longest} steps")
