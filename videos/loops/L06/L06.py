# -*- coding: utf-8 -*-
"""L06 · for, range ומחרוזות — video script (build: tools/video/vid.py L06).

Source: courses/loops/C06.js (goal: unfold a range, also with a negative step, count its length, loop over a string,
compute slices). Syllabus week 6: for loop and range, going over strings.
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (w_py.stem), bank={}.
Exam-style question (own): s = "decoration"; for i in range(2, len(s), 3): t = s[i] + t; print(t, s[2:8:3]) -> "oac ca"
(two traps: the build order `s[i] + t` reverses, and the slice stop 8 is not included).
Avoided on purpose: every question of the eight loops levels (C06: range(1, 12, 4), range(8, 0, -3),
len(range(5)) / len(range(2, 9, 2)) / len(range(4, 1)), the "loops" slices, "mississippi" count, "abcd" with
range(len(s) - 1, -1, -2)) and the lesson's own examples ("python" slices, "abc" reversed, range(5), range(2, 6),
range(2, 11, 3), range(5, 0, -2)); also the bank's range(10, 0, -2), range(3, 3), range(0, 10, 4), "python"[::-1].
Worked examples (own): for i in range(3, 8) with squares; a table of range(4), range(3, 8), range(0, 20, 5),
range(9, 2, -3), range(6, 6), range(2, 9, -1) with the real length; counting "a" in "banana"; building "pots" from "stop"
with `ch + r`; slices of "computer" on an index strip.
Every output, list and trace row below comes from really running the code (w_py.run / expr / trace_table).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_loops as wl
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
FOR_SRC = """for i in range(3, 8):
    print(i * i)"""
FOR_OUT = w_py.check(FOR_SRC, "9\n16\n25\n36\n49").split("\n")
FOR_AFTER = wl.snaps(FOR_SRC, ["i"], 2)
assert [s["i"] for s in FOR_AFTER] == ["3", "4", "5", "6", "7"]
FOR_ROWS = [[s["i"], str(int(s["i"]) ** 2)] for s in FOR_AFTER]
assert [r[1] for r in FOR_ROWS] == FOR_OUT

RANGES = ["range(4)", "range(3, 8)", "range(0, 20, 5)", "range(9, 2, -3)", "range(6, 6)", "range(2, 9, -1)"]
RANGE_ROWS = []
for r in RANGES:
    vals = w_py.run(f"print(*{r})") if w_py.run(f"print(len({r}))") != "0" else "(empty)"
    RANGE_ROWS.append([r, vals, w_py.run(f"print(len({r}))")])
assert RANGE_ROWS == [["range(4)", "0 1 2 3", "4"], ["range(3, 8)", "3 4 5 6 7", "5"], ["range(0, 20, 5)", "0 5 10 15", "4"],
                      ["range(9, 2, -3)", "9 6 3", "3"], ["range(6, 6)", "(empty)", "0"], ["range(2, 9, -1)", "(empty)", "0"]]

COUNT_SRC = """word = "banana"
count = 0
for ch in word:
    if ch == "a":
        count += 1
print(count)"""
w_py.check(COUNT_SRC, "3")
# one row per character (also the ones that do not match): the state after the `if` block of each round
CNT_STATES = []
_t = w_py.trace_table(COUNT_SRC, ["ch", "count"])
for k, (ln, st_) in enumerate(_t):
    if ln == 3:                                    # the for line has just bound ch
        CNT_STATES.append(st_)
CNT_STATES = CNT_STATES[:len("banana")]          # (the for line also runs once more when the string is exhausted)
CNT_ROWS = []
cnt = 0
for s_ in CNT_STATES:
    if s_["ch"] == "'a'":
        cnt += 1
    CNT_ROWS.append([s_["ch"], str(s_["ch"] == "'a'"), str(cnt)])
assert [r[0] for r in CNT_ROWS] == ["'b'", "'a'", "'n'", "'a'", "'n'", "'a'"] and CNT_ROWS[-1][2] == "3"

REV_SRC = """r = ""
for ch in "stop":
    r = ch + r
