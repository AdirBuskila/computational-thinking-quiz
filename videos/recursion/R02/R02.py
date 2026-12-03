# -*- coding: utf-8 -*-
"""R02 · מעקב אחרי ערכים מוחזרים — video script (build: tools/video/vid.py R02).

Source: courses/recursion/C02.js (goal: compute the returned value of factorial-like, digit and power recursions with a table
of calls). Syllabus week 11: solving a problem through sub-cases.
This app has NO real exam bank: the exam scene is an "שאלה בסגנון מבחן" (w_py.stem labels it); bank = the plan's anchor.
Exam-style anchor: SAMP-11-Q5 (power(3, 4), power(5, 0), correct option c), a non-quiz bank item.
Avoided on purpose: every question of the eight recursion levels (C02: dp(2341) digit product, g(n) = g(n - 1) * 2 + 1; C01 and
C03 items) and the lesson's own ds(482) table; boss ids SAMP-11-Q6/7/9/12/13/15.
Worked examples (own): fact(4) with a table of calls, count_digits(90517) with the call stack.
Every call, waiting expression and returned value comes from really running the code (w_recursion.trace, w_py.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_recursion as wr
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
FACT_FN = """def fact(n):
    if n == 0:
        return 1
    return n * fact(n - 1)"""
FACT_SRC = FACT_FN + "\n\nprint(fact(4))"
w_py.check(FACT_SRC, "24")
T1 = wr.trace(FACT_FN, "fact(4)")
assert T1.labels() == [f"fact({k})" for k in (4, 3, 2, 1, 0)] and [c["ret"] for c in T1.calls] == ["24", "6", "2", "1", "1"]
# the table of calls: row k = call, what it waits for, what it returns (each product is checked against the real values)
T1_ROWS = []
for c in T1.calls:
    k = c["id"]
    nval = int(c["args"][0])
    if nval == 0:
        T1_ROWS.append([c["label"], "base", c["ret"]])
    else:
        kid = T1.calls[k + 1]
        assert int(c["ret"]) == nval * int(kid["ret"])
        T1_ROWS.append([c["label"], f"{nval} * {kid['ret']}", c["ret"]])
assert T1_ROWS[-1] == ["fact(0)", "base", "1"] and T1_ROWS[0][1:] == ["4 * 6", "24"]
T1_WAIT = [f"{c['args'][0]} * fact({int(c['args'][0]) - 1})" for c in T1.calls[:-1]]       # what it waits for, before the answer arrives

CD_FN = """def count_digits(n):
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)"""
CD_SRC = CD_FN + "\n\nprint(count_digits(90517))"
w_py.check(CD_SRC, "5")
T2 = wr.trace(CD_FN, "count_digits(90517)")
assert T2.labels() == ["count_digits(90517)", "count_digits(9051)", "count_digits(905)", "count_digits(90)", "count_digits(9)"]
assert [c["ret"] for c in T2.calls] == ["5", "4", "3", "2", "1"] and len(str(90517)) == 5
S2 = wr.stack_steps("s2", T2)

# exam-style anchor SAMP-11-Q5
EXAM_FN = """def power(b, e):
    if e == 0:
        return 1
    return b * power(b, e - 1)"""
EXAM_SRC = EXAM_FN + "\n\nprint(power(3, 4), power(5, 0))"
w_py.check(EXAM_SRC, "81 1")
TX = wr.trace(EXAM_FN, "power(3, 4)")
assert TX.labels() == [f"power(3, {e})" for e in (4, 3, 2, 1, 0)] and [c["ret"] for c in TX.calls] == ["81", "27", "9", "3", "1"]
SX = wr.stack_steps("xs", TX)
assert w_py.run(EXAM_FN + "\nprint(power(5, 0))") == "1"
BAD = EXAM_FN.replace("return 1", "return 0")                     # the trap: a base that returns 0 makes every product 0
assert w_py.run(BAD + "\nprint(power(3, 4), power(5, 0))") == "0 0"
OPTS = [("a", f"{m('81')} ואז {m('0')}"), ("b", f"{m('12')} ואז {m('1')}"), ("c", f"{m('81')} ואז {m('1')}"),
        ("d", f"{m('27')} ואז {m('1')}")]
assert w_py.expr("3 * 4") == "12" and w_py.expr("3 ** 3") == "27" and w_py.expr("3 ** 4") == "81"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לחשב מה פונקציה רקורסיבית מחזירה."),
    P("נבנה טבלת קריאות, ונמלא בה את הערכים המוחזרים מלמטה למעלה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R02 · רקורסיה</div><h1>מעקב אחרי ערכים מוחזרים</h1>'
         '<p>לחשב ערך מוחזר של עצרת, מספר ספרות וחזקה רקורסיביים בעזרת טבלת קריאות.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("כשפונקציה רקורסיבית רצה, הקריאות קודם יורדות, עד שמגיעים למקרה הבסיס."),
    P("בדרך למטה אף קריאה עוד לא יודעת מה התשובה שלה. כל אחת מחכה לזו שמתחתיה.", do=show("i-c1")),
    P("רק מקרה הבסיס יודע את התשובה מיד, וממנו הערכים מתחילים לעלות.", do=show("i-c2")),
    P("בכל קריאה מציבים את הערך שחזר בתוך הביטוי, ומחשבים. וזה מה שהקריאה מחזירה למעלה.", do=show("i-c3")),
    P("הדרך הבטוחה לעקוב אחרי זה היא טבלה: קריאה, למה היא מחכה, ומה היא מחזירה.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 בדרך <b>למטה</b>: כל קריאה מחכה לתשובה של הקריאה שמתחתיה")
         + st.card("i-c2", "rule", "🔑 מקרה הבסיס <b>מחזיר ראשון</b>")
         + st.card("i-c3", "rule", "🔑 בדרך <b>חזרה</b>: מציבים את הערך שחזר, ומחשבים")
         + st.card("i-c4", "ex", "טבלת קריאות: <b>קריאה</b> | <b>מחכה ל-</b> | <b>מחזירה</b>")
         + '</div>', layout="full")

# ex1: factorial with a table of calls (rows shown on the way down, results filled from the bottom)
HID_ROWS = [[c["label"], T1_WAIT[c["id"]] if c["id"] < len(T1_WAIT) else "base", c["ret"]] for c in T1.calls]
ex1 = Scene("ex1", "דוגמה: עצרת", [
    P("נתחיל בעצרת. עצרת של n היא n כפול עצרת של n פחות אחת.", do=show("e1"),
      say="נתחיל בעצרת. עצרת של אֶן היא אֶן כפול עצרת של אֶן פחות אחת."),
    P("מקרה הבסיס: עצרת של אפס היא אחת.", do=wr.mark("e1", None, 1, 2)),
    P("נחשב עצרת של ארבע. השורה הראשונה בטבלה היא הקריאה עצמה.",
      do=hide("e1-m1", "e1-m2") + show("e1-m3", "e1t-r0", "e1t-a0")),
    P("היא מחכה לארבע כפול הקריאה עם שלוש. עוד אין לה תשובה.", do=show("e1t-r1", "e1t-a1") + hide("e1t-a0")),
    P("הקריאה עם שלוש מחכה לשלוש כפול הקריאה עם שתיים.", do=show("e1t-r2", "e1t-a2") + hide("e1t-a1")),
    P("הקריאה עם שתיים מחכה לשתיים כפול הקריאה עם אחת.", do=show("e1t-r3", "e1t-a3") + hide("e1t-a2")),
    P("והקריאה עם אחת מחכה לאחת כפול הקריאה עם אפס.", do=show("e1t-r4", "e1t-a4") + hide("e1t-a3")),
    P("עם אפס זה הבסיס, והוא מחזיר אחת. עכשיו ממלאים את עמודת התשובות, מלמטה.",
      do=show("e1t-c4-2") + hide("e1-m3") + show("e1-m2")),
    P("אחת כפול אחת, זה אחת.", do=show("e1t-c3-2") + hide("e1t-a4") + show("e1t-a3") + hide("e1-m2") + show("e1-m3")),
    P("שתיים כפול אחת, זה שתיים.", do=show("e1t-c2-2") + hide("e1t-a3") + show("e1t-a2")),
    P("שלוש כפול שתיים, זה שש.", do=show("e1t-c1-2") + hide("e1t-a2") + show("e1t-a1")),
    P("וארבע כפול שש, זה עשרים וארבע. הקריאה הראשונה מחזירה עשרים וארבע.",
      do=show("e1t-c0-2") + hide("e1t-a1") + show("e1t-a0", "e1-o"), hold=0.3),
    P("שימו לב שהמילוי הולך מלמטה למעלה, כי כל שורה צריכה את התשובה של השורה שמתחתיה.",
      do=show("e1-c1"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px">'
         + w_py.code("e1", FACT_SRC, size=30, hidden=True) + '</div>',
   panel=w_py.table("e1t", ["call", "waits for", "returns"], HID_ROWS, size=26, hidden=True, hidden_cells=True)
         + w_py.out("e1-o", "24", size=32)
         + st.card("e1-c1", "rule", "🔑 ממלאים את <b>עמודת התשובות</b> מהבסיס למעלה"))

ex2 = Scene("ex2", "דוגמה: כמה ספרות", [
    P("עוד פונקציה: כמה ספרות יש במספר. אם המספר קטן מעשר, יש בו ספרה אחת.", do=show("e2") + wr.mark("e2", None, 1, 2)),
    P("אחרת, מוחקים את הספרה האחרונה, בחילוק שלם בעשר, ומוסיפים אחת בשביל הספרה שמחקנו.",
      do=hide("e2-m1", "e2-m2") + show("e2-m3")),
    P("נריץ על תשעים אלף חמש מאות שבע עשרה, שזה חמש ספרות.", do=S2[0]),
    P("הקריאה הראשונה מוחקת ספרה, וקוראת עם תשעים וחמישים ואחת.", do=S2[1]),
    P("אחר כך תשע מאות וחמש.", do=S2[2]),
    P("אחר כך תשעים.", do=S2[3]),
    P("ואז תשע. זה קטן מעשר, אז זה הבסיס.", do=S2[4] + hide("e2-m3") + show("e2-m1", "e2-m2")),
    P("הבסיס מחזיר אחת.", do=S2[5]),
    P("הקריאה שמעליו מחזירה אחת ועוד אחת, כלומר שתיים.", do=S2[6] + hide("e2-m1", "e2-m2") + show("e2-m3")),
    P("אחר כך שלוש, ואחר כך ארבע.", do=S2[7] + S2[8]),
    P("והקריאה הראשונה מחזירה חמש, בדיוק מספר הספרות.", do=S2[9] + show("e2-o"), hold=0.3),
    P("כל קריאה הוסיפה אחת לתשובה של הקריאה שמתחתיה, ולכן הערך הסופי הוא מספר הקריאות.",
      do=show("e2-c1"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px">' + w_py.code("e2", CD_SRC, size=28, hidden=True)
         + wr.stack("s2", T2, size=26, indent=26) + '</div>',
   panel=w_py.out("e2-o", "5", size=34)
         + st.card("e2-c1", "rule", "🔑 כל קריאה <b>מוסיפה 1</b> לתשובה של הקריאה שמתחתיה"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("xc")),
    P("הפונקציה power מחשבת בסיס בחזקת מעריך. כשהמעריך הוא אפס, היא מחזירה אחת.", do=wr.mark("xc", None, 1, 2),
      say="הפונקציה פָּאוּאֶר מחשבת בסיס בחזקת מעריך. כשהמעריך הוא אפס, היא מחזירה אחת."),
    P("הצעד: הבסיס כפול הקריאה עם מעריך קטן באחת.", do=hide("xc-m1", "xc-m2") + show("xc-m3")),
    P("הקריאה הראשונה היא שלוש בחזקת ארבע. אחריה שלוש בחזקת שלוש, שתיים, אחת, ואפס.",
      do=SX[0] + SX[1] + SX[2] + SX[3] + SX[4]),
    P("עם מעריך אפס זה הבסיס, והוא מחזיר אחת.", do=SX[5] + hide("xc-m3") + show("xc-m1", "xc-m2")),
    P("שלוש כפול אחת, זה שלוש.", do=SX[6] + hide("xc-m1", "xc-m2") + show("xc-m3")),
    P("שלוש כפול שלוש, זה תשע.", do=SX[7]),
    P("שלוש כפול תשע, זה עשרים ושבע.", do=SX[8]),
    P("ושלוש כפול עשרים ושבע, זה שמונים ואחד.", do=SX[9]),
    P("הקריאה השנייה היא חמש בחזקת אפס. היא מגיעה מיד לבסיס, ומחזירה אחת.", do=show("x-o")),
    P("אז הפלט הוא שמונים ואחד, ואחריו אחת.", do=show("q-ok-c", "q-x-a", "q-x-b", "q-x-d"), hold=0.3),
    P("והמלכודת: מקרה בסיס שמחזיר אפס. אז כל המכפלה מתאפסת, והכול יוצא אפס.",
      do=show("q-n-a", "x-c2"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px">' + w_py.code("xc", EXAM_SRC, size=28, hidden=True)
         + wr.stack("xs", TX, size=26, indent=26) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?")
         + st.options("q", OPTS, notes={"a": "בסיס אפס"})
         + w_py.out("x-o", "81 1", size=30)
         + st.card("x-c2", "rule", "🔑 בסיס של כפל מחזיר <b>1</b>, לא 0"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הקריאות יורדות עד מקרה הבסיס, ואז הערכים עולים.", do=show("r-1")),
    P("כל קריאה מציבה את הערך שחזר בביטוי שלה, ומחשבת מה להחזיר.", do=show("r-2")),
    P("טבלת קריאות עוזרת: ממלאים את עמודת התשובות מלמטה למעלה.", do=show("r-3")),
    P("ומקרה הבסיס חייב להחזיר ערך שמתאים לפעולה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 למטה: <b>מחכים</b>. למעלה: <b>מחזירים</b>")
         + st.card("r-2", "rule", "🔑 מציבים את הערך שחזר ומחשבים")
         + st.card("r-3", "ex", "<b>טבלה</b>: ממלאים מהבסיס למעלה")
         + st.card("r-4", "trap", "⚠️ בסיס שמחזיר ערך לא מתאים מקלקל <b>הכול</b>")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("R02", "recursion", "מעקב אחרי ערכים מוחזרים", SCENES, bank={"SAMP-11-Q5": "c"})
