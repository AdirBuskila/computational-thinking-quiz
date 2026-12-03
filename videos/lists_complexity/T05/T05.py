# -*- coding: utf-8 -*-
"""T05 · חיפוש לינארי ובינארי — video script (build: tools/video/vid.py T05).

Source: courses/lists_complexity/C05.js (goal: count comparisons in a linear search and follow lo / hi / mid in a binary
search). Syllabus week 10: search. No real exam bank: the exam scene is an original "שאלה בסגנון מבחן", bank={}.
Exam-style question (own): bsearch with print(mid) on [5, 11, 16, 22, 29, 34, 41, 47, 53, 60], target 34 -> mids 4, 7, 5
and the result 5.
Avoided on purpose: every question of the eight levels (C05: comparisons on [7,3,9,4,1], the printing bsearch on a list
starting 1, 3, 5, the 60-number rounds question, bsearch on the unsorted [9,2,7,4,1], the findbug lo < hi on [5]), the
lesson's example ([2, 5, 8, 12, 16, 23, 38], target 23), the bank anchor SAMP-10-Q7 (twin of a counting linear search on
[4, 8, 15, 16, 23, 42]), the boss item SAMP-10-Q10 (unsorted bsearch on [7,3,9,1,5,8,2]) and SAMP-10-Q8 (rounds counter).
Worked examples (own): find_pos (a while loop with a step counter) on [12, 5, 31, 8, 19, 40]; bsearch on the sorted
[3, 8, 14, 21, 27, 35, 42, 50, 64] for 42 (found) and 10 (missing); the maximum number of rounds measured for several n.
Every output, lo / hi / mid state and round count comes from really running the code (w_py.run, lc.at_line).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_lists_complexity as lc
from w_lists_complexity import hl, unhl
from w_py import m

# ---------------------------------------------------------------- ex1: linear search with a step counter
LIN_DEF = """def find_pos(lst, target):
    steps = 0
    i = 0
    while i < len(lst):
        steps += 1
        if lst[i] == target:
            return i, steps
        i += 1
    return -1, steps"""
LIN_SRC = LIN_DEF + "\n\nL = [12, 5, 31, 8, 19, 40]\nprint(find_pos(L, 8), find_pos(L, 12), find_pos(L, 7))"
LIN_OUT = w_py.check(LIN_SRC, "(3, 4) (0, 1) (-1, 6)")
L = [12, 5, 31, 8, 19, 40]
LIN_ROWS = [[str(t), w_py.run(LIN_DEF + f"\nprint(find_pos({L}, {t}))").strip("()").split(", ")[0],
             w_py.run(LIN_DEF + f"\nprint(find_pos({L}, {t}))").strip("()").split(", ")[1]] for t in (8, 12, 7)]
assert LIN_ROWS == [["8", "3", "4"], ["12", "0", "1"], ["7", "-1", "6"]]

# ---------------------------------------------------------------- ex2: binary search with lo / hi / mid
BS_DEF = """def bsearch(lst, target):
    lo, hi = 0, len(lst) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if lst[mid] == target:
            return mid
        if lst[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1"""
SORTED_L = [3, 8, 14, 21, 27, 35, 42, 50, 64]
assert SORTED_L == sorted(SORTED_L)
BS_SRC = BS_DEF + f"\n\nL = {SORTED_L}\nprint(bsearch(L, 42), bsearch(L, 10))"
BS_OUT = w_py.check(BS_SRC, "6 -1")
BS_NAMES = ["lo", "hi", "mid"]


def states(target):
    sts = lc.at_line(BS_DEF, 5, BS_NAMES, call=f"bsearch({SORTED_L}, {target})")
    return [{k: int(v) for k, v in s.items()} for s in sts]


def trows(sts, target):
    rows = []
    for s in sts:
        v = SORTED_L[s["mid"]]
        rows.append([str(s["lo"]), str(s["hi"]), str(s["mid"]), f"{v} {'=' if v == target else '<' if v < target else '>'} {target}"])
    return rows


def moves(pfx, sts, n, final=None):
    """do-lists: one per round (+ one for the final empty range): markers lo / mid / hi, and dim cells thrown away"""
    out, shown, dimmed = [], [], set()
    for idx, s in enumerate(sts + ([final] if final else [])):
        d = []
        for i in shown:
            d += hide(i)
        shown = []
        for kind in ("lo", "hi", "mid"):
            if kind in s and 0 <= s[kind] < n:
                shown.append(f"{pfx}-{kind}{s[kind]}")
                d += show(shown[-1])
        for k in range(n):
            if (k < s["lo"] or k > s["hi"]) and k not in dimmed:
                dimmed.add(k)
                d += hl(pfx, [k], "d")
        out.append(d)
    return out


S42 = states(42)
assert [(s["lo"], s["hi"], s["mid"]) for s in S42] == [(0, 8, 4), (5, 8, 6)]
R42 = trows(S42, 42)
assert R42 == [["0", "8", "4", "27 < 42"], ["5", "8", "6", "42 = 42"]]
M42 = moves("bm", S42, 9)
S10 = states(10)
assert [(s["lo"], s["hi"], s["mid"]) for s in S10] == [(0, 8, 4), (0, 3, 1), (2, 3, 2)]
R10 = trows(S10, 10)
assert [r[3] for r in R10] == ["27 > 10", "8 < 10", "14 > 10"]
FIN = lc.at_line(BS_DEF, 11, ["lo", "hi"], call=f"bsearch({SORTED_L}, 10)")[0]
FIN = {k: int(v) for k, v in FIN.items()}
assert FIN == {"lo": 2, "hi": 1}
M10 = moves("bn", S10, 9, final=FIN)

# ---------------------------------------------------------------- ex3: how many rounds at most (measured)
RND = """def rounds(lst, target):
    lo, hi = 0, len(lst) - 1
    r = 0
    while lo <= hi:
        r += 1
        mid = (lo + hi) // 2
        if lst[mid] == target:
            return r
        if lst[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return r"""
RN = [7, 15, 100, 1000]
RMAX = []
for n in RN:
    out = w_py.run(RND + f"\nlst = list(range(0, 2 * {n}, 2))\nprint(max(rounds(lst, t) for t in range(-1, 2 * {n} + 1)))")
    RMAX.append(int(out))
assert RMAX == [3, 4, 7, 10]
assert all(r == n.bit_length() for n, r in zip(RN, RMAX))
RND_ROWS = [[str(n), str(r)] for n, r in zip(RN, RMAX)]

# ---------------------------------------------------------------- exam-style question (own, original)
EX_DEF = """def bsearch(lst, target):
    lo, hi = 0, len(lst) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        print(mid)
        if lst[mid] == target:
            return mid
        if lst[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1"""
EXL = [5, 11, 16, 22, 29, 34, 41, 47, 53, 60]
EX_SRC = EX_DEF + f"\n\nlst = {EXL}\nprint(bsearch(lst, 34))"
EXAM_OUT = w_py.check(EX_SRC, "4\n7\n5\n5")
EX_ST = lc.at_line(EX_DEF, 6, BS_NAMES, call=f"bsearch({EXL}, 34)")
EX_ST = [{k: int(v) for k, v in s.items()} for s in EX_ST]
assert [(s["lo"], s["hi"], s["mid"]) for s in EX_ST] == [(0, 9, 4), (5, 9, 7), (5, 6, 5)]
EX_ROWS = [[str(s["lo"]), str(s["hi"]), str(s["mid"]), f"{EXL[s['mid']]} {'=' if EXL[s['mid']] == 34 else '<' if EXL[s['mid']] < 34 else '>'} 34"] for s in EX_ST]
assert [r[3] for r in EX_ROWS] == ["29 < 34", "47 > 34", "34 = 34"]


def variant(src_edit):
    return w_py.run(src_edit + f"\n\nlst = {EXL}\nprint(bsearch(lst, 34))").replace("\n", ", ")


def fmt(o):
    parts = o.split(", ")
    return f"{', '.join(parts[:-1])} ואז {parts[-1]}"


V_SWAP = variant(EX_DEF.replace("lo = mid + 1", "TMP").replace("hi = mid - 1", "lo = mid + 1").replace("TMP", "hi = mid - 1"))
V_VAL = variant(EX_DEF.replace("print(mid)", "print(lst[mid])"))
V_RND = variant(EX_DEF.replace("lo, hi = 0, len(lst) - 1", "lo, hi = 0, len(lst) - 1\n    r = 0").replace("print(mid)", "r += 1\n        print(r)"))
assert (V_SWAP, V_VAL, V_RND) == ("4, 1, 0, -1", "29, 47, 34, 5", "1, 2, 3, 5")
assert EXAM_OUT.replace("\n", ", ") == "4, 7, 5, 5"
def opt(o):
    a, b = o.rsplit(", ", 1)
    return f"{m(a)} ואז {m(b)}"


OPTS = [("swap", opt(V_SWAP)), ("val", opt(V_VAL)), ("rnd", opt(V_RND)), ("ok", opt("4, 7, 5, 5"))]
assert len({o[1] for o in OPTS}) == 4

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נשווה בין חיפוש לינארי לחיפוש בינארי."),
    P("נספור השוואות, ונעקוב אחרי לו, האי ומיד בטבלה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">T05 · רשימות וסיבוכיות</div><h1>חיפוש לינארי ובינארי</h1>'
         '<p>לספור השוואות בחיפוש לינארי ולעקוב אחרי lo, hi ו-mid בחיפוש בינארי.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("חיפוש לינארי בודק איבר אחרי איבר. הוא עובד על כל רשימה.", do=show("i-c1")),
    P("במקרה הגרוע בודקים את כולם: אן השוואות.", do=show("i-c2")),
    P("חיפוש בינארי עובד רק על רשימה ממוינת. בודקים את האמצע, וזורקים חצי.", do=show("i-c3")),
    P("בכל סיבוב הטווח קטן בחצי, ולכן מספר הסיבובים הוא לוגריתמי.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>לינארי</b>: איבר אחרי איבר, גם על רשימה לא ממוינת")
         + st.card("i-c2", "ex", "מקרה גרוע: $n$ השוואות, $O(n)$")
         + st.card("i-c3", "rule", f"🔑 <b>בינארי</b>: רק על רשימה <b>ממוינת</b>; בודקים {m('mid')} וזורקים חצי")
         + st.card("i-c4", "ex", "מספר הסיבובים: $O(\\log n)$")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: חיפוש לינארי", [
    P("הפונקציה עוברת על הרשימה ומונה השוואות. היא מחזירה את המקום ואת מספר ההשוואות.", do=show("l-code", "l-row")),
    P("נחפש את שמונה. השוואה ראשונה: שתים עשרה, לא.", do=show("lc-m5") + hl("l", [0], "s")),
    P("שנייה: חמש. שלישית: שלושים ואחת.", do=hl("l", [1, 2], "s")),
    P("רביעית: שמונה, מצאנו, באינדקס שלוש. ארבע השוואות.", do=unhl("l", [0, 1, 2], "s") + hl("l", [3]) + show("lt-r0", "lt-a0")),
    P("אם מחפשים את שתים עשרה, מוצאים אותו בהשוואה אחת: המקרה הטוב ביותר.", do=hide("lt-a0") + show("lt-r1", "lt-a1")),
    P("ואם מחפשים שבע, שאינו ברשימה, בודקים את כולם: שש השוואות, ומחזירים מינוס אחד.",
      do=hide("lt-a1", "lc-m5") + show("lt-r2", "lt-a2", "l-k1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="l-code" class="h">{w_py.code("lc", LIN_DEF, size=22)}</div>'
         + f'<div id="l-row" class="h">{lc.cells("l", L, size=34)}</div>'
         + w_py.table("lt", ["target", "index", "comparisons"], LIN_ROWS, size=26) + '</div>',
   panel=st.card("l-k1", "trap", "⚠️ ערך שאין ברשימה עולה <b>הכי הרבה</b>: n השוואות"))

ex2 = Scene("ex2", "דוגמה: חיפוש בינארי", [
    P("הרשימה ממוינת, תשעה איברים. נחפש את ארבעים ושתיים.", do=show("b-row")),
    P("בהתחלה לו הוא אפס, האי הוא שמונה, והאמצע הוא ארבע.", do=show("bt-r0", "bt-a0") + M42[0],
      say="בהתחלה לוֹ הוא אפס, הַאי הוא שמונה, והאמצע, מִיד, הוא ארבע."),
    P("בתא הזה יש עשרים ושבע, קטן מארבעים ושתיים. לכן זורקים את החצי השמאלי.", do=show("b-c1")),
    P("לו עובר לחמש. האי נשאר שמונה, והאמצע החדש הוא שש.", do=hide("bt-a0") + show("bt-r1", "bt-a1") + M42[1]),
    P("בתא שש יש ארבעים ושתיים. מצאנו אותו אחרי שני סיבובים בלבד.", do=hl("bm", [6]) + show("b-o1")),
    P("לינארי היה צריך שבע השוואות. בינארי רק שתיים.", do=show("b-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="b-row" class="h">{lc.cells("bm", SORTED_L, size=32, kinds=("lo", "mid", "hi"))}</div>'
         + w_py.table("bt", ["lo", "hi", "mid", "lst[mid] ? target"], R42, size=26) + w_py.out("b-o1", "6", size=28) + '</div>',
   panel=st.card("b-c1", "rule", "🔑 קטן מהמטרה: <b>זורקים</b> את החצי השמאלי, $lo = mid + 1$")
         + st.card("b-c2", "ex", "לינארי: 7 השוואות; בינארי: 2"))

ex2b = Scene("ex2b", "דוגמה: ערך שחסר", [
    P("עכשיו נחפש את עשר, שאינו ברשימה.", do=show("n-row")),
    P("סיבוב ראשון: אמצע ארבע, עשרים ושבע גדול מעשר. זורקים את החצי הימני, והאי הופך לשלוש.",
      do=show("nt-r0", "nt-a0") + M10[0]),
    P("סיבוב שני: האמצע אחת, שמונה קטן מעשר. לו הופך לשתיים.", do=hide("nt-a0") + show("nt-r1", "nt-a1") + M10[1]),
    P("סיבוב שלישי: האמצע שתיים, ארבע עשרה גדול מעשר. האי הופך לאחת.", do=hide("nt-a1") + show("nt-r2", "nt-a2") + M10[2]),
    P("עכשיו לו גדול מהאי, והטווח ריק. הלולאה נעצרת, והחיפוש מחזיר מינוס אחד.", do=hide("nt-a2") + M10[3] + show("n-o1", "n-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="n-row" class="h">{lc.cells("bn", SORTED_L, size=32, kinds=("lo", "mid", "hi"))}</div>'
         + w_py.table("nt", ["lo", "hi", "mid", "lst[mid] ? target"], R10, size=26) + w_py.out("n-o1", "-1", size=28) + '</div>',
   panel=st.card("n-c1", "rule", "🔑 הלולאה נגמרת כש-<b>lo &gt; hi</b>: אין עוד איפה לחפש"))

ex3 = Scene("ex3", "דוגמה: כמה סיבובים?", [
    P("כמה סיבובים צריך לכל היותר? ספרנו סיבובים בקוד, ובדקנו כל ערך אפשרי, גם כאלה שלא ברשימה.", do=show("r-code")),
    P("ברשימה של שבעה איברים: שלושה סיבובים. עם חמישה עשר איברים: ארבעה.", do=show("rt-r0", "rt-r1")),
    P("מאה איברים: שבעה סיבובים. אלף איברים: עשרה סיבובים בלבד.", do=show("rt-r2", "rt-r3", "r-c1")),
    P("לעומת זאת חיפוש לינארי באלף איברים עלול לצרוך אלף השוואות. זה כל ההבדל.", do=show("r-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="r-code" class="h">{w_py.code("rc", RND, size=22)}</div>'
         + w_py.table("rt", ["n", "max rounds"], RND_ROWS, size=28) + '</div>',
   panel=st.card("r-c1", "rule", "🔑 הכפלת n מוסיפה <b>סיבוב אחד</b>: $O(\\log n)$")
         + st.card("r-c2", "ex", "n = 1000: בינארי 10 סיבובים, לינארי עד 1000"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד? הפונקציה מדפיסה את האמצע בכל סיבוב.", do=show("x-code")),
    P("הרשימה ממוינת, עשרה איברים, ומחפשים שלושים וארבע.", do=show("xc-m1")),
    P("נבנה טבלה. בהתחלה לו אפס והאי תשע, לכן האמצע ארבע, ומודפס ארבע.", do=hide("xc-m1") + show("xc-m3", "xc-m4")),
    P("בתא ארבע יש עשרים ותשע, קטן מהמטרה. לו הופך לחמש.", do=hide("xc-m3", "xc-m4") + show("xc-m7"),
      say="בתא ארבע יש עשרים ותשע, קטן מהמטרה. לוֹ הופך לחמש."),
    P("עכשיו חמש ותשע נותנים אמצע שבע, ומודפס שבע. שם ארבעים ושבע, גדול מהמטרה.", do=hide("xc-m7") + show("xc-m9"),
      say="עכשיו חמש ותשע נותנים אמצע שבע, ומודפס שבע. שם ארבעים ושבע, גדול מהמטרה."),
    P("הַאי הופך לשש. האמצע החדש: חמש, ומודפס חמש.", do=hide("xc-m9") + show("xc-m10")),
    P("בתא חמש יש שלושים וארבע. מצאנו, ומחזירים חמש.", do=hide("xc-m10", "x-code") + show("x-tb", "xt-r0", "xt-r1", "xt-r2", "x-o1")),
    P("אז מודפס ארבע, שבע, חמש, ואחר כך התוצאה: חמש.", do=show("q-ok-ok", "q-x-swap", "q-x-val", "q-x-rnd"), hold=0.3),
    P("והמלכודות: לבלבל בין אמצע לערך שבו, או בין אמצע למספר הסיבוב.", do=show("q-n-val", "q-n-rnd", "x-c1"), hold=0.5),
], stage='<div class="swap" style="--swap-h:640px;width:1000px">'
         + f'<div id="x-code" class="h">{w_py.code("xc", EX_SRC, size=22)}</div>'
         + f'<div id="x-tb" class="h">{w_py.table("xt", ["lo", "hi", "mid", "lst[mid] ? target"], EX_ROWS, size=30)}{w_py.out("x-o1", EXAM_OUT, size=30)}</div></div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"val": "ערך, לא אינדקס", "rnd": "מספר סיבוב"})
         + st.card("x-c1", "trap", "⚠️ מדפיסים את <b>mid</b>: האינדקס, לא הערך ולא מספר הסיבוב"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חיפוש לינארי בודק איבר אחרי איבר, ובמקרה הגרוע אן השוואות.", do=show("r-1")),
    P("חיפוש בינארי דורש רשימה ממוינת, ובודק את האמצע.", do=show("r-2")),
    P("עוקבים בטבלה של לו, האי ומיד, עד שמוצאים או עד שלו גדול מהאי.", do=show("r-3")),
    P("מספר הסיבובים הוא לוגריתמי. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 לינארי: עד $n$ השוואות")
         + st.card("r-2", "rule", "🔑 בינארי: רק על רשימה <b>ממוינת</b>")
         + st.card("r-3", "ex", "טבלה: <b>lo, hi, mid</b>, עד lo &gt; hi")
         + st.card("r-4", "ex", "סיבובים: $O(\\log n)$")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex2b, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("T05", "lists_complexity", "חיפוש לינארי ובינארי", SCENES, bank={})
