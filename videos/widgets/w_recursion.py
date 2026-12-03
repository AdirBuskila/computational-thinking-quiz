# -*- coding: utf-8 -*-
"""Widgets for the recursion course (R01-R08), every class prefixed rc-. They import the shared w_py.

Everything drawn here comes out of really running the recursive function (trace), never out of hand-drawn boxes:

  trace(src, call, name=None, max_calls=400, keep=None)
        run `src` (it defines the recursive function), then evaluate the expression `call` in the same namespace while
        recording every call and every return of the function `name` (default: the function called by `call`), and
        every printed line. -> Trace with .calls (id, parent, depth, label, args, ret), .events (in the real order:
        ("call", k) / ("ret", k) / ("out", line_index)), .out (printed lines), .value (repr of the result),
        .truncated (True when max_calls cut an endless recursion).
  stack(pfx, tr, size)        the call stack: one frame per call, ids {pfx}-f<k> (hidden), the value the call returned
                              {pfx}-v<k> (hidden). Deeper calls are indented.
  tree(pfx, tr, size)         the call tree as HTML boxes + SVG edges: node {pfx}-n<k>, edge to the parent {pfx}-e<k>, the
                              returned value {pfx}-v<k> inside the node, a ring {pfx}-a<k> around the running call.
  console(pfx, lines, size)   a console box, line j is {pfx}-<j> (hidden); {pfx} the box.
  rows(pfx, lines, size)      plain code-font lines that appear one by one: ids {pfx}-<j>.
  stack_steps / tree_steps    do-lists, one per event, that animate the above in the real order of the run.
  boxrow(a, b)                two widgets side by side (for layout="full").
"""
import contextlib
import io
import sys

import w_py
from w_py import esc


def _h(hidden):
    return " h" if hidden else ""


class Trace:
    def __init__(self):
        self.calls = []          # dicts: id, parent, depth, label, args, ret
        self.events = []         # ("call", k) / ("ret", k) / ("out", j)
        self.out = []
        self.value = None
        self.truncated = False
        self.name = None

    @property
    def n(self):
        return len(self.calls)

    def labels(self):
        return [c["label"] for c in self.calls]

    def children(self, k):
        return [c["id"] for c in self.calls if c["parent"] == k]

    def depth(self):
        return max(c["depth"] for c in self.calls) + 1


class _Stop(Exception):
    pass


def trace(src, call, name=None, max_calls=400, shown=None):
    """see the module docstring. `shown` = names of the arguments to show in a label (default: all)."""
    src = src.strip("\n") + "\n"
    code = compile(src, "<rec>", "exec")
    g = {"__name__": "__rec__"}
    exec(code, g)                                                    # defines the functions (no call output here)
    if name is None:
        name = call.split("(")[0].strip()
    tr = Trace()
    tr.name = name
    stack_ids = []
    buf = {"s": ""}

    class Rec(io.TextIOBase):
        def write(self, s):
            buf["s"] += s
            while "\n" in buf["s"]:
                line, buf["s"] = buf["s"].split("\n", 1)
                tr.out.append(line)
                tr.events.append(("out", len(tr.out) - 1))
            return len(s)

    def prof(frame, event, arg):
        if frame.f_code.co_filename != "<rec>" or frame.f_code.co_name != name:
            return
        if event == "call":
            if len(tr.calls) >= max_calls:
                tr.truncated = True
                raise _Stop()
            co = frame.f_code
            names = list(co.co_varnames[:co.co_argcount])
            vals = [(n, frame.f_locals[n]) for n in names]
            if shown is not None:
                vals = [(n, v) for n, v in vals if n in shown]
            args = [repr(v) for _, v in vals]
            k = len(tr.calls)
            tr.calls.append({"id": k, "parent": stack_ids[-1] if stack_ids else None, "depth": len(stack_ids),
                             "label": f"{name}({', '.join(args)})", "args": args, "ret": None})
            stack_ids.append(k)
            tr.events.append(("call", k))
        elif event == "return":
            k = stack_ids.pop()
            tr.calls[k]["ret"] = repr(arg)
            tr.events.append(("ret", k))

    old = sys.stdout
    sys.stdout = Rec()
    sys.setprofile(prof)
    try:
        tr.value = repr(eval(call, g))
    except _Stop:
        tr.value = None
    finally:
        sys.setprofile(None)
        sys.stdout = old
    return tr


