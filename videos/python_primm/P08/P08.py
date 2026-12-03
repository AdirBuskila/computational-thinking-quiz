# -*- coding: utf-8 -*-
"""P08 · אתגר הסיום: חזו את הפלט — video script (build: tools/video/vid.py P08).

Source: courses/python_primm/C08.js (boss; goal: solve exam-style "what does the code print" questions on arithmetic, types, input and print).
This app has NO real exam bank: the three questions are original "שאלות בסגנון מבחן" (bank={}), solved here as a walkthrough:
  Q1 arithmetic with a negative: a = -17; b = 5; print(a // b * b + a % b, a / b)  -> -17 -3.4
  Q2 input, types, sep: input "9"; n = input(); k = int(n) // 2; print(n + "!", k, type(k), sep=", ")  -> 9!, 4, <class 'int'>
  Q3 a short trace: s = "ab"; n = len(s) + 1; s = s * n + s[-1]; n = n ** 2 % 5; print(s, n)  -> abababb 4
Plan anchors SAMP-04-Q18 + Q20 + Q4 not used: Q18 (input 7, f"{x} * 2 = {x * 2}") is a twin of C05-Q1 / C06-Q5, Q20 is a string-sum bug
close to C07-Q4, and Q4 (type(7 / 7), type(7 // 7)) is close to C02-Q3.
Avoided on purpose: the six boss bank items (SAMP-04-Q7, Q8, Q12, Q16, Q17, Q21: -7 // 2 and -7 % 2; 2 ** 3 ** 2 and -2 ** 2; "5" + 5;
a = int(input()) with b = input(); sep="-" end="!"; the seconds-to-minutes bug) and every question of the eight python_primm levels.
Every output, step value and wrong option below is produced by really running the code (w_py.run / expr / trace_table).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
import w_python_primm as pp

# ---------------------------------------------------------------- Q1
Q1_SRC = """a = -17
b = 5
print(a // b * b + a % b, a / b)"""
Q1_OUT = w_py.check(Q1_SRC, "-17 -3.4")
Q1_STEPS = [("a // b", "-17 // 5", "-4"), ("-4 * b", "-4 * 5", "-20"), ("a % b", "-17 % 5", "3"),
            ("-20 + 3", "-20 + 3", "-17"), ("a / b", "-17 / 5", "-3.4")]
Q1_ROWS = []
for lab, e, v in Q1_STEPS:
    assert w_py.expr(e) == v, e
    Q1_ROWS.append([lab, v])
Q1_W = [w_py.run(Q1_SRC.replace("a // b * b + a % b", "a // b * b")),                       # forgot the remainder
        w_py.run(Q1_SRC.replace("a // b * b + a % b", "int(a / b) * b + a % b")),          # rounded toward zero
        w_py.run(Q1_SRC.replace("a / b", "a // b"))]                                      # // where / was written
assert Q1_W == ["-20 -3.4", "-12 -3.4", "-17 -4"]
pp.distinct(Q1_OUT, *Q1_W)
Q1_OPTS = [("w2", m(Q1_W[1])), ("ok", m(Q1_OUT)), ("w1", m(Q1_W[0])), ("w3", m(Q1_W[2]))]

# ---------------------------------------------------------------- Q2
Q2_SRC = """n = input()
k = int(n) // 2
print(n + "!", k, type(k), sep=", ")"""
Q2_IN = "9"
Q2_OUT = w_py.check(Q2_SRC, "9!, 4, <class 'int'>", Q2_IN + "\n")
TR2 = w_py.trace_table(Q2_SRC, ["n", "k"], Q2_IN + "\n")
assert [r for _, r in TR2][1] == {"n": "'9'", "k": "4"}
TP2 = pp.trace_rows(TR2, ["n", "k"])
Q2_W = [w_py.run(Q2_SRC.replace("// 2", "/ 2"), Q2_IN + "\n"),                              # / instead of //
        w_py.run(Q2_SRC.replace(', sep=", "', ""), Q2_IN + "\n"),                          # forgot sep
        w_py.run(Q2_SRC.replace("type(k)", "type(n)"), Q2_IN + "\n")]                      # type of the input
assert Q2_W == ["9!, 4.5, <class 'float'>", "9! 4 <class 'int'>", "9!, 4, <class 'str'>"]
pp.distinct(Q2_OUT, *Q2_W)
Q2_OPTS = [("nosep", m(Q2_W[1])), ("flt", m(Q2_W[0])), ("ty", m(Q2_W[2])), ("ok", m(Q2_OUT))]

# ---------------------------------------------------------------- Q3
Q3_SRC = """s = "ab"
n = len(s) + 1
s = s * n + s[-1]
n = n ** 2 % 5
print(s, n)"""
Q3_OUT = w_py.check(Q3_SRC, "abababb 4")
TR3 = w_py.trace_table(Q3_SRC, ["s", "n"])
assert [r for _, r in TR3][2] == {"s": "'abababb'", "n": "3"} and [r for _, r in TR3][3]["n"] == "4"
TP3 = pp.trace_rows(TR3, ["s", "n"])
Q3_W = [w_py.run(Q3_SRC.replace(" + s[-1]", "")),                                          # forgot the last letter
        w_py.run(Q3_SRC.replace("n ** 2", "n * 2")),                                       # * instead of **
        w_py.run(Q3_SRC.replace(" % 5", ""))]                                              # forgot the remainder
assert Q3_W == ["ababab 4", "abababb 1", "abababb 9"]
pp.distinct(Q3_OUT, *Q3_W)
Q3_OPTS = [("w3", m(Q3_W[2])), ("w1", m(Q3_W[0])), ("ok", m(Q3_OUT)), ("w2", m(Q3_W[1]))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה אתגר הסיום של קורס יסודות פייתון."),
    P("נפתור יחד שלוש שאלות בסגנון מבחן: חשבון, קלט והדפסה, ומעקב אחרי תוכנית קצרה."),
    P("בכל שאלה נעצור כדי לחזות, ורק אחר כך נראה את הפתרון.", hold=0.4),
], stage='<div class="kicker">P08 · יסודות פייתון: קרא-חזה-הרץ</div><h1>אתגר הסיום: חזו את הפלט</h1>'
         '<p>שאלות "מה ידפיס הקוד" בסגנון מבחן על חשבון, טיפוסים, קלט והדפסה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לפני כל שאלה, ארבע בדיקות קצרות."),
    P("חשבון: חילוק שלם מעגל כלפי מטה, חזקה לפני כפל, והשארית לוקחת את הסימן של המחלק.", do=show("i-c1")),
    P("טיפוסים: הקלט הוא תמיד מחרוזת, חילוק רגיל נותן עשרוני, ומחרוזת עם מספר אומרת הדבקה או חזרה.", do=show("i-c2")),
    P("הדפסה: sep בין ערכים, end בסוף, ו-f שמחשבת בתוך הסוגריים.", say="הדפסה: סֶפּ בין ערכים, אֶנְד בסוף, ואֶף שמחשבת בתוך הסוגריים.", do=show("i-c3")),
    P("ובשאלה ארוכה, עוקבים עם טבלה, ורושמים את הערך החדש אחרי כל שורה.", do=show("i-c4")),
    P("קודם חוזים, ורק אחר כך בוחרים תשובה.", do=show("i-c5"), hold=0.5),
], stage='<div class="py-stack" style="gap:14px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 חשבון: <code>//</code> כלפי מטה · <code>**</code> לפני <code>*</code> · <code>%</code> עם סימן המחלק")
         + st.card("i-c2", "rule", "🔑 טיפוסים: <code>input()</code> → <code>str</code> · <code>/</code> → <code>float</code>")
         + st.card("i-c3", "rule", "🔑 הדפסה: <code>sep</code> בין · <code>end</code> בסוף · <code>f\"{ }\"</code> מחשבת")
         + st.card("i-c4", "ex", "מעקב: טבלה, ערך חדש אחרי כל שורה")
         + st.card("i-c5", "trap", "⚠️ קודם <b>חוזים</b>, אחר כך בוחרים")
         + '</div>', layout="full")

