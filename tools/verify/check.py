"""Re-verify every machine claim against the shipped answers, by RUNNING the code with Python.

  PYTHONUTF8=1 py tools/verify/check.py                 bank + all guided courses
  PYTHONUTF8=1 py tools/verify/check.py bank [SAMP-04]  bank only (optionally some sets)
  PYTHONUTF8=1 py tools/verify/check.py courses [id]    guided courses only (optionally one course)

Bank claims:   tools/verify/claims/<CODE>.json           {"<question id>": [claim, ...]}   (written by tools/gen/pyq.py)
Course claims: tools/verify/needhelp/<course>/claims.json {"<level question id>": [claim, ...]} (hand-written)
Claim types are documented in tools/gen/pyq.py. Targets: "answer" (the MCQ's right option), "step:<k>" (bank step k,
or "step" for a guided-course step question), "solution" (the python fence in the solution).
Every bank question and every non-bankId course question needs >= 1 claim. Exit 1 on any failure. ASCII output only.
"""
import json
import math
import pathlib
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import pyrun  # noqa: E402

RAW = ROOT / "tools" / "raw"
CLAIMS = HERE / "claims"
NEEDHELP = HERE / "needhelp"
CODE_RE = re.compile(r"^SAMP-\d+\.json$")
FENCE_RE = re.compile(r"```python\n(.*?)\n```", re.S)
GROWTH = {
    "1": lambda n: 1.0, "log n": lambda n: math.log2(n), "sqrt n": lambda n: math.sqrt(n), "n": lambda n: float(n),
    "n log n": lambda n: n * math.log2(n), "n^2": lambda n: float(n * n), "n^3": lambda n: float(n ** 3),
    "2^n": lambda n: 2.0 ** n,
}
GROWTH_LABEL = {"1": "$O(1)$", "log n": "$O(\\log n)$", "n": "$O(n)$", "n log n": "$O(n\\log n)$",
                "n^2": "$O(n^2)$", "n^3": "$O(n^3)$", "2^n": "$O(2^n)$", "sqrt n": "$O(\\sqrt{n})$"}


def a(s):
    return str(s).encode("ascii", "backslashreplace").decode()


def opt_value(item, oid):
    for o in item.get("options") or []:
        if o["id"] == oid:
            return o["value"]
    return None


def fit_growth(count_code, ns):
    prog = count_code + "\nimport json\nprint(json.dumps([steps(n) for n in %r]))\n" % (list(ns),)
    res = pyrun.run(prog, timeout=120)
    if res.exc:
        return None, f"count code raised {res.exc}: {res.stderr.strip().splitlines()[-1:]}"
    counts = json.loads(res.stdout)
    best, spread = None, None
    for cls, f in GROWTH.items():
        try:
            rs = [c / f(n) for c, n in zip(counts, ns) if f(n) > 0]
        except OverflowError:
            continue
        if not rs or min(rs) <= 0:
            continue
        sp = math.log(max(rs) / min(rs))
        if spread is None or sp < spread:
            best, spread = cls, sp
    return best, f"counts={counts}"


def run_tests(code, tests, timeout=20):
    """tests is either a string of asserts appended to code, or a list of [stdin, expected_stdout] cases for a
    plain script (input -> loop -> print): every case must print exactly the expected lines. A failure comes back
    as a RunResult whose exc is set (Mismatch when the output differs)."""
    if isinstance(tests, str):
        return pyrun.run(code + "\n\n" + tests, timeout=timeout)
    for stdin, want in tests:
        r = pyrun.run(code, stdin, timeout=timeout)
        if r.exc:
            return r
        if pyrun.lines_of(r.stdout) != pyrun.lines_of(want):
            return pyrun.RunResult(r.stdout, "Mismatch", f"stdin {stdin!r}: printed {r.stdout!r}, expected {want!r}")
    return pyrun.RunResult("", None, "")


