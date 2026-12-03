# -*- coding: utf-8 -*-
"""L03 · while: טבלת מעקב — video script (build: tools/video/vid.py L03).

Source: courses/loops/C03.js (goal: follow a while loop in a trace table, count how many times the body runs, compute the
final values). Syllabus week 5: the while loop, recognising a repeating pattern and its stop condition.
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (w_py.stem), bank={}.
Exam-style question (own): a = 2, b = 20, n = 0; while a < b: a = a + 3, b = b - 2, n += 1; print(a, b, n) -> 14 12 4.
Avoided on purpose: every question of the eight loops levels (C03: i <= 4 sum, n = 50 halved, x = 3 -> x * 2 + 1,
a = 1 / b = 10, n * 3 with break at 100) and the lesson's own example (i = 1, s = 0, i <= 3); also C04's i += 3 < 10,
i * 2 < 100 and the unindented i += 1.
Worked examples (own): even numbers up to 10 summed (i = 2, step 2) with the full trace table; x = 100 divided by 3 while
x > 10 with a print inside; a `while True` with break on a sum of squares (> 50).
Every output and trace-table row below comes from really executing the code (w_py.trace_table), asserted in the script.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_loops as wl
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
SUM_SRC = """i = 2
total = 0
while i <= 10:
    total += i
    i += 2
print(total, i)"""
w_py.check(SUM_SRC, "30 12")
SUM_NAMES = ["i", "total"]
INIT = {"i": "2", "total": "0"}
SUM_BA = wl.before_after(SUM_SRC, SUM_NAMES, 5, INIT)
assert len(SUM_BA) == 5 and [a["i"] for _, a in SUM_BA] == ["4", "6", "8", "10", "12"]
assert [a["total"] for _, a in SUM_BA] == ["2", "6", "12", "20", "30"]
SUM_ROWS = [[b["i"], str(eval(f"{b['i']} <= 10")), a["total"], a["i"]] for b, a in SUM_BA]
SUM_ROWS.append(["12", "False", "יוצאים", ""])
assert SUM_ROWS[-2][-1] == "12" and eval("12 <= 10") is False
SUM_HEAD = ["i", "i <= 10", "total", "new i"]

DIV_SRC = """x = 100
count = 0
while x > 10:
    x = x // 3
    count += 1
    print(x)
print(count)"""
DIV_OUT = w_py.check(DIV_SRC, "33\n11\n3\n3").split("\n")
DIV_BA = wl.before_after(DIV_SRC, ["x", "count"], 6, {"x": "100", "count": "0"})
assert [a["x"] for _, a in DIV_BA] == ["33", "11", "3"] and [a["count"] for _, a in DIV_BA] == ["1", "2", "3"]
DIV_ROWS = [[b["x"], str(eval(f"{b['x']} > 10")), a["x"], a["count"]] for b, a in DIV_BA]
DIV_ROWS.append(["3", "False", "יוצאים", ""])
DIV_HEAD = ["x", "x > 10", "new x", "count"]
assert 100 // 3 == 33 and 33 // 3 == 11 and 11 // 3 == 3

BRK_SRC = """total = 0
k = 1
while True:
    total += k * k
    if total > 50:
        break
    k += 1
print(k, total)"""
w_py.check(BRK_SRC, "5 55")
BRK_AFTER = wl.snaps(BRK_SRC, ["k", "total"], 4)
assert [s["total"] for s in BRK_AFTER] == ["1", "5", "14", "30", "55"] and [s["k"] for s in BRK_AFTER] == ["1", "2", "3", "4", "5"]
BRK_ROWS = [[s["k"], s["total"], str(eval(f"{s['total']} > 50"))] for s in BRK_AFTER]
assert [r[2] for r in BRK_ROWS] == ["False"] * 4 + ["True"]
BRK_HEAD = ["k", "total", "total > 50"]

# exam-style question (own, original)
EXAM_SRC = """a = 2
b = 20
n = 0
while a < b:
    a = a + 3
    b = b - 2
    n += 1
