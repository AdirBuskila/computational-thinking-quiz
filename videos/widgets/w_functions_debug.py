# -*- coding: utf-8 -*-
"""Widgets for the functions_debug course (F01-F08), classes prefixed fd-. They import the shared w_py.

  console(pfx, lines)      a console box whose lines appear one by one: ids {pfx} (box), {pfx}-<k> line k (hidden)
  err_box(pfx, lines)      the same, red (a real traceback)
  stack(pfx, frames)       boxes for the calls in flight, ids {pfx}-f<k> (hidden); frames = [text]
  chat(pfx, msgs)          a short dialogue with an AI tool, ids {pfx}-<k>; msgs = [(who, html)] who in "me"/"ai"
  mark(pfx, prev, *new)    do-list that moves the teal bar of a code listing from line prev to the lines new
  execute(src)             really run `src` as a file; -> (stdout, None) or (stdout, Err) with .type .line .lines
  tb_lines(err, full)      the lines of the real traceback to put on screen
Everything printed on screen must come out of execute()/w_py.run/trace_table, never typed by hand."""
import os
import re
import subprocess
import sys
import tempfile
import textwrap

import w_py
from w_py import esc


def _h(hidden):
    return " h" if hidden else ""


def console(pfx, lines, size=30, hidden=False, bad=False, caption=None, minh=None):
    rows = "".join(f'<div id="{pfx}-{k}" class="h">{esc(l) or "&nbsp;"}</div>' for k, l in enumerate(lines))
    cap = f'<div class="fd-cap">{esc(caption)}</div>' if caption else ""
    st = f"font-size:{size}px" + (f";min-height:{minh}px" if minh else "")
    return (f'<div id="{pfx}-w" class="{"h" if hidden else ""}">{cap}'
            f'<div id="{pfx}" class="fd-con{" fd-bad" if bad else ""}" dir="ltr" style="{st}">{rows}</div></div>')


def err_box(pfx, lines, size=28, hidden=False):
    return console(pfx, lines, size=size, hidden=hidden, bad=True)


def stack(pfx, frames, size=28, hidden=True):
    rows = "".join(f'<div id="{pfx}-f{k}" class="fd-fr{_h(hidden)}" style="font-size:{size}px">{t}</div>'
                   for k, t in enumerate(frames))
    return f'<div id="{pfx}" class="fd-stack" dir="ltr">{rows}</div>'


def chat(pfx, msgs):
    rows = "".join(f'<div id="{pfx}-{k}" class="fd-msg fd-{"me" if who == "me" else "ai"} h">'
                   f'<span class="fd-who">{"אני" if who == "me" else "כלי ה-AI"}</span>{t}</div>'
                   for k, (who, t) in enumerate(msgs))
    return f'<div class="fd-chat" id="{pfx}">{rows}</div>'


def mark(pfx, prev, *new):
    d = [("hide", f"{pfx}-m{prev}")] if prev is not None else []
    return d + [("show", f"{pfx}-m{k}") for k in new]


class Err:
    def __init__(self, type_, line, lines, msg):
        self.type, self.line, self.lines, self.msg = type_, line, lines, msg


def execute(src, stdin=""):
    """really run src as main.py (so the traceback has source lines). -> (stdout, None | Err)"""
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "main.py")
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(src.strip("\n") + "\n")
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", p], input=stdin, capture_output=True, text=True,
                           encoding="utf-8", timeout=20,
                           env={**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8", "PYTHONHASHSEED": "0"})
        out = r.stdout.replace("\r\n", "\n").rstrip("\n")
        if r.returncode == 0:
            return out, None
        raw = [l.rstrip().replace(p, "main.py") for l in r.stderr.replace("\r\n", "\n").split("\n") if l.strip()]
        raw = [l for l in raw if not re.fullmatch(r"\s*[\^~]+\s*", l)]
        last = raw[-1]
        frames = [i for i, l in enumerate(raw) if l.lstrip().startswith('File "main.py"')]
        line = int(re.search(r"line (\d+)", raw[frames[-1]]).group(1)) if frames else 0
        return out, Err(last.split(":")[0].strip(), line, raw, last)


def tb_lines(err, full=False, width=62):
    """the traceback as shown on screen: header, the innermost frame with its source line, and the message"""
    raw = err.lines
    if full:
        return raw
    fr = [i for i, l in enumerate(raw) if l.lstrip().startswith('File "main.py"')]
    i = fr[-1]
    src_line = raw[i + 1] if i + 1 < len(raw) - 1 else None
    out = []
    for x in [raw[0], raw[i], src_line, raw[-1]]:
        if x:
            out += textwrap.wrap(x, width, subsequent_indent="    ", drop_whitespace=False) if len(x) > width else [x]
    return out


def run_ok(src, expected, stdin=""):
    """run, assert the output, return its lines"""
    out, err = execute(src, stdin)
    assert err is None, err.msg
    assert out == expected.rstrip("\n"), f"printed {out!r}, expected {expected!r}"
    return out.split("\n") if out else []


def run_err(src, etype, stdin=""):
    """run, assert that it raises etype; -> (stdout lines, traceback lines to show)"""
    out, err = execute(src, stdin)
    assert err is not None and err.type == etype, f"expected {etype}, got {err.type if err else 'no error'}"
    return (out.split("\n") if out else []), tb_lines(err), err


def reveal(pfx, lines):
    """do-list that shows a console / error box ({pfx}-w) and all its lines"""
    return [("show", f"{pfx}-w")] + [("show", f"{pfx}-{k}") for k in range(len(lines))]
