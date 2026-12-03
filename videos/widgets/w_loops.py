# -*- coding: utf-8 -*-
"""Helpers for the loops course (L01-L08): trace-table rows taken from REAL execution (w_py.trace_table), never typed.
No CSS of its own (the course reuses w_py.css); no class names here."""
import ast
import w_py


def snaps(src, names, line):
    """the state (dict name -> repr or None) after EVERY execution of 1-based source line `line`"""
    return [st for ln, st in w_py.trace_table(src, names) if ln == line]


def cell(d, n):
    return "–" if d[n] is None else d[n]


def rows(states, names, extra=None):
    """table rows from states; extra = {column title: [values per row]} appended at the right"""
    out = [[cell(s, n) for n in names] for s in states]
    for col in (extra or {}).values():
        for r, v in zip(out, col):
            r.append(v)
    return out


def cond_col(states, expr):
    """the truth value of `expr` on each state (values are repr strings of ints/strs), as 'True'/'False' text"""
    res = []
    for s in states:
        env = {k: ast.literal_eval(v) for k, v in s.items() if v is not None}
        res.append(str(bool(eval(expr, {}, env))))
    return res


def mk(prefix, ks):
    """ids {prefix}-r<k> for rows ks"""
    return [f"{prefix}-r{k}" for k in ks]


def step(pfx, k, extra=()):
    """reveal row k of table `pfx` with its arrow, un-pointing the previous row"""
    from vid import show, hide
    return (hide(f"{pfx}-a{k - 1}") if k else []) + show(f"{pfx}-r{k}", f"{pfx}-a{k}", *extra)


def before_after(src, names, line, init):
    """per iteration of the loop whose LAST body line is `line`: (state before, state after). init = state before the loop."""
    after = snaps(src, names, line)
    return [((init if k == 0 else after[k - 1]), a) for k, a in enumerate(after)]


class _Stop(Exception):
    pass


def capped_snaps(src, names, line, rounds):
    """for a loop that would never stop: run the module code under settrace and return the state after each of the first
    `rounds` executions of 1-based line `line`, then abort the program (the video shows only these rows)."""
    import sys, contextlib, io
    code = compile(src.strip("\n") + "\n", "<video>", "exec")
    g = {"__name__": "__video__"}
    out, pending = [], []

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "<video>":
            return None
        if frame.f_code is code and event == "line":
            if pending:                                   # the line executed before this event has finished
                out.append({n: (repr(g[n]) if n in g else None) for n in names})
                pending.clear()
                if len(out) >= rounds:
                    raise _Stop()
            if frame.f_lineno == line:
                pending.append(1)
        return tracer

    sys.settrace(tracer)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(code, g)
    except _Stop:
        pass
    finally:
        sys.settrace(None)
    assert len(out) == rounds, "the program ended: it was supposed to be endless"
    return out


def round_starts(src, names, for_line):
    """for a `for` loop whose header is 1-based line `for_line`: the state at the START of each round (loop variable already
    bound, body not yet run). The last execution of the header (the one that finds the iterator exhausted) is dropped."""
    ev = [st for ln, st in w_py.trace_table(src, names) if ln == for_line]
    return ev[:-1]


def round_ends(src, names, for_line):
    """the state at the END of each round of a `for` loop = what the next header execution sees (loop variable aside)"""
    ev = [st for ln, st in w_py.trace_table(src, names) if ln == for_line]
    return ev[1:]


_NIQQUD = None


def plain_subs(scenes):
    """a subtitle written with niqqud (to steer the voice) keeps it only in the spoken text: the visible subtitle is stripped"""
    import re
    global _NIQQUD
    _NIQQUD = _NIQQUD or re.compile("[ְ-ׇ]")
    for S in scenes:
        for p in S.phrases:
            if _NIQQUD.search(p.sub):
                if p.say_override is None:
                    p.say_override = p.sub
                p.sub = _NIQQUD.sub("", p.sub)
