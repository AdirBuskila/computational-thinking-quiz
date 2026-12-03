# -*- coding: utf-8 -*-
"""L04 · תנאי עצירה ולולאות אינסופיות — video script (build: tools/video/vid.py L04).

Source: courses/loops/C04.js (goal: spot a loop that does not stop, explain why, choose a safe stop condition).
Syllabus week 5: the while loop, a repeating pattern and its stop condition.
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (w_py.stem), bank={}.
Exam-style question (own): i = 0, s = 0; while i < 10 and s < 12: i += 3; s += i; print(i, s) -> 9 18 (the loop stops
because of the SECOND condition).
Avoided on purpose: every question of the eight loops levels (C04: n != 0 with n - 2 from 7, the unindented `i += 1`
summing 1..5, i += 3 while i < 10 counting, the `n > 0` replacement, i * 2 while i < 100) and the lesson's own examples
(n = 7 / n - 2, i += 3 below 10); also the bank's n = 10 / n -= 3.
Worked examples (own): a countdown that forgets to update n (endless: the first rows of the trace, then the fix); x = 1
stepping by 4 against `x != 10` (always remainder 1 mod 4, never 10) vs `x < 10`; printing 1..5 with `< 5` (off by one)
vs `<= 5`; a double stop condition n < 50 and steps < 3.
Endless loops are never run to the end: the shown rows come from a capped trace (w_loops.capped_snaps) and the fixed
versions are really executed (w_py.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_loops as wl
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
STUCK_SRC = """n = 3
while n > 0:
    print("tick")"""
STUCK = wl.capped_snaps(STUCK_SRC, ["n"], 3, 4)
assert [s["n"] for s in STUCK] == ["3"] * 4                      # n never changes: the condition stays True
STUCK_ROWS = [[s["n"], "True"] for s in STUCK] + [["...", "..."]]
assert [r[1] for r in STUCK_ROWS[:4]] == [str(eval("3 > 0"))] * 4
FIX_SRC = """n = 3
while n > 0:
    print("tick")
    n -= 1"""
w_py.check(FIX_SRC, "tick\ntick\ntick")
FIX_ROWS_AFTER = wl.snaps(FIX_SRC, ["n"], 4)
assert [s["n"] for s in FIX_ROWS_AFTER] == ["2", "1", "0"]
FIX_ROWS = [[b["n"], str(eval(f"{b['n']} > 0")), a["n"]] for b, a in wl.before_after(FIX_SRC, ["n"], 4, {"n": "3"})]
FIX_ROWS.append(["0", "False", "יוצאים"])

SKIP_SRC = """x = 1
while x != 10:
    x += 4"""
SKIP = wl.capped_snaps(SKIP_SRC, ["x"], 3, 5)
assert [s["x"] for s in SKIP] == ["5", "9", "13", "17", "21"]
assert all(int(s["x"]) % 4 == 1 for s in SKIP) and 10 % 4 == 2     # x is always 1 more than a multiple of 4; 10 is not
SKIP_ROWS = [[s["x"], str(eval(f"{s['x']} != 10"))] for s in SKIP] + [["...", "..."]]
SAFE_SRC = """x = 1
while x < 10:
    x += 4
print(x)"""
w_py.check(SAFE_SRC, "13")
SAFE_AFTER = wl.snaps(SAFE_SRC, ["x"], 3)
assert [s["x"] for s in SAFE_AFTER] == ["5", "9", "13"]

OFF_BAD = """i = 1
while i < 5:
    print(i)
    i += 1"""
OFF_GOOD = OFF_BAD.replace("i < 5", "i <= 5")
OFF_BAD_OUT = w_py.check(OFF_BAD, "1\n2\n3\n4").split("\n")
OFF_GOOD_OUT = w_py.check(OFF_GOOD, "1\n2\n3\n4\n5").split("\n")
COUNT_ROWS = [["i < 5", "4", "1 2 3 4"], ["i <= 5", "5", "1 2 3 4 5"]]
assert len(OFF_BAD_OUT) == 4 and len(OFF_GOOD_OUT) == 5

TWO_SRC = """n = 1
steps = 0
while n < 50 and steps < 3:
    n = n * 3
    steps += 1
