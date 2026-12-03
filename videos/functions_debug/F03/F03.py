# -*- coding: utf-8 -*-
"""F03 · פרמטרים, משתנים מקומיים וגלובליים — video script (build: tools/video/vid.py F03).

Source: courses/functions_debug/C03.js (goal: decide which values a function sees, what changes after a call, and when
UnboundLocalError is raised).
This app has NO real exam bank: the exam scene is an "שאלה בסגנון מבחן" (w_py.stem labels it).
Exam-style anchor: SAMP-08-Q2 (count = 10; def reset(): count = 0; return count; correct option a: 0 then 10), a fresh,
non-quiz bank item.
Avoided on purpose: every question of the eight functions_debug levels (C03: change(x), diff(a, b), show() with n,
price/rate, greet(name, times=2)) and the lesson's example; the boss ids (SAMP-08-Q3 add_one is the boss twin of
"total = total + 1", so the UnboundLocalError example uses a different shape: a read in an if before the assignment).
Worked examples (own): make_pair (a local never visible outside -> NameError), upgrade (UnboundLocalError and its fix),
with_fee (a call whose returned value is not saved changes nothing outside).
Every output and traceback is produced by really running the code.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_functions_debug as fd
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
PAIR_SRC = """def make_pair(a):
    pair = a * 2
    return pair

print(make_pair(4))
print(pair)"""
PAIR_OK = PAIR_SRC.rsplit("\n", 1)[0]
assert fd.run_ok(PAIR_OK, "8") == ["8"]
PAIR_PRINTED, PAIR_TB, PAIR_ERR = fd.run_err(PAIR_SRC, "NameError")
assert PAIR_PRINTED == ["8"] and PAIR_ERR.line == 6 and "'pair'" in PAIR_ERR.msg

UP_SRC = """level = 1

def upgrade():
    if level > 3:
        print("max")
    level = level + 1
    return level

print(upgrade())"""
_, UP_TB, UP_ERR = fd.run_err(UP_SRC, "UnboundLocalError")
assert UP_ERR.line == 4 and "level" in UP_ERR.msg                      # fails at the if, before the assignment is reached
# without the assignment the same function just reads the global (so the assignment is what makes the name local)
assert fd.run_ok(UP_SRC.replace("    level = level + 1\n    return level", "    return level + 1"), "2") == ["2"]
UP_FIX = """level = 1

def upgrade(lv):
    if lv > 3:
        print("max")
    return lv + 1

level = upgrade(level)
print(level)"""
UP_FIX_OUT = fd.run_ok(UP_FIX, "2")

FEE_SRC = """total = 100

def with_fee(total):
    total = total + 5
    return total

with_fee(total)
print(total)
total = with_fee(total)
print(total)"""
FEE_OUT = fd.run_ok(FEE_SRC, "100\n105")

# exam-style anchor SAMP-08-Q2
EXAM_SRC = """count = 10

def reset():
    count = 0
    return count

