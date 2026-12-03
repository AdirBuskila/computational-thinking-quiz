# -*- coding: utf-8 -*-
"""P01 · משתנים, השמה והחלפה — video script (build: tools/video/vid.py P01).

Source: courses/python_primm/C01.js (goal: follow variable values line by line, swap two variables without losing a value).
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (bank={}), never a real exam question.
Exam-style question (own, original): swap by arithmetic (a = a + b; b = a - b; a = a - b) with 4 and 7, a trace table of a, b.
Plan anchor SAMP-04-Q3 (a, b = b, a + b) not used: it is a near twin of the level's C01-Q6 (x, y = x + y, x).
Avoided on purpose: every question of the eight python_primm levels (C01: x=4 y=x x*2; the a,b,c rotation; t = a swap blank;
n=3 n=n+1 n=n*n; a, b = a, b; x, y = x + y, x), the lesson's own examples (x=5 y=x x=x+3; a = b / b = a; t = a swap with 3 and 8)
and the boss ids.
Worked examples (own): p=3, q=p, p=p-1, q=q+4 (copy is not a link), the wrong swap p = q; q = p with 1 and 9, the fixes with a
temporary t and with p, q = q, p. PRIMM wording (read, predict, run, modify) is introduced in the idea scene.
Every output and trace row below is produced by really running the code (w_py.run / trace_table).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
import w_python_primm as pp

# ---------------------------------------------------------------- code (verified by running it)
EX1_SRC = """p = 3
q = p
p = p - 1
q = q + 4
print(p, q)"""
EX1_OUT = w_py.check(EX1_SRC, "2 7")
TR1 = w_py.trace_table(EX1_SRC, ["p", "q"])
assert [r for _, r in TR1] == [{"p": "3", "q": None}, {"p": "3", "q": "3"}, {"p": "2", "q": "3"},
                               {"p": "2", "q": "7"}, {"p": "2", "q": "7"}]
EX1_MOD = EX1_SRC.replace("q = p\n", "q = 10\n")
EX1_MOD_OUT = w_py.run(EX1_MOD)
assert EX1_MOD_OUT == "2 14"

BAD_SRC = """a = 1
b = 9
a = b
b = a
print(a, b)"""
BAD_OUT = w_py.check(BAD_SRC, "9 9")
TRB = w_py.trace_table(BAD_SRC, ["a", "b"])
assert TRB[2][1] == {"a": "9", "b": "9"} and TRB[3][1] == {"a": "9", "b": "9"}

TMP_SRC = """a = 1
b = 9
t = a
a = b
b = t
print(a, b)"""
TMP_OUT = w_py.check(TMP_SRC, "9 1")
TRT = w_py.trace_table(TMP_SRC, ["a", "b", "t"])
assert TRT[4][1] == {"a": "9", "b": "1", "t": "1"}

MUL_SRC = """a = 1
b = 9
a, b = b, a
print(a, b)"""
MUL_OUT = w_py.check(MUL_SRC, "9 1")

# exam-style question (own, original)
EXAM_SRC = """a = 4
b = 7
a = a + b
b = a - b
a = a - b
print(a, b)"""
EXAM_OUT = w_py.check(EXAM_SRC, "7 4")
TRX = w_py.trace_table(EXAM_SRC, ["a", "b"])
assert [r for _, r in TRX][2:5] == [{"a": "11", "b": "7"}, {"a": "11", "b": "4"}, {"a": "7", "b": "4"}]
# the wrong options really are what the misreadings give
assert w_py.run(EXAM_SRC.replace("a = a - b\n", "")) == "11 4"          # stopped one line early
assert w_py.run(EXAM_SRC.split("a = a + b")[0] + "print(a, b)") == "4 7"   # nothing happens
WRONG = pp.distinct(EXAM_OUT, "11 4", "4 7", "7 11")
OPTS = [("same", m("4 7")), ("ok", m("7 4")), ("early", m("11 4")), ("rev", m("7 11"))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לעקוב אחרי ערכים של משתנים, שורה אחר שורה."),
    P("נראה למה הצבה אחת לא מחליפה בין שני משתנים, ואיך מחליפים בלי לאבד ערך."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">P01 · יסודות פייתון: קרא-חזה-הרץ</div><h1>משתנים, השמה והחלפה</h1>'
         '<p>לעקוב אחרי ערכים שורה אחר שורה, ולהחליף בין שני משתנים בלי לאבד ערך.</p>', layout="title")

idea = Scene("idea", "הרעיון: קרא-חזה-הרץ-שנה", [
    P("בקורס הזה לומדים פייתון בשיטה של ארבעה צעדים: קרא, חזה, הרץ, שנה."),
    P("קרא: קוראים את הקוד לאט, שורה אחרי שורה.", do=show("i-c1")),
    P("חזה: לפני שמריצים, מנחשים מה יודפס, ועדיף לכתוב את התשובה.", do=show("i-c2")),
    P("הרץ: מריצים, ומשווים את הפלט לחיזוי.", do=show("i-c3")),
    P("שנה: משנים שורה אחת וחוזים שוב. במבחן אין מחשב, ולכן החיזוי הוא הכלי שלכם.", do=show("i-c4")),
    P("ובשלב הזה החיזוי עוסק במשתנה: שם שמחזיק ערך אחד בכל רגע. השמה מחשבת קודם את הצד הימני.",
      do=show("i-c5"), hold=0.5),
], stage='<div class="py-stack" style="gap:16px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>קרא</b>: קוראים את הקוד שורה אחרי שורה")
         + st.card("i-c2", "rule", "🔑 <b>חזה</b>: מנחשים את הפלט לפני שמריצים")
         + st.card("i-c3", "rule", "🔑 <b>הרץ</b>: מריצים ומשווים לחיזוי")
         + st.card("i-c4", "rule", "🔑 <b>שנה</b>: משנים שורה אחת וחוזים שוב")
         + st.card("i-c5", "ex", f"משתנה = שם + ערך נוכחי. ב-{m('x = ביטוי')} קודם מחשבים את הימין, ואז שומרים")
         + '</div>', layout="full")

TP1 = pp.trace_rows(TR1, ["p", "q"])
ex1 = Scene("ex1", "דוגמה: קרא וחזה", [
    P("קוראים: חמש שורות. ארבע השמות, ובסוף הדפסה.", do=show("e1-code")),
    P("עוצרים וחוזים: מה יודפס בסוף? עצרו את הסרטון וכתבו תשובה.", do=show("e1-q"), hold=3.0),
    P(f"מריצים בראש. שורה ראשונה: {m('p')} מקבל שלוש.", say="מריצים בראש. שורה ראשונה: p מקבל שלוש.",
      do=pp.step("e1", "e1t", TR1, 0)),
    P(f"שורה שנייה: {m('q')} מקבל עותק של הערך הנוכחי של {m('p')}, שלוש.",
      say="שורה שנייה: q מקבל עותק של הערך הנוכחי של p, שלוש.", do=pp.step("e1", "e1t", TR1, 1)),
    P("שורה שלוש: מחשבים שלוש פחות אחת, ושומרים שתיים ב-p. ה-q נשאר שלוש.",
      say="שורה שלוש: מחשבים שלוש פחות אחת, ושומרים שתיים ב-p. ה-q נשאר שלוש.", do=pp.step("e1", "e1t", TR1, 2)),
    P("שורה ארבע: שלוש ועוד ארבע, שבע. עכשיו q הוא שבע.", say="שורה ארבע: שלוש ועוד ארבע, שבע. עכשיו q הוא שבע.",
      do=pp.step("e1", "e1t", TR1, 3)),
    P("ההדפסה: שתיים ושבע.", do=pp.step("e1", "e1t", TR1, 4) + show("e1-o1")),
    P("הצבה מעתיקה ערך, לא קשר. ש-p ירד לא שינה את q.", say="הצבה מעתיקה ערך, לא קשר. העובדה ש-p ירד לא שינתה את q.",
      do=pp.unstep("e1", "e1t", TR1, 4) + hide("e1-q") + show("e1-c1")),
    P("ועכשיו שנה: מה היה מודפס אם שורה שתיים הייתה q שווה עשר?", say="ועכשיו שנה: מה היה מודפס אם שורה שתיים הייתה q שווה עשר?",
      do=show("e1-c2", "e1-o2"), hold=2.0),
    P("שתיים וארבע עשרה. q מתחיל מעשר, ומוסיפים לו ארבע.", hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e1-code">{w_py.code("e1", EX1_SRC, size=30)}</div>'
         + w_py.table("e1t", ["p", "q"], TP1, size=26) + '</div>',
   panel=st.card("e1-q", "ex", "✋ חזו: מה יודפס?")
         + w_py.out("e1-o1", EX1_OUT, size=34)
         + st.card("e1-c1", "rule", "🔑 <code>q = p</code> מעתיקה את הערך הנוכחי. אין קשר בין המשתנים")
         + st.card("e1-c2", "ex", "✏️ שנה: <code>q = 10</code> בשורה שתיים") + w_py.out("e1-o2", EX1_MOD_OUT, size=34))
ex1.phrases[4].sub = "שורה שלוש: שלוש פחות אחת, שתיים. ה-p הוא שתיים, וה-q נשאר שלוש."
ex1.phrases[4].say_override = "שורה שלוש: שלוש פחות אחת, שתיים. ה-p הוא שתיים, וה-q נשאר שלוש."

TPB = pp.trace_rows(TRB, ["a", "b"])
ex2 = Scene("ex2", "דוגמה: החלפה שנכשלת", [
    P("רוצים להחליף בין a ל-b: a הוא אחת, b הוא תשע. ננסה בשתי הצבות.", say="רוצים להחליף בין a ל-b: a הוא אחת, b הוא תשע. ננסה בשתי הצבות.",
      do=show("e2-code")),
    P("חוזים: אחרי שתי ההצבות, מה יודפס?", do=show("e2-q"), hold=2.5),
    P("בשורה שלוש, a מקבל את הערך של b: תשע. האחת נמחקה.", say="בשורה שלוש, a מקבל את הערך של b: תשע. האחת נמחקה.",
      do=show("e2t-r0", "e2t-r1") + pp.step("e2", "e2t", TRB, 2)),
    P("בשורה ארבע, b מקבל את הערך הנוכחי של a. זה כבר תשע.", say="בשורה ארבע, b מקבל את הערך הנוכחי של a. זה כבר תשע.",
      do=pp.step("e2", "e2t", TRB, 3)),
    P("שני המשתנים מחזיקים תשע, והערך אחת אבד.", do=pp.step("e2", "e2t", TRB, 4) + show("e2-o1")),
    P("הרצנו, ורואים: ההחלפה לא קרה.", do=pp.unstep("e2", "e2t", TRB, 4) + hide("e2-q") + show("e2-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e2-code">{w_py.code("e2", BAD_SRC, size=30)}</div>'
         + w_py.table("e2t", ["a", "b"], TPB, size=26) + '</div>',
   panel=st.card("e2-q", "ex", "✋ חזו: מה יודפס?") + w_py.out("e2-o1", BAD_OUT, size=34)
         + st.card("e2-c1", "trap", "⚠️ אחרי <code>a = b</code> הערך המקורי של <code>a</code> אבד"))

TPT = pp.trace_rows(TRT, ["a", "b", "t"])
ex3 = Scene("ex3", "דוגמה: שתי דרכים נכונות", [
    P("הדרך הראשונה: שומרים עותק במשתנה זמני, שנקרא t.", say="הדרך הראשונה: שומרים עותק במשתנה זמני, שנקרא t.",
      do=show("e3-code")),
    P("שורה שלוש: t שומר את האחת, לפני שמישהו מוחק אותה.", say="שורה שלוש: t שומר את האחת, לפני שמישהו מוחק אותה.",
      do=show("e3t-r0", "e3t-r1") + pp.step("e3", "e3t", TRT, 2)),
    P("עכשיו אפשר לדרוס: a מקבל תשע, ואחר כך b מקבל את מה שנשמר ב-t.",
      say="עכשיו אפשר לדרוס: a מקבל תשע, ואחר כך b מקבל את מה שנשמר ב-t.", do=pp.step("e3", "e3t", TRT, 3)),
    P("b מקבל אחת, וההחלפה הושלמה. הפלט: תשע ואחת.", say="b מקבל אחת, וההחלפה הושלמה. הפלט: תשע ואחת.",
      do=pp.step("e3", "e3t", TRT, 4) + show("e3-o1")),
    P("ההחלפה הצליחה: שומרים, דורסים, ומחזירים מהעותק.", do=pp.unstep("e3", "e3t", TRT, 4) + show("e3-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e3-code">{w_py.code("e3", TMP_SRC, size=30)}</div>'
         + w_py.table("e3t", ["a", "b", "t"], TPT, size=26) + '</div>',
   panel=w_py.out("e3-o1", TMP_OUT, size=34)
         + st.card("e3-c1", "rule", "🔑 קודם <b>שומרים</b> את הערך, ורק אחר כך דורסים"))

ex4 = Scene("ex4", "דוגמה: השמה מרובה", [
    P("הדרך השנייה: השמה מרובה. פייתון מחשבת את כל הצד הימני לפני שהיא שמה משהו.", do=show("e4-code")),
    P("הצד הימני הוא b ו-a, עם הערכים הישנים: תשע ואחת.",
      say="הצד הימני הוא b ו-a, עם הערכים הישנים: תשע ואחת.", do=show("e4-m2")),
    P("רק אחר כך a מקבל תשע, ו-b מקבל אחת. הפלט: תשע ואחת.", say="רק אחר כך a מקבל תשע, ו-b מקבל אחת. הפלט: תשע ואחת.",
      do=show("e4-o1", "e4-c1")),
    P("ושנה: מה היה קורה לו כתבנו a, b = b, b? שני המשתנים היו מקבלים תשע.", say="ושנה: מה היה קורה לו כתבנו a, b = b, b? שני המשתנים היו מקבלים תשע.",
      do=show("e4-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e4-code">{w_py.code("e4", MUL_SRC, size=36)}</div></div>',
   panel=w_py.out("e4-o1", MUL_OUT, size=34)
         + st.card("e4-c1", "rule", "🔑 <code>a, b = b, a</code>: כל הצד הימני מחושב קודם")
         + st.card("e4-c2", "ex", "✏️ שנה: <code>a, b = b, b</code> נותן <code>9 9</code>"))
assert w_py.run(MUL_SRC.replace("a, b = b, a", "a, b = b, b")) == "9 9"

TPX = pp.trace_rows(TRX, ["a", "b"])
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("קוראים: שתי הצבות, ואחריהן שלוש שורות של חיבור וחיסור. אין משתנה זמני."),
    P("עוצרים וחוזים. עצרו את הסרטון וכתבו מה לדעתכם יודפס.", hold=3.0),
    P("שורה ראשונה ושנייה: a הוא ארבע, b הוא שבע.", say="שורה ראשונה ושנייה: a הוא ארבע, b הוא שבע.",
      do=pp.step("x", "xt", TRX, 0) + show("xt-r1")),
    P("שורה שלוש: a מקבל ארבע ועוד שבע, אחד עשר.", say="שורה שלוש: a מקבל ארבע ועוד שבע, אחד עשר.",
      do=pp.step("x", "xt", TRX, 2, prev=(0, 1))),
    P("שורה ארבע: b מקבל אחד עשר פחות שבע, ארבע. הערך הישן של b נשמר בתוך הסכום.",
      say="שורה ארבע: b מקבל אחד עשר פחות שבע, ארבע. הערך הישן של b נשמר בתוך הסכום.", do=pp.step("x", "xt", TRX, 3)),
    P("שורה חמש: a מקבל אחד עשר פחות ארבע, שבע.", say="שורה חמש: a מקבל אחד עשר פחות ארבע, שבע.",
      do=pp.step("x", "xt", TRX, 4)),
    P("ההדפסה: שבע וארבע. הערכים התחלפו, בלי משתנה שלישי.", do=pp.step("x", "xt", TRX, 5) + show("x-o1")),
    P("התשובה: שבע וארבע.", do=pp.unstep("x", "xt", TRX, 5) + show("q-ok-ok", "q-x-same", "q-x-early", "q-x-rev")),
    P("והמלכודת: לעצור אחרי שורה ארבע, כשרואים אחד עשר וארבע. הערך של a משתנה גם בשורה האחרונה.",
      do=show("q-n-early", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code">{w_py.code("x", EXAM_SRC, size=28)}</div>'
         + w_py.table("xt", ["a", "b"], TPX, size=24) + w_py.out("x-o1", EXAM_OUT, size=28) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?")
         + st.options("q", OPTS, notes={"early": "עצרו מוקדם"})
         + st.card("x-c2", "rule", "🔑 עוקבים אחרי <b>כל</b> שורה, עד ההדפסה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: השמה מחשבת קודם את הצד הימני, ורק אז שומרת את התוצאה.", do=show("r-1")),
    P("הצבה כמו q שווה p מעתיקה ערך, לא קשר. שינוי מאוחר לא משפיע.", say="הצבה כמו q שווה p מעתיקה ערך, לא קשר. שינוי מאוחר לא משפיע.", do=show("r-2")),
    P("שתי הצבות, a שווה b ואחר כך b שווה a, לא מחליפות. צריך עותק זמני, או השמה מרובה.",
      say="שתי הצבות, a שווה b ואחר כך b שווה a, לא מחליפות. צריך עותק זמני, או השמה מרובה.", do=show("r-3")),
    P("ולפני כל תשובה: קרא, חזה, הרץ, שנה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 קודם מחשבים את <b>הצד הימני</b>, ואז שומרים")
         + st.card("r-2", "rule", f"🔑 {m('q = p')} מעתיקה <b>ערך</b>, לא קשר")
         + st.card("r-3", "trap", "⚠️ החלפה: עותק זמני, או <code>a, b = b, a</code>")
         + st.card("r-4", "ex", "קרא · חזה · הרץ · שנה")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("P01", "python_primm", "משתנים, השמה והחלפה", SCENES, bank={})