class Checker:
    def __init__(self):
        self.fail, self.n_claims, self.n_run, self.by_type = [], 0, 0, {}

    def F(self, where, msg):
        self.fail.append(f"{where}: {msg}")

    # target resolution ------------------------------------------------------------------
    def target_item(self, q, target, course=False):
        """-> (kind, item) where kind is answer|step|solution and item the dict holding the answer."""
        if target == "answer":
            return "answer", q
        if target == "solution":
            return "solution", q
        if target.startswith("step"):
            if course:
                return "step", q.get("step")
            k = int(target.split(":")[1])
            steps = q.get("steps") or []
            return "step", steps[k] if k < len(steps) else None
        return None, None

    # one claim -----------------------------------------------------------------------------
    def check_claim(self, where, q, c, course=False):
        t = c.get("type")
        self.by_type[t] = self.by_type.get(t, 0) + 1
        kind, item = self.target_item(q, c.get("target", "answer"), course)
        if t != "concept" and item is None:
            return self.F(where, f"claim target {c.get('target')} not found")
        if t == "concept":
            if not str(c.get("why", "")).strip():
                self.F(where, "concept claim without a why")
            return
        self.n_run += 1
        if t == "stdout":
            res = pyrun.run(c["code"], c.get("stdin", ""))
            mode = c.get("fmt", "code")
            if mode == "number":
                if res.exc:
                    return self.F(where, f"numeric claim raised {res.exc}")
                got = float(res.stdout.strip())
                want = item.get("answer")
                if want is None or abs(got - float(want)) > float(item.get("tol", 0) or 0) + 1e-9:
                    self.F(where, f"run gives {got}, stored numeric answer {want}")
                return
            try:
                got = pyrun.fmt(res, mode)
            except ValueError as e:
                return self.F(where, f"output not renderable: {e}")
            if item.get("type") == "text":
                if got not in (item.get("accept") or []):
                    self.F(where, f"run gives {a(got)}, not in accept {a(item.get('accept'))}")
                return
            stored = opt_value(item, item.get("correctId"))
            if stored != got:
                self.F(where, f"run gives {a(got)} but the stored right answer is {a(stored)}")
            if c.get("shown", mode == "code"):
                text = (q.get("question") or "") if kind == "answer" else (item.get("prompt") or "")
                if c["code"].strip("\n") not in text:
                    self.F(where, "the code that was run is not the code shown in the question")
        elif t == "tests":
            code = c.get("code")
            if code is None:
                m = FENCE_RE.findall(q.get("solution") or "")
                if len(m) != 1:
                    return self.F(where, f"tests claim needs exactly one python fence in the solution (found {len(m)})")
                code = m[0]
            res = run_tests(code, c["tests"])
            if res.exc:
                self.F(where, f"solution + tests raised {res.exc}: {a(res.stderr.strip().splitlines()[-1:] )}")
        elif t == "findbug":
            lines = c["code"].split("\n")
            ln = c["line"]
            bad = run_tests(c["code"], c["tests"], timeout=10)
            if not bad.exc:
                self.F(where, "the buggy version passes the tests (the bug is not observable)")
            fixed = lines[:]
            fixed[ln - 1] = c["fix"]
            good = run_tests("\n".join(fixed), c["tests"])
            if good.exc:
                self.F(where, f"the fixed version fails the tests: {good.exc} {a(good.stderr.strip().splitlines()[-1:])}")
            if kind == "answer":
                if opt_value(item, item.get("correctId")) != f"שורה {ln}":
                    self.F(where, "right option is not the bug line")
            else:
                if item.get("bugIndex") != ln - 1 or "\n".join(item.get("lines") or []) != c["code"]:
                    self.F(where, "step lines/bugIndex do not match the claim")
        elif t == "fill":
            lines, b = list(c["lines"]), c["blank"]
            def run_with(v):
                ls = lines[:]
                ls[b] = v
                return run_tests("\n".join(ls), c["tests"], timeout=10)
            r = run_with(c["right"])
            if r.exc:
                self.F(where, f"the right fill fails the tests: {r.exc} {a(r.stderr.strip().splitlines()[-1:])}")
            for w in c["wrong"]:
                if not run_with(w).exc:
                    self.F(where, f"wrong fill {a(w)} also passes the tests (two defensible answers)")
            if opt_value(item, item.get("correctId")) != c["right"] or item.get("lines") != lines:
                self.F(where, "step options/lines do not match the claim")
        elif t == "order":
            if item.get("lines") != c["lines"]:
                self.F(where, "step lines differ from the claim")
            r = run_tests("\n".join(c["lines"]), c["tests"])
            if r.exc:
                self.F(where, f"lines in stored order fail the tests: {r.exc} {a(r.stderr.strip().splitlines()[-1:])}")
        elif t == "growth":
            ns = c.get("ns") or [2 ** k for k in range(6, 13)]
            best, info = fit_growth(c["count"], ns)
            if best != c["cls"]:
                self.F(where, f"measured growth {best} != claimed {c['cls']} ({info[:200]})")
            if kind == "answer" and opt_value(item, item.get("correctId")) != GROWTH_LABEL[c["cls"]]:
                self.F(where, "right option is not the claimed class")
        else:
            self.F(where, f"unknown claim type {t}")

    def run_all(self, jobs):
        """jobs: [(where, q, claim, course)]"""
        self.n_claims += len(jobs)
        with ThreadPoolExecutor(max_workers=8) as ex:
            list(ex.map(lambda j: self.check_claim(*j), jobs))


