# -*- coding: utf-8 -*-
"""F01 · def, return וקריאה — video script (build: tools/video/vid.py F01).

Source: courses/functions_debug/C01.js (goal: define a function, call it, compute what it returns and when it ends).
This app has NO real exam bank: the exam scene is an "שאלה בסגנון מבחן" (w_py.stem labels it) and nothing here is called
a real exam question.
Exam-style anchor: SAMP-08-Q4 (power(base, exp=2): print(power(3)), print(power(2, 5)); correct option d), a fresh,
non-quiz bank item. Its default-value parameter is introduced in the small ex3 scene (own example rect(w, h=1)).
Avoided on purpose: every question of the eight functions_debug levels (C01: triple, f big/small, g(a, b), hello,
sq called before its def; and the lesson's own area(w, h)), plus the boss ids (SAMP-08-Q1/Q3/Q5/Q14/Q17, SAMP-07-Q7).
Worked examples (own): perimeter(w, h) with def/call/return, sign(n) with several return lines, rect(w, h=1).
Every output below is produced by really running the code (w_py.check / w_functions_debug.run_ok).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_functions_debug as fd
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
PER_SRC = """def perimeter(w, h):
    return 2 * (w + h)

print("start")
print(perimeter(3, 4))
print(perimeter(1, 1) + perimeter(2, 2))"""
PER_OUT = fd.run_ok(PER_SRC, "start\n14\n12")
assert w_py.expr("2 * (3 + 4)") == "14" and w_py.expr("2 * (1 + 1)") == "4" and w_py.expr("2 * (2 + 2)") == "8"

SIGN_SRC = """def sign(n):
    if n > 0:
        return 1
    if n < 0:
        return -1
    return 0

print(sign(-8), sign(0), sign(5))"""
SIGN_OUT = fd.run_ok(SIGN_SRC, "-1 0 1")
assert [w_py.run(SIGN_SRC.split("\n\n")[0] + f"\nprint(sign({v}))") for v in (-8, 0, 5)] == ["-1", "0", "1"]

RECT_SRC = """def rect(w, h=1):
    return w * h

print(rect(5))
print(rect(5, 2))"""
RECT_OUT = fd.run_ok(RECT_SRC, "5\n10")

# exam-style anchor SAMP-08-Q4
EXAM_SRC = """def power(base, exp=2):
    return base ** exp

