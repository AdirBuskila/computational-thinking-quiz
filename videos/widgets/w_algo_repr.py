# -*- coding: utf-8 -*-
"""Widgets private to the algo_repr course (class prefix ar-): a small logic-circuit drawing whose signal values are
computed by really evaluating the gates, plus spoken-digit helpers. Imports the shared w_py; never edits it.

  circuit(pfx, inputs, gates, vals=None, size=(900, 440))
      inputs: {"A": (x, y)}   gates: [{"id": "g1", "op": "AND", "ins": ["A", "B"], "pos": (x, y)}]; the last gate is the output.
      Ids: {pfx}-v-<node> the value (0/1) of an input or gate output (hidden), {pfx}-w-<src>-<gate> the wire highlight
      (hidden), {pfx}-g-<gate> the gate highlight (hidden), {pfx}-out the output label.
  evaluate(inputs_vals, gates) -> {node: 0/1}   really evaluates the circuit
  say_digits("1011") -> "אחת אפס אחת אחת"       for say= (binary words and digit strings are read digit by digit)
  run_full(src) -> (stdout, "ErrorName" or "")  stdout printed BEFORE an uncaught exception is kept
"""
import w_py

DIGIT = {"0": "אפס", "1": "אחת", "2": "שתיים", "3": "שלוש", "4": "ארבע", "5": "חמש", "6": "שש", "7": "שבע",
         "8": "שמונה", "9": "תשע"}

OPS = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "XOR": lambda a, b: a ^ b,
       "NAND": lambda a, b: 1 - (a & b), "NOR": lambda a, b: 1 - (a | b), "NOT": lambda a: 1 - a}


def say_digits(s):
    return " ".join(DIGIT[c] for c in str(s))


def run_full(src):
    p = w_py._py(src)
    err = ""
    if p.returncode != 0:
        last = [l for l in p.stderr.strip().splitlines() if l.strip()]
        err = last[-1].split(":")[0].strip() if last else "Error"
    return p.stdout.replace("\r\n", "\n").rstrip("\n"), err


def evaluate(iv, gates):
    v = dict(iv)
    for g in gates:
        v[g["id"]] = OPS[g["op"]](*[v[s] for s in g["ins"]])
    return v


def circuit(pfx, inputs, gates, vals=None, size=(900, 440)):
    W, H = size
    pos = {k: (x, y) for k, (x, y) in inputs.items()}
    for g in gates:
        pos[g["id"]] = g["pos"]
    anchor_out = {k: (x + 30, y) for k, (x, y) in inputs.items()}
    anchor_out.update({g["id"]: (g["pos"][0] + 75, g["pos"][1]) for g in gates})
    base, hi, boxes, labels = [], [], [], []
    for g in gates:
        gx, gy = g["pos"]
        n = len(g["ins"])
        for j, s in enumerate(g["ins"]):
            ty = gy if n == 1 else gy + (-20 if j == 0 else 20)
            sx, sy = anchor_out[s]
            d = f"M{sx},{sy} L{gx - 75},{ty}"
            base.append(f'<path class="ar-wire" d="{d}"/>')
            hi.append(f'<path id="{pfx}-w-{s}-{g["id"]}" class="ar-wire-hi h" d="{d}"/>')
        boxes.append(f'<rect class="ar-gate" x="{gx - 75}" y="{gy - 38}" width="150" height="76" rx="14"/>'
                     f'<rect id="{pfx}-g-{g["id"]}" class="ar-gate-hi h" x="{gx - 75}" y="{gy - 38}" width="150" height="76" rx="14"/>'
                     f'<text class="ar-op" x="{gx}" y="{gy + 11}">{g["op"]}</text>')
    for k, (x, y) in inputs.items():
        boxes.append(f'<circle class="ar-in" cx="{x}" cy="{y}" r="30"/><text class="ar-op" x="{x}" y="{y + 11}">{k}</text>')
    last = gates[-1]
    ox, oy = last["pos"][0] + 75, last["pos"][1]
    base.append(f'<path class="ar-wire" d="M{ox},{oy} L{W - 70},{oy}"/>')
    boxes.append(f'<text class="ar-op" x="{W - 35}" y="{oy + 11}">OUT</text>')
    for k, (x, y) in anchor_out.items():
        if vals is None or k not in vals:
            continue
        lx = x + 22 if k not in inputs else x + 18
        cls = "ar-v1" if vals[k] else "ar-v0"
        labels.append(f'<text id="{pfx}-v-{k}" class="ar-val {cls} h" x="{lx}" y="{y - 14}">{vals[k]}</text>')
    return (f'<svg class="ar-circ" id="{pfx}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" direction="ltr">'
            + "".join(base) + "".join(hi) + "".join(boxes) + "".join(labels) + "</svg>")


def contrib(d, w):
    p = d * w
    return p // 10 + p % 10


def id_rows(s, flip=False):
    """rows [i, digit, weight, product, contribution, running sum] of the ID check, weights 1,2,1,2,... (flip: 2,1,2,1,...)"""
    rows, t = [], 0
    for i, ch in enumerate(s):
        d, w = int(ch), (2 - i % 2) if flip else (1 + i % 2)
        p = d * w
        c = p // 10 + p % 10
        t += c
        rows.append([str(i), str(d), str(w), str(p), str(c), str(t)])
    return rows


NIQQUD = None


def clean_subs(scenes):
    """subtitles show plain Hebrew: a phrase whose subtitle carries niqqud (written for the voice) keeps it only in say="""
    import re
    rx = re.compile("[ְ-ׇ]")
    for S in scenes:
        for p in S.phrases:
            if rx.search(p.sub):
                if p.say_override is None:
                    p.say_override = p.sub
                p.sub = rx.sub("", p.sub)
