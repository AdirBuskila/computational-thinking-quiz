# -*- coding: utf-8 -*-
"""L07 · שמורות, מקרי קצה וחלון מחליק — video script (build: tools/video/vid.py L07).

Source: courses/loops/C07.js (goal: state what a loop guarantees in every round, check edge cases, write and fix a sliding
window). Syllabus week 6: formulating a simple invariant, edge cases, the sliding window illustration.
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (w_py.stem), bank={}.
Exam-style question (own): d = "2130312", k = 3, count the windows whose digit sum is 6 with a for over
range(len(d) - k + 1) -> 3 (the last window is a match: dropping the "+ 1" gives 2; 5 is the number of windows).
Avoided on purpose: every question of the eight loops levels (C07: the "2718" invariant, the i / range(i + 1, 5) nested
count, "abcab" windows, the single-letter "x" with range(1, len(s)), "5208391" with k = 3, the "4193" window bug) and the
lesson's own examples ("31415" invariant, "3172" windows with k = 2); also the bank's "3172946" and window sums by slices.
Worked examples (own): the running maximum of the digits of "40719" with the invariant checked in every round; the edge
cases of top(s) (empty, one character, all equal, answer first, answer last) incl. the IndexError of the first version;
nested loops with an inner range(i, 4); the window update total + int(d[i]) - int(d[i - k]) on "382941" with k = 3.
Every output, trace row and invariant check below comes from really running the code.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_loops as wl
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
MAX_SRC = """s = "40719"
best = 0
for i in range(len(s)):
    if int(s[i]) > best:
        best = int(s[i])
print(best)"""
w_py.check(MAX_SRC, "9")
MAX_START = wl.round_starts(MAX_SRC, ["i", "best"], 3)
assert [(x["i"], x["best"]) for x in MAX_START] == [("0", "0"), ("1", "4"), ("2", "4"), ("3", "7"), ("4", "7")]
SS = "40719"
for x in MAX_START:                                    # the invariant, really checked: best = largest digit of s[:i] (0 if empty)
    i = int(x["i"])
    assert int(x["best"]) == max([int(c) for c in SS[:i]], default=0)
MAX_ROWS = [[x["i"], '"' + SS[:int(x["i"])] + '"', x["best"]] for x in MAX_START]
MAX_ROWS.append(["end", '"40719"', "9"])
assert MAX_ROWS[0][1] == '""' and MAX_ROWS[-2][1] == '"4071"'

TOP_BAD = """def top(s):
    best = s[0]
    for ch in s:
        if ch > best:
            best = ch
    return best"""
TOP_FIX = """def top(s):
    if s == "":
        return None
    best = s[0]
    for ch in s:
        if ch > best:
            best = ch
    return best"""
EDGE_IN = ["", "7", "3333", "9051", "0159"]
EDGE_BAD = [w_py.run(TOP_BAD + f'\nprint(top("{v}"))') for v in EDGE_IN]
EDGE_FIX = [w_py.run(TOP_FIX + f'\nprint(top("{v}"))') for v in EDGE_IN]
assert EDGE_BAD == ["EXC:IndexError", "7", "3", "9", "9"] and EDGE_FIX == ["None", "7", "3", "9", "9"]
EDGE_ROWS = [[f'"{v}"', b.replace("EXC:", ""), f] for v, b, f in zip(EDGE_IN, EDGE_BAD, EDGE_FIX)]
EDGE_WHY = ["ריקה", "תו אחד", "הכול זהה", "התשובה בהתחלה", "התשובה בסוף"]

NEST_SRC = """count = 0
for i in range(3):
    for j in range(i, 4):
        count += 1
print(count)"""
w_py.check(NEST_SRC, "9")
NEST_ROWS = [[str(i), f"range({i}, 4)", str(len(range(i, 4)))] for i in range(3)]
assert [r[2] for r in NEST_ROWS] == ["4", "3", "2"] and 4 + 3 + 2 == 9
NEST_TOTAL = [4, 7, 9]

WIN_SRC = """d = "382941"
k = 3
total = int(d[0]) + int(d[1]) + int(d[2])
best = total
for i in range(k, len(d)):
    total = total + int(d[i]) - int(d[i - k])
    if total > best:
        best = total
