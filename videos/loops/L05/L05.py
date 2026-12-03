# -*- coding: utf-8 -*-
"""L05 · לולאות על ספרות — video script (build: tools/video/vid.py L05).

Source: courses/loops/C05.js (goal: split a number into digits in a loop, sum and count digits, reverse a number).
Syllabus week 5-6: loops, a repeating pattern and its stop condition.
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (w_py.stem), bank={}.
Exam-style question (own): n = 70245, count the even digits with `n % 2 == 0` inside the loop, print(c, n) -> 3 0
(the digit 0 is even, and n has been eaten away by the end).
Avoided on purpose: every question of the eight loops levels (C05: 4827 with % 10 / // 10 / // 100 % 10, 90817 digit sum,
n = 0 count, the 1234 reverse fill-in, 3917 max digit with `best, n`) and the lesson's own example (472 reversed);
also the bank's 5207 reversed.
Worked examples (own): 6094 digit by digit (the inner 0 does not stop the loop); 8351 digit sum and count; 2580 reversed
(r = r * 10 + n % 10 gives 852: the zero at the end vanishes); a copy of the number for a palindrome test (1331 / 1234).
Every output and trace-table row below comes from really executing the code (w_py.trace_table), asserted in the script.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_loops as wl
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
DIG_SRC = """n = 6094
while n > 0:
    d = n % 10
    print(d)
    n //= 10"""
DIG_OUT = w_py.check(DIG_SRC, "4\n9\n0\n6").split("\n")
DIG_BA = wl.before_after(DIG_SRC, ["n", "d"], 5, {"n": "6094", "d": None})
assert [a["n"] for _, a in DIG_BA] == ["609", "60", "6", "0"] and [a["d"] for _, a in DIG_BA] == ["4", "9", "0", "6"]
DIG_ROWS = [[b["n"], a["d"], a["n"]] for b, a in DIG_BA] + [["0", "", "יוצאים"]]
assert 6094 % 10 == 4 and 6094 // 10 == 609 and 60 % 10 == 0 and eval("60 > 0")
DIG_HEAD = ["n", "n % 10", "new n"]

SUM_SRC = """n = 8351
s = 0
count = 0
while n > 0:
    s += n % 10
    count += 1
    n //= 10
print(s, count)"""
w_py.check(SUM_SRC, "17 4")
SUM_BA = wl.before_after(SUM_SRC, ["n", "s", "count"], 7, {"n": "8351", "s": "0", "count": "0"})
assert [(a["n"], a["s"], a["count"]) for _, a in SUM_BA] == [("835", "1", "1"), ("83", "6", "2"), ("8", "9", "3"), ("0", "17", "4")]
SUM_ROWS = [[b["n"], str(int(b["n"]) % 10), a["s"], a["count"]] for b, a in SUM_BA]
assert [r[1] for r in SUM_ROWS] == ["1", "5", "3", "8"]
SUM_HEAD = ["n", "digit", "s", "count"]

REV_SRC = """n = 2580
r = 0
while n > 0:
    r = r * 10 + n % 10
    n //= 10
print(r)"""
w_py.check(REV_SRC, "852")
REV_BA = wl.before_after(REV_SRC, ["n", "r"], 5, {"n": "2580", "r": "0"})
assert [(a["n"], a["r"]) for _, a in REV_BA] == [("258", "0"), ("25", "8"), ("2", "85"), ("0", "852")]
REV_ROWS = [[b["n"], str(int(b["n"]) % 10), b["r"], a["r"]] for b, a in REV_BA]
REV_HEAD = ["n", "digit", "r", "new r"]
assert 0 * 10 + 0 == 0 and 0 * 10 + 8 == 8 and 8 * 10 + 5 == 85 and 85 * 10 + 2 == 852

PAL_SRC = """n = 1331
copy = n
r = 0
while copy > 0:
    r = r * 10 + copy % 10
    copy //= 10
print(r == n)"""
w_py.check(PAL_SRC, "True")
assert w_py.run(PAL_SRC.replace("1331", "1234")) == "False"
PAL_BAD = PAL_SRC.replace("copy = n\n", "").replace("copy", "n").replace("r == n", "r == n")
assert w_py.run(PAL_BAD.replace("n = 1331", "n = 1331")) == "False"       # without a copy the loop eats n itself: 1331 == 0 is False

