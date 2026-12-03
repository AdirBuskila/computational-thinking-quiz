# -*- coding: utf-8 -*-
"""T04 · ספירת צעדים ו-O גדול — video script (build: tools/video/vid.py T04).

Source: courses/lists_complexity/C04.js (goal: count the steps of loops and recognise their time complexity). Syllabus week 10.
No real exam bank: the exam scene is an original "שאלה בסגנון מבחן", bank={}.
Exam-style question (own): work(n) = a nested n*n loop followed by a single n loop; "how many times does c += 1 run for
n = 10, and what is the complexity?" -> 110 and O(n^2).
Avoided on purpose: every question of the eight levels (C04: 4x3 nested, the inner range(i) with range(6), f(nums) with the
constant inner range(10), the doubling g(n), count_common with `in`), the lesson's count_steps(10)/(20) = 45/190 and the
bank anchor SAMP-10-Q3 (twin of range(i) nested); boss items SAMP-10-Q2 (count_pairs) and the rest of C08.
Worked examples (own): single(n), double(n) (n*n), tri(n) with the inner range(i), combo(n) (two loops plus a constant inner
loop), halves(n) (n = n // 2). Every step count shown was MEASURED: the code has a counter c incremented in the loop and
is executed by w_py.run for each n; the video never states a count it did not measure.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m


def measure(defn, fn, ns):
    """run `defn` (which defines fn with a counter c) for each n and return the printed counts as ints"""
    out = w_py.run(defn + "\nprint(" + ", ".join(f"{fn}({n})" for n in ns) + ")")
    return [int(x) for x in out.split()]


SINGLE = """def single(n):
    c = 0
    for i in range(n):
        c += 1
    return c"""
S_N = [5, 10, 20]
S_C = measure(SINGLE, "single", S_N)
assert S_C == [5, 10, 20]
S_SRC = SINGLE + "\n\nprint(single(5), single(10), single(20))"
w_py.check(S_SRC, "5 10 20")

DOUBLE = """def double(n):
    c = 0
    for i in range(n):
        for j in range(n):
            c += 1
    return c"""
D_N = [5, 10, 20]
D_C = measure(DOUBLE, "double", D_N)
assert D_C == [25, 100, 400] and D_C[1] == 4 * D_C[0] and D_C[2] == 4 * D_C[1]
D_SRC = DOUBLE + "\n\nprint(double(5), double(10), double(20))"
w_py.check(D_SRC, "25 100 400")

TRI = """def tri(n):
    c = 0
    for i in range(n):
        for j in range(i):
            c += 1
    return c"""
T_N = [8, 16, 32]
T_C = measure(TRI, "tri", T_N)
assert T_C == [28, 120, 496] and all(3.9 < T_C[k + 1] / T_C[k] < 4.4 for k in range(2))
T_SRC = TRI + "\n\nprint(tri(8), tri(16), tri(32))"
w_py.check(T_SRC, "28 120 496")

COMBO = """def combo(n):
    c = 0
    for i in range(n):
        c += 1
    for j in range(n):
        c += 1
    for k in range(n):
        for z in range(3):
            c += 1
    return c"""
C_N = [10, 20, 40]
C_C = measure(COMBO, "combo", C_N)
assert C_C == [50, 100, 200]
C_SRC = COMBO + "\n\nprint(combo(10), combo(20), combo(40))"
w_py.check(C_SRC, "50 100 200")

HALF = """def halves(n):
    c = 0
    while n > 1:
        n = n // 2
        c += 1
    return c"""
H_N = [8, 64, 1024]
H_C = measure(HALF, "halves", H_N)
assert H_C == [3, 6, 10]
H_SRC = HALF + "\n\nprint(halves(8), halves(64), halves(1024))"
w_py.check(H_SRC, "3 6 10")
assert w_py.run(HALF + "\nprint(halves(2048))") == "11"          # doubling n adds exactly one round


def rows(ns, cs):
    return [[str(n), str(c)] for n, c in zip(ns, cs)]


# ---------------------------------------------------------------- exam-style question (own, original)
EXAM_SRC = """def work(n):
    c = 0
    for i in range(n):
        for j in range(n):
            c += 1
    for k in range(n):
        c += 1
    return c