print(best)"""
w_py.check(WIN_SRC, "19")
WIN_START = wl.round_starts(WIN_SRC, ["i", "total", "best"], 5)
WIN_END = wl.round_ends(WIN_SRC, ["i", "total", "best"], 5)
D = "382941"
assert [x["i"] for x in WIN_START] == ["3", "4", "5"]
assert [e["total"] for e in WIN_END] == ["19", "15", "14"] and WIN_END[-1]["best"] == "19"
assert [sum(int(c) for c in D[j:j + 3]) for j in range(len(D) - 3 + 1)] == [13, 19, 15, 14]       # the 4 windows, recomputed
assert len(D) - 3 + 1 == 4
WIN_ROWS = [["–", "382", "–", "–", "13"]]
for x, e in zip(WIN_START, WIN_END):
    i = int(x["i"])
    WIN_ROWS.append([str(i), D[i - 2:i + 1], D[i], D[i - 3], e["total"]])
assert WIN_ROWS[1][1:] == ["829", "9", "3", "19"] and WIN_ROWS[2][1:] == ["294", "4", "8", "15"] and WIN_ROWS[3][1:] == ["941", "1", "2", "14"]

# exam-style question (own, original)
EXAM_SRC = """d = "2130312"
k = 3
count = 0
for i in range(len(d) - k + 1):
    if int(d[i]) + int(d[i + 1]) + int(d[i + 2]) == 6:
        count += 1
