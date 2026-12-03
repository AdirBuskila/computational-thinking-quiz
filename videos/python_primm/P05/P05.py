# -*- coding: utf-8 -*-
"""P05 · input() מחזירה מחרוזת, והמרות — video script (build: tools/video/vid.py P05).

Source: courses/python_primm/C05.js (goal: predict what happens to input() text, convert it correctly, recognise a failing conversion).
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (bank={}).
Exam-style question (own, original): input "12"; n = input(); total = n + n; half = int(total) // 2; print(total, half).
Plan anchor SAMP-04-Q15 (input "7", x * 3) not used: it is a near twin of C05-Q1 (input "4", x * 2).
Avoided on purpose: every question of the eight python_primm levels (C05: input 4 with x * 2 and int(input()) * 2; float("2.5") + 1 with
int(2.9); int("2.5"); the n = int(text) blank; inputs 3 and 4 with a + b and int(a) + int(b)), the lesson's own examples
(input 7 with x * 2 / int(input()) * 2, the conversion table "12", 3.9, "2.5", str(4) + "1", "5" + 5) and the boss ids
(a = int(input()); b = input(); a * 2, b * 2).
Worked examples (own): input "12" with print(x, type(x)) before and after int(x), and the real TypeError of x + 1 on the string;
input "2.5" with float(input()) * 7 and int() truncating; a table of failing and working conversions (int("abc") is not used: the
table is int("12"), int(" 7 "), int("4.0"), int(float("4.0")), int(""), "7" * "2") with the real message of int("").
Every output, value and error message below is produced by really running the code (w_py.run / expr / err, with stdin).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
import w_python_primm as pp

# ---------------------------------------------------------------- code (verified by running it)
EX1_SRC = """x = input()
print(x, type(x))
x = int(x)
print(x, type(x))"""
EX1_IN = "12"
EX1_OUT = pp.lines(EX1_SRC, EX1_IN + "\n")
assert EX1_OUT == ["12 <class 'str'>", "12 <class 'int'>"]
EX1_MOD_ERR = pp.err("x = input()\nprint(x + 1)", EX1_IN + "\n")
assert EX1_MOD_ERR == 'TypeError: can only concatenate str (not "int") to str'

EX2_SRC = """kg = float(input())
price = kg * 7
print(price, int(price))"""
EX2_IN = "2.5"
EX2_OUT = w_py.check(EX2_SRC, "17.5 17", EX2_IN + "\n")
TR2 = w_py.trace_table(EX2_SRC, ["kg", "price"], EX2_IN + "\n")
assert TR2[0][1] == {"kg": "2.5", "price": None} and TR2[1][1] == {"kg": "2.5", "price": "17.5"}
TP2 = pp.trace_rows(TR2, ["kg", "price"])

CONV = ['int("12")', 'int(" 7 ")', 'int("4.0")', 'int(float("4.0"))', 'int("")', '"7" * "2"']
CONV_ROWS = []
for e in CONV:
    er = pp.err(f"print({e})")
    CONV_ROWS.append([e, er.split(":")[0] if er else w_py.expr(e)])
assert [r[1] for r in CONV_ROWS] == ["12", "7", "ValueError", "4", "ValueError", "TypeError"]
EMPTY_ERR = pp.err('int("")')
assert EMPTY_ERR == "ValueError: invalid literal for int() with base 10: ''"

# exam-style question (own, original)
EXAM_SRC = """n = input()
total = n + n
half = int(total) // 2
print(total, half)"""
EXAM_IN = "12"
EXAM_OUT = w_py.check(EXAM_SRC, "1212 606", EXAM_IN + "\n")
TRX = w_py.trace_table(EXAM_SRC, ["n", "total", "half"], EXAM_IN + "\n")
assert TRX[2][1] == {"n": "'12'", "total": "'1212'", "half": "606"}
TPX = pp.trace_rows(TRX, ["n", "total", "half"])
W_NUM = w_py.run(EXAM_SRC.replace("n = input()", "n = int(input())"), EXAM_IN + "\n")        # added the numbers
W_HALF = w_py.run(EXAM_SRC.replace("int(total)", "int(n)"), EXAM_IN + "\n")                  # halved the single number
W_ERR = w_py.run(EXAM_SRC.replace("int(total)", "total"), EXAM_IN + "\n")                    # no conversion at all
assert (W_NUM, W_HALF, W_ERR) == ("24 12", "1212 6", "EXC:TypeError")
pp.distinct(EXAM_OUT, W_NUM, W_HALF, W_ERR)
OPTS = [("num", m(W_NUM)), ("err", "שגיאה: " + m("TypeError")), ("ok", m(EXAM_OUT)), ("half", m(W_HALF))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מה קורה לקלט שהמשתמש מקליד."),
    P("נראה למה הוא תמיד מחרוזת, איך ממירים אותו, ומתי ההמרה נכשלת."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">P05 · יסודות פייתון: קרא-חזה-הרץ</div><h1>input() מחזירה מחרוזת, והמרות</h1>'
         '<p>לחזות מה קורה לקלט, להמיר אותו נכון, ולזהות המרה שנכשלת.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("הפונקציה input קוראת שורה מהמשתמש, ומחזירה תמיד מחרוזת.", say="הפונקציה אִינְפּוּט קוראת שורה מהמשתמש, ומחזירה תמיד מחרוזת.", do=show("i-c1")),
    P("גם אם הוקלד המספר שתים עשרה, מה שמתקבל הוא הטקסט שתים עשרה, ולא מספר.", do=show("i-c2")),
    P("כדי לחשב צריך להמיר: int לשלם, float לעשרוני, ו-str למחרוזת.",
      say="כדי לחשב צריך להמיר: אִינְט לשלם, פְלוֹאוּט לעשרוני, וסְטְרִינְג למחרוזת.", do=show("i-c3")),
    P("שני כללים: int של מספר עשרוני חותך את החלק העשרוני, ולא מעגל.", do=show("i-c4")),
    P("ושתי שגיאות שונות: ValueError כשהערך לא מתאים להמרה, ו-TypeError כשהטיפוסים לא מתאימים לפעולה.",
      say="ושתי שגיאות שונות: וַאלְיוּ אֶרוֹר כשהערך לא מתאים להמרה, וטַייפּ אֶרוֹר כשהטיפוסים לא מתאימים לפעולה.",
      do=show("i-c5"), hold=0.5),
], stage='<div class="py-stack" style="gap:14px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <code>input()</code> מחזירה <b>תמיד</b> <code>str</code>")
         + st.card("i-c2", "trap", "⚠️ הוקלד <code>12</code>? מתקבל <code>\"12\"</code>, טקסט")
         + st.card("i-c3", "rule", "🔑 <code>int(...)</code> · <code>float(...)</code> · <code>str(...)</code>")
         + st.card("i-c4", "ex", "<code>int(3.9)</code> חותך ל-<code>3</code>")
         + st.card("i-c5", "ex", "<code>ValueError</code>: ערך לא מתאים · <code>TypeError</code>: טיפוסים לא מתאימים")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: קרא וחזה", [
    P("קוראים: התוכנית קוראת קלט, מדפיסה אותו ואת הטיפוס, ממירה, ומדפיסה שוב. המשתמש מקליד שתים עשרה.",
      do=show("e1-code", "e1-in")),
    P("חוזים: מה מדפיסות שתי השורות? עצרו את הסרטון וכתבו.", do=show("e1-q"), hold=2.5),
    P("הקלט מגיע כמחרוזת: שתים עשרה, והטיפוס str. אין כאן מספר.", do=show("e1-m0", "e1-m1", "e1-o0")),
    P("אחרי int של x, אותו ערך הפך למספר שלם: int.", say="אחרי אִינְט של x, אותו ערך הפך למספר שלם.",
      do=hide("e1-m0", "e1-m1", "e1-q") + show("e1-m2", "e1-m3", "e1-o1")),
    P("ועכשיו שנה: מה קורה אם מוסיפים אחת ל-x לפני ההמרה?", say="ועכשיו שנה: מה קורה אם מוסיפים אחת ל-x לפני ההמרה?",
      do=hide("e1-m2", "e1-m3") + show("e1-c1"), hold=2.5),
    P("פייתון עוצרת: אי אפשר להוסיף מספר למחרוזת. זו TypeError, והיא אומרת את זה במפורש.",
      say="פייתון עוצרת: אי אפשר להוסיף מספר למחרוזת. זו טַייפּ אֶרוֹר, והיא אומרת את זה במפורש.",
      do=show("e1-o2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e1-code">{w_py.code("e1", EX1_SRC, size=30)}</div>'
         + "".join(w_py.out(f"e1-o{k}", EX1_OUT[k], size=30) for k in range(2))
         + w_py.out("e1-o2", EX1_MOD_ERR, size=26) + '</div>',
   panel=st.card("e1-in", "ex", f"⌨️ הקלט: {m(EX1_IN)}")
         + st.card("e1-q", "ex", "✋ חזו: מה מודפס?")
         + st.card("e1-c1", "ex", f"✏️ שנה: {m('print(x + 1)')} לפני ההמרה"))

ex2 = Scene("ex2", "דוגמה: float וחיתוך", [
    P("עכשיו מספר עשרוני. המשתמש מקליד שתיים נקודה חמש קילוגרם, והמחיר הוא שבעה לקילוגרם.",
      say="עכשיו מספר עשרוני. המשתמש מקליד שתיים נקודה חמש קילוגרם, והמחיר הוא שבעה לקילוגרם.",
      do=show("e2-code", "e2-in")),
    P("חוזים: מה מדפיסה השורה האחרונה? עצרו וכתבו.", hold=2.5),
    P("float ממירה את שתיים נקודה חמש למספר עשרוני.", say="פְלוֹאוּט ממירה את שתיים נקודה חמש למספר עשרוני.",
      do=pp.step("e2", "e2t", TR2, 0)),
    P("מחיר: שתיים נקודה חמש כפול שבע, שבע עשרה נקודה חמש.", do=pp.step("e2", "e2t", TR2, 1)),
    P("ההדפסה: המחיר המלא, ואחריו int של המחיר.", say="ההדפסה: המחיר המלא, ואחריו אִינְט של המחיר.",
      do=pp.step("e2", "e2t", TR2, 2) + show("e2-o1")),
    P("int חותך את החלק העשרוני: שבע עשרה, לא שמונה עשרה.", say="אִינְט חותך את החלק העשרוני: שבע עשרה, לא שמונה עשרה.",
      do=show("e2-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e2-code">{w_py.code("e2", EX2_SRC, size=30)}</div>'
         + w_py.table("e2t", ["kg", "price"], TP2, size=28) + '</div>',
   panel=st.card("e2-in", "ex", f"⌨️ הקלט: {m(EX2_IN)}") + w_py.out("e2-o1", EX2_OUT, size=34)
         + st.card("e2-c1", "trap", "⚠️ <code>int(17.5)</code> הוא <code>17</code>: חיתוך, לא עיגול"))

ex3 = Scene("ex3", "דוגמה: המרות שנכשלות", [
    P("מתי המרה נכשלת? נחזה לכל ביטוי: תוצאה, או שגיאה.", do=show("e3t-r0")),
    P("int של שתים עשרה במרכאות היא פשוט שתים עשרה. ורווחים מסביב לא מפריעים.", do=show("e3t-r1")),
    P("int של ארבע נקודה אפס נכשלת. זו ValueError: המחרוזת לא נראית כמו מספר שלם.",
      say="אִינְט של ארבע נקודה אפס נכשלת. זו וַאלְיוּ אֶרוֹר: המחרוזת לא נראית כמו מספר שלם.", do=show("e3t-r2")),
    P("הפתרון: קודם float ואחר כך int. ארבע נקודה אפס הופכת לארבע.", say="הפתרון: קודם פְלוֹאוּט ואחר כך אִינְט. ארבע נקודה אפס הופכת לארבע.",
      do=show("e3t-r3")),
    P("וגם מחרוזת ריקה נכשלת: משתמש שרק לחץ על אנטר. וזו שגיאה אמיתית בתוכניות.",
      do=show("e3t-r4", "e3-o1")),
    P("ולבסוף מחרוזת כפול מחרוזת: זו TypeError, כי הטיפוסים לא מתאימים לפעולה.",
      say="ולבסוף מחרוזת כפול מחרוזת: זו טַייפּ אֶרוֹר, כי הטיפוסים לא מתאימים לפעולה.", do=show("e3t-r5", "e3-c1"), hold=0.5),
], stage='<div class="py-stack">' + w_py.table("e3t", ["expression", "result"], CONV_ROWS, size=32)
         + w_py.out("e3-o1", EMPTY_ERR, size=26) + '</div>',
   panel=st.card("e3-c1", "rule", "🔑 <code>ValueError</code>: הערך לא ניתן להמרה · <code>TypeError</code>: הפעולה לא מתאימה לטיפוס"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: הקלט הוא שתים עשרה. מה ידפיס הקוד?", do=show("x-code")),
    P("קוראים: n הוא מחרוזת מהקלט. מחברים אותה לעצמה, ואחר כך ממירים ומחלקים בשתיים.",
      say="קוראים: n הוא מחרוזת מהקלט. מחברים אותה לעצמה, ואחר כך ממירים ומחלקים בשתיים."),
    P("עוצרים וחוזים. עצרו את הסרטון וכתבו מה לדעתכם יודפס.", hold=2.5),
    P("n הוא המחרוזת שתים עשרה. חיבור שתי מחרוזות מדביק אותן: אחת שתיים אחת שתיים.",
      say="n הוא המחרוזת שתים עשרה. חיבור שתי מחרוזות מדביק אותן: אחת שתיים אחת שתיים.",
      do=pp.step("x", "xt", TRX, 0) + show("xt-r1")),
    P("רק עכשיו ממירים: int של המחרוזת הארוכה הוא אלף מאתיים ושתים עשרה, וחילוק שלם בשתיים נותן שש מאות ושש.",
      say="רק עכשיו ממירים: אִינְט של המחרוזת הארוכה הוא אלף מאתיים ושתים עשרה, וחילוק שלם בשתיים נותן שש מאות ושש.",
      do=pp.step("x", "xt", TRX, 2, prev=(0, 1))),
    P("ההדפסה: המחרוזת, אחת שתיים אחת שתיים, ומספר: שש מאות ושש.", do=pp.step("x", "xt", TRX, 3) + show("x-o1")),
    P("התשובה: אחת שתיים אחת שתיים, ושש מאות ושש.", do=pp.unstep("x", "xt", TRX, 3) + show("q-ok-ok", "q-x-num", "q-x-err", "q-x-half")),
    P("והמלכודת: לחשוב ש-n מספר, ולקבל עשרים וארבע ושתים עשרה.", say="והמלכודת: לחשוב ש-n מספר, ולקבל עשרים וארבע ושתים עשרה.",
      do=show("q-n-num", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code">{w_py.code("x", EXAM_SRC, size=28)}</div>'
         + w_py.table("xt", ["n", "total", "half"], TPX, size=24) + w_py.out("x-o1", EXAM_OUT, size=28) + '</div>',
   panel=w_py.stem(f"הקלט: {m(EXAM_IN)}. מה ידפיס הקוד?") + st.options("q", OPTS, notes={"num": "מלכודת"})
         + st.card("x-c2", "rule", "🔑 בלי <code>int</code> הקלט נשאר טקסט"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הפונקציה input מחזירה תמיד מחרוזת.", say="לסיכום: הפונקציה אִינְפּוּט מחזירה תמיד מחרוזת.", do=show("r-1")),
    P("לפני חישוב ממירים: int לשלם, float לעשרוני. int של עשרוני חותך.", say="לפני חישוב ממירים: אִינְט לשלם, פְלוֹאוּט לעשרוני. אִינְט של עשרוני חותך.", do=show("r-2")),
    P("ValueError אומרת שהערך לא מתאים, ו-TypeError אומרת שהטיפוסים לא מתאימים לפעולה.",
      say="וַאלְיוּ אֶרוֹר אומרת שהערך לא מתאים, וטַייפּ אֶרוֹר אומרת שהטיפוסים לא מתאימים לפעולה.", do=show("r-3")),
    P("ולפני כל תשובה: קרא, חזה, הרץ, שנה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 <code>input()</code> → <code>str</code>, תמיד")
         + st.card("r-2", "rule", "🔑 ממירים לפני חישוב: <code>int</code> · <code>float</code>. ו-<code>int(3.9) == 3</code>")
         + st.card("r-3", "trap", "⚠️ <code>ValueError</code> ≠ <code>TypeError</code>")
         + st.card("r-4", "ex", "קרא · חזה · הרץ · שנה")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("P05", "python_primm", "input() מחזירה מחרוזת, והמרות", SCENES, bank={})
