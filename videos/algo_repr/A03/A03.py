# -*- coding: utf-8 -*-
"""A03 · השלמת ספרת ביקורת חסרה — video script (build: tools/video/vid.py A03).

Source: courses/algo_repr/C03.js (goal: compute the missing check digit of 8 digits, including the case that it is 0).
No real exam bank: the exam scene is an original "שאלה בסגנון מבחן", bank={}.
Exam-style question (own): missing(s) returns 10 - t % 10 (no outer % 10); called on one ID whose sum ends in 3 and one
whose sum is a multiple of 10 -> "7 ואז 10": the 10 is not a digit.
Avoided on purpose: every question of the eight algo_repr levels (C03: 12345678 with S=38, 31415926, 12481632, the
fill-in-the-line function, the "which expression" question; C02's 314159265 / 987654324 / 7 at weight 2 / p = 9 * 2), the
lesson's own example (13579246, S=37), the sums 27, 30 and 38 (the quiz answers), and no digit 7 or 9 at weight 2.
Worked examples (own): 25063148 (S=22, d=8), a table of S -> 10 - S % 10 -> (10 - S % 10) % 10 for S = 46, 23, 51, 80, and
the digit-0 case 28488341 (S=40, d=0).
Every output, trace row and table cell is produced by really running the code (w_py.run / trace_table / id_rows).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
from w_algo_repr import id_rows, say_digits


def total(s):
    return int(id_rows(s)[-1][5])


def miss(S):
    return (10 - S % 10) % 10


def reveal(pfx, a, b, prev=None):
    """show rows a..b of table pfx and put the pointer on row b"""
    d = [("hide", f"{pfx}-a{prev}")] if prev is not None else []
    return d + [("show", f"{pfx}-r{k}") for k in range(a, b + 1)] + [("show", f"{pfx}-a{b}")]


# ---------------------------------------------------------------- example 1: 25063148
ID1 = "25063148"
R1 = id_rows(ID1)
assert [r[4] for r in R1] == ["2", "1", "0", "3", "3", "2", "4", "7"] and R1[3][5] == "6" and R1[7][5] == "22"
assert total(ID1) == 22 and miss(22) == 8 and total(ID1 + "8") == 30
ID1_FULL = ID1 + "8"
assert not any(r[1] in "79" and r[2] == "2" for r in R1)

STEP_SRC = """S = 22
r = S % 10
d = (10 - r) % 10"""
STEP_NAMES = ["S", "r", "d"]
TR = w_py.trace_table(STEP_SRC, STEP_NAMES)
assert [ln for ln, _ in TR] == [1, 2, 3] and TR[-1][1] == {"S": "22", "r": "2", "d": "8"}
STEP_ROWS = [[("–" if r[n] is None else r[n]) for n in STEP_NAMES] for _, r in TR]

# ---------------------------------------------------------------- example 3: arithmetic table
S_LIST = [46, 23, 51, 80]
ARI_ROWS = []
for S in S_LIST:
    a = w_py.expr(f"{S} % 10")
    b = w_py.expr(f"10 - {S} % 10")
    c = w_py.expr(f"(10 - {S} % 10) % 10")
    ARI_ROWS.append([str(S), a, b, c])
assert ARI_ROWS == [["46", "6", "4", "4"], ["23", "3", "7", "7"], ["51", "1", "9", "9"], ["80", "0", "10", "0"]]
FUNC_SRC = """def check_digit(S):
    return (10 - S % 10) % 10"""
assert w_py.run(FUNC_SRC + "\nprint(check_digit(80))") == "0"

# ---------------------------------------------------------------- example 4: the digit is 0
ID4 = "28488341"
R4 = id_rows(ID4)
assert [r[4] for r in R4] == ["2", "7", "4", "7", "8", "6", "4", "2"] and R4[3][5] == "20" and R4[7][5] == "40"
assert total(ID4) == 40 and miss(40) == 0 and total(ID4 + "0") == 40
assert not any(r[1] in "79" and r[2] == "2" for r in R4)
ZERO_OUT = [w_py.run("print((10 - 40 % 10) % 10)"), w_py.run("print(10 - 40 % 10)")]
assert ZERO_OUT == ["0", "10"]

# ---------------------------------------------------------------- exam-style question (own)
EX_A, EX_B = "88565804", "54526685"
EXAM_SRC = """def missing(s):
    t = 0
    for i in range(len(s)):
        p = int(s[i]) * (1 + i % 2)
        t = t + p // 10 + p % 10
    return 10 - t % 10

