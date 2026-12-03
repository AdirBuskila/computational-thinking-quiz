# -*- coding: utf-8 -*-
"""F08 · אתגר הפונקציות והבאגים (boss) — video script (build: tools/video/vid.py F08).

Source: courses/functions_debug/C08.js (boss: print vs return, local variables, a chain of calls, bugs in AI code).
This app has NO real exam bank: the three questions are "שאלות בסגנון מבחן" (w_py.stem labels them), bank={}.
Why no bank anchors (the plan lists SAMP-08-Q11 + Q16 + Q2): Q11 (the four debugging steps) is a twin of C06-Q1 (ordering the
same four steps), Q16 (count_digits(0)) is a twin of C06-Q5 (count_digits(0)), and Q2 (count reset) is already F03's exam
question, so all three are replaced by original exam-style questions.
Exam-style questions (own, original): (1) fix(n): a branch that prints and a branch that returns, None in the result; (2) apply(score) calling extra(score), whose local bonus hides the global bonus (scope + a chain of calls); (3) reverse_word(s) written by an AI tool, and which test exposes the bug (a palindrome hides it).
Avoided on purpose: every question of the eight functions_debug levels and the boss ids (SAMP-08-Q1/Q3/Q5/Q14/Q17, SAMP-07-Q7).
Every output and table cell is produced by really running the code.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_functions_debug as fd
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
Q1_SRC = """def fix(n):
    if n < 0:
        print("neg")
    else:
        return n * 2

a = fix(-4)
b = fix(5)
print(a, b)"""
Q1_OUT = fd.run_ok(Q1_SRC, "neg\nNone 10")
assert Q1_OUT != ["None 10"] and -4 * 2 == -8
Q1_OPTS = [("a", f"{m('neg')} ואז {m('None 10')}"), ("b", f"{m('neg')} ואז {m('-8 10')}"), ("c", m("None 10")),
           ("d", "שגיאה: " + m("TypeError"))]

Q2_SRC = """bonus = 10

def extra(score):
    bonus = score // 5
    return bonus

def apply(score):
    return score + extra(score)

