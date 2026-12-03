# -*- coding: utf-8 -*-
"""T02 · מעבר על רשימה ווקטורים — video script (build: tools/video/vid.py T02).

Source: courses/lists_complexity/C02.js (goal: know when a loop changes a list and when not; dot product and vector add).
Syllabus week 9: lists, vectors. No real exam bank: the exam scene is an original "שאלה בסגנון מבחן", bank={}.
Exam-style question (own): w = [4, 1, 6]; `for x in w: x = x * 2`; then `for i in range(len(w)): w[i] = w[i] + i`; print(w) -> [4, 2, 8].
Avoided on purpose: every question of the eight levels (C02: x += 1 on [2, 5, 8], u=[2,0,-1] v=[3,5,4], the vec_add
fill-blank (so no append-based vec_add here), remove inside a for on [1,3,3,5], sum/max/index on [4,9,2,9]), the lesson's
examples (nums=[1,2,3] doubling, u=[1,2,3] v=[4,0,-1]), the bank anchor SAMP-09-Q6 (twin of the doubling example) and the
six boss items of C08 (so no deletion-in-a-loop here; it appears only in T08 with its own data).
Worked examples (own): temps = [21, 19, 24] with `for t in temps` (copy) vs `for i in range(len(temps))` (changes the list);
dot product of u=[3,1,2], v=[2,5,-4] with a trace table; vector add into res = [0] * len(u) vs the concatenation u + v.
Every output and trace row comes from really running the code (w_py.run / trace_table).
"""
from vid import P, Scene, Video, show, hide
import ast
import stage as st
import w_py
import w_lists_complexity as lc
from w_lists_complexity import hl, unhl
from w_py import m

# ---------------------------------------------------------------- ex1: value loop does not change the list
V_SRC = """temps = [21, 19, 24]
for t in temps:
    t = t - 1
print(temps)"""
V_OUT = w_py.check(V_SRC, "[21, 19, 24]")
V_TR = [s for ln, s in w_py.trace_table(V_SRC, ["t", "temps"]) if ln == 3]
assert [s["t"] for s in V_TR] == ["20", "18", "23"] and all(s["temps"] == "[21, 19, 24]" for s in V_TR)
V_ROWS = [[s["t"], s["temps"]] for s in V_TR]

I_SRC = """temps = [21, 19, 24]
for i in range(len(temps)):
    temps[i] = temps[i] - 1
print(temps)"""
I_OUT = w_py.check(I_SRC, "[20, 18, 23]")
I_TR = [s for ln, s in w_py.trace_table(I_SRC, ["i", "temps"]) if ln == 3]
assert [s["temps"] for s in I_TR] == ["[20, 19, 24]", "[20, 18, 24]", "[20, 18, 23]"] and [s["i"] for s in I_TR] == ["0", "1", "2"]
I_ROWS = [[s["i"], s["temps"]] for s in I_TR]
T0 = [21, 19, 24]

# ---------------------------------------------------------------- ex2: dot product
D_SRC = """u = [3, 1, 2]
v = [2, 5, -4]
s = 0
for i in range(len(u)):
    s += u[i] * v[i]
print(s)"""
D_OUT = w_py.check(D_SRC, "3")
D_TR = [x for ln, x in w_py.trace_table(D_SRC, ["i", "s"]) if ln == 5]
U, V = [3, 1, 2], [2, 5, -4]
D_ROWS = [[x["i"], str(U[int(x["i"])]), str(V[int(x["i"])]), str(U[int(x["i"])] * V[int(x["i"])]), x["s"]] for x in D_TR]
assert [r[3] for r in D_ROWS] == ["6", "5", "-8"] and [r[4] for r in D_ROWS] == ["6", "11", "3"]

# ---------------------------------------------------------------- ex3: vector add vs concatenation
A_SRC = """u = [2, 4, 6]
v = [1, 3, -2]
res = [0] * len(u)
for i in range(len(u)):
    res[i] = u[i] + v[i]
print(res)
print(u + v)"""
A_OUT = w_py.check(A_SRC, "[3, 7, 4]\n[2, 4, 6, 1, 3, -2]").split("\n")
A_TR = [x for ln, x in w_py.trace_table(A_SRC, ["i", "res"]) if ln == 5]
A_RES = [ast.literal_eval(x["res"]) for x in A_TR]
assert A_RES == [[3, 0, 0], [3, 7, 0], [3, 7, 4]]

