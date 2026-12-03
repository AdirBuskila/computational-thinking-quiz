# -*- coding: utf-8 -*-
"""Pronunciation lexicon for the חשיבה חישובית ותכנותית videos: the shared machinery (tools/video/lexicon_base.py) plus
the course's own terms. The content is Python code, so the voice (Hebrew only) must be given Hebrew spellings of the
Python words.

HOW PYTHON TERMS ARE READ
  * P(sub, say=...): `say` is written in Hebrew letters (the w_py.no_latin gate refuses Latin letters in say, so the
    voice never gets English). Write the Python word through the PY table below, e.g. "פְּרִינְט", or just write the
    Latin word in a `sub` that has no `say=`: say_hebrew() below swaps every whole Latin token found in PY for its
    Hebrew reading (print -> פְּרִינְט, range -> רֵינְג', elif -> אֶלְאִיף, True -> טְרוּ ...).
  * Operators are read by their names: // חילוק שלם, % שארית (say "מודולו" only when asked), ** בחזקת, == שווה ל,
    != שונה מ, <= קטן או שווה, >= גדול או שווה, += ועוד שווה.
  * Single-letter variables (x, n, i, s ...): write the name of the letter in Hebrew in say= (אִקְס, אֶן, אִי, אֶס);
    TEX_TOKENS has them for $...$ spans.
  * Latin identifiers that are NOT in PY (sum_to, to_binary ...): give say= with a Hebrew reading, for example
    "סאם טוּ" for sum_to; add a recurring one to videos/lex_<course>.py (WORDS) so every video reads it alike.
Per-course additions go in videos/lex_<course>.py (WORDS, PY, HOMOPHONES, TEX_TOKENS), merged below into ALL videos.
Check every new entry by synthesizing it and transcribing it back (CI does that).
"""
import re
from lexicon_base import *          # noqa: F401,F403
from lexicon_base import WORDS, SYMBOL, base_tex_say
from lexicon_base import say_hebrew as _base_say_hebrew

# meaning-flipping mishearings to flag in the STT report: {what the recognizer wrote: what was said}
HOMOPHONES = {"שלא": "שלו", "הקלה": "הכלה", "לו": "לא"}

# whole Latin tokens -> how the voice should say them (Hebrew letters + niqqud, checked by STT)
PY = {
    "print": "פְּרִינְט", "input": "אִינְפּוּט", "range": "רֵינְג'", "len": "לֶן", "def": "דֶּף", "return": "רִיטֶרְן",
    "list": "לִיסְט", "append": "אַפֶּנְד", "for": "פוֹר", "while": "וַוייל", "if": "אִיף", "elif": "אֶלְאִיף",
    "else": "אֶלְס", "True": "טְרוּ", "False": "פוֹלְס", "None": "נוֹן", "int": "אִינְט", "str": "סְטְרִינְג",
    "float": "פְלוֹאוּט", "bool": "בּוּל", "and": "אֶנְד", "or": "אוֹר", "not": "נוֹט", "in": "אִין", "is": "אִיז",
    "type": "טַייפּ", "sep": "סֶפּ", "end": "אֶנְד", "break": "בְּרֵיק", "continue": "קוֹנְטִינְיוּ", "pass": "פַּאס",
    "import": "אִימְפּוֹרְט", "assert": "אַסֶרְט", "sorted": "סוֹרְטֶד", "sort": "סוֹרְט", "pop": "פּוֹפּ",
    "insert": "אִינְסֶרְט", "remove": "רִימוּב", "index": "אִינְדֶקְס", "sum": "סאם", "max": "מַקְס", "min": "מִין",
    "abs": "אַבְּסוֹלוּט", "round": "ראוּנְד", "bin": "בַּיינֶרִי", "upper": "אַפֶּר", "lower": "לוֹאֶר", "find": "פַיינְד",
    "replace": "רִיפְּלֵייס", "count": "קָאוּנְט", "split": "סְפְּלִיט", "join": "גְ'וֹין", "strip": "סְטְרִיפּ",
    "format": "פוֹרְמַט", "f": "אֶף", "zip": "זִיפּ", "enumerate": "אִינוּמֶרֵייט", "reversed": "רִיבֶרְסְד",
    "global": "גְּלוֹבָּל", "lambda": "לַמְדָּה", "self": "סֶלְף", "Python": "פַּייתוֹן", "python": "פַּייתוֹן",
    "AI": "אֵיי אַיי", "ID": "אַיי דִּי",
    "Error": "אֶרוֹר", "ZeroDivisionError": "זִירוֹ דִיבִיז'ן אֶרוֹר", "TypeError": "טַייפּ אֶרוֹר",
    "ValueError": "וַאלְיוּ אֶרוֹר", "IndexError": "אִינְדֶקְס אֶרוֹר", "NameError": "נֵיים אֶרוֹר",
    "UnboundLocalError": "אַנְבָּאוּנְד לוֹקָל אֶרוֹר", "RecursionError": "רִיקֶרְז'ן אֶרוֹר",
    "SyntaxError": "סִינְטֶקְס אֶרוֹר",
}
# operators spoken by name (longest first, applied after the Latin tokens)
OPS = {"**": "בְּחֶזְקַת", "//": "חילוק שלם", "==": "שווה ל", "!=": "שונה מ", "<=": "קטן או שווה ל",
       ">=": "גדול או שווה ל", "+=": "ועוד שווה", "-=": "פחות שווה", "*=": "כפול שווה", "//=": "חילוק שלם שווה"}

