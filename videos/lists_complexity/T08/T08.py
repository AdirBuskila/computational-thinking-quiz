# -*- coding: utf-8 -*-
"""T08 · אתגר הרשימות והסיבוכיות — boss video (build: tools/video/vid.py T08).

Source: courses/lists_complexity/C08.js (boss: aliasing and copies, deleting inside a loop, complexity, binary search, sort,
time vs memory). A walkthrough of THREE original exam-style questions (bank={}): none is a quiz/boss item of the course (the six
C08 bank questions are never solved here) and none repeats the exam question of T01-T07.
  Q1 aliasing + shallow copy through a function: add_all(b, [3]) on [1, 2] with b = a and c = a[:]  -> "[1, 2, 3] [1, 2, 4]".
  Q2 deleting inside a for loop: negatives removed from [-3, -1, 4, -2, 5] -> "[-1, 4, 5]" (the -1 is skipped).
  Q3 complexity of a loop that hides another loop: t += max(nums) inside `for x in nums` -> O(n^2), element visits MEASURED
     with an instrumented list subclass (110, 420, 1640 for n = 10, 20, 40) and 2n visits for the fixed version.
Binary search and sorting are covered by the rule cards of the idea scene and by T05 / T06 (their exam questions are not repeated).
Avoided on purpose: every question of the eight lists_complexity levels and the six bank questions of C08 (SAMP-09-Q13 grid.copy,
SAMP-09-Q7 deleting evens from [2, 4, 5, 6], SAMP-10-Q2 count_pairs, SAMP-10-Q10, SAMP-10-Q12, SAMP-10-Q15), plus the anchors
SAMP-09-Q14 (function that rebinds lst), SAMP-10-Q8 (rounds counter) and SAMP-10-Q5 (count_max with two loops).
Every output, list state and measured count comes from really running the code.
"""
from vid import P, Scene, Video, show, hide
import ast
import stage as st
import w_py
import w_lists_complexity as lc
from w_py import m

# ---------------------------------------------------------------- Q1
Q1_SRC = """def add_all(dst, src):
    for x in src:
        dst.append(x)

a = [1, 2]
b = a
c = a[:]
add_all(b, [3])
c.append(4)
print(a, c)"""
Q1_OUT = w_py.check(Q1_SRC, "[1, 2, 3] [1, 2, 4]")
Q1_HEAD = Q1_SRC.split("\n\n")[0]
V1_NOFUNC = w_py.run(Q1_HEAD + "\n\na = [1, 2]\nb = a\nc = a[:]\nc.append(4)\nprint(a, c)")              # thinks the function changes nothing
V1_ALIAS = w_py.run(Q1_HEAD + "\n\na = [1, 2]\nb = a\nc = a\nadd_all(b, [3])\nc.append(4)\nprint(a, c)")  # thinks a[:] is an alias
V1_LATE = w_py.run(Q1_HEAD + "\n\na = [1, 2]\nb = a\nadd_all(b, [3])\nc = a[:]\nc.append(4)\nprint(a, c)")  # copies after the call
assert (V1_NOFUNC, V1_ALIAS, V1_LATE) == ("[1, 2] [1, 2, 4]", "[1, 2, 3, 4] [1, 2, 3, 4]", "[1, 2, 3] [1, 2, 3, 4]")
assert len({Q1_OUT, V1_NOFUNC, V1_ALIAS, V1_LATE}) == 4
Q1_OPTS = [("nof", m(V1_NOFUNC)), ("ali", m(V1_ALIAS)), ("late", m(V1_LATE)), ("ok", m(Q1_OUT))]
assert w_py.run(Q1_HEAD + "\na = [1, 2]\nb = a\nc = a[:]\nprint(a is b, a is c)") == "True False"

# ---------------------------------------------------------------- Q2
Q2_SRC = """vals = [-3, -1, 4, -2, 5]
for x in vals:
    if x < 0:
        vals.remove(x)
print(vals)"""
Q2_OUT = w_py.check(Q2_SRC, "[-1, 4, 5]")
Q2_BEFORE = lc.at_line(Q2_SRC, 3, ["x", "vals"])
Q2_FINAL = Q2_OUT
Q2_ROWS = []
for k, s in enumerate(Q2_BEFORE):
    after = Q2_BEFORE[k + 1]["vals"] if k + 1 < len(Q2_BEFORE) else Q2_FINAL
    Q2_ROWS.append([str(k), s["x"], after])
