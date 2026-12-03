# -*- coding: utf-8 -*-
"""A05 · ביטים, טווחים וחיבור בינארי — video script (build: tools/video/vid.py A05).

Source: courses/algo_repr/C05.js (goal: how many values fit in k bits, how many bits are needed, binary addition, hex).
No real exam bank: the exam scene is an original "שאלה בסגנון מבחן", bank={}.
Exam-style question (own): k = 1; while 2 ** k <= 64: k = k + 1; print(k); print(2 ** k - 1) -> 7 then 127. The distractors are
chosen so that no option shows the largest value of 5 or 6 bits (a quiz answer).
Avoided on purpose: every question of the eight algo_repr levels (C05: 5 bits, 6 bits, 300 musicians, 1011 + 0111, 1A; C04:
10110, 45, 100000; C03/C02 digits) and the lesson's own examples (8 bits = 256 / 255, 200 values, 0110 + 0011, 2F = 47).
The k-table uses k = 3, 4, 7, 10 only (never 5 or 6).
Worked examples (own): k bits -> 2 ** k values (k = 3, 4, 7, 10); how many bits for 90 values (the loop finds 7); the binary
addition 10110 + 1101 column by column with carries (= 100011); hex B4 = 180 = 1011 0100.
Every output and table row is produced by really running the code (w_py.run / check / expr).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
from w_algo_repr import say_digits

# ---------------------------------------------------------------- example 1: k bits
KS = [3, 4, 7, 10]
K_ROWS = [[str(k), w_py.expr(f"2 ** {k}"), w_py.expr(f"2 ** {k} - 1")] for k in KS]
assert K_ROWS == [["3", "8", "7"], ["4", "16", "15"], ["7", "128", "127"], ["10", "1024", "1023"]]
POW_SRC = "print(2 ** 7, 2 ** 7 - 1)"
POW_OUT = w_py.check(POW_SRC, "128 127")

# ---------------------------------------------------------------- example 2: how many bits for 90 values
NEED_SRC = """n = 90
k = 0
while 2 ** k < n:
    k = k + 1
print(k)"""
NEED_OUT = w_py.check(NEED_SRC, "7")
NEED_ROWS = [[str(k), str(2 ** k), str(2 ** k < 90)] for k in range(0, 8)]
assert NEED_ROWS[6][2] == "True" and NEED_ROWS[7][2] == "False" and NEED_ROWS[7][1] == "128" and NEED_ROWS[6][1] == "64"
assert w_py.check(NEED_SRC.replace("90", "1000"), "10")

# ---------------------------------------------------------------- example 3: binary addition 10110 + 1101
A_, B_ = "10110", "01101"
ADD_ROWS, carry, out_bits = [], 0, ""
for col in range(5):
    a, b = int(A_[4 - col]), int(B_[4 - col])
    tot = a + b + carry
    ADD_ROWS.append([str(col), str(a), str(b), str(carry), str(tot), str(tot % 2), str(tot // 2)])
    out_bits = str(tot % 2) + out_bits
    carry = tot // 2
out_bits = str(carry) + out_bits
assert out_bits == "100011" == bin(0b10110 + 0b1101)[2:] and 22 + 13 == 35 == int(out_bits, 2)
assert [r[6] for r in ADD_ROWS] == ["0", "0", "1", "1", "1"] and [r[5] for r in ADD_ROWS] == ["1", "1", "0", "0", "0"]
ADD_SRC = 'print(bin(int("10110", 2) + int("1101", 2))[2:])'
ADD_OUT = w_py.check(ADD_SRC, "100011")

# ---------------------------------------------------------------- example 4: hex
HEX_SRC = """print(int("B4", 16))
print(hex(180))
print(bin(180)[2:])"""
HEX_OUT = w_py.run(HEX_SRC).split("\n")
assert HEX_OUT == ["180", "0xb4", "10110100"] and 11 * 16 + 4 == 180
NIB_ROWS = [["1011", str(int("1011", 2)), "B"], ["0100", str(int("0100", 2)), "4"]]
assert int("B", 16) == 11 and "".join(r[0] for r in NIB_ROWS) == "10110100"

# ---------------------------------------------------------------- exam-style question (own)
EXAM_SRC = """k = 1
while 2 ** k <= 64:
    k = k + 1