print(work(10))"""
EXAM_OUT = w_py.check(EXAM_SRC, "110")
V_CUBE = w_py.run("""def work(n):
    c = 0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                c += 1
    return c
print(work(10))""")                                   # multiplies the third loop too
V_LIN = w_py.run("""def work(n):
    c = 0
    for i in range(n):
        c += 1
    for k in range(n):
        c += 1
    return c
print(work(10))""")                                   # sees two plain loops
V_NOLAST = w_py.run("""def work(n):
    c = 0
    for i in range(n):
        for j in range(n):
            c += 1
    return c
print(work(10))""")                                   # forgets the last loop
assert (V_CUBE, V_LIN, V_NOLAST) == ("1000", "20", "100")
OPTS = [("cube", f"{m(V_CUBE)} ו-$O(n^3)$"), ("lin", f"{m(V_LIN)} ו-$O(n)$"),
        ("nolast", f"{m(V_NOLAST)} ו-$O(n^2)$"), ("ok", f"{m(EXAM_OUT)} ו-$O(n^2)$")]
assert len({o[1] for o in OPTS}) == 4
W = [int(w_py.run(EXAM_SRC.replace("work(10)", f"work({n})"))) for n in (10, 20, 40)]
assert W == [110, 420, 1640]                      # n*n + n

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לספור צעדים של לולאות."),
    P("נבין למה לולאה בתוך לולאה היא בריבוע, ונזהה את הסיבוכיות של קוד."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">T04 · רשימות וסיבוכיות</div><h1>ספירת צעדים ו-O גדול</h1>'
         '<p>לספור צעדים של לולאות ולזהות את סיבוכיות הזמן שלהן.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("סיבוכיות זמן מתארת איך מספר הצעדים גדל כשגודל הקלט גדל."),
    P("אנחנו לא מודדים שניות. אנחנו סופרים צעדים: כמה פעמים רצה שורה בתוך הלולאה.", do=show("i-c1")),
    P("לולאות בזו אחר זו מחברים. לולאה בתוך לולאה מכפילים.", do=show("i-c2")),
    P("ובסוף משאירים רק את האיבר הגדול ומוותרים על קבועים.", do=show("i-c3")),
    P("כדי לא לנחש, נוסיף לקוד מונה, ונריץ אותו עבור כמה ערכים של אן.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 סופרים <b>צעדים</b>, לא שניות")
         + st.card("i-c2", "rule", "🔑 לולאות <b>רצופות</b>: מחברים. <b>מקוננות</b>: מכפילים")
         + st.card("i-c3", "ex", "משאירים את האיבר הגדול: $3n+7$ הוא $O(n)$")
         + st.card("i-c4", "trap", f"⚠️ מוסיפים מונה {m('c += 1')} ובודקים עבור n, 2n, 4n")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: לולאה אחת", [
    P("נתחיל בלולאה אחת. הפונקציה מוסיפה אחד למונה בכל סיבוב.", do=show("s-code", "sc-m3")),
    P("עבור אן שווה חמש: חמישה צעדים.", do=show("st-r0", "st-a0")),
    P("עבור עשר: עשרה צעדים. עבור עשרים: עשרים.", do=hide("st-a0") + show("st-r1", "st-r2", "st-a2")),
    P("כש-אן גדל פי שניים, מספר הצעדים גדל פי שניים.", do=show("s-c1")),
    P("זה גידול ישר, ולכן הסיבוכיות היא $O(n)$.", do=hide("sc-m3", "st-a2") + show("s-o1", "s-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="s-code" class="h">{w_py.code("sc", S_SRC, size=24)}</div>'
         + w_py.table("st", ["n", "c"], rows(S_N, S_C), size=30) + w_py.out("s-o1", "5 10 20", size=28) + '</div>',
   panel=st.card("s-c1", "ex", "n × 2 &nbsp;→&nbsp; צעדים × 2")
         + st.card("s-c2", "rule", "🔑 לולאה אחת עד n: $O(n)$"))

ex2 = Scene("ex2", "דוגמה: לולאה בתוך לולאה", [
    P("עכשיו לולאה בתוך לולאה, ושתיהן עד אן.", do=show("d-code", "dc-m3")),
    P("לכל סיבוב של החיצונית, הפנימית רצה אן פעמים. עבור חמש: עשרים וחמישה.", do=show("dt-r0", "dt-a0")),
    P("עבור עשר: מאה. עבור עשרים: ארבע מאות.", do=hide("dt-a0") + show("dt-r1", "dt-r2", "dt-a2")),
    P("כש-אן גדל פי שניים, הצעדים גדלים פי ארבעה. זה אן כפול אן.", do=show("d-c1")),
    P("הסיבוכיות היא $O(n^2)$.", do=hide("dc-m3", "dt-a2") + show("d-o1", "d-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="d-code" class="h">{w_py.code("dc", D_SRC, size=24)}</div>'
         + w_py.table("dt", ["n", "c"], rows(D_N, D_C), size=30) + w_py.out("d-o1", "25 100 400", size=28) + '</div>',
   panel=st.card("d-c1", "ex", "n × 2 &nbsp;→&nbsp; צעדים × 4")
         + st.card("d-c2", "rule", "🔑 מקוננות עד n ועד n: $O(n^2)$"))

ex2b = Scene("ex2b", "דוגמה: פנימית עד i", [
    P("ומה אם הלולאה הפנימית רצה רק עד אי? בסיבוב מספר אי היא רצה אי פעמים.",
      do=show("t-code", "tc-m3"), say="ומה אם הלולאה הפנימית רצה רק עד אִי? בסיבוב מספר אִי היא רצה אִי פעמים."),
    P("הסכום הוא אפס, ועוד אחד, ועוד שתיים, וכן הלאה עד אן פחות אחד.", do=show("tt-r0", "tt-a0")),
    P("עבור שמונה מקבלים עשרים ושמונה. עבור שש עשרה: מאה ועשרים.", do=hide("tt-a0") + show("tt-r1", "tt-a1")),
    P("ועבור שלושים ושתיים: ארבע מאות תשעים ושש.", do=hide("tt-a1") + show("tt-r2", "tt-a2")),
    P("שוב, כשאן מוכפל, הצעדים גדלים בערך פי ארבעה. זה חצי מאן בריבוע, ולכן עדיין $O(n^2)$.",
      do=hide("tc-m3", "tt-a2") + show("t-o1", "t-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="t-code" class="h">{w_py.code("tc", T_SRC, size=24)}</div>'
         + w_py.table("tt", ["n", "c"], rows(T_N, T_C), size=30) + w_py.out("t-o1", "28 120 496", size=28) + '</div>',
   panel=st.card("t-c1", "rule", "🔑 פנימית עד i: <b>חצי</b> מ-n², וקבוע לא משנה: $O(n^2)$"))

ex3 = Scene("ex3", "דוגמה: חיבור וקבוע", [
    P("שלוש לולאות: שתיים רצופות, ושלישית עם לולאה פנימית של שלושה סיבובים בלבד.", do=show("c-code", "cc-m3")),
    P("בסך הכול אן ועוד אן ועוד שלוש פעמים אן. עבור עשר מקבלים חמישים.", do=show("ct-r0", "ct-a0")),
    P("עבור עשרים: מאה. עבור ארבעים: מאתיים. הכפלה בשניים מכפילה את הצעדים בשניים.", do=hide("ct-a0") + show("ct-r1", "ct-r2", "ct-a2")),
    P("חמש פעמים אן הוא עדיין $O(n)$. חיבור וקבוע לא משנים את הסוג.", do=hide("cc-m3", "ct-a2") + show("c-o1", "c-c1"), hold=0.4),
], stage='<div class="py-stack">' + f'<div id="c-code" class="h">{w_py.code("cc", C_SRC, size=22)}</div>'
         + w_py.table("ct", ["n", "c"], rows(C_N, C_C), size=28) + w_py.out("c-o1", "50 100 200", size=26) + '</div>',
   panel=st.card("c-c1", "rule", "🔑 5n הוא $O(n)$; קבוע לא משנה"))

ex3b = Scene("ex3b", "דוגמה: חצייה", [
    P("ולולאה שמחצה את אן בכל סיבוב היא סוג אחר. שמונה: שלושה סיבובים.", do=show("h-code", "ht-r0", "ht-a0")),
    P("שישים וארבע: שישה. אלף עשרים וארבע: עשרה סיבובים בלבד.", do=hide("ht-a0") + show("ht-r1", "ht-r2", "ht-a2")),
    P("כל הכפלה של אן מוסיפה סיבוב אחד בלבד, ולכן הסיבוכיות היא $O(\\log n)$.",
      do=hide("ht-a2") + show("h-o1", "h-c1"), say="כל הכפלה של אן מוסיפה סיבוב אחד בלבד, ולכן הסיבוכיות היא או גדול של לוג אן.", hold=0.5),
], stage='<div class="py-stack">' + f'<div id="h-code" class="h">{w_py.code("hc", H_SRC, size=24)}</div>'
         + w_py.table("ht", ["n", "c"], rows(H_N, H_C), size=30) + w_py.out("h-o1", "3 6 10", size=28) + '</div>',
   panel=st.card("h-c1", "ex", "n × 2 &nbsp;→&nbsp; צעד <b>אחד</b> נוסף: $O(\\log n)$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: כמה פעמים תרוץ השורה c פלוס שווה אחת עבור עשר, ומה הסיבוכיות?", do=show("x-code")),
    P("הלולאה הראשונה מקוננת: עשר פעמים עשר, מאה צעדים.", do=show("xc-m3", "xc-m4")),
    P("אחריה לולאה רגילה נוספת, עוד עשרה צעדים.", do=hide("xc-m3", "xc-m4") + show("xc-m5", "xc-m6")),
    P("הלולאות רצופות, ולכן מחברים: מאה ועשר.", do=hide("xc-m5", "xc-m6") + show("x-o1")),
    P("עבור אן גדול, אן בריבוע ועוד אן הוא אן בריבוע ועוד קצת. משאירים את הגדול: $O(n^2)$.",
      do=show("q-ok-ok", "q-x-cube", "q-x-lin", "q-x-nolast"), hold=0.3),
    P("והמלכודות: להכפיל גם את הלולאה השלישית, או לשכוח אותה.", do=show("q-n-cube", "q-n-nolast", "x-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=26)}</div>'
         + w_py.out("x-o1", EXAM_OUT, size=34) + '</div>',
   panel=w_py.stem("כמה פעמים תרוץ השורה <code>c += 1</code> עבור n = 10, ומהי הסיבוכיות?")
         + st.options("q", OPTS, notes={"cube": "הכפלה", "nolast": "חסרה לולאה"})
         + st.card("x-c1", "rule", "🔑 רצופות: <b>מחברים</b>; מקוננות: <b>מכפילים</b>"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: סופרים צעדים, כלומר כמה פעמים רצה השורה שבתוך הלולאה.", do=show("r-1")),
    P("לולאות רצופות מחברים, מקוננות מכפילים, ומשאירים את האיבר הגדול.", do=show("r-2")),
    P("פנימית עד אִי עדיין בריבוע, ולולאה קבועה בפנים היא רק קבוע.", do=show("r-3")),
    P("ולולאה שמחצה את אן בכל סיבוב היא לוגריתמית. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 סופרים <b>צעדים</b> עם מונה")
         + st.card("r-2", "rule", "🔑 רצופות <b>+</b>, מקוננות <b>×</b>, האיבר הגדול מנצח")
         + st.card("r-3", "ex", "פנימית עד i: $O(n^2)$; קבוע בפנים: $O(n)$")
         + st.card("r-4", "ex", "חצייה בכל סיבוב: $O(\\log n)$")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex2b, ex3, ex3b, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("T04", "lists_complexity", "ספירת צעדים ו-O גדול", SCENES, bank={})
