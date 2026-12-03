# -*- coding: utf-8 -*-
"""A08 · אתגר הסיום: מספר זהות, בינארי ומעגלים — boss video (build: tools/video/vid.py A08).

Source: courses/algo_repr/C08.js (boss: check digit, binary conversion, bits, circuits, interpreter). A walkthrough of THREE
original exam-style questions (bank={}): none of them is a quiz/boss item of the course (the six C08 bank questions are never
solved here) and none repeats the exam question of A02-A07.
  Q1 missing check digit of 58334801 (code, d = 6; distractors: the bare remainder 4, the unfolded-sum answer 8, the flipped-weight answer 5).
  Q2 s = bin(77)[2:]; print(s, len(s)) -> "1001101 7" (distractors: the 0b prefix, the reversed remainders, len of the whole bin string).
  Q3 circuit (A AND B) XOR (NOT C): which input makes the output 1 (exactly one of four triples does; the trap is forgetting the NOT).
Avoided on purpose: every question of the eight algo_repr levels and the six bank questions of C08, the lesson examples, the
digits/numbers of A02-A07 (ID 604238154, 25063148 ...), and no digit 7 or 9 at weight 2 in the ID.
Every output, trace row and circuit value is produced by really running the code / evaluating the gates.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
from w_algo_repr import circuit, evaluate, id_rows, say_digits, clean_subs

# ---------------------------------------------------------------- Q1
Q1_ID = "58334801"
Q1_SRC = """def missing(s):
    t = 0
    for i in range(len(s)):
        p = int(s[i]) * (1 + i % 2)
        t = t + p // 10 + p % 10
    return (10 - t % 10) % 10