assert Q2_ROWS == [["0", "-3", "[-1, 4, -2, 5]"], ["1", "4", "[-1, 4, -2, 5]"], ["2", "-2", "[-1, 4, 5]"]]
V2_ALL = w_py.run("vals = [-3, -1, 4, -2, 5]\nvals = [x for x in vals if x >= 0]\nprint(vals)")
V2_ONE = w_py.run("vals = [-3, -1, 4, -2, 5]\nfor x in vals:\n    if x < 0:\n        vals.remove(x)\n        break\nprint(vals)")
V2_NONE = w_py.run("vals = [-3, -1, 4, -2, 5]\nprint(vals)")
assert (V2_ALL, V2_ONE, V2_NONE) == ("[4, 5]", "[-1, 4, -2, 5]", "[-3, -1, 4, -2, 5]")
assert len({Q2_OUT, V2_ALL, V2_ONE, V2_NONE}) == 4
Q2_OPTS = [("all", m(V2_ALL)), ("one", m(V2_ONE)), ("ok", m(Q2_OUT)), ("none", m(V2_NONE))]

# ---------------------------------------------------------------- Q3
Q3_SRC = """def rank_sum(nums):
    t = 0
    for x in nums:
        t += max(nums)
    return t"""
FIX_SRC = """def rank_sum2(nums):
    top = max(nums)
    t = 0
    for x in nums:
        t += top
    return t"""
COUNTED = """class Counted(list):
    visits = 0
    def __iter__(self):
        for e in list.__iter__(self):
            Counted.visits += 1
            yield e
def visits(fn, n):
    Counted.visits = 0
    fn(Counted(range(n)))
    return Counted.visits
"""
QN = [10, 20, 40]
out = w_py.run(Q3_SRC + "\n" + FIX_SRC + "\n" + COUNTED + "\n".join(
    f"print(visits(rank_sum, {n}), visits(rank_sum2, {n}))" for n in QN))
Q3_V = [tuple(int(v) for v in line.split()) for line in out.split("\n")]
assert Q3_V == [(110, 20), (420, 40), (1640, 80)]
assert w_py.run(Q3_SRC + "\n" + FIX_SRC + "\nprint(rank_sum([3, 9, 4]), rank_sum2([3, 9, 4]))") == "27 27"
Q3_ROWS = [[str(n), str(a), str(b)] for n, (a, b) in zip(QN, Q3_V)]
Q3_OPTS = [("lin", "$O(n)$"), ("one", "$O(1)$"), ("ok", "$O(n^2)$"), ("nlogn", "$O(n \\log n)$")]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה אתגר הסיום של הקורס. נפתור שלוש שאלות בסגנון מבחן."),
    P("אחת על כינוי והעתקה, אחת על מחיקה בתוך לולאה, ואחת על סיבוכיות."),
    P("בכל שאלה קודם כותבים לעצמנו את הכלל, ורק אחר כך מחשבים.", hold=0.4),
], stage='<div class="kicker">T08 · רשימות וסיבוכיות</div><h1>אתגר הרשימות והסיבוכיות</h1>'
         '<p>שאלות בגודל מבחן על כינוי והעתקה, מחיקה בלולאה, סיבוכיות, חיפוש בינארי ומיון.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לפני כל שאלה נזכיר לעצמנו את הכללים. בהשמה של רשימה לשם אחר מקבלים כינוי, ולא עותק.", do=show("i-c1")),
    P("מחיקה מרשימה בזמן מעבר עליה גורמת לדילוג על האיבר שאחרי המחוק.", do=show("i-c2")),
    P("לולאות מקוננות מכפילים, וגם פעולה כמו מקס בתוך לולאה היא לולאה סמויה.", do=show("i-c3")),
    P("בחיפוש בינארי כותבים טבלה של לו, האי ומיד. במיון, כותבים את הרשימה אחרי כל מעבר.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 {m('b = a')}: כינוי. עותק: {m('a[:]')} או {m('a.copy()')}")
         + st.card("i-c2", "trap", "⚠️ מחיקה בתוך <b>for</b>: האיבר הבא מדולג")
         + st.card("i-c3", "rule", "🔑 מקוננות <b>×</b>; פעולה על כל הרשימה בתוך לולאה: <b>לולאה סמויה</b>")
         + st.card("i-c4", "ex", "בינארי: טבלת <b>lo, hi, mid</b>. מיון: רשימה <b>אחרי כל מעבר</b>")
         + '</div>', layout="full")

