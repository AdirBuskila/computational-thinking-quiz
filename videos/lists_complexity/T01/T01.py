# -*- coding: utf-8 -*-
"""T01 · אינדקסים, חיתוך ושינוי רשימה — video script (build: tools/video/vid.py T01).

Source: courses/lists_complexity/C01.js (goal: compute what an index and a slice return, and what append / pop / insert /
remove do to a list). Syllabus week 9: lists and arrays.
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (w_py.stem), bank={}.
Exam-style question (own): a = [7, 3, 7, 1]; remove(7); x = a.pop(1); insert(1, x * 2); print(a, x) -> "[3, 14, 1] 7".
Avoided on purpose: every question of the eight lists_complexity levels (C01: [4, 8, 15, 16, 23, 42], [5..25] b = a[1:4],
a[3] on [1, 2, 3], [3, 1, 4] append/pop/insert(0, x + 5), append([3]) vs +, a[-2:] then b.append(60)), the lesson's own
example ([10, 20, 30, 40]) and the bank anchor SAMP-09-Q1 (a content twin of C01-Q1); the six boss items of C08.
Worked examples (own): a = [12, 7, 30, 5, 18] with a[1], a[-1], a[1:4], a[:2], a[-2:]; a slice past the end (fine) vs an
index past the end (IndexError); a = [6, 2, 9] with append / insert / pop() / pop(0) / remove, list after every line.
Every output, list state and error message below comes from really running the code (w_py.run / trace_table).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_lists_complexity as lc
from w_lists_complexity import hl, unhl
from w_py import m

# ---------------------------------------------------------------- ex1: index and slice
IDX_SRC = """a = [12, 7, 30, 5, 18]
print(a[1], a[-1])
print(a[1:4], a[:2], a[-2:])"""
IDX_OUT = w_py.check(IDX_SRC, "7 18\n[7, 30, 5] [12, 7] [5, 18]").split("\n")
A = [12, 7, 30, 5, 18]
assert (A[1], A[-1], A[1:4], A[:2], A[-2:]) == (7, 18, [7, 30, 5], [12, 7], [5, 18]) and len(A) == 5
SL = [str(A[1:4]), str(A[:2]), str(A[-2:])]
assert " ".join(SL) == IDX_OUT[1]


# ---------------------------------------------------------------- ex1b: slice past the end vs index past the end
EDGE_SRC = """a = [12, 7, 30, 5, 18]
print(a[2:99])
print(a[5])"""
p = w_py._py(EDGE_SRC)
assert p.stdout.strip() == "[30, 5, 18]" and p.returncode != 0
EDGE_ERR = [l for l in p.stderr.strip().splitlines() if l.strip()][-1]
assert EDGE_ERR == "IndexError: list index out of range"
EDGE_OUT = ["[30, 5, 18]", EDGE_ERR]

# ---------------------------------------------------------------- ex2: methods, the list after every line
M_SRC = """a = [6, 2, 9]
a.append(4)
a.insert(1, 8)
x = a.pop()
y = a.pop(0)
a.remove(9)
print(a, x, y)"""
M_OUT = w_py.check(M_SRC, "[8, 2] 4 6")
M_TR = w_py.trace_table(M_SRC, ["a", "x", "y"])
M_LINES = M_SRC.split("\n")
assert [ln for ln, _ in M_TR][:6] == [1, 2, 3, 4, 5, 6]
M_STATES = [r for _, r in M_TR][:6]            # state after each of the first six lines
import ast
M_LISTS = [ast.literal_eval(s["a"]) for s in M_STATES]
assert M_LISTS == [[6, 2, 9], [6, 2, 9, 4], [6, 8, 2, 9, 4], [6, 8, 2, 9], [8, 2, 9], [8, 2]]
assert M_STATES[3]["x"] == "4" and M_STATES[4]["y"] == "6"
M_ITEMS = []
for k, (ln, s) in enumerate([(i + 1, s) for i, s in enumerate(M_STATES)]):
    lab = M_LINES[k]
    if k == 3:
        lab += "   → " + s["x"]
    if k == 4:
        lab += "   → " + s["y"]
    M_ITEMS.append((lab, M_LISTS[k]))

# ---------------------------------------------------------------- exam-style question (own, original)
EXAM_SRC = """a = [7, 3, 7, 1]
a.remove(7)
x = a.pop(1)
a.insert(1, x * 2)
print(a, x)"""
EXAM_OUT = w_py.check(EXAM_SRC, "[3, 14, 1] 7")
E_TR = w_py.trace_table(EXAM_SRC, ["a", "x"])
E_LISTS = [ast.literal_eval(s["a"]) for _, s in E_TR[:4]]
assert E_LISTS == [[7, 3, 7, 1], [3, 7, 1], [3, 1], [3, 14, 1]] and E_TR[2][1]["x"] == "7"
E_LINES = EXAM_SRC.split("\n")
E_ITEMS = [(E_LINES[0], E_LISTS[0]), (E_LINES[1], E_LISTS[1]), (E_LINES[2] + "   → 7", E_LISTS[2]), (E_LINES[3], E_LISTS[3])]
# wrong answers = what a mis-tracing student really gets (each variant is executed)
V_ALL = w_py.run("""a = [7, 3, 7, 1]
while 7 in a:
    a.remove(7)
