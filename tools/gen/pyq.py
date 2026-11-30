"""Authoring helpers for ORIGINAL exam-style questions (this course has no past exams).

A generator tools/gen/gen_SAMP-NN.py builds one Exam and calls .save(). That writes
  tools/raw/SAMP-NN.json            the bank source (RAW_SCHEMA.md), and
  tools/verify/claims/SAMP-NN.json  one or more machine claims per question,
which tools/verify/check.py re-runs independently.

The key rule: every answer that a program can decide is COMPUTED here by running the code
(tools/verify/pyrun.py), never typed by hand. Distractors are typed; they are asserted to differ
from the real output.

Distractor spelling for predict-the-output questions (strings, formatted like real output):
  "3"              one output line          -> `3`
  "3\\n7"           two output lines         -> `3` / `7` on separate lines
  "ERROR:TypeError" the code raises          -> שגיאה: `TypeError`
  "NONE"           no output at all          -> (אין פלט)

Claim types (checked by tools/verify/check.py):
  stdout   {code, stdin?, fmt: code|raw|number, target}   re-run; output must equal the stored answer
  tests    {code, tests, target}                          code + tests must run clean (open questions: the
                                                           solution's python fence is used when code is None)
  findbug  {code, line, fix, tests, target}               buggy code fails the tests, fixed code passes
  fill     {lines, blank, options, correct, tests, target} the correct fill passes, every wrong fill fails
  order    {lines, tests, target}                          the lines in stored order pass the tests
  growth   {count, cls, ns?, target}                       count(n) grows like cls (1, log n, n, n log n, n^2, n^3, 2^n)
  `tests` everywhere may also be a list of (stdin, expected_stdout) pairs: the code is then run as a plain
           script (input -> loop -> print) once per pair and must print exactly the expected lines.
  concept  {why}                                          not executable (definitions, AI dialogue): reviewed by hand
"""
import json
import pathlib
import random
import sys

TOOLS = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOLS / "verify"))
import pyrun  # noqa: E402

RAW = TOOLS / "raw"
CLAIMS = TOOLS / "verify" / "claims"
LETTERS = "abcdefgh"

GROWTH_LABEL = {"1": "$O(1)$", "log n": "$O(\\log n)$", "n": "$O(n)$", "n log n": "$O(n\\log n)$",
                "n^2": "$O(n^2)$", "n^3": "$O(n^3)$", "2^n": "$O(2^n)$", "sqrt n": "$O(\\sqrt{n})$"}

DEFAULT_PREDICT = "מה ידפיס הקוד הבא?"


def fence(code):
    return "```python\n" + code.strip("\n") + "\n```"


def distractor(s):
    if s == "NONE":
        return pyrun.NO_OUTPUT
    if s.startswith("ERROR:"):
        return f"שגיאה: `{s[6:]}`"
    if s.startswith("RAW:"):
        return s[4:]
    return pyrun.fmt_code_value(s)


def _shuffle_options(key, values, correct_index=0):
    """values[correct_index] is correct. Deterministic shuffle by question key. Returns (options, correctId)."""
    idx = list(range(len(values)))
    random.Random(key).shuffle(idx)
    opts, cid = [], None
    for n, i in enumerate(idx):
        opts.append({"id": LETTERS[n], "type": "text", "value": values[i]})
        if i == correct_index:
            cid = LETTERS[n]
    return opts, cid


def _check_distinct(qkey, values):
    if len(set(values)) != len(values):
        raise ValueError(f"{qkey}: duplicate options {values}")
    if not 3 <= len(values) <= 6:
        raise ValueError(f"{qkey}: want 3-6 options, got {len(values)}")


def run_fmt(code, stdin="", fmt="code"):
    res = pyrun.run(code, stdin)
    return pyrun.fmt(res, fmt)


