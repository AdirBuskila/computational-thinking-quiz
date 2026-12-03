# -*- coding: utf-8 -*-
"""F06 · ניפוי שגיאות שיטתי — video script (build: tools/video/vid.py F06).

Source: courses/functions_debug/C06.js (goal: debug in four steps, read a debug print, tell which error a piece of code raises).
This app has NO real exam bank: the exam scene is an "שאלה בסגנון מבחן" (w_py.stem labels it), bank={}.
Exam-style question (own, original): reading the debug prints of sum_even(4), where the print sits inside the loop but outside the if.
Why not the plan's SAMP-08-Q8: it is the same "total = p overwrites instead of accumulating, find it in the debug prints" bug as
C06-Q2 (total/t = i), a twin of a quiz question, so by the brief's twin rule it is avoided.
Avoided on purpose: every question of the eight functions_debug levels (C06: ordering the four steps, total with t = i and its debug
print, the findbug on total, "cat" + 3, count_digits(0)) and the lesson's total example; the boss ids.
Worked examples (own): factorial(n) with "f = 1" inside the loop (reproduce, isolate with a print, hypothesis, fix, run every test),
and a real NameError / TypeError / IndexError message each.
Every output, table cell and error message is produced by really running the code.
"""
import math
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_functions_debug as fd
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
BUG_SRC = """def factorial(n):
    for i in range(1, n + 1):
        f = 1
        f = f * i
    return f

print(factorial(4))"""
BUG_OUT = fd.run_ok(BUG_SRC, "4")
DBG_SRC = BUG_SRC.replace("        f = f * i\n", "        print(\"debug:\", i, f)\n        f = f * i\n")
DBG_OUT = fd.run_ok(DBG_SRC, "debug: 1 1\ndebug: 2 1\ndebug: 3 1\ndebug: 4 1\n4")
assert math.factorial(4) == 24

FIX_SRC = """def factorial(n):
    f = 1
    for i in range(1, n + 1):
        f = f * i
    return f

print(factorial(4))"""
FIX_OUT = fd.run_ok(FIX_SRC, "24")
DEFS_BUG = BUG_SRC.rsplit("\n\n", 1)[0]
DEFS_FIX = FIX_SRC.rsplit("\n\n", 1)[0]
ROWS = []
for n in (0, 1, 4, 5):
    before = w_py.run(DEFS_BUG + f"\nprint(factorial({n}))").replace("EXC:", "")
    after = w_py.run(DEFS_FIX + f"\nprint(factorial({n}))")
    ROWS.append([str(n), str(math.factorial(n)), before, after])
assert ROWS == [["0", "1", "UnboundLocalError", "1"], ["1", "1", "1", "1"], ["4", "24", "4", "24"], ["5", "120", "5", "120"]]
assert all(r[1] == r[3] for r in ROWS) and ROWS[1][1] == ROWS[1][2]       # only the small case passes by luck

ERR_CASES = [("total = 5\nprint(totl)", "NameError"), ("n = 5\nprint(len(n))", "TypeError"),
             ('word = "cat"\nprint(word[3])', "IndexError")]
ERR_MSG = []
for src, et in ERR_CASES:
    _, tb, err = fd.run_err(src, et)
    ERR_MSG.append(err.msg)
assert ERR_MSG[0].startswith("NameError: name 'totl' is not defined")      # newer Pythons append "Did you mean: 'total'?"
assert ERR_MSG[1:] == ["TypeError: object of type 'int' has no len()", "IndexError: string index out of range"]

# own exam-style question
EXAM_SRC = """def sum_even(limit):
    s = 0
    for i in range(1, limit + 1):
        if i % 2 == 0:
            s += i
        print("debug:", i, s)
    return s

print(sum_even(4))"""
EXAM_OUT = fd.run_ok(EXAM_SRC, "debug: 1 0\ndebug: 2 2\ndebug: 3 2\ndebug: 4 6\n6")
INSIDE_IF = EXAM_SRC.replace("            s += i\n        print(\"debug:\", i, s)", "            s += i\n            print(\"debug:\", i, s)")
assert fd.run_ok(INSIDE_IF, "debug: 2 2\ndebug: 4 6\n6")
ALL = EXAM_SRC.replace("        if i % 2 == 0:\n            s += i\n", "        s += i\n")
assert fd.run_ok(ALL, "debug: 1 1\ndebug: 2 3\ndebug: 3 6\ndebug: 4 10\n10")
S_COL = lambda out: " ".join(l.split()[-1] for l in out[:-1])
OPTS = [("a", f"{m(S_COL(EXAM_OUT))} ואז {m('6')}"), ("b", f"{m('2 6')} ואז {m('6')}"),
        ("c", f"{m('1 3 6 10')} ואז {m('10')}"), ("d", f"{m('0 2 4 6')} ואז {m('6')}")]
