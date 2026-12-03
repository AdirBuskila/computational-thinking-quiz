# -*- coding: utf-8 -*-
"""T07 · השוואת פתרונות: זמן מול זיכרון — video script (build: tools/video/vid.py T07).

Source: courses/lists_complexity/C07.js (goal: compare two solutions by running time and extra memory, and find from which
n one solution is better). Syllabus week 10: time vs memory. No real exam bank: the exam scene is an original
"שאלה בסגנון מבחן", bank={}.
Exam-style question (own): A takes n*n steps, B takes 8n + 20; `n = 1; while n * n <= 8 * n + 20: n += 1; print(n)` -> 11
(at n = 10 both take 100 steps: not yet slower).
Avoided on purpose: every question of the eight levels (C07: 20n + 100 vs n*n, prefix sums, rev_new / rev_in_place, pair_checks(50),
duplicates via sorted on [5,3,8,3], has_dup_sorted), the lesson's examples (duplicate check table, 50n vs n*n), the bank anchor
SAMP-10-Q14 (the three duplicate-detection solutions) and the boss item SAMP-10-Q15 (100n vs n*n). So no duplicate-finding
and no reversal appear here.
Worked examples (own): fib_list (a list of all values: extra memory grows with n) vs fib_two (two variables); count_a (scan
for every query) vs count_b (a 100-cell lookup table): steps measured for several n, and the first n where A needs more steps
than B (n = 12) found from the measured numbers.
Every step count and memory size shown is MEASURED by running instrumented versions (w_py.run), never claimed.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m

# ---------------------------------------------------------------- ex1: extra memory, fib with a list vs two variables
FL = """def fib_list(n):
    f = [0, 1]
    for i in range(2, n + 1):
        f.append(f[i - 1] + f[i - 2])
    return f[n]"""
F2 = """def fib_two(n):
    a, b = 0, 1
    for i in range(n):
        a, b = b, a + b
    return a"""
F_SRC = FL + "\n\n" + F2 + "\n\nprint(fib_list(30), fib_two(30))"
F_OUT = w_py.check(F_SRC, "832040 832040")
# instrumented versions: same loops, plus a step counter and the size of the extra storage
FL_I = """def fib_list(n):
    f = [0, 1]
    steps = 0
    for i in range(2, n + 1):
        f.append(f[i - 1] + f[i - 2])
        steps += 1
    return f[n], steps, len(f)"""
F2_I = """def fib_two(n):
    a, b = 0, 1
    steps = 0
    for i in range(n):
        a, b = b, a + b
        steps += 1
    return a, steps, 2"""
FN = [10, 100, 1000]
F_ROWS = []
for n in FN:
    ra = w_py.run(FL_I + chr(10) + F2_I + chr(10) + f"print(fib_list({n}), fib_two({n}))")
    (va, sa, ma), (vb, sb, mb) = eval("(" + ra.replace(") (", "), (") + ")")
    assert va == vb
    F_ROWS.append([str(n), str(sa), str(ma), str(sb), str(mb)])
assert F_ROWS == [["10", "9", "11", "10", "2"], ["100", "99", "101", "100", "2"], ["1000", "999", "1001", "1000", "2"]]

# ---------------------------------------------------------------- ex2/ex3: two solutions to "how many queries are in the data"
CA = """def count_a(data, queries):
    steps = 0
    found = 0
    for q in queries:
        for x in data:
            steps += 1
            if x == q:
                found += 1
                break
    return found, steps"""
CB = """def count_b(data, queries):
    steps = 0
    table = [False] * 100
    steps += 100
    for x in data:
        table[x] = True
        steps += 1
    found = 0
    for q in queries:
        steps += 1
        if table[q]:
            found += 1
    return found, steps"""
DRV = "def worst(n):\n    return [2 * i for i in range(n)], [2 * i + 1 for i in range(n)]\n"
N_LIST = [5, 10, 11, 12, 20, 50]
RES = {}
for n in N_LIST:
    out = w_py.run(CA + "\n" + CB + "\n" + DRV + f"d, q = worst({n})\nprint(count_a(d, q), count_b(d, q))")
    (fa, sa), (fb, sb) = eval("(" + out.replace(") (", "), (") + ")")
    assert fa == fb == 0
    RES[n] = (sa, sb)
assert RES == {5: (25, 110), 10: (100, 120), 11: (121, 122), 12: (144, 124), 20: (400, 140), 50: (2500, 200)}
FIRST = next(n for n in range(1, 60) if (lambda r: r[0] > r[1])(
    eval("(" + w_py.run(CA + "\n" + CB + "\n" + DRV + f"d, q = worst({n})\nprint(count_a(d, q)[1], count_b(d, q)[1])").replace(" ", ",") + ")")))
assert FIRST == 12
A_ROWS = [[str(n), str(RES[n][0])] for n in (5, 10, 20)]
B_ROWS = [[str(n), str(RES[n][1])] for n in (5, 10, 20)]
X_ROWS = [[str(n), str(RES[n][0]), str(RES[n][1]), "A" if RES[n][0] < RES[n][1] else "B" if RES[n][0] > RES[n][1] else "="] for n in (10, 11, 12, 20)]
assert [r[3] for r in X_ROWS] == ["A", "A", "B", "B"]
assert RES[10][0] < RES[10][1]

# ---------------------------------------------------------------- exam-style question (own, original)
EXAM_SRC = """n = 1
while n * n <= 8 * n + 20:
    n += 1