q1 = Scene("q1", "שאלה 1: חשבון", [
    P("שאלה ראשונה, בסגנון מבחן: מה ידפיס הקוד?", do=show("x1-code")),
    P("קוראים: מספר שלילי, והדפסה של שני ביטויים. הראשון מרכיב מחדש את המספר מהמנה ומהשארית."),
    P("עוצרים וחוזים. עצרו וכתבו שני מספרים.", hold=2.5),
    P("חילוק שלם: מינוס שבע עשרה חלקי חמש הוא מינוס שלוש נקודה ארבע, ומעגלים כלפי מטה: מינוס ארבע.", do=show("x1t-r0")),
    P("כפול חמש: מינוס עשרים. והשארית: שלוש, כי מינוס עשרים ועוד שלוש הוא מינוס שבע עשרה.", do=show("x1t-r1", "x1t-r2")),
    P("סכום החלקים חוזר בדיוק למספר: מינוס שבע עשרה. כך זה חייב לצאת.", do=show("x1t-r3")),
    P("הביטוי השני הוא חילוק רגיל: מינוס שלוש נקודה ארבע.", do=show("x1t-r4", "x1-o1")),
    P("התשובה: מינוס שבע עשרה, ומינוס שלוש נקודה ארבע.", do=show("q1-ok-ok", "q1-x-w1", "q1-x-w2", "q1-x-w3")),
    P("והמלכודות: לעגל כלפי אפס ולקבל מינוס שלוש, או לשכוח את השארית.", do=show("q1-n-w2", "x1-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x1-code">{w_py.code("x1", Q1_SRC, size=28)}</div>'
         + w_py.table("x1t", ["step", "value"], Q1_ROWS, size=26) + w_py.out("x1-o1", Q1_OUT, size=28) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q1", Q1_OPTS, notes={"w2": "עיגול כלפי אפס"})
         + st.card("x1-c2", "rule", "🔑 <code>//</code> כלפי <b>מטה</b>"))

q2 = Scene("q2", "שאלה 2: קלט והדפסה", [
    P("שאלה שנייה: הקלט הוא תשע. מה ידפיס הקוד?", do=show("x2-code")),
    P("קוראים: n מגיע מהקלט, k הוא חצי ממנו, וההדפסה כוללת שלושה ערכים עם sep.", say="קוראים: n מגיע מהקלט, k הוא חצי ממנו, וההדפסה כוללת שלושה ערכים עם סֶפּ."),
    P("עוצרים וחוזים. שימו לב לטיפוס של כל ערך.", hold=2.5),
    P("n הוא המחרוזת תשע. אחרי int וחילוק שלם בשתיים, k הוא ארבע.", say="n הוא המחרוזת תשע. אחרי אִינְט וחילוק שלם בשתיים, k הוא ארבע.",
      do=pp.step("x2", "x2t", TR2, 0) + show("x2t-r1")),
    P("הערך הראשון בהדפסה: המחרוזת תשע עם סימן קריאה. שתי מחרוזות, ולכן הדבקה.", do=pp.step("x2", "x2t", TR2, 2, prev=(0, 1)) + show("x2-o1")),
    P("הערך השני הוא ארבע. הערך השלישי הוא הטיפוס של k: מספר שלם, אז int.", say="הערך השני הוא ארבע. הערך השלישי הוא הטיפוס של k: מספר שלם, אז אִינְט."),
    P("ובין הערכים מופיעים פסיק ורווח, בגלל sep.", say="ובין הערכים מופיעים פסיק ורווח, בגלל סֶפּ.", do=show("x2-c1")),
    P("התשובה: תשע וסימן קריאה, ארבע, וטיפוס int.", say="התשובה: תשע וסימן קריאה, ארבע, וטיפוס אִינְט.",
      do=show("q2-ok-ok", "q2-x-nosep", "q2-x-flt", "q2-x-ty")),
    P("והמלכודות: חילוק רגיל במקום חילוק שלם נותן ארבע נקודה חמש, והטיפוס של n הוא מחרוזת.",
      do=show("q2-n-flt", "x2-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x2-code">{w_py.code("x2", Q2_SRC, size=28)}</div>'
         + w_py.table("x2t", ["n", "k"], TP2, size=26) + w_py.out("x2-o1", Q2_OUT, size=26) + '</div>',
   panel=w_py.stem(f"הקלט: {m(Q2_IN)}. מה ידפיס הקוד?") + st.options("q2", Q2_OPTS, notes={"flt": "חילוק רגיל"})
         + st.card("x2-c1", "ex", f"{m('sep')} הוא פסיק ורווח, ומודפס בין הערכים")
         + st.card("x2-c2", "rule", "🔑 <code>input()</code> היא <code>str</code>, ו-<code>//</code> של שלמים נותן <code>int</code>"))

q3 = Scene("q3", "שאלה 3: מעקב אחרי תוכנית", [
    P("שאלה שלישית: מעקב אחרי תוכנית קצרה. מה ידפיס הקוד?", do=show("x3-code")),
    P("קוראים: מחרוזת ומספר, שלוש השמות, וההדפסה שלהם בסוף."),
    P("עוצרים וחוזים. בנו טבלה, עם עמודה לכל משתנה.", hold=2.5),
    P("שורה ראשונה: s הוא המחרוזת ab. שורה שנייה: n הוא אורך המחרוזת ועוד אחת, שלוש.",
      say="שורה ראשונה: s הוא המחרוזת אֵיי בִּי. שורה שנייה: n הוא אורך המחרוזת ועוד אחת, שלוש.",
      do=pp.step("x3", "x3t", TR3, 0) + show("x3t-r1")),
    P("שורה שלישית: כוכבית לפני פלוס. ab שלוש פעמים, ואחר כך מוסיפים את התו האחרון, b.",
      say="שורה שלישית: כוכבית לפני פלוס. אֵיי בִּי שלוש פעמים, ואחר כך מוסיפים את התו האחרון, בִּי.",
      do=pp.step("x3", "x3t", TR3, 2, prev=(0, 1))),
    P("שורה רביעית: חזקה קודם, תשע, ואז שארית בחמש: ארבע.", do=pp.step("x3", "x3t", TR3, 3)),
    P("שימו לב: לשורה הרביעית יש את n הנוכחי, שלוש, ולא את הערך מההתחלה.", do=pp.step("x3", "x3t", TR3, 4) + show("x3-o1")),
    P("התשובה: abababb וארבע.", say="התשובה: אֵיי בִּי אֵיי בִּי אֵיי בִּי בִּי, וארבע.",
      do=pp.unstep("x3", "x3t", TR3, 4) + show("q3-ok-ok", "q3-x-w1", "q3-x-w2", "q3-x-w3")),
    P("והמלכודות: להתעלם מהתו האחרון, לחשב כפול במקום חזקה, או לשכוח את השארית.",
      do=show("q3-n-w2", "x3-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x3-code">{w_py.code("x3", Q3_SRC, size=28)}</div>'
         + w_py.table("x3t", ["s", "n"], TP3, size=26) + w_py.out("x3-o1", Q3_OUT, size=28) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q3", Q3_OPTS, notes={"w2": "כפול, לא חזקה"})
         + st.card("x3-c2", "rule", "🔑 טבלה: ערך <b>חדש</b> אחרי כל שורה"))

recap = Scene("recap", "סיכום", [
    P("סיימתם את יסודות פייתון. נזכיר מה לוקחים לשאלות הבאות."),
    P("חשבון: חילוק שלם כלפי מטה, חזקה לפני כפל, ושארית עם סימן המחלק.", do=show("r-1")),
    P("טיפוסים: הקלט הוא מחרוזת, וחילוק רגיל נותן עשרוני. הדפסה: sep בין, end בסוף.",
      say="טיפוסים: הקלט הוא מחרוזת, וחילוק רגיל נותן עשרוני. הדפסה: סֶפּ בין, אֶנְד בסוף.", do=show("r-2")),
    P("ובכל שאלה: קרא, חזה, הרץ, שנה. בשלב הבא נתחיל בתנאים ובלולאות.", do=show("r-3"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 <code>//</code> כלפי מטה · <code>**</code> לפני <code>*</code> · <code>%</code> עם סימן המחלק")
         + st.card("r-2", "rule", "🔑 <code>input()</code> → <code>str</code> · <code>/</code> → <code>float</code> · <code>sep</code> · <code>end</code>")
         + st.card("r-3", "ex", "קרא · חזה · הרץ · שנה")
         + '</div>', layout="full")

SCENES = [title, idea, q1, q2, q3, recap]
w_py.no_latin(SCENES)
VIDEO = Video("P08", "python_primm", "אתגר הסיום: חזו את הפלט", SCENES, bank={})
