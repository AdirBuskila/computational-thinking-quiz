# -*- coding: utf-8 -*-
"""A06 · שערים לוגיים ומעגלים קטנים — video script (build: tools/video/vid.py A06).

Source: courses/algo_repr/C06.js (goal: write the truth table of a gate, identify a gate from its table, evaluate a small circuit).
No real exam bank: the exam scene is an original "שאלה בסגנון מבחן", bank={}.
Exam-style question (own): a = 12, b = 10; print(a & b) then print(a and b) -> 8 then 10 (bitwise vs the logical operator).
Avoided on purpose: every question of the eight algo_repr levels (C06: the NAND column, the XOR-from-0110 question,
(A OR B) AND (NOT C) at 1,0,1, (A AND (NOT B)) OR C counted over 8 rows, "NOT (A AND B)" equivalence, print(5 & 3, 5 | 3,
5 ^ 3)) and the lesson's own examples ((NOT A) AND (B OR C) at 0,0,1; 6 & 3). NAND is never shown. The "identify a gate"
example uses the column 1000 (NOR), not 0110.
Worked examples (own): a loop that prints the AND/OR/XOR table; NOR = NOT OR identified from its column; the circuit
(A AND B) OR (B AND C) evaluated gate by gate at 1,1,0 and over all 8 rows (it equals B AND (A OR C)); 14 & 11, 14 | 11, 14 ^ 11 in bits.
Every output, table row and circuit value is produced by really running the code / evaluating the gates (w_py.run, w_algo_repr.evaluate).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
from w_algo_repr import circuit, evaluate, say_digits, clean_subs

# ---------------------------------------------------------------- example 1: tables from a loop
TAB_SRC = """for a in (0, 1):
    for b in (0, 1):
        print(a, b, a & b, a | b, a ^ b)"""
TAB_OUT = w_py.run(TAB_SRC).split("\n")
TAB_ROWS = [l.split(" ") for l in TAB_OUT]
assert TAB_ROWS == [["0", "0", "0", "0", "0"], ["0", "1", "0", "1", "1"], ["1", "0", "0", "1", "1"], ["1", "1", "1", "1", "0"]]
assert "".join(r[2] for r in TAB_ROWS) == "0001" and "".join(r[3] for r in TAB_ROWS) == "0111"
NOT_SRC = "print(1 - 0, 1 - 1)"
assert w_py.check(NOT_SRC, "1 0")

# ---------------------------------------------------------------- example 2: identify a gate from its column (NOR)
NOR_SRC = """for a in (0, 1):
    for b in (0, 1):
        print(a, b, 1 - (a | b))"""
NOR_OUT = w_py.run(NOR_SRC).split("\n")
NOR_ROWS = [l.split(" ") for l in NOR_OUT]
assert "".join(r[2] for r in NOR_ROWS) == "1000"
COLS = {k: "".join(r[i] for r in TAB_ROWS) for k, i in (("AND", 2), ("OR", 3), ("XOR", 4))}
assert "1000" not in COLS.values() and COLS["AND"] == "0001"
NOT_OR = "".join(str(1 - int(c)) for c in COLS["OR"])
assert NOT_OR == "1000"
CMP_ROWS = [[k, v, str(v == "1000")] for k, v in [("AND", COLS["AND"]), ("OR", COLS["OR"]), ("XOR", COLS["XOR"]), ("NOT OR", NOT_OR)]]
assert [r[2] for r in CMP_ROWS] == ["False", "False", "False", "True"]

# ---------------------------------------------------------------- example 3 + 4: a circuit
INPUTS = {"A": (70, 90), "B": (70, 220), "C": (70, 350)}
GATES = [{"id": "g1", "op": "AND", "ins": ["A", "B"], "pos": (340, 150)},
         {"id": "g2", "op": "AND", "ins": ["B", "C"], "pos": (340, 320)},
         {"id": "g3", "op": "OR", "ins": ["g1", "g2"], "pos": (650, 235)}]
VALS = evaluate({"A": 1, "B": 1, "C": 0}, GATES)
assert VALS == {"A": 1, "B": 1, "C": 0, "g1": 1, "g2": 0, "g3": 1}
CIRC = circuit("k", INPUTS, GATES, VALS)
ROWS8 = []
for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1):
            v = evaluate({"A": a, "B": b, "C": c}, GATES)
            ROWS8.append([str(a), str(b), str(c), str(v["g1"]), str(v["g2"]), str(v["g3"])])
            assert v["g3"] == (b & (a | c))                       # (A AND B) OR (B AND C) = B AND (A OR C)
CIRC_SRC = """for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1):
            print(a, b, c, (a & b) | (b & c))"""
CIRC_OUT = w_py.run(CIRC_SRC).split("\n")
assert [l.split(" ") for l in CIRC_OUT] == [[r[0], r[1], r[2], r[5]] for r in ROWS8]

# ---------------------------------------------------------------- example 5: bitwise operators
OPS_SRC = """a = 14
b = 11
print(a & b, a | b, a ^ b)"""
OPS_OUT = w_py.check(OPS_SRC, "10 15 5")
OPS_ROWS = [["a", format(14, "04b"), "14"], ["b", format(11, "04b"), "11"], ["a & b", format(14 & 11, "04b"), "10"],
            ["a | b", format(14 | 11, "04b"), "15"], ["a ^ b", format(14 ^ 11, "04b"), "5"]]
assert [r[1] for r in OPS_ROWS] == ["1110", "1011", "1010", "1111", "0101"]

# ---------------------------------------------------------------- exam-style question (own)
EXAM_SRC = """a = 12
b = 10
print(a & b)
print(a and b)"""
EXAM_OUT = w_py.run(EXAM_SRC).split("\n")
assert EXAM_OUT == ["8", "10"] and format(12, "04b") == "1100" and format(10, "04b") == "1010" and 0b1000 == 8
EX_OPTS = [("t1", ("8", "8")), ("t2", ("10", "8")), ("ok", ("8", "10")), ("t3", ("8", "True"))]
assert EX_OPTS[2][1] == tuple(EXAM_OUT) and len({v for _, v in EX_OPTS}) == 4
OPTS = [(k, f"{m(a)} ואז {m(b)}") for k, (a, b) in EX_OPTS]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר שערים לוגיים, ואיך כותבים להם טבלת אמת."),
    P("נזהה שער לפי העמודה שלו, ונחשב מעגל קטן שער אחרי שער."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">A06 · חשיבה אלגוריתמית</div><h1>שערים לוגיים ומעגלים קטנים</h1>'
         '<p>לכתוב טבלת אמת, לזהות שער לפי טבלה ולחשב יציאה של מעגל קטן.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("שער לוגי מקבל ביטים, ומוציא ביט אחד."),
    P("טבלת אמת מפרטת את היציאה לכל צירוף של כניסות. לשתי כניסות יש ארבע שורות.", do=show("i-c1")),
    P("שער אנד נותן אחת רק כששתי הכניסות אחת. שער אור, כשלפחות אחת מהן אחת.", do=show("i-c2")),
    P("שער נוֹט הופך כניסה אחת. ושער אקס אור נותן אחת כשבדיוק אחת מהכניסות אחת.", do=show("i-c3")),
    P("מעגל הוא כמה שערים שמחוברים בחוטים. מחשבים אותו מבפנים החוצה.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 טבלת אמת: שורה לכל צירוף של כניסות, בסדר <b>00, 01, 10, 11</b>")
         + st.card("i-c2", "ex", "<b>AND</b>: 1 רק כששתיהן 1 · <b>OR</b>: 1 כשלפחות אחת 1")
         + st.card("i-c3", "ex", "<b>NOT</b> הופך · <b>XOR</b>: 1 כשבדיוק אחת 1")
         + st.card("i-c4", "rule", "🔑 מעגל: מחשבים <b>מבפנים החוצה</b>, קודם הסוגריים")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: טבלאות אמת", [
    P("את הטבלאות אפשר לייצר בלולאה. שתי לולאות מקוננות עוברות על כל ארבעת הצירופים.", do=show("a-code")),
    P("בכל שורה מדפיסים את הכניסות, ואחריהן שלוש יציאות: אנד, אור ואקס אור.", do=show("a-tb")),
    P("בשורה אפס אפס, כל היציאות אפס.", do=show("a-r0", "a-a0")),
    P("בשורה אפס אחת: אנד נותן אפס, אור נותן אחת, ואקס אור גם אחת.", do=hide("a-a0") + show("a-r1", "a-a1")),
    P("בשורה אחת אפס אותו דבר, כי השערים האלה לא מבדילים בין הכניסות.", do=hide("a-a1") + show("a-r2", "a-a2")),
    P("ובשורה אחת אחת: אנד נותן אחת, אור נותן אחת, אבל אקס אור נותן אפס, כי לא בדיוק אחת.",
      do=hide("a-a2") + show("a-r3", "a-a3", "a-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="a-code" class="h">{w_py.code("ac", TAB_SRC, size=28)}</div>'
         + f'<div id="a-tb" class="h">{w_py.table("at", ["A", "B", "AND", "OR", "XOR"], TAB_ROWS, size=30)}</div>' + '</div>',
   panel=st.card("a-c1", "rule", "🔑 עמודת האנד: <b>0001</b> · עמודת האור: <b>0111</b>"))
ex1.stage = ex1.stage.replace('id="at-', 'id="a-')

ex2 = Scene("ex2", "דוגמה: זיהוי שער", [
    P("נתונה עמודת יציאה: אחת אפס אפס אפס, לפי סדר השורות. איזה שער זה?", do=show("b-tb", "b-card")),
    P("ננסה: אנד נותן אפס אפס אפס אחת, וזה לא זה. אור ואקס אור גם לא.", do=show("b-cmp", "b-q-r0", "b-q-r1", "b-q-r2")),
    P("שימו לב: העמודה הנתונה היא בדיוק ההפך של אור. איפה שאור נותן אחת, כאן אפס, ולהפך.", do=show("b-q-r3")),
    P("שער אור ואחריו נוֹט נקרא נוֹר. ובפייתון: אחת פחות התוצאה של אור.", do=show("b-code", "b-c1"),
      say="שער אור ואחריו נוֹט נקרא נוֹר. ובפייתון: אחת פחות התוצאה של אור."),
    P("הלולאה מדפיסה את הטבלה, והעמודה האחרונה שלה היא אחת אפס אפס אפס.", do=show("b-o1"), hold=0.5),
], stage='<div class="py-stack">'
         + f'<div id="b-tb" class="h">{w_py.table("bt", ["A", "B", "?"], [r[:2] + [("1" if i == 0 else "0")] for i, r in enumerate(NOR_ROWS)], size=30, hidden=False)}</div>'
         + f'<div id="b-code" class="h">{w_py.code("bc", NOR_SRC, size=26)}</div>'
         + w_py.out("b-o1", "\n".join(NOR_OUT), size=26) + '</div>',
   panel=st.card("b-card", "ex", "העמודה הנתונה: <b>1000</b>")
         + f'<div id="b-cmp" class="h">{w_py.table("bq", ["gate", "column", "== 1000"], CMP_ROWS, size=26)}</div>'
         + st.card("b-c1", "rule", "🔑 NOR = <b>NOT</b> של OR: הופכים כל ביט בעמודה"))
ex2.panel = ex2.panel.replace('id="bq-', 'id="b-q-')

ex3 = Scene("ex3", "דוגמה: מעגל", [
    P("הנה מעגל קטן עם שלוש כניסות: שני שערי אנד, ושער אור אחד בסוף.", do=show("k-card")),
    P("הכניסות: אחת, אחת ואפס.", do=show("k-v-A", "k-v-B", "k-v-C"),
      say="הכניסות: אֵיי שווה אחת, בִּי שווה אחת, סִי שווה אפס."),
    P("מחשבים מבפנים החוצה. השער הראשון מקבל A ו-B: 1 AND 1 נותן 1.",
      say="מחשבים מבפנים החוצה. השער הראשון מקבל אֵיי וגם בִּי: אחת אנד אחת נותן אחת.",
      do=show("k-w-A-g1", "k-w-B-g1", "k-g-g1", "k-v-g1")),
    P("השער השני מקבל B ו-C: 1 AND 0 נותן 0.",
      say="השער השני מקבל בִּי וגם סִי: אחת אנד אפס נותן אפס.", do=show("k-w-B-g2", "k-w-C-g2", "k-g-g2", "k-v-g2")),
    P("רק עכשיו אפשר לחשב את השער האחרון: 1 OR 0 נותן 1.",
      say="רק עכשיו אפשר לחשב את השער האחרון: אחת אוֹר אפס נותן אחת.",
      do=show("k-w-g1-g3", "k-w-g2-g3", "k-g-g3", "k-v-g3")),
    P("היציאה של המעגל היא אחת.", do=show("k-c1")),
    P("השער האחרון תלוי בשניים לפניו, ולכן מחשבים אותו אחרון.", do=show("k-c2"), hold=0.5),
], stage=f'<div class="py-stack">{CIRC}</div>',
   panel=st.card("k-card", "ex", m("(A AND B) OR (B AND C)"))
         + st.card("k-c1", "rule", "🔑 עם A=1, B=1, C=0 היציאה היא <b>1</b>")
         + st.card("k-c2", "trap", "⚠️ שער מחושב רק אחרי ששני החוטים שלו מחושבים"))

ex4 = Scene("ex4", "דוגמה: כל השורות", [
    P("עכשיו נעבור על כל שמונה הצירופים של שלוש הכניסות. את זה עושה לולאה.", do=show("m-code")),
    P("בטבלה: שתי עמודות לשערים הפנימיים, ועמודה אחרונה ליציאה.", do=show("m-tb")),
    P("בארבע השורות הראשונות B הוא 0, שני שערי AND נותנים 0, ולכן היציאה 0.",
      say="בארבע השורות הראשונות בִּי הוא אפס, שני שערי אנד נותנים אפס, ולכן היציאה אפס.",
      do=show("m-r0", "m-r1", "m-r2", "m-r3", "m-a3")),
    P("כש-B הוא 1, היציאה תלויה ב-A וב-C: מספיק שאחד מהם יהיה 1.",
      say="כשבִּי הוא אחת, היציאה תלויה באֵיי ובסִי: מספיק שאחד מהם יהיה אחת.", do=hide("m-a3") + show("m-r4", "m-r5", "m-r6", "m-r7", "m-a7")),
    P("בקוד: B AND (A OR C) נותן בדיוק אותן יציאות.",
      say="בקוד: בִּי אנד, בסוגריים, אֵיי אוֹר סִי, נותן בדיוק אותן יציאות.",
      do=show("m-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="m-code" class="h">{w_py.code("mc", CIRC_SRC, size=24)}</div>'
         + f'<div id="m-tb" class="h">{w_py.table("mt", ["A", "B", "C", "g1", "g2", "out"], ROWS8, size=24)}</div>' + '</div>',
   panel=st.card("m-c1", "rule", f"🔑 המעגל שווה ל-{m('B AND (A OR C)')}"))
ex4.stage = ex4.stage.replace('id="mt-', 'id="m-')

ex5 = Scene("ex5", "דוגמה: אופרטורים בפייתון", [
    P("גם בפייתון יש אופרטורים שעובדים כמו שערים, על כל ביט של מספר בנפרד.", do=show("n-code")),
    P("הם נקראים אופרטורים של ביטים: אנד, אור ואקס אור.", do=show("n-tb")),
    P("ארבעה עשר הוא אחת אחת אחת אפס, ואחד עשר הוא אחת אפס אחת אחת.", do=show("n-r0", "n-r1")),
    P("אנד: אחת רק איפה ששני הביטים אחת. יוצא אחת אפס אחת אפס, עשר.", do=show("n-r2", "n-a2")),
    P("אור: אחת איפה שלפחות אחד הביטים אחת. יוצא אחת בכל המקומות, חמישה עשר.", do=hide("n-a2") + show("n-r3", "n-a3")),
    P("ואקס אור: אחת איפה שהביטים שונים. אפס אחת אפס אחת, חמש.", do=hide("n-a3") + show("n-r4", "n-a4", "n-o1")),
    P("הפעולה נעשית בכל עמודה בנפרד, בלי נשא.", do=show("n-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="n-code" class="h">{w_py.code("nc", OPS_SRC, size=30)}</div>'
         + f'<div id="n-tb" class="h">{w_py.table("nt", ["expr", "bits", "value"], OPS_ROWS, size=30)}</div>'
         + w_py.out("n-o1", OPS_OUT, size=30) + '</div>',
   panel=st.card("n-c1", "rule", "🔑 <b>&amp; | ^</b> פועלים על כל ביט בנפרד"))
ex5.stage = ex5.stage.replace('id="nt-', 'id="n-')

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("שני מספרים: שנים עשר ועשרה. בשורה הראשונה האופרטור הוא אנד של ביטים.", do=show("x-m2"),
      say="שני מספרים: שנים עשר ועשרה. בשורה הראשונה האופרטור הוא אנד של ביטים."),
    P("שנים עשר הוא אחת אחת אפס אפס, ועשרה הוא אחת אפס אחת אפס. אחת רק במקום אחד: אחת אפס אפס אפס, שמונה.",
      do=show("x-tb", "x-r0", "x-r1", "x-r2", "x-o1")),
    P("בשורה השנייה כתוב and כמילה, לא סימן. זה אופרטור אחר לגמרי.", do=hide("x-m2") + show("x-m3", "x-x3"),
      say="בשורה השנייה כתוב אנד כמילה, לא סימן. זה אופרטור אחר לגמרי."),
    P("הוא לא עובד על ביטים. הוא בודק אם הערך הראשון נחשב אמת, ומחזיר ערך אחד מהשניים.",
      do=show("x-c1")),
    P("שנים עשר שונה מאפס, אז הוא נחשב אמת, והתוצאה היא הערך השני: עשרה.", do=show("x-o2")),
    P("התשובה: שמונה, ואז עשרה.", do=show("q-ok-ok", "q-x-t1", "q-x-t2", "q-x-t3")),
    P("והמלכודת: אנד כסימן ואנד כמילה הם לא אותו דבר. אחד עובד על ביטים והשני על ערכי אמת.",
      do=show("x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("x", EXAM_SRC, size=30)}</div>'
         + f'<div id="x-tb" class="h">{w_py.table("xt", ["expr", "bits", "value"], [["a", "1100", "12"], ["b", "1010", "10"], ["a & b", "1000", "8"]], size=26)}</div>'
         + '<div style="display:flex;gap:30px">' + w_py.out("x-o1", EXAM_OUT[0], size=30) + w_py.out("x-o2", EXAM_OUT[1], size=30) + '</div></div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS)
         + st.card("x-c1", "ex", f"{m('x and y')}: אם {m('x')} שקר מחזיר {m('x')}, אחרת מחזיר {m('y')}")
         + st.card("x-c2", "trap", "⚠️ <b>&amp;</b> על ביטים, <b>and</b> על ערכי אמת"))
exam.stage = exam.stage.replace('id="xt-', 'id="x-')

recap = Scene("recap", "סיכום", [
    P("לסיכום: טבלת אמת מפרטת את היציאה לכל צירוף של כניסות.", do=show("rc-1")),
    P("אנד נותן אחת כששתיהן אחת, אור כשלפחות אחת, ואקס אור כשבדיוק אחת.", do=show("rc-2")),
    P("מעגל מחשבים מבפנים החוצה, שער אחרי שער.", do=show("rc-3")),
    P("ובפייתון, אנד כסימן עובד על ביטים, ואנד כמילה על ערכי אמת. נתראה בשלב הבא.", do=show("rc-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("rc-1", "rule", "🔑 טבלת אמת: <b>שורה לכל צירוף</b>")
         + st.card("rc-2", "ex", "<b>AND</b> 1 כששתיהן · <b>OR</b> לפחות אחת · <b>XOR</b> בדיוק אחת")
         + st.card("rc-3", "rule", "🔑 מעגל: <b>מבפנים החוצה</b>")
         + st.card("rc-4", "trap", "⚠️ <b>&amp;</b> על ביטים, <b>and</b> על ערכי אמת")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, ex5, exam, recap]
clean_subs(SCENES)
w_py.no_latin(SCENES)
VIDEO = Video("A06", "algo_repr", "שערים לוגיים ומעגלים קטנים", SCENES, bank={})
