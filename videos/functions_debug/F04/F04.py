# -*- coding: utf-8 -*-
"""F04 · פונקציות שקוראות לפונקציות — video script (build: tools/video/vid.py F04).

Source: courses/functions_debug/C04.js (goal: follow a chain of calls, find the order of the prints, compute the final value).
This app has NO real exam bank: the exam scene is an "שאלה בסגנון מבחן" (w_py.stem labels it), bank={}.
Exam-style question (own, original): pay(amount) calls fee(amount); both print, pay returns total * 2 -> print(pay(50)).
Avoided on purpose: every question of the eight functions_debug levels (C04: inc/twice, a() calling b() with prints, half/steps,
digit_sum/root, f and g with the local y), the lesson's sq/f(2) example, and the boss ids (SAMP-08-Q5 g/f/sq).
Worked examples (own): ship calls pack (order of prints, the caller waits), swap_digits built from tens and units, including
the nested swap_digits(swap_digits(52)).
Every output and value is produced by really running the code.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_functions_debug as fd
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
SHIP_SRC = """def pack(item):
    print("pack", item)
    return item + "!"

def ship(item):
    print("ship start")
    box = pack(item)
    print("ship end")
    return box

print(ship("toy"))"""
SHIP_OUT = fd.run_ok(SHIP_SRC, "ship start\npack toy\nship end\ntoy!")

SWAP_SRC = """def tens(n):
    return n // 10

def units(n):
    return n % 10

def swap_digits(n):
    return units(n) * 10 + tens(n)

print(swap_digits(37), swap_digits(swap_digits(52)))"""
SWAP_OUT = fd.run_ok(SWAP_SRC, "73 52")
_ns = {}
exec(SWAP_SRC.rsplit("\n\n", 1)[0], _ns)
assert (_ns["units"](37), _ns["tens"](37), _ns["swap_digits"](37)) == (7, 3, 73)
assert (_ns["swap_digits"](52), _ns["swap_digits"](25)) == (25, 52)

REP_SRC = """def report():
    print("total:", add(2, 3))

def add(a, b):
    return a + b

report()"""
REP_OUT = fd.run_ok(REP_SRC, "total: 5")
REP_BAD = """def report():
    print("total:", add(2, 3))

report()

def add(a, b):
    return a + b"""
_, REP_TB, REP_ERR = fd.run_err(REP_BAD, "NameError")
assert REP_ERR.line == 2 and "'add'" in REP_ERR.msg and fd.tb_lines(REP_ERR)[1].endswith("in report")

# own exam-style question
EXAM_SRC = """def fee(amount):
    print("fee", amount)
    return amount // 10

def pay(amount):
    print("pay", amount)
    total = amount + fee(amount)
    print("total", total)
    return total * 2

