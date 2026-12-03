# -*- coding: utf-8 -*-
"""R04 · כמה קריאות? — video script (build: tools/video/vid.py R04).

Source: courses/recursion/C04.js (goal: count recursive calls with a call tree and tell apart one call per step, two calls per
step and halving the input). Syllabus week 11: solving a problem through sub-cases, reading recursion through its calls.
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (w_py.stem labels it), bank={}.
Exam-style question (own, original): f(n) = f(n - 1) + f(n - 1) with base 1, "how many times is f called in total for f(2)?".
Avoided on purpose: every question of the eight recursion levels (C04: fast_power complexity and the lesson's fib(4) with a
calls counter and C(n) = 1 + C(n - 1) + C(n - 2)), and the boss items SAMP-11-Q6/Q7 (fib(7) value, fib(5) calls): no fibonacci
tree of 4 or 5 is drawn; the two-call example is j(n) = j(n - 1) + j(n - 2) with base n <= 2, drawn for j(4) only.
Worked examples (own): tick(4) (one call per step), bits(100) (halving), j(4) (two calls per step).
Every call, tree node, count and value below comes from really running the code (w_recursion.trace, w_py.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_recursion as wr
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
TICK_FN = """def tick(n):
    if n == 0:
        return
    tick(n - 1)"""
TK = wr.trace(TICK_FN, "tick(4)")
assert TK.n == 5 and TK.labels() == [f"tick({k})" for k in (4, 3, 2, 1, 0)]
assert wr.trace(TICK_FN, "tick(300)").n == 301                        # one call per step: n + 1 calls

BITS_FN = """def bits(n):
    if n == 0:
        return 0
    return 1 + bits(n // 2)"""
BT = wr.trace(BITS_FN, "bits(100)")
assert BT.n == 8 and BT.labels() == ["bits(100)", "bits(50)", "bits(25)", "bits(12)", "bits(6)", "bits(3)", "bits(1)", "bits(0)"]
assert BT.value == "7" and len(bin(100)) - 2 == 7                       # 7 binary digits, 7 + the base call = 8 calls
assert wr.trace(BITS_FN, "bits(1000)").n == 11 and wr.trace(BITS_FN, "bits(1000000)").n == 21
assert w_py.run(BITS_FN + "\nprint(bits(100))") == "7"

J_FN = """def j(n):
    if n <= 2:
        return 1
    return j(n - 1) + j(n - 2)"""
J4 = wr.trace(J_FN, "j(4)")
assert J4.labels() == ["j(4)", "j(3)", "j(2)", "j(1)", "j(2)"] and J4.value == "3" and J4.n == 5
assert [J4.calls[k]["parent"] for k in range(5)] == [None, 0, 1, 1, 0]
assert J4.labels().count("j(2)") == 2                                   # the same call twice: repeated work
J_COUNTS = [(n, wr.trace(J_FN, f"j({n})").n) for n in (3, 4, 5)]
assert J_COUNTS == [(3, 3), (4, 5), (5, 9)]
J_ROWS = [[f"j({n})", str(c)] for n, c in J_COUNTS]
w_py.check(J_FN + "\n\nprint(j(4))", "3")

# exam-style question (own, original): double recursion on the same argument
EXAM_FN = """def f(n):
    if n == 0:
        return 1
    return f(n - 1) + f(n - 1)"""
EXAM_SRC = EXAM_FN + "\n\nprint(f(2))"
w_py.check(EXAM_SRC, "4")
TX = wr.trace(EXAM_FN, "f(2)")
assert TX.n == 7 and TX.value == "4" and TX.depth() == 3
assert [c["depth"] for c in TX.calls].count(0) == 1 and [c["depth"] for c in TX.calls].count(1) == 2 \
    and [c["depth"] for c in TX.calls].count(2) == 4 and 1 + 2 + 4 == 7
assert wr.trace(EXAM_FN, "f(3)").n == 15                                # the doubling goes on: 1 + 2 + 4 + 8
TXS = wr.tree_steps("xt", TX)
OPTS = [("a", m("3")), ("b", m("4")), ("c", m("6")), ("d", m("7"))]

# ---------------------------------------------------------------- trees
tk_html, tk_w, tk_h = wr.tree("tk", TK, size=24, vgap=14, ret=False)
bt_html, bt_w, bt_h = wr.tree("bt", BT, size=22, vgap=10, ret=False)
j_html, j_w, j_h = wr.tree("jt", J4, size=24, vgap=34, ret=True)
x_html, x_w, x_h = wr.tree("xt", TX, size=22, vgap=26, ret=True)
assert tk_h < 400 and bt_h < 480 and j_h < 400 and x_h < 400 and x_w < 1000, (tk_h, bt_h, j_h, x_h, x_w)
TKS = wr.tree_steps("tk", TK)[:TK.n]
BTS = wr.tree_steps("bt", BT)[:BT.n]
JS = wr.tree_steps("jt", J4)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לספור כמה פעמים פונקציה רקורסיבית נקראת."),
    P("נצייר עץ קריאות, ונראה שלושה מבנים: קריאה אחת, שתי קריאות, וחציה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R04 · רקורסיה</div><h1>כמה קריאות?</h1>'
         '<p>לספור קריאות רקורסיביות בעזרת עץ קריאות, ולהבחין בין קריאה אחת, שתי קריאות וחציה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לפעמים לא מבקשים את הערך שהפונקציה מחזירה, אלא כמה פעמים היא נקראת."),
    P("כדי לספור, מציירים עץ קריאות: כל קריאה היא צומת, וכל קריאה שהיא מבצעת היא ענף.", do=show("i-c1")),
    P("סופרים צמתים. ואל תשכחו את הקריאה הראשונה, זו שמהתוכנית.", do=show("i-c2")),
    P("מבנה הצעד קובע את צורת העץ: קריאה אחת שמקטינה באחת, נותנת שרשרת.", do=show("i-c3")),
    P("קריאה אחת שמחצה את הקלט נותנת שרשרת קצרה. ושתי קריאות בכל צעד נותנות עץ שמתפצל.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>עץ קריאות</b>: צומת לכל קריאה, ענף לכל קריאה שהיא מבצעת")
         + st.card("i-c2", "trap", "⚠️ סופרים גם את <b>הקריאה הראשונה</b>")
         + st.card("i-c3", "rule", "🔑 קריאה אחת, קטנה ב-1: <b>שרשרת</b> של n+1 קריאות")
         + st.card("i-c4", "rule", "🔑 <b>חציה</b>: שרשרת קצרה. <b>שתי קריאות</b>: עץ שמתפצל")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: שרשרת וחציה", [
    P("נתחיל בקריאה אחת בכל צעד. הפונקציה tick רק קוראת לעצמה עם מספר קטן באחת.", do=show("e1a"),
      say="נתחיל בקריאה אחת בכל צעד. הפונקציה טִיק רק קוראת לעצמה עם מספר קטן באחת."),
    P("נקרא לה עם ארבע. זה השורש של העץ. היא קוראת עם שלוש.", do=TKS[0] + TKS[1]),
    P("שלוש קוראת עם שתיים, ושתיים קוראת עם אחת.", do=TKS[2] + TKS[3]),
    P("ואחת קוראת עם אפס, ושם הרקורסיה נעצרת.", do=TKS[4]),
    P("חמש קריאות: ארבע ועוד אחת. בקריאה אחת בכל צעד, יש n ועוד אחת קריאות.", do=show("e1-c1"),
      say="חמש קריאות: ארבע ועוד אחת. בקריאה אחת בכל צעד, יש אֶן ועוד אחת קריאות."),
    P("עכשיו הפונקציה bits. היא מחלקת את המספר בשתיים, בחילוק שלם, בכל קריאה.", do=show("e1b"),
      say="עכשיו הפונקציה בִּיטְס. היא מחלקת את המספר בשתיים, בחילוק שלם, בכל קריאה."),
    P("נקרא לה עם מאה. אחר כך חמישים, ועשרים וחמש.", do=sum(BTS[:3], [])),
    P("אחר כך שתים עשרה, שש, ושלוש.", do=sum(BTS[3:6], [])),
    P("ואחר כך אחת, ולבסוף אפס.", do=sum(BTS[6:], [])),
    P("שמונה קריאות בלבד, למרות שהמספר הוא מאה. החציה מקצרת את השרשרת מאוד.", do=show("e1-c2")),
    P("אפילו עם מיליון יש רק עשרים ואחת קריאות. כל הכפלה של הקלט מוסיפה קריאה אחת.", do=show("e1-c3"), hold=0.5),
], stage='<div class="py-stack" style="gap:16px">'
         + '<div class="rc-boxrow" style="gap:50px;align-items:flex-start">'
         + f'<div class="py-stack" style="gap:12px;width:auto"><div id="e1a" class="h">{w_py.code("e1ac", TICK_FN, size=24)}</div>{tk_html}</div>'
         + f'<div class="py-stack" style="gap:12px;width:auto"><div id="e1b" class="h">{w_py.code("e1bc", BITS_FN, size=24)}</div>{bt_html}</div>'
         + '</div></div>',
   panel=st.card("e1-c1", "ex", f"{m('tick(4)')}: <b>5 קריאות</b> = 4 + 1")
         + st.card("e1-c2", "ex", f"{m('bits(100)')}: <b>8 קריאות</b>")
         + st.card("e1-c3", "rule", "🔑 חציה: מספר הקריאות הוא בערך <b>מספר הביטים</b> של הקלט"))

