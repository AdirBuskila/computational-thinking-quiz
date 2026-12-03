# -*- coding: utf-8 -*-
"""F07 · באגים בקוד של AI — video script (build: tools/video/vid.py F07).

Source: courses/functions_debug/C07.js (goal: find a bug in AI-written code, choose a test that exposes it, ask the AI a good
follow-up question). Syllabus (docs/syllabus-2026-27.txt, week 7): Socratic dialogue with an AI tool as a graded conversation:
follow-up questions, asking for an explanation and for counter-examples, and critical checking of the answers; week 8: finding
faults in AI-generated code.
This app has NO real exam bank: the exam scene is an "שאלה בסגנון מבחן" (w_py.stem labels it), bank={}.
Exam-style question (own, original): an AI wrote is_leap(year) and forgot the "divisible by 400" exception; which test exposes it.
Why not the plan's SAMP-08-Q12 / Q13: Q12 (count_vowels with range(1, len(s))) is a twin of C07-Q1 (count_a) and the lesson, Q13
(smallest_digit starting from 0) is a twin of C07-Q2 (min_digit), so by the brief's twin rule both are avoided.
Avoided on purpose: every question of the eight functions_debug levels (C07: count_a, min_digit, all_even, is_teen, sum_to,
last_index follow-up) and the lesson's count_a example; the boss ids.
Worked examples (own): has_double(s) with range(len(s) - 2) (a hidden off-by-one at the END), compared test by test with the
contract; and a short Socratic dialogue with an AI tool (a weak follow-up vs a good one).
Every result in the tables is produced by really running the code.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_functions_debug as fd
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
AI_SRC = """def has_double(s):
    for i in range(len(s) - 2):
        if s[i] == s[i + 1]:
            return True
    return False"""
FIX_SRC = AI_SRC.replace("len(s) - 2", "len(s) - 1")
ref = lambda s: any(s[i] == s[i + 1] for i in range(len(s) - 1))     # the contract: two equal neighbouring characters


def call(src, s):
    out = w_py.run(src + f"\nprint(has_double({s!r}))")
    assert out in ("True", "False"), out
    return out


CASES = ["aabc", "abc", "", "abcc"]
ROWS = []
for s in CASES:
    row = [repr(s).replace("'", '"'), str(ref(s)), call(AI_SRC, s), call(FIX_SRC, s)]
    ROWS.append(row)
assert [r[1] == r[2] for r in ROWS] == [True, True, True, False]       # only "abcc" separates the code from the contract
assert all(r[1] == r[3] for r in ROWS)                                  # the fix agrees with the contract on every case
assert ROWS[3] == ['"abcc"', "True", "False", "True"]

# own exam-style question
EXAM_SRC = """def is_leap(year):
    # post: True for a leap year (divisible by 4,
    #       except centuries, unless divisible by 400)
    return year % 4 == 0 and year % 100 != 0"""
leap = lambda y: y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)      # the contract
YEARS = {"a": 2024, "b": 2023, "c": 2000, "d": 1900}
XROWS = []
for k, y in YEARS.items():
    code_v = w_py.run(EXAM_SRC + f"\nprint(is_leap({y}))")
    XROWS.append([str(y), code_v, str(leap(y)), "=" if code_v == str(leap(y)) else "≠"])
assert [r[3] for r in XROWS] == ["=", "=", "≠", "="]               # only 2000 exposes the bug
XROWS = [XROWS[0], XROWS[1], XROWS[3], XROWS[2]]                 # table order: 2024, 2023, 1900, 2000
assert XROWS[3] == ["2000", "False", "True", "≠"] and 2000 % 400 == 0 and 1900 % 400 != 0
OPTS = [(k, m(f"is_leap({y})")) for k, y in YEARS.items()]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבדוק קוד שכלי AI כתב, ונחפש בו באג."),
    P("נבחר בדיקה שחושפת אותו, ונלמד איזו שאלת המשך כדאי לשאול."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F07 · פונקציות וניפוי שגיאות</div><h1>באגים בקוד של AI</h1>'
         '<p>למצוא באג בקוד שכלי AI כתב, לבחור בדיקה שחושפת אותו, ולשאול את ה-AI שאלת המשך טובה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("כלי AI כותבים קוד שנראה נכון, ולפעמים נכשל במקרים מסוימים. הוא גם יגיד לכם שבדק."),
    P("לכן בודקים אותו כמו קוד של אדם אחר: קוראים את החוזה, ומריצים על דוגמה קטנה.", do=show("i-c1")),
    P("הבדיקה שחושפת באג היא זו שבה הקוד והחוזה לא מסכימים.", do=show("i-c2")),
    P("לרוב אלה מקרי קצה: הראשון, האחרון, ערך הגבול, ומחרוזת ריקה.", do=show("i-c3")),
    P("ובדיאלוג סוקרטי עם הכלי שואלים שאלות המשך שמבקשות ראיה, ולא מקבלים את התשובה כמו שהיא.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 קוראים את <b>החוזה</b>, ומריצים בראש על דוגמה קטנה")
         + st.card("i-c2", "rule", "🔑 הבדיקה שחושפת: <b>הקוד והחוזה לא מסכימים</b>")
         + st.card("i-c3", "ex", "מקרי קצה: הראשון, האחרון, הגבול, הריק")
         + st.card("i-c4", "trap", "⚠️ ״בדקתי, זה עובד״ של ה-AI אינו הוכחה")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: חושפים באג בבדיקות", [
    P("ביקשנו מכלי AI פונקציה שבודקת אם יש במחרוזת שני תווים זהים צמודים. הוא כתב את זה, ואמר: בדקתי.",
      do=show("e1")),
    P("החוזה: מוחזר True אם יש שני תווים צמודים שווים, ואחרת False. נשווה את הקוד לחוזה, בדיקה אחרי בדיקה.",
      do=show("e1t")),
    P("מחרוזת רגילה, aabc. החוזה אומר True, והקוד מחזיר True. מסכימים.", do=show("e1t-r0"),
      say="מחרוזת רגילה, אֵיי אֵיי בִּי סִי. החוזה אומר טְרוּ, והקוד מחזיר טְרוּ. מסכימים."),
    P("abc: אין זוג, שניהם False. ומחרוזת ריקה: גם כאן שניהם False.", do=show("e1t-r1", "e1t-r2"),
      say="אֵיי בִּי סִי: אין זוג, שניהם פוֹלְס. ומחרוזת ריקה: גם כאן שניהם פוֹלְס."),
    P("עד עכשיו הכול נראה בסדר, וכאן בדיוק מסתתר הבאג. נבדוק מקרה קצה: הזוג הזהה בסוף, abcc.",
      do=show("e1t-r3"),
      say="עד עכשיו הכול נראה בסדר, וכאן בדיוק מסתתר הבאג. נבדוק מקרה קצה: הזוג הזהה בסוף, אֵיי בִּי סִי סִי."),
    P("החוזה דורש True, והקוד מחזיר False. מצאנו בדיקה שחושפת את הבאג.", do=show("e1t-a3", "e1-m1")),
    P("למה? ל-range נתנו אורך פחות שתיים, והוא עוצר לפני הזוג האחרון. למחרוזת באורך ארבע הוא בודק רק שני זוגות.",
      do=hide("e1-m1") + show("e1-x1", "e1-c1")),
    P("התיקון: אורך פחות אחת. עכשיו הלולאה מגיעה גם לזוג האחרון.", do=hide("e1-x1") + show("e1-m1", "e1t-c0-3", "e1t-c1-3", "e1t-c2-3", "e1t-c3-3"), hold=0.4),
    P("וכל ארבע הבדיקות מסכימות עם החוזה.", do=show("e1-c2"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e1", AI_SRC, hidden=True, size=28)
         + w_py.table("e1t", ["s", "contract", "code", "fixed"], ROWS, size=26, hidden_cells=True) + '</div>',
   panel=st.card("e1-c1", "trap", f"⚠️ {m('range(len(s) - 2)')} מפספס את הזוג האחרון")
         + st.card("e1-c2", "rule", f"🔑 תיקון: {m('range(len(s) - 1)')}, ובדיקה על <b>כל</b> המקרים"))

ex2 = Scene("ex2", "דוגמה: שיחה עם הכלי", [
    P("בשבוע שבע למדנו דיאלוג סוקרטי עם כלי AI: שיחה מדורגת, שבה שואלים ובודקים, ולא רק מקבלים.", do=show("e2c-0")),
    P("הכלי עונה עם קוד, ומצהיר שבדק אותו.", do=show("e2c-1")),
    P("שאלת המשך חלשה: ״אתה בטוח?״. הכלי יגיד כן, ואנחנו לא למדנו כלום.", do=show("e2c-2", "e2c-3")),
    P("שאלת המשך טובה מבקשת ראיה: להריץ על מקרה קצה מסוים, ולהראות את התוצאה.", do=show("e2c-4")),
    P("עכשיו הכלי חייב להראות, והבאג נחשף: abcc מחזירה False.", do=show("e2c-5"),
      say="עכשיו הכלי חייב להראות, והבאג נחשף: אֵיי בִּי סִי סִי מחזירה פוֹלְס."),
    P("אפשר להמשיך בשאלות: למה זה נכשל, ותן דוגמה נגדית נוספת.", do=show("e2-c1")),
    P("ואת התשובה של הכלי בודקים בעצמנו. היא טענה לבדיקה, ולא עובדה.", do=show("e2-c2"), hold=0.5),
], stage='<div class="py-stack">' + fd.chat("e2c", [
    ("me", "כתוב פונקציה שמחזירה True אם יש במחרוזת שני תווים זהים צמודים."),
    ("ai", "הנה הקוד. בדקתי אותו, והוא עובד."),
    ("me", "אתה בטוח?"),
    ("ai", "כן, בטוח."),
    ("me", 'תריץ אותה על "abcc" ועל מחרוזת ריקה, ותראה לי מה היא מחזירה.'),
    ("ai", 'על "abcc" היא מחזירה False. זה לא נכון: החוזה דורש True. הלולאה לא בודקת את הזוג האחרון.')]) + '</div>',
   panel=st.card("e2-c1", "ex", "שאלות המשך: <b>הסבר</b>, ו<b>דוגמה נגדית</b>")
         + st.card("e2-c2", "rule", "🔑 תשובה של AI = <b>טענה</b> שצריך לבדוק"))
assert call(AI_SRC, "abcc") == "False" and call(AI_SRC, "") == "False"      # what the last message says is true

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: כלי AI כתב את is_leap, שבודקת אם שנה היא מעוברת. איזו בדיקה חושפת את הבאג?",
      do=show("x"), say="שאלה בסגנון מבחן: כלי AI כתב את אִיז לִיפּ, שבודקת אם שנה היא מעוברת. איזו בדיקה חושפת את הבאג?"),
    P("לפי החוזה, שנה מעוברת מתחלקת בארבע, חוץ ממאות, אלא אם היא מתחלקת בארבע מאות.", do=fd.mark("x", None, 1, 2)),
    P("הקוד בודק חלוקה בארבע, ושהשנה לא מתחלקת במאה. את החריג של ארבע מאות הוא שכח.",
      do=hide("x-m1", "x-m2") + fd.mark("x", None, 3)),
    P("לכל בדיקה מחשבים שני ערכים: מה הקוד מחזיר, ומה החוזה דורש.", do=show("xt")),
    P("אלפיים עשרים וארבע: שניהם True. מסכימים.", do=show("xt-r0"), say="אלפיים עשרים וארבע: שניהם טְרוּ. מסכימים."),
    P("אלפיים עשרים ושלוש: שניהם False. גם כאן מסכימים.", do=show("xt-r1"), say="אלפיים עשרים ושלוש: שניהם פוֹלְס. גם כאן מסכימים."),
    P("אלף תשע מאות: מתחלקת במאה ולא בארבע מאות, ולכן שניהם False. עוד הסכמה.", do=show("xt-r2"),
      say="אלף תשע מאות: מתחלקת במאה ולא בארבע מאות, ולכן שניהם פוֹלְס. עוד הסכמה."),
    P("אלפיים: מתחלקת בארבע מאות, ולכן החוזה דורש True. והקוד מחזיר False.", do=show("xt-r3", "xt-a3"),
      say="אלפיים: מתחלקת בארבע מאות, ולכן החוזה דורש טְרוּ. והקוד מחזיר פוֹלְס."),
    P("אז הבדיקה שחושפת את הבאג היא זו עם אלפיים.", do=show("q-ok-c", "q-x-a", "q-x-b", "q-x-d"), hold=0.3),
    P("המלכודת: לבחור אלף תשע מאות, כי היא נראית כמו מקרה קצה. אבל עליה הקוד והחוזה מסכימים.",
      do=show("q-n-d", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("x", EXAM_SRC, hidden=True, size=28)
         + w_py.table("xt", ["year", "code", "contract", ""], XROWS, size=28) + '</div>',
   panel=w_py.stem("איזו בדיקה חושפת את הבאג?") + st.options("q", OPTS, notes={"d": "המלכודת"})
         + st.card("x-c2", "rule", "🔑 מחשבים <b>שני ערכים</b>: קוד וחוזה. הבדיקה: איפה הם שונים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: קוד של AI בודקים כמו קוד של כל אדם אחר.", do=show("r-1")),
    P("קוראים את החוזה, ובכל בדיקה משווים את מה שהקוד מחזיר למה שהחוזה דורש.", do=show("r-2")),
    P("הבדיקה שחושפת באג היא כמעט תמיד מקרה קצה.", do=show("r-3")),
    P("ושאלת המשך טובה מבקשת הרצה על מקרה מסוים, ולא ״אתה בטוח?״. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 קוד של AI = קוד שצריך <b>לבדוק</b>")
         + st.card("r-2", "rule", "🔑 משווים <b>קוד מול חוזה</b>, בדיקה אחרי בדיקה")
         + st.card("r-3", "ex", "הבדיקה שחושפת: <b>מקרה קצה</b>")
         + st.card("r-4", "trap", "⚠️ ״אתה בטוח?״ לא מוכיח כלום. מבקשים <b>הרצה</b>")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("F07", "functions_debug", "באגים בקוד של AI", SCENES, bank={})
