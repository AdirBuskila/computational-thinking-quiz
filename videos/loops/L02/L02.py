# -*- coding: utf-8 -*-
"""L02 · if, elif ו-else — video script (build: tools/video/vid.py L02).

Source: courses/loops/C02.js (goal: decide which branch of an if/elif/else chain runs, tell it from several separate ifs,
and check that the conditions cover all cases). Syllabus week 5: if/elif/else and analysis of all possible cases.
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (w_py.stem), bank={}.
Exam-style question (own): x = 8, a chain if x > 7 / elif x > 3 / else, then a separate if x > 3 -> "A" and "D".
Avoided on purpose: every question of the eight loops levels (C02: t = 25 hot/warm/mild, n = 12 even/three/four, the
nested x = 7 / y counter, the n < 10 small/medium/big hole at 10, x = -3 with `if x:`) and the lesson's own examples
(t = 25 hot/warm/cold, 10 / 100 thresholds).
Worked examples (own): ticket price by age (age = 14) with the condition-by-condition table; fizz/buzz on n = 15 as two
separate ifs vs one chain; a wrong order (score >= 60 before score >= 90) and a hole at q == 5 in a quantity chain,
both with a table of boundary values.
Every output and table cell below is produced by really running the code (w_py.run / check / expr).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_loops as wl
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
PRICE_SRC = """age = 14
if age < 6:
    price = 0
elif age < 18:
    price = 20
elif age < 65:
    price = 40
else:
    price = 25
print(price)"""
w_py.check(PRICE_SRC, "20")
PRICE_COND = [("age < 6", w_py.expr("14 < 6")), ("age < 18", w_py.expr("14 < 18"))]
assert PRICE_COND == [("age < 6", "False"), ("age < 18", "True")]
PRICE_ROWS = [list(c) for c in PRICE_COND] + [["age < 65", "לא נבדק"], ["else", "לא נבדק"]]

SEP_SRC = """n = 15
if n % 3 == 0:
    print("fizz")
if n % 5 == 0:
    print("buzz")"""
CHAIN_SRC = """n = 15
if n % 3 == 0:
    print("fizz")
elif n % 5 == 0:
    print("buzz")"""
SEP_OUT = w_py.check(SEP_SRC, "fizz\nbuzz").split("\n")
CHAIN_OUT = w_py.check(CHAIN_SRC, "fizz")
assert 15 % 3 == 0 and 15 % 5 == 0

ORDER_BAD = """def grade(score):
    if score >= 60:
        return "pass"
    elif score >= 90:
        return "top"
    else:
        return "fail"
"""
ORDER_GOOD = """def grade(score):
    if score >= 90:
        return "top"
    elif score >= 60:
        return "pass"
    else:
        return "fail"
"""
assert w_py.run(ORDER_BAD + "print(grade(95))") == "pass"
assert w_py.run(ORDER_GOOD + "print(grade(95))") == "top"
GRADE_ROWS = [[str(v), w_py.run(ORDER_BAD + f"print(grade({v}))"), w_py.run(ORDER_GOOD + f"print(grade({v}))")]
              for v in (95, 90, 75, 59)]
assert GRADE_ROWS == [["95", "pass", "top"], ["90", "pass", "top"], ["75", "pass", "pass"], ["59", "fail", "fail"]]

HOLE_SRC = """def price(q):
    if q < 5:
        return "full"
    elif q > 5 and q <= 20:
        return "half"
    elif q > 20:
        return "free"
    return "none"
"""
HOLE_FIX = HOLE_SRC.replace("elif q > 5 and q <= 20:", "elif q <= 20:")
HOLE_ROWS = [[str(q), w_py.run(HOLE_SRC + f"print(price({q}))")] for q in (4, 5, 6, 20, 21)]
assert HOLE_ROWS == [["4", "full"], ["5", "none"], ["6", "half"], ["20", "half"], ["21", "free"]]
assert [w_py.run(HOLE_FIX + f"print(price({q}))") for q in (4, 5, 6, 20, 21)] == ["full", "half", "half", "half", "free"]
HOLE_SHOW = """def price(q):
    if q < 5:
        return "full"
    elif q > 5 and q <= 20:
        return "half"
    elif q > 20:
        return "free"
"""

# exam-style question (own, original)
EXAM_SRC = """x = 8
if x > 7:
    print("A")
elif x > 3:
    print("B")
else:
    print("C")
