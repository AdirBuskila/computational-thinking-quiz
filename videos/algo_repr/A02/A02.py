# -*- coding: utf-8 -*-
"""A02 · ספרת הביקורת צעד אחר צעד — video script (build: tools/video/vid.py A02).

Source: courses/algo_repr/C02.js (goal: compute by hand the weighted sum of an ID number and decide if it is valid).
No real exam bank here: the exam scene is an original "שאלה בסגנון מבחן" and bank={}.
Exam-style question (own): total(s) with the weight written as 2 - i % 2 (weights flipped to 2,1,2,1,...); the code
computes what it says, not what the rule says, so the right answer differs from the true weighted sum.
Avoided on purpose: every question of the eight algo_repr levels (C02: "7 at weight 2", p = 9 * 2 printed three ways,
314159265, 987654324, the typo question; C03: 12345678 / 31415926 / 12481632 / the d-expression), the lesson's own
examples (123456782, 13579246), and no digit 7 or 9 anywhere with weight 2 so a table row never shows 14 -> 5 or 18 -> 9.
Worked examples (own): contribution of one digit (5 at weight 2, trace), four contribution cases, the ID 604238154 digit
by digit, the loop function on a valid ID and on the same ID with one typo (605238154).
Every output, trace row and table cell below is produced by really running the code (w_py.run / trace_table / id_rows).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
from w_algo_repr import id_rows, contrib, say_digits

# ---------------------------------------------------------------- code (verified by running it)
ONE_SRC = """d = 5
w = 2
p = d * w
c = p // 10 + p % 10"""
ONE_NAMES = ["d", "w", "p", "c"]
TR1 = w_py.trace_table(ONE_SRC, ONE_NAMES)
assert [ln for ln, _ in TR1] == [1, 2, 3, 4] and TR1[-1][1] == {"d": "5", "w": "2", "p": "10", "c": "1"}
ONE_ROWS = [[("–" if r[n] is None else r[n]) for n in ONE_NAMES] for _, r in TR1]

CASE_SRC = """def contrib(d, w):
    p = d * w
    return p // 10 + p % 10"""
CASES = [(4, 2), (3, 1), (0, 2), (6, 2)]
CASE_ROWS = []
for d_, w_ in CASES:
    got = w_py.run(CASE_SRC + f"\nprint(contrib({d_}, {w_}))")
    assert got == str(contrib(d_, w_))
    CASE_ROWS.append([f"contrib({d_}, {w_})", got])
assert [r[1] for r in CASE_ROWS] == ["8", "3", "0", "3"]
assert max(d * w for d in range(10) for w in (1, 2)) == 18          # a product never exceeds 18

ID_OK, ID_BAD = "604238154", "605238154"
ROWS = id_rows(ID_OK)
assert ROWS[-1][5] == "30" and int(ROWS[-1][5]) % 10 == 0
assert [r[4] for r in ROWS] == ["6", "0", "4", "4", "3", "7", "1", "1", "4"]
assert not any(r[1] in "79" and r[2] == "2" for r in ROWS)

FUNC_SRC = """def total(s):
    t = 0
    for i in range(len(s)):
        p = int(s[i]) * (1 + i % 2)
        t = t + p // 10 + p % 10
    return t

print(total("@1@"))
print(total("@2@"))""".replace("@1@", ID_OK).replace("@2@", ID_BAD)
FUNC_OUT = w_py.run(FUNC_SRC).split("\n")
assert FUNC_OUT == ["30", "31"]
assert sum(int(c) * (1 + i % 2) for i, c in enumerate(ID_OK)) == 48            # trap: no folding of two-digit products
assert 48 % 10 != 0
UNFOLD = sum(int(c) * (1 + i % 2) for i, c in enumerate(ID_OK))
assert not any(r[1] in "79" and r[2] == "2" for r in id_rows(ID_BAD))

