# -*- coding: utf-8 -*-
"""P04 · מחרוזות: + * len ואינדקסים — video script (build: tools/video/vid.py P04).

Source: courses/python_primm/C04.js (goal: predict concatenation, repetition, len and indexes of strings, including negative
indexes and an index out of range).
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (bank={}).
Exam-style question (own, original): s = "mad"; t = s * 2 + s[-1]; print(t, len(t), t[len(t) - 2]), with a step table.
Plan anchor SAMP-04-Q11 (len, s[0], s[-1] of "Python") not used: it is a near twin of C04-Q2 and of the lesson's "Python" example.
Avoided on purpose: every question of the eight python_primm levels (C04: "ab" + "c" * 3; "hello" with len, s[1], s[-2]; "abc"[3];
"3" + "4", "3" * 4; len("a b c"); word[len(word)] on "python") and the lesson's own example ("Python").
Worked examples (own): the word "robot" with len, s[0], s[2], s[-1], w + "!" * 2, "-" * 5 + w and the modify (w + "!") * 2;
the index map of "robot" (0..4 and -5..-1); the real IndexError of w[5] and of the empty string.
Every output, value and error message below is produced by really running the code (w_py.run / expr / err).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
import w_python_primm as pp

# ---------------------------------------------------------------- code (verified by running it)
EX1_SRC = """w = "robot"
print(len(w))
print(w[0], w[2], w[-1])
print(w + "!" * 2)
print("-" * 5 + w)"""
EX1_OUT = pp.lines(EX1_SRC)
assert EX1_OUT == ["5", "r b t", "robot!!", "-----robot"]
TR1 = w_py.trace_table(EX1_SRC, ["w"])
EX1_MOD_E = '(w + "!") * 2'
EX1_MOD = w_py.run(f'w = "robot"\nprint({EX1_MOD_E})')
assert EX1_MOD == "robot!robot!"

W = "robot"
POS = [str(i) for i in range(len(W))]
NEGI = [str(i - len(W)) for i in range(len(W))]
assert [W[int(a)] == W[int(b)] for a, b in zip(POS, NEGI)] == [True] * 5
MAP_ROWS = [POS, NEGI]
IDX_SRC = 'print(w[1], w[-3], w[4])'
IDX_OUT = w_py.run(f'w = "robot"\n{IDX_SRC}')
assert IDX_OUT == "o b t"

EX3_SRC = """w = "robot"
print(w[4], w[-1])
print(w[5])"""
EX3_OUT = w_py.run(EX3_SRC.replace("print(w[5])", ""))
assert EX3_OUT == "t t"
EX3_ERR = pp.err(EX3_SRC)
assert EX3_ERR == "IndexError: string index out of range"
EMPTY_ERR = pp.err('e = ""\nprint(e[0])')
assert EMPTY_ERR == EX3_ERR and w_py.run('print(len(""))') == "0"
assert w_py.run('w = "robot"\nprint(w[len(w) - 1])') == "t"

# exam-style question (own, original)
EXAM_SRC = """s = "mad"
t = s * 2 + s[-1]
print(t, len(t), t[len(t) - 2])"""
EXAM_OUT = w_py.check(EXAM_SRC, "madmadd 7 d")
STEPS = [("s * 2", "madmad"), ("+ s[-1]", "madmadd"), ("len(t)", "7"), ("len(t) - 2", "5"), ("t[5]", "d")]
assert w_py.expr('"mad" * 2') == "'madmad'" and w_py.expr('"mad" * 2 + "mad"[-1]') == "'madmadd'"
assert w_py.expr('len("madmadd")') == "7" and w_py.expr('"madmadd"[5]') == "'d'" and [c for c in "madmadd"] == list("madmadd")
EXAM_ROWS = [[a, b] for a, b in STEPS]
W_PAR = w_py.run('s = "mad"\nt = (s + s[-1]) * 2\nprint(t, len(t), t[len(t) - 2])')       # + before *
W_OFF = w_py.run('s = "mad"\nt = s * 2 + s[-1]\nprint(t, len(t), t[len(t) - 3])')          # one index too early
W_NOLAST = w_py.run('s = "mad"\nt = s * 2\nprint(t, len(t), t[len(t) - 2])')                # forgot s[-1]
assert (W_PAR, W_OFF, W_NOLAST) == ("maddmadd 8 d", "madmadd 7 a", "madmad 6 a")
pp.distinct(EXAM_OUT, W_PAR, W_OFF, W_NOLAST)
OPTS = [("par", m(W_PAR)), ("nolast", m(W_NOLAST)), ("ok", m(EXAM_OUT)), ("off", m(W_OFF))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מחרוזות: שרשור, הכפלה, אורך ואינדקסים."),
    P("נחזה גם אינדקס שלילי, ומה קורה כשמבקשים תו שלא קיים."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">P04 · יסודות פייתון: קרא-חזה-הרץ</div><h1>מחרוזות: + * len ואינדקסים</h1>'
         '<p>לחזות שרשור, הכפלה, len ואינדקסים, כולל אינדקס שלילי ואינדקס מחוץ לטווח.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("מחרוזת היא סדרה של תווים, וארבעה כלים מספיקים כדי לחזות כמעט כל שאלה."),
    P("פלוס בין שתי מחרוזות מדביק אותן. כוכבית בין מחרוזת למספר שלם חוזרת על המחרוזת.", do=show("i-c1")),
    P("len סופרת את כל התווים, כולל רווחים.", say="לֶן סופרת את כל התווים, כולל רווחים.", do=show("i-c2")),
    P("אינדקס הוא מספר התו, והוא מתחיל מאפס. אינדקס מינוס אחת הוא התו האחרון.", do=show("i-c3")),
    P("ומחרוזת באורך חמש יש לה אינדקסים מאפס עד ארבע. מי שמבקש חמש מקבל שגיאה.", do=show("i-c4")),
    P("וגם סדר פעולות: כוכבית לפני פלוס.", do=show("i-c5"), hold=0.5),
], stage='<div class="py-stack" style="gap:14px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <code>+</code> משרשר · <code>*</code> חוזר (מחרוזת כפול שלם)")
         + st.card("i-c2", "rule", "🔑 <code>len(s)</code> = מספר התווים, כולל רווחים")
         + st.card("i-c3", "rule", "🔑 <code>s[0]</code> ראשון · <code>s[-1]</code> אחרון")
         + st.card("i-c4", "trap", "⚠️ אינדקסים חוקיים: <code>0</code> עד <code>len(s) - 1</code>. אחרת <code>IndexError</code>")
         + st.card("i-c5", "ex", "<code>*</code> חזק מ-<code>+</code>")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: קרא וחזה", [
    P("קוראים: המילה רובוט, וארבע הדפסות.", do=show("e1-code")),
    P("חוזים: מה מודפס בכל שורה? עצרו את הסרטון וכתבו ארבע תשובות.", do=show("e1-q"), hold=3.0),
    P("אורך המילה: חמישה תווים.", do=show("e1-m1", "e1-o0")),
    P("אינדקס אפס הוא האות הראשונה, אינדקס שתיים הוא האות השלישית, ומינוס אחת הוא האחרונה.",
      do=hide("e1-m1") + show("e1-m2", "e1-o1")),
    P("הכוכבית מקודמת: קודם שני סימני קריאה, ואחר כך מדביקים למילה.", do=hide("e1-m2") + show("e1-m3", "e1-o2")),
    P("וכאן חמש מקפים ואחריהם המילה.", do=hide("e1-m3") + show("e1-m4", "e1-o3")),
    P("ועכשיו שנה: סוגריים סביב המילה והסימן, ואז כוכבית בשתיים.", do=hide("e1-m4", "e1-q") + show("e1-c1"), hold=2.0),
    P("עכשיו הכול חוזר פעמיים: רובוט וסימן קריאה, פעמיים.", do=show("e1-o4"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e1-code">{w_py.code("e1", EX1_SRC, size=30)}</div>'
         + "".join(w_py.out(f"e1-o{k}", EX1_OUT[k], size=30) for k in range(4)) + '</div>',
   panel=st.card("e1-q", "ex", "✋ חזו: מה מודפס בכל שורה?")
         + st.card("e1-c1", "ex", f"✏️ שנה: {m(EX1_MOD_E)}") + w_py.out("e1-o4", EX1_MOD, size=34))

ex2 = Scene("ex2", "דוגמה: מפת האינדקסים", [
    P("לכל תו יש שני מספרים: אחד שסופר מההתחלה, ואחד שסופר מהסוף.", do=show("e2t-r0", "e2t-r1")),
    P("מההתחלה מתחילים באפס: ר' היא אפס, ו-ת' היא ארבע.", say="מההתחלה מתחילים באפס: האות רֵייש היא אפס, והאות תָּיו היא ארבע."),
    P("מהסוף מתחילים במינוס אחת: האות האחרונה היא מינוס אחת, והראשונה היא מינוס חמש.", do=show("e2-c1")),
    P("עוד חיזוי: מה מדפיס הקוד הזה? עצרו וכתבו.", do=show("e2-code"), hold=3.0),
    P("אינדקס אחד הוא ו', מינוס שלוש הוא ב', ואינדקס ארבע הוא ת'.",
      say="אינדקס אחד הוא האות וָו, מינוס שלוש הוא האות בֵּית, ואינדקס ארבע הוא האות תָּיו.", do=show("e2-o1"), hold=0.5),
], stage='<div class="py-stack">' + w_py.table("e2t", list(W), MAP_ROWS, size=36, hidden=True)
         + f'<div id="e2-code" class="h">{w_py.code("e2", IDX_SRC, size=30)}</div>' + '</div>',
   panel=st.card("e2-c1", "rule", "🔑 אינדקס <code>i</code> ו-<code>i - len(s)</code> הם אותו תו")
         + w_py.out("e2-o1", IDX_OUT, size=34))

ex3 = Scene("ex3", "דוגמה: אינדקס מחוץ לטווח", [
    P("מה קורה כשמבקשים תו שלא קיים? קוראים את הקוד.", do=show("e3-code")),
    P("חוזים: מה יודפס, ומה קורה בשורה השלישית? עצרו וחשבו.", hold=3.0),
    P("אינדקס ארבע ומינוס אחת הם שניהם התו האחרון, האות ת'.", say="אינדקס ארבע ומינוס אחת הם שניהם התו האחרון, האות תָּיו.",
      do=show("e3-m1", "e3-o1")),
    P("אינדקס חמש הוא מחוץ לטווח. המחרוזת באורך חמש, והאינדקס האחרון הוא ארבע.", do=hide("e3-m1") + show("e3-x2")),
    P("פייתון עוצרת עם שגיאה: IndexError. שורה כזו לא מדפיסה כלום.", say="פייתון עוצרת עם שגיאה: אִינְדֶקְס אֶרוֹר. שורה כזו לא מדפיסה כלום.",
      do=show("e3-o2")),
    P("גם מחרוזת ריקה היא מקרה קצה: אורכה אפס, ולכן אין בה אינדקס אפס.", do=show("e3-c1")),
    P("התו האחרון תמיד נמצא באינדקס אורך פחות אחת, או באינדקס מינוס אחת.", say="התו האחרון תמיד נמצא באינדקס אורך פחות אחת, או באינדקס מינוס אחת.",
      do=show("e3-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e3-code">{w_py.code("e3", EX3_SRC, size=32)}</div>'
         + w_py.out("e3-o1", EX3_OUT, size=30) + w_py.out("e3-o2", EX3_ERR, size=28) + '</div>',
   panel=st.card("e3-c1", "ex", "<code>\"\"</code> מחרוזת ריקה: <code>len</code> היא 0, ו-<code>\"\"[0]</code> זורקת <code>IndexError</code>")
         + st.card("e3-c2", "rule", "🔑 האחרון: <code>s[len(s) - 1]</code> או <code>s[-1]</code>"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("קוראים: בונים מחרוזת חדשה מכפל ושרשור, ואז מדפיסים אותה, את האורך שלה ותו אחד לפי חישוב."),
    P("עוצרים וחוזים. עצרו את הסרטון וכתבו מה לדעתכם יודפס.", hold=3.0),
    P("כוכבית לפני פלוס: מ-ד פעמיים, מד מד, ואחר כך מוסיפים את התו האחרון של המחרוזת, ד'.",
      say="כוכבית לפני פלוס: מַד פעמיים, מַד מַד, ואחר כך מוסיפים את התו האחרון של המחרוזת, האות דָּלֶת.",
      do=show("xt-r0", "xt-r1")),
    P("t הוא מד מד ד, שבעה תווים.", say="t הוא מַד מַד דָּלֶת, שבעה תווים.", do=show("xt-r2")),
    P("האינדקס הוא אורך פחות שתיים, כלומר חמש. סופרים מאפס: מ, א, ד, מ, א, ד.",
      say="האינדקס הוא אורך פחות שתיים, כלומר חמש. סופרים מאפס: מֵם, אָלֶף, דָּלֶת, מֵם, אָלֶף, דָּלֶת.",
      do=show("xt-r3", "xt-r4", "x-o1")),
    P("התשובה: מד מד ד, שבע, ו-ד'.", say="התשובה: מַד מַד דָּלֶת, שבע, ו-דָּלֶת.",
      do=show("q-ok-ok", "q-x-par", "q-x-nolast", "q-x-off")),
    P("והמלכודת: לספור תו אחד מוקדם מדי, ולקבל א'. האינדקס האחרון הוא שש, לא שבע.",
      say="והמלכודת: לספור תו אחד מוקדם מדי, ולקבל אָלֶף. האינדקס האחרון הוא שש, לא שבע.",
      do=show("q-n-off", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code">{w_py.code("x", EXAM_SRC, size=28)}</div>'
         + w_py.table("xt", ["step", "value"], EXAM_ROWS, size=26) + w_py.out("x-o1", EXAM_OUT, size=28) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"off": "מלכודת"})
         + st.card("x-c2", "rule", "🔑 אינדקס אחרון = <code>len - 1</code>"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: פלוס משרשר, כוכבית חוזרת, וכוכבית לפני פלוס.", do=show("r-1")),
    P("len סופרת את כל התווים. האינדקסים מתחילים באפס, ומינוס אחת הוא האחרון.", say="לֶן סופרת את כל התווים. האינדקסים מתחילים באפס, ומינוס אחת הוא האחרון.", do=show("r-2")),
    P("אינדקס שווה לאורך, או גדול ממנו, זורק שגיאה. האחרון הוא אורך פחות אחת.", do=show("r-3")),
    P("ולפני כל תשובה: קרא, חזה, הרץ, שנה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 <code>+</code> משרשר · <code>*</code> חוזר · <code>*</code> לפני <code>+</code>")
         + st.card("r-2", "rule", "🔑 <code>len(s)</code> · <code>s[0]</code> · <code>s[-1]</code>")
         + st.card("r-3", "trap", "⚠️ <code>s[len(s)]</code> זורקת <code>IndexError</code>")
         + st.card("r-4", "ex", "קרא · חזה · הרץ · שנה")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("P04", "python_primm", "מחרוזות: + * len ואינדקסים", SCENES, bank={})