# ---------------------------------------------------------------- exam-style question (own, original)
EXAM_SRC = """w = [4, 1, 6]
for x in w:
    x = x * 2
for i in range(len(w)):
    w[i] = w[i] + i
print(w)"""
EXAM_OUT = w_py.check(EXAM_SRC, "[4, 2, 8]")
E_TR = [(x["i"], x["w"]) for ln, x in w_py.trace_table(EXAM_SRC, ["i", "w"]) if ln == 5]
assert E_TR == [("0", "[4, 1, 6]"), ("1", "[4, 2, 6]"), ("2", "[4, 2, 8]")]
V_BOTH = w_py.run("""w = [4, 1, 6]
for i in range(len(w)):
    w[i] = w[i] * 2
for i in range(len(w)):
    w[i] = w[i] + i
print(w)""")                                       # thinks the first loop changes the list
V_NONE = w_py.run("""w = [4, 1, 6]
for x in w:
    x = x * 2
print(w)""")                                       # thinks neither loop changes it
V_FIRST = w_py.run("""w = [4, 1, 6]
for i in range(len(w)):
    w[i] = w[i] * 2
print(w)""")                                       # thinks only the first loop changes it
assert (V_BOTH, V_NONE, V_FIRST) == ("[8, 3, 14]", "[4, 1, 6]", "[8, 2, 12]")
assert len({EXAM_OUT, V_BOTH, V_NONE, V_FIRST}) == 4
OPTS = [("both", m(V_BOTH)), ("none", m(V_NONE)), ("ok", m(EXAM_OUT)), ("first", m(V_FIRST))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מתי לולאה משנה רשימה, ומתי היא לא משנה."),
    P("ונחשב מכפלה סקלרית וחיבור של וקטורים."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">T02 · רשימות וסיבוכיות</div><h1>מעבר על רשימה ווקטורים</h1>'
         '<p>לדעת מתי לולאה משנה רשימה ומתי לא, ולחשב מכפלה סקלרית וחיבור וקטורים.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("יש שתי דרכים לעבור על רשימה."),
    P("בלולאה שעוברת על הערכים, המשתנה מקבל עותק של הערך. השמה אליו לא נוגעת ברשימה.", do=show("i-c1")),
    P("בלולאה שעוברת על האינדקסים, אפשר לכתוב ישירות לתא, והרשימה משתנה.", do=show("i-c2")),
    P("וקטור הוא רשימה של מספרים. מכפלה סקלרית וחיבור וקטורים מחשבים איבר מול איבר.", do=show("i-c3")),
    P("ושימו לב: פלוס בין שתי רשימות הוא שרשור, לא חיבור וקטורים.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 {m('for x in a')}: x הוא <b>עותק</b>, ההשמה לא משנה את הרשימה")
         + st.card("i-c2", "rule", f"🔑 {m('for i in range(len(a))')}: {m('a[i] = ...')} <b>משנה</b> את הרשימה")
         + st.card("i-c3", "ex", "וקטור: רשימה של מספרים; פעולות <b>איבר מול איבר</b>")
         + st.card("i-c4", "trap", f"⚠️ {m('u + v')} על רשימות הוא <b>שרשור</b>")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: מעבר על ערכים", [
    P("נתחיל ברשימה של שלוש טמפרטורות, ולולאה שמורידה מכל אחת מעלה אחת.", do=show("v-code", "v-row")),
    P("בסיבוב הראשון טי הוא העותק של התא הראשון: עשרים ואחד.", do=show("vc-m1") + hl("v", [0])),
    P("השורה הבאה משנה את טי: עשרים. אבל התא ברשימה נשאר עשרים ואחד.",
      do=hide("vc-m1") + show("vc-m2", "vt-r0", "vt-a0")),
    P("בסיבוב השני אותו דבר: טי נהיה שמונה עשרה, והרשימה לא זזה.",
      do=unhl("v", [0]) + hl("v", [1]) + hide("vt-a0") + show("vt-r1", "vt-a1")),
    P("ובשלישי טי הוא עשרים ושלוש, והרשימה עדיין אותה רשימה.",
      do=unhl("v", [1]) + hl("v", [2]) + hide("vt-a1") + show("vt-r2", "vt-a2")),
    P("ההדפסה מראה את הרשימה המקורית, בלי שום שינוי.", do=hide("vc-m2", "vt-a2") + unhl("v", [2]) + show("v-o1", "v-k1"), hold=0.4),
], stage='<div class="py-stack">' + f'<div id="v-code" class="h">{w_py.code("vc", V_SRC, size=30)}</div>'
         + f'<div id="v-row" class="h">{lc.cells("v", T0, size=40, idx=False)}</div>'
         + w_py.table("vt", ["t", "temps"], V_ROWS, size=28) + w_py.out("v-o1", V_OUT, size=30) + '</div>',
   panel=st.card("v-k1", "trap", "⚠️ השמה ל-<b>t</b> משנה רק את t, לא את התא"))

