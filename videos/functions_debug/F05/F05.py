# -*- coding: utf-8 -*-
"""F05 · חוזה ופירוק לפונקציות — video script (build: tools/video/vid.py F05).

Source: courses/functions_debug/C05.js (goal: read a function's contract, spot a call that breaks it, write a correct assert
test, and split a program into functions).
This app has NO real exam bank: the exam scene is an "שאלה בסגנון מבחן" (w_py.stem labels it), bank={}.
Exam-style question (own, original): the contract of clamp(x, lo, hi) and four assert lines; which test is wrong (it would fail
even on a function that keeps the contract)? Each assert is run against a correct reference implementation in this script.
Why not the plan's SAMP-08-Q9 / Q15: Q9 is the same avg-digit ZeroDivisionError situation as C05-Q5 and Q15 (grade, boundary
bug) is a twin of C07-Q4 (is_teen), so by the brief's twin rule both are avoided.
Avoided on purpose: every question of the eight functions_debug levels (C05: safe_div, last_digit asserts, count_vowels order,
digit_sum/parity split, avg_digit(0)), the lesson's last_digit example, and the boss ids.
Worked examples (own): percent(part, whole) with pre/post and a violating call, assert and a wrong test, hours/rest split with
input and print kept in the main code.
Every output and traceback is produced by really running the code.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_functions_debug as fd
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
PCT_SRC = """def percent(part, whole):
    # pre:  whole > 0
    # post: returns part * 100 // whole
    return part * 100 // whole

print(percent(1, 4))
print(percent(3, 0))"""
PCT_PRINTED, PCT_TB, PCT_ERR = fd.run_err(PCT_SRC, "ZeroDivisionError")
assert PCT_PRINTED == ["25"] and PCT_ERR.line == 4 and fd.tb_lines(PCT_ERR)[1].endswith("in percent")

AS_SRC = """def percent(part, whole):
    return part * 100 // whole

assert percent(1, 4) == 25
assert percent(1, 3) == 33
assert percent(1, 3) == 34"""
AS_PRINTED, AS_TB, AS_ERR = fd.run_err(AS_SRC, "AssertionError")
assert AS_PRINTED == [] and AS_ERR.line == 6
assert fd.run_ok(AS_SRC.rsplit("\n", 1)[0], "") == []                # the first two asserts are silent
assert 1 * 100 // 3 == 33

SPLIT_SRC = """def hours(minutes):
    return minutes // 60

def rest(minutes):
    return minutes % 60