# exam-style question (own, original)
EX_ID = "386254018"
EXAM_SRC = """def total(s):
    t = 0
    for i in range(len(s)):
        p = int(s[i]) * (2 - i % 2)
        t = t + p // 10 + p % 10
    return t

print(total("@1@"))""".replace("@1@", EX_ID)
EXAM_OUT = w_py.run(EXAM_SRC)
XROWS = id_rows(EX_ID, flip=True)
TRUE_SUM = id_rows(EX_ID)[-1][5]
UNF_TRUE = str(sum(int(c) * (1 + i % 2) for i, c in enumerate(EX_ID)))
UNF_FLIP = str(sum(int(c) * (2 - i % 2) for i, c in enumerate(EX_ID)))
assert EXAM_OUT == XROWS[-1][5] == "32" and TRUE_SUM == "43" and UNF_TRUE == "52" and UNF_FLIP == "59"
assert len({EXAM_OUT, TRUE_SUM, UNF_TRUE, UNF_FLIP}) == 4
assert not any(r[1] in "79" and r[2] == "2" for r in XROWS) and not any(r[1] in "79" and r[2] == "2" for r in id_rows(EX_ID))
EX_OPTS = [("t", TRUE_SUM), ("ok", EXAM_OUT), ("u", UNF_TRUE), ("f", UNF_FLIP)]