print(reset())
print(count)"""
EXAM_OUT = fd.run_ok(EXAM_SRC, "0\n10")
assert fd.run_ok(EXAM_SRC.replace("print(count)", "print(count)\nprint(count + 0)"), "0\n10\n10")
VAR = {"a": ["0", "10"], "b": ["0", "0"], "c": ["10", "10"]}
assert VAR["a"] == EXAM_OUT and VAR["b"] != EXAM_OUT and VAR["c"] != EXAM_OUT
OPTS = [("a", f"{m('0')} ואז {m('10')}"), ("b", f"{m('0')} ואז {m('0')}"), ("c", f"{m('10')} ואז {m('10')}"),
        ("d", "שגיאה: " + m("UnboundLocalError"))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נברר אילו משתנים פונקציה רואה, ואילו נעלמים כשהיא נגמרת."),
    P("נראה מתי נזרקת UnboundLocalError, ומה משתנה אחרי קריאה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F03 · פונקציות וניפוי שגיאות</div><h1>פרמטרים, משתנים מקומיים וגלובליים</h1>'
         '<p>לקבוע אילו ערכים רואה פונקציה, מה משתנה אחרי קריאה, ומתי נזרקת UnboundLocalError.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לכל קריאה לפונקציה יש משתנים משלה. השאלה היא מה נחשב משתנה שלה, ומה שייך לחוץ."),
    P("פרמטר הוא משתנה מקומי: הוא מקבל את ערך הארגומנט בתחילת הקריאה.", do=show("i-c1")),
    P("גם כל שם שמקבל השמה בתוך הפונקציה הוא מקומי. הוא נוצר בקריאה, ונעלם כשהיא נגמרת.", do=show("i-c2")),
    P("פונקציה יכולה לקרוא משתנה גלובלי, כל עוד אין בה השמה לאותו שם.", do=show("i-c3")),
    P("ואם יש בה השמה, השם מקומי בכל הפונקציה, גם בשורות שלפני ההשמה.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>פרמטר</b> = משתנה מקומי עם ערך הארגומנט")
         + st.card("i-c2", "rule", "🔑 <b>השמה</b> בפונקציה יוצרת משתנה מקומי, שנעלם בסוף הקריאה")
         + st.card("i-c3", "ex", "בלי השמה: הפונקציה <b>קוראת</b> את המשתנה הגלובלי")
         + st.card("i-c4", "trap", f"⚠️ השמה אחת הופכת את השם למקומי בכולה, ואז קריאה מוקדמת זורקת {m('UnboundLocalError')}")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: מה נשאר בפנים", [
    P("נתחיל בפונקציה עם פרמטר, ועם משתנה נוסף שנוצר בתוכה.", do=show("e1")),
    P("קוראים לה עם ארבע. הפרמטר a הוא משתנה מקומי, והוא שווה ארבע.", do=fd.mark("e1", None, 4, 0),
      say="קוראים לה עם ארבע. הפרמטר אֵיי הוא משתנה מקומי, והוא שווה ארבע."),
    P("בגוף נוצר משתנה נוסף, pair. גם הוא מקומי, והוא שווה שמונה.", do=hide("e1-m0") + show("e1-m1"),
      say="בגוף נוצר משתנה נוסף, פֵּיר. גם הוא מקומי, והוא שווה שמונה."),
    P("ה-return מחזיר את שמונה. הקריאה נגמרת, ושני המשתנים המקומיים נעלמים.", do=hide("e1-m1") + show("e1-m2", "e1-o-0"),
      say="ה-רִיטֶרְן מחזיר את שמונה. הקריאה נגמרת, ושני המשתנים המקומיים נעלמים."),
    P("בשורה האחרונה מנסים להדפיס את pair מבחוץ.", do=hide("e1-m2", "e1-m4") + show("e1-m5"),
      say="בשורה האחרונה מנסים להדפיס את פֵּיר מבחוץ."),
    P("אבל בקוד הראשי אין משתנה כזה. התוצאה: NameError, השם לא מוגדר.", do=fd.reveal("e1-e", PAIR_TB),
      say="אבל בקוד הראשי אין משתנה כזה. התוצאה: נֵיים אֶרוֹר, השם לא מוגדר."),
    P("מה שנוצר בתוך פונקציה נשאר בתוך פונקציה. אם רוצים אותו בחוץ, מחזירים אותו.", do=show("e1-c1"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e1", PAIR_SRC, hidden=True, size=30)
         + fd.console("e1-o", PAIR_PRINTED, size=30) + fd.err_box("e1-e", PAIR_TB, size=26, hidden=True) + '</div>',
   panel=st.card("e1-c1", "rule", "🔑 מקומי נעלם בסוף הקריאה. מה שצריך בחוץ, <b>מחזירים</b>"))

ex2 = Scene("ex2", "דוגמה: UnboundLocalError", [
    P("יש כאן משתנה גלובלי level, ופונקציה שנראית כאילו היא קוראת אותו.", do=show("e2"),
      say="יש כאן משתנה גלובלי לֶבֶל, ופונקציה שנראית כאילו היא קוראת אותו."),
    P("אבל בגוף יש השמה: level מקבל level ועוד אחת. פייתון מחליטה כבר לפני שהקוד רץ: level הוא מקומי.",
      do=fd.mark("e2", None, 5),
      say="אבל בגוף יש השמה: לֶבֶל מקבל לֶבֶל ועוד אחת. פַּייתוֹן מחליטה כבר לפני שהקוד רץ: לֶבֶל הוא מקומי."),
    P("עכשיו נריץ. הקריאה מגיעה לשורת ה-if, וקוראת את level.", do=hide("e2-m5") + show("e2-m3"),
      say="עכשיו נריץ. הקריאה מגיעה לשורת ה-איף, וקוראת את לֶבֶל."),
    P("אבל ה-level המקומי עוד לא קיבל ערך. ה-level הגלובלי מוסתר, ואף אחד לא נותן לו לעזור.", do=show("e2-x3"),
      say="אבל ה-לֶבֶל המקומי עוד לא קיבל ערך. ה-לֶבֶל הגלובלי מוסתר, ואף אחד לא נותן לו לעזור."),
    P("זו UnboundLocalError: משתנה מקומי שנקרא לפני שיש לו ערך.", do=fd.reveal("e2-e", UP_TB),
      say="זו אַנְבָּאוּנְד לוֹקָל אֶרוֹר: משתנה מקומי שנקרא לפני שיש לו ערך."),
    P("התיקון: להעביר את הערך כפרמטר, ולהחזיר את התוצאה החדשה.", do=show("e2-f"),
      say="התיקון: להעביר את הערך כפרמטר, ולהחזיר את התוצאה החדשה."),
    P("עכשיו lv מקבל את הערך אחת, ומוחזר שתיים. ושמים אותו חזרה ב-level.", do=show("e2-f-o-w", "e2-f-o-0"),
      say="עכשיו אֵל וִי מקבל את הערך אחת, ומוחזר שתיים. ושמים אותו חזרה ב-לֶבֶל.", hold=0.4),
    P("פונקציה שצריכה ערך מבחוץ מקבלת אותו כפרמטר, ומחזירה את מה שחישבה.", do=show("e2-c2"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e2", UP_SRC, hidden=True, size=28)
         + fd.err_box("e2-e", UP_TB, size=24, hidden=True) + '</div>',
   panel=w_py.code("e2-f", UP_FIX, hidden=True, size=24) + fd.console("e2-f-o", UP_FIX_OUT, size=28, hidden=True)
         + st.card("e2-c2", "rule", "🔑 ערך מבחוץ: <b>פרמטר</b>. תוצאה החוצה: <b>return</b>"))

ex3 = Scene("ex3", "דוגמה: מה משתנה בחוץ", [
    P("עוד שאלה חשובה: קראנו לפונקציה, ומה קרה למשתנה שהעברנו לה?", do=show("e3")),
    P("הפונקציה מקבלת סכום, ומוסיפה עמלה של חמש.", do=fd.mark("e3", None, 3, 4),
      say="הפונקציה מקבלת סכום, ומוסיפה עמלה של חמש."),
    P("בפנים total הוא משתנה מקומי, ויש לו את הערך שהעברנו. הוא נהיה מאה וחמש, ומוחזר.", do=show("e3-c1"),
      say="בפנים טוֹטָל הוא משתנה מקומי, ויש לו את הערך שהעברנו. הוא נהיה מאה וחמש, ומוחזר."),
    P("בקריאה הראשונה לא שמרנו את מה שחזר, ולכן הערך הזה נזרק.", do=hide("e3-m3", "e3-m4") + show("e3-m6")),
    P("ה-total שבחוץ נשאר מאה.", do=fd.mark("e3", 6, 7) + hide("e3-c1") + show("e3-o-0", "e3-c2"),
      say="ה-טוֹטָל שבחוץ נשאר מאה."),
    P("כדי שהערך החדש יישמר, כותבים total שווה הקריאה, עם total.", do=fd.mark("e3", 7, 8) + hide("e3-c2"),
      say="כדי שהערך החדש יישמר, כותבים טוֹטָל שווה הקריאה, עם טוֹטָל."),
    P("עכשיו ה-total שבחוץ הוא מאה וחמש.", do=fd.mark("e3", 8, 9) + show("e3-o-1", "e3-c3"), hold=0.4,
      say="עכשיו ה-טוֹטָל שבחוץ הוא מאה וחמש."),
    P("פונקציה לא משנה את המשתנה של מי שקרא לה. רק מה שהיא מחזירה, ושומרים, משתנה.", do=show("e3-c4"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e3", FEE_SRC, hidden=True, size=28) + fd.console("e3-o", FEE_OUT, size=28) + '</div>',
   panel=st.card("e3-c1", "ex", f"הערך הגלובלי: {m('total = 100')}. הערך המקומי: {m('105')}")
         + st.card("e3-c2", "trap", "⚠️ הערך שהוחזר לא נשמר באף משתנה, ולכן נזרק")
         + st.card("e3-c3", "ex", f"{m('total = with_fee(total)')} שומר את 105")
         + st.card("e3-c4", "rule", "🔑 רק <b>return</b> ושמירה משנים את מה שבחוץ"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x")),
    P("בשורה הראשונה נוצר משתנה גלובלי: count שווה עשר.", do=fd.mark("x", None, 0)),
    P("בפונקציה יש השמה: count שווה אפס. זה לא משנה את הגלובלי. זה יוצר משתנה מקומי חדש, באותו שם.",
      do=fd.mark("x", 0, 3), say="בפונקציה יש השמה: קָאוּנְט שווה אפס. זה לא משנה את הגלובלי. זה יוצר משתנה מקומי חדש, באותו שם."),
    P("אין כאן UnboundLocalError: קודם משימים, ורק אחר כך קוראים.", do=fd.mark("x", 3, 4),
      say="אין כאן אַנְבָּאוּנְד לוֹקָל אֶרוֹר: קודם משימים, ורק אחר כך קוראים."),
    P("ה-return מחזיר את המקומי, אפס. השורה הראשונה מדפיסה אפס.", do=fd.mark("x", 4, 6) + show("x-o-0"),
      say="ה-רִיטֶרְן מחזיר את המקומי, אפס. השורה הראשונה מדפיסה אפס."),
    P("עכשיו הקריאה נגמרה, והמקומי נעלם. השורה האחרונה רואה את הגלובלי, והוא עדיין עשר.",
      do=fd.mark("x", 6, 7) + show("x-o-1")),
    P("אז התשובה: אפס, ואחר כך עשר.", do=hide("x-m6", "x-m7") + show("q-ok-a", "q-x-b", "q-x-c", "q-x-d"), hold=0.3),
    P("המלכודת: לחשוב שההשמה בפונקציה שינתה את הגלובלי, ולבחור אפס פעמיים.", do=show("q-n-b", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("x", EXAM_SRC, hidden=True, size=30) + fd.console("x-o", EXAM_OUT, size=30) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"b": "המלכודת"})
         + st.card("x-c2", "rule", "🔑 השמה בפונקציה = משתנה מקומי חדש, והגלובלי נשאר"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: פרמטר הוא משתנה מקומי עם ערך הארגומנט.", do=show("r-1")),
    P("גם כל שם שמקבל השמה בפונקציה הוא מקומי, ונעלם כשהקריאה נגמרת.", do=show("r-2")),
    P("קריאה למשתנה מקומי לפני ההשמה זורקת UnboundLocalError, גם כשיש גלובלי באותו שם.", do=show("r-3"),
      say="קריאה למשתנה מקומי לפני ההשמה זורקת אַנְבָּאוּנְד לוֹקָל אֶרוֹר, גם כשיש גלובלי באותו שם."),
    P("והקריאה לא משנה את המשתנה שבחוץ, אלא אם שומרים את מה שחזר. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 <b>פרמטר</b> = משתנה מקומי")
         + st.card("r-2", "rule", "🔑 <b>השמה</b> בפונקציה = מקומי, ונעלם בסוף")
         + st.card("r-3", "trap", f"⚠️ קריאה לפני ההשמה: {m('UnboundLocalError')}")
         + st.card("r-4", "ex", "הבחוץ משתנה רק כששומרים את מה שחזר")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("F03", "functions_debug", "פרמטרים, משתנים מקומיים וגלובליים", SCENES, bank={"SAMP-08-Q2": "a"})