ex1b = Scene("ex1b", "דוגמה: מעבר על אינדקסים", [
    P("עכשיו אותה משימה, אבל עם אינדקסים. הלולאה רצה על אפס, אחת ושתיים.", do=show("j-code", "j-row")),
    P("בכל סיבוב כותבים ישירות לתא: טמפרטורות באינדקס אי, פחות אחת.",
      say="בכל סיבוב כותבים ישירות לתא: טֶמְפֶּרָטוּרוֹת באינדקס אִי, פחות אחת.", do=show("ic-m2")),
    P("באינדקס אפס התא נהיה עשרים.", do=hl("j", [0]) + show("it-r0", "it-a0")),
    P("באינדקס אחד: שמונה עשרה.", do=unhl("j", [0]) + hl("j", [1]) + hide("it-a0") + show("it-r1", "it-a1")),
    P("ובאינדקס שתיים: עשרים ושלוש.", do=unhl("j", [1]) + hl("j", [2]) + hide("it-a1") + show("it-r2", "it-a2")),
    P("הפעם הרשימה באמת השתנתה, כי כתבנו לתאים עצמם.", do=hide("ic-m2", "it-a2") + unhl("j", [2]) + show("j-o1", "j-k1"), hold=0.4),
], stage='<div class="py-stack">' + f'<div id="j-code" class="h">{w_py.code("ic", I_SRC, size=30)}</div>'
         + f'<div id="j-row" class="h">{lc.cells("j", T0, size=40, idx=True)}</div>'
         + w_py.table("it", ["i", "temps"], I_ROWS, size=28) + w_py.out("j-o1", I_OUT, size=30) + '</div>',
   panel=st.card("j-k1", "rule", "🔑 רוצים <b>לשנות</b> את הרשימה? עוברים על אינדקסים"))

ex2 = Scene("ex2", "דוגמה: מכפלה סקלרית", [
    P("מכפלה סקלרית: מכפילים איבר מול איבר, ומחברים. הנה שני וקטורים באורך שלוש.", do=show("d-code")),
    P("הסכום מתחיל באפס, והלולאה עוברת על האינדקסים.", do=show("dc-m2", "dc-m3")),
    P("באינדקס אפס: שלוש כפול שתיים, שש. הסכום שש.", do=hide("dc-m2", "dc-m3") + show("dc-m4", "dt-r0", "dt-a0")),
    P("באינדקס אחד: אחת כפול חמש, חמש. הסכום אחד עשר.", do=hide("dt-a0") + show("dt-r1", "dt-a1")),
    P("באינדקס שתיים: שתיים כפול מינוס ארבע, מינוס שמונה. הסכום שלוש.", do=hide("dt-a1") + show("dt-r2", "dt-a2")),
    P("מודפס שלוש. מכפלה סקלרית היא מספר אחד, לא וקטור.", do=hide("dc-m4", "dt-a2") + show("d-o1", "d-c1"), hold=0.4),
], stage='<div class="py-stack">' + f'<div id="d-code" class="h">{w_py.code("dc", D_SRC, size=28)}</div>'
         + w_py.table("dt", ["i", "u[i]", "v[i]", "u[i]*v[i]", "s"], D_ROWS, size=28) + w_py.out("d-o1", D_OUT, size=30) + '</div>',
   panel=st.card("d-c1", "rule", "🔑 מכפלה סקלרית: <b>סכום</b> של המכפלות איבר מול איבר"))

