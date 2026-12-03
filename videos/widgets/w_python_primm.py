# -*- coding: utf-8 -*-
"""Helpers for the python_primm course scripts (P01-P08). Python only, no CSS: everything is drawn with w_py + stage.
Every function here is about keeping the scripts honest and short: step through a trace table, run code and take its
real output / real error message, build wrong-answer options by really running a variant of the program."""
import textwrap
from vid import show, hide
import w_py


def trace_rows(TR, names):
    """rows for w_py.table from w_py.trace_table: an unbound name shows as a dash"""
    return [[("–" if r[n] is None else r[n]) for n in names] for _, r in TR]


def step(cp, tp, TR, k, extra=(), prev=None):
    """reveal the k-th executed line: teal bar on its code line (code prefix cp), its trace row + arrow (table prefix tp).
    The bars/arrows of the rows in `prev` (default: the row before) are removed; pass prev=(0, 1) after a phrase that
    showed two rows at once."""
    d = []
    for j in ((k - 1,) if prev is None and k > 0 else (prev or ())):
        d += hide(f"{cp}-m{TR[j][0] - 1}", f"{tp}-a{j}")
    d += show(f"{cp}-m{TR[k][0] - 1}", f"{tp}-r{k}", f"{tp}-a{k}")
    return d + list(extra)


def unstep(cp, tp, TR, k, extra=()):
    """remove the bar and arrow of the k-th line (after the last step)"""
    return hide(f"{cp}-m{TR[k][0] - 1}", f"{tp}-a{k}") + list(extra)


def err(src, stdin=""):
    """really run `src`; return 'ValueError: invalid literal ...' (the real class and message) or None if it ran clean"""
    body = textwrap.indent(src.strip("\n"), "    ")
    wrapped = ("try:\n" + body + "\nexcept Exception as e:\n    print('@@' + type(e).__name__ + ': ' + str(e))")
    out = w_py.run(wrapped, stdin)
    last = [l for l in out.split("\n") if l.startswith("@@")]
    return last[-1][2:] if last else None


def lines(src, stdin=""):
    """stdout lines of a program that must run clean"""
    r = w_py.run(src, stdin)
    assert not r.startswith("EXC:"), r
    return r.split("\n")


def distinct(correct, *wrongs):
    """the wrong options really differ from the right one and from each other"""
    allv = [correct, *wrongs]
    assert len(set(allv)) == len(allv), allv
    return allv