print(k)
print(2 ** k - 1)"""
EXAM_OUT = w_py.run(EXAM_SRC).split("\n")
assert EXAM_OUT == ["7", "127"]
X_ROWS = [[str(k), str(2 ** k), str(2 ** k <= 64)] for k in range(1, 8)]
assert X_ROWS[5] == ["6", "64", "True"] and X_ROWS[6] == ["7", "128", "False"]
assert w_py.run(EXAM_SRC.replace("<=", "<")) == "6\n63"           # the near miss (not offered as an option)
EX_OPTS = [("a", ("7", "128")), ("ok", ("7", "127")), ("b", ("8", "255")), ("c", ("6", "127"))]
assert EX_OPTS[1][1] == tuple(EXAM_OUT) and len({v for _, v in EX_OPTS}) == 4
assert not any("63" in v for _, v in EX_OPTS)
OPTS = [(k, f"{m(a)} ואז {m(b)}") for k, (a, b) in EX_OPTS]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור כמה ערכים אפשר לשמור בכמה ביטים."),
    P("נחבר מספרים בינאריים, ונכיר את הבסיס הקסדצימלי."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">A05 · חשיבה אלגוריתמית</div><h1>ביטים, טווחים וחיבור בינארי</h1>'
         '<p>כמה ערכים נכנסים ב-k ביטים, כמה ביטים צריך, חיבור בבינארי והקסדצימלי.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("כל ביט מוסיף בחירה בין שתי אפשרויות, ולכן כל ביט נוסף מכפיל את מספר הערכים."),
    P("בקיי ביטים יש שתיים בחזקת קיי צירופים שונים.", do=show("i-c1"), say="בְּקֵיי ביטים יש שתיים בחזקת קֵיי צירופים שונים."),
    P("המספרים שאפשר לייצג הם מאפס עד שתיים בחזקת קיי פחות אחת.", do=show("i-c2"),
      say="המספרים שאפשר לייצג הם מאפס עד שתיים בחזקת קֵיי פחות אחת."),
    P("ואם נתונה כמות ערכים, מחפשים את הקיי הקטן ביותר שמספיק לה.", do=show("i-c3"),
      say="ואם נתונה כמות ערכים, מחפשים את הקֵיי הקטן ביותר שמספיק לה."),
    P("עוד שני כלים: חיבור בבינארי עם נשא, והקסדצימלי, שהוא קיצור לקבוצות של ארבעה ביטים.",
      do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>k</b> ביטים = <b>2<sup>k</sup></b> ערכים שונים")
         + st.card("i-c2", "rule", "🔑 הטווח: מ-0 עד <b>2<sup>k</sup> − 1</b>")
         + st.card("i-c3", "rule", "🔑 ל-n ערכים: ה-k הקטן ביותר עם <b>2<sup>k</sup> ≥ n</b>")
         + st.card("i-c4", "ex", "חיבור בינארי עם נשא · הקסדצימלי = ארבעה ביטים לספרה")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: כמה ערכים", [
    P("נתחיל בטבלה קטנה: לכל מספר ביטים, כמה ערכים יש וכמה הערך הגדול.", do=show("a-tb")),
    P("שלושה ביטים: שמונה ערכים, והגדול הוא שבע.", do=show("a-r0", "a-a0")),
    P("ארבעה ביטים: שישה עשר ערכים, והגדול הוא חמישה עשר.", do=hide("a-a0") + show("a-r1", "a-a1")),
    P("שבעה ביטים: מאה עשרים ושמונה ערכים, והגדול הוא מאה עשרים ושבע.", do=hide("a-a1") + show("a-r2", "a-a2")),
    P("עשרה ביטים: אלף עשרים וארבעה ערכים, והגדול הוא אלף עשרים ושלושה.", do=hide("a-a2") + show("a-r3", "a-a3")),
    P("הערך הגדול הוא תמיד אחד פחות ממספר הערכים, כי הספירה מתחילה באפס.", do=show("a-c1")),
    P("בפייתון: שתיים בחזקת שבע, ושתיים בחזקת שבע פחות אחת.", do=show("a-code", "a-o1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="a-tb" class="h">{w_py.table("at", ["k", "2 ** k", "2 ** k - 1"], K_ROWS, size=32)}</div>'
         + f'<div id="a-code" class="h">{w_py.code("ac", POW_SRC, size=32)}</div>' + w_py.out("a-o1", POW_OUT, size=32) + '</div>',
   panel=st.card("a-c1", "trap", "⚠️ הערך הגדול הוא <b>2<sup>k</sup> − 1</b>, לא 2<sup>k</sup>"))
ex1.stage = ex1.stage.replace('id="at-', 'id="a-')

ex2 = Scene("ex2", "דוגמה: כמה ביטים צריך", [
    P("כמה ביטים צריך כדי לתת לכל אחד מתשעים תלמידים קוד שונה?", do=show("b-code", "b-tb")),
    P("מתחילים מקיי אפס, ומגדילים אותו כל עוד שתיים בחזקת קיי קטן מתשעים.",
      do=show("b-m2"), say="מתחילים מקֵיי אפס, ומגדילים אותו כל עוד שתיים בחזקת קֵיי קטן מתשעים."),
    P("עד שישה ביטים יש רק שישים וארבעה ערכים. זה לא מספיק.", do=show("b-r0", "b-r1", "b-r2", "b-r3", "b-r4", "b-r5", "b-r6", "b-a6")),
    P("בשבעה ביטים יש מאה עשרים ושמונה. התנאי כבר לא מתקיים, והלולאה נעצרת.", do=hide("b-a6") + show("b-r7", "b-a7")),
    P("מדפיסים שבע. שבעה ביטים הם המינימום, ושישה לא מספיקים.", do=show("b-o1", "b-m4", "b-c1")),
    P("אותו קוד על אלף ערכים נותן עשרה ביטים: אלף עשרים וארבעה מספיק, וחמש מאות שתים עשרה לא.",
      do=show("b-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="b-code" class="h">{w_py.code("b", NEED_SRC, size=28)}</div>'
         + f'<div id="b-tb" class="h">{w_py.table("bt", ["k", "2 ** k", "2 ** k < n"], NEED_ROWS, size=24)}</div>'
         + w_py.out("b-o1", NEED_OUT, size=28) + '</div>',
   panel=st.card("b-c1", "rule", "🔑 ה-k הקטן ביותר עם <b>2<sup>k</sup> ≥ n</b>")
         + st.card("b-c2", "ex", f"1000 ערכים: <b>10</b> ביטים ({m('1024 >= 1000 > 512')})"))
ex2.stage = ex2.stage.replace('id="bt-', 'id="b-')

ex3 = Scene("ex3", "דוגמה: חיבור בינארי", [
    P("עכשיו חיבור בבינארי: אחת אפס אחת אחת אפס, ועוד אחת אחת אפס אחת.", do=show("c-card", "c-tb")),
    P("מחברים מימין לשמאל, כמו בעשרוני, עם נשא. העמודה הראשונה: אפס ועוד אחת, כותבים אחת.",
      do=show("c-r0", "c-a0")),
    P("עמודה שנייה: אחת ועוד אפס, גם כן אחת. עדיין אין נשא.", do=hide("c-a0") + show("c-r1", "c-a1")),
    P("עמודה שלישית: אחת ועוד אחת הם עשר בבינארי. כותבים אפס, ונושאים אחת.", do=hide("c-a1") + show("c-r2", "c-a2")),
    P("עמודה רביעית: אפס, ועוד אחת, ועוד הנשא אחת, שוב שתיים. אפס ונשא.", do=hide("c-a2") + show("c-r3", "c-a3")),
    P("העמודה האחרונה: אחת ועוד אפס ועוד נשא, שוב אפס ונשא. והנשא האחרון הופך לביט חדש.",
      do=hide("c-a3") + show("c-r4", "c-a4", "c-c1")),
    P("התוצאה: אחת אפס אפס אפס אחת אחת. בודקים בעשרוני: עשרים ושתיים ועוד שלוש עשרה, שלושים וחמש.",
      do=show("c-c2")),
    P("ופייתון מאשרת: ממירים, מחברים, וממירים בחזרה.", do=show("c-code", "c-o1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="c-tb" class="h">{w_py.table("ct", ["col", "a", "b", "in", "tot", "bit", "out"], ADD_ROWS, size=26)}</div>'
         + f'<div id="c-code" class="h">{w_py.code("cc", ADD_SRC, size=24)}</div>' + w_py.out("c-o1", ADD_OUT, size=26) + '</div>',
   panel=st.card("c-card", "ex", m("10110 + 1101"))
         + st.card("c-c1", "rule", f"🔑 {m('1 + 1 = 10')}: כותבים 0, נושאים 1")
         + st.card("c-c2", "ex", m("100011 = 22 + 13 = 35")))
ex3.stage = ex3.stage.replace('id="ct-', 'id="c-')

ex4 = Scene("ex4", "דוגמה: הקסדצימלי", [
    P("הקסדצימלי הוא בסיס שש עשרה. כל ספרה שלו שווה בדיוק ארבעה ביטים.", do=show("d-tb")),
    P("ספרות האותיות: איי עד אף הן עשר עד חמישה עשר. בי היא אחת עשרה.", do=show("d-r0"),
      say="הספרות עם האותיות: אֵיי עד אֶף הן עשר עד חמישה עשר. בִּי היא אחת עשרה."),
    P("הקבוצה הבאה, אפס אחת אפס אפס, היא ארבע.", do=show("d-r1")),
    P("לכן הבינארי אחת אפס אחת אחת אפס אחת אפס אפס כותבים בהקסדצימלי כבי ארבע.", do=show("d-c1"),
      say="לכן הבינארי אחת אפס אחת אחת אפס אחת אפס אפס כותבים בהקסדצימלי: בִּי, ארבע."),
    P("בעשרוני: אחת עשרה כפול שש עשרה, ועוד ארבע. מאה שמונים.", do=show("d-code", "d-o1")),
    P(f"{m('hex')} מחזירה מחרוזת עם אפס אקס, באותיות קטנות. ו-{m('bin')} נותנת את הביטים.",
      do=show("d-o2", "d-o3"),
      say="הֶקְס מחזירה מחרוזת עם אפס אִקְס, באותיות קטנות. ו בִּין נותנת את הביטים.", hold=0.5),
], stage='<div class="py-stack">' + f'<div id="d-tb" class="h">{w_py.table("dt", ["bits", "value", "hex"], NIB_ROWS, size=34)}</div>'
         + f'<div id="d-code" class="h">{w_py.code("dc", HEX_SRC, size=28)}</div>'
         + w_py.out("d-o1", HEX_OUT[0], size=28) + w_py.out("d-o2", HEX_OUT[1], size=28) + w_py.out("d-o3", HEX_OUT[2], size=28) + '</div>',
   panel=st.card("d-c1", "rule", f"🔑 {m('1011 0100 = B4 = 11 * 16 + 4 = 180')}"))
ex4.stage = ex4.stage.replace('id="dt-', 'id="d-')

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("הלולאה מגדילה את קיי כל עוד שתיים בחזקת קיי קטן או שווה לשישים וארבע.", do=show("x-m1"),
      say="הלולאה מגדילה את קֵיי כל עוד שתיים בחזקת קֵיי קטן או שווה לשישים וארבע."),
    P("שימו לב לסימן קטן או שווה. שישים וארבע עצמו עדיין נכנס ללולאה.", do=show("x-x1")),
    P("בשישה ביטים: שתיים בחזקת שש הוא בדיוק שישים וארבע, אז התנאי מתקיים והקיי גדל לשבע.", do=show("x-tb")),
    P("בשבעה: מאה עשרים ושמונה, גדול משישים וארבע. התנאי נכשל, והלולאה נגמרת.", do=show("x-r0", "x-r1", "x-r2", "x-r3", "x-r4", "x-r5", "x-r6", "x-a6", "x-o1")),
    P("מדפיסים שבע, ואחר כך שתיים בחזקת שבע פחות אחת: מאה עשרים ושבע.", do=show("x-o2")),
    P("התשובה: שבע, ואז מאה עשרים ושבע.", do=show("q-ok-ok", "q-x-a", "q-x-b", "q-x-c")),
    P("והמלכודת: קטן או שווה מול קטן. סימן אחד מזיז את התשובה בביט שלם.", do=show("x-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("x", EXAM_SRC, size=28)}</div>'
         + f'<div id="x-tb" class="h">{w_py.table("xt", ["k", "2 ** k", "2 ** k <= 64"], X_ROWS, size=22)}</div>'
         + '<div style="display:flex;gap:30px">' + w_py.out("x-o1", EXAM_OUT[0], size=28) + w_py.out("x-o2", EXAM_OUT[1], size=28) + '</div></div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS)
         + st.card("x-c1", "trap", f"⚠️ {m('<=')} מול {m('<')} משנה את ה-{m('k')} בביט אחד"))
exam.stage = exam.stage.replace('id="xt-', 'id="x-')

recap = Scene("recap", "סיכום", [
    P("לסיכום: קיי ביטים נותנים שתיים בחזקת קיי ערכים.", do=show("rc-1"), say="לסיכום: קֵיי ביטים נותנים שתיים בחזקת קֵיי ערכים."),
    P("הגדול שבהם הוא שתיים בחזקת קיי פחות אחת, כי מתחילים מאפס.", do=show("rc-2"),
      say="הגדול שבהם הוא שתיים בחזקת קֵיי פחות אחת, כי מתחילים מאפס."),
    P("לכמות נתונה של ערכים מחפשים את הקיי הקטן ביותר שמספיק.", do=show("rc-3"),
      say="לכמות נתונה של ערכים מחפשים את הקֵיי הקטן ביותר שמספיק."),
    P("בחיבור בינארי אחת ועוד אחת הם עשר: כותבים אפס ונושאים. נתראה בשלב הבא.", do=show("rc-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("rc-1", "rule", "🔑 <b>k</b> ביטים: <b>2<sup>k</sup></b> ערכים")
         + st.card("rc-2", "trap", "⚠️ הגדול: <b>2<sup>k</sup> − 1</b>")
         + st.card("rc-3", "rule", "🔑 ל-n ערכים: ה-k הקטן עם <b>2<sup>k</sup> ≥ n</b>")
         + st.card("rc-4", "ex", f"חיבור: {m('1 + 1 = 10')} · הקסדצימלי = 4 ביטים לספרה")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("A05", "algo_repr", "ביטים, טווחים וחיבור בינארי", SCENES, bank={})
