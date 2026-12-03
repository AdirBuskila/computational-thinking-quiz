# -*- coding: utf-8 -*-
"""Shared Python-code widgets for EVERY course of this app (algo_repr, python_primm, loops, functions_debug,
lists_complexity, recursion). CSS: w_py.css, every class prefixed py-. Course widgets (w_<course>.py) import this
module; do not copy it. The code on screen is REAL Python 3, and every output / value / trace row is produced by
executing it (run, check, trace_table), never typed by hand.

Stage pieces (ids are what the scripts show/hide):
  code(pfx, src, size=30, tags={k: "בסיס"}, title=None)
                            Python listing in Consolas, LTR, syntax colouring. {pfx}-l<k> line k (0-based), {pfx}-m<k> teal bar
                            behind line k (the line running now), {pfx}-x<k> red bar (a wrong / trap line), {pfx}-t<k> a hidden
                            Hebrew tag at the end of line k. Never put Hebrew inside the code: Consolas has none (use tags).
  m(s)                      inline code (Consolas, LTR) for subtitles, cards and panels. A subtitle with code needs say=.
  out(pfx, text)            a console box with the program's output ({pfx})
  table(pfx, head, rows)    a trace table / result table: head = column names, rows = list of lists of cell texts.
                            Ids: {pfx}-r<k> row k (hidden), {pfx}-a<k> highlight of row k, {pfx}-c<k>-<j> cell j of row k when
                            hidden_cells=True (reveal a result cell after the row).
  stem(html)                the exam-style question header for the side panel: an "שאלה בסגנון מבחן" tag. This app has NO real
                            exam bank, so a question on screen is never called a real exam question.

Correctness (all run python -I in a subprocess, UTF-8):
  run(src, stdin="")        -> stdout (str); an uncaught exception -> "EXC:<ClassName>"
  check(src, expected, stdin="")    run and assert the output (rstrip'ed, \\n normalised)
  expr(src_expr)            evaluate one expression in a fresh interpreter, return repr of the value
  trace_table(src, names, stdin="")  -> [(line_no_executed_1_based, {name: value_after_that_line})] by really executing the
                            code with sys.settrace. Use it to build a table(...) and to assert the values the video says.
  show_value(v)             how a trace cell prints a value (repr, strings with quotes)
  no_latin(scenes)          the voice misreads Latin letters: every spoken phrase must be Hebrew, digits, punctuation.
"""
import html as _html
import io
import re
import subprocess
import sys
import contextlib

LATIN = re.compile(r"[A-Za-z]")


def esc(s):
    return _html.escape(str(s), quote=True)


def _h(hidden):
    return " h" if hidden else ""


# ---------------------------------------------------------------- running Python
def _py(code, stdin=""):
    env = {"PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8", "PYTHONHASHSEED": "0"}
    import os
    p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", code], input=stdin, capture_output=True, text=True,
                       encoding="utf-8", timeout=20, env={**os.environ, **env})
    return p


def run(src, stdin=""):
    """stdout of the program (trailing newline stripped); an uncaught exception -> 'EXC:<Class>'"""
    p = _py(src, stdin)
    if p.returncode != 0:
        last = [l for l in p.stderr.strip().splitlines() if l.strip()]
        return "EXC:" + (last[-1].split(":")[0].strip() if last else "Error")
    return p.stdout.replace("\r\n", "\n").rstrip("\n")


def check(src, expected, stdin=""):
    got = run(src, stdin)
    assert got == expected.rstrip("\n"), f"python printed {got!r}, expected {expected!r}"
    return got


def expr(e):
    return run(f"print(repr({e}))")


def show_value(v):
    return repr(v)


def trace_table(src, names, stdin=""):
    """really execute `src` (module level) and record, after every executed line, the value of each name in `names`.
    Returns [(line_no (1-based), {name: show_value or None if unbound yet})]. Loops give repeated lines."""
    src = src.strip("\n") + "\n"
    code = compile(src, "<video>", "exec")
    events = []
    g = {"__name__": "__video__"}

    def snap():
        return {n: (show_value(g[n]) if n in g else None) for n in names}

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "<video>":
            return None
        if frame.f_code is code:
            if event == "line":
                events.append([frame.f_lineno, snap()])
            elif event == "return":
                events.append([None, snap()])
        return tracer

    old_in = sys.stdin
    sys.stdin = io.StringIO(stdin)
    buf = io.StringIO()
    sys.settrace(tracer)
    try:
        with contextlib.redirect_stdout(buf):
            exec(code, g)
    finally:
        sys.settrace(None)
        sys.stdin = old_in
    rows = []
    for k in range(len(events) - 1):
        rows.append((events[k][0], events[k + 1][1]))
    return rows


