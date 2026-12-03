# -*- coding: utf-8 -*-
"""R01 · מקרה בסיס וצעד רקורסיבי — video script (build: tools/video/vid.py R01).

Source: courses/recursion/C01.js (goal: recognise the base case and the recursive step of a recursive function and compute
its value on a small input). Syllabus week 11: solving a problem through sub-cases.
This app has NO real exam bank: the exam scene is an "שאלה בסגנון מבחן" (w_py.stem labels it); bank = the plan's anchor.
Exam-style anchor: SAMP-11-Q4 (ds(4072), digit sum, correct option d), a non-quiz bank item.
Avoided on purpose: every question of the eight recursion levels (C01: count(5) = 1 + count(n - 1), f(3) -> "done"; the
lesson's own sum_to(4)), plus the boss ids (SAMP-11-Q6/7/9/12/13/15).
Worked examples (own): stars(n) (a string of n stars) and mult(a, b) (multiplication by repeated addition).
Every output, call, stack frame and returned value below comes from really running the code (w_recursion.trace, w_py.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_recursion as wr
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
STARS_FN = """def stars(n):
    if n == 0:
        return ""
    return "*" + stars(n - 1)"""
STARS_SRC = STARS_FN + "\n\nprint(stars(3))"
w_py.check(STARS_SRC, "***")
TR1 = wr.trace(STARS_FN, "stars(3)")
assert TR1.labels() == ["stars(3)", "stars(2)", "stars(1)", "stars(0)"]
assert [c["ret"] for c in TR1.calls] == ["'***'", "'**'", "'*'", "''"]
assert TR1.events == [("call", 0), ("call", 1), ("call", 2), ("call", 3), ("ret", 3), ("ret", 2), ("ret", 1), ("ret", 0)]
S1 = wr.stack_steps("s1", TR1)

MULT_FN = """def mult(a, b):
    if b == 0:
        return 0
    return a + mult(a, b - 1)"""
MULT_SRC = MULT_FN + "\n\nprint(mult(4, 3))"
w_py.check(MULT_SRC, "12")
TR2 = wr.trace(MULT_FN, "mult(4, 3)")
assert TR2.labels() == ["mult(4, 3)", "mult(4, 2)", "mult(4, 1)", "mult(4, 0)"]
assert [c["ret"] for c in TR2.calls] == ["12", "8", "4", "0"]
# the unfolding rows: every line is the same number, computed
UNF = ["mult(4, 3)", "= 4 + mult(4, 2)", "= 4 + 4 + mult(4, 1)", "= 4 + 4 + 4 + mult(4, 0)", "= 4 + 4 + 4 + 0", "= 12"]
assert w_py.expr("4 + 4 + 4 + 0") == "12" and w_py.expr("4 + 4 + 4 + 0") == TR2.calls[0]["ret"]
assert w_py.expr("4 + 8") == "12" and w_py.expr("4 + 4") == "8"

# exam-style anchor SAMP-11-Q4
EXAM_FN = """def ds(n):
    if n < 10:
        return n
    return n % 10 + ds(n // 10)"""
EXAM_SRC = EXAM_FN + "\n\nprint(ds(4072))"
w_py.check(EXAM_SRC, "13")
TX = wr.trace(EXAM_FN, "ds(4072)")
assert TX.labels() == ["ds(4072)", "ds(407)", "ds(40)", "ds(4)"] and [c["ret"] for c in TX.calls] == ["13", "11", "4", "4"]
SX = wr.stack_steps("xs", TX)
assert w_py.expr("2 + 7 + 0 + 4") == "13"
OPTS = [("a", m("4072")), ("b", m("2")), ("c", m("4")), ("d", m("13"))]
assert [o for o, v in OPTS if v == m(TX.value)] == ["d"]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר פונקציה שקוראת לעצמה."),
    P("נלמד לזהות בה שני חלקים: מקרה בסיס, וצעד רקורסיבי."),
    P("נחשב את הערך שלה על קלט קטן, ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R01 · רקורסיה</div><h1>מקרה בסיס וצעד רקורסיבי</h1>'
         '<p>לזהות את מקרה הבסיס ואת הצעד בפונקציה רקורסיבית, ולחשב את ערכה על קלט קטן.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לפעמים הדרך הכי קלה לפתור בעיה היא לפתור בעיה קטנה יותר, מאותו סוג."),
    P("פונקציה רקורסיבית היא פונקציה שקוראת לעצמה, כדי לפתור תת-מקרה קטן יותר.", do=show("i-c1")),
    P("החלק הראשון הוא מקרה בסיס: קלט כל כך קטן שהתשובה ידועה מיד, בלי קריאה נוספת.", do=show("i-c2")),
    P("החלק השני הוא הצעד הרקורסיבי: קוראים לאותה פונקציה על קלט קטן יותר, ומשלימים את החישוב.", do=show("i-c3")),
    P("והכלל החשוב: כל צעד חייב להתקרב למקרה הבסיס, אחרת הקריאות לא ייעצרו אף פעם.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>רקורסיה</b>: פונקציה שקוראת לעצמה על תת-מקרה קטן יותר")
         + st.card("i-c2", "rule", "🔑 <b>מקרה בסיס</b>: קלט קטן, תשובה ידועה, בלי קריאה נוספת")
         + st.card("i-c3", "rule", "🔑 <b>צעד רקורסיבי</b>: אותה פונקציה על קלט קטן יותר, ואז משלימים")
         + st.card("i-c4", "trap", "⚠️ כל צעד חייב <b>להתקרב</b> למקרה הבסיס")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: כוכביות", [
    P("נכתוב פונקציה שמחזירה מחרוזת של n כוכביות.", do=show("e1"),
      say="נכתוב פונקציה שמחזירה מחרוזת של אֶן כוכביות."),
    P("הרעיון: מחרוזת של n כוכביות היא כוכבית אחת, ועוד n פחות אחת כוכביות.", do=show("e1-c1"),
      say="הרעיון: מחרוזת של אֶן כוכביות היא כוכבית אחת, ועוד אֶן פחות אחת כוכביות."),
    P("הבסיס: אפס כוכביות הן המחרוזת הריקה. את זה אפשר להחזיר מיד.", do=show("e1-t2") + wr.mark("e1", None, 2)),
    P("הצעד: כוכבית אחת, ועוד התוצאה של הפונקציה על n פחות אחת.", do=show("e1-t3") + wr.mark("e1", 2, 3),
      say="הצעד: כוכבית אחת, ועוד התוצאה של הפונקציה על אֶן פחות אחת."),
    P("נריץ אותה עם שלוש, ונצפה במחסנית הקריאות.", do=wr.mark("e1", 3), hold=0.2),
    P("הקריאה הראשונה, עם שלוש. שלוש שונה מאפס, אז היא קוראת שוב, עם שתיים.", do=S1[0] + wr.mark("e1", None, 3)),
    P("הקריאה עם שתיים מחכה, וקוראת עם אחת.", do=S1[1]),
    P("הקריאה עם אחת מחכה, וקוראת עם אפס.", do=S1[2]),
    P("עם אפס מגיעים למקרה הבסיס. אין קריאה נוספת.", do=S1[3] + wr.mark("e1", 3, 2)),
    P("עכשיו הקריאות חוזרות. הבסיס מחזיר מחרוזת ריקה.", do=S1[4]),
    P("הקריאה עם אחת מחזירה כוכבית אחת, כי כוכבית ועוד ריק היא כוכבית.", do=S1[5] + wr.mark("e1", 2, 3)),
    P("הקריאה עם שתיים מחזירה שתי כוכביות.", do=S1[6]),
    P("והקריאה הראשונה מחזירה שלוש כוכביות, וזה מה שמודפס.", do=S1[7] + show("e1-o")),
    P("כל קריאה חיכתה לתשובה של הקריאה שמתחתיה, ורק אז השלימה את החישוב שלה.", do=show("e1-c2"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px">'
         + w_py.code("e1", STARS_SRC, size=30, hidden=True, tags={2: "מקרה בסיס", 3: "צעד"})
         + wr.stack("s1", TR1, size=28) + '</div>',
   panel=st.card("e1-c1", "ex", f"תת-מקרה: {m('stars(n)')} היא כוכבית ועוד {m('stars(n - 1)')}")
         + w_py.out("e1-o", "***", size=34)
         + st.card("e1-c2", "rule", "🔑 הערך נבנה <b>בדרך חזרה</b>, מהבסיס למעלה"))

ex2 = Scene("ex2", "דוגמה: כפל בחיבור", [
    P("עוד דוגמה: כפל בעזרת חיבור חוזר. ארבע פעמים שלוש הוא ארבע ועוד ארבע ועוד ארבע.", do=show("e2"),
      say="עוד דוגמה: כפל בעזרת חיבור חוזר. ארבע פעמים שלוש הוא ארבע ועוד ארבע ועוד ארבע."),
    P("הפונקציה מקבלת a ו-b. הקלט שמקטינים בכל צעד הוא b.", do=wr.mark("e2", None, 0),
      say="הפונקציה מקבלת אֵיי ובִּי. הקלט שמקטינים בכל צעד הוא בִּי."),
    P("הבסיס: כשבי שווה לאפס, המכפלה היא אפס. אין מה להוסיף.", do=show("e2-t2") + wr.mark("e2", 0, 2),
      say="הבסיס: כשבִּי שווה לאפס, המכפלה היא אפס. אין מה להוסיף."),
    P("הצעד: מוסיפים a אחד, ועוד המכפלה של a ב-b פחות אחת.", do=show("e2-t3") + wr.mark("e2", 2, 3),
      say="הצעד: מוסיפים אֵיי אחד, ועוד המכפלה של אֵיי בבִּי פחות אחת."),
    P("נפרוס את הקריאה הראשונה, עם ארבע ושלוש.", do=wr.mark("e2", 3) + show("e2-0")),
    P("היא שווה ארבע ועוד הקריאה עם ארבע ושתיים.", do=show("e2-1"),
      say="היא שווה ארבע ועוד הקריאה עם ארבע ושתיים."),
    P("זו שווה ארבע ועוד הקריאה עם ארבע ואחת.", do=show("e2-2")),
    P("וזו ארבע ועוד הקריאה עם ארבע ואפס.", do=show("e2-3")),
    P("הקריאה האחרונה היא הבסיס, והיא פשוט אפס.", do=show("e2-4")),
    P("עכשיו אפשר לחבר: ארבע ועוד ארבע ועוד ארבע, זה שתים עשרה.", do=show("e2-5", "e2-o")),
    P("שימו לב שבכל קריאה b קטן ב-אחת, ולכן אחרי שלוש קריאות מגיעים בדיוק לאפס.", do=show("e2-c1"), hold=0.5,
      say="שימו לב שבכל קריאה בִּי קטן באחת, ולכן אחרי שלוש קריאות מגיעים בדיוק לאפס."),
], stage='<div class="py-stack" style="gap:18px">'
         + w_py.code("e2", MULT_SRC, size=30, hidden=True, tags={2: "בסיס", 3: "צעד"})
         + wr.rows("e2", UNF, size=28) + '</div>',
   panel=w_py.out("e2-o", "12", size=34)
         + st.card("e2-c1", "rule", f"🔑 הצעד מקטין את {m('b')} ב-1, והבסיס הוא {m('b == 0')}"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("xc")),
    P("ds היא פונקציה רקורסיבית. מקרה הבסיס: מספר קטן מעשר, והיא מחזירה אותו.", do=wr.mark("xc", None, 1, 2),
      say="דִּי אֶס היא פונקציה רקורסיבית. מקרה הבסיס: מספר קטן מעשר, והיא מחזירה אותו."),
    P("הצעד: ספרת האחדות, ועוד הפונקציה על המספר בלי הספרה האחרונה.", do=hide("xc-m1", "xc-m2") + show("xc-m3")),
    P("הקריאה הראשונה היא עם ארבעת אלפים שבעים ושתיים. הספרה האחרונה היא שתיים.", do=SX[0]),
    P("הקריאה הבאה היא עם ארבע מאות ושבע. הספרה האחרונה היא שבע.", do=SX[1]),
    P("אחריה ארבעים, והספרה האחרונה אפס.", do=SX[2]),
    P("ועכשיו ארבע. זה קטן מעשר, אז זה הבסיס.", do=SX[3] + wr.mark("xc", 3, 1, 2)),
    P("הבסיס מחזיר ארבע. עכשיו הקריאות חוזרות.", do=SX[4]),
    P("אפס ועוד ארבע, זה ארבע.", do=SX[5]),
    P("שבע ועוד ארבע, זה אחת עשרה.", do=SX[6]),
    P("ושתיים ועוד אחת עשרה, זה שלוש עשרה.", do=SX[7] + hide("xc-m1", "xc-m2") + show("xc-m3", "x-o")),
    P("אז התשובה היא שלוש עשרה. כל הספרות התחברו, בדרך חזרה.", do=show("q-ok-d", "q-x-a", "q-x-b", "q-x-c"), hold=0.3),
    P("והמלכודת: לענות ארבע, ערך הבסיס בלבד, ולשכוח שבדרך חזרה הערכים מתחברים.",
      do=show("q-n-c", "x-c2"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px">' + w_py.code("xc", EXAM_SRC, size=30, hidden=True)
         + wr.stack("xs", TX, size=28) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?")
         + st.options("q", OPTS, notes={"c": "רק הבסיס"})
         + w_py.out("x-o", "13", size=30)
         + st.card("x-c2", "rule", "🔑 הערכים <b>מתחברים</b> בדרך חזרה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: פונקציה רקורסיבית קוראת לעצמה על תת-מקרה קטן יותר.", do=show("r-1")),
    P("מקרה הבסיס הוא קלט קטן שהתשובה עליו ידועה מיד.", do=show("r-2")),
    P("הצעד הרקורסיבי פותר קלט קטן יותר ומשלים את החישוב בדרך חזרה.", do=show("r-3")),
    P("וכל צעד חייב להתקרב למקרה הבסיס. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 <b>רקורסיה</b>: פונקציה שקוראת לעצמה על קלט קטן יותר")
         + st.card("r-2", "rule", "🔑 <b>מקרה בסיס</b>: התשובה ידועה, אין קריאה")
         + st.card("r-3", "ex", "<b>צעד</b>: קלט קטן יותר, ומשלימים בדרך חזרה")
         + st.card("r-4", "trap", "⚠️ הצעד חייב <b>להגיע</b> למקרה הבסיס")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("R01", "recursion", "מקרה בסיס וצעד רקורסיבי", SCENES, bank={"SAMP-11-Q4": "d"})
