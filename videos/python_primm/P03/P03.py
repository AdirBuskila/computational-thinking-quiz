# -*- coding: utf-8 -*-
"""P03 · חשבון: / // % ** ושליליים — video script (build: tools/video/vid.py P03).

Source: courses/python_primm/C03.js (goal: compute / // % ** in Python, negatives and order of operations included).
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (bank={}).
Exam-style question (own, original): n = 8265; print(n % 100 // 10, -n // 1000), with a step table (65, 6, -8265, -8.265, -9).
Plan anchor SAMP-04-Q9 (10 - 4 / 2 * 3) not used: it is a quiz-style precedence item close to C03-Q5 / the lesson's 10 - 4 / 2.
Avoided on purpose: every question of the eight python_primm levels (C03: 7 / 2, 7 // 2, 7 % 2; -9 // 4, -9 % 4; -3 ** 2, (-3) ** 2;
4827 // 10 % 10; 1 + 2 * 3 ** 2 // 4; 8 / 4, 8 // 4.0, 2 ** 3), the lesson's own examples (-7 // 2, -7 % 2, 2 ** 3 ** 2, -2 ** 2,
10 - 4 / 2, 4827) and the boss ids (-7 // 2, -7 % 2; 2 ** 3 ** 2, -2 ** 2).
Worked examples (own): 23 / 5, 23 // 5, 23 % 5, 2 ** 5 and the identity 5 * (23 // 5) + 23 % 5; a table of -13 // 5, 13 // -5,
-13 // -5 with remainders and the check q * b + r == a; 2 + 3 * 4 ** 2 // 5 reduced step by step (and with brackets);
the digits of 7391 with % 10 and // 10 (also // 100 % 10, // 1000).
Every output, table value and reduction below is produced by really running the code (w_py.run / expr).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
import w_python_primm as pp

# ---------------------------------------------------------------- code (verified by running it)
EX1_SRC = """print(23 / 5)
print(23 // 5)
print(23 % 5)
print(2 ** 5)"""
EX1_OUT = pp.lines(EX1_SRC)
assert EX1_OUT == ["4.6", "4", "3", "32"]
EX1_MOD_E = "5 * (23 // 5) + 23 % 5"
EX1_MOD = w_py.run(f"print({EX1_MOD_E})")
assert EX1_MOD == "23"

NEG = [(-13, 5), (13, -5), (-13, -5)]
NEG_ROWS = []
for a, b in NEG:
    q, r = int(w_py.expr(f"{a} // {b}")), int(w_py.expr(f"{a} % {b}"))
    assert q * b + r == a
    NEG_ROWS.append([str(a), str(b), str(q), str(r), str(q * b + r)])
assert [r[2:4] for r in NEG_ROWS] == [["-3", "2"], ["-3", "-2"], ["2", "-3"]]
assert w_py.expr("-13 / 5") == "-2.6"

PREC = [("2 + 3 * 4 ** 2 // 5", None), ("2 + 3 * 16 // 5", None), ("2 + 48 // 5", None), ("2 + 9", None), ("11", None)]
for e, _ in PREC:
    assert w_py.expr(e) == "11", e                      # every line of the reduction really has the same value
PREC_ROWS = [[e] for e, _ in PREC]
PREC_SRC = "print(2 + 3 * 4 ** 2 // 5)"
PREC_OUT = w_py.check(PREC_SRC, "11")
PREC_MOD = "print((2 + 3) * 4 ** 2 // 5)"
PREC_MOD_OUT = w_py.run(PREC_MOD)
assert PREC_MOD_OUT == "16"

DIG_SRC = """n = 7391
print(n % 10)
print(n // 10)
print(n // 10 % 10)
print(n // 100 % 10)"""
DIG_OUT = pp.lines(DIG_SRC)
assert DIG_OUT == ["1", "739", "9", "3"]
assert w_py.run("n = 7391\nprint(n // 1000)") == "7"

# exam-style question (own, original)
EXAM_SRC = """n = 8265
print(n % 100 // 10, -n // 1000)"""
EXAM_OUT = w_py.check(EXAM_SRC, "6 -9")
STEPS = [("n % 100", "65"), ("65 // 10", "6"), ("-n", "-8265"), ("-8265 / 1000", "-8.265"), ("-8265 // 1000", "-9")]
EXAM_ROWS = []
for e, v in STEPS:
    assert w_py.expr(e.replace("n", "8265")) == v, e
    EXAM_ROWS.append([e, v])
W_TRUNC = w_py.run("n = 8265\nprint(n % 100 // 10, -(n // 1000))")       # rounding toward zero instead of down
W_NODIV = w_py.run("n = 8265\nprint(n % 100, -n // 1000)")               # forgot the // 10
W_ONES = w_py.run("n = 8265\nprint(n % 10, -n // 1000)")                 # ones digit instead of tens
assert (W_TRUNC, W_NODIV, W_ONES) == ("6 -8", "65 -9", "5 -9")
pp.distinct(EXAM_OUT, W_TRUNC, W_NODIV, W_ONES)
OPTS = [("trunc", m(W_TRUNC)), ("nodiv", m(W_NODIV)), ("ok", m(EXAM_OUT)), ("ones", m(W_ONES))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד חשבון בפייתון: חילוק, חילוק שלם, שארית וחזקה."),
    P("נבין מה קורה עם מספרים שליליים, ובאיזה סדר פייתון מחשבת."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">P03 · יסודות פייתון: קרא-חזה-הרץ</div><h1>חשבון: / // % ** ושליליים</h1>'
         '<p>לחשב חילוק, חילוק שלם, שארית וחזקה, כולל שליליים וסדר פעולות.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("ארבעה אופרטורים: חילוק רגיל נותן תמיד עשרוני, חילוק שלם נותן את המנה, והשארית היא מה שנשאר.",
      do=show("i-c1")),
    P("החילוק השלם מעגל כלפי מטה, לכיוון מינוס אינסוף, וזה חשוב במספרים שליליים.", do=show("i-c2")),
    P("יש קשר קבוע: המספר שווה למנה כפול המחלק, ועוד השארית.", do=show("i-c3")),
    P("וסדר הפעולות: קודם חזקה, אחריה מינוס צמוד למספר, אחר כך כפל וחילוקים משמאל לימין, ובסוף חיבור וחיסור.",
      do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:16px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <code>/</code> עשרוני · <code>//</code> חילוק שלם · <code>%</code> שארית · <code>**</code> חזקה")
         + st.card("i-c2", "trap", "⚠️ <code>//</code> מעגל <b>כלפי מטה</b>, גם בשליליים")
         + st.card("i-c3", "ex", "<code>a == (a // b) * b + a % b</code> תמיד")
         + st.card("i-c4", "rule", "🔑 סדר: <code>**</code> · מינוס אונרי · <code>* / // %</code> · <code>+ -</code>")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: קרא וחזה", [
    P("קוראים: ארבע שורות, ובכל אחת פעולה אחרת על עשרים ושלוש וחמש.", do=show("e1-code")),
    P("חוזים: מה מודפס בכל שורה? עצרו את הסרטון וכתבו ארבע תשובות.", do=show("e1-q"), hold=2.5),
    P("חילוק רגיל: עשרים ושלוש חלקי חמש הוא ארבע נקודה שש.", do=show("e1-m0", "e1-o0")),
    P("חילוק שלם: חמש נכנסת בעשרים ושלוש ארבע פעמים, ולכן ארבע.", do=hide("e1-m0") + show("e1-m1", "e1-o1")),
    P("שארית: ארבע פעמים חמש הוא עשרים, ונשארו שלוש.", do=hide("e1-m1") + show("e1-m2", "e1-o2")),
    P("חזקה: שתיים בחזקת חמש, שלושים ושתיים.", do=hide("e1-m2") + show("e1-m3", "e1-o3")),
    P("ועכשיו שנה: ארבע פעמים חמש, ועוד השארית. זה עשרים ושלוש, בדיוק המספר שהתחלנו ממנו.",
      do=hide("e1-m3", "e1-q") + show("e1-c1", "e1-o4"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e1-code">{w_py.code("e1", EX1_SRC, size=30)}</div>'
         + "".join(w_py.out(f"e1-o{k}", EX1_OUT[k], size=30) for k in range(4)) + '</div>',
   panel=st.card("e1-q", "ex", "✋ חזו: מה מודפס בכל שורה?")
         + st.card("e1-c1", "ex", f"✏️ שנה: {m(EX1_MOD_E)}") + w_py.out("e1-o4", EX1_MOD, size=34))

ex2 = Scene("ex2", "דוגמה: מספרים שליליים", [
    P("עכשיו שליליים. בטבלה: המספר, המחלק, המנה בחילוק שלם, והשארית. בכל שורה חוזים את המנה ואת השארית."),
    P("הראשונה: מינוס שלוש עשרה חלקי חמש הוא מינוס שתיים נקודה שש. עצרו וחזו.", do=show("e2-n1"), hold=2.5),
    P("חילוק שלם מעגל כלפי מטה, למינוס שלוש. והשארית שתיים: מינוס שלוש כפול חמש ועוד שתיים הוא מינוס שלוש עשרה.",
      do=show("e2t-r0", "e2t-c0-4")),
    P("עכשיו המחלק שלילי: שלוש עשרה חלקי מינוס חמש. עצרו וחזו.", do=hide("e2-n1"), hold=2.5),
    P("המנה מינוס שלוש, והשארית מינוס שתיים. השארית לוקחת את הסימן של המחלק.", do=show("e2t-r1", "e2t-c1-4")),
    P("ושניהם שליליים: מינוס שלוש עשרה חלקי מינוס חמש. חוזים.", hold=2.5),
    P("המנה שתיים, כי שתיים נקודה שש מעוגל כלפי מטה. והשארית מינוס שלוש.", do=show("e2t-r2", "e2t-c2-4")),
    P("בכל שורה האימות חוזר למספר המקורי. והמלכודת: כלפי מטה, לא כלפי אפס.",
      do=show("e2-c1", "e2-c2"), hold=0.5),
], stage=w_py.table("e2t", ["a", "b", "q = a // b", "r = a % b", "q*b + r"], NEG_ROWS, size=30, hidden_cells=True),
   panel=st.card("e2-n1", "ex", "<code>-13 / 5</code> = <code>-2.6</code>: ומה המנה בחילוק שלם?")
         + st.card("e2-c1", "rule", "🔑 תמיד <code>q * b + r == a</code>")
         + st.card("e2-c2", "trap", "⚠️ כלפי מטה, <b>לא</b> כלפי אפס"))

ex3 = Scene("ex3", "דוגמה: סדר פעולות", [
    P("סדר פעולות. נחשב ביד: שתיים ועוד שלוש כפול ארבע בריבוע, בחילוק שלם בחמש. עצרו וחזו.",
      do=show("e3-code"), hold=2.5, say="סדר פעולות. נחשב ביד: שתיים ועוד שלוש כפול ארבע בחזקת שתיים, בחילוק שלם בחמש. עצרו וחזו."),
    P("קודם החזקה: ארבע בחזקת שתיים הוא שש עשרה.", do=show("e3t-r0", "e3t-r1")),
    P("אחר כך כפל וחילוק שלם משמאל לימין: שלוש כפול שש עשרה הוא ארבעים ושמונה, וחלקי חמש בחילוק שלם: תשע.",
      do=show("e3t-r2", "e3t-r3")),
    P("בסוף החיבור: שתיים ועוד תשע, אחד עשר.", do=show("e3t-r4", "e3-o1")),
    P("ועכשיו שנה: מה קורה אם שמים סוגריים סביב החיבור, שתיים ועוד שלוש?", do=show("e3-c1"), hold=2.0),
    P("קודם סוגריים: חמש כפול שש עשרה, ומחלקים בחמש בחילוק שלם. שש עשרה. הסוגריים שינו הכול.",
      do=show("e3-o2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e3-code">{w_py.code("e3", PREC_SRC, size=34)}</div>'
         + w_py.table("e3t", ["expression"], PREC_ROWS, size=32) + '</div>',
   panel=w_py.out("e3-o1", PREC_OUT, size=34)
         + st.card("e3-c1", "ex", f"✏️ שנה: {m('(2 + 3) * 4 ** 2 // 5')}") + w_py.out("e3-o2", PREC_MOD_OUT, size=34))

ex4 = Scene("ex4", "דוגמה: ספרות של מספר", [
    P("שימוש מפורסם: ספרות של מספר. נפרק את שבעת אלפים שלוש מאות תשעים ואחת.", do=show("e4-code")),
    P("חוזים: מה מדפיסות ארבע השורות? עצרו וכתבו.", hold=2.5),
    P("מודולו עשר נותן את הספרה האחרונה: אחת. חילוק שלם בעשר מוחק אותה: שבע מאות שלושים ותשע.",
      do=show("e4-m1", "e4-o0", "e4-m2", "e4-o1"),
      say="שארית בחילוק בעשר נותנת את הספרה האחרונה: אחת. חילוק שלם בעשר מוחק אותה: שבע מאות שלושים ותשע."),
    P("ואם עושים את שני הדברים ברצף, מוחקים את האחרונה ולוקחים את מה שנשאר: ספרת העשרות, תשע.",
      do=hide("e4-m1", "e4-m2") + show("e4-m3", "e4-o2")),
    P("וחילוק שלם במאה ואז שארית בעשר: ספרת המאות, שלוש. באלף, חילוק שלם נותן את הספרה הראשונה.", do=hide("e4-m3") + show("e4-m4", "e4-o3", "e4-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e4-code">{w_py.code("e4", DIG_SRC, size=30)}</div>'
         + "".join(w_py.out(f"e4-o{k}", DIG_OUT[k], size=30) for k in range(4)) + '</div>',
   panel=st.card("e4-c1", "rule", "🔑 <code>n % 10</code> ספרה אחרונה · <code>n // 10</code> מוחק אותה"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("קוראים: מספר בן ארבע ספרות, והדפסה של שני ביטויים. הראשון חותך ספרה, והשני הוא חילוק שלם של מספר שלילי."),
    P("עוצרים וחוזים. עצרו את הסרטון וכתבו מה לדעתכם יודפס.", hold=2.5),
    P("הביטוי הראשון: n מודולו מאה נותן שישים וחמש. אחר כך חילוק שלם בעשר: שש.",
      say="הביטוי הראשון: n שארית בחילוק במאה נותן שישים וחמש. אחר כך חילוק שלם בעשר: שש.",
      do=show("xt-r0", "xt-r1")),
    P("הביטוי השני: המינוס צמוד ל-n, ולכן קודם מקבלים מינוס שמונת אלפים מאתיים שישים וחמש.",
      say="הביטוי השני: המינוס צמוד ל-n, ולכן קודם מקבלים מינוס שמונת אלפים מאתיים שישים וחמש.",
      do=show("xt-r2")),
    P("חלקי אלף זה מינוס שמונה נקודה מאתיים שישים וחמש. חילוק שלם מעגל כלפי מטה: מינוס תשע.",
      do=show("xt-r3", "xt-r4", "x-o1")),
    P("התשובה: שש ומינוס תשע.", do=show("q-ok-ok", "q-x-trunc", "q-x-nodiv", "q-x-ones")),
    P("והמלכודת: לעגל את מינוס שמונה נקודה מאתיים שישים וחמש כלפי אפס, ולקבל מינוס שמונה.",
      do=show("q-n-trunc", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code">{w_py.code("x", EXAM_SRC, size=30)}</div>'
         + w_py.table("xt", ["step", "value"], EXAM_ROWS, size=26) + w_py.out("x-o1", EXAM_OUT, size=28) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"trunc": "מלכודת"})
         + st.card("x-c2", "rule", "🔑 <code>//</code> מעגל כלפי <b>מטה</b>"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חילוק רגיל נותן עשרוני, חילוק שלם מעגל כלפי מטה, ושארית היא מה שנשאר.", do=show("r-1")),
    P("בשליליים, חילוק שלם הולך כלפי מטה, והשארית לוקחת את הסימן של המחלק.",
      do=show("r-2")),
    P("סדר פעולות: חזקה, אחריה מינוס צמוד, אחר כך כפל וחילוק משמאל לימין, ובסוף חיבור וחיסור.", do=show("r-3")),
    P("ולפני כל תשובה: קרא, חזה, הרץ, שנה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 <code>/</code> float · <code>//</code> חילוק שלם · <code>%</code> שארית · <code>**</code> חזקה")
         + st.card("r-2", "trap", "⚠️ שליליים: <code>//</code> כלפי מטה, ו-<code>q * b + r == a</code>")
         + st.card("r-3", "ex", "<code>**</code> · מינוס אונרי · <code>* / // %</code> · <code>+ -</code>")
         + st.card("r-4", "ex", "קרא · חזה · הרץ · שנה")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("P03", "python_primm", "חשבון: / // % ** ושליליים", SCENES, bank={})