ex3 = Scene("ex3", "דוגמה: חיבור וקטורים", [
    P("חיבור וקטורים נעשה איבר מול איבר, ותוצאתו וקטור באותו אורך. נבנה אותו ברשימה של אפסים.",
      do=show("a-code")),
    P("באינדקס אפס: שתיים ועוד אחת, שלוש.", do=show("ac-m4", "a-s0")),
    P("באינדקס אחד: ארבע ועוד שלוש, שבע.", do=show("a-s1")),
    P("ובאינדקס שתיים: שש ועוד מינוס שתיים, ארבע.", do=show("a-s2")),
    P("הוקטור המחובר הוא שלוש, שבע, ארבע.", do=hide("ac-m4") + show("a-o1")),
    P("אבל פלוס בין הרשימות עצמן מצרף אותן לרשימה אחת ארוכה, בת שישה איברים.", do=show("a-o2", "a-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="a-code" class="h">{w_py.code("ac", A_SRC, size=24)}</div>'
         + lc.snap_rows("a", [(f"i = {k}:  res =", A_RES[k]) for k in range(3)], size=32, label_w=250)
         + lc.hbox([w_py.out("a-o1", A_OUT[0], size=28), w_py.out("a-o2", A_OUT[1], size=28)]) + '</div>',
   panel=st.card("a-c1", "trap", f"⚠️ {m('u + v')} = שרשור (6 איברים), לא וקטור של 3"))
assert [2 + 1, 4 + 3, 6 + -2] == A_RES[2]

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("יש כאן שתי לולאות על אותה רשימה. נבדוק מה כל אחת עושה.", do=show("xc-m1")),
    P("הראשונה עוברת על הערכים. אקס מקבל עותק, ולכן הכפלה בשתיים לא משנה את הרשימה.",
      do=hide("xc-m1") + show("xc-m2")),
    P("אחריה הרשימה עדיין ארבע, אחת, שש.", do=hide("xc-m2") + show("xt-h")),
    P("השנייה עוברת על אינדקסים, ולכן כן משנה: כל תא גדל באינדקס שלו.", do=show("xc-m4")),
    P("אפס לא משנה את ארבע. אחת ועוד אחת, שתיים. שש ועוד שתיים, שמונה.",
      do=show("xt-r0", "xt-r1", "xt-r2")),
    P("אז הקוד מדפיס ארבע, שתיים, שמונה.", do=hide("xc-m4") + show("x-o1", "q-ok-ok", "q-x-both", "q-x-none", "q-x-first"), hold=0.3),
    P("והמלכודת: לחשוב שהלולאה הראשונה הכפילה את הרשימה. היא שינתה רק עותקים.",
      do=show("q-n-both", "x-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=28)}</div>'
         + f'<div id="xt-h" class="h" style="direction:ltr">{w_py.out("x-o0", "[4, 1, 6]", size=26, hidden=False)}</div>'
         + w_py.table("xt", ["i", "w"], [list(r) for r in E_TR], size=28) + w_py.out("x-o1", EXAM_OUT, size=30) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"both": "המלכודת"})
         + st.card("x-c1", "rule", "🔑 רק השמה לתא <b>w[i]</b> משנה את הרשימה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בלולאה על ערכים, המשתנה הוא עותק, והרשימה לא משתנה.", do=show("r-1")),
    P("כדי לשנות רשימה עוברים על אינדקסים וכותבים לתא.", do=show("r-2")),
    P("מכפלה סקלרית היא סכום המכפלות איבר מול איבר. חיבור וקטורים הוא איבר מול איבר.", do=show("r-3")),
    P("ופלוס בין רשימות הוא שרשור. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", f"🔑 {m('for x in a')}: x הוא <b>עותק</b>")
         + st.card("r-2", "rule", f"🔑 {m('a[i] = ...')} משנה את הרשימה")
         + st.card("r-3", "ex", "מכפלה סקלרית = <b>סכום</b> המכפלות איבר מול איבר")
         + st.card("r-4", "trap", f"⚠️ {m('u + v')} הוא שרשור")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex1b, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("T02", "lists_complexity", "מעבר על רשימה ווקטורים", SCENES, bank={})