# ---------------------------------------------------------------- call stack
def stack(pfx, tr, size=26, indent=34, width=None, keep=None):
    """one frame per call (hidden): label, and the returned value (hidden). `keep` = limit to the first N calls"""
    calls = tr.calls if keep is None else tr.calls[:keep]
    rows = []
    for c in calls:
        ret = f'<span id="{pfx}-v{c["id"]}" class="rc-ret h"> → {esc(c["ret"])}</span>' if c["ret"] is not None else ""
        rows.append(f'<div id="{pfx}-f{c["id"]}" class="rc-fr h" style="font-size:{size}px;margin-left:{c["depth"] * indent}px">'
                    f'<span class="rc-lb">{esc(c["label"])}</span>{ret}</div>')
    w = f"width:{width}px;" if width else ""
    return f'<div id="{pfx}" class="rc-stack" dir="ltr" style="{w}">{"".join(rows)}</div>'


def stack_steps(pfx, tr, pop=True, keep=None):
    """do-lists, one per call/return event (prints are skipped; use console_steps). On a return the value appears; the
    callee's frame leaves when its caller returns (pop=True) so the stack shrinks while the values flow up."""
    steps = []
    for ev in tr.events:
        if ev[0] == "call":
            if keep is None or ev[1] < keep:
                steps.append(w_py_show(f"{pfx}-f{ev[1]}"))
        elif ev[0] == "ret":
            k = ev[1]
            d = w_py_show(f"{pfx}-v{k}") if tr.calls[k]["ret"] is not None else []
            if pop:
                d = d + [("hide", f"{pfx}-f{c}") for c in tr.children(k) if keep is None or c < keep]
            steps.append(d)
    return steps


def run_steps(spfx, cpfx, tr):
    """one do-list per event of a run with prints: a call shows its frame, a print shows the next console line,
    a return removes its own frame (the stack shrinks)"""
    steps = []
    for ev in tr.events:
        if ev[0] == "call":
            steps.append(w_py_show(f"{spfx}-f{ev[1]}"))
        elif ev[0] == "out":
            steps.append(w_py_show(f"{cpfx}-{ev[1]}"))
        else:
            steps.append([("hide", f"{spfx}-f{ev[1]}")])
    return steps


def w_py_show(*ids):
    return [("show", i) for i in ids]


# ---------------------------------------------------------------- call tree
def tree(pfx, tr, size=24, hgap=14, vgap=44, ret=True, minw=0):
    """the call tree. Returns (html, width_px, height_px). Leaves are placed left to right in call order, every parent is
    centred over its children, depth goes down. Every box is one call."""
    cw = 0.62 * size
    node_w = max(int(max(len(c["label"]) for c in tr.calls) * cw + 26), minw)
    node_h = int(size * 2.5) if ret else int(size * 1.6)
    x = {}
    nxt = [0]

    def place(k):
        ch = tr.children(k)
        if not ch:
            x[k] = nxt[0]
            nxt[0] += node_w + hgap
        else:
            for c in ch:
                place(c)
            x[k] = (x[ch[0]] + x[ch[-1]]) / 2
    place(0)
    W = int(max(x.values()) + node_w)
    D = tr.depth()
    H = D * node_h + (D - 1) * vgap + 6
    edges, nodes = [], []
    for c in tr.calls:
        k = c["id"]
        left, top = x[k], c["depth"] * (node_h + vgap)
        if c["parent"] is not None:
            p = c["parent"]
            px, py = x[p] + node_w / 2, tr.calls[p]["depth"] * (node_h + vgap) + node_h
            edges.append(f'<line id="{pfx}-e{k}" class="rc-edge h" x1="{px:.1f}" y1="{py}" x2="{left + node_w / 2:.1f}" y2="{top}"/>')
        val = (f'<span id="{pfx}-v{k}" class="rc-nv h">→ {esc(c["ret"])}</span>' if c["ret"] is not None else
               f'<span class="rc-nv h">&nbsp;</span>') if ret else ""
        nodes.append(f'<div id="{pfx}-n{k}" class="rc-nd h" style="left:{left:.1f}px;top:{top}px;width:{node_w}px;height:{node_h}px;'
                     f'font-size:{size}px"><i id="{pfx}-a{k}" class="rc-act h"></i><span class="rc-nl">{esc(c["label"])}</span>{val}</div>')
    html = (f'<div id="{pfx}" class="rc-tree" dir="ltr" style="width:{W}px;height:{H}px">'
            f'<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">{"".join(edges)}</svg>{"".join(nodes)}</div>')
    return html, W, H


