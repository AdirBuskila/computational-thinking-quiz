# -*- coding: utf-8 -*-
"""P07 · PRIMM: מעקב מלא אחר תוכנית — video script (build: tools/video/vid.py P07).

Source: courses/python_primm/C07.js (goal: build a trace table for a short program with input, arithmetic and print, and find a bug in it).
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (bank={}).
Exam-style question (own, original): find the buggy line when items = int(input()) is overwritten by items = items % 5 before full = items // 5
(input 23, wanted "4 3", got "0 3"). Plan anchor SAMP-04-Q26 (x = 17, y = x // 5 ... a PRIMM trace table, solved in the bank) not used.
Avoided on purpose: every question of the eight python_primm levels (C07: x = 7, y = x // 2 ...; a = 5, b = a * 2 ...; input 125 with s // 60
and s % 60; avg = a + b / 2; the order-the-lines digits of 4827; a = "3" with b = int(a) * 2 and a * b) and the lesson's own example
(t = 3725 with // 3600 and // 60).
Worked examples (own): a ticket program (input 6, n * 35, a 10% fee with //, total + fee) through all four PRIMM steps (read, predict,
run with a trace table, modify: input 7 and // changed to /); a perimeter bug found by comparing the trace table with the wanted values
(2 * w + h instead of 2 * (w + h)); "make": days to weeks and days, tested on 23, 7 and 6.
Every output, trace row and test result below is produced by really running the code (w_py.run / trace_table, with stdin).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
import w_python_primm as pp

# ---------------------------------------------------------------- code (verified by running it)
EX1_SRC = """n = int(input())
total = n * 35
fee = total // 10
total = total + fee
print(total, fee)"""
EX1_IN = "6"
EX1_OUT = w_py.check(EX1_SRC, "231 21", EX1_IN + "\n")
TR1 = w_py.trace_table(EX1_SRC, ["n", "total", "fee"], EX1_IN + "\n")
assert [r for _, r in TR1][3] == {"n": "6", "total": "231", "fee": "21"}
TP1 = pp.trace_rows(TR1, ["n", "total", "fee"])
EX1_IN2 = "7"
EX1_MOD_IN = w_py.run(EX1_SRC, EX1_IN2 + "\n")
EX1_MOD_OP = w_py.run(EX1_SRC.replace("// 10", "/ 10"), EX1_IN + "\n")
assert (EX1_MOD_IN, EX1_MOD_OP) == ("269 24", "231.0 21.0")

EX2_SRC = """w = int(input())
h = int(input())
area = w * h
perimeter = 2 * w + h
print(area, perimeter)"""
EX2_IN = "5\n3\n"
EX2_BAD = w_py.check(EX2_SRC, "15 13", EX2_IN)
EX2_WANT = "15 16"
assert 5 * 3 == 15 and 2 * (5 + 3) == 16
TR2 = w_py.trace_table(EX2_SRC, ["w", "h", "area", "perimeter"], EX2_IN)
assert [r for _, r in TR2][3] == {"w": "5", "h": "3", "area": "15", "perimeter": "13"}
TP2 = pp.trace_rows(TR2, ["w", "h", "area", "perimeter"])
EX2_FIX = EX2_SRC.replace("2 * w + h", "2 * (w + h)")
EX2_FIX_OUT = w_py.check(EX2_FIX, "15 16", EX2_IN)

EX3_SRC = """d = int(input())
w = d // 7
r = d % 7
print(w, r)"""
EX3_TESTS = [("23", "3 2"), ("7", "1 0"), ("6", "0 6")]
for i, o in EX3_TESTS:
    w_py.check(EX3_SRC, o, i + "\n")
EX3_ROWS = [[i, o] for i, o in EX3_TESTS]
assert 3 * 7 + 2 == 23

# exam-style question (own, original): the first wrong value shows at line 3, the cause is line 2
EXAM_SRC = """items = int(input())
items = items % 5
full = items // 5
left = items % 5
print(full, left)"""
EXAM_IN = "23"
EXAM_BAD = w_py.check(EXAM_SRC, "0 3", EXAM_IN + "\n")
assert 23 // 5 == 4 and 23 % 5 == 3                                    # the wanted output is 4 3
EXAM_FIX = w_py.run("items = int(input())\nfull = items // 5\nleft = items % 5\nprint(full, left)", EXAM_IN + "\n")
assert EXAM_FIX == "4 3"
TRX = w_py.trace_table(EXAM_SRC, ["items", "full", "left"], EXAM_IN + "\n")
assert [r for _, r in TRX][1]["items"] == "3" and [r for _, r in TRX][2]["full"] == "0"
TPX = pp.trace_rows(TRX, ["items", "full", "left"])
OPTS = [("l3", "שורה 3"), ("l1", "שורה 1"), ("l2", "שורה 2"), ("l4", "שורה 4")]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחזור על כל ארבעת צעדי השיטה, על תוכנית אחת שלמה."),
    P("נבנה טבלת מעקב לתוכנית עם קלט, חישוב והדפסה, ואחר כך נשתמש בה כדי למצוא באג."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">P07 · יסודות פייתון: קרא-חזה-הרץ</div><h1>PRIMM: מעקב מלא אחר תוכנית</h1>'
         '<p>לבנות טבלת מעקב לתוכנית קצרה עם קלט, חשבון והדפסה, ולמצוא בה באג.</p>', layout="title")
title.phrases[0].say_override = "בסרטון הזה נחזור על כל ארבעת צעדי השיטה, על תוכנית אחת שלמה."

idea = Scene("idea", "הרעיון", [
    P("במבחן אין מחשב, ולכן החיזוי נעשה ביד, בעזרת טבלת מעקב."),
    P("בטבלה יש עמודה לכל משתנה, ושורה לכל פקודה שרצה.", do=show("i-c1")),
    P("בכל השמה מחשבים את הצד הימני עם הערכים הנוכחיים, ורושמים את הערך החדש.", do=show("i-c2")),
    P("כשיש קלט או המרה, רושמים גם את הטיפוס: המספר שש והמחרוזת שש מתנהגים אחרת.", do=show("i-c3")),
    P("וב-print מפעילים את sep ואת end.", say="וב-פְּרִינְט מפעילים את סֶפּ ואת אֶנְד.", do=show("i-c4")),
    P("ואם הפלט לא יוצא כמו שרצינו, משווים את הטבלה לערכים הרצויים, ורואים באיזו שורה הם נפרדים.",
      do=show("i-c5"), hold=0.5),
], stage='<div class="py-stack" style="gap:14px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 עמודה לכל <b>משתנה</b>, שורה לכל <b>פקודה</b>")
         + st.card("i-c2", "rule", "🔑 מחשבים את הצד הימני עם הערכים <b>הנוכחיים</b>")
         + st.card("i-c3", "trap", "⚠️ <code>\"6\"</code> ו-<code>6</code> שונים: רושמים גם טיפוס")
         + st.card("i-c4", "ex", "<code>print</code>: מפעילים <code>sep</code> ו-<code>end</code>")
         + st.card("i-c5", "ex", "באג: משווים לערכים הרצויים, ומחפשים איפה הם נפרדים")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: ארבעת הצעדים", [
    P("קרא. התוכנית קוראת מספר כרטיסים, מחשבת מחיר לפי שלושים וחמש לכרטיס, מוסיפה דמי טיפול של עשרה אחוזים, ומדפיסה.",
      do=show("e1-code", "e1-in", "e1-p1")),
    P("חזה. הקלט הוא שישה כרטיסים. עצרו את הסרטון, בנו טבלה בדף, וכתבו מה יודפס.",
      do=hide("e1-p1") + show("e1-p2"), hold=3.0),
    P("הרץ, צעד אחרי צעד. שורה ראשונה: n הוא המספר שש, אחרי int.", say="הרץ, צעד אחרי צעד. שורה ראשונה: n הוא המספר שש, אחרי אִינְט.",
      do=hide("e1-p2") + show("e1-p3") + pp.step("e1", "e1t", TR1, 0)),
    P("שורה שנייה: שש כפול שלושים וחמש, מאתיים ועשר.", do=pp.step("e1", "e1t", TR1, 1)),
    P("שורה שלישית: הדמים הם מאתיים ועשר בחילוק שלם בעשר, עשרים ואחד.", do=pp.step("e1", "e1t", TR1, 2)),
    P("שורה רביעית: total מקבל את הערך הנוכחי שלו ועוד הדמים: מאתיים שלושים ואחת.",
      say="שורה רביעית: total מקבל את הערך הנוכחי שלו ועוד הדמים: מאתיים שלושים ואחת.", do=pp.step("e1", "e1t", TR1, 3)),
    P("ההדפסה: מאתיים שלושים ואחת, ועשרים ואחד. זה מה שחזינו?", do=pp.step("e1", "e1t", TR1, 4) + show("e1-o1")),
    P("שנה. נשנה את הקלט לשבעה כרטיסים: מה יודפס?", do=pp.unstep("e1", "e1t", TR1, 4) + hide("e1-p3") + show("e1-p4", "e1-c1"), hold=2.0),
    P("מאתיים שישים ותשע, ועשרים וארבעה. החישוב שלנו היה נכון גם לקלט אחר.", do=show("e1-o2")),
    P("ושינוי נוסף: חילוק רגיל במקום חילוק שלם. עצרו וחזו.", do=show("e1-c2"), hold=2.0),
    P("עכשיו שני המספרים עשרוניים, כי חילוק רגיל נותן תמיד עשרוני.", do=show("e1-o3"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e1-code">{w_py.code("e1", EX1_SRC, size=28)}</div>'
         + w_py.table("e1t", ["n", "total", "fee"], TP1, size=26) + '</div>',
   panel=st.card("e1-in", "ex", f"⌨️ הקלט: {m(EX1_IN)}")
         + '<div class="swap" style="height:92px;min-height:92px;flex:none;width:100%">'
         + "".join(f"<div>{st.card(i, 'rule', t)}</div>" for i, t in
                   [("e1-p1", "📖 <b>קרא</b>"), ("e1-p2", "✋ <b>חזה</b>"), ("e1-p3", "▶️ <b>הרץ</b>"), ("e1-p4", "✏️ <b>שנה</b>")])
         + '</div>'
         + w_py.out("e1-o1", EX1_OUT, size=34)
         + st.card("e1-c1", "ex", f"קלט {m(EX1_IN2)}") + w_py.out("e1-o2", EX1_MOD_IN, size=34)
         + st.card("e1-c2", "ex", f"{m('/')} במקום {m('//')}") + w_py.out("e1-o3", EX1_MOD_OP, size=34))

ex2 = Scene("ex2", "דוגמה: מציאת באג בעזרת הטבלה", [
    P("עכשיו תוכנית עם באג. היא קוראת רוחב וגובה של מלבן, ומדפיסה שטח והיקף.", do=show("e2-code", "e2-in")),
    P("הקלט הוא חמש ושלוש. הפלט הרצוי: שטח חמש עשרה, והיקף שש עשרה.", do=show("e2-c1")),
    P("אבל הפלט האמיתי הוא חמש עשרה ושלוש עשרה. משהו לא נכון, ולא ברור איפה.", do=show("e2-o1")),
    P("בונים טבלת מעקב, ומשווים כל שורה לערך הרצוי.", do=pp.step("e2", "e2t", TR2, 0) + show("e2t-r1")),
    P("השטח: חמש כפול שלוש, חמש עשרה. זה בדיוק מה שרצינו.", do=pp.step("e2", "e2t", TR2, 2, prev=(0, 1))),
    P("ההיקף: שתיים כפול חמש, ועוד שלוש, שלוש עשרה. אבל רצינו שש עשרה.", do=pp.step("e2", "e2t", TR2, 3) + show("e2-x3")),
    P("הטבלה מראה בדיוק איפה הערכים נפרדים: בשורה הרביעית. הכפל תופס רק את הרוחב.", do=show("e2-c2")),
    P("התיקון: סוגריים סביב הרוחב והגובה. עכשיו ההיקף הוא שש עשרה.", do=hide("e2-x3") + pp.unstep("e2", "e2t", TR2, 3) + show("e2-c3", "e2-o2"),
      hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e2-code">{w_py.code("e2", EX2_SRC, size=28)}</div>'
         + w_py.table("e2t", ["w", "h", "area", "perimeter"], TP2, size=26) + '</div>',
   panel=st.card("e2-in", "ex", f"⌨️ הקלט: {m('5')} ואחריו {m('3')}")
         + st.card("e2-c1", "rule", f"הרצוי: {m(EX2_WANT)}") + w_py.out("e2-o1", EX2_BAD, size=34)
         + st.card("e2-c2", "trap", "⚠️ <code>2 * w + h</code>: הכפל תופס רק את <code>w</code>")
         + st.card("e2-c3", "ex", f"✏️ תיקון: {m('2 * (w + h)')}") + w_py.out("e2-o2", EX2_FIX_OUT, size=34))

ex3 = Scene("ex3", "דוגמה: יוצרים ובודקים", [
    P("שלב אחרון בשיטה: יוצרים. המשימה: קלט הוא מספר ימים, והפלט הוא כמה שבועות מלאים וכמה ימים נשארו.", do=show("e3-code")),
    P("חילוק שלם בשבע נותן שבועות, ושארית בשבע נותנת את הימים שנשארו.", do=show("e3-m1", "e3-m2")),
    P("בודקים עם כמה קלטים. עשרים ושלוש ימים: שלושה שבועות ויומיים, כי שלוש כפול שבע ועוד שתיים.",
      do=hide("e3-m1", "e3-m2") + show("e3t-r0")),
    P("שבעה ימים: שבוע אחד ואפס ימים. ושישה ימים: אפס שבועות, שישה ימים. אלה מקרי הקצה.", do=show("e3t-r1", "e3t-r2"),
      hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e3-code">{w_py.code("e3", EX3_SRC, size=30)}</div>'
         + w_py.table("e3t", ["input", "output"], EX3_ROWS, size=30) + '</div>')

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: התוכנית אמורה להדפיס כמה קופסאות מלאות של חמישה פריטים יש, וכמה פריטים נשארים.",
      do=show("x-code", "x-t0", "x-t1", "x-t2", "x-t3", "x-t4")),
    P("הקלט הוא עשרים ושלוש. הרצוי: ארבע קופסאות ושלושה פריטים. אבל הקוד מדפיס אפס ושלוש.", do=show("x-o1")),
    P("באיזו שורה הבאג? עצרו את הסרטון, בנו טבלת מעקב וכתבו.", hold=2.5),
    P("שורה ראשונה: items הוא עשרים ושלוש.", say="שורה ראשונה: items הוא עשרים ושלוש.", do=pp.step("x", "xt", TRX, 0)),
    P("שורה שנייה: שארית בחמש, ו-items הופך לשלוש. עשרים ושלוש נמחק.", say="שורה שנייה: שארית בחמש, ו-items הופך לשלוש. עשרים ושלוש נמחק.",
      do=pp.step("x", "xt", TRX, 1)),
    P("שורה שלישית: שלוש בחילוק שלם בחמש, אפס. כאן הערך הראשון שונה מהרצוי.", do=pp.step("x", "xt", TRX, 2) + show("x-x2")),
    P("אבל שורה שלוש עצמה נכונה: היא עובדת עם items שכבר השתנה. הערך השגוי נוצר בשורה שתיים.",
      say="אבל שורה שלוש עצמה נכונה: היא עובדת עם items שכבר השתנה. הערך השגוי נוצר בשורה שתיים.",
      do=hide("x-x2") + show("x-x1", "xt-r3", "xt-r4")),
    P("התשובה: שורה שתיים. היא דורסת את הקלט לפני שמחשבים ממנו את הקופסאות.",
      do=show("q-ok-l2", "q-x-l1", "q-x-l3", "q-x-l4")),
    P("והמלכודת: להצביע על השורה שבה מופיע הערך השגוי, ולא על השורה שבה הוא נוצר.", do=show("q-n-l3", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code">{w_py.code("x", EXAM_SRC, size=28, tags={k: f"שורה {k + 1}" for k in range(5)})}</div>'
         + w_py.table("xt", ["items", "full", "left"], TPX, size=24) + w_py.out("x-o1", EXAM_BAD, size=28) + '</div>',
   panel=w_py.stem(f"הקלט: {m(EXAM_IN)}. הרצוי: {m('4 3')}. באיזו שורה הבאג?") + st.options("q", OPTS, notes={"l3": "מלכודת"})
         + st.card("x-c2", "rule", "🔑 מחפשים איפה הערך <b>נוצר</b>, לא איפה הוא מופיע"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: במבחן חוזים ביד, עם טבלת מעקב: עמודה לכל משתנה ושורה לכל פקודה.", do=show("r-1")),
    P("בכל שורה משתמשים בערכים הנוכחיים, ורושמים גם את הטיפוס כשיש קלט או המרה.", do=show("r-2")),
    P("כשיש באג, משווים את הטבלה לערכים הרצויים, ומחפשים את השורה שבה הם נפרדים. ואת מקור הבעיה, לא רק את הסימפטום.", do=show("r-3")),
    P("ארבעת הצעדים: קרא, חזה, הרץ, שנה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 טבלת מעקב: עמודה לכל משתנה, שורה לכל פקודה")
         + st.card("r-2", "rule", "🔑 ערכים <b>נוכחיים</b>, וגם טיפוס כשיש קלט או המרה")
         + st.card("r-3", "trap", "⚠️ באג: משווים לערכים הרצויים ומחפשים איפה הערך <b>נוצר</b>")
         + st.card("r-4", "ex", "קרא · חזה · הרץ · שנה")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("P07", "python_primm", "PRIMM: מעקב מלא אחר תוכנית", SCENES, bank={})