print(r)"""
w_py.check(REV_SRC, "pots")
REV_AFTER = wl.snaps(REV_SRC, ["ch", "r"], 3)
assert [(s["ch"], s["r"]) for s in REV_AFTER] == [("'s'", "'s'"), ("'t'", "'ts'"), ("'o'", "'ots'"), ("'p'", "'pots'")]
REV_ROWS = [[s["ch"], s["r"]] for s in REV_AFTER]

WORD = "computer"
SLICES = ["s[2:5]", "s[:3]", "s[-3:]", "s[::2]", "s[5:2:-1]", "s[::-1]"]
SLICE_ROWS = [[e, w_py.run(f's = "{WORD}"\nprint({e})')] for e in SLICES]
assert SLICE_ROWS == [["s[2:5]", "mpu"], ["s[:3]", "com"], ["s[-3:]", "ter"], ["s[::2]", "cmue"], ["s[5:2:-1]", "tup"],
                      ["s[::-1]", "retupmoc"]]
STRIP_HEAD = [str(k) for k in range(len(WORD))]
STRIP_ROW = list(WORD)

# exam-style question (own, original)
EXAM_SRC = """s = "decoration"
t = ""
for i in range(2, len(s), 3):
    t = s[i] + t
print(t, s[2:8:3])"""
EXAM_OUT = w_py.check(EXAM_SRC, "oac ca")
assert list(range(2, len("decoration"), 3)) == [2, 5, 8] and "decoration"[2] == "c" and "decoration"[5] == "a" and "decoration"[8] == "o"
EX_AFTER = wl.snaps(EXAM_SRC, ["i", "t"], 4)
assert [(s["i"], s["t"]) for s in EX_AFTER] == [("2", "'c'"), ("5", "'ac'"), ("8", "'oac'")]
EX_ROWS = [[s["i"], f"s[{s['i']}]", s["t"]] for s in EX_AFTER]
assert "decoration"[2:8:3] == "ca" and "decoration"[2:9:3] == "cao"
OPTS = [("ca", m("cao ca")), ("incl", m("oac cao")), ("ok", m(EXAM_OUT)), ("both", m("cao cao"))]
assert w_py.run(EXAM_SRC.replace("s[i] + t", "t + s[i]")) == "cao ca"
assert w_py.run(EXAM_SRC.replace("s[2:8:3]", "s[2:9:3]")) == "oac cao"
assert w_py.run(EXAM_SRC.replace("s[i] + t", "t + s[i]").replace("s[2:8:3]", "s[2:9:3]")) == "cao cao"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד על לולאת for ועל range, גם עם צעד שלילי."),
    P("נעבור על מחרוזת בלולאה, ונחשב חיתוכים."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">L06 · תנאים ולולאות</div><h1>for, range ומחרוזות</h1>'
         '<p>לפרוש range, גם עם צעד שלילי, לספור את אורכו, לעבור על מחרוזת בלולאה ולחשב חיתוכים.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("כשיודעים מראש על מה לעבור, לא צריך while. לולאת for עוברת על איברים, אחד אחד."),
    P("range מייצר מספרים. ההתחלה כלולה, והסוף לא כלול.", do=show("i-c1")),
    P("אפשר להוסיף צעד, וגם צעד שלילי כדי לספור אחורה.", do=show("i-c2")),
    P("ואפשר לעבור גם על מחרוזת: בכל סיבוב מקבלים תו אחד.", do=show("i-c3")),
    P("וחיתוך של מחרוזת לוקח חלק ממנה, לפי אינדקסים.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 {m('range(a, b)')}: מ-a ועד <b>לפני</b> b")
         + st.card("i-c2", "rule", f"🔑 {m('range(a, b, k)')}: צעד k, גם שלילי")
         + st.card("i-c3", "plain", f"{m('for ch in s')}: בכל סיבוב תו אחד")
         + st.card("i-c4", "ex", f"חיתוך: {m('s[a:b:k]')}")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: for ו-range", [
    P("נדפיס את הריבועים של המספרים משלוש עד שבע. ההתחלה שלוש, והסוף שמונה.", do=show("e1-code", "e1-m0")),
    P("הסוף לא כלול, ולכן כדי להגיע לשבע כותבים שמונה.", do=show("e1-c1")),
    P("הסיבוב הראשון: איי הוא שלוש, ומדפיסים תשע.", do=show("e1-m1") + wl.step("e1t", 0) + show("e1-o1")),
    P("איי ארבע: שש עשרה. איי חמש: עשרים וחמש.", do=wl.step("e1t", 1) + show("e1t-r2", "e1-o2", "e1-o3") + hide("e1t-a1") + show("e1t-a2")),
    P("איי שש: שלושים ושש. איי שבע: ארבעים ותשע.", do=hide("e1t-a2") + show("e1t-r3", "e1t-r4", "e1t-a4", "e1-o4", "e1-o5")),
    P("אחרי שבע אין עוד איברים, והלולאה נגמרת מעצמה. אין תנאי ואין עדכון: range דואג לזה.", do=show("e1-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e1-code" class="h">{w_py.code("e1", FOR_SRC, size=32)}</div>'
         + w_py.table("e1t", ["i", "i * i"], FOR_ROWS, size=26)
         + '<div style="display:flex;gap:12px">' + "".join(w_py.out(f"e1-o{k + 1}", FOR_OUT[k], size=26) for k in range(5)) + '</div></div>',
   panel=st.card("e1-c1", "trap", "⚠️ הסוף <b>לא כלול</b>: range(3, 8) נגמר ב-7")
         + st.card("e1-c2", "rule", "🔑 ב-for אין צורך לעדכן את המשתנה בעצמנו"))

ex2 = Scene("ex2", "דוגמה: סוגי range", [
    P("בואו נפרוש כמה range. הראשון עם מספר אחד: ארבע. הוא מתחיל באפס, ויש בו ארבעה איברים.", do=show("e2t-r0", "e2-c0")),
    P("אחר כך שלוש עד שמונה: שלוש, ארבע, חמש, שש, שבע. חמישה איברים.", do=show("e2t-r1")),
    P("עם צעד חמש: מאפס עד עשרים: אפס, חמש, עשר, חמש עשרה. עשרים כבר לא כלול.", do=show("e2t-r2")),
    P("צעד שלילי סופר אחורה: מתשע ועד לפני שתיים, בקפיצות של שלוש: תשע, שש, שלוש.", do=show("e2t-r3", "e2-c1")),
    P("כשההתחלה והסוף שווים, ה-range ריק. בלי איברים, אפס סיבובים.", do=show("e2t-r4")),
    P("וגם כשהכיוון לא מתאים לצעד: מ-2 ל-9 עם צעד שלילי הוא ריק.", do=show("e2t-r5", "e2-c2"), hold=0.5),
], stage=w_py.table("e2t", ["range", "values", "len"], RANGE_ROWS, size=28),
   panel=st.card("e2-c0", "rule", "🔑 מתחילים ב<b>התחלה</b>, מוסיפים את הצעד, עוצרים <b>לפני</b> הסוף")
         + st.card("e2-c1", "ex", "צעד שלילי: ההתחלה צריכה להיות <b>גדולה</b> מהסוף")
         + st.card("e2-c2", "trap", "⚠️ כיוון לא מתאים: range <b>ריק</b>, ולא שגיאה"))

ex3 = Scene("ex3", "דוגמה: מחרוזות בלולאה", [
    P("עכשיו מחרוזת. נספור כמה פעמים מופיעה האות a במילה banana.", do=show("e3-code1"),
      say="עכשיו מחרוזת. נספור כמה פעמים מופיעה האות אֵיי במילה בננה."),
    P("בכל סיבוב ch הוא תו אחד, ובודקים אם הוא a.", do=show("e3-m2", "e3-m3"),
      say="בכל סיבוב סִי אֵייץ' הוא תו אחד, ובודקים אם הוא אֵיי."),
    P("התווים הם b, a, n, a, n, a. שישה תווים, ולכן שישה סיבובים.", do=show("e3ta-r0", "e3ta-r1", "e3ta-r2", "e3ta-r3", "e3ta-r4", "e3ta-r5"),
      say="התווים הם בִּי, אֵיי, אֶן, אֵיי, אֶן, אֵיי. שישה תווים, ולכן שישה סיבובים."),
    P("רק בשלושה מהם התו הוא a, ולכן המונה נגמר בשלוש.", do=show("e3-o1", "e3-c1"),
      say="רק בשלושה מהם התו הוא אֵיי, ולכן המונה נגמר בשלוש."),
    P("עכשיו בנייה: נהפוך את stop. מתחילים ממחרוזת ריקה, ובכל סיבוב מדביקים את התו לפני מה שנבנה.",
      do=hide("e3-code1", "e3ta", "e3-o1", "e3-c1") + show("e3-code2"), say="עכשיו בנייה: נהפוך את המילה סטופ. מתחילים ממחרוזת ריקה, ובכל סיבוב מדביקים את התו לפני מה שנבנה."),
    P("ס, אחר כך ט לפניו, אחר כך o לפניהם, ואז p. יוצא pots.", do=show("e3tb-r0", "e3tb-r1", "e3tb-r2", "e3tb-r3", "e3-o2"),
      say="האות אֶס, אחר כך טִי לפניה, אחר כך או לפניהן, ואז פִּי. יוצא פּוֹטְס."),
    P("אם היינו כותבים r ועוד ch, התו היה מתווסף בסוף, והמילה לא הייתה הפוכה.", do=show("e3-c2"), hold=0.5,
      say="אם היינו כותבים אָר ועוד סִי אֵייץ', התו היה מתווסף בסוף, והמילה לא הייתה הפוכה."),
], stage='<div class="py-stack"><div class="swap" style="--swap-h:295px;width:560px">'
         + f'<div id="e3-code1" class="h">{w_py.code("e3", COUNT_SRC, size=28)}</div>'
         + f'<div id="e3-code2" class="h">{w_py.code("e3b", REV_SRC, size=28)}</div></div>'
         + '<div class="swap" style="--swap-h:70px;width:200px"><div id="e3-o1" class="h">' + w_py.out("e3o1", "3", hidden=False, size=26)
         + '</div><div id="e3-o2" class="h">' + w_py.out("e3o2", "pots", hidden=False, size=26) + '</div></div></div>',
   panel='<div class="swap" style="--swap-h:380px;width:600px">'
         + '<div id="e3ta" class="h">' + w_py.table("e3ta", ["ch", "ch == a", "count"], CNT_ROWS, size=26) + '</div>'
         + '<div id="e3tb" class="h">' + w_py.table("e3tb", ["ch", "r"], REV_ROWS, size=26) + '</div></div>'
         + st.card("e3-c1", "rule", "🔑 for עובר על <b>כל</b> תו, גם על חזרות")
         + st.card("e3-c2", "trap", "⚠️ <b>ch + r</b> הופך; <b>r + ch</b> מעתיק"))
ex3.panel = ex3.panel.replace('<div id="e3ta" class="h">', '<div id="e3ta-box" class="h">').replace('<div id="e3tb" class="h">', '<div id="e3tb-box" class="h">')
ex3.phrases[2].do = [("show", "e3ta-box")] + ex3.phrases[2].do
ex3.phrases[4].do = [("hide", "e3ta-box"), ("show", "e3tb-box")] + [d for d in ex3.phrases[4].do if d[1] not in ("e3ta",)]

ex4 = Scene("ex4", "דוגמה: חיתוך", [
    P("חיתוך לוקח חלק ממחרוזת. נסתכל על המילה computer, ועל האינדקס של כל תו.", do=show("e4-strip"),
      say="חיתוך לוקח חלק ממחרוזת. נסתכל על המילה קומפיוטר, ועל האינדקס של כל תו."),
    P("מתחילים לספור מאפס. התו האחרון הוא אינדקס שבע, ואפשר גם לקרוא לו מינוס אחת.", do=show("e4-c0")),
    P("חיתוך מאינדקס שתיים עד חמש: mpu. אינדקס חמש עצמו לא נכלל.", do=show("e4t-r0", "e4-c1"),
      say="חיתוך מאינדקס שתיים עד חמש נותן את האותיות אֶם, פִּי, יוּ. אינדקס חמש עצמו לא נכלל."),
    P("בלי התחלה לוקחים מההתחלה: שלושת התווים הראשונים. בלי סוף לוקחים עד הסוף: שלושת האחרונים.", do=show("e4t-r1", "e4t-r2")),
    P("עם צעד שתיים לוקחים כל תו שני: c, m, u, e.", do=show("e4t-r3"),
      say="עם צעד שתיים לוקחים כל תו שני: סִי, אֶם, יוּ, אִי."),
    P("עם צעד שלילי הולכים אחורה. מחמש ועד לפני שתיים, אחורה: tup.", do=show("e4t-r4", "e4-c2"),
      say="עם צעד שלילי הולכים אחורה. מחמש ועד לפני שתיים, אחורה: טִי, יוּ, פִּי."),
    P("וצעד מינוס אחת בלי התחלה וסוף הופך את כל המחרוזת.", do=show("e4t-r5"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e4-strip" class="h">{w_py.table("e4s", STRIP_HEAD, [STRIP_ROW], size=30, hidden=False)}</div></div>',
   panel=w_py.table("e4t", ["slice", "result"], SLICE_ROWS, size=26)
         + st.card("e4-c0", "plain", "אינדקס אחרון: <b>-1</b>")
         + st.card("e4-c1", "rule", f"🔑 {m('s[a:b]')}: כולל את a, <b>לא</b> את b")
         + st.card("e4-c2", "ex", "צעד שלילי: הולכים אחורה, ועוצרים לפני הסוף"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("יש כאן שני חלקים: לולאה שבונה מחרוזת, וחיתוך. נתחיל ב-range.", do=show("xc-m2")),
    P("אורך המילה עשר. range מ-2 עד 10 בצעד שלוש: שתיים, חמש, שמונה."),
    P("התו באינדקס שתיים הוא c, ומדביקים אותו לפני מה שנבנה. אחר כך a לפניו: ac.", do=hide("xc-m2") + show("xc-m3") + wl.step("xt", 0) + show("xt-r1") + hide("xt-a0") + show("xt-a1"),
      say="התו באינדקס שתיים הוא סִי, ומדביקים אותו לפני מה שנבנה. אחר כך אֵיי לפניו: אֵיי סִי."),
    P("ובסוף o לפניהם: oac. שמונה האחרון נכנס, כי עשר לא כלול.", do=wl.step("xt", 2) + show("x-o1"),
      say="ובסוף או לפניהן: או אֵיי סִי. שמונה האחרון נכנס, כי עשר לא כלול."),
    P("עכשיו החיתוך: מאינדקס שתיים עד שמונה בצעד שלוש: שתיים וחמש. שמונה לא נכלל, ולכן ca.", do=hide("xc-m3") + show("xc-m4"),
      say="עכשיו החיתוך: מאינדקס שתיים עד שמונה בצעד שלוש: שתיים וחמש. שמונה לא נכלל, ולכן סִי אֵיי."),
    P("אז התשובה: oac ca.", do=show("q-ok-ok", "q-x-ca", "q-x-incl", "q-x-both"), hold=0.3,
      say="אז התשובה: או אֵיי סִי, ואחר כך סִי אֵיי."),
    P("והמלכודות: סדר ההדבקה הופך את המילה, והסוף של החיתוך לא כלול.", do=show("q-n-ca", "q-n-incl", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=28)}</div>'
         + w_py.table("xt", ["i", "s[i]", "t"], EX_ROWS, size=26) + w_py.out("x-o1", EXAM_OUT, size=28) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"ca": "מלכודת", "incl": "מלכודת"})
         + st.card("x-c2", "rule", "🔑 סדר הבנייה, ו-<b>סוף לא כלול</b>"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: for עוברת על איברים, ו-range נותן מספרים. ההתחלה כלולה והסוף לא.", do=show("r-1")),
    P("צעד שלילי סופר אחורה וצריך התחלה גדולה מהסוף. כיוון לא מתאים נותן range ריק.", do=show("r-2")),
    P("על מחרוזת עוברים תו אחר תו, ובבנייה סדר ההדבקה קובע אם יוצא הפוך או זהה.", do=show("r-3")),
    P("וחיתוך כולל את ההתחלה ולא את הסוף. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 range: ההתחלה <b>כלולה</b>, הסוף <b>לא</b>")
         + st.card("r-2", "ex", "צעד שלילי: התחלה גדולה מהסוף, אחרת ריק")
         + st.card("r-3", "ex", f"{m('ch + r')} הופך, {m('r + ch')} מעתיק")
         + st.card("r-4", "trap", f"⚠️ {m('s[a:b]')}: b לא נכלל")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
wl.plain_subs(SCENES)
w_py.no_latin(SCENES)
VIDEO = Video("L06", "loops", "for, range ומחרוזות", SCENES, bank={})