# ---------------------------------------------------------------- code panel
KW = (r"\b(def|return|if|elif|else|for|while|in|not|and|or|is|break|continue|pass|import|from|as|assert|global|lambda|"
      r"True|False|None|try|except|raise|with|del)\b")
BUILTIN = (r"\b(print|input|range|len|int|str|float|bool|list|type|sum|max|min|abs|round|sorted|bin|enumerate|zip|"
           r"isinstance|reversed)\b")


def _hl_plain(s):
    def tok(mm):
        t = mm.group(0)
        if t[0].isdigit():
            return f'<span class="py-num">{t}</span>'
        if re.fullmatch(KW, t):
            return f'<span class="py-kw">{t}</span>'
        if re.fullmatch(BUILTIN, t):
            return f'<span class="py-bi">{t}</span>'
        return esc(t)
    return re.sub(r"\d+(?:\.\d+)?|\w+|[^\w]+", tok, s)


def _hl(line):
    out, pos = [], 0
    for mm in re.finditer(r'(f?"(?:[^"\\]|\\.)*"|f?\'(?:[^\'\\]|\\.)*\'|#.*$)', line):
        out.append(_hl_plain(line[pos:mm.start()]))
        t = mm.group(0)
        out.append(f'<span class="{"py-cm" if t.startswith("#") else "py-str"}">{esc(t)}</span>')
        pos = mm.end()
    out.append(_hl_plain(line[pos:]))
    return "".join(out)


def code(pfx, src, hidden=False, size=30, title=None, width=None, tags=None, lines_hidden=()):
    """src: the Python text (exactly what the script verified). tags: {line: hebrew} shown at the line end (hidden)."""
    tags = tags or {}
    assert size >= 20, "code font must stay >= 20px: split the scene instead of shrinking"
    rows = []
    for k, line in enumerate(src.strip("\n").split("\n")):
        assert not re.search(r"[֐-׿]", line), f"Hebrew inside code line {k}: use tags= instead"
        tag = f'<span id="{pfx}-t{k}" class="py-tag h">{esc(tags[k])}</span>' if k in tags else ""
        rows.append(f'<div id="{pfx}-l{k}" class="py-ln{_h(k in lines_hidden)}"><i id="{pfx}-m{k}" class="py-mark h"></i>'
                    f'<i id="{pfx}-x{k}" class="py-bad h"></i><span class="py-tx">{_hl(line) or "&nbsp;"}</span>{tag}</div>')
    head = f'<div class="py-title">{esc(title)}</div>' if title else ""
    w = f"width:{width}px;" if width else ""
    return (f'<div class="py-code{_h(hidden)}" id="{pfx}" dir="ltr" style="font-size:{size}px;{w}">'
            f'{head}{"".join(rows)}</div>')


def m(s):
    """inline code for subtitles / cards / panels"""
    return f"<code>{esc(s)}</code>"


def out(pfx, text, hidden=True, size=30):
    return f'<div id="{pfx}" class="py-out{_h(hidden)}" dir="ltr" style="font-size:{size}px">{esc(text)}</div>'


def table(pfx, head, rows, size=28, hidden=True, hidden_cells=False, widths=None):
    """trace / result table, LTR, Consolas. Row k = list of cell texts (plain text, escaped here)."""
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    trs = []
    for k, r in enumerate(rows):
        tds = []
        for j, v in enumerate(r):
            cls = ' class="h"' if hidden_cells and j == len(r) - 1 else ""
            tds.append(f'<td><span id="{pfx}-c{k}-{j}"{cls}>{esc(v)}</span></td>')
        trs.append(f'<tr id="{pfx}-r{k}" class="{"h" if hidden else ""}"><td class="py-hl"><i id="{pfx}-a{k}" class="py-act h"></i></td>'
                   + "".join(tds) + "</tr>")
    return (f'<table class="py-tbl" id="{pfx}" dir="ltr" style="font-size:{size}px"><thead><tr><th></th>{th}</tr></thead>'
            f'<tbody>{"".join(trs)}</tbody></table>')


def stem(html_, label="שאלה בסגנון מבחן"):
    return f'<div class="qstem"><span class="qid">{esc(label)}</span>{html_}</div>'


# ---------------------------------------------------------------- spoken-text gate
def no_latin(scenes):
    bad = [(S.key, p.say) for S in scenes for p in S.phrases if LATIN.search(p.say)]
    assert not bad, "Latin letters in spoken text (give say= in Hebrew):\n  " + "\n  ".join(f"[{k}] {s}" for k, s in bad)
