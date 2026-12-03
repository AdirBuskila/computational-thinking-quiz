# -*- coding: utf-8 -*-
"""T06 · מיון: המצב אחרי k מעברים — video script (build: tools/video/vid.py T06).

Source: courses/lists_complexity/C06.js (goal: write the list after one or two passes of bubble sort and selection sort;
sorted() vs .sort()). Syllabus week 10: sorting. No real exam bank: the exam scene is an original "שאלה בסגנון מבחן", bank={}.
Exam-style question (own): two passes of bubble sort (nested loop with range(len(lst) - 1 - p)) on [8, 5, 9, 3, 6, 2]
-> [5, 3, 6, 2, 8, 9].
Avoided on purpose: every question of the eight levels (C06: one bubble pass on [6,3,8,2,7], two selection passes on
[7,5,9,1,4], the swaps counter on [4,3,1,2], sorted/sort on [3,1,2] with append, the bubble_sort complexity), the lesson's
examples ([4,2,5,1] and [3,8,1,6]), the bank anchor SAMP-10-Q11 (one bubble pass on [5,1,4,2,8,3]) and the boss item
SAMP-10-Q12 (selection on [29,10,14,37,13]).
Worked examples (own): bubble sort of [9, 4, 7, 2, 6], every comparison of pass 1 and then pass 2; selection sort of
[8, 14, 5, 9, 3] with the index m of the minimum; sorted(s) vs s.sort() on [30, 10, 20] and the s = s.sort() trap.
Every list state comes from really running the code (lc.at_line / w_py.run).
"""
from vid import P, Scene, Video, show, hide
import ast
import stage as st
import w_py
import w_lists_complexity as lc
from w_lists_complexity import hl, unhl
from w_py import m

# ---------------------------------------------------------------- ex1: bubble sort
BUB_SRC = """lst = [9, 4, 7, 2, 6]
for p in range(2):
    for j in range(len(lst) - 1 - p):
        if lst[j] > lst[j + 1]:
            lst[j], lst[j + 1] = lst[j + 1], lst[j]
    print(lst)"""
BUB_OUT = w_py.check(BUB_SRC, "[4, 7, 2, 6, 9]\n[4, 2, 6, 7, 9]").split("\n")
BEFORE = [ast.literal_eval(s["lst"]) for s in lc.at_line(BUB_SRC, 4, ["lst"])]
JS = [ast.literal_eval(s["j"]) for s in lc.at_line(BUB_SRC, 4, ["j"])]
assert len(BEFORE) == 7 and JS == [0, 1, 2, 3, 0, 1, 2]
AFTER = BEFORE[1:] + [ast.literal_eval(BUB_OUT[1])]
assert AFTER[3] == ast.literal_eval(BUB_OUT[0])
BUB_ITEMS, SWAPPED = [], []
for k in range(7):
    j = JS[k]
    sw = BEFORE[k][j] > BEFORE[k][j + 1]
    SWAPPED.append(sw)
    lab = f"j = {j}: {BEFORE[k][j]} {'>' if sw else '<'} {BEFORE[k][j + 1]}"
    BUB_ITEMS.append((lab, AFTER[k]))
assert SWAPPED == [True, True, True, True, False, True, True]
P1 = [("start", BEFORE[0])] + BUB_ITEMS[:4]          # row k + 1 = after comparison k of pass 1
P2 = [("start", BEFORE[4])] + BUB_ITEMS[4:]          # row k + 1 = after comparison k of pass 2
assert AFTER[-1] == [4, 2, 6, 7, 9] and BEFORE[4] == [4, 7, 2, 6, 9]


def swap_do(pfx, k, off=0):
    j = JS[off + k]
    return hl(f"{pfx}-r{k + 1}", [j, j + 1], "s") if SWAPPED[off + k] else []


# ---------------------------------------------------------------- ex2: selection sort
SEL_SRC = """lst = [8, 14, 5, 9, 3]
for i in range(2):
    m = i
    for j in range(i + 1, len(lst)):
        if lst[j] < lst[m]:
            m = j
    lst[i], lst[m] = lst[m], lst[i]
    print(lst)"""
SEL_OUT = w_py.check(SEL_SRC, "[3, 14, 5, 9, 8]\n[3, 5, 14, 9, 8]").split("\n")
SEL_M = [(int(s["i"]), int(s["m"])) for s in lc.at_line(SEL_SRC, 7, ["i", "m"])]
assert SEL_M == [(0, 4), (1, 2)]
SEL_LISTS = [ast.literal_eval(x) for x in SEL_OUT]
SEL_ROWS = [[str(i), str(mm), SEL_OUT[i]] for i, mm in SEL_M]
SEL_START = [8, 14, 5, 9, 3]
assert SEL_START[4] == min(SEL_START) and min(SEL_LISTS[0][1:]) == 5