ex2 = Scene("ex2", "דוגמה: שתי קריאות", [
    P("עכשיו שתי קריאות בכל צעד. הפונקציה j קוראת לעצמה פעמיים, עם n פחות אחת, ועם n פחות שתיים.",
      do=show("e2"), say="עכשיו שתי קריאות בכל צעד. הפונקציה ג'יי קוראת לעצמה פעמיים, עם אֶן פחות אחת, ועם אֶן פחות שתיים."),
    P("הבסיס: כש-n הוא שתיים או פחות, מחזירים אחת.", do=wr.mark("e2", None, 1, 2),
      say="הבסיס: כש-אֶן הוא שתיים או פחות, מחזירים אחת."),
    P("נצייר את העץ של ארבע. הקריאה הראשונה היא השורש.", do=hide("e2-m1", "e2-m2") + JS[0] + show("e2-m3")),
    P("היא קוראת קודם עם שלוש.", do=JS[1]),
    P("הקריאה עם שלוש קוראת עם שתיים. זה בסיס, והיא מחזירה אחת.", do=JS[2] + JS[3]),
    P("אחר כך עם אחת. גם זה בסיס, והיא מחזירה אחת.", do=JS[4] + JS[5]),
    P("שלוש מחזירה אחת ועוד אחת: שתיים.", do=JS[6]),
    P("עכשיו השורש קורא את הקריאה השנייה שלו, עם שתיים. בסיס.", do=JS[7] + JS[8]),
    P("והשורש מחזיר שתיים ועוד אחת: שלוש.", do=JS[9]),
    P("חמש קריאות בסך הכול, כולל הקריאה הראשונה.", do=show("e2-c1")),
    P("שימו לב: הקריאה עם שתיים מופיעה פעמיים בעץ. אותו חישוב בדיוק נעשה שוב.", do=show("e2-c2")),
    P("ואם נגדיל את n, מספר הקריאות כמעט מכפיל את עצמו בכל פעם.", do=show("e2t-r0", "e2t-r1", "e2t-r2"),
      hold=0.3),
    P("שלוש, חמש, תשע. לכן שתי קריאות בכל צעד הן יקרות: הקריאות גדלות מהר.", do=show("e2-c3"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px">' + w_py.code("e2", J_FN, size=28, hidden=True)
         + j_html + '</div>',
   panel=w_py.table("e2t", ["call", "calls made"], J_ROWS, size=26, hidden=True)
         + st.card("e2-c1", "ex", f"{m('j(4)')}: <b>5 קריאות</b>")
         + st.card("e2-c2", "trap", f"⚠️ {m('j(2)')} נקראת <b>פעמיים</b>: עבודה כפולה")
         + st.card("e2-c3", "rule", "🔑 שתי קריאות: העץ <b>מתפצל</b>"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: כמה פעמים נקראת הפונקציה f בסך הכול, כשמריצים f של שתיים?", do=show("xc"),
      say="שאלה בסגנון מבחן: כמה פעמים נקראת הפונקציה אֶף בסך הכול, כשמריצים אֶף של שתיים?"),
    P("שימו לב: לא שואלים מה היא מחזירה, אלא כמה קריאות. אז נצייר את העץ.", do=wr.mark("xc", None, 3)),
    P("הקריאה הראשונה, עם שתיים, היא השורש.", do=TXS[0]),
    P("בכל צעד יש שתי קריאות, שתיהן עם n פחות אחת. הראשונה עם אחת.", do=TXS[1],
      say="בכל צעד יש שתי קריאות, שתיהן עם אֶן פחות אחת. הראשונה עם אחת."),
    P("והיא קוראת פעמיים עם אפס. שתיהן בסיס.", do=sum(TXS[2:6], [])),
    P("עכשיו הקריאה השנייה של השורש, גם היא עם אחת.", do=TXS[6] + TXS[7]),
    P("וגם היא קוראת פעמיים עם אפס.", do=sum(TXS[8:], [])),
    P("סופרים לפי רמות: קריאה אחת, ואז שתיים, ואז ארבע. אחת ועוד שתיים ועוד ארבע: שבע.",
      do=show("x-c1") + hide("xc-m3"), hold=0.3),
    P("אז התשובה היא שבע קריאות.", do=show("q-ok-d", "q-x-a", "q-x-b", "q-x-c"), hold=0.3),
    P("והמלכודות: לענות ארבע, שזה הערך שהפונקציה מחזירה. או שש, ולשכוח את הקריאה הראשונה.",
      do=show("q-n-b", "q-n-c", "x-c2"), hold=0.5),
], stage='<div class="py-stack" style="gap:16px">' + w_py.code("xc", EXAM_SRC, size=26, hidden=True) + x_html + '</div>',
   panel=w_py.stem("כמה פעמים נקראת <code>f</code> בסך הכול (כולל הקריאה הראשונה) בריצת <code>f(2)</code>?")
         + st.options("q", OPTS, notes={"b": "הערך המוחזר", "c": "בלי הראשונה"})
         + st.card("x-c1", "ex", "1 + 2 + 4 = <b>7</b>")
         + st.card("x-c2", "rule", "🔑 סופרים <b>צמתים</b>, לא ערכים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כדי לספור קריאות מציירים עץ קריאות וסופרים צמתים.", do=show("r-1")),
    P("קריאה אחת בכל צעד נותנת שרשרת, וקריאה שמחצה את הקלט נותנת שרשרת קצרה מאוד.", do=show("r-2")),
    P("שתי קריאות בכל צעד נותנות עץ שמתפצל, ומספר הקריאות גדל מהר.", do=show("r-3")),
    P("ולא שוכחים את הקריאה הראשונה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 <b>עץ קריאות</b>: סופרים צמתים")
         + st.card("r-2", "rule", "🔑 קריאה אחת: <b>שרשרת</b>. חציה: <b>שרשרת קצרה</b>")
         + st.card("r-3", "ex", "שתי קריאות: עץ <b>מתפצל</b>, הרבה קריאות")
         + st.card("r-4", "trap", "⚠️ הקריאה הראשונה נספרת")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("R04", "recursion", "כמה קריאות?", SCENES, bank={})