print(apply(40), bonus)"""
Q2_OUT = fd.run_ok(Q2_SRC, "48 10")
assert 40 // 5 == 8 and 40 + 10 == 50 and 40 + 8 == 48
Q2_OPTS = [("a", m("50 10")), ("b", m("48 10")), ("c", m("48 8")), ("d", "שגיאה: " + m("UnboundLocalError"))]

Q3_SRC = """def reverse_word(s):
    result = ""
    for ch in s:
        result = result + ch
    return result"""
CASES = ["level", "noon", "x", "abc"]
Q3_ROWS = []
for s in CASES:
    code_v = w_py.run(Q3_SRC + f"\nprint(reverse_word({s!r}))")
    want = s[::-1]
    Q3_ROWS.append([f'"{s}"', f'"{code_v}"', f'"{want}"', "=" if code_v == want else "≠"])
assert [r[3] for r in Q3_ROWS] == ["=", "=", "=", "≠"]                      # only the non-palindrome exposes the bug
assert Q3_ROWS[3] == ['"abc"', '"abc"', '"cba"', "≠"]
Q3_FIX = Q3_SRC.replace("result = result + ch", "result = ch + result")
assert all(w_py.run(Q3_FIX + f"\nprint(reverse_word({s!r}))") == s[::-1] for s in CASES)
Q3_OPTS = [("a", m('reverse_word("level")')), ("b", m('reverse_word("noon")')), ("c", m('reverse_word("x")')),
           ("d", m('reverse_word("abc")'))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה אתגר הסיום של הפונקציות והבאגים."),
    P("נפתור שלוש שאלות בסגנון מבחן: הדפסה מול החזרה, משתנים מקומיים, ובאג בקוד של AI."),
    P("בכל שאלה נחפש את המלכודת.", hold=0.4),
], stage='<div class="kicker">F08 · פונקציות וניפוי שגיאות</div><h1>אתגר הפונקציות והבאגים</h1>'
         '<p>שלוש שאלות בסגנון מבחן: print מול return, משתנים מקומיים, ובאג בקוד של AI.</p>', layout="title")

idea = Scene("idea", "לפני שמתחילים", [
    P("לפני כל שאלה, שלושה כללים שעוזרים לא ליפול."),
    P("אחד: מה שהודפס בתוך פונקציה אינו מה שהוחזר. בלי return מחזירים None.", do=show("i-c1"),
      say="אחד: מה שהודפס בתוך פונקציה אינו מה שהוחזר. בלי רִיטֶרְן מחזירים נוֹן."),
    P("שתיים: השמה בפונקציה יוצרת משתנה מקומי, והגלובלי נשאר כמו שהיה.", do=show("i-c2")),
    P("שלוש: בקוד של AI משווים את מה שהקוד עושה למה שהחוזה דורש, ומחפשים קלט שבו הם שונים.", do=show("i-c3"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 {m('print')} <b>מציג</b>, {m('return')} <b>מחזיר</b>. בלי {m('return')}: {m('None')}")
         + st.card("i-c2", "rule", "🔑 השמה בפונקציה = <b>מקומי חדש</b>, והגלובלי לא משתנה")
         + st.card("i-c3", "rule", "🔑 קוד של AI: <b>קוד מול חוזה</b>, ומקרה קצה שחושף")
         + '</div>', layout="full")

q1 = Scene("q1", "שאלה 1: print מול return", [
    P("שאלה ראשונה: מה ידפיס הקוד?", do=show("q1c")),
    P("fix מקבלת מספר. בענף אחד היא מדפיסה, ובענף השני היא מחזירה.", do=fd.mark("q1c", None, 2, 4),
      say="פִיקְס מקבלת מספר. בענף אחד היא מדפיסה, ובענף השני היא מחזירה."),
    P("קוראים לה עם מינוס ארבע. התנאי אמת, ולכן מודפס neg.", do=hide("q1c-m2", "q1c-m4") + fd.mark("q1c", None, 6, 2) + show("q1o-w", "q1o-0"),
      say="קוראים לה עם מינוס ארבע. התנאי אמת, ולכן מודפס נֶג."),
    P("אבל בענף הזה אין return. הפונקציה נגמרת, ולכן a מקבל None.", do=hide("q1c-m2") + show("q1c-x2") + fd.mark("q1c", 6, 6),
      say="אבל בענף הזה אין רִיטֶרְן. הפונקציה נגמרת, ולכן אֵיי מקבל נוֹן."),
    P("עכשיו קוראים עם חמש. התנאי שקר, ועוברים ל-else.", do=hide("q1c-m6", "q1c-x2") + fd.mark("q1c", None, 7, 3),
      say="עכשיו קוראים עם חמש. התנאי שקר, ועוברים ל-אֶלְס."),
    P("שם יש return: חמש כפול שתיים, עשר. הוא נכנס ל-b.", do=hide("q1c-m3") + fd.mark("q1c", 7, 4),
      say="שם יש רִיטֶרְן: חמש כפול שתיים, עשר. הוא נכנס ל-בִּי."),
    P("השורה האחרונה מדפיסה את a ואת b: None ועשר.", do=hide("q1c-m4", "q1c-m7") + fd.mark("q1c", None, 8) + show("q1o-1")),
    P("אז neg, ואחריו None ועשר.", do=show("q1-ok-a", "q1-x-b", "q1-x-c", "q1-x-d"), hold=0.3,
      say="אז נֶג, ואחריו נוֹן ועשר."),
    P("המלכודת: לחשוב שמה שהודפס בפנים הוא מה שחזר, ולקבל מינוס שמונה. מה שחוזר הוא רק מה שאחרי return.",
      do=show("q1-n-b", "q1-c"), hold=0.5,
      say="המלכודת: לחשוב שמה שהודפס בפנים הוא מה שחזר, ולקבל מינוס שמונה. מה שחוזר הוא רק מה שאחרי רִיטֶרְן."),
], stage='<div class="py-stack">' + w_py.code("q1c", Q1_SRC, hidden=True, size=28) + fd.console("q1o", Q1_OUT, size=28, hidden=True) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q1", Q1_OPTS, notes={"b": "המלכודת"})
         + st.card("q1-c", "rule", "🔑 הדפסה בפנים ≠ ערך שחוזר"))

q2 = Scene("q2", "שאלה 2: משתנה מקומי ושרשרת קריאות", [
    P("שאלה שנייה: משתנים מקומיים, ושרשרת קריאות. מה ידפיס הקוד?", do=show("q2c")),
    P("יש bonus גלובלי, ששווה עשר.", do=fd.mark("q2c", None, 0), say="יש בּוֹנוּס גלובלי, ששווה עשר."),
    P("הריצה מתחילה בשורה האחרונה: print קורא ל-apply עם ארבעים, ואחר כך מדפיס גם את bonus.",
      do=hide("q2c-m0") + fd.mark("q2c", None, 9),
      say="הריצה מתחילה בשורה האחרונה: פְּרִינְט קורא ל-אַפְּלַיי עם ארבעים, ואחר כך מדפיס גם את בּוֹנוּס."),
    P("apply מחשבת ארבעים ועוד extra של ארבעים. לכן היא עוצרת וקוראת ל-extra.",
      do=hide("q2c-m9") + fd.mark("q2c", None, 7),
      say="אַפְּלַיי מחשבת ארבעים ועוד אֶקְסְטְרָה של ארבעים. לכן היא עוצרת וקוראת ל-אֶקְסְטְרָה."),
    P("ב-extra יש השמה ל-bonus. לכן bonus שם הוא משתנה מקומי חדש, שרק מסתיר את הגלובלי.",
      do=fd.mark("q2c", 7, 3),
      say="ב-אֶקְסְטְרָה יש השמה ל-בּוֹנוּס. לכן בּוֹנוּס שם הוא משתנה מקומי חדש, שרק מסתיר את הגלובלי."),
    P("הוא שווה ארבעים בחילוק שלם בחמש: שמונה. ו-extra מחזירה אותו.", do=fd.mark("q2c", 3, 4),
      say="הוא שווה ארבעים בחילוק שלם בחמש: שמונה. ו-אֶקְסְטְרָה מחזירה אותו."),
    P("בחזרה ל-apply: ארבעים ועוד שמונה, ארבעים ושמונה.", do=fd.mark("q2c", 4, 7),
      say="בחזרה ל-אַפְּלַיי: ארבעים ועוד שמונה, ארבעים ושמונה."),
    P("הקריאה נגמרה, וה-bonus המקומי נעלם. ה-bonus הגלובלי עדיין עשר.",
      do=hide("q2c-m7") + fd.mark("q2c", None, 0, 9) + show("q2o-w", "q2o-0"),
      say="הקריאה נגמרה, וה-בּוֹנוּס המקומי נעלם. ה-בּוֹנוּס הגלובלי עדיין עשר."),
    P("אז מודפס ארבעים ושמונה, ועשר.", do=hide("q2c-m0", "q2c-m9") + show("q2-ok-b", "q2-x-a", "q2-x-c", "q2-x-d"), hold=0.3),
    P("המלכודת: להשתמש בעשר הגלובלי ולקבל חמישים, או לחשוב שההשמה שינתה את הגלובלי.",
      do=show("q2-n-a", "q2-c"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("q2c", Q2_SRC, hidden=True, size=26) + fd.console("q2o", Q2_OUT, size=28, hidden=True) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q2", Q2_OPTS, notes={"a": "המלכודת"})
         + st.card("q2-c", "rule", "🔑 השמה בפונקציה = מקומי חדש. הגלובלי <b>לא</b> משתנה"))

q3 = Scene("q3", "שאלה 3: באג בקוד של AI", [
    P("שאלה שלישית: כלי AI כתב פונקציה שהופכת מחרוזת, ואמר שבדק אותה על level. איזו בדיקה חושפת את הבאג?",
      do=show("q3c"), say="שאלה שלישית: כלי AI כתב פונקציה שהופכת מחרוזת, ואמר שבדק אותה על לֶבֶל. איזו בדיקה חושפת את הבאג?"),
    P("לפי החוזה, מוחזרת המחרוזת בסדר הפוך.", do=show("q3t")),
    P("הקוד מוסיף כל תו לסוף result, אז התווים נשארים באותו סדר.", do=fd.mark("q3c", None, 3),
      say="הקוד מוסיף כל תו לסוף רֶזוּלְט, אז התווים נשארים באותו סדר."),
    P("על level, ההיפוך זהה למקור, כי זה פלינדרום. הקוד והחוזה מסכימים.", do=show("q3t-r0"),
      say="על לֶבֶל, ההיפוך זהה למקור, כי זה פלינדרום. הקוד והחוזה מסכימים."),
    P("גם noon הוא פלינדרום. ותו בודד, x, הפוך לעצמו.", do=show("q3t-r1", "q3t-r2"),
      say="גם נוּן הוא פלינדרום. ותו בודד, אִקְס, הפוך לעצמו."),
    P("רק abc חושפת: הקוד מחזיר abc, והחוזה דורש cba.", do=show("q3t-r3", "q3t-a3"),
      say="רק אֵיי בִּי סִי חושפת: הקוד מחזיר אֵיי בִּי סִי, והחוזה דורש סִי בִּי אֵיי."),
    P("כדי להפוך, כל תו חדש צריך להיכנס לפני מה שכבר נאסף. התיקון: ch ועוד result, ולא result ועוד ch.",
      do=hide("q3c-m3") + show("q3c-x3"),
      say="כדי להפוך, כל תו חדש צריך להיכנס לפני מה שכבר נאסף. התיקון: סִי אֵייץ' ועוד רֶזוּלְט, ולא רֶזוּלְט ועוד סִי אֵייץ'."),
    P("אז הבדיקה שחושפת את הבאג היא זו עם abc.", do=show("q3-ok-d", "q3-x-a", "q3-x-b", "q3-x-c"), hold=0.3,
      say="אז הבדיקה שחושפת את הבאג היא זו עם אֵיי בִּי סִי."),
    P("המלכודת: בדיקה על פלינדרום עוברת גם על קוד שבור. דוגמה לבדיקה צריכה להיות לא סימטרית.",
      do=show("q3-n-a", "q3-c"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("q3c", Q3_SRC, hidden=True, size=28)
         + w_py.table("q3t", ["s", "code", "contract", ""], Q3_ROWS, size=26) + '</div>',
   panel=w_py.stem("איזו בדיקה חושפת את הבאג?") + st.options("q3", Q3_OPTS, notes={"a": "פלינדרום"})
         + st.card("q3-c", "rule", "🔑 קלט <b>לא סימטרי</b> חושף באג של סדר"))

recap = Scene("recap", "סיכום", [
    P("לסיכום האתגר: מה שהודפס בפנים אינו מה שהוחזר, ובלי return מקבלים None.", do=show("r-1"),
      say="לסיכום האתגר: מה שהודפס בפנים אינו מה שהוחזר, ובלי רִיטֶרְן מקבלים נוֹן."),
    P("השמה בפונקציה יוצרת משתנה מקומי, והגלובלי נשאר. ובשרשרת קריאות מחשבים מבפנים החוצה.", do=show("r-2")),
    P("בקוד של AI משווים לחוזה, ובוחרים קלט שמפריד ביניהם.", do=show("r-3")),
    P("כל הכבוד שהגעתם עד כאן. ממשיכים לנושא הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", f"🔑 {m('print')} ≠ {m('return')}; בלי {m('return')}: {m('None')}")
         + st.card("r-2", "rule", "🔑 השמה בפונקציה: <b>מקומי חדש</b>. שרשרת: מבפנים החוצה")
         + st.card("r-3", "ex", "קוד של AI: <b>קוד מול חוזה</b>, קלט שמפריד")
         + st.card("r-4", "trap", "⚠️ פלינדרום <b>מסתיר</b> באג של סדר")
         + '</div>', layout="full")

SCENES = [title, idea, q1, q2, q3, recap]
w_py.no_latin(SCENES)
VIDEO = Video("F08", "functions_debug", "אתגר הפונקציות והבאגים", SCENES, bank={})
