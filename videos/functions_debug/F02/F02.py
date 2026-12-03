# -*- coding: utf-8 -*-
"""F02 · return מול print, ו-None — video script (build: tools/video/vid.py F02).

Source: courses/functions_debug/C02.js (goal: tell a function that prints from a function that returns, and spot None).
This app has NO real exam bank: the exam scene is an "שאלה בסגנון מבחן" (w_py.stem labels it).
Exam-style anchor: SAMP-08-Q7 (mystery(s): drop repeated characters; print(mystery("banana")); correct option a),
a fresh, non-quiz bank item, solved with a trace table.
Avoided on purpose: every question of the eight functions_debug levels (C02: show(x) printing x + 1, add(a, b) without
return, check(n) with a bare return, f printing "f" with f(f(1)), square) and the lesson's show(5); the boss ids.
Worked examples (own): shout/yell (print vs return), with_vat (None + 1 -> TypeError, then the fix), label (falling off
the end of an if), and the nested call halve(plus_ten(halve(30))) evaluated from the inside out.
Every output, traceback and trace row is produced by really running the code.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_functions_debug as fd
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
PV_SRC = """def shout(word):
    print(word + "!")

def yell(word):
    return word + "!"

a = shout("hi")
b = yell("hi")
print(a)
print(b)"""
PV_OUT = fd.run_ok(PV_SRC, "hi!\nNone\nhi!")

VAT_FIXED = """def with_vat(price):
    total = price + price // 5
    return total

print(with_vat(50) + 1)"""
VAT_BROKEN = VAT_FIXED.replace("    return total\n", "")
assert "return" not in VAT_BROKEN
_, VAT_TB, VAT_ERR = fd.run_err(VAT_BROKEN, "TypeError")
assert "NoneType" in VAT_ERR.msg and VAT_ERR.line == 4
VAT_OUT = fd.run_ok(VAT_FIXED, "61")
assert w_py.run(VAT_BROKEN.replace("print(with_vat(50) + 1)", "print(with_vat(50))")) == "None"

LABEL_SRC = """def label(n):
    if n >= 0:
        return "ok"

print(label(5), label(-5))"""
LABEL_OUT = fd.run_ok(LABEL_SRC, "ok None")

NEST_DEFS = """def plus_ten(x):
    return x + 10

def halve(x):
    return x // 2

"""
NEST_SRC = NEST_DEFS + "print(halve(plus_ten(halve(30))))"
NEST_OUT = fd.run_ok(NEST_SRC, "12")
STEPS = ["halve(plus_ten(halve(30)))", "halve(plus_ten(15))", "halve(25)", "12"]
_ns = {}
exec(NEST_DEFS, _ns)
assert [eval(s, _ns) for s in STEPS] == [12, 12, 12, 12]       # each rewriting step keeps the value
assert _ns["halve"](30) == 15 and _ns["plus_ten"](15) == 25 and _ns["halve"](25) == 12

# exam-style anchor SAMP-08-Q7
EXAM_SRC = """def mystery(s):
    out = ""
    for ch in s:
        if ch not in out:
            out = out + ch
    return out

