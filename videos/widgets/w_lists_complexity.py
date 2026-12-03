# -*- coding: utf-8 -*-
"""Widgets and helpers for the lists_complexity course (T01-T08), classes prefixed lc-. They import the shared w_py.

  cells(pfx, values, size=34, neg=False, kinds=(), idx=True)
        a row of list cells with indexes under them (neg=True: also the negative indexes). Ids: {pfx} (row),
        {pfx}-c<k> the cell, {pfx}-h<k> teal highlight, {pfx}-s<k> yellow highlight, {pfx}-d<k> dim (thrown away),
        {pfx}-<kind><k> a hidden marker label under cell k for every kind in `kinds` (lo / mid / hi / i / j ...).
  snap_rows(pfx, items, size=30)
        stacked list snapshots: items = [(code label, values)]; row k is {pfx}-s<k> (hidden), it reveals one by one
  memcard(pfx, title, versions, names, shown=(), size=30)
        one object in memory: names = every name that may point at it (chips {pfx}-n-<name>, hidden unless in `shown`),
        versions = [list of cell texts]; version j is {pfx}-v<j> (only 0 visible): swap contents with show/hide
  at_line(src, line, names, call=None)
        really execute `src` under sys.settrace and return, for every time 1-based line `line` is about to run, the dict
        {name: repr or None} of those names (module level, or inside the functions of `src` when `call` is given)
  rows(states, names)   table rows from such states
Everything printed or drawn comes from real execution (w_py.run / at_line), never typed by hand."""
import contextlib
import io
import sys

import w_py
from w_py import esc


def _h(hidden):
    return " h" if hidden else ""


def cells(pfx, values, size=34, neg=False, kinds=(), idx=True, hidden=False, texts=None):
    n = len(values)
    cols = []
    for k, v in enumerate(values):
        t = texts[k] if texts else repr(v)
        s = (f'<div class="lc-col"><div class="lc-cell" id="{pfx}-c{k}">{esc(t)}'
             f'<i id="{pfx}-h{k}" class="lc-hl h"></i><i id="{pfx}-s{k}" class="lc-sw h"></i>'
             f'<i id="{pfx}-d{k}" class="lc-dim h"></i></div>')
        if idx:
            s += f'<div class="lc-ix">{k}</div>'
            if neg:
                s += f'<div class="lc-ix lc-neg">{k - n}</div>'
        for kd in kinds:
            s += f'<div class="lc-mk lc-m-{kd} h" id="{pfx}-{kd}{k}">{kd}</div>'
        cols.append(s + "</div>")
    return f'<div class="lc-row{_h(hidden)}" id="{pfx}" dir="ltr" style="font-size:{size}px">{"".join(cols)}</div>'


def snap_rows(pfx, items, size=30, label_w=None, hidden=True):
    rows = []
    for k, (label, values) in enumerate(items):
        w = f"min-width:{label_w}px;" if label_w else ""
        rows.append(f'<div id="{pfx}-s{k}" class="lc-snap{_h(hidden)}"><span class="lc-lab" style="{w}font-size:{size * 0.85:.0f}px">'
                    f'{esc(label)}</span>{cells(f"{pfx}-r{k}", values, size=size, idx=False)}</div>')
    return f'<div class="lc-snaps" id="{pfx}" dir="ltr">{"".join(rows)}</div>'


def memcard(pfx, title, versions, names, shown=(), size=30):
    chips = "".join(f'<span id="{pfx}-n-{nm}" class="lc-chip{_h(nm not in shown)}">{esc(nm)}</span>' for nm in names)
    vs = "".join(f'<div id="{pfx}-v{j}" class="lc-row{_h(j > 0)}">'
                 + "".join(f'<div class="lc-cell">{esc(t)}</div>' for t in v) + "</div>" for j, v in enumerate(versions))
    return (f'<div class="lc-mem" id="{pfx}" style="font-size:{size}px"><div class="lc-names">{chips}</div>'
            f'<div class="lc-obj"><span class="lc-ot">{esc(title)}</span><div class="lc-vs">{vs}</div></div></div>')


def at_line(src, line, names, call=None):
    """states (name -> repr / None) at every moment line `line` (1-based, in src) is about to execute"""
    code = compile(src.strip("\n") + "\n", "<lc>", "exec")
    g = {"__name__": "__lc__"}
    out = []

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "<lc>":
            return None
        if event == "line" and frame.f_lineno == line:
            env = dict(frame.f_globals)
            env.update(frame.f_locals)
            out.append({n: (repr(env[n]) if n in env else None) for n in names})
        return tracer

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        if call is None:
            sys.settrace(tracer)
            try:
                exec(code, g)
            finally:
                sys.settrace(None)
        else:
            exec(code, g)
            sys.settrace(tracer)
            try:
                eval(call, g)
            finally:
                sys.settrace(None)
    return out


def rows(states, names):
    return [[("–" if s[n] is None else s[n]) for n in names] for s in states]


def hl(pfx, ks, kind="h"):
    """do-list: show highlight `kind` (h teal, s yellow, d dim) on cells ks of the row `pfx`"""
    from vid import show
    return show(*[f"{pfx}-{kind}{k}" for k in ks])


def unhl(pfx, ks, kind="h"):
    from vid import hide
    return hide(*[f"{pfx}-{kind}{k}" for k in ks])


def mk(pfx, kind, k):
    """id of the marker `kind` under cell k"""
    return f"{pfx}-{kind}{k}"


def hbox(items, gap=16):
    """a horizontal group of stage pieces"""
    return f'<div style="display:flex;gap:{gap}px;align-items:flex-start;justify-content:center">{"".join(items)}</div>'