# exam-style question (own, original)
EXAM_SRC = """n = 70245
c = 0
while n > 0:
    if n % 2 == 0:
        c += 1
    n //= 10
print(c, n)"""
EXAM_OUT = w_py.check(EXAM_SRC, "3 0")
EX_BA = wl.before_after(EXAM_SRC, ["n", "c"], 6, {"n": "70245", "c": "0"})
assert [(a["n"], a["c"]) for _, a in EX_BA] == [("7024", "0"), ("702", "1"), ("70", "2"), ("7", "3"), ("0", "3")]
EX_ROWS = [[b["n"], str(int(b["n"]) % 10), a["c"]] for b, a in EX_BA]
assert [r[1] for r in EX_ROWS] == ["5", "4", "2", "0", "7"]
OPTS = [("two", m("2 0")), ("orig", m("3 70245")), ("ok", m(EXAM_OUT)), ("five", m("5 0"))]
assert 0 % 2 == 0

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לפרק מספר לספרות בעזרת לולאה."),
    P("נסכם ספרות, נספור אותן, ונהפוך מספר."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">L05 · תנאים ולולאות</div><h1>לולאות על ספרות</h1>'
         '<p>לפרק מספר לספרות בלולאה, לסכם ולספור ספרות, ולהפוך מספר.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("איך מגיעים לספרות של מספר שלם, בלי להפוך אותו למחרוזת? בעזרת שתי פעולות."),
    P("שארית בעשר נותנת את הספרה האחרונה.", do=show("i-c1")),
    P("וחילוק שלם בעשר מוחק את הספרה האחרונה.", do=show("i-c2")),
    P("לולאה שחוזרת על שתיהן עוברת על כל הספרות, מהסוף להתחלה.", do=show("i-c3")),
    P("והיא נעצרת כשלא נשארו ספרות: כשהמספר הוא אפס.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 {m('n % 10')}: <b>הספרה האחרונה</b>")
         + st.card("i-c2", "rule", f"🔑 {m('n // 10')}: <b>מוחק</b> את הספרה האחרונה")
         + st.card("i-c3", "plain", "הספרות יוצאות <b>מהסוף להתחלה</b>")
         + st.card("i-c4", "ex", f"תנאי העצירה: {m('while n > 0')}")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: ספרה אחר ספרה", [
    P("נפרק את המספר ששת אלפים תשעים וארבע. בכל סיבוב לוקחים את הספרה האחרונה ומדפיסים.", do=show("e1-code", "e1-m0")),
    P("סיבוב ראשון: שארית בעשר של 6094 היא ארבע. מדפיסים ארבע, ו-n הופך ל-609.", do=hide("e1-m0") + show("e1-m1") + wl.step("e1t", 0) + show("e1-o1"),
      say="סיבוב ראשון: שארית בעשר של ששת אלפים תשעים וארבע היא ארבע. מדפיסים ארבע, ואֶן הופך לשש מאות ותשע."),
    P("סיבוב שני: בשש מאות ותשע הספרה האחרונה היא תשע. מדפיסים תשע, ו-n הופך לשישים.", do=wl.step("e1t", 1) + show("e1-o2"),
      say="סיבוב שני: מתוך שש מאות ותשע, הספרה האחרונה היא תשע. אֶן הופך לשישים."),
    P("סיבוב שלישי: שישים נגמר באפס. מדפיסים אפס, ו-n הופך לשש.", do=wl.step("e1t", 2) + show("e1-o3"),
      say="סיבוב שלישי: שישים נגמר באפס. מדפיסים אפס, ואֶן הופך לשש."),
    P("הספרה אפס לא עוצרת את הלולאה, כי התנאי בודק את המספר שנשאר, ולא את הספרה.", do=show("e1-c1")),
    P("סיבוב רביעי: שש, מדפיסים שש, ואֶן הופך לאפס.", do=wl.step("e1t", 3) + show("e1-o4"),
      say="סיבוב רביעי: שש. מדפיסים שש, ואֶן הופך לאפס."),
    P("אפס לא גדול מאפס, ולכן יוצאים. ארבעה סיבובים, אחד לכל ספרה.", do=wl.step("e1t", 4) + show("e1-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e1-code" class="h">{w_py.code("e1", DIG_SRC, size=28)}</div>'
         + w_py.table("e1t", DIG_HEAD, DIG_ROWS, size=24)
         + '<div style="display:flex;gap:14px">' + "".join(w_py.out(f"e1-o{k + 1}", DIG_OUT[k], size=26) for k in range(4)) + '</div></div>',
   panel=st.card("e1-c1", "trap", "⚠️ התנאי בודק את <b>המספר</b> שנשאר, לא את הספרה")
         + st.card("e1-c2", "rule", "🔑 סיבוב אחד לכל ספרה"))

ex2 = Scene("ex2", "דוגמה: סכום וספירה", [
    P("עכשיו נסכם את הספרות של שמונה אלפים שלוש מאות חמישים ואחד, ונספור אותן.", do=show("e2-code", "e2-m0", "e2-m1", "e2-m2")),
    P("שני משתנים מתחילים באפס: הסכום, והמונה. בכל סיבוב מוסיפים את הספרה לסכום, ואחד למונה.",
      do=hide("e2-m0", "e2-m1", "e2-m2") + show("e2-m4", "e2-m5")),
    P("הספרה הראשונה היא אחת: הסכום אחד, המונה אחד.", do=wl.step("e2t", 0)),
    P("אחר כך חמש: הסכום שש, המונה שתיים.", do=wl.step("e2t", 1)),
    P("אחר כך שלוש: הסכום תשע. ואחרונה שמונה: הסכום שבע עשרה, והמונה ארבע.", do=wl.step("e2t", 2) + show("e2t-r3") + hide("e2t-a2") + show("e2t-a3")),
    P("אֶן הגיע לאפס, והלולאה נגמרה. מודפס שבע עשרה וארבע.", do=hide("e2-m4", "e2-m5") + show("e2-m7", "e2-o1")),
    P("הסכום והמונה נבנים באותה לולאה, כל אחד עם עדכון משלו.", do=show("e2-c1"), hold=0.5,
      say="הסכום והמונה נבנים באותה לולאה, כל אחד עם עדכון משלו."),
], stage='<div class="py-stack">' + f'<div id="e2-code" class="h">{w_py.code("e2", SUM_SRC, size=26)}</div>'
         + w_py.table("e2t", SUM_HEAD, SUM_ROWS, size=24) + w_py.out("e2-o1", "17 4", size=26) + '</div>',
   panel=st.card("e2-c1", "rule", "🔑 סכום: <b>s += n % 10</b>. ספירה: <b>count += 1</b>"))

ex3 = Scene("ex3", "דוגמה: היפוך מספר", [
    P("עכשיו נהפוך את המספר אלפיים חמש מאות ושמונים.", do=show("e3-code", "e3-m3")),
    P("הנוסחה: מכפילים את מה שנבנה בעשר, כדי להזיז אותו מקום שמאלה, ומוסיפים את הספרה הבאה.", do=show("e3-c1")),
    P("הספרה האחרונה היא אפס. אפס כפול עשר ועוד אפס, והתוצאה אפס.", do=wl.step("e3t", 0)),
    P("אחר כך שמונה: אפס כפול עשר ועוד שמונה, שמונה.", do=wl.step("e3t", 1)),
    P("אחר כך חמש: שמונה כפול עשר ועוד חמש, שמונים וחמש. ואחר כך שתיים: שמונה מאות חמישים ושתיים.",
      do=wl.step("e3t", 2) + show("e3t-r3") + hide("e3t-a2") + show("e3t-a3")),
    P("מודפס שמונה מאות חמישים ושתיים. האפס שהיה בסוף המספר המקורי נעלם, כי אפס בהתחלה אינו נראה.",
      do=show("e3-o1", "e3-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e3-code" class="h">{w_py.code("e3", REV_SRC, size=26)}</div>'
         + w_py.table("e3t", REV_HEAD, REV_ROWS, size=24) + w_py.out("e3-o1", "852", size=26) + '</div>',
   panel=st.card("e3-c1", "rule", "🔑 היפוך: <b>r = r * 10 + n % 10</b>")
         + st.card("e3-c2", "trap", "⚠️ אפס בסוף המספר הופך לאפס בהתחלה, ונעלם"))

ex4 = Scene("ex4", "דוגמה: שומרים עותק", [
    P("שאלה נוספת: האם המספר הוא פלינדרום, כלומר זהה לעצמו כשהופכים אותו? ננסה עם אלף שלוש מאות שלושים ואחד.",
      do=show("e4-code")),
    P("הלולאה אוכלת את המספר: בסוף היא משאירה בו אפס. לכן אנחנו מעתיקים אותו לפני הלולאה.", do=show("e4-m1", "e4-c1")),
    P("הלולאה אוכלת את העותק, ולא את המקורי. כשהיא נגמרת, אַר הוא אלף שלוש מאות שלושים ואחד.",
      do=hide("e4-m1") + show("e4-m3", "e4-m4", "e4-m5")),
    P("ועכשיו אפשר להשוות אותו למספר המקורי. התוצאה True.", do=hide("e4-m3", "e4-m4", "e4-m5") + show("e4-m6", "e4-o1")),
    P("אחרת היינו משווים לאפס, והתשובה הייתה False גם למספר שהוא כן פלינדרום.", do=show("e4-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e4-code" class="h">{w_py.code("e4", PAL_SRC, size=28)}</div>'
         + w_py.out("e4-o1", "True", size=28) + '</div>',
   panel=st.card("e4-c1", "rule", "🔑 שומרים <b>עותק</b> לפני שאוכלים את המספר")
         + st.card("e4-c2", "trap", "⚠️ אחרי לולאת ספרות המספר הוא <b>אפס</b>"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("הלולאה עוברת על הספרות של שבעים אלף מאתיים ארבעים וחמש, וסופרת את הספרות הזוגיות.",
      do=show("xc-m2")),
    P("הספרה האחרונה, חמש, אי זוגית. המונה נשאר אפס.", do=hide("xc-m2") + wl.step("xt", 0) + show("xc-m3")),
    P("ארבע זוגית, והמונה אחד. שתיים זוגית, והמונה שתיים.", do=wl.step("xt", 1) + show("xt-r2") + hide("xt-a1") + show("xt-a2")),
    P("עכשיו הספרה אפס. אפס חלקי שתיים בלי שארית, ולכן הוא זוגי, והמונה שלוש.", do=wl.step("xt", 3) + show("xc-m4")),
    P("הספרה האחרונה היא שבע, אי זוגית. אֶן נהיה אפס, והלולאה נגמרת.", do=wl.step("xt", 4) + hide("xc-m4") + show("x-o1")),
    P("אז מודפס שלוש ואפס. אֶן הוא אפס, כי הלולאה מחקה את כל הספרות.", do=show("q-ok-ok", "q-x-two", "q-x-orig", "q-x-five"), hold=0.3),
    P("והמלכודות: לשכוח שאפס הוא מספר זוגי, או לצפות שאֶן עדיין שומר את המספר המקורי.",
      do=show("q-n-two", "q-n-orig", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=24)}</div>'
         + w_py.table("xt", ["n", "digit", "c"], EX_ROWS, size=24) + w_py.out("x-o1", EXAM_OUT, size=26) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"two": "מלכודת", "orig": "מלכודת"})
         + st.card("x-c2", "rule", "🔑 אפס זוגי; ובסוף הלולאה המספר הוא אפס"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: שארית בעשר היא הספרה האחרונה, וחילוק שלם בעשר מוחק אותה.", do=show("r-1")),
    P("לולאה שרצה כל עוד המספר גדול מאפס עוברת על כל הספרות, מהסוף להתחלה.", do=show("r-2")),
    P("סכום, ספירה והיפוך הם אותה לולאה עם עדכון אחר. ובהיפוך מכפילים בעשר ומוסיפים ספרה.", do=show("r-3")),
    P("ובסוף הלולאה המספר הוא אפס, ולכן שומרים עותק. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", f"🔑 {m('n % 10')} ספרה אחרונה, {m('n //= 10')} מוחק אותה")
         + st.card("r-2", "ex", f"{m('while n > 0')}: מהסוף להתחלה")
         + st.card("r-3", "ex", "סכום, ספירה, היפוך: אותה לולאה, עדכון אחר")
         + st.card("r-4", "trap", "⚠️ בסוף <b>n הוא אפס</b>: שומרים עותק")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
wl.plain_subs(SCENES)
w_py.no_latin(SCENES)
VIDEO = Video("L05", "loops", "לולאות על ספרות", SCENES, bank={})
