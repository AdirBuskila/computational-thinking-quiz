# -*- coding: utf-8 -*-
"""R06 · באגים ברקורסיה ובקוד של AI — video script (build: tools/video/vid.py R06).

Source: courses/recursion/C06.js (goal: spot a missing base case, a base case that is never reached, a missing return and a
wrong step, also in code written by an AI tool). Syllabus week 11: AI as a code assistant, tests and a critical look at its output.
This app has NO real exam bank: the exam scene is an "שאלה בסגנון מבחן" (w_py.stem labels it); bank = the plan's anchor.
Exam-style anchor: SAMP-11-Q14 (an AI-written factorial whose base returns 0; the bug is on line 3, correct option b), a
non-quiz bank item.
Avoided on purpose: every question of the eight recursion levels (C06: f(3) with no return "done", g(5) = n + g(n - 2),
last_index with s[-1]; the lesson's own countdown), the boss ids (SAMP-11-Q6/7/9/12/13/15: half_sum and list_sum with len == 1
are the twins I did not use), and SAMP-11-Q8 (total(n) with no base, the R08 walkthrough).
Worked examples (own): up(n) whose step moves away from the base (RecursionError), tri(n) with a missing return (None, then
TypeError), is_pow2(n) written by an AI tool: it passes the easy tests and fails on 0.
Every output, error message, call and test result comes from really running the code (w_recursion.trace / error_line, w_py).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_recursion as wr
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
UP_FN = """def up(n):
    if n == 0:
        return 0
    return n + up(n + 1)"""
UP_SRC = UP_FN + "\n\nprint(up(3))"
E1 = wr.error_line(UP_SRC)
assert E1.startswith("RecursionError: maximum recursion depth exceeded") and w_py.run(UP_SRC) == "EXC:RecursionError"
T1 = wr.trace(UP_FN, "up(3)", max_calls=6)
assert T1.truncated and T1.labels() == ["up(3)", "up(4)", "up(5)", "up(6)", "up(7)", "up(8)"]
S1 = wr.stack_steps("s1", T1)
UP_OK = UP_FN.replace("up(n + 1)", "up(n - 1)")
w_py.check(UP_OK + "\n\nprint(up(3))", "6")
UP_BAD_LINE = 3

TRI_FN = """def tri(n):
    if n == 0:
        return 0
    total = n + tri(n - 1)"""
TRI_SRC = TRI_FN + "\n\nprint(tri(1))\nprint(tri(2))"
assert w_py.run(TRI_FN + "\nprint(tri(1))") == "None"
E2 = wr.error_line(TRI_SRC)
assert E2.startswith("TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'")
TRI_OK = TRI_FN.replace("total = n + tri(n - 1)", "return n + tri(n - 1)")
w_py.check(TRI_OK + "\n\nprint(tri(1))\nprint(tri(2))", "1\n3")
T2 = wr.trace(TRI_FN, "tri(1)")
assert T2.labels() == ["tri(1)", "tri(0)"] and [c["ret"] for c in T2.calls] == ["None", "0"]
S2 = wr.stack_steps("s2", T2)

POW_FN = """def is_pow2(n):
    if n == 1:
        return True
    if n % 2 != 0:
        return False
    return is_pow2(n // 2)"""
POW_TESTS = [(8, "True"), (6, "False"), (1, "True"), (12, "False"), (0, "EXC:RecursionError")]
for v, want in POW_TESTS:                                               # the easy tests pass, the edge case 0 breaks it
    assert w_py.run(POW_FN + f"\nprint(is_pow2({v}))") == want, v
POW_ROWS = [[f"is_pow2({v})", ("RecursionError" if r.startswith("EXC") else r)] for v, r in POW_TESTS]
POW_OK = POW_FN.replace("    if n == 1:", "    if n < 1:\n        return False\n    if n == 1:")
assert w_py.run(POW_OK + "\nprint(is_pow2(0), is_pow2(8), is_pow2(6))") == "False True False"
T3 = wr.trace(POW_FN, "is_pow2(0)", max_calls=4)
assert T3.truncated and T3.labels() == ["is_pow2(0)"] * 4              # 0 // 2 is 0 again: the step never gets closer

# exam-style anchor SAMP-11-Q14 (an AI-written factorial)
EXAM_FN = """def factorial(n):
    if n == 0:
        return 0
    return n * factorial(n - 1)"""
assert w_py.run(EXAM_FN + "\nprint(factorial(3), factorial(5), factorial(0))") == "0 0 0"
TX = wr.trace(EXAM_FN, "factorial(3)")
assert TX.labels() == ["factorial(3)", "factorial(2)", "factorial(1)", "factorial(0)"] and [c["ret"] for c in TX.calls] == ["0"] * 4
SX = wr.stack_steps("xs", TX)
EXAM_OK = EXAM_FN.replace("return 0", "return 1")
w_py.check(EXAM_OK + "\n\nprint(factorial(3))", "6")
OPTS = [("a", "שורה 4"), ("b", "שורה 3"), ("c", "שורה 2"), ("d", "שורה 1")]
EXAM_SHOW = EXAM_FN + "\n\nprint(factorial(3))"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד למצוא באגים בפונקציות רקורסיביות."),
    P("נראה מקרה בסיס שלא מגיעים אליו, חסר return, ובאג בקוד שכלי AI כתב.",
      say="נראה מקרה בסיס שלא מגיעים אליו, חסר רִיטֶרְן, ובאג בקוד שכלי אֵיי אַיי כתב."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R06 · רקורסיה</div><h1>באגים ברקורסיה ובקוד של AI</h1>'
         '<p>לזהות מקרה בסיס חסר או שלא נתפס, return חסר וצעד שגוי, גם בקוד שכלי AI כתב.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("ברקורסיה יש בעיקר ארבעה באגים, ורוב הבאגים מתגלים כבר על הקלט הקטן ביותר."),
    P("הראשון: אין מקרה בסיס, או שהצעד לא מגיע אליו. הקריאות לא נעצרות, ופייתון זורקת RecursionError.", do=show("i-c1"),
      say="הראשון: אין מקרה בסיס, או שהצעד לא מגיע אליו. הקריאות לא נעצרות, ופַּייתוֹן זורקת רִיקֶרְז'ן אֶרוֹר."),
    P("השני: מקרה בסיס שמחזיר ערך שגוי. הערך הזה נכנס לכל התוצאות.", do=show("i-c2")),
    P("השלישי: חסר return בצעד. הקריאה מחזירה None.", do=show("i-c3"),
      say="השלישי: חסר רִיטֶרְן בצעד. הקריאה מחזירה נוֹן."),
    P("והרביעי: מקרה קצה שהבסיס לא מכסה, כמו אפס או קלט ריק.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "trap", f"⚠️ <b>בסיס חסר</b> או שלא מגיעים אליו: {m('RecursionError')}")
         + st.card("i-c2", "trap", "⚠️ <b>בסיס שגוי</b>: הערך שלו נכנס לכל התוצאות")
         + st.card("i-c3", "trap", f"⚠️ <b>חסר return</b> בצעד: מקבלים {m('None')}")
         + st.card("i-c4", "trap", "⚠️ <b>מקרה קצה</b> שהבסיס לא תופס: 0, ריק")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: בסיס שלא מגיעים אליו", [
    P("הפונקציה up אמורה לסכם מ-n ועד אפס. יש בה בסיס, והוא נראה תקין.", do=show("e1"),
      say="הפונקציה אַפּ אמורה לסכם מאֶן ועד אפס. יש בה בסיס, והוא נראה תקין."),
    P("נבדוק את הצעד: האם הוא מתקרב לבסיס? הבסיס הוא אפס.", do=wr.mark("e1", None, 1, 2)),
    P("נריץ עם שלוש. הקריאה הראשונה היא שלוש.", do=hide("e1-m1", "e1-m2") + show("e1-m3") + S1[0]),
    P("היא קוראת לא עם שתיים, אלא עם ארבע.", do=S1[1]),
    P("ואז חמש, שש, שבע, שמונה. המספר גדל, והבסיס, אפס, נשאר מאחור.", do=S1[2] + S1[3] + S1[4] + S1[5]),
    P("אף קריאה לא מחזירה, והמחסנית רק גדלה. בסוף פייתון עוצרת אותה בשגיאה.", do=show("e1-con-w", "e1-con-0"),
      say="אף קריאה לא מחזירה, והמחסנית רק גדלה. בסוף פַּייתוֹן עוצרת אותה בשגיאה."),
    P("התיקון: הצעד חייב להקטין. אחת פחות, ולא אחת יותר.", do=show("e1-c1", "e1-x3")),
    P("עם התיקון, שלוש מחזירה שש.", do=show("e1-o2"), hold=0.5),
], stage='<div class="py-stack" style="gap:16px">' + w_py.code("e1", UP_SRC, size=26, hidden=True)
         + wr.stack("s1", T1, size=24, indent=20)
         + wr.console("e1-con", [E1], size=24, hidden=True) + '</div>',
   panel=st.card("e1-c1", "rule", f"🔑 הצעד חייב להיות <b>{m('n - 1')}</b>, לא {m('n + 1')}")
         + w_py.out("e1-o2", "6", size=34))

ex2 = Scene("ex2", "דוגמה: חסר return", [
    P("הפונקציה tri אמורה לחשב סכום מאחד עד n. בבסיס היא מחזירה אפס.", do=show("e2"),
      say="הפונקציה טְרַיי אמורה לחשב סכום מאחד עד אֶן. בבסיס היא מחזירה אפס."),
    P("בצעד יש חישוב יפה, אבל הוא נשמר במשתנה, ואף אחד לא מחזיר אותו.", do=wr.mark("e2", None, 3) + show("e2-x3")),
    P("נריץ עם אחת. הקריאה הראשונה קוראת עם אפס, והבסיס מחזיר אפס.", do=S2[0] + S2[1]),
    P("הקריאה הראשונה מחשבת אחת ועוד אפס, ושומרת במשתנה. ואז הפונקציה נגמרת.", do=S2[2]),
    P("כשפונקציה מסתיימת בלי return, היא מחזירה None. הנה ההדפסה.", do=S2[3] + show("e2-o1"),
      say="כשפונקציה מסתיימת בלי רִיטֶרְן, היא מחזירה נוֹן. הנה ההדפסה."),
    P("ועם שתיים זה גרוע יותר: שתיים ועוד None. אי אפשר לחבר מספר ל-None.", do=show("e2-con-w", "e2-con-0", "e2-o2"),
      say="ועם שתיים זה גרוע יותר: שתיים ועוד נוֹן. אי אפשר לחבר מספר לנוֹן."),
    P("התיקון: להחזיר את החישוב, עם return לפני השורה.", do=show("e2-c1"),
      say="התיקון: להחזיר את החישוב, עם רִיטֶרְן לפני השורה."),
    P("עכשיו התוצאות הן אחת ושלוש.", do=show("e2-o3"), hold=0.5),
], stage='<div class="py-stack" style="gap:16px">' + w_py.code("e2", TRI_SRC, size=26, hidden=True)
         + wr.stack("s2", T2, size=24, indent=20)
         + wr.console("e2-con", [E2], size=22, hidden=True) + '</div>',
   panel=w_py.out("e2-o1", "None", size=32) + w_py.out("e2-o2", "TypeError", size=32)
         + st.card("e2-c1", "rule", f"🔑 הצעד חייב <b>{m('return')}</b>, אחרת מקבלים {m('None')}")
         + w_py.out("e2-o3", "1\n3", size=32))

ex3 = Scene("ex3", "קוד של AI", [
    P("עכשיו קוד שכלי AI כתב: פונקציה שבודקת אם מספר הוא חזקה של שתיים.", do=show("e3"),
      say="עכשיו קוד שכלי אֵיי אַיי כתב: פונקציה שבודקת אם מספר הוא חזקה של שתיים."),
    P("הכלי גם כתב בדיקות, והן עברו: שמונה כן, שש לא, אחת כן, שתים עשרה לא.", do=show("e3t-r0", "e3t-r1", "e3t-r2", "e3t-r3")),
    P("אבל לבדוק קוד של AI אומר לחפש מקרי קצה: אפס, אחד, ריק. הכלי לא בדק את האפס.", do=show("e3-c1")),
    P("נריץ עם אפס. אפס חלקי שתיים בחילוק שלם הוא אפס, והצעד לא מקטין כלום.", do=show("e3t-r4") + wr.mark("e3", None, 5)),
    P("זו אותה קריאה שוב ושוב, ולכן יש RecursionError.", do=show("e3-c2"),
      say="זו אותה קריאה שוב ושוב, ולכן יש רִיקֶרְז'ן אֶרוֹר."),
    P("התיקון: בסיס נוסף, שמחזיר False לכל מספר שקטן מאחד.", do=show("e3-fix"),
      say="התיקון: בסיס נוסף, שמחזיר פוֹלְס לכל מספר שקטן מאחד."),
    P("ואחרי תיקון, הבדיקות הישנות ממשיכות לעבור, וגם אפס עובד.", do=show("e3-c3"), hold=0.5),
], stage='<div class="py-stack" style="gap:16px">' + w_py.code("e3", POW_FN, size=26, hidden=True)
         + f'<div id="e3-fix" class="h">{w_py.code("e3f", POW_OK, size=22)}</div></div>',
   panel=w_py.table("e3t", ["test", "result"], POW_ROWS, size=26, hidden=True)
         + st.card("e3-c1", "rule", "🔑 בקוד של AI בודקים <b>מקרי קצה</b>: 0, 1, קלט ריק")
         + st.card("e3-c2", "trap", f"⚠️ {m('0 // 2')} הוא {m('0')}: הצעד לא מתקרב לבסיס")
         + st.card("e3-c3", "rule", "🔑 מבקשים מהכלי <b>גם בדיקות</b>, ובודקים אותן בעצמנו"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: כלי AI כתב פונקציה לעצרת, והיא מחזירה אפס לכל קלט. באיזו שורה הבאג?", do=show("xc") + show("xc-t0", "xc-t1", "xc-t2", "xc-t3")),
    P("נתחיל מהקלט הקטן. עם אפס, התנאי נכון, והפונקציה מחזירה מיד אפס. אבל עצרת של אפס היא אחת.",
      do=wr.mark("xc", None, 1, 2)),
    P("נריץ עם שלוש. הקריאות יורדות עד אפס, בדיוק כמו שצריך.", do=hide("xc-m1", "xc-m2") + show("xc-m3") + SX[0] + SX[1] + SX[2] + SX[3]),
    P("הבסיס מחזיר אפס. ועכשיו, כל קריאה כופלת בערך שחזר.", do=SX[4] + hide("xc-m3") + show("xc-m2")),
    P("אחת כפול אפס, אפס. שתיים כפול אפס, אפס. ושלוש כפול אפס, אפס.", do=SX[5] + SX[6] + SX[7]),
    P("כל הערכים נבנים ממקרה הבסיס, ולכן ערך שגוי בו הורס את כולם.", do=show("x-c1")),
    P("אז הבאג בשורה שלוש: מקרה הבסיס. התנאי בשורה שתיים נכון, והצעד בשורה ארבע גם.",
      do=show("q-ok-b", "q-x-a", "q-x-c", "q-x-d"), hold=0.3),
    P("והמלכודת: להאשים את הצעד, כי הוא מה שמוכפל. אבל בצעד אין שום בעיה.",
      do=show("q-n-a"), hold=0.5),
], stage='<div class="py-stack" style="gap:16px">'
         + w_py.code("xc", EXAM_SHOW, size=26, hidden=True, tags={0: "שורה 1", 1: "שורה 2", 2: "שורה 3", 3: "שורה 4"})
         + wr.stack("xs", TX, size=24, indent=22) + '</div>',
   panel=w_py.stem("באיזו שורה הבאג?")
         + st.options("q", OPTS, notes={"a": "הצעד תקין"})
         + st.card("x-c1", "rule", "🔑 תוצאה שגויה <b>בכל</b> הקלטים: מתחילים מהבסיס"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בודקים תמיד אם יש בסיס, ואם הצעד באמת מתקרב אליו.", do=show("r-1")),
    P("בודקים שהבסיס מחזיר ערך נכון, ושיש return בצעד.", do=show("r-2")),
    P("ומריצים על הקלט הקטן ביותר ועל מקרי קצה, גם בקוד של כלי AI.", do=show("r-3")),
    P("כי להגיד שהקוד נכון זו לא בדיקה. רק הרצה היא בדיקה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 יש <b>בסיס</b>, והצעד <b>מתקרב</b> אליו?")
         + st.card("r-2", "rule", f"🔑 הבסיס מחזיר ערך <b>נכון</b>, ובצעד יש {m('return')}")
         + st.card("r-3", "ex", "מריצים על <b>הקלט הקטן</b> ועל <b>מקרי קצה</b>")
         + st.card("r-4", "trap", "⚠️ ״הכלי אמר שזה נכון״ אינו בדיקה")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("R06", "recursion", "באגים ברקורסיה ובקוד של AI", SCENES, bank={"SAMP-11-Q14": "b"})