print(mystery("banana"))"""
EXAM_OUT = fd.run_ok(EXAM_SRC, "ban")
LOOP_SRC = """out = ""
for ch in "banana":
    if ch not in out:
        out = out + ch"""
TR = w_py.trace_table(LOOP_SRC, ["ch", "out"])
groups, cur = [], None
for ln, vals in TR:
    if ln == 2:
        cur = []
        groups.append(cur)
    if cur is not None:
        cur.append(vals)
assert len(groups) == 7                # the 7th "for" event is the loop ending: no new character
ROWS = [[g[-1]["ch"], g[-1]["out"]] for g in groups[:6]]
assert ROWS == [["'b'", "'b'"], ["'a'", "'ba'"], ["'n'", "'ban'"], ["'a'", "'ban'"], ["'n'", "'ban'"], ["'a'", "'ban'"]]
assert ROWS[-1][1] == "'ban'"
OPTS = [("a", m("ban")), ("b", m("bnn")), ("c", m("banana")), ("d", m("nab"))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבדיל בין פונקציה שמדפיסה לפונקציה שמחזירה."),
    P("נראה מתי מקבלים None, ונחשב קריאה בתוך קריאה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F02 · פונקציות וניפוי שגיאות</div><h1>return מול print, ו-None</h1>'
         '<p>להבדיל בין פונקציה שמדפיסה לפונקציה שמחזירה, ולזהות מתי מקבלים None.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("שני דברים שנראים דומים, ועושים דברים שונים לגמרי."),
    P("print מציג ערך על המסך. מי שקרא לפונקציה לא מקבל ממנו כלום.", do=show("i-c1"),
      say="פְּרִינְט מציג ערך על המסך. מי שקרא לפונקציה לא מקבל ממנו כלום."),
    P("return מוסר ערך חזרה למי שקרא, כדי שיוכל להמשיך לחשב איתו. הוא לא מדפיס כלום.", do=show("i-c2"),
      say="רִיטֶרְן מוסר ערך חזרה למי שקרא, כדי שיוכל להמשיך לחשב איתו. הוא לא מדפיס כלום."),
    P("פונקציה שמסתיימת בלי return מחזירה ערך מיוחד, None. פירושו: אין ערך.", do=show("i-c3"),
      say="פונקציה שמסתיימת בלי רִיטֶרְן מחזירה ערך מיוחד, נוֹן. פירושו: אין ערך."),
    P("לכן בכל קריאה עוקבים אחרי שני דברים נפרדים: מה הודפס, ומה הוחזר.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 {m('print')}: מציג על המסך. לקורא <b>לא</b> חוזר כלום")
         + st.card("i-c2", "rule", f"🔑 {m('return')}: מחזיר ערך לקורא, ולא מדפיס")
         + st.card("i-c3", "trap", f"⚠️ בלי {m('return')} הפונקציה מחזירה {m('None')}")
         + st.card("i-c4", "ex", "בכל קריאה: <b>מה הודפס</b>, ו<b>מה הוחזר</b>")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: מדפיסה מול מחזירה", [
    P("שתי פונקציות שנראות כמעט זהות.", do=show("e1")),
    P("shout מדפיסה את המילה עם סימן קריאה. yell מחזירה אותה.", do=fd.mark("e1", None, 1, 4)),
    P("קוראים ל-shout. היא מדפיסה hi וסימן קריאה, וזה כבר על המסך.", do=hide("e1-m1", "e1-m4") + fd.mark("e1", None, 6)
      + show("e1-o-0"), say="קוראים ל-שָׁאוּט. היא מדפיסה הַאי וסימן קריאה, וזה כבר על המסך."),
    P("אבל היא לא החזירה כלום. בלי return מחזירים None, ולכן a מקבל None.", do=show("e1-c1"),
      say="אבל היא לא החזירה כלום. בלי רִיטֶרְן מחזירים נוֹן, ולכן אֵיי מקבל נוֹן."),
    P("קוראים ל-yell. הפעם לא מודפס כלום. הערך חוזר, ו-b מקבל hi וסימן קריאה.", do=fd.mark("e1", 6, 7) + show("e1-c2"),
      say="קוראים ל-יֶל. הפעם לא מודפס כלום. הערך חוזר, ו-בִּי מקבל הַאי וסימן קריאה."),
    P("print של a מדפיס את מה ש-a מחזיק: None.", do=fd.mark("e1", 7, 8) + show("e1-o-1"),
      say="פְּרִינְט של אֵיי מדפיס את מה ש-אֵיי מחזיק: נוֹן."),
    P("ו-print של b מדפיס hi וסימן קריאה.", do=fd.mark("e1", 8, 9) + show("e1-o-2"), hold=0.3,
      say="ו-פְּרִינְט של בִּי מדפיס הַאי וסימן קריאה."),
    P("ההדפסה הראשונה הגיעה מתוך הקריאה ל-shout. את השתיים האחרות הדפסנו אנחנו.", hold=0.5,
      say="ההדפסה הראשונה הגיעה מתוך הקריאה ל-שָׁאוּט. את השתיים האחרות הדפסנו אנחנו."),
], stage='<div class="py-stack">' + w_py.code("e1", PV_SRC, hidden=True, size=28) + fd.console("e1-o", PV_OUT, size=28) + '</div>',
   panel=st.card("e1-c1", "trap", f"⚠️ {m('a')} הוא {m('None')}: ל-{m('shout')} אין {m('return')}")
         + st.card("e1-c2", "ex", f"{m('b')} הוא {m(chr(39) + 'hi!' + chr(39))}: ל-{m('yell')} יש {m('return')}"))

ex2 = Scene("ex2", "None בחישוב", [
    P("פונקציה שמחשבת מחיר אחרי תוספת של חמישית. היא מחשבת, אבל שימו לב מה חסר.", do=show("e2")),
    P("קוראים לה עם חמישים, ומוסיפים אחת לתוצאה.", do=fd.mark("e2", None, 4)),
    P("הפונקציה חישבה total, אבל לא החזירה אותו. total משתנה מקומי, והוא נעלם איתה.", do=fd.mark("e2", 4, 1),
      say="הפונקציה חישבה טוֹטָל, אבל לא החזירה אותו. טוֹטָל משתנה מקומי, והוא נעלם איתה."),
    P("לכן הקריאה שווה None, ופייתון מנסה לחשב None ועוד אחת.", do=hide("e2-m1") + show("e2-m4"),
      say="לכן הקריאה שווה נוֹן, ופַּייתוֹן מנסה לחשב נוֹן ועוד אחת."),
    P("התוצאה היא שגיאה, TypeError, ושום דבר לא מודפס.", do=fd.reveal("e2-e", VAT_TB),
      say="התוצאה היא שגיאה, טַייפּ אֶרוֹר, ושום דבר לא מודפס."),
    P("התיקון: להוסיף return. עכשיו הקריאה שווה שישים.", do=hide("e2-m4", "e2-e-w") + show("e2-l2", "e2-m2"),
      say="התיקון: להוסיף רִיטֶרְן. עכשיו הקריאה שווה שישים."),
    P("שישים ועוד אחת: מודפס שישים ואחת.", do=hide("e2-m2") + show("e2-m4", "e2-o-w", "e2-o-0"), hold=0.4),
    P("פונקציה שמחשבת ערך צריכה כמעט תמיד return, ולא print.", do=show("e2-c1"), hold=0.5,
      say="פונקציה שמחשבת ערך צריכה כמעט תמיד רִיטֶרְן, ולא פְּרִינְט."),
], stage='<div class="py-stack">' + w_py.code("e2", VAT_FIXED, hidden=True, size=32, lines_hidden=(2,))
         + fd.err_box("e2-e", VAT_TB, size=28, hidden=True) + fd.console("e2-o", VAT_OUT, size=32, hidden=True) + '</div>',
   panel=st.card("e2-c1", "rule", f"🔑 לחשב ולהעביר הלאה: {m('return')}. להציג: {m('print')}"))

ex3 = Scene("ex3", "הגוף נגמר בלי return", [
    P("None מגיע גם בלי שכתבנו print בכלל. הנה פונקציה עם return רק בתוך תנאי.", do=show("e3")),
    P("עם חמש, התנאי אמת. מתבצע return, והקריאה שווה ok.", do=fd.mark("e3", None, 1, 2) + show("e3-c1"),
      say="עם חמש, התנאי אמת. מתבצע רִיטֶרְן, והקריאה שווה אוֹ קֵיי."),
    P("עם מינוס חמש התנאי שקר. מדלגים על ה-return, והגוף נגמר.", do=hide("e3-m2", "e3-c1") + show("e3-m1", "e3-c2"),
      say="עם מינוס חמש התנאי שקר. מדלגים על ה-רִיטֶרְן, והגוף נגמר."),
    P("כשהגוף נגמר בלי return, פייתון מחזירה None לבד.", do=show("e3-c3")),
    P("ולכן מודפס: ok, ואחריו None.", do=show("e3-o-0"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e3", LABEL_SRC, hidden=True, size=32) + fd.console("e3-o", LABEL_OUT, size=32) + '</div>',
   panel=st.card("e3-c1", "ex", f"{m('label(5)')} מחזירה {m(chr(39) + 'ok' + chr(39))}")
         + st.card("e3-c2", "trap", f"⚠️ {m('label(-5)')}: לא מתבצע אף {m('return')}")
         + st.card("e3-c3", "rule", f"🔑 הגוף נגמר בלי {m('return')} = מחזירה {m('None')}"))

ex4 = Scene("ex4", "קריאה בתוך קריאה", [
    P("עכשיו קריאות מקוננות: הקריאה הפנימית היא הארגומנט של החיצונית.", do=show("e4")),
    P("מחשבים מבפנים החוצה. הפנימית ביותר היא halve של שלושים.", do=show("e4-m4", "e4-r0"),
      say="מחשבים מבפנים החוצה. הפנימית ביותר היא הָאלְב של שלושים."),
    P("היא מחזירה חמש עשרה, והקריאה מוחלפת בערך הזה.", do=show("e4-r1")),
    P("עכשיו plus_ten של חמש עשרה: עשרים וחמש.", do=show("e4-r2"),
      say="עכשיו פְּלַאס טֶן של חמש עשרה: עשרים וחמש."),
    P("ולבסוף halve של עשרים וחמש: שתים עשרה, כי החילוק שלם.", do=show("e4-r3", "e4-o-0"),
      say="ולבסוף הָאלְב של עשרים וחמש: שתים עשרה, כי החילוק שלם."),
    P("בכל שלב מחליפים קריאה אחת בערך שלה, עד שנשאר ערך אחד.", do=show("e4-c1"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e4", NEST_SRC, hidden=True, size=30) + fd.console("e4-o", NEST_OUT, size=30) + '</div>',
   panel="".join(st.card(f"e4-r{k}", "ex", f'<span dir="ltr" style="font-family:Consolas,monospace;font-size:30px">{w_py.esc(s)}</span>')
                 for k, s in enumerate(STEPS))
         + st.card("e4-c1", "rule", "🔑 מבפנים החוצה: כל קריאה מוחלפת בערך שהחזירה"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד, ומה הפונקציה בעצם עושה?", do=show("x")),
    P("out מתחיל כמחרוזת ריקה. הלולאה עוברת על התווים של המחרוזת, אחד אחד.", do=show("x-m1", "x-m2"),
      say="אָאוּט מתחיל כמחרוזת ריקה. הלולאה עוברת על התווים של המחרוזת, אחד אחד."),
    P("תו מצטרף ל-out רק אם הוא עוד לא נמצא בו.", do=hide("x-m1", "x-m2") + show("x-m3", "x-m4"),
      say="תו מצטרף ל-אָאוּט רק אם הוא עוד לא נמצא בו."),
    P("הראשון, b, חדש, ולכן נכנס. אחריו a, שגם הוא חדש.", do=show("x-t-r0", "x-t-r1")),
    P("אחריו n, וגם הוא חדש. עכשיו out הוא ban.", do=show("x-t-r2")),
    P("התו הבא הוא a, אבל הוא כבר נמצא. לא מוסיפים כלום. כך גם ב-n וב-a האחרונים.",
      do=show("x-t-r3", "x-t-r4", "x-t-r5")),
    P("אחרי הלולאה, return מחזיר את out. מודפס ban.", do=hide("x-m3", "x-m4") + show("x-m5", "x-o-0"),
      say="אחרי הלולאה, רִיטֶרְן מחזיר את אָאוּט. מודפס בַּאן."),
    P("הפונקציה מסירה תווים כפולים, ושומרת את הסדר של ההופעה הראשונה.", do=hide("x-m5") + show("q-ok-a", "q-x-b", "q-x-c", "q-x-d")),
    P("המלכודת: לבחור banana, כי מתעלמים מהתנאי. התנאי הוא מה שמסנן את הכפולים.", do=show("q-n-c", "x-c2"), hold=0.5,
      say="המלכודת: לבחור בָּנָנָה, כי מתעלמים מהתנאי. התנאי הוא מה שמסנן את הכפולים."),
], stage='<div class="py-stack" style="gap:16px">' + w_py.code("x", EXAM_SRC, hidden=True, size=26)
         + w_py.table("x-t", ["ch", "out"], ROWS, size=24) + fd.console("x-o", EXAM_OUT, size=26) + '</div>',
   panel=w_py.stem("קיבלתם פונקציה בלי תיעוד. מה ידפיס הקוד, ומה היא עושה?")
         + st.options("q", OPTS, notes={"c": "המלכודת"})
         + st.card("x-c2", "rule", "🔑 מריצים בראש על דוגמה קטנה, ומתעדים מה הפונקציה עושה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: print מציג על המסך, ו-return מוסר ערך למי שקרא.", do=show("r-1"),
      say="לסיכום: פְּרִינְט מציג על המסך, ו-רִיטֶרְן מוסר ערך למי שקרא."),
    P("פונקציה בלי return, או שה-return שלה לא התבצע, מחזירה None.", do=show("r-2"),
      say="פונקציה בלי רִיטֶרְן, או שה-רִיטֶרְן שלה לא התבצע, מחזירה נוֹן."),
    P("חישוב עם None זורק TypeError. ובקריאה מקוננת מחשבים מבפנים החוצה.", do=show("r-3"),
      say="חישוב עם נוֹן זורק טַייפּ אֶרוֹר. ובקריאה מקוננת מחשבים מבפנים החוצה."),
    P("נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", f"🔑 {m('print')} <b>מציג</b>, {m('return')} <b>מוסר</b>")
         + st.card("r-2", "trap", f"⚠️ בלי {m('return')} שמתבצע: {m('None')}")
         + st.card("r-3", "ex", f"{m('None + 1')} זורק {m('TypeError')}; קריאות מקוננות: מבפנים החוצה")
         + st.card("r-4", "plain", "")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("F02", "functions_debug", "return מול print, ו-None", SCENES, bank={"SAMP-08-Q7": "a"})