class Steps:
    """Collects the steps of one open question plus their claims."""

    def __init__(self, key):
        self.key, self.steps, self.claims = key, [], []

    def _add(self, step, claim=None):
        k = len(self.steps)
        self.steps.append(step)
        if claim is not None:
            claim["target"] = f"step:{k}"
            self.claims.append(claim)
        return step

    def predict(self, prompt, code, wrong, explain, stdin="", show_code=True):
        """choice step whose right option is the real output of `code`."""
        right = run_fmt(code, stdin)
        vals = [right] + [distractor(w) for w in wrong]
        _check_distinct(f"{self.key} step {len(self.steps)}", vals)
        opts, cid = _shuffle_options(f"{self.key}-s{len(self.steps)}", vals)
        text = prompt + ("\n" + fence(code) if show_code else "")
        return self._add({"type": "choice", "prompt": text, "options": opts, "correctId": cid, "explain": explain},
                         {"type": "stdout", "code": code, "stdin": stdin, "fmt": "code", "shown": show_code})

    def choice(self, prompt, right, wrong, explain, claim):
        """choice step with a typed right answer; claim is required: a stdout claim (fmt raw/code) or concept."""
        vals = [right] + list(wrong)
        _check_distinct(f"{self.key} step {len(self.steps)}", vals)
        opts, cid = _shuffle_options(f"{self.key}-s{len(self.steps)}", vals)
        return self._add({"type": "choice", "prompt": prompt, "options": opts, "correctId": cid, "explain": explain},
                         dict(claim))

    def numeric(self, prompt, code, explain, stdin=""):
        """numeric step; the answer is what `code` prints (one number)."""
        out = run_fmt(code, stdin, "raw")
        ans = float(out)
        ans = int(ans) if ans == int(ans) else ans
        return self._add({"type": "numeric", "prompt": prompt, "answer": ans, "tol": 0, "explain": explain},
                         {"type": "stdout", "code": code, "stdin": stdin, "fmt": "number"})

    def text(self, prompt, code, explain, extra_accept=(), stdin=""):
        """text step; the first accepted answer is what `code` prints."""
        out = run_fmt(code, stdin, "raw")
        return self._add({"type": "text", "prompt": prompt, "accept": [out, *extra_accept], "normalize": "none",
                          "explain": explain},
                         {"type": "stdout", "code": code, "stdin": stdin, "fmt": "raw"})

    def order(self, prompt, lines, tests, explain):
        """order step: `lines` in the correct order; joined they must pass `tests`."""
        return self._add({"type": "order", "prompt": prompt, "lines": list(lines), "code": True, "explain": explain},
                         {"type": "order", "lines": list(lines), "tests": tests})

    def findbug(self, prompt, lines, bug_index, fix, tests, explain):
        """findbug step: lines are the BROKEN version; replacing lines[bug_index] by fix must make tests pass."""
        return self._add({"type": "findbug", "prompt": prompt, "lines": list(lines), "bugIndex": bug_index,
                          "code": True, "explain": explain},
                         {"type": "findbug", "code": "\n".join(lines), "line": bug_index + 1, "fix": fix,
                          "tests": tests})

    def fillblank(self, prompt, lines, right, wrong, tests, explain):
        """fillblank step: one line is exactly '___' (keep its indentation in the option text)."""
        blank = [i for i, l in enumerate(lines) if l.strip() == "___"]
        if len(blank) != 1:
            raise ValueError(f"{self.key}: fillblank needs exactly one ___ line")
        vals = [right] + list(wrong)
        _check_distinct(f"{self.key} step {len(self.steps)}", vals)
        opts, cid = _shuffle_options(f"{self.key}-s{len(self.steps)}", vals)
        return self._add({"type": "fillblank", "prompt": prompt, "lines": list(lines), "blankIndex": blank[0],
                          "options": opts, "correctId": cid, "code": True, "explain": explain},
                         {"type": "fill", "lines": list(lines), "blank": blank[0], "right": right,
                          "wrong": list(wrong), "tests": tests})