x = a.pop(1)
a.insert(1, x * 2)
print(a, x)""")                                              # thinks remove deletes every 7
V_LAST = w_py.run("""a = [7, 3, 7, 1]
del a[2]
x = a.pop(1)
a.insert(1, x * 2)
print(a, x)""")                                              # thinks it deletes the last 7
V_VAL = w_py.run("""a = [7, 3, 7, 1]
a.remove(7)
a.remove(1)
x = 1
a.insert(1, x * 2)
print(a, x)""")                                              # thinks pop(1) deletes the VALUE 1
assert (V_ALL, V_LAST, V_VAL) == ("[3, 2] 1", "[7, 6, 1] 3", "[3, 2, 7] 1")
assert len({EXAM_OUT, V_ALL, V_LAST, V_VAL}) == 4
OPTS = [("all", m(V_ALL)), ("ok", m(EXAM_OUT)), ("last", m(V_LAST)), ("val", m(V_VAL))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לקרוא רשימה: אינדקסים וחיתוכים."),
    P("נראה מה עושות הפעולות append, pop, insert ו-remove."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">T01 · רשימות וסיבוכיות</div><h1>אינדקסים, חיתוך ושינוי רשימה</h1>'
         '<p>לחשב מה מחזירים אינדקס וחיתוך, ומה עושים append, pop, insert ו-remove לרשימה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("רשימה היא שורה של תאים, ולכל תא יש מספר שנקרא אינדקס."),
    P("הראשון הוא אינדקס אפס, ולא אחד.", do=show("i-c1")),
    P("אינדקס שלילי סופר מהסוף: מינוס אחד הוא התא האחרון.", do=show("i-c2")),
    P("חיתוך לוקח קטע של הרשימה, בלי הקצה השני, ויוצר רשימה חדשה.", do=show("i-c3")),
    P("והפעולות על הרשימה משנות אותה במקום. לכן כותבים את הרשימה מחדש אחרי כל שורה.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 האינדקס הראשון הוא <b>0</b>, והאחרון הוא <b>len(a) - 1</b>")
         + st.card("i-c2", "rule", "🔑 אינדקס שלילי סופר מהסוף: <b>a[-1]</b> הוא האחרון")
         + st.card("i-c3", "ex", f"{m('a[i:j]')}: מאינדקס i ועד j, <b>בלי j</b>, רשימה חדשה")
         + st.card("i-c4", "trap", "⚠️ append, pop, insert ו-remove <b>משנות</b> את הרשימה עצמה")
         + '</div>', layout="full")


ex1 = Scene("ex1", "דוגמה: אינדקס וחיתוך", [
    P("הנה רשימה של חמישה מספרים. מתחת לכל תא האינדקס שלו, ובשורה האחרונה האינדקס השלילי.",
      do=show("e1-code", "e1-row")),
    P("אינדקס אחד הוא התא השני, שבו נמצא שבע.", do=hl("e1", [1])),
    P("אינדקס מינוס אחד הוא התא האחרון: שמונה עשרה.", do=unhl("e1", [1]) + hl("e1", [4]) + show("e1-o1")),
    P("עכשיו חיתוך: מאינדקס אחד ועד אינדקס ארבע, בלי ארבע עצמו.",
      do=unhl("e1", [4]) + hl("e1", [1, 2, 3]) + show("e1-k1")),
    P("שלושה תאים: שבע, שלושים, חמש.", do=show("e1-o2a")),
    P("בלי הקצה השמאלי החיתוך מתחיל מההתחלה: שני התאים הראשונים.",
      do=unhl("e1", [1, 2, 3]) + hl("e1", [0, 1]) + show("e1-o2b")),
    P("בלי הקצה הימני הוא נמשך עד הסוף. מינוס שתיים עד הסוף הם שני התאים האחרונים.",
      do=unhl("e1", [0, 1]) + hl("e1", [3, 4]) + show("e1-o2c", "e1-k2"), hold=0.4),
], stage='<div class="py-stack">' + f'<div id="e1-code" class="h">{w_py.code("e1c", IDX_SRC, size=28)}</div>'
         + f'<div id="e1-row" class="h">{lc.cells("e1", A, size=44, neg=True)}</div>'
         + w_py.out("e1-o1", IDX_OUT[0], size=30)
         + lc.hbox([w_py.out("e1-o2a", SL[0], size=30), w_py.out("e1-o2b", SL[1], size=30), w_py.out("e1-o2c", SL[2], size=30)])
         + '</div>',
   panel=st.card("e1-k1", "rule", "🔑 החיתוך <b>לא כולל</b> את האינדקס השני")
         + st.card("e1-k2", "ex", "החיתוך יוצר רשימה <b>חדשה</b>, והרשימה המקורית נשארת"))

ex1b = Scene("ex1b", "דוגמה: מחוץ לטווח", [
    P("מה קורה כשעוברים את סוף הרשימה? נבדוק על אותה רשימה.", do=show("e2-code")),
    P("חיתוך שהקצה שלו רחוק מדי לא נכשל. הוא פשוט לוקח את מה שנשאר.", do=show("e2-m1", "e2-o1")),
    P("מאינדקס שתיים ועד תשעים ותשע: שלושת האחרונים.", do=show("e2-c1")),
    P("אבל אינדקס בודד מחוץ לטווח הוא שגיאה. ברשימה של חמישה האינדקסים הם מאפס עד ארבע.",
      do=hide("e2-m1") + show("e2-m2", "e2-x2", "e2-o2")),
    P("זו שגיאה מסוג IndexError, והתוכנית נעצרת.", do=show("e2-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e2-code" class="h">{w_py.code("e2", EDGE_SRC, size=32)}</div>'
         + w_py.out("e2-o1", EDGE_OUT[0], size=30)
         + w_py.out("e2-o2", EDGE_OUT[1], size=30).replace('color', 'color') + '</div>',
   panel=st.card("e2-c1", "ex", "חיתוך שחורג מהסוף: <b>בסדר</b>")
         + st.card("e2-c2", "trap", "⚠️ אינדקס בודד חורג מהסוף: <b>שגיאה</b>"))

ex2 = Scene("ex2", "דוגמה: append, insert, pop, remove", [
    P("עכשיו נעקוב אחרי רשימה שורה אחרי שורה. ליד כל שורה הרשימה אחריה.", do=show("m-tb", "m-s0")),
    P("אפֵּנד מוסיפה איבר אחד בסוף: ארבע.", do=show("m-s1")),
    P("אינסרט עם אינדקס אחד ושמונה דוחפת את שמונה למקום השני, ואת השאר ימינה.", do=show("m-s2")),
    P("פּוֹפּ בלי אינדקס מוציאה את האחרון ומחזירה אותו: ארבע נכנס לאיקס.", do=show("m-s3")),
    P("פּוֹפּ עם אינדקס אפס מוציאה את הראשון: שש נכנס לוואי, והשאר זזים שמאלה.", do=show("m-s4")),
    P("רימוּב מוחקת ערך, לא אינדקס: תשע נמחק, בלי להחזיר כלום.", do=show("m-s5")),
    P("ההדפסה: הרשימה, ואחריה ארבע ושש.", do=show("m-o1"), hold=0.4),
], stage='<div class="py-stack">' + f'<div id="m-tb">{lc.snap_rows("m", M_ITEMS, size=32, label_w=360)}</div>'
         + w_py.out("m-o1", M_OUT, size=30) + '</div>',
   panel=st.card("m-c1", "rule", f"🔑 {m('pop()')} מחזירה את מה שהוציאה, {m('append')} לא מחזירה כלום")
         + st.card("m-c2", "trap", f"⚠️ {m('remove(x)')} מוחקת את <b>הערך</b> x, לא את האינדקס x"))
ex2.phrases[0].do = show("m-s0")
ex2.stage = ex2.stage.replace('<div id="m-tb">', '<div id="m-tb">')
ex2.phrases[5].do = show("m-s5", "m-c1")
ex2.phrases[6].do = show("m-o1", "m-c2")

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("שימו לב לשורה השנייה. רימוּב מוחקת ערך, ורק את המופע הראשון שלו.", do=show("xc-m1")),
    P("ברשימה יש שני שביעיות. נמחק הראשון, והרשימה היא שלוש, שבע, אחת.",
      do=hide("xc-m1") + show("x-tb", "x-s0", "x-s1")),
    P("פּוֹפּ עם אינדקס אחד מוציאה את התא השני, שהוא כבר שבע, ולא את שלוש.",
      do=show("xc-m2", "x-s2")),
    P("איקס הוא שבע. הרשימה נשארת שלוש, אחת.", do=hide("xc-m2")),
    P("עכשיו אינסרט מכניסה ארבע עשרה, שזה שבע כפול שתיים, במקום אינדקס אחד.",
      do=show("xc-m3", "x-s3")),
    P("אז הקוד מדפיס את הרשימה, ואחריה שבע.", do=hide("xc-m3") + show("x-o1", "q-ok-ok", "q-x-all", "q-x-last", "q-x-val"), hold=0.3),
    P("והמלכודת: לחשוב שרימוּב מוחקת את כל השביעיות, או את האחרונה. היא מוחקת את הראשונה בלבד.",
      do=show("q-n-all", "x-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=30)}</div>'
         + f'<div id="x-tb" class="h">{lc.snap_rows("x", E_ITEMS, size=28, label_w=330)}</div>'
         + w_py.out("x-o1", EXAM_OUT, size=30) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"all": "המלכודת"})
         + st.card("x-c1", "rule", f"🔑 {m('remove')} מוחקת את המופע <b>הראשון</b> בלבד"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: האינדקס הראשון הוא אפס, ומינוס אחד הוא האחרון.", do=show("r-1")),
    P("חיתוך לא כולל את הקצה השני, ויוצר רשימה חדשה.", do=show("r-2")),
    P("אינדקס בודד מחוץ לטווח הוא שגיאה, אבל חיתוך מחוץ לטווח הוא בסדר.", do=show("r-3")),
    P("ובשאלות על append, pop, insert ו-remove כותבים את הרשימה מחדש אחרי כל שורה. נתראה בשלב הבא.",
      do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 אינדקס <b>0</b> ראשון, אינדקס <b>-1</b> אחרון")
         + st.card("r-2", "rule", f"🔑 {m('a[i:j]')}: בלי j, רשימה חדשה")
         + st.card("r-3", "trap", "⚠️ אינדקס בודד חורג = שגיאה; חיתוך חורג = בסדר")
         + st.card("r-4", "ex", "כותבים את הרשימה <b>אחרי כל שורה</b>")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex1b, ex2, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("T01", "lists_complexity", "אינדקסים, חיתוך ושינוי רשימה", SCENES, bank={})