if x > 3:
    print("D")"""
EXAM_OUT = w_py.check(EXAM_SRC, "A\nD").split("\n")
OPTS = [("abd", m("A B D")), ("ok", m("A D")), ("a", m("A")), ("d", m("D"))]
assert w_py.run(EXAM_SRC.replace("x = 8", "x = 8")) == "A\nD"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לקבוע איזה ענף ירוץ בשרשרת if, elif ו-else."),
    P("נבדיל בין שרשרת לבין כמה if נפרדים, ונבדוק שהתנאים מכסים את כל המקרים."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">L02 · תנאים ולולאות</div><h1>if, elif ו-else</h1>'
         '<p>לקבוע איזה ענף ירוץ בשרשרת, להבדיל בינה לבין כמה if נפרדים, ולבדוק שהתנאים מכסים את כל המקרים.</p>',
   layout="title")

idea = Scene("idea", "הרעיון", [
    P("תוכנית צריכה לפעמים לבחור: אם משהו נכון עושים דבר אחד, ואחרת עושים דבר אחר."),
    P("שרשרת if, elif ו-else נבדקת מלמעלה למטה, תנאי אחרי תנאי.", do=show("i-c1")),
    P("הענף הראשון שהתנאי שלו אמת רץ, וכל מה שנשאר בשרשרת מדולג.", do=show("i-c2")),
    P("ו-else רץ רק אם אף תנאי לפניו לא התקיים.", do=show("i-c3")),
    P("שני if נפרדים הם שתי שאלות נפרדות, ושניהם יכולים לרוץ.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "plain", "בודקים <b>מלמעלה למטה</b>")
         + st.card("i-c2", "rule", "🔑 בשרשרת רץ <b>הענף הראשון</b> שמתקיים, ואז היא נגמרת")
         + st.card("i-c3", "rule", f"🔑 {m('else')}: רץ רק כשאף תנאי לא התקיים")
         + st.card("i-c4", "trap", f"⚠️ כמה {m('if')} נפרדים: כל אחד נבדק לבד")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: שרשרת", [
    P("נחשב מחיר כרטיס לפי גיל. הגיל הוא ארבע עשרה.", do=show("e1-code")),
    P("התנאי הראשון: הגיל קטן משש. זה שקר, ולכן מדלגים.", do=show("e1-m1", "e1t-r0")),
    P("התנאי השני: הגיל קטן משמונה עשרה. זה אמת.", do=hide("e1-m1") + show("e1-m3", "e1t-r1")),
    P("מריצים את הענף הזה: המחיר הוא עשרים.", do=hide("e1-m3") + show("e1-m4", "e1-o1")),
    P("ועכשיו כל השאר מדלגים. גם התנאי של שישים וחמש וגם else אפילו לא נבדקים.",
      do=show("e1t-r2", "e1t-r3", "e1-c1")),
    P("הגיל ארבע עשרה קטן גם משישים וחמש, אבל זה לא משנה: הענף הראשון שהתקיים הוא שקובע.",
      do=hide("e1-m4") + show("e1-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e1-code" class="h">{w_py.code("e1", PRICE_SRC, size=28)}</div>'
         + w_py.out("e1-o1", "20", size=28) + '</div>',
   panel=w_py.table("e1t", ["condition", "result"], PRICE_ROWS, size=28)
         + st.card("e1-c1", "rule", "🔑 אחרי שענף רץ, השרשרת נגמרת")
         + st.card("e1-c2", "trap", "⚠️ גם תנאים שנכונים אחריו <b>לא נבדקים</b>"))

ex2 = Scene("ex2", "דוגמה: if נפרדים", [
    P("נבדוק את ההבדל עם מספר חמש עשרה. הוא מתחלק גם בשלוש וגם בחמש.", do=show("e2-code1")),
    P("הראשון הוא שני if נפרדים. כל אחד נבדק בלי קשר לשני.", do=show("e2a-m1", "e2a-m3")),
    P("שלוש מחלק את חמש עשרה, ולכן מודפס fizz. וגם חמש מחלק, ולכן מודפס buzz.",
      do=show("e2-o1", "e2-o2"), say="שלוש מחלק את חמש עשרה, ולכן מודפס פִיז. וגם חמש מחלק, ולכן מודפס בָּאז."),
    P("עכשיו נחליף את ה-if השני ב-elif, ונקבל שרשרת אחת.", do=hide("e2-code1", "e2-o1", "e2-o2") + show("e2-code2")),
    P("התנאי הראשון אמת, מודפס fizz, והשרשרת נגמרת. ה-elif בכלל לא נבדק.",
      do=show("e2b-m1", "e2-o3", "e2-c1"), say="התנאי הראשון אמת, מודפס פִיז, והשרשרת נגמרת. האֶלְאִיף בכלל לא נבדק."),
    P("אותם תנאים ואותו מספר, ופלט שונה: הכול תלוי אם כתבנו elif או if.", do=show("e2-c2"), hold=0.5),
], stage='<div class="py-stack"><div class="swap" style="--swap-h:280px;width:560px">' + f'<div id="e2-code1" class="h">{w_py.code("e2a", SEP_SRC, size=32)}</div>'
         + f'<div id="e2-code2" class="h">{w_py.code("e2b", CHAIN_SRC, size=32)}</div></div>'
         + '<div style="display:flex;gap:18px">' + w_py.out("e2-o1", SEP_OUT[0], size=32)
         + w_py.out("e2-o2", SEP_OUT[1], size=32) + w_py.out("e2-o3", CHAIN_OUT, size=32) + '</div></div>',
   panel=st.card("e2-c1", "rule", f"🔑 {m('elif')} נבדק רק אם כל מה שלפניו נכשל")
         + st.card("e2-c2", "trap", f"⚠️ שני {m('if')} נפרדים יכולים לרוץ שניהם"))

ex3 = Scene("ex3", "דוגמה: סדר התנאים", [
    P("שתי טעויות נפוצות. הראשונה: סדר לא נכון של התנאים. נחשב ציון.", do=show("e3-code1")),
    P("אם הציון גדול משישים מחזירים pass, ואם גדול מתשעים מחזירים top.", do=show("e3a-m1", "e3a-m3"),
      say="אם הציון גדול משישים מחזירים פַּאס, ואם גדול מתשעים מחזירים טוֹפּ."),
    P("אבל תשעים וחמש גדול גם משישים, ולכן הענף של תשעים לעולם לא ירוץ.", do=show("e3a-x3", "e3-tg", "e3-c1")),
    P("בטבלה: אצל תשעים וחמש ואצל תשעים מוחזר pass, כי התנאי הרחב נבדק ראשון.", do=show("e3-c2"),
      say="בטבלה: אצל תשעים וחמש ואצל תשעים מוחזר פַּאס, כי התנאי הרחב נבדק ראשון."),
    P("הפתרון: הכי מצומצם קודם. קודם תשעים, ואחר כך שישים.", do=hide("e3-code1") + show("e3-code2", "e3b-m1", "e3b-m3")),
    P("עכשיו תשעים וחמש מקבל top, ושאר הציונים לא השתנו.", do=show("e3-c3"), hold=0.5,
      say="עכשיו תשעים וחמש מקבל טוֹפּ, ושאר הציונים לא השתנו."),
], stage='<div class="py-stack"><div class="swap" style="--swap-h:330px;width:700px">'
         + f'<div id="e3-code1" class="h">{w_py.code("e3a", ORDER_BAD, size=28)}</div>'
         + f'<div id="e3-code2" class="h">{w_py.code("e3b", ORDER_GOOD, size=28)}</div></div></div>',
   panel='<div id="e3-tg" class="h">' + w_py.table("e3g", ["score", "bad order", "fixed"], GRADE_ROWS, size=26, hidden=False) + '</div>'
         + st.card("e3-c1", "trap", "⚠️ תנאי רחב לפני תנאי צר חוסם אותו")
         + st.card("e3-c2", "ex", "95 ו-90 נתקעים בענף הראשון")
         + st.card("e3-c3", "rule", "🔑 הכי מצומצם קודם, הכי רחב אחרון"))

ex4 = Scene("ex4", "דוגמה: חורים", [
    P("הטעות השנייה: חור. כאן כתבנו קטן מחמש, וגדול מחמש וקטן או שווה לעשרים.", do=show("e4-code", "e4-m1", "e4-m3")),
    P("ושום תנאי לא מטפל בכמות שהיא בדיוק חמש.", do=show("e4-x3")),
    P("נריץ אותה על ערכי הגבול. ארבע מקבל full, ושש מקבל half.", do=show("e4t-r0", "e4t-r2"),
      say="נריץ אותה על ערכי הגבול. ארבע מקבל פוּל, ושש מקבל האף.", ),
    P("ובכמות חמש התנאי הראשון שקר, השני שקר, והשלישי שקר. לא רץ אף ענף.", do=show("e4t-r1", "e4-c1")),
    P("הפונקציה לא נעצרת בשגיאה. היא פשוט מחזירה None, ולכן הטעות קשה לגילוי.", do=show("e4-c2"),
      say="הפונקציה לא נעצרת בשגיאה. היא פשוט מחזירה נוֹן, ולכן הטעות קשה לגילוי."),
    P("עשרים ועשרים ואחד נופלים כל אחד לענף אחד בדיוק, ולכן גם שם אין בעיה.", do=show("e4t-r3", "e4t-r4")),
    P("לכן בודקים תמיד שלושה ערכים סביב כל גבול: מתחתיו, עליו, ומעליו.", do=show("e4-c3"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e4-code" class="h">{w_py.code("e4", HOLE_SHOW, size=28)}</div></div>',
   panel=w_py.table("e4t", ["q", "price(q)"], [[r[0], "None" if r[1] == "none" else r[1]] for r in HOLE_ROWS], size=28)
         + st.card("e4-c1", "trap", "⚠️ <b>חור</b>: 5 לא נופל בשום ענף")
         + st.card("e4-c2", "ex", "אין שגיאה, רק תוצאה <b>חסרה</b>")
         + st.card("e4-c3", "rule", "🔑 בודקים: מתחת לגבול, בגבול, מעליו"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("יש כאן שרשרת אחת, ואחריה if נפרד. נתחיל בשרשרת: איקס שווה שמונה.", do=show("xc-m1")),
    P("התנאי הראשון: שמונה גדול משבע. זה אמת, ולכן מודפס A.", do=show("x-o1"),
      say="התנאי הראשון: שמונה גדול משבע. זה אמת, ולכן מודפסת האות אֵיי."),
    P("עכשיו השרשרת נגמרת. התנאי של שלוש לא נבדק, למרות שגם הוא היה אמת.",
      do=hide("xc-m1") + show("xc-x3")),
    P("השורה אחרי השרשרת היא if חדש, וחדש נבדק מההתחלה: שמונה גדול משלוש, ומודפס D.",
      do=hide("xc-x3") + show("xc-m7", "x-o2"), say="השורה אחרי השרשרת היא איף חדש, חדש נבדק מההתחלה: שמונה גדול משלוש, ומודפסת האות דִי."),
    P("אז התשובה: A ואחר כך D.", do=show("q-ok-ok", "q-x-abd", "q-x-a", "q-x-d"), hold=0.3,
      say="אז התשובה: אֵיי ואחר כך דִי."),
    P("והמלכודת: להדפיס גם B. אבל אחרי שענף ראשון רץ, שאר השרשרת מדולגת.",
      do=show("q-n-abd", "x-c2"), hold=0.5, say="והמלכודת: להדפיס גם בִּי. אבל אחרי שענף ראשון רץ, שאר השרשרת מדולגת."),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=30)}</div>'
         + '<div style="display:flex;gap:18px">' + w_py.out("x-o1", EXAM_OUT[0], size=30)
         + w_py.out("x-o2", EXAM_OUT[1], size=30) + '</div></div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"abd": "המלכודת"})
         + st.card("x-c2", "rule", "🔑 שרשרת: ענף אחד. if חדש: נבדק מחדש"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: שרשרת if, elif ו-else נבדקת מלמעלה למטה.", do=show("r-1")),
    P("רץ רק הענף הראשון שהתנאי שלו אמת, ואחריו כל השרשרת מדולגת.", do=show("r-2")),
    P("שני if נפרדים הם שתי שאלות נפרדות, ושניהם יכולים לרוץ.", do=show("r-3")),
    P("ובודקים סדר ומקרי גבול, כדי שלכל ערך יהיה בדיוק ענף אחד. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 בדיקה <b>מלמעלה למטה</b>")
         + st.card("r-2", "rule", "🔑 רץ <b>ענף ראשון</b> אחד בשרשרת")
         + st.card("r-3", "ex", f"כמה {m('if')} נפרדים: כל אחד נבדק")
         + st.card("r-4", "trap", "⚠️ סדר התנאים וערכי גבול: אין חורים")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
wl.plain_subs(SCENES)
w_py.no_latin(SCENES)
VIDEO = Video("L02", "loops", "if, elif ו-else", SCENES, bank={})