def panel_q(pfx, notes=None):
    return (w_py.stem("מה ידפיס הקוד?") + st.options(pfx, [(k, m(v)) for k, v in EX_OPTS], notes=notes or {}))


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחשב ביד את ספרת הביקורת של מספר זהות."),
    P("נפרק את הבדיקה לשלבים, נבנה טבלה, ונקבע אם המספר תקין."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">A02 · חשיבה אלגוריתמית</div><h1>ספרת הביקורת צעד אחר צעד</h1>'
         '<p>לחשב ביד את הסכום המשוקלל של מספר זהות ולקבוע אם הוא תקין.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("מספר זהות הוא תשע ספרות, והאחרונה בהן היא ספרת ביקורת."),
    P("הבדיקה מתפרקת לכמה תת-בעיות קטנות, וכל אחת קלה לבד. נעבור עליהן לפי הסדר."),
    P("קודם: כל ספרה מוכפלת במשקל. המשקלים הם אחת, שתיים, אחת, שתיים, לסירוגין.", do=show("i-c1")),
    P("שנית: אם המכפלה בת שתי ספרות, מחליפים אותה בסכום הספרות שלה.", do=show("i-c2")),
    P("שלישית: מחברים את כל התרומות.", do=show("i-c3")),
    P("ורביעית: המספר תקין אם ורק אם הסכום מתחלק בעשר.", do=show("i-c4")),
    P("זו הפשטה: הבדיקה לא מתעניינת בבעלים של המספר, רק בתשע הספרות שלו.", do=show("i-c5"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>משקל</b>: 1, 2, 1, 2, … , 1 משמאל לימין")
         + st.card("i-c2", "rule", "🔑 <b>קיפול</b>: מכפלה דו-ספרתית מוחלפת בסכום ספרותיה")
         + st.card("i-c3", "rule", "🔑 <b>סכום</b> של כל התרומות")
         + st.card("i-c4", "ex", "<b>בדיקה</b>: הסכום מתחלק ב-10?")
         + st.card("i-c5", "trap", "⚠️ הבדיקה רואה רק <b>תשע ספרות</b>, לא את האדם")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: ספרה אחת", [
    P("נתחיל מתרומה של ספרה אחת: הספרה חמש, במקום שמשקלו שתיים.",
      do=show("e1-code", "e1-tb", "e1-m0", "e1-r0", "e1-a0")),
    P("המשקל הוא שתיים.", do=hide("e1-m0", "e1-a0") + show("e1-m1", "e1-r1", "e1-a1")),
    P("המכפלה: חמש כפול שתיים, עשר. מכפלה בת שתי ספרות.",
      do=hide("e1-m1", "e1-a1") + show("e1-m2", "e1-r2", "e1-a2", "e1-c1")),
    P(f"לכן מחליפים אותה בסכום ספרותיה: {m('p // 10')} הוא אחת, {m('p % 10')} הוא אפס.",
      do=hide("e1-m2", "e1-a2") + show("e1-m3"),
      say="לכן מחליפים אותה בסכום ספרותיה: פִּי חילוק שלם עשר הוא ספרת העשרות, אחת. ופִּי שארית עשר היא ספרת האחדות, אפס."),
    P("הסכום הוא אחת, וזו התרומה של הספרה חמש. לא עשר.", do=show("e1-r3", "e1-a3", "e1-c2"), hold=0.4),
], stage='<div class="py-stack">' + f'<div id="e1-code" class="h">{w_py.code("e1", ONE_SRC, size=34)}</div>'
         + f'<div id="e1-tb" class="h">{w_py.table("e1t", ONE_NAMES, ONE_ROWS, size=30)}</div>' + '</div>',
   panel=st.card("e1-c1", "ex", "מכפלה של 10 ומעלה: <b>שתי ספרות</b>")
         + st.card("e1-c2", "rule", f"🔑 תרומה = {m('p // 10 + p % 10')}"))
ex1.stage = ex1.stage.replace('id="e1t-', 'id="e1-')

ex1b = Scene("ex1b", "דוגמה: מקרים", [
    P("נעטוף את החישוב בפונקציה קטנה: היא מקבלת ספרה ומשקל, ומחזירה תרומה.", do=show("f-code")),
    P("ספרה ארבע במשקל שתיים: שמונה. מכפלה בת ספרה אחת נשארת כמו שהיא.", do=show("f-r0", "f-c1")),
    P("ספרה שלוש במשקל אחת: שלוש.", do=show("f-r1")),
    P("ספרה אפס תורמת אפס, בכל משקל.", do=show("f-r2")),
    P("ספרה שש במשקל שתיים: שתים עשרה, ותרומה שלוש.", do=show("f-r3")),
    P("הנוסחה מתאימה לכל המקרים, כי מכפלה היא לכל היותר שמונה עשרה: תשע כפול שתיים.", do=show("f-c2"), hold=0.5),
], stage=f'<div id="f-code" class="h">{w_py.code("f", CASE_SRC, size=34)}</div>',
   panel=w_py.table("ft", ["contrib(d, w)", "result"], CASE_ROWS, size=30)
         + st.card("f-c1", "ex", "מכפלה בת ספרה אחת: <b>p // 10</b> הוא 0")
         + st.card("f-c2", "rule", "🔑 מכפלה ≤ 18, לכן שתי ספרות לכל היותר"))
ex1b.panel = ex1b.panel.replace('id="ft-', 'id="f-')

GROUPS = [(0, 2), (3, 5), (6, 8)]
ex2 = Scene("ex2", "דוגמה: מספר זהות", [
    P(f"הנה מספר זהות לדוגמה: {say_digits(ID_OK)}.", do=show("n-card"),
      say=f"הנה מספר זהות לדוגמה: {say_digits(ID_OK)}."),
    P("נבנה טבלה: לכל ספרה משקל, מכפלה, תרומה וסכום מצטבר.", do=show("n-tb")),
    P("שלוש הספרות הראשונות: שש, אפס וארבע. משקלים אחת, שתיים, אחת. התרומות שש, אפס וארבע.",
      do=show("n-r0", "n-r1", "n-r2", "n-a2")),
    P("הספרות הבאות: שתיים, שלוש ושמונה. שמונה כפול שתיים, שש עשרה, ותרומה שבע.",
      do=hide("n-a2") + show("n-r3", "n-r4", "n-r5", "n-a5")),
    P("והספרות האחרונות: אחת, חמש וארבע. חמש כפול שתיים, עשר, ותרומה אחת.",
      do=hide("n-a5") + show("n-r6", "n-r7", "n-r8", "n-a8")),
    P("סכום התרומות הוא שלושים. הוא מתחלק בעשר, ולכן המספר תקין.", do=show("n-c1"), hold=0.5),
], stage=w_py.table("nt", ["i", "digit", "w", "p", "c", "sum"], ROWS, size=26),
   panel=st.card("n-card", "ex", "<b>" + ID_OK + "</b>")
         + st.card("n-c1", "rule", "🔑 הסכום <b>30</b> מתחלק ב-10: המספר <b>תקין</b>"))
ex2.stage = f'<div id="n-tb" class="h">{ex2.stage}</div>'.replace('id="nt-', 'id="n-')

ex3 = Scene("ex3", "דוגמה: פונקציה", [
    P("עכשיו אותו חישוב בקוד. הלולאה עוברת על כל תשע הספרות.", do=show("g-code")),
    P(f"בכל סיבוב היא מחשבת מכפלה, והמשקל הוא {m('1 + i % 2')}.",
      say="בכל סיבוב היא מחשבת מכפלה, והמשקל הוא אחת ועוד אִי שארית שתיים.",
      do=show("g-m3")),
    P("במקום אפס המשקל אחת, במקום אחת שתיים, וכך הלאה."),
    P("את התרומה מוסיפים לסכום, ובסוף מחזירים אותו.", do=hide("g-m3") + show("g-m4")),
    P("בקריאה הראשונה מקבלים שלושים, בדיוק כמו בטבלה: המספר תקין.", do=hide("g-m4") + show("g-o1")),
    P("נשנה ספרה אחת: במקום ארבע, חמש. הסכום עולה באחת.", do=show("g-o2")),
    P("שלושים ואחת לא מתחלק בעשר, אז הבדיקה תופסת את הטעות.", do=show("g-c1")),
    P("ומה אם שוכחים לקפל? מקבלים ארבעים ושמונה, והמספר התקין נפסל בטעות.",
      do=show("g-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="g-code" class="h">{w_py.code("g", FUNC_SRC, size=26)}</div>'
         + w_py.out("g-o1", FUNC_OUT[0], size=30) + w_py.out("g-o2", FUNC_OUT[1], size=30) + '</div>',
   panel=st.card("g-c1", "rule", "🔑 טעות בספרה אחת משנה את הסכום, ולכן נתפסת")
         + st.card("g-c2", "trap", f"⚠️ בלי קיפול הסכום הוא {UNFOLD}, והמספר התקין נפסל"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("הפונקציה עוברת על ספרות של מספר זהות, מכפילה אותן במשקל, ומוסיפה תרומה לסכום."),
    P("שימו לב לשורה של המשקל: שתיים פחות אִי שארית שתיים.", do=show("x-x3"),
      say="שימו לב לשורה של המשקל: שתיים פחות אִי שארית שתיים."),
    P("כשאי הוא אפס המשקל שתיים, וכשהוא אחת המשקל אחת. זה בדיוק הפוך מהכלל.", do=show("x-t3")),
    P("הקוד מחשב את מה שכתוב בו, גם אם התכוונו למשהו אחר. אז נעקוב אחריו בטבלה.", hold=0.4),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("x", EXAM_SRC, size=30, tags={3: "משקל הפוך"})}</div>' + '</div>',
   panel=panel_q("q"))

exam2 = Scene("exam2", "שאלה בסגנון מבחן: פתרון", [
    P("נמלא את הטבלה עם המשקלים ההפוכים: שתיים, אחת, שתיים, אחת.", do=show("y-tb")),
    P("שלוש הספרות הראשונות: שלוש, שמונה ושש. התרומות שש, שמונה ושלוש.",
      do=show("y-r0", "y-r1", "y-r2", "y-a2")),
    P("הבאות: שתיים, חמש וארבע. התרומות שתיים, אחת וארבע.", do=hide("y-a2") + show("y-r3", "y-r4", "y-r5", "y-a5")),
    P("והאחרונות: אפס, אחת ושמונה. הסכום הסופי הוא שלושים ושתיים.",
      do=hide("y-a5") + show("y-r6", "y-r7", "y-r8", "y-a8")),
    P("אז הקוד מדפיס שלושים ושתיים.", do=show("r-ok-ok", "r-x-t", "r-x-u", "r-x-f")),
    P("ארבעים ושלוש הוא הסכום לפי הכלל, אבל זה לא מה שהקוד מחשב.", do=show("r-n-t")),
    P("והמלכודת: לעקוב אחרי הקוד שכתוב, לא אחרי הכלל שזוכרים.", do=show("y-c1"), hold=0.5),
], stage=f'<div id="y-tb" class="h">{w_py.table("yt", ["i", "digit", "w", "p", "c", "sum"], XROWS, size=26)}</div>'.replace('id="yt-', 'id="y-'),
   panel=panel_q("r", notes={"t": "הכלל, לא הקוד"}) + st.card("y-c1", "trap", "⚠️ עוקבים אחרי <b>הקוד</b>, לא אחרי הכלל"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כל ספרה מוכפלת במשקל, אחת ושתיים לסירוגין.", do=show("rc-1")),
    P("מכפלה בת שתי ספרות מוחלפת בסכום הספרות שלה.", do=show("rc-2")),
    P("מחברים את התרומות. המספר תקין אם הסכום מתחלק בעשר.", do=show("rc-3")),
    P("ובשאלות קוד: עוקבים אחרי מה שהקוד עושה בפועל, שורה אחר שורה. נתראה בשלב הבא.", do=show("rc-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("rc-1", "rule", "🔑 <b>משקל</b>: 1, 2, 1, 2, …")
         + st.card("rc-2", "rule", f"🔑 <b>קיפול</b>: {m('p // 10 + p % 10')}")
         + st.card("rc-3", "ex", "<b>סכום</b> מתחלק ב-10 = תקין")
         + st.card("rc-4", "trap", "⚠️ מעקב אחרי <b>הקוד</b>, לא אחרי הכלל")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex1b, ex2, ex3, exam, exam2, recap]
w_py.no_latin(SCENES)
VIDEO = Video("A02", "algo_repr", "ספרת הביקורת צעד אחר צעד", SCENES, bank={})
