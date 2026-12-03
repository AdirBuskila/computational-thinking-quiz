# -*- coding: utf-8 -*-
"""A04 · בינארי ועשרוני — video script (build: tools/video/vid.py A04).

Source: courses/algo_repr/C04.js (goal: convert binary -> decimal and decimal -> binary).
No real exam bank: the exam scene is an original "שאלה בסגנון מבחן", bank={}.
Exam-style question (own): a = "101", b = "11"; print(a + b) concatenates the strings, then bin(int(a, 2) + int(b, 2)) -> "10111" then "0b1000".
Avoided on purpose: every question of the eight algo_repr levels (C04: 10110, 45, the remainders 1,1,0,0,1, 100000,
print(bin(6), int("110", 2) + 1); C05: 1101 + 1011, 5 and 6 bits, 300 players, 1A), and the lesson's own examples (1011 = 11, 13 -> 1101,
1000 = 8).
Worked examples (own): binary 100101 = 37 by place values; 42 -> 101010 by repeated //2 (table of remainders, bits are
prepended); bin(42), int("101010", 2), bin(42)[2:].
Every output and table row is produced by really running the code (w_py.run / check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
from w_algo_repr import say_digits

# ---------------------------------------------------------------- example 1: binary -> decimal, 100101
B1 = "100101"
PLACES = [32, 16, 8, 4, 2, 1]
VALS = [int(c) * v for c, v in zip(B1, PLACES)]
assert VALS == [32, 0, 0, 4, 0, 1] and sum(VALS) == 37 == int(B1, 2)
PV_ROWS = [list(B1), [str(v) for v in VALS]]
INT_SRC = 'print(int("100101", 2))'
INT_OUT = w_py.check(INT_SRC, "37")
assert w_py.run('print(int("100101"))') == "100101"

# ---------------------------------------------------------------- example 2: decimal -> binary, 42
DIV_SRC = """n = 42
s = ""
while n > 0:
    s = str(n % 2) + s
    n = n // 2