q1 = Scene("q1", "שאלה 1", [
    P("שאלה ראשונה: מה ידפיס הקוד?", do=show("a-code")),
    P("בי מקבל כינוי לרשימה של אי. סי מקבל חיתוך מלא, ולכן עותק.", do=show("ac-m5", "ac-m6"),
      say="בִּי מקבל כינוי לרשימה של אֵיי. סִי מקבל חיתוך מלא, ולכן עותק."),
    P("נצייר את הזיכרון. אי ובי הם שני שמות לאותה רשימה, וסי הוא רשימה נפרדת.",
      do=hide("ac-m5", "ac-m6", "a-code") + show("a-mem", "a1-n-a", "a1-n-b", "a2-n-c"),
      say="נצייר את הזיכרון. אֵיי וּבִּי הם שני שמות לאותה רשימה, וסִי הוא רשימה נפרדת."),
    P("הפונקציה מקבלת את בי, ולכן דיסט הוא אותה רשימה. אפֵּנד לתוכה משנה גם את אי.",
      do=hide("a1-v0") + show("a1-v1"),
      say="הפונקציה מקבלת את בִּי, ולכן דִּיסְט הוא אותה רשימה. אַפֶּנְד לתוכה משנה גם את אֵיי."),
    P("אפֵּנד של ארבע על סי משנה רק את העותק.", do=hide("a2-v0") + show("a2-v1")),
    P("אז אי היא אחת, שתיים, שלוש, וסי היא אחת, שתיים, ארבע.", do=show("o1-ok-ok", "o1-x-nof", "o1-x-ali", "o1-x-late"), hold=0.3),
    P("והמלכודות: לחשוב שחיתוך הוא כינוי, או שהפונקציה לא משנה את מה שקיבלה.", do=show("o1-n-nof", "o1-n-ali", "a-c1"), hold=0.5),
], stage='<div class="swap" style="--swap-h:560px;width:900px">'
         + f'<div id="a-code" class="h">{w_py.code("ac", Q1_SRC, size=26)}</div>'
         + f'<div id="a-mem" class="h">' + lc.hbox([lc.memcard("a1", "obj 1", [["1", "2"], ["1", "2", "3"]], ["a", "b"], size=40),
                                                    lc.memcard("a2", "obj 2", [["1", "2"], ["1", "2", "4"]], ["c"], size=40)], gap=70)
         + w_py.out("a-o1", Q1_OUT, size=34) + '</div></div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("o1", Q1_OPTS, notes={"ali": "חיתוך הוא עותק", "nof": "הפונקציה משנה"})
         + st.card("a-c1", "rule", "🔑 פרמטר רשימה = <b>אותה</b> רשימה; חיתוך = <b>חדשה</b>"))
q1.phrases[5].do = show("a-o1", "o1-ok-ok", "o1-x-nof", "o1-x-ali", "o1-x-late")