# ---------------------------------------------------------------- ex3: sorted vs sort
SO_SRC = """s = [30, 10, 20]
t = sorted(s)
print(s, t)
r = s.sort()
print(s, r)"""
SO_OUT = w_py.check(SO_SRC, "[30, 10, 20] [10, 20, 30]\n[10, 20, 30] None").split("\n")
TR_SRC = """s = [30, 10, 20]
s = s.sort()
print(s)"""
TR_OUT = w_py.check(TR_SRC, "None")

# ---------------------------------------------------------------- exam-style question (own, original)
EX_START = "lst = [8, 5, 9, 3, 6, 2]\n"
EXAM_SRC = EX_START + """for p in range(2):
    for j in range(len(lst) - 1 - p):
        if lst[j] > lst[j + 1]:
            lst[j], lst[j + 1] = lst[j + 1], lst[j]
print(lst)"""
EXAM_OUT = w_py.check(EXAM_SRC, "[5, 3, 6, 2, 8, 9]")
EX_PASS = [ast.literal_eval(s["lst"]) for s in lc.at_line(EXAM_SRC, 2, ["lst"])]      # `for p` line: start, after pass 1, after pass 2
assert EX_PASS == [[8, 5, 9, 3, 6, 2], [5, 8, 3, 6, 2, 9], [5, 3, 6, 2, 8, 9]]
V_ONE = w_py.run(EX_START + "for p in range(1):\n    for j in range(len(lst) - 1 - p):\n        if lst[j] > lst[j + 1]:\n            lst[j], lst[j + 1] = lst[j + 1], lst[j]\nprint(lst)")
V_ALL = w_py.run(EX_START + "lst.sort()\nprint(lst)")
V_SEL = w_py.run(EX_START + """for i in range(2):
    k = i
    for j in range(i + 1, len(lst)):
        if lst[j] < lst[k]:
            k = j
    lst[i], lst[k] = lst[k], lst[i]
print(lst)""")
assert (V_ONE, V_ALL, V_SEL) == ("[5, 8, 3, 6, 2, 9]", "[2, 3, 5, 6, 8, 9]", "[2, 3, 9, 5, 6, 8]")
assert len({EXAM_OUT, V_ONE, V_ALL, V_SEL}) == 4
OPTS = [("one", m(V_ONE)), ("all", m(V_ALL)), ("sel", m(V_SEL)), ("ok", m(EXAM_OUT))]
EX_ITEMS = [("start", EX_PASS[0]), ("after pass 1", EX_PASS[1]), ("after pass 2", EX_PASS[2])]
assert EX_PASS[2] == ast.literal_eval(EXAM_OUT)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד שני מיונים: מיון בועות ומיון בחירה."),
    P("נכתוב את הרשימה אחרי מעבר אחד ואחרי שניים, ונבין מה ההבדל בין סוֹרְטֶד לסוֹרְט."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">T06 · רשימות וסיבוכיות</div><h1>מיון: המצב אחרי k מעברים</h1>'
         '<p>לכתוב את הרשימה אחרי מעבר אחד או שניים של מיון בועות ומיון בחירה, ולהבדיל בין sorted ל-sort.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("שאלות על מיון כמעט אף פעם לא מבקשות את הרשימה הממוינת. הן מבקשות את המצב באמצע.", do=show("i-c1")),
    P("במיון בועות, בכל מעבר משווים שכנים משמאל לימין, ומחליפים אם הם בסדר הפוך.", do=show("i-c2")),
    P("בסוף כל מעבר הגדול ביותר שנשאר נמצא במקומו האחרון.", do=show("i-c3")),
    P("במיון בחירה, בכל מעבר מוצאים את הקטן ביותר ומחליפים אותו עם המקום הבא.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "trap", "⚠️ שואלים על המצב <b>אחרי k מעברים</b>, לא על התוצאה הסופית")
         + st.card("i-c2", "rule", "🔑 <b>בועות</b>: משווים שכנים, מחליפים אם הפוך")
         + st.card("i-c3", "ex", "אחרי k מעברים: <b>k הגדולים</b> במקומם בסוף")
         + st.card("i-c4", "rule", "🔑 <b>בחירה</b>: הקטן ביותר מהמקום i והלאה עובר למקום i")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: מיון בועות, מעבר ראשון", [
    P("הנה רשימה של חמישה מספרים. המעבר הראשון עובר על כל זוג שכנים.", do=show("b-code", "b-tb", "b1-s0")),
    P("תשע וארבע: תשע גדול, ולכן מחליפים.", do=show("bc-m4", "b1-s1") + swap_do("b1", 0)),
    P("תשע ושבע: מחליפים שוב. התשע ממשיך לנוע ימינה, כמו בועה.", do=show("b1-s2") + swap_do("b1", 1)),
    P("תשע ושתיים: מחליפים. תשע ושש: מחליפים.", do=show("b1-s3", "b1-s4") + swap_do("b1", 2) + swap_do("b1", 3)),
    P("בסוף המעבר התשע במקומו האחרון, ושאר הרשימה עדיין לא ממוינת.", do=show("b-o1", "b-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="b-code" class="h">{w_py.code("bc", BUB_SRC, size=24)}</div>'
         + f'<div id="b-tb">{lc.snap_rows("b1", P1, size=34, label_w=270)}</div>'
         + w_py.out("b-o1", BUB_OUT[0], size=28) + '</div>',
   panel=st.card("b-c1", "rule", "🔑 אחרי מעבר אחד: <b>הגדול ביותר</b> בסוף"))

ex1b = Scene("ex1b", "דוגמה: מעבר שני", [
    P("במעבר השני כבר לא צריך לבדוק את התא האחרון, כי הגדול כבר שם.", do=show("c-code", "c-tb", "c1-s0", "cc-m2")),
    P("ארבע ושבע: אין החלפה. שבע ושתיים: מחליפים.", do=show("c1-s1", "c1-s2") + swap_do("c1", 0, 4) + swap_do("c1", 1, 4)),
    P("שבע ושש: מחליפים. סיימנו את המעבר השני.", do=show("c1-s3") + swap_do("c1", 2, 4) + show("c-o1")),
    P("עכשיו שני הגדולים, שבע ותשע, נמצאים במקומם. אחרי k מעברים, k במקומם.",
      say="עכשיו שני הגדולים, שבע ותשע, נמצאים במקומם. אחרי קֵיי מעברים, קֵיי במקומם.", do=show("c-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="c-code" class="h">{w_py.code("cc", BUB_SRC, size=24)}</div>'
         + f'<div id="c-tb">{lc.snap_rows("c1", P2, size=34, label_w=270)}</div>'
         + w_py.out("c-o1", BUB_OUT[1], size=28) + '</div>',
   panel=st.card("c-c1", "rule", "🔑 אחרי k מעברים, <b>k הגדולים</b> במקומם הסופי"))

SEL_ITEMS = [("start", SEL_START), ("after pass 1", SEL_LISTS[0]), ("after pass 2", SEL_LISTS[1])]
ex2 = Scene("ex2", "דוגמה: מיון בחירה", [
    P("עכשיו מיון בחירה, על הרשימה: שמונה, ארבע עשרה, חמש, תשע ושלוש.", do=show("s-code", "s-tb", "s0-s0")),
    P("במעבר הראשון מחפשים את הקטן ביותר מהאינדקס אפס והלאה, ושומרים את האינדקס שלו באֶם.",
      do=show("sc-m2", "sc-m4", "sc-m5")),
    P("הקטן הוא שלוש, באינדקס ארבע. מחליפים אותו עם התא הראשון.",
      do=hide("sc-m2", "sc-m4", "sc-m5") + show("sc-m6", "st-r0", "st-a0", "s0-s1") + hl("s0-r1", [0, 4], "s")),
    P("אחרי מעבר אחד התא הראשון הוא שלוש, והוא כבר לא יזוז.", do=hide("st-a0") + unhl("s0-r1", [0, 4], "s") + hl("s0-r1", [0], "h")),
    P("במעבר השני מחפשים מהאינדקס אחד והלאה. הקטן הוא חמש, באינדקס שניים.",
      do=show("sc-m4", "st-r1", "st-a1", "s0-s2") + hl("s0-r2", [1, 2], "s")),
    P("מחליפים אותו עם התא השני. עכשיו שני התאים הראשונים במקומם.",
      do=hide("sc-m4", "st-a1") + unhl("s0-r2", [1, 2], "s") + hl("s0-r2", [0, 1], "h") + show("s-c1", "s-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="s-code" class="h">{w_py.code("sc", SEL_SRC, size=24)}</div>'
         + f'<div id="s-tb">{lc.snap_rows("s0", SEL_ITEMS, size=30, label_w=230)}</div>'
         + w_py.table("st", ["i", "m", "lst after"], SEL_ROWS, size=24) + '</div>',
   panel=st.card("s-c1", "rule", "🔑 אחרי k מעברים, <b>k הקטנים</b> במקומם")
         + st.card("s-c2", "ex", "<b>m</b> הוא האינדקס של הקטן, לא הערך שלו"))

ex3 = Scene("ex3", "דוגמה: sorted מול sort", [
    P("בפייתון יש שתי דרכים למיין, ושתיהן שונות מאוד.", do=show("o-code")),
    P("סוֹרְטֶד מחזירה רשימה חדשה ממוינת, והמקור נשאר כמו שהיה.", do=show("oc-m1", "oc-m2", "o-o1")),
    P("סוֹרְט ממיינת את הרשימה במקום, ומחזירה נוֹן. לא רשימה.", do=hide("oc-m1", "oc-m2") + show("oc-m3", "oc-m4", "o-o2")),
    P("לכן השמה של התוצאה חזרה לאותו שם היא טעות נפוצה.", do=hide("oc-m3", "oc-m4") + show("t-code")),
    P("אחרי השורה השנייה אס הוא נוֹן, והרשימה אבדה.", do=show("tc-m1", "t-o1", "o-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="o-code" class="h">{w_py.code("oc", SO_SRC, size=26)}</div>'
         + lc.hbox([w_py.out("o-o1", SO_OUT[0], size=24), w_py.out("o-o2", SO_OUT[1], size=24)])
         + f'<div id="t-code" class="h">{w_py.code("tc", TR_SRC, size=26)}</div>' + w_py.out("t-o1", TR_OUT, size=26) + '</div>',
   panel=st.card("o-c1", "trap", f"⚠️ {m('s = s.sort()')} הופכת את s ל-<b>None</b>")
         + st.card("o-c2", "rule", f"🔑 {m('sorted(s)')}: חדשה, מקור לא משתנה. {m('s.sort()')}: במקום, מחזירה None"))
ex3.phrases[1].do = show("oc-m1", "oc-m2", "o-o1")
ex3.phrases[4].do = show("tc-m1", "t-o1", "o-c1", "o-c2")

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד? זה מיון בועות, אבל רק שני מעברים.", do=show("x-code")),
    P("שימו לב: בכל מעבר הלולאה הפנימית מתקצרת באחד. המעבר הראשון בודק חמישה זוגות.", do=show("xc-m2"),
      say="שימו לב: בכל מעבר הלולאה הפנימית מתקצרת באחד. המעבר הראשון בודק חמישה זוגות."),
    P("שמונה וחמש: מחליפים. שמונה ותשע: לא. תשע ושלוש, תשע ושש, תשע ושתיים: מחליפים.", do=hide("xc-m2", "x-code") + show("x-tb", "x-s0")),
    P("אחרי המעבר הראשון: חמש, שמונה, שלוש, שש, שתיים, תשע.", do=show("x-s1")),
    P("המעבר השני בודק ארבעה זוגות בלבד. חמש ושמונה: לא. שמונה ושלוש: מחליפים."),
    P("שמונה ושש, שמונה ושתיים: מחליפים. התוצאה: חמש, שלוש, שש, שתיים, שמונה, תשע.", do=show("x-s2", "x-o1")),
    P("אז זה מה שמודפס. הרשימה עוד לא ממוינת, אבל שני הגדולים כבר בסוף.", do=show("q-ok-ok", "q-x-one", "q-x-all", "q-x-sel"), hold=0.3),
    P("והמלכודות: לעצור אחרי מעבר אחד, למיין עד הסוף, או לבלבל עם מיון בחירה.", do=show("q-n-one", "q-n-all", "x-c1"), hold=0.5),
], stage='<div class="swap" style="--swap-h:640px;width:1000px">'
         + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=26)}</div>'
         + f'<div id="x-tb" class="h">{lc.snap_rows("x", EX_ITEMS, size=34, label_w=270)}{w_py.out("x-o1", EXAM_OUT, size=30)}</div></div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"one": "מעבר אחד", "all": "ממוין לגמרי"})
         + st.card("x-c1", "rule", "🔑 אחרי 2 מעברים: <b>2 הגדולים</b> בסוף, והשאר לא בהכרח ממוין"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: במיון בועות משווים שכנים, ואחרי k מעברים k הגדולים במקומם.", do=show("r-1")),
    P("במיון בחירה מוצאים את הקטן ומחליפים אותו למקום הבא, ואחרי k מעברים k הקטנים במקומם.", do=show("r-2")),
    P("כותבים את הרשימה מחדש אחרי כל החלפה, ולא רק בסוף המעבר.", do=show("r-3")),
    P("סוֹרְטֶד מחזירה רשימה חדשה. סוֹרְט משנה במקום ומחזירה נוֹן. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 בועות: אחרי k מעברים <b>k הגדולים</b> בסוף")
         + st.card("r-2", "rule", "🔑 בחירה: אחרי k מעברים <b>k הקטנים</b> בהתחלה")
         + st.card("r-3", "ex", "כותבים את הרשימה <b>אחרי כל החלפה</b>")
         + st.card("r-4", "trap", f"⚠️ {m('sorted')} מחזירה חדשה; {m('sort')} מחזירה None")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex1b, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("T06", "lists_complexity", "מיון: המצב אחרי k מעברים", SCENES, bank={})