print(missing("@A@"), missing("@B@"))""".replace("@A@", EX_A).replace("@B@", EX_B)
EXAM_OUT = w_py.run(EXAM_SRC)
RA, RB = id_rows(EX_A), id_rows(EX_B)
assert EXAM_OUT == "7 10" and RA[-1][5] == "43" and RB[-1][5] == "40"
assert not any(r[1] in "79" and r[2] == "2" for r in RA + RB)
assert miss(43) == 7 and miss(40) == 0
EX_OPTS = [("c", "3 ואז 10"), ("ok", "7 ואז 10"), ("r", "7 ואז 0"), ("s", "3 ואז 0")]
assert len({v for _, v in EX_OPTS}) == 4
XHEAD = ["c0", "c1", "c2", "c3", "c4", "c5", "c6", "c7", "t"]
XROWS = [[r[4] for r in RA] + [RA[-1][5]], [r[4] for r in RB] + [RB[-1][5]]]


def panel_q(pfx, notes=None):
    return w_py.stem("מה ידפיס הקוד?") + st.options(pfx, [(k, m(v.replace("ואז", ",")) if False else
                                                          f"{m(v.split(' ואז ')[0])} ואז {m(v.split(' ואז ')[1])}") for k, v in EX_OPTS],
                                                    notes=notes or {})


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחשב ספרת ביקורת שחסרה במספר זהות."),
    P("נראה למה צריך שארית, ומה קורה כשאין מה להשלים."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">A03 · חשיבה אלגוריתמית</div><h1>השלמת ספרת ביקורת חסרה</h1>'
         '<p>לחשב את ספרת הביקורת החסרה של שמונה ספרות, כולל המקרה שבו היא אפס.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("נתונות שמונה ספרות, ואת הספרה התשיעית צריך להשלים."),
    P("המשקל שלה הוא אחת, ולכן היא תורמת לסכום בדיוק את הערך שלה.", do=show("i-c1")),
    P("קודם מחשבים את הסכום המשוקלל של שמונה הספרות. נקרא לו אס.", do=show("i-c2"),
      say="קודם מחשבים את הסכום המשוקלל של שמונה הספרות. נקרא לו אֶס."),
    P("אחר כך שואלים: כמה חסר עד הכפולה הבאה של עשר?", do=show("i-c3")),
    P("זו הספרה החסרה. ואם אס כבר מתחלק בעשר, לא חסר כלום, והספרה היא אפס.", do=show("i-c4"),
      say="זו הספרה החסרה. ואם אֶס כבר מתחלק בעשר, לא חסר כלום, והספרה היא אפס.", hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 המשקל של הספרה התשיעית הוא <b>1</b>")
         + st.card("i-c2", "rule", "🔑 מחשבים <b>S</b>: הסכום המשוקלל של 8 הספרות")
         + st.card("i-c3", "rule", "🔑 הספרה = <b>כמה חסר</b> מ-S עד כפולה של 10")
         + st.card("i-c4", "trap", "⚠️ אם S כבר כפולה של 10, הספרה היא <b>0</b>, לא 10")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: הסכום", [
    P(f"הנה שמונה ספרות: {say_digits(ID1)}. הספרה התשיעית חסרה.", do=show("a-card", "a-tb")),
    P("נחשב את הסכום המשוקלל, כמו בשלב הקודם. ארבע הספרות הראשונות: שתיים, חמש, אפס ושש.",
      do=reveal("a", 0, 3)),
    P("התרומות: שתיים, אחת, אפס ושלוש. חמש כפול שתיים הוא עשר, ותרומה אחת. סכום חלקי שש."),
    P("הספרות הבאות: שלוש, אחת, ארבע ושמונה.", do=reveal("a", 4, 7, 3)),
    P("שמונה כפול שתיים, שש עשרה, ותרומה שבע. הסכום הכולל הוא עשרים ושתיים.", do=show("a-c1")),
    P("נשמור את הסכום הזה, ונחשב ממנו את הספרה התשיעית.", do=show("a-c2"), hold=0.5),
], stage=f'<div id="a-tb" class="h">{w_py.table("a", ["i", "digit", "w", "p", "c", "sum"], R1, size=28)}</div>',
   panel=st.card("a-card", "ex", f"<b>{ID1}</b> ?")
         + st.card("a-c1", "rule", f"🔑 {m('S = 22')}")
         + st.card("a-c2", "plain", "הצעד הבא: כמה חסר מ-22 עד 30?"))

ex2 = Scene("ex2", "דוגמה: כמה חסר", [
    P("עכשיו נחשב כמה חסר מעשרים ושתיים עד העשרת הבאה.", do=show("b-code", "b-tb", "b-m0", "b-r0", "b-a0")),
    P("קודם השארית: עשרים ושתיים שארית עשר היא שתיים.", do=hide("b-m0", "b-a0") + show("b-m1", "b-r1", "b-a1"),
      say="קודם השארית: עשרים ושתיים שארית עשר היא שתיים."),
    P("כלומר, יש שתי יחידות מעל עשרים. כדי להגיע לשלושים צריך עוד שמונה: עשר פחות שתיים.",
      do=hide("b-m1", "b-a1") + show("b-m2", "b-r2", "b-a2")),
    P("ספרת הביקורת היא שמונה, והמספר המלא הוא שתיים חמש אפס שש שלוש אחת ארבע שמונה שמונה.",
      do=show("b-c1")),
    P("נבדוק: עם השמונה הסכום הוא שלושים, והוא מתחלק בעשר.", do=show("b-c2")),
    P("שימו לב: התשובה היא לא השארית. שתיים הוא מה שיש, ושמונה הוא מה שחסר.", do=show("b-c3"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="b-code" class="h">{w_py.code("b", STEP_SRC, size=36)}</div>'
         + f'<div id="b-tb" class="h">{w_py.table("bt", STEP_NAMES, STEP_ROWS, size=32)}</div>' + '</div>',
   panel=st.card("b-c1", "ex", f"המספר המלא: <b>{ID1_FULL}</b>")
         + st.card("b-c2", "rule", f"🔑 {m('22 + 8 = 30')}, מתחלק ב-10")
         + st.card("b-c3", "trap", "⚠️ הספרה היא <b>מה שחסר</b>, לא השארית"))
ex2.stage = ex2.stage.replace('id="bt-', 'id="b-')

ex3 = Scene("ex3", "דוגמה: חשבון שארית", [
    P("נתרגל את החשבון על כמה סכומים. בכל שורה שלושה צעדים: שארית, חיסור, ושארית שנייה.", do=show("c-tb")),
    P("ארבעים ושש: שארית שש, ועשר פחות שש הוא ארבע.", do=show("c-r0", "c-a0")),
    P("עשרים ושלוש: שארית שלוש, והחסר הוא שבע.", do=hide("c-a0") + show("c-r1", "c-a1")),
    P("חמישים ואחת: שארית אחת, והחסר הוא תשע.", do=hide("c-a1") + show("c-r2", "c-a2")),
    P("ושמונים: השארית אפס. עשר פחות אפס הוא עשר, וזו לא ספרה.", do=hide("c-a2") + show("c-r3", "c-a3")),
    P("בשביל זה יש שארית שנייה: עשר שארית עשר הוא אפס. ככה החסר מקבל תמיד ערך בין אפס לתשע.",
      do=show("c-code", "c-c1"), hold=0.5),
], stage=f'<div id="c-tb" class="h">{w_py.table("ct", ["S", "S % 10", "10 - S % 10", "(10 - S % 10) % 10"], ARI_ROWS, size=28)}</div>'.replace('id="ct-', 'id="c-'),
   panel=f'<div id="c-code" class="h">{w_py.code("cc", FUNC_SRC, size=26)}</div>'
         + st.card("c-c1", "rule", f"🔑 {m('d = (10 - S % 10) % 10')} תמיד ספרה בין 0 ל-9"))

ex4 = Scene("ex4", "דוגמה: הספרה אפס", [
    P(f"ועכשיו המקרה המיוחד. שמונה ספרות: {say_digits(ID4)}.", do=show("d-card", "d-tb")),
    P("התרומות של ארבע הראשונות: שתיים, שבע, ארבע ושבע. סכום חלקי עשרים.", do=reveal("d", 0, 3)),
    P("ועוד ארבע: שמונה, שש, ארבע ושתיים. הסכום הכולל הוא ארבעים.", do=reveal("d", 4, 7, 3)),
    P("ארבעים כבר מתחלק בעשר, אז אין מה להשלים. ספרת הביקורת היא אפס.", do=show("d-c1")),
    P("אפס היא ספרה חוקית לגמרי, והמספר המלא תקין.", do=show("d-c2")),
    P("בחישוב: השארית אפס, וכך עשר פחות אפס הוא עשר. רק השארית החיצונית הופכת אותו לאפס.",
      do=show("d-o1", "d-o2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="d-tb" class="h">{w_py.table("d", ["i", "digit", "w", "p", "c", "sum"], R4, size=26)}</div>'
         + '</div>',
   panel=st.card("d-card", "ex", f"<b>{ID4}</b> ?")
         + st.card("d-c1", "rule", f"🔑 {m('S = 40')} מתחלק ב-10, לכן הספרה <b>0</b>")
         + st.card("d-c2", "ex", f"המספר המלא: <b>{ID4}0</b>")
         + w_py.out("d-o1", "(10 - 40 % 10) % 10  ->  " + ZERO_OUT[0], size=24)
         + w_py.out("d-o2", "10 - 40 % 10  ->  " + ZERO_OUT[1], size=24))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("הפונקציה מחשבת את הסכום המשוקלל של הספרות, ומחזירה עשר פחות שארית עשר."),
    P("שימו לב לשורה האחרונה של הפונקציה: אין בה שארית חיצונית.", do=show("x-x5"),
      say="שימו לב לשורה האחרונה של הפונקציה: אין בה שארית חיצונית."),
    P("היא נקראת פעמיים, על שני מספרים. נחשב את הסכום של כל אחד מהם.", hold=0.4),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("x", EXAM_SRC, size=30, tags={5: "אין % 10 חיצוני"})}</div>' + '</div>',
   panel=panel_q("q"))
exam.phrases[2].do += show("x-t5")

exam2 = Scene("exam2", "שאלה בסגנון מבחן: פתרון", [
    P("בטבלה התרומות של שמונה הספרות, והסכום בעמודה האחרונה.", do=show("y-tb")),
    P("המספר הראשון: הסכום ארבעים ושלוש. שארית שלוש, ועשר פחות שלוש הוא שבע.", do=show("y-r0", "y-a0")),
    P("המספר השני: הסכום ארבעים. השארית אפס, ועשר פחות אפס נשאר עשר.", do=hide("y-a0") + show("y-r1", "y-a1")),
    P("אז הקוד מדפיס שבע, ואחר כך עשר.", do=show("r-ok-ok", "r-x-c", "r-x-r", "r-x-s")),
    P("הספרה הנכונה עבור המספר השני היא אפס, אבל הקוד שכתוב מחזיר עשר.", do=show("r-n-r")),
    P("והמלכודת: בלי השארית החיצונית, סכום שמתחלק בעשר נותן עשר, וזו לא ספרה.", do=show("y-c1"), hold=0.5),
], stage=f'<div id="y-tb" class="h">{w_py.table("yt", XHEAD, XROWS, size=28)}</div>'.replace('id="yt-', 'id="y-'),
   panel=panel_q("r", notes={"r": "מה שהיה צריך"}) + st.card("y-c1", "trap", f"⚠️ {m('10 - t % 10')} נותן 10 כש-{m('t')} כפולה של 10"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מחשבים את הסכום המשוקלל של שמונה הספרות.", do=show("rc-1")),
    P("הספרה החסרה היא מה שחסר עד הכפולה הבאה של עשר, לא השארית עצמה.", do=show("rc-2")),
    P("הנוסחה היא עשר פחות שארית, ואז שארית עשר שוב.", do=show("rc-3")),
    P("ככה כשהסכום כבר מתחלק בעשר, מקבלים אפס ולא עשר. נתראה בשלב הבא.", do=show("rc-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("rc-1", "rule", "🔑 קודם <b>S</b>: הסכום המשוקלל של 8 הספרות")
         + st.card("rc-2", "rule", "🔑 הספרה = מה שחסר, <b>לא השארית</b>")
         + st.card("rc-3", "ex", m("d = (10 - S % 10) % 10"))
         + st.card("rc-4", "trap", "⚠️ S מתחלק ב-10: הספרה היא <b>0</b>, לא 10")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, exam2, recap]
w_py.no_latin(SCENES)
VIDEO = Video("A03", "algo_repr", "השלמת ספרת ביקורת חסרה", SCENES, bank={})