class Exam:
    def __init__(self, code, label):
        self.code, self.label = code, label
        self.questions, self.claims = [], {}
        self.num = 0

    # ---------- helpers ----------
    def _next(self):
        self.num += 1
        return self.num, f"{self.code}-Q{self.num}"

    def _claim(self, qid, claim):
        self.claims.setdefault(qid, []).append(claim)

    def _mcq(self, topic, question, vals, explanation, points=None):
        num, qid = self._next()
        _check_distinct(qid, vals)
        opts, cid = _shuffle_options(qid, vals)
        q = {"num": num, "kind": "mcq", "topic": topic, "question": question, "official": False,
             "confidence": "high", "options": opts, "correctId": cid, "explanation": explanation}
        if points:
            q["points"] = points
        self.questions.append(q)
        return qid

    # ---------- MCQ builders ----------
    def predict(self, topic, code, wrong, explanation, question=DEFAULT_PREDICT, stdin="", points=None):
        """Predict-the-output MCQ. The right option is the real output of `code` (run now, re-run by check.py)."""
        right = run_fmt(code, stdin)
        vals = [right] + [distractor(w) for w in wrong]
        q = question
        if stdin:
            shown = "`, `".join(stdin.strip("\n").split("\n"))
            q += f"\nהקלט מהמשתמש (שורה אחרי שורה): `{shown}`"
        qid = self._mcq(topic, q + "\n" + fence(code), vals, explanation, points)
        self._claim(qid, {"type": "stdout", "code": code, "stdin": stdin, "fmt": "code", "target": "answer"})
        return qid

    def mcq(self, topic, question, right, wrong, explanation, claim, points=None):
        """General MCQ with a typed right answer. claim: {"type":"stdout","code":...,"fmt":"raw"|"code"} whose
        output must equal `right`, or {"type":"tests",...}, or {"type":"concept","why":"..."}."""
        qid = self._mcq(topic, question, [right] + list(wrong), explanation, points)
        c = dict(claim)
        c.setdefault("target", "answer")
        if c["type"] == "stdout":
            c.setdefault("stdin", "")
            c.setdefault("fmt", "raw")
            got = run_fmt(c["code"], c["stdin"], c["fmt"])
            if got != right:
                raise ValueError(f"{qid}: claim prints {got!r} but the right option is {right!r}")
        self._claim(qid, c)
        return qid

    def findbug_mcq(self, topic, code, bug_line, fix, tests, wrong_lines, explanation, question=None, points=None):
        """'Which line has the bug?' Options are line numbers. bug_line is 1-based; fix replaces that line."""
        question = question or "בקוד הבא יש באג אחד. באיזו שורה הוא נמצא?"
        numbered = "\n".join(f"{i + 1:>2}  {l}" for i, l in enumerate(code.strip("\n").split("\n")))
        vals = [f"שורה {bug_line}"] + [f"שורה {w}" for w in wrong_lines]
        qid = self._mcq(topic, question + "\n" + fence(numbered), vals, explanation, points)
        self._claim(qid, {"type": "findbug", "code": code.strip("\n"), "line": bug_line, "fix": fix, "tests": tests,
                          "target": "answer"})
        return qid

    def complexity(self, topic, code, count, cls, wrong, explanation, question=None, ns=None, points=None):
        """Big-O MCQ. `count` is Python defining steps(n) -> number of basic steps of `code` for input size n
        (a faithful instrumented copy). cls / wrong are keys of GROWTH_LABEL."""
        question = question or "מהי סיבוכיות זמן הריצה של הקוד הבא, כפונקציה של $n$?"
        vals = [GROWTH_LABEL[cls]] + [GROWTH_LABEL[w] for w in wrong]
        qid = self._mcq(topic, question + "\n" + fence(code), vals, explanation, points)
        c = {"type": "growth", "count": count, "cls": cls, "target": "answer"}
        if ns:
            c["ns"] = ns
        self._claim(qid, c)
        return qid

    # ---------- open questions ----------
    def open(self, topic, kind, question, solution, rubric, pitfalls, steps, tests=None, points=None,
             solution_claim=None):
        """Open question (kind code|algorithm|computation). solution: rich text; for kind "code" it must contain one
        ```python fence, and `tests` (asserts) are run against it. rubric: [(text, points)]. steps: a Steps object."""
        num, qid = self._next()
        q = {"num": num, "kind": kind, "topic": topic, "question": question, "official": False,
             "confidence": "high", "solution": solution, "solutionSource": "solved",
             "rubric": [{"text": t, "points": p} for t, p in rubric], "rubricSource": "ai-verified",
             "pitfalls": list(pitfalls), "steps": steps.steps, "stepsSource": "ai-verified"}
        if points:
            q["points"] = points
        self.questions.append(q)
        if tests:
            self._claim(qid, {"type": "tests", "code": None, "tests": tests, "target": "solution"})
        if solution_claim:
            c = dict(solution_claim)
            c.setdefault("target", "solution")
            self._claim(qid, c)
        for c in steps.claims:
            self._claim(qid, c)
        return qid

    def steps(self):
        return Steps(f"{self.code}-Q{self.num + 1}")

    # ---------- output ----------
    def save(self):
        RAW.mkdir(exist_ok=True)
        CLAIMS.mkdir(parents=True, exist_ok=True)
        raw = {"examCode": self.code, "examLabel": self.label, "year": 2026,
               "sourceFile": "original (AI-authored, no past exams exist for this course)",
               "questions": self.questions}
        (RAW / f"{self.code}.json").write_text(json.dumps(raw, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (CLAIMS / f"{self.code}.json").write_text(json.dumps(self.claims, ensure_ascii=False, indent=1) + "\n",
                                                  encoding="utf-8")
        print(f"{self.code}: {len(self.questions)} questions written")