print(power(3))
print(power(2, 5))"""
EXAM_OUT = fd.run_ok(EXAM_SRC, "9\n32")
VARIANTS = {"a": ("9", "25"), "b": ("שגיאה", ""), "c": ("6", "10"), "d": ("9", "32")}
assert VARIANTS["d"] == tuple(EXAM_OUT) and VARIANTS["a"] == (str(3 ** 2), str(5 ** 2))   # a: base and exponent swapped
assert VARIANTS["c"] == (str(3 * 2), str(2 * 5))                                          # c: ** read as *
OPTS = [("a", f"{m('9')} ואז {m('25')}"), ("b", "שגיאה: " + m("TypeError")), ("c", f"{m('6')} ואז {m('10')}"),
        ("d", f"{m('9')} ואז {m('32')}")]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מה זו פונקציה, ואיך מגדירים אותה."),
    P("נראה מה קורה בכל קריאה, מה הפונקציה מחזירה, ומתי היא מסתיימת."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F01 · פונקציות וניפוי שגיאות</div><h1>def, return וקריאה</h1>'
         '<p>להגדיר פונקציה, לקרוא לה, ולחשב מה היא מחזירה ומתי היא מסתיימת.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("פונקציה היא קטע קוד עם שם. כותבים אותו פעם אחת, וקוראים לו כמה פעמים שרוצים."),
    P("השורה def רק מגדירה את הפונקציה. הגוף שלה לא רץ בשלב הזה.", do=show("i-c1"),
      say="השורה דֶּף רק מגדירה את הפונקציה. הגוף שלה לא רץ בשלב הזה."),
    P("הגוף רץ רק כשקוראים לה, ואז הארגומנטים נכנסים לפרמטרים לפי הסדר.", do=show("i-c2")),
    P("ה-return מחזיר ערך למקום שקרא, ומסיים את הפונקציה מיד.", do=show("i-c3"),
      say="ה-רִיטֶרְן מחזיר ערך למקום שקרא, ומסיים את הפונקציה מיד."),
    P("והקריאה עצמה היא ביטוי. היא שווה לערך שהוחזר, ואפשר לחבר אותה, להדפיס אותה, או לשמור אותה.",
      do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 <b>הגדרה</b>: {m('def')} נותנת שם לקוד, ולא מריצה אותו")
         + st.card("i-c2", "rule", "🔑 <b>קריאה</b>: הגוף רץ, והארגומנטים נכנסים לפרמטרים לפי הסדר")
         + st.card("i-c3", "rule", f"🔑 {m('return')}: מחזיר ערך, ו<b>מסיים</b> את הפונקציה")
         + st.card("i-c4", "ex", "הקריאה <b>שווה לערך שהוחזר</b>")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: הגדרה וקריאה", [
    P("נתחיל בפונקציה שמחשבת היקף של מלבן.", do=show("e1", "e1-c0")),
    P("השורות הראשונות הן הגדרה בלבד. פייתון רק זוכרת את השם, ושום דבר לא מודפס.",
      do=fd.mark("e1", None, 0, 1)),
    P("הריצה האמיתית מתחילה כאן: מדפיסים start.", do=fd.mark("e1", 1, 3) + show("e1-o-0") + hide("e1-m0")
     , say="הריצה האמיתית מתחילה כאן: מדפיסים סְטַארְט."),
    P("עכשיו קריאה לפונקציה עם שלוש וארבע. שלוש נכנס ל-w, וארבע נכנס ל-h.",
      do=fd.mark("e1", 3, 4) + hide("e1-c0") + show("e1-c1"),
      say="עכשיו קריאה לפונקציה עם שלוש וארבע. שלוש נכנס ל-דַּבְּלְיוּ, וארבע נכנס ל-אֵייץ'."),
    P("הגוף רץ עד ה-return: שתיים כפול שבע, ארבעה עשר.", do=fd.mark("e1", 4, 1)),
    P("הערך חוזר למקום הקריאה, והפונקציה נגמרת. עכשיו print מדפיס ארבעה עשר.",
      do=hide("e1-m1") + show("e1-m4", "e1-o-1") + hide("e1-c1") + show("e1-c2"),
      say="הערך חוזר למקום הקריאה, והפונקציה נגמרת. עכשיו פְּרִינְט מדפיס ארבעה עשר."),
    P("בשורה האחרונה יש שתי קריאות בתוך ביטוי אחד. הראשונה, עם אחת ואחת, שווה ארבע.",
      do=fd.mark("e1", 4, 5) + hide("e1-c2") + show("e1-c3")),
    P("השנייה, עם שתיים ושתיים, שווה שמונה.", do=show("e1-c4")),
    P("כל קריאה מוחלפת בערך שלה, ולכן מדפיסים ארבע ועוד שמונה: שתים עשרה.", do=show("e1-o-2"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e1", PER_SRC, hidden=True, size=30)
         + fd.console("e1-o", PER_OUT, size=30) + '</div>',
   panel=st.card("e1-c0", "ex", f"שתי שורות הגדרה: {m('def')} ו-{m('return')}, בלי להריץ כלום")
         + st.card("e1-c1", "ex", f"הקריאה: {m('w = 3')}, {m('h = 4')}")
         + st.card("e1-c2", "rule", "🔑 הקריאה <b>הוחלפה</b> בערך שהוחזר: 14")
         + st.card("e1-c3", "ex", f"{m('perimeter(1, 1)')} שווה {m('4')}")
         + st.card("e1-c4", "ex", f"{m('perimeter(2, 2)')} שווה {m('8')}"))

ex2 = Scene("ex2", "return מסיים את הפונקציה", [
    P("עכשיו פונקציה עם כמה return. היא מחזירה את הסימן של מספר.", do=show("e2")),
    P("נקרא לה קודם עם מינוס שמונה. התנאי הראשון שקר, אז מדלגים על ה-return שבתוכו.",
      do=fd.mark("e2", None, 1), say="נקרא לה קודם עם מינוס שמונה. התנאי הראשון שקר, אז מדלגים על ה-רִיטֶרְן שבתוכו."),
    P("התנאי השני אמת. return מחזיר מינוס אחת, והפונקציה מסתיימת.", do=hide("e2-m1") + show("e2-m3", "e2-m4", "e2-c1"),
      say="התנאי השני אמת. רִיטֶרְן מחזיר מינוס אחת, והפונקציה מסתיימת."),
    P("השורה האחרונה שלה לא רצה בכלל, כי כבר חזרנו.", do=show("e2-x5")),
    P("בקריאה עם אפס, שני התנאים שקר. רק ה-return האחרון מתבצע.", do=hide("e2-m3", "e2-m4", "e2-x5", "e2-c1") + show("e2-m5", "e2-c2"),
      say="בקריאה עם אפס, שני התנאים שקר. רק ה-רִיטֶרְן האחרון מתבצע."),
    P("ועם חמש, התנאי הראשון אמת: return אחת, ושני ה-return האחרים לא רצים.",
      do=hide("e2-m5", "e2-c2") + show("e2-m1", "e2-m2", "e2-c3"),
      say="ועם חמש, התנאי הראשון אמת: רִיטֶרְן אחת, ושני ה-רִיטֶרְן האחרים לא רצים."),
    P("בסך הכול מודפס: מינוס אחת, אפס, אחת.", do=show("e2-o-0"), hold=0.3),
    P("בכל קריאה מתבצע return אחד בלבד, הראשון שפייתון פוגשת.", do=show("e2-c4"), hold=0.5,
      say="בכל קריאה מתבצע רִיטֶרְן אחד בלבד, הראשון שפַּייתוֹן פוגשת."),
], stage='<div class="py-stack">' + w_py.code("e2", SIGN_SRC, hidden=True, size=30) + fd.console("e2-o", SIGN_OUT, size=30) + '</div>',
   panel=st.card("e2-c1", "ex", f"{m('sign(-8)')}: חזרנו עם {m('-1')}")
         + st.card("e2-c2", "ex", f"{m('sign(0)')}: חזרנו עם {m('0')}")
         + st.card("e2-c3", "ex", f"{m('sign(5)')}: חזרנו עם {m('1')}")
         + st.card("e2-c4", "rule", f"🔑 ה-{m('return')} הראשון שמתבצע <b>מסיים</b> את הקריאה"))

ex3 = Scene("ex3", "ערך ברירת מחדל", [
    P("לפרמטר אפשר לתת ערך ברירת מחדל, עם סימן שווה בשורת ה-def.", do=show("e3", "e3-m0"),
      say="לפרמטר אפשר לתת ערך ברירת מחדל, עם סימן שווה בשורת ה-דֶּף."),
    P("בקריאה הראשונה העברנו רק ארגומנט אחד, חמש. הוא נכנס ל-w, וה-h נשאר אחת.", do=hide("e3-m0") + show("e3-m3", "e3-c1"),
      say="בקריאה הראשונה העברנו רק ארגומנט אחד, חמש. הוא נכנס ל-דַּבְּלְיוּ, וה-אֵייץ' נשאר אחת."),
    P("חמש כפול אחת, וזה חמש.", do=show("e3-o-0")),
    P("בקריאה השנייה יש שני ארגומנטים. החמש נכנס ל-w, והשתיים מחליף את ברירת המחדל.",
      do=hide("e3-m3", "e3-c1") + show("e3-m4", "e3-c2"),
      say="בקריאה השנייה יש שני ארגומנטים. החמש נכנס ל-דַּבְּלְיוּ, והשתיים מחליף את ברירת המחדל."),
    P("חמש כפול שתיים: עשר.", do=show("e3-o-1"), hold=0.4),
    P("ארגומנטים נכנסים לפי הסדר, ומה שחסר לוקח את ברירת המחדל.", do=show("e3-c3"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e3", RECT_SRC, hidden=True, size=32) + fd.console("e3-o", RECT_OUT, size=32) + '</div>',
   panel=st.card("e3-c1", "ex", f"{m('w = 5')}, {m('h = 1')} (ברירת המחדל)")
         + st.card("e3-c2", "ex", f"{m('w = 5')}, {m('h = 2')} (הארגומנט מחליף)")
         + st.card("e3-c3", "rule", "🔑 לפי <b>הסדר</b>, ומה שחסר מקבל את ברירת המחדל"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x")),
    P("לפונקציה power יש בסיס, ומעריך עם ברירת מחדל: שתיים.", do=show("x-m0"),
      say="לפונקציה פָּאוּאֶר יש בסיס, ומעריך עם ברירת מחדל: שתיים."),
    P("בקריאה הראשונה יש רק ארגומנט אחד. שלוש הוא הבסיס, והמעריך נשאר שתיים.", do=hide("x-m0") + show("x-m3")),
    P("שלוש בחזקת שתיים: תשע.", do=show("x-o-0")),
    P("בקריאה השנייה שני ארגומנטים: שתיים הוא הבסיס, וחמש מחליף את ברירת המחדל.", do=hide("x-m3") + show("x-m4")),
    P("שתיים בחזקת חמש: שלושים ושתיים.", do=show("x-o-1")),
    P("אז התשובה: תשע, ואחר כך שלושים ושתיים.", do=hide("x-m3", "x-m4") + show("q-ok-d", "q-x-a", "q-x-b", "q-x-c"), hold=0.3),
    P("המלכודת: להחליף בין הבסיס למעריך ולקבל עשרים וחמש. הארגומנט הראשון תמיד נכנס לפרמטר הראשון.",
      do=show("q-n-a", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("x", EXAM_SRC, hidden=True, size=32) + fd.console("x-o", EXAM_OUT, size=32) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"a": "המלכודת"})
         + st.card("x-c2", "rule", "🔑 הארגומנט הראשון נכנס לפרמטר הראשון"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: def מגדירה פונקציה, אבל לא מריצה אותה.", do=show("r-1"),
      say="לסיכום: דֶּף מגדירה פונקציה, אבל לא מריצה אותה."),
    P("רק קריאה מריצה את הגוף, והארגומנטים נכנסים לפרמטרים לפי הסדר.", do=show("r-2")),
    P("ה-return הראשון שמתבצע מחזיר ערך ומסיים את הקריאה.", do=show("r-3"),
      say="ה-רִיטֶרְן הראשון שמתבצע מחזיר ערך ומסיים את הקריאה."),
    P("והקריאה שווה לערך שהוחזר. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", f"🔑 {m('def')} <b>מגדירה</b>, ולא מריצה")
         + st.card("r-2", "rule", "🔑 <b>קריאה</b> מריצה, והארגומנטים נכנסים לפי הסדר")
         + st.card("r-3", "ex", f"{m('return')} ראשון שמתבצע: מחזיר ומסיים")
         + st.card("r-4", "trap", "⚠️ הקריאה <b>שווה</b> לערך שהוחזר")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("F01", "functions_debug", "def, return וקריאה", SCENES, bank={"SAMP-08-Q4": "d"})