print(a, b, n)"""
EXAM_OUT = w_py.check(EXAM_SRC, "14 12 4")
EX_BA = wl.before_after(EXAM_SRC, ["a", "b", "n"], 7, {"a": "2", "b": "20", "n": "0"})
assert [(a["a"], a["b"], a["n"]) for _, a in EX_BA] == [("5", "18", "1"), ("8", "16", "2"), ("11", "14", "3"), ("14", "12", "4")]
EX_STATES = [{"a": "2", "b": "20", "n": "0"}] + [a for _, a in EX_BA]
EX_ROWS = [[t["a"], t["b"], t["n"], str(eval(f"{t['a']} < {t['b']}"))] for t in EX_STATES]
assert [r[3] for r in EX_ROWS] == ["True"] * 4 + ["False"]
OPTS = [("early", m("11 14 3")), ("ok", m(EXAM_OUT)), ("big", m("17 10 5")), ("n3", m("14 12 3"))]
for _, v in [("early", "11 14 3"), ("big", "17 10 5"), ("n3", "14 12 3")]:
    assert v != EXAM_OUT

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לעקוב אחרי לולאת while בטבלת מעקב."),
    P("נספור כמה פעמים רץ הגוף, ונחשב את ערכי המשתנים בסוף הלולאה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">L03 · תנאים ולולאות</div><h1>while: טבלת מעקב</h1>'
         '<p>לעקוב אחרי לולאת while בטבלה, לספור כמה פעמים הגוף רץ, ולחשב את ערכי המשתנים בסוף.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לפעמים צריך לעשות אותו דבר שוב ושוב, עד שמשהו משתנה. בשביל זה יש לולאה."),
    P("לולאת while בודקת תנאי. כל עוד התנאי אמת, היא מריצה את הגוף.", do=show("i-c1")),
    P("התנאי נבדק בתחילת כל סיבוב, ולא באמצע הגוף.", do=show("i-c2")),
    P("כשהתנאי שקר, יוצאים וממשיכים לשורה שאחרי הלולאה.", do=show("i-c3")),
    P("הדרך הבטוחה לעקוב: טבלה עם שורה לכל סיבוב, ועמודה לכל משתנה.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 {m('while')} תנאי: כל עוד התנאי אמת, מריצים את הגוף")
         + st.card("i-c2", "plain", "התנאי נבדק <b>בתחילת כל סיבוב</b>")
         + st.card("i-c3", "rule", "🔑 תנאי שקר: יוצאים מהלולאה")
         + st.card("i-c4", "ex", "<b>טבלת מעקב</b>: שורה לכל סיבוב, עמודה לכל משתנה")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: טבלת מעקב", [
    P("נסכם את המספרים הזוגיים עד עשר. אִיי מתחיל בשתיים, והסכום מתחיל באפס.", do=show("e1-code", "e1-m0", "e1-m1"),
      say="נסכם את המספרים הזוגיים עד עשר. אִי מתחיל בשתיים, והסכום מתחיל באפס."),
    P("סיבוב ראשון: שתיים קטן או שווה לעשר, ולכן נכנסים. הסכום נהיה שתיים, ואיי נהיה ארבע.",
      do=hide("e1-m0", "e1-m1") + show("e1-m2") + wl.step("e1t", 0)),
    P("סיבוב שני: ארבע בתנאי. הסכום שש, ואיי שש.", do=wl.step("e1t", 1)),
    P("סיבוב שלישי: הסכום שתים עשרה, ואיי שמונה.", do=wl.step("e1t", 2)),
    P("סיבוב רביעי: הסכום עשרים, ואיי עשר.", do=wl.step("e1t", 3)),
    P("סיבוב חמישי: עשר עדיין קטן או שווה לעשר, ולכן נכנסים. הסכום שלושים, ואיי שתים עשרה.", do=wl.step("e1t", 4)),
    P("עכשיו שתים עשרה לא קטן או שווה לעשר. התנאי שקר, ויוצאים.", do=wl.step("e1t", 5) + hide("e1-m2") + show("e1-m5")),
    P("הגוף רץ חמש פעמים. מודפס שלושים ושתים עשרה, כי איי הוא הערך הראשון שבו התנאי נכשל.",
      do=show("e1-o1", "e1-c1"), hold=0.5,
      say="הגוף רץ חמש פעמים. מודפס שלושים ושתים עשרה, כי אִי הוא הערך הראשון שבו התנאי נכשל."),
], stage='<div class="py-stack">' + f'<div id="e1-code" class="h">{w_py.code("e1", SUM_SRC, size=26)}</div>'
         + w_py.table("e1t", SUM_HEAD, SUM_ROWS, size=24) + w_py.out("e1-o1", "30 12", size=28) + '</div>',
   panel=st.card("e1-c1", "rule", "🔑 בסוף הלולאה המשתנה הוא <b>הערך הראשון</b> שבו התנאי נכשל"))

ex2 = Scene("ex2", "דוגמה: ספירת סיבובים", [
    P("עכשיו לולאה עם מונה, ועם הדפסה בתוך הגוף. איקס מתחיל במאה.", do=show("e2-code", "e2-m0", "e2-m1")),
    P("איקס גדול מעשר, ולכן נכנסים. מאה חלקי שלוש בחילוק שלם נותן שלושים ושלוש. המונה אחד, ומדפיסים שלושים ושלוש.",
      do=hide("e2-m0", "e2-m1") + show("e2-m2") + wl.step("e2t", 0) + show("e2-o1")),
    P("שלושים ושלוש גדול מעשר. עכשיו אחד עשר, המונה שתיים, ומדפיסים אחד עשר.", do=wl.step("e2t", 1) + show("e2-o2")),
    P("אחד עשר עדיין גדול מעשר, ולכן סיבוב שלישי: איקס נהיה שלוש, המונה שלוש, ומדפיסים שלוש.",
      do=wl.step("e2t", 2) + show("e2-o3")),
    P("שלוש לא גדול מעשר, ולכן יוצאים. השורה האחרונה מדפיסה את המונה: שלוש.",
      do=wl.step("e2t", 3) + hide("e2-m2") + show("e2-m6", "e2-o4")),
    P("שימו לב: מודפסים הערכים אחרי העדכון, ולכן הערך המקורי מאה לא מופיע.", do=show("e2-c1")),
    P("והלולאה רצה שלוש פעמים, כמו מספר המעברים בטבלה.", do=show("e2-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e2-code" class="h">{w_py.code("e2", DIV_SRC, size=26)}</div>'
         + w_py.table("e2t", DIV_HEAD, DIV_ROWS, size=24)
         + '<div style="display:flex;gap:16px">' + "".join(w_py.out(f"e2-o{k + 1}", DIV_OUT[k], size=26) for k in range(4)) + '</div></div>',
   panel=st.card("e2-c1", "trap", "⚠️ ההדפסה באה אחרי העדכון: מדפיסים את הערך <b>החדש</b>")
         + st.card("e2-c2", "rule", "🔑 מספר הסיבובים = מספר השורות שנכנסנו אליהן"))

ex3 = Scene("ex3", "דוגמה: break", [
    P("לפעמים הלולאה נראית כמו while True, והיציאה נעשית עם break באמצע הגוף.", do=show("e3-code")),
    P("בכל סיבוב מוסיפים לסכום את הריבוע של קֵיי, ובודקים אם עברנו חמישים.", do=show("e3-m3", "e3-m4"),
      say="בכל סיבוב מוסיפים לסכום את הריבוע של קֵי, ובודקים אם עברנו חמישים."),
    P("קֵיי אחד: הסכום אחד. קֵיי שתיים: הסכום חמש. קֵיי שלוש: ארבע עשרה. קֵיי ארבע: שלושים.",
      do=show("e3t-r0", "e3t-r1", "e3t-r2", "e3t-r3"),
      say="קֵי אחד: הסכום אחד. קֵי שתיים: הסכום חמש. קֵי שלוש: ארבע עשרה. קֵי ארבע: שלושים."),
    P("בכולם הסכום לא עבר חמישים, ולכן קֵיי גדל באחד וממשיכים.", do=hide("e3-m3", "e3-m4") + show("e3-m6"),
      say="בכולם הסכום לא עבר חמישים, ולכן קֵי גדל באחד וממשיכים."),
    P("קֵיי חמש: מוסיפים עשרים וחמש, והסכום חמישים וחמש. עכשיו התנאי אמת, וה-break יוצא מיד.",
      do=hide("e3-m6") + show("e3t-r4", "e3-x5") + show("e3-m4"),
      say="קֵי חמש: מוסיפים עשרים וחמש, והסכום חמישים וחמש. עכשיו התנאי אמת, והבְּרֵייק יוצא מיד."),
    P("קֵיי כבר לא גדל בסיבוב הזה. מודפס חמש וחמישים וחמש.", do=show("e3-o1", "e3-c1"), hold=0.5,
      say="קֵי כבר לא גדל בסיבוב הזה. מודפס חמש וחמישים וחמש."),
], stage='<div class="py-stack">' + f'<div id="e3-code" class="h">{w_py.code("e3", BRK_SRC, size=24)}</div>'
         + w_py.table("e3t", BRK_HEAD, BRK_ROWS, size=24) + w_py.out("e3-o1", "5 55", size=28) + '</div>',
   panel=st.card("e3-c1", "rule", "🔑 break יוצא <b>מיד</b>; מה שכבר בוצע בסיבוב נשאר"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("שני משתנים מתקרבים זה לזה: איי עולה בשלוש, וביי יורד בשתיים. לולאה רצה כל עוד איי קטן מביי.",
      do=show("xc-m3"), say="שני משתנים מתקרבים זה לזה: אֵיי עולה בשלוש, ובִּי יורד בשתיים. הלולאה רצה כל עוד אֵיי קטן מבִּי."),
    P("בטבלה: בהתחלה איי שתיים, ביי עשרים והמונה אפס. שתיים קטן מעשרים, ולכן נכנסים.",
      do=hide("xc-m3") + wl.step("xt", 0)),
    P("אחרי סיבוב ראשון: חמש, שמונה עשרה, ומונה אחד. עדיין קטן.", do=hide("xc-m3") + show("xc-m4") + wl.step("xt", 1)),
    P("אחרי השני: שמונה ושש עשרה. אחרי השלישי: אחד עשר וארבע עשרה, מונה שלוש.",
      do=wl.step("xt", 2) + show("xt-r3") + hide("xt-a2") + show("xt-a3")),
    P("אחד עשר קטן מארבע עשרה, ולכן יש עוד סיבוב: ארבע עשרה ושתים עשרה, והמונה ארבע.",
      do=wl.step("xt", 4) + hide("xt-a3")),
    P("עכשיו ארבע עשרה לא קטן משתים עשרה. התנאי שקר, יוצאים, ומודפס ארבע עשרה, שתים עשרה, ארבע.",
      do=show("x-o1")),
    P("אז התשובה: ארבע עשרה, שתים עשרה, ארבע.", do=show("q-ok-ok", "q-x-early", "q-x-big", "q-x-n3"), hold=0.3),
    P("והמלכודת: לעצור לפני הסיבוב האחרון. רק אחרי העדכון בודקים את התנאי, ולכן הערכים עוברים את הגבול.",
      do=show("q-n-early", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=24)}</div>'
         + w_py.table("xt", ["a", "b", "n", "a < b"], EX_ROWS, size=24) + w_py.out("x-o1", EXAM_OUT, size=28) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"early": "המלכודת"})
         + st.card("x-c2", "rule", "🔑 התנאי נבדק בתחילת הסיבוב, אחרי העדכון הקודם"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לולאת while מריצה את הגוף כל עוד התנאי אמת.", do=show("r-1")),
    P("התנאי נבדק בתחילת כל סיבוב, ובטבלת מעקב רושמים שורה לכל סיבוב.", do=show("r-2")),
    P("כשהתנאי נכשל יוצאים, והמשתנה הוא הערך הראשון שבו התנאי נכשל.", do=show("r-3")),
    P("ו-break יוצא מיד, גם באמצע הגוף. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", f"🔑 {m('while')}: כל עוד התנאי אמת, מריצים את הגוף")
         + st.card("r-2", "ex", "טבלת מעקב: <b>שורה לכל סיבוב</b>, עמודה לכל משתנה")
         + st.card("r-3", "trap", "⚠️ בסוף: הערך <b>הראשון</b> שבו התנאי נכשל")
         + st.card("r-4", "rule", f"🔑 {m('break')} יוצא מיד")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
wl.plain_subs(SCENES)
w_py.no_latin(SCENES)
VIDEO = Video("L03", "loops", "while: טבלת מעקב", SCENES, bank={})