assert hours(135) == 2
assert rest(135) == 15
n = int(input())
print(hours(n), rest(n))"""
SPLIT_OUT = fd.run_ok(SPLIT_SRC, "2 15", stdin="135\n")
MIXED_SRC = """def clock():
    n = int(input())
    print(n // 60, n % 60)

x = clock()
print(x)"""
MIXED_OUT = fd.run_ok(MIXED_SRC, "2 15\nNone", stdin="135\n")

# own exam-style question: which assert is wrong?
CLAMP_SIG = """def clamp(x, lo, hi):
    # pre:  lo <= hi
    # post: returns lo if x < lo,
    #       hi if x > hi, otherwise x
    ..."""
w_py.check(CLAMP_SIG + "\nprint(clamp.__name__)", "clamp")              # the shown listing is valid Python
REF = "def clamp(x, lo, hi):\n    return lo if x < lo else hi if x > hi else x\n"
TESTS = {"a": "assert clamp(5, 0, 10) == 5", "b": "assert clamp(-3, 0, 10) == 0",
         "c": "assert clamp(15, 0, 10) == 15", "d": "assert clamp(10, 0, 10) == 10"}
for k, t in TESTS.items():                                              # run every test on a function that keeps the contract
    out, err = fd.execute(REF + t)
    assert (err is None) == (k != "c"), (k, err and err.msg)
assert fd.execute(REF + "print(clamp(15, 0, 10))")[0] == "10"
OPTS = [(k, m(t)) for k, t in TESTS.items()]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מהו חוזה של פונקציה, ואיך בודקים אותה בעזרת assert."),
    P("נראה גם איך מחלקים תוכנית לפונקציות, כך שאפשר לבדוק כל אחת."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F05 · פונקציות וניפוי שגיאות</div><h1>חוזה ופירוק לפונקציות</h1>'
         '<p>לקרוא חוזה, לזהות קריאה שמפרה אותו, לכתוב בדיקת assert נכונה, ולחלק תוכנית לפונקציות.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("חוזה של פונקציה הוא הבטחה בין מי שכתב אותה למי שקורא לה."),
    P("תנאי הקדם אומר מה הקורא חייב לתת. אם הוא מפר אותו, הפונקציה לא חייבת כלום.", do=show("i-c1")),
    P("תנאי האחר אומר מה הפונקציה מבטיחה להחזיר, כשתנאי הקדם התקיים.", do=show("i-c2")),
    P("בדיקה טובה, עם assert, משווה את מה שהפונקציה מחזירה לתנאי האחר, על קלט שמקיים את תנאי הקדם.", do=show("i-c3"),
      say="בדיקה טובה, עם אַסֶרְט, משווה את מה שהפונקציה מחזירה לתנאי האחר, על קלט שמקיים את תנאי הקדם."),
    P("ופונקציה שעושה דבר אחד ומחזירה תוצאה, אפשר לבדוק ולהשתמש בה שוב.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>תנאי קדם</b>: מה הקורא חייב לספק")
         + st.card("i-c2", "rule", "🔑 <b>תנאי אחר</b>: מה הפונקציה מבטיחה להחזיר")
         + st.card("i-c3", "ex", f"{m('assert')}: שותק אם התנאי אמת, ו-{m('AssertionError')} אם הוא שקר")
         + st.card("i-c4", "trap", "⚠️ פונקציה שמדפיסה או קוראת קלט <b>אי אפשר לבדוק</b> עם assert")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: חוזה וקריאה שמפרה אותו", [
    P("הנה פונקציה שמחשבת אחוז, עם חוזה בשתי הערות.", do=show("e1")),
    P("תנאי הקדם, pre: המחלק whole חייב להיות גדול מאפס.", do=fd.mark("e1", None, 1),
      say="תנאי הקדם, פְּרִי: המחלק הוֹל חייב להיות גדול מאפס."),
    P("תנאי האחר, post: מוחזר החלק כפול מאה, בחילוק שלם ב-whole.", do=fd.mark("e1", 1, 2),
      say="תנאי האחר, פּוֹסְט: מוחזר החלק כפול מאה, בחילוק שלם ב-הוֹל."),
    P("הקריאה הראשונה, עם אחת וארבע, מקיימת את תנאי הקדם. לכן הפונקציה מחזירה עשרים וחמש.",
      do=fd.mark("e1", 2, 5) + show("e1-o-0")),
    P("הקריאה השנייה נותנת אפס בתור whole, ומפרה את תנאי הקדם.", do=fd.mark("e1", 5, 6),
      say="הקריאה השנייה נותנת אפס בתור הוֹל, ומפרה את תנאי הקדם."),
    P("הפונקציה קורסת עם ZeroDivisionError.", do=fd.reveal("e1e", PCT_TB),
      say="הפונקציה קורסת עם זִירוֹ דִיבִיז'ן אֶרוֹר."),
    P("אין כאן באג בפונקציה. החוזה אסר על הקלט הזה, ולכן האחריות על הקורא.", do=show("e1-c1"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e1", PCT_SRC, hidden=True, size=28)
         + fd.console("e1-o", PCT_PRINTED, size=28) + fd.err_box("e1e", PCT_TB, size=24, hidden=True) + '</div>',
   panel=st.card("e1-c1", "rule", "🔑 קריאה שמפרה את <b>תנאי הקדם</b>: האחריות על <b>הקורא</b>"))

ex2 = Scene("ex2", "דוגמה: בדיקה עם assert", [
    P("עכשיו נבדוק את הפונקציה עם assert, ונכתוב בדיקות לפי תנאי האחר.", do=show("e2"),
      say="עכשיו נבדוק את הפונקציה עם אַסֶרְט, ונכתוב בדיקות לפי תנאי האחר."),
    P("אחת וארבע: מאה חלקי ארבע הוא עשרים וחמש. התנאי אמת, ו-assert שותק.", do=fd.mark("e2", None, 3),
      say="אחת וארבע: מאה חלקי ארבע הוא עשרים וחמש. התנאי אמת, ו-אַסֶרְט שותק."),
    P("אחת ושלוש: מאה חלקי שלוש בחילוק שלם הוא שלושים ושלוש. גם כאן הוא שותק.", do=fd.mark("e2", 3, 4)),
    P("הבדיקה השלישית טוענת שהתוצאה שלושים וארבע. אבל תנאי האחר נותן שלושים ושלוש.", do=fd.mark("e2", 4, 5)),
    P("ה-assert נכשל, וזורק AssertionError.", do=fd.reveal("e2e", AS_TB),
      say="ה-אַסֶרְט נכשל, וזורק אַסֶרְשִׁין אֶרוֹר."),
    P("אבל הפונקציה נכונה. הטעות היא בבדיקה, כי היא לא מתאימה לתנאי האחר.", do=show("e2-c1")),
    P("לכן קודם מחשבים לבד את התוצאה לפי החוזה, ורק אז כותבים את הבדיקה.", do=show("e2-c2"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e2", AS_SRC, hidden=True, size=28)
         + fd.err_box("e2e", AS_TB, size=24, hidden=True) + '</div>',
   panel=st.card("e2-c1", "trap", "⚠️ בדיקה שגויה נכשלת גם על פונקציה <b>נכונה</b>")
         + st.card("e2-c2", "rule", "🔑 מחשבים את התוצאה לפי <b>תנאי האחר</b>, ורק אז כותבים"))

ex3 = Scene("ex3", "דוגמה: פירוק לפונקציות", [
    P("נניח שרוצים תוכנית שקוראת מספר דקות, ומדפיסה כמה שעות ודקות הן.", do=show("e3m")),
    P("בגרסה הראשונה הפונקציה קוראת קלט ומדפיסה בעצמה, והיא מחזירה None.", do=show("e3m-o-w", "e3m-o-0", "e3m-o-1"),
      say="בגרסה הראשונה הפונקציה קוראת קלט ומדפיסה בעצמה, והיא מחזירה נוֹן."),
    P("אי אפשר לבדוק אותה עם assert: היא מחכה למשתמש, ואין לה ערך להשוות.", do=show("e3-c1")),
    P("בגרסה השנייה כל פונקציה עושה דבר אחד ומחזירה תוצאה: hours מחזירה שעות, ו-rest מחזירה את השארית.",
      do=hide("e3m", "e3m-o-w", "e3-c1") + show("e3", "e3-o-w"), say="בגרסה השנייה כל פונקציה עושה דבר אחד ומחזירה תוצאה: אַוורְז מחזירה שעות, ו-רֶסְט מחזירה את השארית."),
    P("עכשיו אפשר לבדוק כל אחת מהן עם assert, בלי להקליד כלום.", do=fd.mark("e3", None, 6, 7)),
    P("הקלט והפלט נשארים בקוד הראשי. הוא קורא מספר, קורא לשתי הפונקציות, ומדפיס.", do=hide("e3-m6", "e3-m7") + fd.mark("e3", None, 8, 9),
      say="הקלט והפלט נשארים בקוד הראשי. הוא קורא מספר, קורא לשתי הפונקציות, ומדפיס."),
    P("עם מאה שלושים וחמש דקות מודפס: שתיים, חמש עשרה.", do=show("e3-o-0"), hold=0.4),
    P("וכך אפשר גם להשתמש בהן שוב, בתוכנית אחרת.", do=show("e3-c2"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("e3", SPLIT_SRC, hidden=True, size=26)
         + fd.console("e3-o", SPLIT_OUT, size=26, hidden=True) + '</div>',
   panel=w_py.code("e3m", MIXED_SRC, hidden=True, size=26) + fd.console("e3m-o", MIXED_OUT, size=26, hidden=True)
         + st.card("e3-c1", "trap", f"⚠️ {m('clock()')} מחזירה {m('None')}: אין מה להשוות")
         + st.card("e3-c2", "rule", "🔑 פונקציה אחת = דבר אחד + <b>return</b>. קלט ופלט בקוד הראשי"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: לפניכם החוזה של clamp, שמגבילה מספר לטווח.", do=show("x"),
      say="שאלה בסגנון מבחן: לפניכם החוזה של קְלַמְפּ, שמגבילה מספר לטווח."),
    P("תנאי הקדם: הגבול התחתון לא גדול מהעליון.", do=fd.mark("x", None, 1)),
    P("תנאי האחר: אם x קטן מהתחתון, מחזירים את התחתון. אם הוא גדול מהעליון, את העליון. אחרת, את x.",
      do=hide("x-m1") + fd.mark("x", None, 2, 3)),
    P("צריך למצוא בדיקה שגויה: כזו שתיכשל גם על פונקציה שמקיימת את החוזה.", do=hide("x-m2", "x-m3")),
    P("לכל בדיקה מחשבים לבד, לפי תנאי האחר, מה צריך להיות. חמש בתוך הטווח אפס עד עשר: מחזירים חמש. תקינה.",
      do=hide("x-m2", "x-m3")),
    P("מינוס שלוש קטן מאפס, ולכן מחזירים אפס. גם זו תקינה.", ),
    P("חמש עשרה גדול מעשר, ולכן התשובה צריכה להיות עשר, ולא חמש עשרה. הבדיקה הזו שגויה.",
      do=show("q-n-c", "q-ok-c")),
    P("ועשר בדיוק לא גדול מעשר, ולכן מחזירים אותו כמו שהוא. תקינה.", ),
    P("אז הבדיקה השגויה היא זו עם חמש עשרה.", do=show("q-x-a", "q-x-b", "q-x-d"), hold=0.3),
    P("המלכודת: לחשוב שבדיקה שנכשלת מוכיחה באג בפונקציה. כאן הטעות היא בבדיקה.", do=show("x-c2"), hold=0.5),
], stage='<div class="py-stack">' + w_py.code("x", CLAMP_SIG, hidden=True, size=30) + '</div>',
   panel=w_py.stem("איזו בדיקה שגויה?")
         + st.options("q", OPTS, notes={"c": "שגויה"})
         + st.card("x-c2", "rule", "🔑 בדיקה נכונה מתאימה ל<b>תנאי האחר</b>"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חוזה הוא תנאי קדם על הקלט, ותנאי אחר על מה שמוחזר.", do=show("r-1")),
    P("קריאה שמפרה את תנאי הקדם היא אחריות של הקורא, והפונקציה יכולה לקרוס.", do=show("r-2")),
    P("assert בודק מול תנאי האחר, ובדיקה שגויה נכשלת גם על קוד נכון.", do=show("r-3"),
      say="אַסֶרְט בודק מול תנאי האחר, ובדיקה שגויה נכשלת גם על קוד נכון."),
    P("ופונקציה שעושה דבר אחד ומחזירה ערך אפשר לבדוק ולהשתמש בה שוב. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 <b>קדם</b> על הקלט, <b>אחר</b> על הפלט")
         + st.card("r-2", "trap", "⚠️ הפרת תנאי הקדם: <b>האחריות על הקורא</b>")
         + st.card("r-3", "ex", f"{m('assert')} מול תנאי האחר, לא מול ניחוש")
         + st.card("r-4", "rule", "🔑 פונקציה = דבר אחד + <b>return</b>")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("F05", "functions_debug", "חוזה ופירוק לפונקציות", SCENES, bank={})