assert S_COL(EXAM_OUT) == "0 2 2 6" and S_COL(["debug: 2 2", "debug: 4 6", "6"]) == "2 6"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לנפות באג בארבעה שלבים, ולא לנחש."),
    P("נקרא הדפסת דיבאג, ונזהה איזו שגיאה הקוד זורק."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F06 · פונקציות וניפוי שגיאות</div><h1>ניפוי שגיאות שיטתי</h1>'
         '<p>לנפות באג בארבעה שלבים, לקרוא הדפסת דיבאג, ולזהות את סוג השגיאה שקוד זורק.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("כשקוד לא עובד, לא משנים שורות באקראי ומקווים לטוב. עובדים בארבעה שלבים."),
    P("שלב ראשון, שחזור: מוצאים קלט קטן וקבוע שמראה את הבאג בכל הרצה.", do=show("i-c1")),
    P("שלב שני, בידוד: מוסיפים הדפסות ביניים, ורואים איפה הערכים מפסיקים להיות מה שציפינו.", do=show("i-c2")),
    P("שלב שלישי, השערה: מנסחים במשפט אחד מה שגוי.", do=show("i-c3")),
    P("שלב רביעי, תיקון ובדיקה: מתקנים, ומריצים את כל הבדיקות, לא רק את הדוגמה שנכשלה.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 1. <b>שחזור</b>: קלט קטן וקבוע שמראה את הבאג")
         + st.card("i-c2", "rule", f"🔑 2. <b>בידוד</b>: הדפסות ביניים, ({m('print')}) ובדיקה איפה הערכים משתבשים")
         + st.card("i-c3", "rule", "🔑 3. <b>השערה</b>: משפט אחד על מה שגוי")
         + st.card("i-c4", "rule", "🔑 4. <b>תיקון ובדיקה</b>: מריצים את כל הבדיקות")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: שחזור, בידוד והשערה", [
    P("הבעיה: צריך לחשב עצרת, כלומר להכפיל את המספרים מאחד עד n. עצרת של ארבע אמורה להיות עשרים וארבע.", do=show("e1"),
      say="הבעיה: צריך לחשב עצרת, כלומר להכפיל את המספרים מאחד עד אֶן. עצרת של ארבע אמורה להיות עשרים וארבע."),
    P("שלב ראשון, שחזור. קלט קטן וקבוע: factorial של ארבע. מקבלים ארבע במקום עשרים וארבע.",
      do=fd.mark("e1", None, 7) + show("e1-o-w", "e1-o-0", "e1-c1"),
      say="שלב ראשון, שחזור. קלט קטן וקבוע: פַקְטוֹרְיָאל של ארבע. מקבלים ארבע במקום עשרים וארבע."),
    P("שלב שני, בידוד. מוסיפים הדפסה בתוך הלולאה, שמראה את i ואת f בכל סיבוב.",
      do=hide("e1-m7", "e1-o-w", "e1-c1") + show("e1-l3") + fd.mark("e1", None, 3)),
    P("מריצים. f הוא אחת בכל סיבוב, אפילו ש-i גדל. הערכים מפסיקים להיות נכונים כבר מהסיבוב השני.",
      do=show("e1d-w", "e1d-0", "e1d-1", "e1d-2", "e1d-3", "e1d-4"),
      say="מריצים. אֶף הוא אחת בכל סיבוב, אפילו ש-אִי גדל. הערכים מפסיקים להיות נכונים כבר מהסיבוב השני."),
    P("שלב שלישי, השערה במשפט אחד: השורה f שווה אחת נמצאת בתוך הלולאה, ולכן היא מאפסת את f בכל סיבוב.",
      do=hide("e1-m3") + show("e1-x2", "e1-c2"),
      say="שלב שלישי, השערה במשפט אחד: השורה אֶף שווה אחת נמצאת בתוך הלולאה, ולכן היא מאפסת את אֶף בכל סיבוב.", hold=0.4),
    P("שימו לב: לא ניחשנו. ההדפסה הראתה לנו איפה, וההשערה הסבירה למה.", do=show("e1-c3"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e1", DBG_SRC, hidden=True, size=28, lines_hidden=(3,))
         + fd.console("e1d", DBG_OUT, size=28, hidden=True) + '</div>',
   panel=fd.console("e1-o", BUG_OUT, size=34, hidden=True, caption="ההרצה הראשונה") + st.card("e1-c1", "trap", f"⚠️ מקבלים {m('4')}, ולא {m('24')}")
         + st.card("e1-c2", "ex", "ההשערה: <b>האיפוס</b> נמצא בתוך הלולאה")
         + st.card("e1-c3", "rule", "🔑 הדפסה <b>מבודדת</b>, השערה <b>מסבירה</b>"))

ex2 = Scene("ex2", "דוגמה: תיקון ובדיקת הכול", [
    P("שלב רביעי, תיקון: מעבירים את f שווה אחת אל מחוץ ללולאה, לפניה.", do=show("e2") + fd.mark("e2", None, 1)),
    P("עכשיו המכפלה נצברת, ומקבלים עשרים וארבע. אבל לא מסיימים כאן. מריצים את כל הבדיקות.",
      do=hide("e2-m1") + show("e2-o-w", "e2-o-0")),
    P("בטבלה: מה צריך להיות, מה היה לפני התיקון, ומה אחריו.", do=show("e2t")),
    P("עם אפס, הקוד השבור זרק UnboundLocalError. הלולאה לא רצה, ולכן f אף פעם לא קיבל ערך.", do=show("e2t-r0"),
      say="עם אפס, הקוד השבור זרק אַנְבָּאוּנְד לוֹקָל אֶרוֹר. הלולאה לא רצה, ולכן אֶף אף פעם לא קיבל ערך."),
    P("עם אחת הוא עבד רק במקרה. עם ארבע וחמש הוא נתן תשובות שגויות.", do=show("e2t-r1", "e2t-r2", "e2t-r3")),
    P("אחרי התיקון, כל ארבע השורות נכונות. אפס נותן אחת, כמו שצריך.", do=show("e2t-c0-3", "e2t-c1-3", "e2t-c2-3", "e2t-c3-3"), hold=0.4),
    P("אפס הוא מקרה קצה מצוין לשחזור, כי לולאה שלא רצה בכלל מסבירה הרבה באגים.", do=show("e2-c1"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e2", FIX_SRC, hidden=True, size=28) + fd.console("e2-o", FIX_OUT, size=28, hidden=True)
         + w_py.table("e2t", ["n", "expected", "before", "after"], ROWS, size=26, hidden_cells=True) + '</div>',
   panel=st.card("e2-c1", "rule", "🔑 מריצים <b>את כל</b> הבדיקות, כולל מקרי קצה"))

ex3 = Scene("ex3", "סוגי שגיאות", [
    P("לפעמים הקוד לא רץ בכלל, והודעת השגיאה אומרת מה קרה. את השורה האחרונה קוראים קודם.", do=show("e3-r0", "e3e0-w", "e3e0-0")),
    P("NameError: השם לא מוגדר. כאן שגיאת כתיב: totl במקום total.", do=show("e3c0-x1"),
      say="נֵיים אֶרוֹר: השם לא מוגדר. כאן שגיאת כתיב: טוֹטָל עם שגיאה, במקום טוֹטָל."),
    P("TypeError: פעולה על סוג לא מתאים. len של מספר לא מוגדר.", do=hide("e3c0-x1") + show("e3-r1", "e3e1-w", "e3e1-0", "e3c1-x1"),
      say="טַייפּ אֶרוֹר: פעולה על סוג לא מתאים. לֶן של מספר לא מוגדר."),
    P("IndexError: אינדקס מחוץ לטווח. למחרוזת cat שלושה תווים, ולכן האינדקסים הם אפס עד שתיים.", do=hide("e3c1-x1") + show("e3-r2", "e3e2-w", "e3e2-0", "e3c2-x1"),
      say="אִינְדֶקְס אֶרוֹר: אינדקס מחוץ לטווח. למחרוזת קֵאט שלושה תווים, ולכן האינדקסים הם אפס עד שתיים."),
    P("ויש באג שלא זורק שום שגיאה: באג לוגי. הקוד רץ ונותן תשובה שגויה, כמו העצרת שראינו.", do=hide("e3c2-x1") + show("e3-c1")),
    P("כשיש הודעת שגיאה, היא אומרת איזו שורה ואיזה סוג. כשאין, צריך שחזור והדפסות.", do=show("e3-c2"), hold=0.5),
], stage='<div class="py-stack" style="gap:14px;align-items:flex-start;width:900px">'
         + "".join(f'<div id="e3-r{k}" class="h" style="display:flex;flex-direction:column;gap:6px;align-items:flex-start">'
                   + w_py.code(f"e3c{k}", ERR_CASES[k][0], size=26) + fd.err_box(f"e3e{k}", [ERR_MSG[k]], size=26, hidden=True)
                   + '</div>' for k in range(3)) + '</div>',
   panel=st.card("e3-c1", "trap", "⚠️ <b>באג לוגי</b>: אין שגיאה, והתשובה שגויה")
         + st.card("e3-c2", "rule", "🔑 שגיאה: קוראים את <b>השורה האחרונה</b>"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: לפניכם הדפסות דיבאג בתוך פונקציה. מה ערכי s שמודפסים, ומה התוצאה הסופית?", do=show("x"),
      say="שאלה בסגנון מבחן: לפניכם הדפסות דיבאג בתוך פונקציה. מה ערכי אֶס שמודפסים, ומה התוצאה הסופית?"),
    P("s מתחיל באפס, ו-i רץ מאחת עד ארבע.", do=fd.mark("x", None, 1, 2), say="אֶס מתחיל באפס, ו-אִי רץ מאחת עד ארבע."),
    P("ההדפסה נמצאת אחרי ה-if, באותה הזחה כמוהו. לכן היא רצה בכל סיבוב, גם כשהתנאי שקר.",
      do=hide("x-m1", "x-m2") + show("x-m5"), say="ההדפסה נמצאת אחרי ה-איף, באותה הזחה כמוהו. לכן היא רצה בכל סיבוב, גם כשהתנאי שקר."),
    P("i שווה אחת: אי זוגי, ולכן s נשאר אפס. מודפס debug, אחת, אפס.", do=show("x-o-w", "x-o-0"),
      say="אִי שווה אחת: אי זוגי, ולכן אֶס נשאר אפס. מודפס דִּיבַּאג, אחת, אפס."),
    P("i שווה שתיים: זוגי, ולכן s נהיה שתיים.", do=hide("x-m5") + show("x-m3", "x-m4", "x-o-1"),
      say="אִי שווה שתיים: זוגי, ולכן אֶס נהיה שתיים."),
    P("i שווה שלוש: אי זוגי, s נשאר שתיים. ועדיין מודפסת שורה.", do=hide("x-m3", "x-m4") + show("x-m5", "x-o-2"),
      say="אִי שווה שלוש: אי זוגי, אֶס נשאר שתיים. ועדיין מודפסת שורה."),
    P("i שווה ארבע: זוגי, ו-s נהיה שש.", do=show("x-o-3"), say="אִי שווה ארבע: זוגי, ו-אֶס נהיה שש."),
    P("אחרי הלולאה מחזירים שש, וזה מה שמודפס בסוף.", do=hide("x-m5") + show("x-m6", "x-o-4")),
    P("אז התשובה: אפס, שתיים, שתיים, שש, ואז שש.", do=hide("x-m6") + show("q-ok-a", "q-x-b", "q-x-c", "q-x-d"), hold=0.3),
    P("המלכודת: לחשוב שההדפסה רצה רק כשהתנאי אמת, ולפספס שתי שורות. דיבאג טוב מראה גם סיבובים שבהם לא קרה כלום.",
      do=show("q-n-b", "x-c2"), hold=0.5,
      say="המלכודת: לחשוב שההדפסה רצה רק כשהתנאי אמת, ולפספס שתי שורות. דִּיבַּאג טוב מראה גם סיבובים שבהם לא קרה כלום."),
], stage='<div class="py-stack">' + w_py.code("x", EXAM_SRC, hidden=True, size=28) + fd.console("x-o", EXAM_OUT, size=28, hidden=True) + '</div>',
   panel=w_py.stem("מה ערכי s שמודפסים בשורות debug, ומה מודפס בסוף?")
         + st.options("q", OPTS, notes={"b": "המלכודת"})
         + st.card("x-c2", "rule", "🔑 מקומה של ההדפסה קובע <b>מתי</b> היא רצה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ניפוי שגיאות הוא שיטה, ולא ניחוש.", do=show("r-1")),
    P("משחזרים עם קלט קטן, מבודדים עם הדפסות, מנסחים השערה, ומתקנים.", do=show("r-2")),
    P("אחרי התיקון מריצים את כל הבדיקות, כולל מקרי קצה כמו אפס.", do=show("r-3")),
    P("והשורה האחרונה בהודעת השגיאה אומרת איזה סוג היא. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 שיטה, <b>לא ניחוש</b>")
         + st.card("r-2", "rule", "🔑 שחזור, בידוד, השערה, תיקון")
         + st.card("r-3", "ex", "מריצים <b>את כל</b> הבדיקות, כולל מקרי קצה")
         + st.card("r-4", "trap", f"⚠️ {m('NameError')}, {m('TypeError')}, {m('IndexError')}: <b>השורה האחרונה</b>")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("F06", "functions_debug", "ניפוי שגיאות שיטתי", SCENES, bank={})