q2 = Scene("q2", "שאלה 2", [
    P("שאלה שנייה: מה ידפיס הקוד? הכוונה למחוק את כל השליליים.", do=show("d-code")),
    P("הלולאה עוברת לפי אינדקס פנימי, ובכל סיבוב האיבר הוא זה שנמצא באינדקס הנוכחי.", do=show("dc-m1")),
    P("אינדקס אפס: מינוס שלוש. הוא שלילי, ולכן נמחק. הרשימה מתקצרת, והשאר זזים שמאלה.",
      do=hide("dc-m1") + show("dc-m3", "dt-r0", "dt-a0")),
    P("אינדקס אחד: עכשיו שם נמצא ארבע, כי מינוס אחד זז לאינדקס אפס. הוא דולג, בלי בדיקה.",
      do=hide("dt-a0") + show("dt-r1", "dt-a1")),
    P("אינדקס שתיים: מינוס שתיים, נמחק. הרשימה: מינוס אחד, ארבע, חמש.", do=hide("dt-a1") + show("dt-r2", "dt-a2")),
    P("אינדקס שלוש כבר חורג מהאורך, והלולאה נגמרת. מינוס אחד נשאר ברשימה.",
      do=hide("dt-a2", "dc-m3") + show("d-o1", "o2-ok-ok", "o2-x-all", "o2-x-one", "o2-x-none"), hold=0.3),
    P("והמלכודת: לחשוב שכל השליליים נמחקו. האיבר שבא מיד אחרי מחיקה מדולג.", do=show("o2-n-all", "d-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="d-code" class="h">{w_py.code("dc", Q2_SRC, size=28)}</div>'
         + w_py.table("dt", ["index", "x", "vals after"], Q2_ROWS, size=28) + w_py.out("d-o1", Q2_OUT, size=30) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("o2", Q2_OPTS, notes={"all": "הכול נמחק?"})
         + st.card("d-c1", "trap", "⚠️ אחרי מחיקה האיבר הבא <b>מדולג</b>"))

q3 = Scene("q3", "שאלה 3", [
    P("שאלה שלישית: מהי סיבוכיות הזמן של הפונקציה, כשאן הוא אורך הרשימה?", do=show("h-code")),
    P("בקוד רואים לולאה אחת בלבד, ולכן מתפתים לענות אן.", do=show("hc-m2")),
    P("אבל בתוך הלולאה יש מקס, והיא עוברת על כל הרשימה בכל סיבוב. זו לולאה סמויה.", do=hide("hc-m2") + show("hc-m3")),
    P("מדדנו כמה איברים נקראים. עבור עשרה: מאה ועשרה. עבור עשרים: ארבע מאות ועשרים.", do=show("ht-r0", "ht-r1")),
    P("עבור ארבעים: אלף שש מאות וארבעים. הכפלת אן מכפילה את הצעדים בערך פי ארבעה.", do=show("ht-r2")),
    P("אז הסיבוכיות היא $O(n^2)$.", do=hide("hc-m3") + show("o3-ok-ok", "o3-x-lin", "o3-x-one", "o3-x-nlogn"), hold=0.3),
    P("אם מחשבים את המקס פעם אחת מחוץ ללולאה, מקבלים בדיוק פי שניים אן, כלומר אן.", do=show("h-fix", "ht-c2")),
    P("והמלכודת: לספור רק את הלולאות שרואים בעיניים.", do=show("o3-n-lin", "h-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="h-code" class="h">{w_py.code("hc", Q3_SRC, size=28)}</div>'
         + w_py.table("ht", ["n", "visits", "visits (fixed)"], Q3_ROWS, size=28)
         + f'<div id="h-fix" class="h">{w_py.code("hf", FIX_SRC, size=22)}</div></div>',
   panel=w_py.stem("מהי סיבוכיות הזמן, כש-<code>n = len(nums)</code>?") + st.options("o3", Q3_OPTS, notes={"lin": "לולאה סמויה"})
         + st.card("h-c1", "trap", f"⚠️ {m('max(nums)')} בתוך לולאה היא לולאה נוספת")
         + st.card("ht-c2", "rule", "🔑 מחוץ ללולאה: $2n$ קריאות, $O(n)$"))
q3.phrases[6].do = show("h-fix", "ht-c2")

recap = Scene("recap", "סיכום", [
    P("לסיכום: השמה של שם לשם היא כינוי. עותק יוצרים בחיתוך מלא, בליסט או בקופי.", do=show("rc-1"),
      say="לסיכום: השמה של שם לשם היא כינוי. עותק יוצרים בחיתוך מלא, בְּלִיסְט או בְּקוֹפִּי."),
    P("מחיקה בזמן מעבר מדלגת על האיבר הבא.", do=show("rc-2")),
    P("בסיבוכיות סופרים גם לולאות סמויות. בחיפוש כותבים טבלה של לו, האי ומיד, ובמיון רשימה אחרי כל מעבר.", do=show("rc-3")),
    P("סיימתם את הקורס. כל הכבוד!", do=show("rc-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("rc-1", "rule", "🔑 כינוי ≠ עותק; פרמטר רשימה = אותה רשימה")
         + st.card("rc-2", "trap", "⚠️ מחיקה בלולאה: <b>דילוג</b> על האיבר הבא")
         + st.card("rc-3", "ex", "<b>לולאות סמויות</b>, טבלת lo/hi/mid, רשימה אחרי כל מעבר")
         + st.card("rc-4", "rule", "🔑 כותבים את <b>הכלל</b> לפני שמחשבים")
         + '</div>', layout="full")

SCENES = [title, idea, q1, q2, q3, recap]
w_py.no_latin(SCENES)
VIDEO = Video("T08", "lists_complexity", "אתגר הרשימות והסיבוכיות", SCENES, bank={})