print(s)"""
DIV_OUT = w_py.check(DIV_SRC, "101010")
DIV_ROWS, n_, s_ = [], 42, ""
while n_ > 0:
    r_ = n_ % 2
    s_ = str(r_) + s_
    DIV_ROWS.append([str(n_), str(r_), s_, str(n_ // 2)])
    n_ //= 2
assert s_ == "101010" == DIV_OUT and len(DIV_ROWS) == 6
assert [r[1] for r in DIV_ROWS] == ["0", "1", "0", "1", "0", "1"] and 32 + 8 + 2 == 42
assert [r[0] for r in DIV_ROWS] == ["42", "21", "10", "5", "2", "1"] and DIV_ROWS[-1][3] == "0"

# ---------------------------------------------------------------- example 3: bin / int
TOOLS_SRC = """print(bin(42))
print(int("101010", 2))
print(bin(42)[2:])"""
TOOLS_OUT = w_py.run(TOOLS_SRC).split("\n")
assert TOOLS_OUT == ["0b101010", "42", "101010"]

# ---------------------------------------------------------------- exam-style question (own)
EXAM_SRC = """a = "101"
b = "11"
print(a + b)
print(bin(int(a, 2) + int(b, 2)))"""
EXAM_OUT = w_py.run(EXAM_SRC).split("\n")
assert EXAM_OUT == ["10111", "0b1000"] and int("101", 2) + int("11", 2) == 8
EX_OPTS = [("t1", ("8", "0b1000")), ("ok", ("10111", "0b1000")), ("t2", ("10111", "1000")), ("t3", ("10111", "8"))]
assert EX_OPTS[1][1] == tuple(EXAM_OUT) and len({v for _, v in EX_OPTS}) == 4
assert w_py.run('print(bin(8)[2:])') == "1000"
OPTS = [(k, f"{m(a)} ואז {m(b)}") for k, (a, b) in EX_OPTS]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לעבור בין מספר בינארי למספר עשרוני."),
    P("נעשה את זה בשתי דרכים: ביד, ובעזרת פייתון."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">A04 · חשיבה אלגוריתמית</div><h1>בינארי ועשרוני</h1>'
         '<p>להמיר מספר מבינארי לעשרוני ומעשרוני לבינארי.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("המחשב שומר הכול בביטים: כל ביט הוא אפס או אחת."),
    P("בבסיס עשר כל מקום שווה פי עשרה מהמקום שמימינו. בבסיס שתיים, פי שניים.", do=show("i-c1")),
    P("לכן ערכי המקומות הם אחת, שתיים, ארבע, שמונה, שש עשרה, ושלושים ושתיים.", do=show("i-c2")),
    P("מבינארי לעשרוני: מחברים את ערכי המקומות שבהם יש אחת.", do=show("i-c3")),
    P("מעשרוני לבינארי: מחלקים בשתיים שוב ושוב, ורושמים את השאריות.", do=show("i-c4")),
    P("בשני הכיוונים אפשר לבדוק את התשובה: ממירים בחזרה ומשווים.", do=show("i-c5"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 בבסיס 2 כל מקום שווה <b>פי 2</b> מהמקום מימינו")
         + st.card("i-c2", "ex", "ערכי המקומות: 1, 2, 4, 8, 16, 32, …")
         + st.card("i-c3", "rule", "🔑 בינארי → עשרוני: <b>מחברים</b> את המקומות עם 1")
         + st.card("i-c4", "rule", "🔑 עשרוני → בינארי: <b>מחלקים ב-2</b> ורושמים שאריות")
         + st.card("i-c5", "trap", "⚠️ תמיד בודקים: ממירים בחזרה ומשווים")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: בינארי לעשרוני", [
    P("נתחיל מבינארי לעשרוני. בכותרת הטבלה ערכי המקומות, מהגדול לקטן.", do=show("a-tb")),
    P(f"המספר הבינארי: {say_digits(B1)}. כל ביט עומד מתחת למקום שלו.", do=show("a-r0", "a-c1")),
    P("מכפילים כל ביט בערך המקום: אחת כפול שלושים ושתיים, וכן הלאה. אפס נותן אפס.", do=show("a-r1")),
    P("נשארו שלושים ושתיים, ארבע ואחת.", do=show("a-c2")),
    P("שלושים ושתיים ועוד ארבע ועוד אחת, שלושים ושבע.", do=show("a-c3")),
    P(f"פייתון עושה את זה לבד: {m('int')} של המחרוזת, עם בסיס שתיים.", do=show("a-code", "a-o1"),
      say="פייתון עושה את זה לבד: אִינְט של המחרוזת, ואחריה הבסיס, שתיים."),
    P("בלי הבסיס, אינט תקרא את המחרוזת כמספר עשרוני: מאה אלף מאה ואחד.", do=show("a-c4"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="a-tb" class="h">{w_py.table("a", [str(v) for v in PLACES], PV_ROWS, size=34)}</div>'
         + f'<div id="a-code" class="h">{w_py.code("ac", INT_SRC, size=34)}</div>' + w_py.out("a-o1", INT_OUT, size=34) + '</div>',
   panel=st.card("a-c1", "ex", f"הבינארי: <b>{B1}</b>")
         + st.card("a-c2", "rule", f"🔑 מחברים רק את המקומות עם <b>1</b>: {m('32 + 4 + 1')}")
         + st.card("a-c3", "ex", "<b>37</b>")
         + st.card("a-c4", "trap", f"⚠️ בלי הבסיס, {m('int(s)')} קוראת עשרוני: 100101"))
ex1.stage = ex1.stage.replace('id="a-r', 'id="a-r')

ex2 = Scene("ex2", "דוגמה: עשרוני לבינארי", [
    P("עכשיו בכיוון ההפוך: המספר ארבעים ושתיים. מחלקים בשתיים ורושמים שארית.", do=show("b-code", "b-tb")),
    P("ארבעים ושתיים: שארית אפס, והמנה היא עשרים ואחת.", do=show("b-m3", "b-m4", "b-r0", "b-a0")),
    P("עשרים ואחת: שארית אחת, מנה עשר.", do=hide("b-a0") + show("b-r1", "b-a1")),
    P("עשר: שארית אפס, מנה חמש.", do=hide("b-a1") + show("b-r2", "b-a2")),
    P("חמש: שארית אחת, מנה שתיים. ושתיים: שארית אפס, מנה אחת.", do=hide("b-a2") + show("b-r3", "b-r4", "b-a4")),
    P("אחת: שארית אחת, מנה אפס. עכשיו התנאי נכשל והלולאה נגמרת.", do=hide("b-a4") + show("b-r5", "b-a5", "b-o1", "b-m5")),
    P("שימו לב: השארית הראשונה היא הביט הימני. לכן כל ביט חדש נכתב משמאל.",
      do=show("b-c1"), say="שימו לב: השארית הראשונה היא הביט הימני. לכן כל ביט חדש נכתב משמאל, לפני מה שכבר יש."),
    P("התוצאה: אחת, אפס, אחת, אפס, אחת, אפס. בדיקה: שלושים ושתיים, ועוד שמונה, ועוד שתיים, ארבעים ושתיים.",
      do=show("b-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="b-code" class="h">{w_py.code("b", DIV_SRC, size=28)}</div>'
         + f'<div id="b-tb" class="h">{w_py.table("bt", ["n", "n % 2", "s", "n // 2"], DIV_ROWS, size=26)}</div>'
         + w_py.out("b-o1", DIV_OUT, size=28) + '</div>',
   panel=st.card("b-c1", "trap", "⚠️ השארית הראשונה = הביט הימני: <b>מוסיפים משמאל</b>")
         + st.card("b-c2", "rule", f"🔑 בדיקה: {m('32 + 8 + 2 = 42')}"))
ex2.stage = ex2.stage.replace('id="bt-', 'id="b-')

ex3 = Scene("ex3", "דוגמה: bin ו-int", [
    P("לפייתון יש שתי פונקציות מוכנות להמרה.", do=show("c-code")),
    P(f"{m('bin')} של ארבעים ושתיים מחזירה מחרוזת, והיא מתחילה באפס ב.",
      do=show("c-m0", "c-o0"), say="בִּין של ארבעים ושתיים מחזירה מחרוזת, והיא מתחילה באפס בי."),
    P("הקידומת רק מסמנת שזה בינארי. היא לא חלק מהמספר.", do=show("c-c1")),
    P(f"{m('int')} עם בסיס שתיים עושה את ההפך: מחרוזת בינארית הופכת למספר.", do=hide("c-m0") + show("c-m1", "c-o1"),
      say="אִינְט עם בסיס שתיים עושה את ההפך: מחרוזת בינארית הופכת למספר."),
    P("ואם רוצים רק את הביטים, חותכים את שני התווים הראשונים.", do=hide("c-m1") + show("c-m2", "c-o2")),
    P("שימו לב: גם התוצאה הזו היא מחרוזת, לא מספר.", do=show("c-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="c-code" class="h">{w_py.code("c", TOOLS_SRC, size=34)}</div>'
         + w_py.out("c-o0", TOOLS_OUT[0], size=34) + w_py.out("c-o1", TOOLS_OUT[1], size=34)
         + w_py.out("c-o2", TOOLS_OUT[2], size=34) + '</div>',
   panel=st.card("c-c1", "ex", "הקידומת <b>0b</b> = ״זה בינארי״")
         + st.card("c-c2", "trap", "⚠️ ההמרה לבינארי מחזירה <b>מחרוזת</b>"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("שני משתנים, והם מחרוזות: אחת אפס אחת, ואחת אחת.", do=show("x-m0", "x-m1")),
    P("השורה הראשונה מדפיסה פלוס בין שתי מחרוזות. זה שרשור: מדביקים אחת אחרי השנייה.",
      do=hide("x-m0", "x-m1") + show("x-m2", "x-o1")),
    P("יוצא אחת אפס אחת אחת אחת. אף חישוב לא נעשה.", do=show("x-x2")),
    P("בשורה האחרונה ממירים כל מחרוזת למספר: חמש ושלוש, וביחד שמונה.", do=hide("x-m2", "x-x2") + show("x-m3")),
    P("ואז בִּין של שמונה: אפס ב, ואחריו אחת ושלושה אפסים.", do=show("x-o2"),
      say="ואז בִּין של שמונה: אפס בי, ואחריו אחת ושלושה אפסים."),
    P("התשובה: אחת אפס אחת אחת אחת, ואז אפס ב אחת אפס אפס אפס.", do=show("q-ok-ok", "q-x-t1", "q-x-t2", "q-x-t3"),
      say="התשובה: אחת אפס אחת אחת אחת, ואז אפס בי אחת אפס אפס אפס."),
    P("והמלכודת: פלוס על מחרוזות מדביק, ופלוס על מספרים מחבר. צריך קודם להמיר.",
      do=show("x-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("x", EXAM_SRC, size=34)}</div>'
         + w_py.out("x-o1", EXAM_OUT[0], size=34) + w_py.out("x-o2", EXAM_OUT[1], size=34) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS)
         + st.card("x-c1", "trap", "⚠️ <b>+</b> על מחרוזות מדביק, על מספרים מחבר"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בבסיס שתיים כל מקום שווה פי שניים.", do=show("rc-1")),
    P("מבינארי לעשרוני מחברים את ערכי המקומות שבהם יש אחת.", do=show("rc-2")),
    P("מעשרוני לבינארי מחלקים בשתיים וקוראים את השאריות מהאחרונה אל הראשונה.", do=show("rc-3")),
    P("ובפייתון: אינט עם בסיס שתיים נותנת מספר, ובין נותנת מחרוזת. נתראה בשלב הבא.",
      do=show("rc-4"), hold=0.6, say="ובפייתון: אִינְט עם בסיס שתיים נותנת מספר, ובִּין נותנת מחרוזת. נתראה בשלב הבא."),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("rc-1", "rule", "🔑 בבסיס 2: ערכי המקומות 1, 2, 4, 8, …")
         + st.card("rc-2", "rule", "🔑 בינארי → עשרוני: <b>מחברים</b> ערכי מקומות")
         + st.card("rc-3", "rule", "🔑 עשרוני → בינארי: <b>÷ 2</b>, שאריות מהסוף להתחלה")
         + st.card("rc-4", "trap", "⚠️ <b>bin</b> מחזירה מחרוזת עם 0b, <b>int(s, 2)</b> מספר")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("A04", "algo_repr", "בינארי ועשרוני", SCENES, bank={})