def bank_jobs(ck, only):
    jobs, nq = [], 0
    for fp in sorted(RAW.glob("*.json")):
        if not CODE_RE.match(fp.name) or (only and fp.stem not in only):
            continue
        data = json.loads(fp.read_text(encoding="utf-8"))
        cf = CLAIMS / fp.name
        claims = json.loads(cf.read_text(encoding="utf-8")) if cf.exists() else {}
        qs = {f"{data['examCode']}-Q{q['num']}": q for q in data["questions"]}
        nq += len(qs)
        for qid, q in qs.items():
            if not claims.get(qid):
                ck.F(qid, "no claim")
            for c in claims.get(qid, []):
                jobs.append((qid, q, c, False))
        for qid in claims:
            if qid not in qs:
                ck.F(qid, "claim for a question that does not exist")
    return jobs, nq


def course_jobs(ck, only):
    r = subprocess.run(["node", str(ROOT / "tools" / "course_load.js")], capture_output=True, text=True,
                       encoding="utf-8", cwd=str(ROOT))
    data = json.loads(r.stdout)
    for e in data.get("errors", []):
        ck.F("course_load", e)
    jobs, nq = [], 0
    by_course = {}
    for lv in data["levels"]:
        by_course.setdefault(lv["courseId"], []).extend(lv["level"].get("questions") or [])
    for cid, qs in sorted(by_course.items()):
        if only and cid not in only:
            continue
        cf = NEEDHELP / cid / "claims.json"
        claims = json.loads(cf.read_text(encoding="utf-8")) if cf.exists() else {}
        ids = set()
        for q in qs:
            if q.get("bankId"):
                continue
            nq += 1
            ids.add(q["id"])
            where = f"{cid}/{q['id']}"
            if not claims.get(q["id"]):
                ck.F(where, "no claim")
            for c in claims.get(q["id"], []):
                jobs.append((where, q, c, True))
        for k in claims:
            if k not in ids:
                ck.F(f"{cid}/{k}", "claim for a question that does not exist")
    return jobs, nq


def main():
    args = sys.argv[1:]
    what = args[0] if args and args[0] in ("bank", "courses") else "all"
    only = set(args[1:] if what != "all" else args)
    ck = Checker()
    jobs, nb, nc = [], 0, 0
    if what in ("all", "bank"):
        j, nb = bank_jobs(ck, only)
        jobs += j
    if what in ("all", "courses"):
        j, nc = course_jobs(ck, only)
        jobs += j
    ck.run_all(jobs)
    print(f"bank questions: {nb}  course questions (non-bankId): {nc}")
    print(f"claims: {ck.n_claims}  executed: {ck.n_run}  by type: {dict(sorted(ck.by_type.items()))}")
    print(f"FAILURES ({len(ck.fail)}):")
    for f in sorted(ck.fail):
        print("  -", a(f))
    sys.exit(1 if ck.fail else 0)


if __name__ == "__main__":
    main()