print(n, steps)"""
w_py.check(TWO_SRC, "27 3")
TWO_AFTER = wl.snaps(TWO_SRC, ["n", "steps"], 5)
assert [(s["n"], s["steps"]) for s in TWO_AFTER] == [("3", "1"), ("9", "2"), ("27", "3")]
TWO_ROWS = [[b["n"], b["steps"], str(eval(f"{b['n']} < 50")), str(eval(f"{b['steps']} < 3")), a["n"]]
            for b, a in wl.before_after(TWO_SRC, ["n", "steps"], 5, {"n": "1", "steps": "0"})]
TWO_ROWS.append(["27", "3", "True", "False", "יוצאים"])
assert [r[2:4] for r in TWO_ROWS] == [["True", "True"]] * 3 + [["True", "False"]]

# exam-style question (own, original)
EXAM_SRC = """i = 0
s = 0
while i < 10 and s < 12:
    i += 3
    s += i
print(i, s)"""
EXAM_OUT = w_py.check(EXAM_SRC, "9 18")
EX_BA = wl.before_after(EXAM_SRC, ["i", "s"], 5, {"i": "0", "s": "0"})
assert [(a["i"], a["s"]) for _, a in EX_BA] == [("3", "3"), ("6", "9"), ("9", "18")]
EX_STATES = [{"i": "0", "s": "0"}] + [a for _, a in EX_BA]
EX_ROWS = [[t["i"], t["s"], str(eval(f"{t['i']} < 10")), str(eval(f"{t['s']} < 12"))] for t in EX_STATES]
assert [r[2:4] for r in EX_ROWS] == [["True", "True"]] * 3 + [["True", "False"]]
assert w_py.run(EXAM_SRC.replace("i < 10 and s < 12", "i < 10")) == "12 30"          # if only i were checked
OPTS = [("only_i", m("12 30")), ("ok", m(EXAM_OUT)), ("six", m("6 9")), ("inf", "הלולאה לא נעצרת")]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לזהות לולאה שלא נעצרת, ולהסביר למה."),
    P("ונבחר תנאי עצירה שבטוח שיתקיים."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">L04 · תנאים ולולאות</div><h1>תנאי עצירה ולולאות אינסופיות</h1>'
         '<p>לזהות לולאה שלא נעצרת, להסביר למה, ולבחור תנאי עצירה בטוח.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לולאת while נעצרת רק אם התנאי נהיה שקר בשלב כלשהו."),
    P("לכן משהו בגוף חייב לקדם את המשתנה של התנאי לכיוון העצירה.", do=show("i-c1")),
    P("סיבה ראשונה ללולאה אינסופית: שכחנו לעדכן את המשתנה.", do=show("i-c2")),
    P("סיבה שנייה: התנאי מחכה לערך מדויק, והצעד מדלג מעליו.", do=show("i-c3")),
    P("וסיבה שלישית: טעות בגבול, שעוצרת מוקדם או מאוחר מדי בסיבוב אחד.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 בגוף חייב להיות עדכון <b>לכיוון</b> העצירה")
         + st.card("i-c2", "trap", "⚠️ שכחנו לעדכן את המשתנה")
         + st.card("i-c3", "trap", f"⚠️ {m('!=')} מחכה לערך מדויק, והצעד מדלג")
         + st.card("i-c4", "trap", "⚠️ גבול שגוי: סיבוב אחד יותר או פחות")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: שכחנו לעדכן", [
    P("ספירה לאחור משלוש, שמדפיסה tick בכל סיבוב. אבל שכחנו לעדכן את אֶן.", do=show("e1-code1", "e1-m1"),
      say="ספירה לאחור משלוש, שמדפיסה טיק בכל סיבוב. אבל שכחנו לעדכן את אֶן."),
    P("אֶן הוא שלוש. שלוש גדול מאפס, ולכן נכנסים ומדפיסים.", do=show("e1-ta", "e1ta-r0", "e1ta-a0")),
    P("הגוף לא משנה את אֶן, ולכן בסיבוב הבא שוב שלוש, והתנאי שוב אמת.",
      do=hide("e1ta-a0") + show("e1ta-r1", "e1ta-a1")),
    P("וכך שוב ושוב. אין שום דבר שמקרב אותנו לעצירה: זו לולאה אינסופית.",
      do=hide("e1ta-a1") + show("e1ta-r2", "e1ta-r3", "e1ta-r4", "e1-c1")),
    P("התיקון: שורת עדכון בתוך הגוף, שמורידה את אֶן באחד.", do=hide("e1-code1", "e1-ta", "e1-c1") + show("e1-code2", "e1b-m3", "e1-tb")),
    P("עכשיו אֶן יורד: שלוש, שתיים, אחת, ובאפס התנאי נכשל. מודפס tick שלוש פעמים.",
      do=show("e1tb-r0", "e1tb-r1", "e1tb-r2", "e1tb-r3", "e1-o1", "e1-c2"), hold=0.5,
      say="עכשיו אֶן יורד: שלוש, שתיים, אחת, ובאפס התנאי נכשל. מודפס טיק שלוש פעמים."),
], stage='<div class="py-stack"><div class="swap" style="--swap-h:200px;width:560px">'
         + f'<div id="e1-code1" class="h">{w_py.code("e1", STUCK_SRC, size=30)}</div>'
         + f'<div id="e1-code2" class="h">{w_py.code("e1b", FIX_SRC, size=30)}</div></div>'
         + w_py.out("e1-o1", "tick\ntick\ntick", size=28) + '</div>',
   panel='<div class="swap" style="--swap-h:330px;width:600px">'
         + '<div id="e1-ta" class="h">' + w_py.table("e1ta", ["n", "n > 0"], STUCK_ROWS, size=26) + '</div>'
         + '<div id="e1-tb" class="h">' + w_py.table("e1tb", ["n", "n > 0", "new n"], FIX_ROWS, size=26) + '</div></div>'
         + st.card("e1-c1", "trap", "⚠️ המשתנה לא משתנה: התנאי אמת <b>לנצח</b>")
         + st.card("e1-c2", "rule", f"🔑 {m('n -= 1')} בתוך הגוף מקרב לעצירה"))

ex2 = Scene("ex2", "דוגמה: קפיצה מעל המטרה", [
    P("עכשיו מספר שעולה בארבע, והתנאי הוא איקס שונה מעשר.", do=show("e2-code1", "e2-m1")),
    P("איקס מתחיל באחד, ואחרי כל סיבוב: חמש, תשע, שלוש עשרה, שבע עשרה.",
      do=show("e2-ta", "e2ta-r0", "e2ta-r1", "e2ta-r2", "e2ta-r3")),
    P("הוא עבר את עשר בלי לעצור בו. ושונה מעשר תמיד אמת, ולכן הלולאה אינסופית.",
      do=show("e2ta-r4", "e2ta-r5", "e2-c1")),
    P("הסיבה: איקס תמיד גדול באחד ממכפלה של ארבע, ועשר גדול משני. הוא לעולם לא יפגוש אותו.",
      do=show("e2-c2")),
    P("הפתרון: לא מחכים לערך מדויק אלא בודקים כיוון: איקס קטן מעשר.", do=hide("e2-code1", "e2-ta", "e2-c1", "e2-c2") + show("e2-code2", "e2b-m1", "e2-tb")),
    P("איקס עובר חמש, תשע, שלוש עשרה. שלוש עשרה כבר לא קטן מעשר, והלולאה נעצרת.",
      do=show("e2tb-r0", "e2tb-r1", "e2tb-r2", "e2tb-r3", "e2-o1")),
    P("קטן או גדול נעצרים תמיד, גם כשמדלגים. שונה מחכה לפגישה מדויקת.", do=show("e2-c3"), hold=0.5),
], stage='<div class="py-stack"><div class="swap" style="--swap-h:200px;width:560px">'
         + f'<div id="e2-code1" class="h">{w_py.code("e2", SKIP_SRC, size=30)}</div>'
         + f'<div id="e2-code2" class="h">{w_py.code("e2b", SAFE_SRC, size=30)}</div></div>'
         + w_py.out("e2-o1", "13", size=28) + '</div>',
   panel='<div class="swap" style="--swap-h:350px;width:520px">'
         + '<div id="e2-ta" class="h">' + w_py.table("e2ta", ["x", "x != 10"], SKIP_ROWS, size=26) + '</div>'
         + '<div id="e2-tb" class="h">' + w_py.table("e2tb", ["x", "x < 10"], [[b["x"], str(eval(f"{b['x']} < 10"))] for b, a in wl.before_after(SAFE_SRC, ["x"], 3, {"x": "1"})]
                                  + [["13", "False"]], size=26) + '</div></div>'
         + st.card("e2-c1", "trap", "⚠️ 10 לא יופיע לעולם")
         + st.card("e2-c2", "ex", "1, 5, 9, 13...: תמיד אחד יותר ממכפלה של 4")
         + st.card("e2-c3", "rule", "🔑 קטן/גדול בטוח; שונה רק אם בטוח שנפגוש"))

ex3 = Scene("ex3", "דוגמה: סיבוב אחד יותר או פחות", [
    P("טעות שקטה יותר: הלולאה נעצרת, אבל בנקודה לא נכונה. נרצה להדפיס מאחת עד חמש.", do=show("e3-code1")),
    P("התנאי איי קטן מחמש. כשאיי הוא חמש התנאי כבר שקר, והלולאה נעצרת לפני ההדפסה.", do=show("e3-m1", "e3-o1"),
      say="התנאי אִי קטן מחמש. כשאִי הוא חמש התנאי כבר שקר, והלולאה נעצרת לפני ההדפסה."),
    P("יצאו רק ארבעה מספרים: אחד עד ארבע. סיבוב אחד חסר.", do=show("e3-c1")),
    P("התיקון: קטן או שווה לחמש. עכשיו גם חמש עובר את הבדיקה.", do=hide("e3-code1", "e3-o1") + show("e3-code2", "e3b-m1", "e3-o2")),
    P("בטבלה: הגבול החד נותן ארבעה סיבובים, והגבול הכולל נותן חמישה.", do=show("e3t-r0", "e3t-r1")),
    P("לכן לפני כל לולאה שואלים: האם הערך האחרון צריך להיכלל?", do=show("e3-c2"), hold=0.5),
], stage='<div class="py-stack"><div class="swap" style="--swap-h:200px;width:560px">'
         + f'<div id="e3-code1" class="h">{w_py.code("e3", OFF_BAD, size=30)}</div>'
         + f'<div id="e3-code2" class="h">{w_py.code("e3b", OFF_GOOD, size=30)}</div></div>'
         + '<div class="swap" style="--swap-h:215px;width:300px"><div id="e3-o1" class="h">' + w_py.out("e3o1", "\n".join(OFF_BAD_OUT), hidden=False, size=26)
         + '</div><div id="e3-o2" class="h">' + w_py.out("e3o2", "\n".join(OFF_GOOD_OUT), hidden=False, size=26) + '</div></div></div>',
   panel=w_py.table("e3t", ["condition", "rounds", "prints"], COUNT_ROWS, size=26)
         + st.card("e3-c1", "trap", "⚠️ <b>סיבוב אחד חסר</b>: הערך האחרון לא נכלל")
         + st.card("e3-c2", "rule", "🔑 שואלים: האם הגבול עצמו נכלל?"))

ex4 = Scene("ex4", "שני תנאי עצירה", [
    P("לפעמים לתנאי יש שני חלקים, והלולאה נעצרת כשאחד מהם נכשל.", do=show("e4-code", "e4-m2")),
    P("כאן רצים כל עוד אֶן קטן מחמישים, וגם מספר הצעדים קטן משלוש.", do=show("e4-c1"),
      say="כאן רצים כל עוד אֶן קטן מחמישים, וגם מספר הצעדים קטן משלוש."),
    P("אֶן מתחיל באחד, והוא מוכפל בשלוש: שלוש, תשע, עשרים ושבע.", do=show("e4t-r0", "e4t-r1", "e4t-r2")),
    P("אחרי שלושה צעדים אֶן הוא עשרים ושבע, והוא עדיין קטן מחמישים.", do=show("e4t-r3")),
    P("אבל הצעדים הגיעו לשלוש, והחלק השני נכשל. and צריך ששניהם יהיו אמת, ולכן יוצאים.", do=show("e4-o1"),
      say="אבל הצעדים הגיעו לשלוש, והחלק השני נכשל. אֶנְד צריך ששניהם יהיו אמת, ולכן יוצאים."),
    P("מודפס עשרים ושבע ושלוש. הלולאה נעצרה בגלל התנאי השני, לא הראשון.", do=show("e4-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e4-code" class="h">{w_py.code("e4", TWO_SRC, size=26)}</div>'
         + w_py.table("e4t", ["n", "steps", "n < 50", "steps < 3", "new n"], TWO_ROWS, size=24)
         + w_py.out("e4-o1", "27 3", size=26) + '</div>',
   panel=st.card("e4-c1", "ex", f"{m('and')}: <b>שני</b> התנאים חייבים להיות אמת")
         + st.card("e4-c2", "rule", "🔑 מספיק שחלק אחד נכשל כדי לעצור"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("בלולאה יש שני תנאים: איי קטן מעשר, וגם אֶס קטן משתים עשרה. בכל סיבוב איי עולה בשלוש, ואֶס גדל באיי.",
      do=show("xc-m2"), say="בלולאה יש שני תנאים: אִי קטן מעשר, וגם אֶס קטן משתים עשרה. בכל סיבוב אִי עולה בשלוש, ואֶס גדל באִי."),
    P("בהתחלה איי ואֶס הם אפס, ושני התנאים אמת. נכנסים.", do=hide("xc-m2") + wl.step("xt", 0)),
    P("אחרי סיבוב ראשון: איי שלוש, אֶס שלוש. שני התנאים עדיין אמת.", do=wl.step("xt", 1) + show("xc-m3")),
    P("אחרי השני: איי שש, אֶס תשע. אֶס עדיין קטן משתים עשרה.", do=wl.step("xt", 2)),
    P("אחרי השלישי: איי תשע, אֶס שמונה עשרה.", do=wl.step("xt", 3) + hide("xc-m3") + show("xc-m4")),
    P("איי הוא תשע וקטן מעשר, אבל אֶס הוא שמונה עשרה ולא קטן משתים עשרה. התנאי השני שקר, יוצאים.",
      do=hide("xc-m4") + show("xc-m2", "x-o1")),
    P("אז התשובה: תשע ושמונה עשרה.", do=show("q-ok-ok", "q-x-only_i", "q-x-six", "q-x-inf"), hold=0.3),
    P("והמלכודת: לבדוק רק את איי. אז הלולאה הייתה ממשיכה עד שתים עשרה, אבל התנאי השני עצר אותה קודם.",
      do=show("q-n-only_i", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=24)}</div>'
         + w_py.table("xt", ["i", "s", "i < 10", "s < 12"], EX_ROWS, size=24) + w_py.out("x-o1", EXAM_OUT, size=26) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"only_i": "המלכודת"})
         + st.card("x-c2", "rule", "🔑 עם and מספיק שתנאי אחד ייכשל"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לולאה נעצרת רק אם התנאי נהיה שקר.", do=show("r-1")),
    P("לכן בגוף חייב להיות עדכון שמקרב לעצירה. בלי עדכון, או עם עדכון שלא מגיע, היא אינסופית.", do=show("r-2")),
    P("תנאי עם שונה מחכה לערך מדויק ויכול להידלג. קטן או גדול בטוחים יותר.", do=show("r-3")),
    P("ובודקים את הגבול: האם הערך האחרון נכלל. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 נעצרת רק כשהתנאי <b>נהיה שקר</b>")
         + st.card("r-2", "trap", "⚠️ בלי עדכון בגוף: אינסופית")
         + st.card("r-3", "trap", f"⚠️ {m('!=')} יכול להידלג; {m('<')} / {m('>')} בטוחים")
         + st.card("r-4", "ex", "בודקים את <b>הגבול</b>: האם הערך האחרון נכלל")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
wl.plain_subs(SCENES)
w_py.no_latin(SCENES)
VIDEO = Video("L04", "loops", "תנאי עצירה ולולאות אינסופיות", SCENES, bank={})