print(count)"""
EXAM_OUT = w_py.check(EXAM_SRC, "3")
ED = "2130312"
EX_WIN = [(ED[i:i + 3], sum(int(c) for c in ED[i:i + 3])) for i in range(len(ED) - 3 + 1)]
assert EX_WIN == [("213", 6), ("130", 4), ("303", 6), ("031", 4), ("312", 6)]
EX_ROWS = [[str(i), w, str(t), str(t == 6)] for i, (w, t) in enumerate(EX_WIN)]
assert w_py.run(EXAM_SRC.replace("len(d) - k + 1", "len(d) - k")) == "2"
assert len(EX_WIN) == 5
OPTS = [("two", m("2")), ("four", m("4")), ("ok", m(EXAM_OUT)), ("five", m("5"))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לנסח מה לולאה מבטיחה בכל סיבוב."),
    P("נבדוק מקרי קצה, ונכתוב לולאת חלון מחליק."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">L07 · תנאים ולולאות</div><h1>שמורות, מקרי קצה וחלון מחליק</h1>'
         '<p>לנסח מה לולאה מבטיחה בכל סיבוב, לבדוק מקרי קצה, ולכתוב ולתקן לולאת חלון מחליק.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("איך יודעים שלולאה עושה את מה שרצינו? מנסחים משפט שנכון בתחילת כל סיבוב."),
    P("זו שמורה. אם היא נכונה בהתחלה, וכל סיבוב שומר עליה, היא נכונה גם בסוף.", do=show("i-c1")),
    P("אחר כך בודקים מקרי קצה: מחרוזת ריקה, תו אחד, הכול זהה, והתשובה בהתחלה או בסוף.", do=show("i-c2")),
    P("ולבסוף חלון מחליק: במקום לחשב כל חלון מחדש, מזיזים אותו, ושומרים רק מה שנכנס ומה שיצא.", do=show("i-c3"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>שמורה</b>: טענה שנכונה בתחילת כל סיבוב")
         + st.card("i-c2", "trap", "⚠️ <b>מקרי קצה</b>: ריק, תו אחד, הכול זהה, תשובה בקצה")
         + st.card("i-c3", "ex", "<b>חלון מחליק</b>: נכנס אחד, יוצא אחד")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: שמורה", [
    P("הלולאה הזאת מוצאת את הספרה הגדולה ביותר במחרוזת ארבע אפס שבע אחת תשע.", do=show("e1-code")),
    P("השמורה: בתחילת הסיבוב עם i, המשתנה best הוא הספרה הגדולה ביותר בתוך החלק s עד i, לא כולל i.",
      do=show("e1-c1"), say="השמורה: בתחילת הסיבוב עם אִי, המשתנה בֶּסְט הוא הספרה הגדולה ביותר בחלק הראשון של המחרוזת, עד אִי, לא כולל אִי."),
    P("בהתחלה, i הוא אפס והחלק ריק. הגדולה ביותר בקבוצה ריקה היא אפס, וזה בדיוק best. השמורה נכונה.", do=wl.step("e1t", 0),
      say="בהתחלה, אִי הוא אפס והחלק ריק. הגדולה ביותר בקבוצה ריקה היא אפס, וזה בדיוק בֶּסְט. השמורה נכונה."),
    P("בסיבוב עם i אחד החלק הוא הספרה ארבע, ו-best הוא ארבע. אחרי כן אפס, ו-best נשאר ארבע.", do=wl.step("e1t", 1) + show("e1t-r2") + hide("e1t-a1") + show("e1t-a2"),
      say="בסיבוב עם אִי אחד החלק הוא הספרה ארבע, ובֶּסְט הוא ארבע. אחרי כן אפס, ובֶּסְט נשאר ארבע."),
    P("בסיבוב הרביעי, החלק הוא ארבע, אפס, שבע, ו-best הוא שבע. כל סיבוב משאיר את השמורה נכונה.", do=wl.step("e1t", 3) + show("e1t-r4") + hide("e1t-a3") + show("e1t-a4"),
      say="בסיבוב הרביעי, החלק הוא ארבע, אפס, שבע, ובֶּסְט הוא שבע. כל סיבוב משאיר את השמורה נכונה."),
    P("בסוף, החלק הוא כל המחרוזת, ולכן best הוא הגדולה ביותר בכולה: תשע.", do=wl.step("e1t", 5) + show("e1-o1", "e1-c2"), hold=0.5,
      say="בסוף, החלק הוא כל המחרוזת, ולכן בֶּסְט הוא הגדולה ביותר בכולה: תשע."),
], stage='<div class="py-stack">' + f'<div id="e1-code" class="h">{w_py.code("e1", MAX_SRC, size=28)}</div>'
         + w_py.table("e1t", ["i", "s[:i]", "best"], MAX_ROWS, size=26) + w_py.out("e1-o1", "9", size=28) + '</div>',
   panel=st.card("e1-c1", "ex", "<b>השמורה</b>: best = הגדולה ביותר ב-s[:i]")
         + st.card("e1-c2", "rule", "🔑 נכונה בהתחלה + כל סיבוב שומר עליה = נכונה בסוף"))

ex2 = Scene("ex2", "דוגמה: מקרי קצה", [
    P("עכשיו פונקציה שמחזירה את התו הגדול ביותר, ובודקים אותה על מקרי קצה.", do=show("e2-code1")),
    P("הראשון: מחרוזת ריקה. אין תו באינדקס אפס, ולכן הפונקציה נופלת עם IndexError.", do=show("e2-x1", "e2t-r0", "e2-c1"),
      say="הראשון: מחרוזת ריקה. אין תו באינדקס אפס, ולכן הפונקציה נופלת עם אִינְדֶקְס אֶרוֹר."),
    P("תו אחד: הפונקציה מחזירה אותו. הכול זהה: שלוש. התשובה בהתחלה: תשע. התשובה בסוף: גם תשע.",
      do=show("e2t-r1", "e2t-r2", "e2t-r3", "e2t-r4")),
    P("רק המקרה הריק נכשל. נתקן עם בדיקה בהתחלה, ונחזיר None.", do=hide("e2-code1", "e2-x1") + show("e2-code2", "e2b-m1"),
      say="רק המקרה הריק נכשל. נתקן עם בדיקה בהתחלה, ונחזיר נוֹן."),
    P("עכשיו גם הריקה נותנת תשובה מסודרת, ובשאר הקלטים התוצאה לא השתנתה.",
      do=show(*[f"e2t-c{k}-2" for k in range(5)], "e2-c2"), hold=0.5),
], stage='<div class="py-stack"><div class="swap" style="--swap-h:330px;width:640px">'
         + f'<div id="e2-code1" class="h">{w_py.code("e2", TOP_BAD, size=26)}</div>'
         + f'<div id="e2-code2" class="h">{w_py.code("e2b", TOP_FIX, size=26)}</div></div></div>',
   panel=w_py.table("e2t", ["top(s)", "old", "fixed"], [[r[0], r[1], f] for r, f in zip(EDGE_ROWS, EDGE_FIX)], size=26, hidden_cells=True)
         + st.card("e2-c1", "trap", "⚠️ הריקה: <b>אין</b> s[0]")
         + st.card("e2-c2", "rule", "🔑 בודקים: ריק, אחד, הכול זהה, קצה ראשון, קצה אחרון"))

ex3 = Scene("ex3", "דוגמה: לולאות מקוננות", [
    P("לולאה בתוך לולאה: הפנימית מתחילה מההתחלה בכל סיבוב של החיצונית.", do=show("e3-code")),
    P("החיצונית רצה שלוש פעמים: אפס, אחת ושתיים. הפנימית רצה מאיי עד ארבע, לא כולל ארבע.", do=show("e3-m1", "e3-m2"),
      say="החיצונית רצה שלוש פעמים: אפס, אחת ושתיים. הפנימית רצה מאִי עד ארבע, לא כולל ארבע."),
    P("כשאיי הוא אפס, הפנימית עוברת על אפס עד שלוש: ארבעה סיבובים, והמונה ארבע.", do=show("e3t-r0", "e3t-a0"),
      say="כשאִי הוא אפס, הפנימית עוברת על אפס עד שלוש: ארבעה סיבובים, והמונה ארבע."),
    P("כשאיי הוא אחת: שלושה סיבובים, והמונה שבע.", do=hide("e3t-a0") + show("e3t-r1", "e3t-a1"),
      say="כשאִי הוא אחת: שלושה סיבובים, והמונה שבע."),
    P("כשאיי הוא שתיים: שני סיבובים, והמונה תשע.", do=hide("e3t-a1") + show("e3t-r2", "e3t-a2"),
      say="כשאִי הוא שתיים: שני סיבובים, והמונה תשע."),
    P("בלולאות מקוננות סופרים כמה פעמים הפנימית רצה בכל סיבוב של החיצונית, ומחברים: ארבע ועוד שלוש ועוד שתיים.", do=show("e3-o1", "e3-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e3-code" class="h">{w_py.code("e3", NEST_SRC, size=30)}</div>'
         + w_py.table("e3t", ["i", "inner range", "runs", "count"], [r + [str(t)] for r, t in zip(NEST_ROWS, NEST_TOTAL)], size=26)
         + w_py.out("e3-o1", "9", size=28) + '</div>',
   panel=st.card("e3-c1", "rule", "🔑 סופרים את הפנימית <b>בכל</b> סיבוב של החיצונית ומחברים"))

ex4 = Scene("ex4", "דוגמה: חלון מחליק", [
    P("נחפש את הסכום הגדול ביותר של שלוש ספרות סמוכות במחרוזת שלוש שמונה שתיים תשע ארבע אחת.", do=show("e4-code")),
    P("יש שישה תווים, ולכן ארבעה חלונות: אורך פחות חלון ועוד אחד.", do=show("e4-c1")),
    P("החלון הראשון הוא שלוש, שמונה, שתיים. הסכום שלוש עשרה, וזה גם הטוב ביותר עד עכשיו.", do=show("e4-m2", "e4-m3", "e4t-r0")),
    P("עכשיו מזיזים: ספרה אחת נכנסת מימין, ואחת יוצאת משמאל. נכנסת תשע, יוצאת שלוש.", do=hide("e4-m2", "e4-m3") + show("e4-m5") + wl.step("e4t", 1)),
    P("הסכום נהיה שלוש עשרה ועוד תשע פחות שלוש: תשע עשרה. וזה גם המקסימום החדש.", do=show("e4-m7")),
    P("הזזה נוספת: נכנסת ארבע, יוצאת שמונה. הסכום חמש עשרה, ולא משנה את המקסימום.", do=hide("e4-m7") + wl.step("e4t", 2) + show("e4-m5")),
    P("ועוד אחת: נכנסת אחת, יוצאת שתיים. הסכום ארבע עשרה. המקסימום נשאר תשע עשרה.", do=wl.step("e4t", 3) + show("e4-o1", "e4-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e4-code" class="h">{w_py.code("e4", WIN_SRC, size=24)}</div>'
         + w_py.table("e4t", ["i", "window", "in", "out", "total"], WIN_ROWS, size=24) + w_py.out("e4-o1", "19", size=26) + '</div>',
   panel=st.card("e4-c1", "ex", "חלונות: <b>len(d) - k + 1</b>")
         + st.card("e4-c2", "rule", "🔑 מזיזים: <b>total + d[i] - d[i - k]</b>"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("מחרוזת של שבע ספרות, וחלונות של שלוש. סופרים כמה חלונות הסכום שלהם שש.", do=show("xc-m3")),
    P("כמה חלונות יש? שבע פחות שלוש ועוד אחת: חמישה. הלולאה בודקת את כולם.", do=show("xc-m3")),
    P("שתיים, אחת, שלוש: שש. כן. אחת, שלוש, אפס: ארבע. לא.", do=wl.step("xt", 0) + wl.step("xt", 1) + show("xc-m4")),
    P("שלוש, אפס, שלוש: שש. כן. אפס, שלוש, אחת: ארבע. לא. ושלוש, אחת, שתיים: שש. כן.",
      do=wl.step("xt", 2) + wl.step("xt", 3) + wl.step("xt", 4)),
    P("שלושה חלונות מתאימים, ולכן מודפס שלוש.", do=show("x-o1")),
    P("אז התשובה: שלוש.", do=show("q-ok-ok", "q-x-two", "q-x-four", "q-x-five"), hold=0.3),
    P("והמלכודות: לכתוב בלי פלוס אחת ולפספס את החלון האחרון, שהוא התאמה, או לענות חמש, שהוא מספר החלונות.",
      do=show("q-n-two", "q-n-five", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=24)}</div>'
         + w_py.table("xt", ["i", "window", "sum", "sum == 6"], EX_ROWS, size=24) + w_py.out("x-o1", EXAM_OUT, size=26) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"two": "מלכודת", "five": "מלכודת"})
         + st.card("x-c2", "rule", "🔑 יש <b>len - k + 1</b> חלונות; בודקים את כולם, גם האחרון"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: שמורה היא טענה שנכונה בתחילת כל סיבוב, ומסבירה מה הלולאה מחשבת.", do=show("r-1")),
    P("בודקים מקרי קצה: ריק, תו אחד, הכול זהה, והתשובה בהתחלה ובסוף.", do=show("r-2")),
    P("בלולאות מקוננות סופרים את הפנימית בכל סיבוב של החיצונית.", do=show("r-3")),
    P("ובחלון מחליק יש אורך פחות חלון ועוד אחד חלונות, ומזיזים: נכנס אחד ויוצא אחד. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 <b>שמורה</b>: נכונה בתחילת כל סיבוב")
         + st.card("r-2", "trap", "⚠️ מקרי קצה: ריק, אחד, זהה, קצוות")
         + st.card("r-3", "ex", "מקוננות: סכום של ריצות הפנימית")
         + st.card("r-4", "rule", "🔑 חלון: <b>len - k + 1</b> חלונות; נכנס אחד, יוצא אחד")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
wl.plain_subs(SCENES)
w_py.no_latin(SCENES)
VIDEO = Video("L07", "loops", "שמורות, מקרי קצה וחלון מחליק", SCENES, bank={})
