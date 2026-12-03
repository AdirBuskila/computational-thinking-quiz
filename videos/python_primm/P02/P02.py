# -*- coding: utf-8 -*-
"""P02 · טיפוסים ו-type() — video script (build: tools/video/vid.py P02).

Source: courses/python_primm/C02.js (goal: decide the type of any value / simple expression and predict what type() prints).
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (bank={}).
Exam-style question (own, original): a = 9; b = a / 3; c = a // 3; d = b == c; print(b, c, d, type(d)).
Plan anchor SAMP-04-Q5 (True + True, type(3 > 2)) not used: it is too close to the level's C02-Q4 (x = 5 > 3; print(x, type(x))).
Avoided on purpose: every question of the eight python_primm levels (C02: type(3.0); type("7"), type(7); type(4 / 2), 4 / 2;
x = 5 > 3; x = 7 then x = x / 7; 3 + 2.0, 7 // 2.0) and the lesson's own examples (type(7), type("7"), type(4 / 2), type(3 > 2), 7 // 2.0).
Worked examples (own): type of 6 // 3, 6 / 3, "6" * 3, 6 > 3 (read, predict, run, then modify to 6.0); a table of seven expressions
(7 / 2, 7 // 2, "5" + "5", True + 1, 2 * 3.0, "3" == 3); a variable changing type: x = 8 / 2, int(x), str(x) + "!".
Every output, value and type below is produced by really running the code (w_py.run / expr).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
import w_python_primm as pp

# ---------------------------------------------------------------- code (verified by running it)
EX1_LINES = ['print(type(6 // 3))', 'print(type(6 / 3))', 'print(type("6" * 3))', 'print(type(6 > 3))']
EX1_SRC = "\n".join(EX1_LINES)
EX1_OUT = pp.lines(EX1_SRC)
assert EX1_OUT == ["<class 'int'>", "<class 'float'>", "<class 'str'>", "<class 'bool'>"]
EX1_MOD = w_py.run("print(type(6.0 // 3))")
assert EX1_MOD == "<class 'float'>" and w_py.run("print(6.0 // 3)") == "2.0"

TYPE_ROWS_SRC = [("7 / 2", "float"), ("7 // 2", "int"), ('"5" + "5"', "str"), ("True + 1", "int"), ("2 * 3.0", "float"),
                 ('"3" == 3', "bool")]
TBL = []
for e, t in TYPE_ROWS_SRC:
    tn = w_py.expr(f"type({e}).__name__").strip("'")
    assert tn == t, (e, tn)
    TBL.append([e, w_py.expr(e), tn])
assert [r[1] for r in TBL] == ["3.5", "3", "'55'", "2", "6.0", "False"]

EX3_SRC = """x = 8 / 2
print(x, type(x))
x = int(x)
print(x, type(x))
x = str(x) + "!"
print(x, type(x))"""
EX3_OUT = pp.lines(EX3_SRC)
assert EX3_OUT == ["4.0 <class 'float'>", "4 <class 'int'>", "4! <class 'str'>"]

# exam-style question (own, original)
EXAM_SRC = """a = 9
b = a / 3
c = a // 3
d = b == c
print(b, c, d, type(d))"""
EXAM_OUT = w_py.check(EXAM_SRC, "3.0 3 True <class 'bool'>")
TRX = w_py.trace_table(EXAM_SRC, ["a", "b", "c", "d"])
assert TRX[3][1] == {"a": "9", "b": "3.0", "c": "3", "d": "True"}
W_INT = w_py.run(EXAM_SRC.replace("a / 3", "a // 3"))                       # b printed as an int
W_FALSE = "3.0 3 False <class 'bool'>"                                       # "3.0 is not 3"
W_TYPE = "3.0 3 True <class 'int'>"                                          # "a bool is a number"
assert w_py.expr("3.0 == 3") == "True" and w_py.expr("type(True)") == "<class 'bool'>"
pp.distinct(EXAM_OUT, W_INT, W_FALSE, W_TYPE)
assert W_INT == "3 3 True <class 'bool'>"
OPTS = [("int", m(W_INT)), ("false", m(W_FALSE)), ("ok", m(EXAM_OUT)), ("ty", m(W_TYPE))]
TPX = pp.trace_rows(TRX, ["a", "b", "c", "d"])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לקבוע את הטיפוס של כל ערך וביטוי פשוט."),
    P("נחזה מה מדפיסה הפונקציה type, ונבין למה התשובה לא תמיד נראית כמו שחשבנו."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">P02 · יסודות פייתון: קרא-חזה-הרץ</div><h1>טיפוסים ו-type()</h1>'
         '<p>לקבוע את הטיפוס של ערך או ביטוי, ולחזות מה מדפיסה type().</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לכל ערך בפייתון יש טיפוס, והטיפוס קובע מה אפשר לעשות איתו."),
    P("ארבעה טיפוסים בסיסיים: שלם, עשרוני, מחרוזת, ואמת או שקר.", do=show("i-c1")),
    P("הטיפוס נקבע לפי הערך, לא לפי איך שהוא נראה. מה שבמרכאות הוא מחרוזת.", do=show("i-c2")),
    P("שלוש שאלות עוזרות לחזות: יש מרכאות? יש נקודה עשרונית? זו השוואה?", do=show("i-c3")),
    P("ופונקציה אחת מראה את הטיפוס: type. היא מחזירה את הטיפוס, ו-print מציגה אותו כמו class.",
      say="ופונקציה אחת מראה את הטיפוס: type. היא מחזירה את הטיפוס, ו-print מציגה אותו כמו קְלַאס.",
      do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <code>int</code> שלם · <code>float</code> עשרוני · <code>str</code> מחרוזת · <code>bool</code> אמת/שקר")
         + st.card("i-c2", "trap", "⚠️ הטיפוס נקבע לפי הערך: <code>\"6\"</code> במרכאות היא <code>str</code>")
         + st.card("i-c3", "ex", "מרכאות? נקודה עשרונית? השוואה? ←  <code>str</code> / <code>float</code> / <code>bool</code>")
         + st.card("i-c4", "rule", "🔑 <code>print(type(x))</code> מציגה <code>&lt;class 'int'&gt;</code>")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: קרא וחזה", [
    P("קוראים: ארבע שורות, ובכל אחת type של ביטוי אחר.", do=show("e1-code")),
    P("חוזים: מה הטיפוס בכל שורה? עצרו את הסרטון וכתבו ארבע תשובות.", do=show("e1-q"), hold=3.0),
    P(f"שורה ראשונה: {m('6 // 3')}. שני שלמים בחילוק שלם נותנים שלם.",
      say="שורה ראשונה: שש חילוק שלם שלוש. שני שלמים בחילוק שלם נותנים שלם.", do=show("e1-m0", "e1-o0")),
    P(f"שורה שנייה: {m('6 / 3')} נותנת תמיד עשרוני, גם כשהחלוקה יוצאת שלמה.",
      say="שורה שנייה: שש חילוק שלוש נותנת תמיד עשרוני, גם כשהחלוקה יוצאת שלמה.",
      do=hide("e1-m0") + show("e1-m1", "e1-o1")),
    P("שורה שלישית: מחרוזת כפול מספר היא עוד מחרוזת, כלומר שש שש שש.",
      do=hide("e1-m1") + show("e1-m2", "e1-o2")),
    P("שורה רביעית: השוואה נותנת אמת או שקר, כלומר בוּל.", do=hide("e1-m2") + show("e1-m3", "e1-o3")),
    P("השיטה: מסתכלים על מרכאות, על נקודה עשרונית, ועל סוג הפעולה.", do=hide("e1-m3") + show("e1-c1")),
    P(f"ועכשיו שנה: מה הטיפוס של {m('6.0 // 3')}? אחד הצדדים עשרוני.",
      say="ועכשיו שנה: מה הטיפוס של שש נקודה אפס חילוק שלם שלוש? אחד הצדדים עשרוני.",
      do=hide("e1-q") + show("e1-c2"), hold=2.0),
    P("עשרוני. כשאחד הצדדים עשרוני, גם החילוק השלם נותן עשרוני.", do=show("e1-o4"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e1-code">{w_py.code("e1", EX1_SRC, size=30)}</div>'
         + "".join(w_py.out(f"e1-o{k}", EX1_OUT[k], size=30) for k in range(4)) + '</div>',
   panel=st.card("e1-q", "ex", "✋ חזו: מה הטיפוס בכל שורה?")
         + st.card("e1-c1", "rule", "🔑 מרכאות · נקודה עשרונית · השוואה")
         + st.card("e1-c2", "ex", "✏️ שנה: <code>6.0 // 3</code>") + w_py.out("e1-o4", EX1_MOD, size=30))

ex2 = Scene("ex2", "דוגמה: ביטויים וטיפוסים", [
    P("טבלה של ביטויים. בכל שורה רואים את הערך, וחוזים את הטיפוס.", do=show("e2t-r0")),
    P(f"שבע חלקי שתיים נותן שלוש נקודה חמש, וזה עשרוני.", say="שבע חלקי שתיים נותן שלוש נקודה חמש, וזה עשרוני.",
      do=show("e2t-c0-2", "e2t-r1")),
    P("שבע בחילוק שלם בשתיים נותן שלוש, שלם. אותם מספרים, טיפוס אחר.",
      do=show("e2t-c1-2")),
    P("שתי מחרוזות עם פלוס משורשרות: חמש וחמש נותנים חמישים וחמישה, אבל בגרשיים: מחרוזת.",
      do=show("e2t-r2", "e2t-c2-2")),
    P("אמת ועוד אחת: אמת נספרת כאחת, ולכן התוצאה היא שתיים, והיא שלם.", do=show("e2t-r3", "e2t-c3-2")),
    P("שתיים כפול שלוש נקודה אפס: שלם עם עשרוני נותן עשרוני.", do=show("e2t-r4", "e2t-c4-2")),
    P("ואחרון: מחרוזת שלוש שווה למספר שלוש? לא. זה שקר, אבל שקר הוא ערך מטיפוס בול.",
      do=show("e2t-r5", "e2t-c5-2")),
    P("שימו לב: הערך והטיפוס הם שתי שאלות נפרדות.", do=show("e2-c1"), hold=0.5),
], stage=w_py.table("e2t", ["expression", "value", "type"], TBL, size=32, hidden_cells=True),
   panel=st.card("e2-c1", "rule", "🔑 קודם מוצאים את הערך, ואז שואלים: <b>מאיזה טיפוס</b> הוא"))

ex3 = Scene("ex3", "דוגמה: משתנה מחליף טיפוס", [
    P("משתנה לא נעול לטיפוס. הוא מקבל את הטיפוס של הערך האחרון שנשמר בו.", do=show("e3-code")),
    P("שורה ראשונה: שמונה חלקי שתיים. חילוק רגיל נותן ארבע נקודה אפס, עשרוני.", do=show("e3-m0", "e3-m1", "e3-o0")),
    P("שורה שלישית: int חותך את החלק העשרוני, ו-x הופך לשלם.",
      say="שורה שלישית: אִינְט חותך את החלק העשרוני, ו-x הופך לשלם.",
      do=hide("e3-m0", "e3-m1") + show("e3-m2", "e3-m3", "e3-o1")),
    P("שורה חמישית: str הופכת למחרוזת, והפלוס מדביק לה סימן קריאה.",
      say="שורה חמישית: סְטְרִינְג הופכת למחרוזת, והפלוס מדביק לה סימן קריאה.",
      do=hide("e3-m2", "e3-m3") + show("e3-m4", "e3-m5", "e3-o2")),
    P("אותו שם, שלושה טיפוסים, לפי הערך האחרון.", do=hide("e3-m4", "e3-m5") + show("e3-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e3-code">{w_py.code("e3", EX3_SRC, size=30)}</div>'
         + "".join(w_py.out(f"e3-o{k}", EX3_OUT[k], size=30) for k in range(3)) + '</div>',
   panel=st.card("e3-c1", "rule", "🔑 הטיפוס של משתנה הוא הטיפוס של <b>הערך האחרון</b> שהוצב בו"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("קוראים: שני חישובים של אותו מספר, השוואה ביניהם, והדפסה של ארבעה דברים."),
    P("עוצרים וחוזים. עצרו את הסרטון וכתבו מה לדעתכם יודפס.", hold=3.0),
    P("a הוא תשע. b הוא תשע חלקי שלוש, ולכן שלוש נקודה אפס. c הוא בחילוק שלם, ולכן שלוש.",
      say="a הוא תשע. b הוא תשע חלקי שלוש, ולכן שלוש נקודה אפס. c הוא בחילוק שלם, ולכן שלוש.",
      do=pp.step("x", "xt", TRX, 0) + show("xt-r1", "xt-r2")),
    P("שורה ארבע: השוואה בין שלוש נקודה אפס לשלוש. הערכים שווים, ולכן d הוא אמת.",
      say="שורה ארבע: השוואה בין שלוש נקודה אפס לשלוש. הערכים שווים, ולכן d הוא אמת.",
      do=pp.step("x", "xt", TRX, 3, prev=(0,))),
    P("ההשוואה נותנת בוּל, ולכן ההדפסה מראה את הטיפוס בול.",
      do=pp.step("x", "xt", TRX, 4) + show("x-o1")),
    P("התשובה: שלוש נקודה אפס, שלוש, אמת, וטיפוס בול.",
      do=pp.unstep("x", "xt", TRX, 4) + show("q-ok-ok", "q-x-int", "q-x-false", "q-x-ty")),
    P("והמלכודות: לשכוח שחילוק רגיל נותן עשרוני, או לחשוב ששלוש נקודה אפס שונה משלוש.",
      do=show("q-n-false", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code">{w_py.code("x", EXAM_SRC, size=28)}</div>'
         + w_py.table("xt", ["a", "b", "c", "d"], TPX, size=24) + w_py.out("x-o1", EXAM_OUT, size=28) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?")
         + st.options("q", OPTS, notes={"false": "מלכודת"})
         + st.card("x-c2", "rule", "🔑 <code>/</code> נותן float, ו-<code>==</code> משווה ערכים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לכל ערך יש טיפוס, והוא נקבע לפי הערך ולא לפי איך שהוא נראה.", do=show("r-1")),
    P("מרכאות הן מחרוזת. חילוק רגיל תמיד עשרוני. חילוק שלם של שני שלמים הוא שלם.",
      do=show("r-2")),
    P("שלם עם עשרוני נותן עשרוני, והשוואה נותנת בוּל.", do=show("r-3")),
    P("ולפני כל תשובה: קרא, חזה, הרץ, שנה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 הטיפוס נקבע לפי <b>הערך</b>, לא לפי המראה")
         + st.card("r-2", "rule", "🔑 <code>/</code> → float תמיד · <code>//</code> של שני int → int")
         + st.card("r-3", "ex", "int עם float → float · השוואה → bool")
         + st.card("r-4", "ex", "קרא · חזה · הרץ · שנה")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("P02", "python_primm", "טיפוסים ו-type()", SCENES, bank={})