TEX_TOKENS = {
    r"\infty": "אינסוף", r"\to": "שואף ל", r"\rightarrow": "שואף ל", r"\Rightarrow": "גורר", r"\iff": "אם ורק אם",
    r"\in": "שייך ל", r"\notin": "לא שייך ל", r"\ne": "שונה מ", r"\neq": "שונה מ",
    r"=": "שווה", r"<": "קטן מ", r">": "גדול מ", r"\le": "קטן או שווה ל", r"\leq": "קטן או שווה ל",
    r"\ge": "גדול או שווה ל", r"\geq": "גדול או שווה ל", r"\cdot": "כפול", r"\times": "כפול", r"+": "ועוד", r"-": "פחות",
    r",": ",", r"^2": "בריבוע", r"^3": "בשלישית", r"!": "עצרת", r"\log": "לוֹג", r"\ldots": "וכן הלאה",
    "O": "או גדול", "x": "אִקְס", "y": "וַואי", "z": "זֶד", "n": "אֶן", "k": "קֵיי", "m": "אֶם", "i": "אִי",
    "j": "גֵ'י", "r": "אָר", "t": "טִי", "s": "אֶס", "a": "אֵיי", "b": "בִּי", "c": "סִי", "d": "דִּי", "f": "אֶף",
    "g": "גִ'י", "h": "אֵייץ'", "p": "פִּי", "q": "קְיוּ", "u": "יוּ", "v": "וִי", "w": "דַּבְּלְיוּ",
}
import importlib, pathlib
for _f in sorted(pathlib.Path(__file__).parent.glob("lex_*.py")):   # per-course additions: lex_loops.py, …
    _m = importlib.import_module(_f.stem)
    WORDS.update(getattr(_m, "WORDS", {}))
    PY.update(getattr(_m, "PY", {}))
    HOMOPHONES.update(getattr(_m, "HOMOPHONES", {}))
    TEX_TOKENS.update(getattr(_m, "TEX_TOKENS", {}))
for d, s in DIGIT.items():                       # noqa: F405
    TEX_TOKENS[d] = s
_TOK = sorted(TEX_TOKENS, key=len, reverse=True)
_LATIN = re.compile(r"(?<![A-Za-z0-9_])[A-Za-z_][A-Za-z_0-9]*(?![A-Za-z0-9_])")
_OPS = re.compile("|".join(re.escape(o) for o in sorted(OPS, key=len, reverse=True)))


def say_hebrew(s):
    """base replacements, then Python words by whole token, then operator names"""
    def tok(mm):
        t = mm.group(0)
        if t in PY:
            return PY[t]
        return TEX_TOKENS.get(t, t) if len(t) == 1 else t       # a one-letter variable: its letter name
    s = _LATIN.sub(tok, s)
    s = _OPS.sub(lambda m: " " + OPS[m.group(0)] + " ", s)
    return re.sub(r" {2,}", " ", _base_say_hebrew(s))


def _spell(t):
    """speak a TeX span token by token; None if a token is unknown"""
    t = t.replace(r"\,", " ").replace(r"\ ", " ").replace(r"\mathrm", "").replace(r"\text", "")
    out, i = [], 0
    while i < len(t):
        c = t[i]
        if c in " {}":
            i += 1
            continue
        m = re.match(r"_\{?(\d+)\}?", t[i:])
        if m:
            out.append(" ".join(DIGIT[d] for d in m.group(1)))   # noqa: F405
            i += m.end()
            continue
        if c == "(" and out:                     # O(n), f(x): "של"
            out.append("של")
            i += 1
            continue
        if c == ")":
            i += 1
            continue
        m = re.match(r"\d+(?:\.\d+)?", t[i:])
        if m and len(m.group(0)) > 1:            # 12, 0.9: as a number, not digit by digit
            out.append(m.group(0))
            i += m.end()
            continue
        hit = next((k for k in _TOK if t.startswith(k, i)), None)
        if hit is None:
            return None
        out.append(TEX_TOKENS[hit])
        i += len(hit)
    s = " ".join(out).replace(" ,", ",")
    s = re.sub(r"(^|\s)([לבמ])\s+", r"\1\2", s)
    return re.sub(r"\s+", " ", s).strip() or None


def tex_say(tex):
    t = tex.strip()
    if re.fullmatch(r"[01]+", t):
        return word_say(t)                       # noqa: F405 - a binary word: digit by digit
    return _spell(t) or base_tex_say(t)