def tree_steps(pfx, tr, ring=True):
    """one do-list per call/return event: a call shows its box and edge, a return shows the value inside the box"""
    steps, cur = [], None
    for ev in tr.events:
        if ev[0] == "call":
            k = ev[1]
            d = [("show", f"{pfx}-n{k}")]
            if tr.calls[k]["parent"] is not None:
                d.append(("show", f"{pfx}-e{k}"))
            if ring:
                if cur is not None:
                    d.append(("hide", f"{pfx}-a{cur}"))
                d.append(("show", f"{pfx}-a{k}"))
            cur = k
            steps.append(d)
        elif ev[0] == "ret":
            k = ev[1]
            d = [("show", f"{pfx}-v{k}")] if tr.calls[k]["ret"] is not None else []
            if ring:
                d.append(("hide", f"{pfx}-a{k}"))
                p = tr.calls[k]["parent"]
                if p is not None:
                    d.append(("show", f"{pfx}-a{p}"))
                cur = p
            steps.append(d)
    return steps


def merge(steps, a, b):
    """one phrase's do-list from events a..b-1 (a hide of an id later shown again keeps the last action only)"""
    d = []
    for s in steps[a:b]:
        d += s
    return d


# ---------------------------------------------------------------- console and plain rows
def console(pfx, lines, size=28, minh=None, hidden=False, caption=None):
    rows = "".join(f'<div id="{pfx}-{k}" class="h">{esc(l) or "&nbsp;"}</div>' for k, l in enumerate(lines))
    cap = f'<div class="rc-cap">{esc(caption)}</div>' if caption else ""
    mh = f";min-height:{minh}px" if minh else ""
    return (f'<div id="{pfx}-w" class="rc-conw{_h(hidden)}">{cap}<div id="{pfx}" class="rc-con" dir="ltr" '
            f'style="font-size:{size}px{mh}">{rows}</div></div>')


def rows(pfx, lines, size=26, hidden=True, width=None, hl=()):
    """code-font lines; `lines` items are plain text; ids {pfx}-<j>"""
    w = f"width:{width}px;" if width else ""
    body = "".join(f'<div id="{pfx}-{k}" class="rc-row{_h(hidden)}{" rc-hl" if k in hl else ""}">{esc(t)}</div>'
                   for k, t in enumerate(lines))
    return f'<div class="rc-rows" dir="ltr" style="font-size:{size}px;{w}">{body}</div>'


def boxrow(*parts, gap=44):
    return f'<div class="rc-boxrow" style="gap:{gap}px">{"".join(parts)}</div>'


def mark(pfx, prev, *new):
    """do-list moving the teal bar of a w_py.code listing from line `prev` to the lines `new`"""
    d = [("hide", f"{pfx}-m{prev}")] if prev is not None else []
    return d + [("show", f"{pfx}-m{k}") for k in new]


def error_line(src):
    """really run `src` (python -I) and return the last line of the traceback, e.g. 'RecursionError: maximum recursion depth
    exceeded'; None when it ran without an error"""
    p = w_py._py(src)
    if p.returncode == 0:
        return None
    lines = [l for l in p.stderr.replace("\r\n", "\n").split("\n") if l.strip()]
    return lines[-1].strip()
