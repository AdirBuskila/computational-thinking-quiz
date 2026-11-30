"""Run a Python snippet in a fresh interpreter and format its result the way the bank shows answers.

Shared by the generators (tools/gen/pyq.py) and the checker (tools/verify/check.py), so a stored answer and the
re-run that checks it always go through the same formatter.

fmt "code" (default): one line -> "`line`"; several lines -> "`l1`\\n`l2`" (rich-text line breaks);
                      no output -> "(אין פלט)"; an uncaught exception -> "שגיאה: `TypeError`".
fmt "raw":            the stripped stdout as is.
"""
import os
import subprocess
import sys

PY = os.environ.get("CT_PYTHON") or r"C:/Users/Adir/AppData/Local/Programs/Python/Python313/python.exe"
if not os.path.exists(PY):
    PY = sys.executable

NO_OUTPUT = "(אין פלט)"


class RunResult:
    def __init__(self, stdout, exc, stderr):
        self.stdout, self.exc, self.stderr = stdout, exc, stderr

    def __repr__(self):
        return f"RunResult(stdout={self.stdout!r}, exc={self.exc!r})"


def run(code, stdin="", timeout=20):
    """Run code with `python -I -X utf8`; return RunResult(stdout, exception class name or None, stderr)."""
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8", PYTHONHASHSEED="0")
    try:
        r = subprocess.run([PY, "-I", "-X", "utf8", "-c", code], input=stdin, capture_output=True,
                           text=True, encoding="utf-8", timeout=timeout, env=env)
    except subprocess.TimeoutExpired:
        return RunResult("", "Timeout", "timeout")
    exc = None
    if r.returncode != 0:
        last = [l for l in r.stderr.strip().splitlines() if l.strip()]
        name = last[-1].split(":")[0].strip() if last else "Error"
        exc = name.split(".")[-1]
    return RunResult(r.stdout.replace("\r\n", "\n"), exc, r.stderr)


def lines_of(stdout):
    out = stdout.rstrip("\n")
    return [l.rstrip() for l in out.split("\n")] if out else []


def fmt(res, mode="code"):
    """Format a RunResult as the answer text. Raises ValueError for outputs that would render ambiguously."""
    if mode == "raw":
        if res.exc:
            raise ValueError(f"raw format but the code raised {res.exc}")
        return res.stdout.strip()
    if res.exc:
        if res.stdout.strip():
            raise ValueError(f"code printed {res.stdout!r} and then raised {res.exc}: keep error questions output-free")
        return f"שגיאה: `{res.exc}`"
    ls = lines_of(res.stdout)
    if not ls:
        return NO_OUTPUT
    for l in ls:
        if not l.strip():
            raise ValueError(f"output has an empty line: {res.stdout!r}")
        if "`" in l:
            raise ValueError(f"output line contains a backtick: {l!r}")
        if l != l.strip() or "  " in l:
            raise ValueError(f"output line has leading or doubled spaces (renders ambiguously): {l!r}")
    return "\n".join(f"`{l}`" for l in ls)


def fmt_code_value(text):
    """Format a literal value the way fmt() formats a one-line output (for distractors)."""
    if "\n" in text:
        return "\n".join(f"`{l}`" for l in text.split("\n"))
    return f"`{text}`"