print(missing("@ID@"))""".replace("@ID@", Q1_ID)
Q1_OUT = w_py.run(Q1_SRC)
R1 = id_rows(Q1_ID)
assert Q1_OUT == "6" and R1[-1][5] == "34" and [r[4] for r in R1] == ["5", "7", "3", "6", "4", "7", "0", "2"]
assert not any(r[1] in "79" and r[2] == "2" for r in R1)
UNF = sum(int(c) * (1 + i % 2) for i, c in enumerate(Q1_ID))
FLIP = sum(int(r[4]) for r in id_rows(Q1_ID, flip=True))
Q1_VALS = {"ok": "6", "rem": str(34 % 10), "unf": str((10 - UNF % 10) % 10), "flip": str((10 - FLIP % 10) % 10)}
assert Q1_VALS == {"ok": "6", "rem": "4", "unf": "8", "flip": "5"} and len(set(Q1_VALS.values())) == 4
assert 34 + 6 == 40

# ---------------------------------------------------------------- Q2
Q2_SRC = """n = 77
s = bin(n)[2:]
print(s, len(s))"""
Q2_OUT = w_py.run(Q2_SRC)
assert Q2_OUT == "1001101 7" and 64 + 8 + 4 + 1 == 77
Q2_ROWS, n_ = [], 77
while n_ > 0:
    Q2_ROWS.append([str(n_), str(n_ % 2), str(n_ // 2)])
    n_ //= 2
assert "".join(r[1] for r in reversed(Q2_ROWS)) == "1001101" and len(Q2_ROWS) == 7
Q2_VALS = {"ok": ("1001101", "7"), "pre": ("0b1001101", "7"), "rev": ("1011001", "7"), "len": ("1001101", "9")}
assert w_py.run("print(len(bin(77)))") == "9" and Q2_VALS["rev"][0] == Q2_VALS["ok"][0][::-1]
assert len({v for v in Q2_VALS.values()}) == 4

# ---------------------------------------------------------------- Q3
INPUTS = {"A": (70, 90), "B": (70, 220), "C": (70, 350)}
GATES = [{"id": "g1", "op": "AND", "ins": ["A", "B"], "pos": (340, 150)},
         {"id": "g2", "op": "NOT", "ins": ["C"], "pos": (340, 330)},
         {"id": "g3", "op": "XOR", "ins": ["g1", "g2"], "pos": (650, 235)}]
Q3_CIRC = circuit("k", INPUTS, GATES)
TRIPLES = [("ok", (1, 1, 1)), ("nonot", (1, 1, 0)), ("b", (0, 1, 1)), ("c", (0, 0, 1))]
Q3_ROWS = []
for k, (a, b, c) in TRIPLES:
    v = evaluate({"A": a, "B": b, "C": c}, GATES)
    Q3_ROWS.append([str(a), str(b), str(c), str(v["g1"]), str(v["g2"]), str(v["g3"])])
assert [r[5] for r in Q3_ROWS] == ["1", "0", "0", "0"]
assert Q3_ROWS[1][3] == "1" and Q3_ROWS[1][4] == "1"                                   # (1,1,0): 1 XOR 1 = 0
assert sum(1 for a in (0, 1) for b in (0, 1) for c in (0, 1) if (a & b) ^ (1 - c) == 1) == 4   # 4 of 8 rows give 1; the 4 options hold exactly one
Q3_OPTS = [(k, f"A={a}, B={b}, C={c}") for k, (a, b, c) in TRIPLES]


Q1_OPTS = [("rem", m(Q1_VALS["rem"])), ("ok", m(Q1_VALS["ok"])), ("unf", m(Q1_VALS["unf"])), ("flip", m(Q1_VALS["flip"]))]
Q2_OPTS = [("pre", f"{m(Q2_VALS['pre'][0])} {m(Q2_VALS['pre'][1])}"), ("len", f"{m(Q2_VALS['len'][0])} {m(Q2_VALS['len'][1])}"),
           ("ok", f"{m(Q2_VALS['ok'][0])} {m(Q2_VALS['ok'][1])}"), ("rev", f"{m(Q2_VALS['rev'][0])} {m(Q2_VALS['rev'][1])}")]
Q3_OPTL = [(k, m(t)) for k, t in Q3_OPTS]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה אתגר הסיום של הקורס. נפתור שלוש שאלות בסגנון מבחן."),
    P("אחת על ספרת ביקורת, אחת על בינארי, ואחת על מעגל לוגי."),
    P("בכל שאלה קודם כותבים לעצמנו את הכלל, ורק אחר כך מחשבים.", hold=0.4),
], stage='<div class="kicker">A08 · חשיבה אלגוריתמית</div><h1>אתגר הסיום</h1>'
         '<p>שאלות בסגנון מבחן על ספרת ביקורת, ייצוג בינארי, מעגלים ומפרש.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לפני כל שאלה נזכיר לעצמנו את הכלל. בספרת ביקורת: מה שחסר עד העשרת הבאה, לא השארית.", do=show("i-c1")),
    P("בבינארי: חילוק חוזר בשתיים, והשאריות נקראות מהאחרונה לראשונה.", do=show("i-c2")),
    P("במעגל: מחשבים מבפנים החוצה, ולא שוכחים אף שער, במיוחד לא נוֹט.", do=show("i-c3")),
    P("ובכל שאלה עם קוד: עוקבים אחרי מה שהקוד עושה בפועל, שורה אחר שורה.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 ספרת ביקורת: {m('(10 - S % 10) % 10')}, מה שחסר")
         + st.card("i-c2", "rule", "🔑 בינארי: <b>÷ 2</b> שוב ושוב, שאריות מהסוף להתחלה")
         + st.card("i-c3", "rule", "🔑 מעגל: <b>מבפנים החוצה</b>, כולל NOT")
         + st.card("i-c4", "trap", "⚠️ מעקב אחרי <b>הקוד</b> שכתוב, לא אחרי מה שהתכוונו")
         + '</div>', layout="full")

q1 = Scene("q1", "שאלה 1", [
    P("שאלה ראשונה: מה ידפיס הקוד?", do=show("x-code")),
    P("הפונקציה מחשבת את הסכום המשוקלל של שמונה ספרות, בדיוק כמו שלמדנו.", do=show("x-m3", "x-m4")),
    P("ובסוף היא מחזירה כמה חסר עד העשרת הבאה, עם שארית חיצונית.", do=hide("x-m3", "x-m4") + show("x-m5")),
    P("אז הקוד נכון, ונשאר רק לחשב. הכלל: הספרה היא מה שחסר, לא השארית.", do=hide("x-m5"), hold=0.4),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("x", Q1_SRC, size=30)}</div>' + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q1", Q1_OPTS))

q1s = Scene("q1s", "שאלה 1: פתרון", [
    P("נמלא טבלה של שמונה הספרות. ארבע הראשונות: חמש, שמונה, שלוש ושלוש.", do=show("y-tb", "y-r0", "y-r1", "y-r2", "y-r3", "y-a3")),
    P("התרומות: חמש, שבע, שלוש ושש. שמונה כפול שתיים הוא שש עשרה, ותרומה שבע."),
    P("ארבע הבאות: ארבע, שמונה, אפס ואחת. התרומות: ארבע, שבע, אפס ושתיים.", do=hide("y-a3") + show("y-r4", "y-r5", "y-r6", "y-r7", "y-a7")),
    P("הסכום הוא שלושים וארבע. שארית עשר היא ארבע, ועשר פחות ארבע נותן שש."),
    P("בדיקה: שלושים וארבע ועוד שש הם ארבעים, ואכן מתחלק בעשר.", do=show("r1-ok-ok", "r1-x-rem", "r1-x-unf", "r1-x-flip")),
    P("והמלכודת: ארבע היא השארית, לא מה שחסר. מי שמסתפק בשארית מקבל ארבע.", do=show("r1-n-rem", "y-c3"), hold=0.5),
], stage=f'<div id="y-tb" class="h">{w_py.table("yt", ["i", "digit", "w", "p", "c", "sum"], R1, size=26)}</div>'.replace('id="yt-', 'id="y-'),
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("r1", Q1_OPTS, notes={"rem": "השארית"})
         + st.card("y-c3", "trap", "⚠️ השארית (4) ≠ הספרה החסרה (6)"))

q2 = Scene("q2", "שאלה 2", [
    P("שאלה שנייה: מה ידפיס הקוד?", do=show("a-code")),
    P(f"{m('bin')} של שבעים ושבעה מחזירה מחרוזת, והיא מתחילה באפס ב.", do=show("a-m1"),
      say="בִּין של שבעים ושבעה מחזירה מחרוזת, והיא מתחילה באפס בי."),
    P("החיתוך מהמקום השני והלאה זורק את שני התווים הראשונים, ונשארים רק הביטים.", do=show("a-t1")),
    P("אחר כך מדפיסים את המחרוזת, ואת האורך שלה: כמה תווים יש בה.", do=hide("a-m1") + show("a-m2"), hold=0.4),
], stage='<div class="py-stack">' + f'<div id="a-code" class="h">{w_py.code("a", Q2_SRC, size=34, tags={1: "בלי 0b"})}</div>' + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q2", Q2_OPTS))

q2s = Scene("q2s", "שאלה 2: פתרון", [
    P("נחלק את שבעים ושבעה בשתיים שוב ושוב, ונרשום את השאריות.", do=show("b-tb")),
    P("שבעים ושבעה: שארית אחת. שלושים ושמונה: שארית אפס. תשע עשרה: אחת.", do=show("b-r0", "b-r1", "b-r2", "b-a2")),
    P("תשע: אחת. ארבע: אפס. שתיים: אפס. ואחת: אחת, והמנה אפס.", do=hide("b-a2") + show("b-r3", "b-r4", "b-r5", "b-r6", "b-a6")),
    P("שבע שאריות, ולכן שבעה ביטים. קוראים אותן מלמטה למעלה: אחת אפס אפס אחת אחת אפס אחת."),
    P("בדיקה: שישים וארבע, ועוד שמונה, ועוד ארבע, ועוד אחת, שבעים ושבעה."),
    P("אז מודפסים הביטים בלי הקידומת, ואחריהם שבע.", do=show("r2-ok-ok", "r2-x-pre", "r2-x-len", "r2-x-rev")),
    P("והמלכודות: קידומת שנשארה, אורך של המחרוזת עם הקידומת, וקריאה של השאריות בכיוון ההפוך.",
      do=show("r2-n-rev", "b-c3"), hold=0.5),
], stage=f'<div id="b-tb" class="h">{w_py.table("bt", ["n", "n % 2", "n // 2"], Q2_ROWS, size=30)}</div>'.replace('id="bt-', 'id="b-'),
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("r2", Q2_OPTS, notes={"rev": "הפוך"})
         + st.card("b-c3", "trap", f"⚠️ {m('len(bin(77))')} הוא 9: כולל {m('0b')}"))

q3 = Scene("q3", "שאלה 3", [
    P("שאלה שלישית: במעגל הזה, עבור איזה צירוף כניסות היציאה היא אחת?", do=show("k-card")),
    P("השער הראשון הוא אנד של איי ובי.", do=show("k-g-g1", "k-w-A-g1", "k-w-B-g1"),
      say="השער הראשון הוא אנד של אֵיי וגם בִּי."),
    P("על הכניסה סי יושב שער נוֹט, שהופך אותה.", do=hide("k-g-g1", "k-w-A-g1", "k-w-B-g1") + show("k-g-g2", "k-w-C-g2"),
      say="על הכניסה סִי יושב שער נוֹט, שהופך אותה."),
    P("ושער אקס אור מחבר את שניהם: הוא נותן אחת רק כשבדיוק אחד מהם אחת.", do=hide("k-g-g2", "k-w-C-g2") + show("k-g-g3", "k-w-g1-g3", "k-w-g2-g3"), hold=0.4),
], stage=f'<div class="py-stack">{Q3_CIRC}</div>',
   panel=w_py.stem("עבור איזה צירוף כניסות היציאה היא 1?") + st.options("q3", Q3_OPTL))
q3.panel += st.card("k-card", "rule", "🔑 XOR: 1 כשבדיוק אחד מהשניים 1")

q3s = Scene("q3s", "שאלה 3: פתרון", [
    P("נחשב את שני השערים הפנימיים לכל צירוף, ואחר כך את האקס אור.", do=show("z-tb")),
    P("איי, בי וסי כולם אחת: אנד נותן אחת, נוֹט של סי נותן אפס. אחת ואפס נותנים אחת.",
      do=show("z-r0", "z-a0"),
      say="אֵיי, בִּי וסִי כולם אחת: אנד נותן אחת, נוֹט של סִי נותן אפס. אחת ואפס, באקס אור, נותנים אחת."),
    P("איי ובי אחת וסי אפס: אנד נותן אחת, אבל נוֹט של סי נותן אחת. שני אחדים, ואקס אור נותן אפס.",
      do=hide("z-a0") + show("z-r1", "z-a1"),
      say="אֵיי ובִּי אחת וסִי אפס: אנד נותן אחת, אבל נוֹט של סִי נותן אחת. שני אחדים, ואקס אור נותן אפס."),
    P("בצירוף השלישי אנד נותן אפס, וגם נוֹט נותן אפס. אפס ואפס, אקס אור נותן אפס.",
      do=hide("z-a1") + show("z-r2", "z-a2")),
    P("ובצירוף האחרון אנד נותן אפס, ונוֹט נותן אפס, ושוב אפס.", do=hide("z-a2") + show("z-r3", "z-a3")),
    P("רק הצירוף הראשון נותן אחת.", do=show("r3-ok-ok", "r3-x-nonot", "r3-x-b", "r3-x-c")),
    P("והמלכודת: מי ששוכח את הנוֹט חושב שסי אפס נשאר אפס, ובוחר בצירוף השני בטעות.", do=show("r3-n-nonot", "z-c1"), hold=0.5),
], stage=f'<div id="z-tb" class="h">{w_py.table("zt", ["A", "B", "C", "g1", "g2", "out"], Q3_ROWS, size=30)}</div>'.replace('id="zt-', 'id="z-'),
   panel=w_py.stem("עבור איזה צירוף כניסות היציאה היא 1?") + st.options("r3", Q3_OPTL, notes={"nonot": "בלי NOT"})
         + st.card("z-c1", "trap", "⚠️ <b>NOT</b> של C=0 הוא 1, לא 0"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בספרת ביקורת הספרה היא מה שחסר עד העשרת הבאה."),
    P("בבינארי מחלקים בשתיים וקוראים את השאריות מהסוף.", do=show("rc-2")),
    P("במעגל מחשבים מבפנים החוצה, ולא שוכחים את הנוֹט.", do=show("rc-3")),
    P("ובכל שאלת קוד: עוקבים אחרי מה שכתוב. הצלחתם לסיים את הקורס, כל הכבוד.", do=show("rc-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("rc-1", "rule", "🔑 ספרה = <b>מה שחסר</b>, לא השארית")
         + st.card("rc-2", "rule", "🔑 בינארי: שאריות <b>מהאחרונה לראשונה</b>")
         + st.card("rc-3", "rule", "🔑 מעגל: <b>מבפנים החוצה</b>, כולל NOT")
         + st.card("rc-4", "trap", "⚠️ עוקבים אחרי <b>הקוד</b> שכתוב")
         + '</div>', layout="full")
recap.phrases[0].do = show("rc-1")

SCENES = [title, idea, q1, q1s, q2, q2s, q3, q3s, recap]
clean_subs(SCENES)
w_py.no_latin(SCENES)
VIDEO = Video("A08", "algo_repr", "אתגר הסיום: מספר זהות, בינארי ומעגלים", SCENES, bank={})