print(pay(50))"""
EXAM_OUT = fd.run_ok(EXAM_SRC, "pay 50\nfee 50\ntotal 55\n110")
assert 50 // 10 == 5 and 50 + 5 == 55 and 55 * 2 == 110
W_NO_DOUBLE = fd.run_ok(EXAM_SRC.replace("return total * 2", "return total"), "pay 50\nfee 50\ntotal 55\n55")      # forgot the * 2
W_TOTAL = fd.run_ok(EXAM_SRC.replace("total = amount + fee(amount)", "total = fee(amount)"),
                    "pay 50\nfee 50\ntotal 5\n10")                                                                # forgot amount +
W_ORDER = ["fee 50", "pay 50", "total 55", "110"]                                                                 # callee "first"
assert W_ORDER != EXAM_OUT.split("\n") if isinstance(EXAM_OUT, str) else W_ORDER != EXAM_OUT
SHOW = lambda ls: ", ".join(ls)
OPTS = [("w1", m(SHOW(W_ORDER))), ("ok", m(SHOW(EXAM_OUT))), ("w2", m(SHOW(W_NO_DOUBLE))), ("w3", m(SHOW(W_TOTAL)))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעקוב אחרי פונקציות שקוראות לפונקציות אחרות."),
    P("נקבע את סדר ההדפסות, ונחשב את הערך הסופי."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F04 · פונקציות וניפוי שגיאות</div><h1>פונקציות שקוראות לפונקציות</h1>'
         '<p>לעקוב אחרי שרשרת קריאות, לקבוע את סדר ההדפסות ולחשב את הערך הסופי.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("פונקציה יכולה לקרוא לפונקציה אחרת, בדיוק כמו שהקוד הראשי קורא להן."),
    P("כש-f קוראת ל-g, f עוצרת ומחכה. g רצה עד הסוף.", do=show("i-c1")),
    P("הערך ש-g מחזירה מחליף את הקריאה, ו-f ממשיכה מאותה נקודה.", do=show("i-c2")),
    P("לכל קריאה יש משתנים משלה. אותו שם בשתי פונקציות הוא שני משתנים שונים.", do=show("i-c3")),
    P("והדפסות מופיעות לפי הסדר שבו השורות שלהן רצות.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>הקוראת מחכה</b> עד שהנקראת מסיימת")
         + st.card("i-c2", "rule", "🔑 הערך המוחזר <b>מחליף את הקריאה</b>, והקוראת ממשיכה")
         + st.card("i-c3", "ex", "לכל קריאה <b>משתנים משלה</b>, גם באותו שם")
         + st.card("i-c4", "trap", "⚠️ ההדפסות לפי סדר <b>הריצה</b>, לא לפי סדר ההגדרות")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: סדר ההדפסות", [
    P("שתי פונקציות. ship קוראת ל-pack, ושתיהן מדפיסות.", do=show("e1"),
      say="שתי פונקציות. שִׁיפּ קוראת ל-פֶּאק, ושתיהן מדפיסות."),
    P("הריצה מתחילה בשורה האחרונה: print קורא ל-ship עם toy.", do=fd.mark("e1", None, 10) + show("e1s-f0"),
      say="הריצה מתחילה בשורה האחרונה: פְּרִינְט קורא ל-שִׁיפּ עם טוֹי."),
    P("ship מדפיסה ship start.", do=fd.mark("e1", 10, 5) + show("e1-o-0"),
      say="שִׁיפּ מדפיסה שִׁיפּ סְטַארְט."),
    P("עכשיו ship קוראת ל-pack, ועוצרת ומחכה.", do=fd.mark("e1", 5, 6) + show("e1s-f1"),
      say="עכשיו שִׁיפּ קוראת ל-פֶּאק, ועוצרת ומחכה."),
    P("pack רצה עד הסוף. קודם היא מדפיסה pack toy.", do=fd.mark("e1", 6, 1) + show("e1-o-1"),
      say="פֶּאק רצה עד הסוף. קודם היא מדפיסה פֶּאק טוֹי."),
    P("אחר כך היא מחזירה toy עם סימן קריאה, וסיימה. הקריאה ל-pack מוחלפת בערך הזה.",
      do=fd.mark("e1", 1, 2) + hide("e1s-f1") + show("e1-c1"),
      say="אחר כך היא מחזירה טוֹי עם סימן קריאה, וסיימה. הקריאה ל-פֶּאק מוחלפת בערך הזה."),
    P("ship ממשיכה מאותה נקודה. box מקבל את הערך, ו-ship מדפיסה ship end.", do=fd.mark("e1", 2, 7) + show("e1-o-2"),
      say="שִׁיפּ ממשיכה מאותה נקודה. בּוֹקְס מקבל את הערך, ו-שִׁיפּ מדפיסה שִׁיפּ אֶנְד."),
    P("בסוף ship מחזירה את box, וה-print החיצוני מדפיס אותו: toy עם סימן קריאה.",
      do=fd.mark("e1", 7, 8, 10) + hide("e1s-f0") + show("e1-o-3"),
      say="בסוף שִׁיפּ מחזירה את בּוֹקְס, וה-פְּרִינְט החיצוני מדפיס אותו: טוֹי עם סימן קריאה.", hold=0.4),
    P("שימו לב: pack toy הודפס לפני ship end, כי pack רצה בתוך ship.", do=show("e1-c2"), hold=0.5,
      say="שימו לב: פֶּאק טוֹי הודפס לפני שִׁיפּ אֶנְד, כי פֶּאק רצה בתוך שִׁיפּ."),
], stage='<div class="py-stack">' + w_py.code("e1", SHIP_SRC, hidden=True, size=26) + fd.console("e1-o", SHIP_OUT, size=26) + '</div>',
   panel=fd.stack("e1s", [f"<b>ship</b>    item = 'toy'", f"<b>pack</b>    item = 'toy'"], size=30)
         + st.card("e1-c1", "ex", f"{m('box = pack(item)')} קיבל {m(chr(39) + 'toy!' + chr(39))}")
         + st.card("e1-c2", "rule", "🔑 הנקראת מדפיסה <b>בתוך</b> הקוראת, לפני שהקוראת ממשיכה"))

ex2 = Scene("ex2", "דוגמה: ערכים בשרשרת", [
    P("שלוש פונקציות קטנות. tens נותנת את ספרת העשרות, units את ספרת האחדות, ו-swap_digits מחליפה ביניהן.",
      do=show("e2"), say="שלוש פונקציות קטנות. טֶנְז נותנת את ספרת העשרות, יוּנִיטְס את ספרת האחדות, ו-סְוופּ דִּיג'יטְס מחליפה ביניהן."),
    P("נחשב swap_digits של שלושים ושבע.", do=fd.mark("e2", None, 7, 9),
      say="נחשב סְוופּ דִּיג'יטְס של שלושים ושבע."),
    P("קודם units של שלושים ושבע: שבע.", do=show("e2-r0"), say="קודם יוּנִיטְס של שלושים ושבע: שבע."),
    P("אחר כך tens של שלושים ושבע: שלוש.", do=show("e2-r1"), say="אחר כך טֶנְז של שלושים ושבע: שלוש."),
    P("שבע כפול עשר ועוד שלוש: שבעים ושלוש.", do=show("e2-r2")),
    P("הקריאה השנייה מקוננת. הפנימית רצה קודם: swap_digits של חמישים ושתיים נותנת עשרים וחמש.",
      do=hide("e2-r0", "e2-r1", "e2-r2") + show("e2-r3"),
      say="הקריאה השנייה מקוננת. הפנימית רצה קודם: סְוופּ דִּיג'יטְס של חמישים ושתיים נותנת עשרים וחמש."),
    P("ואז החיצונית מקבלת עשרים וחמש, ומחליפה שוב: חמישים ושתיים.", do=show("e2-r4")),
    P("מודפס: שבעים ושלוש, וחמישים ושתיים.", do=show("e2-o-0"), hold=0.4),
    P("שימו לב ש-n הוא פרמטר בכל אחת משלוש הפונקציות. אלה שלושה משתנים נפרדים.", do=show("e2-c1"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e2", SWAP_SRC, hidden=True, size=28) + fd.console("e2-o", SWAP_OUT, size=28) + '</div>',
   panel="".join(st.card(f"e2-r{k}", "ex", f'<span dir="ltr" style="font-family:Consolas,monospace;font-size:28px">{w_py.esc(t)}</span>')
                 for k, t in enumerate(["units(37) = 7", "tens(37) = 3", "7 * 10 + 3 = 73",
                                        "swap_digits(52) = 25", "swap_digits(25) = 52"]))
         + st.card("e2-c1", "rule", "🔑 ה-<b>n</b> של כל פונקציה הוא משתנה <b>משלה</b>"))
assert (7 * 10 + 3) == 73

ex3 = Scene("ex3", "דוגמה: מתי הקריאה רצה", [
    P("עוד פרט: פונקציה יכולה לקרוא לפונקציה שמוגדרת אחריה בקובץ.", do=show("e3")),
    P("report קוראת ל-add, ו-add עוד לא הוגדרה בשורה הזאת. זה בסדר, כי הגוף של report רץ רק כשקוראים לה.",
      do=fd.mark("e3", None, 1), say="רִיפּוֹרְט קוראת ל-אֶד, ו-אֶד עוד לא הוגדרה בשורה הזאת. זה בסדר, כי הגוף של רִיפּוֹרְט רץ רק כשקוראים לה."),
    P("הקריאה באה בסוף, אחרי ששתי ההגדרות כבר קרו. לכן מודפס total, נקודותיים, חמש.",
      do=hide("e3-m1") + fd.mark("e3", None, 6) + show("e3-o-0"),
      say="הקריאה באה בסוף, אחרי ששתי ההגדרות כבר קרו. לכן מודפס טוֹטָל, נקודותיים, חמש."),
    P("עכשיו נזיז את הקריאה לפני ההגדרה של add.", do=show("e3b"), say="עכשיו נזיז את הקריאה לפני ההגדרה של אֶד."),
    P("report רצה, ומגיעה לקריאה ל-add. אבל add עוד לא קיימת, ולכן NameError.", do=fd.reveal("e3e", REP_TB),
      say="רִיפּוֹרְט רצה, ומגיעה לקריאה ל-אֶד. אבל אֶד עוד לא קיימת, ולכן נֵיים אֶרוֹר."),
    P("מה שקובע הוא מתי הקריאה רצה, ולא באיזה סדר כתבנו את ההגדרות.", do=show("e3-c1"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e3", REP_SRC, hidden=True, size=28) + fd.console("e3-o", REP_OUT, size=28) + '</div>',
   panel=w_py.code("e3b", REP_BAD, hidden=True, size=26) + fd.err_box("e3e", REP_TB, size=24, hidden=True)
         + st.card("e3-c1", "rule", "🔑 כל ההגדרות חייבות לקרות <b>לפני הקריאה</b>"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד? שימו לב לסדר ההדפסות ולערך הסופי.", do=show("x")),
    P("הריצה מתחילה בשורה האחרונה: print קורא ל-pay עם חמישים.", do=fd.mark("x", None, 10),
      say="הריצה מתחילה בשורה האחרונה: פְּרִינְט קורא ל-פֵּיי עם חמישים."),
    P("pay מתחילה, ומדפיסה pay חמישים.", do=fd.mark("x", 10, 5) + show("x-o-0"),
      say="פֵּיי מתחילה, ומדפיסה פֵּיי חמישים."),
    P("בשורה הבאה היא קוראת ל-fee, ועוצרת ומחכה.", do=fd.mark("x", 5, 6), say="בשורה הבאה היא קוראת ל-פִי, ועוצרת ומחכה."),
    P("fee מדפיסה fee חמישים, ומחזירה חמישים בחילוק שלם בעשר: חמש.", do=fd.mark("x", 6, 1, 2) + show("x-o-1"),
      say="פִי מדפיסה פִי חמישים, ומחזירה חמישים בחילוק שלם בעשר: חמש."),
    P("עכשיו pay ממשיכה. total הוא חמישים ועוד חמש, חמישים וחמש, והיא מדפיסה אותו.", do=hide("x-m1", "x-m2") + fd.mark("x", 6, 7) + show("x-o-2"),
      say="עכשיו פֵּיי ממשיכה. טוֹטָל הוא חמישים ועוד חמש, חמישים וחמש, והיא מדפיסה אותו."),
    P("ה-return מחזיר פעמיים חמישים וחמש: מאה ועשר. וה-print החיצוני מדפיס אותו, אחרון.", do=fd.mark("x", 7, 8, 10) + show("x-o-3"),
      say="ה-רִיטֶרְן מחזיר פעמיים חמישים וחמש: מאה ועשר. וה-פְּרִינְט החיצוני מדפיס אותו, אחרון."),
    P("אז התשובה: pay, fee, total, ואז מאה ועשר.", do=hide("x-m8", "x-m10") + show("q-ok-ok", "q-x-w1", "q-x-w2", "q-x-w3"), hold=0.3,
      say="אז התשובה: פֵּיי, פִי, טוֹטָל, ואז מאה ועשר."),
    P("המלכודת: לשכוח את הכפל בשתיים, ולהדפיס חמישים וחמש. או להפוך את הסדר, כאילו fee רצה לפני pay.",
      do=show("x-c2"), hold=0.5,
      say="המלכודת: לשכוח את הכפל בשתיים, ולהדפיס חמישים וחמש. או להפוך את הסדר, כאילו פִי רצה לפני פֵּיי."),
], stage='<div class="py-stack">' + w_py.code("x", EXAM_SRC, hidden=True, size=26) + fd.console("x-o", EXAM_OUT, size=26) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS)
         + st.card("x-c2", "rule", "🔑 מי שנקראת באמצע שורה <b>מדפיסה לפני</b> שהשורה מסתיימת"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כשפונקציה קוראת לפונקציה, הקוראת מחכה עד שהנקראת מסיימת.", do=show("r-1")),
    P("הערך המוחזר מחליף את הקריאה, והקוראת ממשיכה מאותה נקודה.", do=show("r-2")),
    P("בקריאה מקוננת מחשבים מבפנים החוצה, ולכל קריאה יש משתנים משלה.", do=show("r-3")),
    P("וההדפסות מופיעות לפי סדר ריצת השורות. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 <b>הקוראת מחכה</b> לנקראת")
         + st.card("r-2", "rule", "🔑 הערך המוחזר <b>מחליף</b> את הקריאה")
         + st.card("r-3", "ex", "מבפנים החוצה, ו<b>משתנים משלה</b> לכל קריאה")
         + st.card("r-4", "trap", "⚠️ הדפסות לפי סדר <b>הריצה</b>")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("F04", "functions_debug", "פונקציות שקוראות לפונקציות", SCENES, bank={})