print(n)"""
EXAM_OUT = w_py.check(EXAM_SRC, "11")
assert 10 * 10 == 8 * 10 + 20 and 11 * 11 > 8 * 11 + 20
V_LT = w_py.run("n = 1\nwhile n * n < 8 * n + 20:\n    n += 1\nprint(n)")            # stops at the tie
V_NO20 = w_py.run("n = 1\nwhile n * n <= 8 * n:\n    n += 1\nprint(n)")              # forgets the +20
V_SQ = w_py.run("n = 1\nwhile n * n <= 8 * n + 20:\n    n += 1\nprint(n * n)")        # prints the steps, not n
assert (V_LT, V_NO20, V_SQ) == ("10", "9", "121")
OPTS = [("lt", m(V_LT)), ("no20", m(V_NO20)), ("sq", m(V_SQ)), ("ok", m(EXAM_OUT))]
E_ROWS = [[str(n), str(n * n), str(8 * n + 20)] for n in (9, 10, 11)]
assert [r[1:] for r in E_ROWS] == [["81", "92"], ["100", "100"], ["121", "108"]]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נשווה בין שני פתרונות לאותה בעיה."),
    P("נבדוק כמה זמן הם לוקחים, וכמה זיכרון נוסף הם צריכים, ונמצא מאיזה אן אחד עדיף."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">T07 · רשימות וסיבוכיות</div><h1>השוואת פתרונות: זמן מול זיכרון</h1>'
         '<p>להשוות שני פתרונות לפי זמן ריצה וזיכרון נוסף, ולמצוא מאיזה n פתרון אחד עדיף.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לאותה בעיה יש לרוב כמה פתרונות. משווים אותם בשני מדדים.", do=show("i-c1")),
    P("הראשון הוא זמן: כמה צעדים, כפונקציה של אן.", do=show("i-c2")),
    P("השני הוא זיכרון נוסף: כמה מקום הפתרון צריך מעבר לקלט.", do=show("i-c3")),
    P("לפעמים אפשר להרוויח זמן על חשבון זיכרון. והפתרון הטוב יותר בקלט גדול לא תמיד טוב יותר בקלט קטן.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 שני מדדים: <b>זמן</b> ו<b>זיכרון נוסף</b>")
         + st.card("i-c2", "ex", "זמן: מספר הצעדים כתלות ב-$n$")
         + st.card("i-c3", "ex", "זיכרון נוסף: $O(1)$ אם עובדים במקום, $O(n)$ אם בונים רשימה באורך $n$")
         + st.card("i-c4", "trap", "⚠️ בקלט קטן משווים את <b>מספרי הצעדים עצמם</b>")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: זיכרון נוסף", [
    P("שתי פונקציות מחשבות את אותו מספר: הראשונה שומרת רשימה של כל הערכים עד אן.", do=show("f-code1")),
    P("השנייה שומרת רק שני משתנים, ומעדכנת אותם בכל סיבוב.", do=show("f-code2")),
    P("מדדנו את שתיהן. עבור עשר: תשעה ועשרה צעדים. שתיהן לינאריות בזמן.", do=show("ft-r0")),
    P("אבל הרשימה גדלה לאחד עשר תאים, והשני המשתנים נשארים שניים.", do=show("f-c1")),
    P("עבור אלף: כמעט אלף צעדים בשתיהן, אבל אלף ותא אחד בזיכרון מול שניים.", do=show("ft-r1", "ft-r2")),
    P("אותו זמן, אבל הראשונה צריכה $O(n)$ זיכרון נוסף, והשנייה $O(1)$.", do=show("f-c2"), hold=0.5),
], stage='<div class="py-stack">'
         + '<div style="display:flex;gap:30px;align-items:flex-start;justify-content:center">'
         + f'<div id="f-code1" class="h">{w_py.code("fc1", FL, size=22)}</div>'
         + f'<div id="f-code2" class="h">{w_py.code("fc2", F2, size=22)}</div></div>'
         + w_py.table("ft", ["n", "steps A", "cells A", "steps B", "cells B"], F_ROWS, size=26) + '</div>',
   panel=st.card("f-c1", "ex", "A: רשימה של <b>n+1</b> תאים &nbsp; B: <b>2</b> משתנים")
         + st.card("f-c2", "rule", "🔑 זמן זהה, זיכרון נוסף: $O(n)$ מול $O(1)$"))

ex2 = Scene("ex2", "דוגמה: פתרון א", [
    P("עכשיו בעיה אחרת: כמה מתוך אן שאלות נמצאות ברשימת נתונים. פתרון א סורק את כל הנתונים לכל שאלה.",
      do=show("a-code", "ac-m5")),
    P("נבדוק את המקרה הגרוע, שבו אף שאלה לא נמצאת, ולכן כל סריקה מלאה.", do=show("at-r0")),
    P("עבור חמש: עשרים וחמישה צעדים. עבור עשר: מאה. עבור עשרים: ארבע מאות.", do=show("at-r1", "at-r2")),
    P("אן סריקות של אן איברים: $O(n^2)$ זמן, וכמעט בלי זיכרון נוסף.", do=show("a-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="a-code" class="h">{w_py.code("ac", CA, size=22)}</div>'
         + w_py.table("at", ["n", "steps A"], A_ROWS, size=28) + '</div>',
   panel=st.card("a-c1", "rule", "🔑 א: $O(n^2)$ זמן, $O(1)$ זיכרון נוסף"))

ex3 = Scene("ex3", "דוגמה: פתרון ב", [
    P("פתרון ב משתמש בטבלה של מאה תאים, כי כל הערכים קטנים ממאה.", do=show("b-code", "bc-m2", "bc-m3")),
    P("קודם מסמנים בטבלה כל ערך שבנתונים: אן צעדים. אחר כך כל שאלה היא בדיקה אחת בטבלה.",
      do=hide("bc-m2", "bc-m3") + show("bc-m5", "bc-m9")),
    P("עבור חמש: מאה ועשרה צעדים. עבור עשר: מאה ועשרים. עבור עשרים: מאה וארבעים.", do=show("bt-r0", "bt-r1", "bt-r2")),
    P("הזמן הוא מאה ועוד פעמיים אן, כלומר $O(n)$. המחיר: מאה תאים של זיכרון נוסף.", do=show("b-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="b-code" class="h">{w_py.code("bc", CB, size=22)}</div>'
         + w_py.table("bt", ["n", "steps B"], B_ROWS, size=28) + '</div>',
   panel=st.card("b-c1", "rule", "🔑 ב: $O(n)$ זמן, אבל <b>100 תאים</b> זיכרון נוסף"))

ex4 = Scene("ex4", "דוגמה: מאיזה n?", [
    P("מי מהם מהיר יותר? נשווה את מספרי הצעדים שמדדנו, ולא רק את הסיבוכיות.", do=show("y-tb")),
    P("עבור עשר: א צריך מאה צעדים, ב מאה ועשרים. א עדיין מהיר יותר.", do=show("yt-r0")),
    P("עבור אחד עשר: מאה עשרים ואחד מול מאה עשרים ושניים. עדיין א, בהפרש של צעד אחד.", do=show("yt-r1")),
    P("עבור שנים עשר: מאה ארבעים וארבעה מול מאה עשרים וארבעה. כאן ב כבר מהיר יותר.", do=show("yt-r2", "yt-a2")),
    P("ועבור עשרים הפער גדל. אז מהערך שנים עשר ואילך, פתרון ב עדיף בזמן.", do=show("yt-r3", "y-c1")),
    P("בקלט קטן א זול יותר, ובקלט גדול ב עדיף, ומשלמים על כך בזיכרון.", do=show("y-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="y-tb" class="h">{w_py.table("yt", ["n", "steps A", "steps B", "fewer"], X_ROWS, size=30, hidden=True)}</div>' + '</div>',
   panel=st.card("y-c1", "rule", "🔑 מ-<b>n = 12</b> פתרון ב צריך פחות צעדים")
         + st.card("y-c2", "trap", "⚠️ בקלט קטן הקבוע של ב (100 צעדי הכנה) מכביד"))
ex4.stage = ex4.stage.replace('<div id="y-tb" class="h">', '<div id="y-tb" class="h">')

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: פתרון א מבצע אן בריבוע צעדים, ופתרון ב מבצע שמונה אן ועוד עשרים.", do=show("x-code")),
    P("הקוד מחפש את אן הקטן שבו א מבצע יותר צעדים מב. הלולאה ממשיכה כל עוד א לא איטי יותר.",
      do=show("xc-m1")),
    P("עבור תשע: שמונים ואחד מול תשעים ושניים. א עדיין לא איטי יותר, ולכן ממשיכים.", do=show("xt-r0", "xt-a0")),
    P("עבור עשר: מאה מול מאה. הם שווים. התנאי קטן או שווה, ולכן ממשיכים גם כאן.", do=hide("xt-a0") + show("xt-r1", "xt-a1")),
    P("עבור אחד עשר: מאה עשרים ואחד מול מאה ושמונה. כאן א איטי יותר, התנאי שקר, והלולאה נעצרת.", do=hide("xt-a1") + show("xt-r2", "xt-a2")),
    P("אז מודפס אחד עשר.", do=show("x-o1", "q-ok-ok", "q-x-lt", "q-x-no20", "q-x-sq"), hold=0.3),
    P("והמלכודת: בשוויון עדיין אף פתרון לא איטי מהשני. צריך את הערך הראשון שבו א באמת איטי יותר.",
      do=show("q-n-lt", "x-c3"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=30)}</div>'
         + w_py.table("xt", ["n", "n*n", "8*n+20"], E_ROWS, size=28) + w_py.out("x-o1", EXAM_OUT, size=30) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"lt": "השוויון", "sq": "צעדים, לא n"})
         + st.card("x-c3", "trap", "⚠️ בשוויון א <b>לא</b> איטי יותר מב"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: משווים פתרונות בזמן, כלומר צעדים, ובזיכרון נוסף.", do=show("r-1")),
    P("פתרון שעובד במקום צריך זיכרון קבוע. פתרון שבונה רשימה צריך זיכרון לינארי.", do=show("r-2")),
    P("אפשר להרוויח זמן על חשבון זיכרון, כמו בטבלה של מאה תאים.", do=show("r-3")),
    P("ובקלט קטן משווים את מספרי הצעדים עצמם כדי למצוא מאיזה אן אחד עדיף. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 שני מדדים: <b>זמן</b> ו<b>זיכרון נוסף</b>")
         + st.card("r-2", "ex", "במקום: $O(1)$. רשימה חדשה: $O(n)$")
         + st.card("r-3", "ex", "זמן אפשר לקנות ב<b>זיכרון</b>")
         + st.card("r-4", "trap", "⚠️ בקלט קטן משווים <b>מספרים</b>, לא רק סיבוכיות")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("T07", "lists_complexity", "השוואת פתרונות: זמן מול זיכרון", SCENES, bank={})
