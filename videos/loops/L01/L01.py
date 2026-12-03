# -*- coding: utf-8 -*-
"""L01 · ביטויים בוליאניים — video script (build: tools/video/vid.py L01).

Source: courses/loops/C01.js (goal: compute an expression with and/or/not, know when Python skips the right side, know
which values count as false). Syllabus week 5: boolean expressions.
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (w_py.stem), bank={}.
Exam-style question (own): word = "tea"; print(n < 5 or word[9] == "x") / print(n > 5 and word[9] == "x") - the right
side holds an index that would raise IndexError, but short-circuit never evaluates it.
Avoided on purpose: every question of the eight loops levels (C01: x=4 comparisons, True or False and False, x == 0 or
10 / x, bool("")/bool("0")/bool(0.0)/bool(" "), 5 or 0 / 0 and 7, the 1 < x < 5 counter) and the lesson's own examples
(d = 0 / 10 // d, True or False and False, x = 6 chain); also the bank's d != 0 and 10 // d.
Worked examples (own): a = 7, b = 12 with and/or/not and a chain; the precedence of
`not a > b and a == 3 or b > 10` step by step; the guard `len(s) > 0 and s[0] == "a"` on an empty string;
bool() of 0, 0.5, None, "False", "", -2; and/or returning an operand.
Every output and value below is produced by really running the code (w_py.run / check / expr).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_loops as wl
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
OPS_SRC = """a = 7
b = 12
print(a < b and b < 10)
print(a < b or b < 10)
print(not a < b)
print(a < b < 10)"""
OPS_OUT = w_py.check(OPS_SRC, "False\nTrue\nFalse\nFalse").split("\n")
assert w_py.expr("7 < 12") == "True" and w_py.expr("12 < 10") == "False"

PREC_EXPR = "not a > b and a == 3 or b > 10"
PREC_SRC = f"""a = 7
b = 12
print({PREC_EXPR})"""
w_py.check(PREC_SRC, "True")
S1 = ["a > b", "a == 3", "b > 10"]
V1 = [w_py.expr(e.replace("a", "7").replace("b", "12")) for e in S1]
assert V1 == ["False", "False", "True"]
assert w_py.expr("not False") == "True"                      # not (a > b)
assert w_py.expr("True and False") == "False"                # (not a > b) and (a == 3)
assert w_py.expr("False or True") == "True"                  # that, or (b > 10)
assert w_py.expr("(not False) or (False and True)") == "True"

GUARD_OK = """s = ""
print(len(s) > 0 and s[0] == "a")"""
GUARD_BAD = """s = ""
print(s[0] == "a" and len(s) > 0)"""
assert w_py.run(GUARD_OK) == "False"
assert w_py.run(GUARD_BAD) == "EXC:IndexError"
ORAND_SRC = """print(0 or "none")
print(3 and "yes")
print(0 and "yes")"""
ORAND_OUT = w_py.check(ORAND_SRC, "none\nyes\n0").split("\n")

TRUTH = ["0", "0.5", "None", '"False"', '""', "-2"]
TRUTH_ROWS = [[v, w_py.expr(f"bool({v})")] for v in TRUTH]
assert [r[1] for r in TRUTH_ROWS] == ["False", "True", "False", "True", "False", "True"]
TRUTH_SRC = """for v in [0, 0.5, None, "False", "", -2]:
    print(bool(v))"""
w_py.check(TRUTH_SRC, "\n".join(r[1] for r in TRUTH_ROWS))

# exam-style question (own, original)
EXAM_SRC = """word = "tea"
n = len(word)
print(n < 5 or word[9] == "x")
print(n > 5 and word[9] == "x")"""
EXAM_OUT = w_py.check(EXAM_SRC, "True\nFalse").split("\n")
assert w_py.run('print(len("tea") < 5)') == "True" and w_py.run('print(len("tea") > 5)') == "False"
assert w_py.run('print("tea"[9])') == "EXC:IndexError"
OPTS = [("tt", f"{m('True')} ואז {m('True')}"), ("ok", f"{m('True')} ואז {m('False')}"),
        ("err", f"שגיאה: {m('IndexError')}"), ("ff", f"{m('False')} ואז {m('False')}")]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לחשב ביטויים עם and, or ו-not."),
    P("נראה מתי פייתון מדלגת על הצד הימני של הביטוי, ואילו ערכים נחשבים שקר."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">L01 · תנאים ולולאות</div><h1>ביטויים בוליאניים</h1>'
         '<p>לחשב ביטוי עם and, or ו-not, לדעת מתי פייתון מדלגת על הצד הימני, ולזהות אילו ערכים נחשבים שקר.</p>',
   layout="title")

idea = Scene("idea", "הרעיון", [
    P("כל תנאי בתוכנית הוא ביטוי בוליאני: ביטוי שהתוצאה שלו היא אמת או שקר."),
    P("משווים ערכים עם סימנים כמו קטן מ, גדול מ ושווה, ומחברים תנאים בשלוש מילים.", do=show("i-c1")),
    P(f"{m('and')} אמת רק כששני הצדדים אמת. {m('or')} אמת כשלפחות צד אחד אמת.", do=show("i-c2")),
    P(f"ו-{m('not')} הופך: מאמת לשקר, ומשקר לאמת.", do=show("i-c3")),
    P("חשוב לדעת עוד שני דברים: פייתון מחשבת בקיצור דרך, ולכל ערך יש אמת או שקר.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "plain", "השוואה נותנת <b>אמת או שקר</b>: " + m("a < b") + " , " + m("a == b"))
         + st.card("i-c2", "rule", f"🔑 {m('A and B')}: שניהם אמת. &nbsp; {m('A or B')}: לפחות אחד אמת")
         + st.card("i-c3", "rule", f"🔑 {m('not A')}: הופך את הערך")
         + st.card("i-c4", "trap", "⚠️ <b>קיצור דרך</b>, ואמת-ושקר של <b>ערכים</b>, גם בלי השוואה")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: and, or, not", [
    P("נתחיל במשתנים: אִיי שווה שבע, ובִּי שווה שתים עשרה.", do=show("e1-code"),
      say="נתחיל במשתנים: אֵיי שווה שבע, ובִּי שווה שתים עשרה."),
    P("השורה הראשונה: שבע קטן מ-12, וגם 12 קטן מ-10. הצד השני שקר, ולכן התוצאה False.",
      do=show("e1-m2", "e1-o1")),
    P("בשורה השנייה אותם שני תנאים עם or. מספיק שהצד הראשון אמת, ולכן True.",
      do=hide("e1-m2") + show("e1-m3", "e1-o2")),
    P("בשלישית not הופך את התנאי: שבע קטן מ-12 הוא אמת, והופכים לשקר.",
      do=hide("e1-m3") + show("e1-m4", "e1-o3")),
    P("ובשורה האחרונה שרשור: שבע קטן מ-12, וגם 12 קטן מ-10. זה אומר שני תנאים עם and, ולכן False.",
      do=hide("e1-m4") + show("e1-m5", "e1-o4", "e1-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e1-code" class="h">{w_py.code("e1", OPS_SRC, size=32)}</div>'
         + '<div style="display:flex;gap:18px">' + "".join(w_py.out(f"e1-o{k + 1}", OPS_OUT[k], size=32) for k in range(4))
         + '</div></div>',
   panel=st.card("e1-c1", "rule", f"🔑 {m('a < b < 10')} פירושו {m('a < b and b < 10')}"))

ex2 = Scene("ex2", "דוגמה: סדר חישוב", [
    P("מה קורה כשיש בביטוי כמה פעולות יחד? יש סדר קבוע.", do=show("e2-code")),
    P("קודם כל ההשוואות. שבע גדול מ-12 הוא שקר. שבע שווה ל-3 הוא שקר. ו-12 גדול מ-10 הוא אמת.",
      do=show("e2-m2", "e2-c1")),
    P("אחר כך not: הופך את השקר הראשון לאמת.", do=show("e2-c2")),
    P("אחר כך and: אמת ושקר נותן שקר.", do=show("e2-c3")),
    P("ובסוף or: שקר או אמת נותן אמת.", do=show("e2-c4", "e2-o1")),
    P("הסדר: השוואות, אחר כך not, אחר כך and, ורק בסוף or. סוגריים יכולים לשנות את הסדר.",
      do=show("e2-c5"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e2-code" class="h">{w_py.code("e2", PREC_SRC, size=32)}</div>'
         + w_py.out("e2-o1", "True", size=32) + '</div>',
   panel=st.card("e2-c1", "ex", f"השוואות: {m('a > b')} = False , {m('a == 3')} = False , {m('b > 10')} = True")
         + st.card("e2-c2", "plain", f"{m('not False')} = {m('True')}")
         + st.card("e2-c3", "plain", f"{m('True and False')} = {m('False')}")
         + st.card("e2-c4", "plain", f"{m('False or True')} = {m('True')}")
         + st.card("e2-c5", "rule", "🔑 השוואות, אחר כך <b>not</b>, אחר כך <b>and</b>, בסוף <b>or</b>"))

ex3 = Scene("ex3", "דוגמה: קיצור דרך", [
    P("עכשיו קיצור דרך. נבדוק אם מחרוזת מתחילה באות a, כשהמחרוזת ריקה.", do=show("e3-code1")),
    P("הצד השמאלי שואל: האורך גדול מאפס. התשובה שקר.", do=show("e3a-m1")),
    P("ב-and כשהצד השמאלי שקר, התוצאה כבר ידועה, ופייתון לא מחשבת את הצד הימני.", do=show("e3-o1", "e3-c1")),
    P("נהפוך את הסדר: קודם נבדוק את התו הראשון.", do=hide("e3-code1", "e3-o1") + show("e3-code2")),
    P("עכשיו הצד השמאלי רץ ראשון, ואין תו באינדקס אפס במחרוזת ריקה.", do=show("e3b-x1")),
    P("פייתון זורקת IndexError, כי היא מחשבת את הצד השמאלי תמיד.", do=show("e3-o2", "e3-c2"),
      say="פייתון זורקת אִינְדֶקְס אֶרוֹר, כי היא מחשבת את הצד השמאלי תמיד."),
    P("לכן שמים את הבדיקה המגִנה בצד שמאל, והבדיקה שעלולה להיכשל בצד ימין.", do=show("e3-c3"), hold=0.5),
], stage='<div class="py-stack"><div class="swap" style="--swap-h:130px;width:760px">' + f'<div id="e3-code1" class="h">{w_py.code("e3a", GUARD_OK, size=32)}</div>'
         + f'<div id="e3-code2" class="h">{w_py.code("e3b", GUARD_BAD, size=32)}</div></div>'
         + w_py.out("e3-o1", "False", size=32) + w_py.out("e3-o2", "IndexError", size=32) + '</div>',
   panel=st.card("e3-c1", "rule", "🔑 שמאל שקר: הצד הימני לא מחושב")
         + st.card("e3-c2", "trap", "⚠️ הצד השמאלי תמיד מחושב ראשון")
         + st.card("e3-c3", "rule", "🔑 שומר בצד שמאל, הבדיקה המסוכנת בצד ימין"))

ex4 = Scene("ex4", "אמת ושקר של ערכים", [
    P("בתנאי אפשר לשים כל ערך, והפונקציה bool מראה אם הוא נחשב אמת או שקר.", do=show("e4-code")),
    P("אפס הוא שקר, וגם None ומחרוזת ריקה. כל השאר אמת.", do=show("e4-r0", "e4-r2", "e4-r4"),
      say="אפס הוא שקר, וגם נוֹן ומחרוזת ריקה. כל השאר אמת."),
    P("חצי הוא אמת, כי הוא לא אפס. מינוס שתיים הוא אמת, כי הוא לא אפס.", do=show("e4-r1", "e4-r5")),
    P("והמחרוזת False היא אמת: היא מחרוזת עם תווים, ולא הערך False.", do=show("e4-r3", "e4-c1"),
      say="והמחרוזת פוֹלְס היא אמת: היא מחרוזת עם תווים, ולא הערך פוֹלְס."),
    P("עוד דבר: and ו-or מחזירים את אחד הצדדים עצמו.", do=hide("e4-code") + show("e4-code2")),
    P("or מחזיר את הצד השמאלי אם הוא אמת, ואחרת את הימני. כאן הוא מחזיר את המחרוזת none.", do=show("e4-oa0", "e4b-m0"),
      say="אוֹר מחזיר את הצד השמאלי אם הוא אמת, ואחרת את הימני. כאן הוא מחזיר את המחרוזת נאן."),
    P("and עם צד שמאלי אמת מחזיר את הימני: yes. ועם צד שמאלי אפס מחזיר אפס.",
      do=show("e4-oa1", "e4-oa2", "e4-c2"), hold=0.5,
      say="אֶנְד עם צד שמאלי אמת מחזיר את הימני: יֶס. ועם צד שמאלי אפס מחזיר אפס."),
], stage='<div class="py-stack"><div class="swap" style="--swap-h:180px;width:700px">' + f'<div id="e4-code" class="h">{w_py.code("e4", TRUTH_SRC, size=32)}</div>'
         + f'<div id="e4-code2" class="h">{w_py.code("e4b", ORAND_SRC, size=32)}</div></div>'
         + '<div style="display:flex;gap:18px">' + "".join(w_py.out(f"e4-oa{k}", ORAND_OUT[k], size=32) for k in range(3)) + '</div></div>',
   panel=w_py.table("e4t", ["v", "bool(v)"], TRUTH_ROWS, size=30)
         + st.card("e4-c1", "trap", "⚠️ המחרוזת <b>\"False\"</b> היא אמת")
         + st.card("e4-c2", "rule", f"🔑 {m('or')} ו-{m('and')} מחזירים <b>צד אחד</b>, לא תמיד True או False"))
ex4.panel = ex4.panel.replace('id="e4t-', 'id="e4-')

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("אורך המילה הוא שלוש. בשורה הראשונה, שלוש קטן מחמש, וזה אמת.", do=show("xc-m2")),
    P("הצד השמאלי של or אמת, ולכן הצד הימני לא מחושב. התו באינדקס תשע לא נבדק, ואין שגיאה.",
      do=show("x-o1")),
    P("בשורה השנייה שלוש גדול מחמש, וזה שקר.", do=hide("xc-m2") + show("xc-m3")),
    P("הצד השמאלי של and שקר, ולכן גם כאן הצד הימני מדולג. התוצאה False, בלי שגיאה.", do=show("x-o2")),
    P("אז התשובה: True ואחר כך False.", do=show("q-ok-ok", "q-x-err", "q-x-tt", "q-x-ff"), hold=0.3),
    P("והמלכודת: לראות את האינדקס תשע ולהסיק שתהיה שגיאה. שגיאה קורית רק אם הצד הזה מחושב.",
      do=show("q-n-err", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=30)}</div>'
         + '<div style="display:flex;gap:18px">' + w_py.out("x-o1", EXAM_OUT[0], size=30)
         + w_py.out("x-o2", EXAM_OUT[1], size=30) + '</div></div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"err": "המלכודת"})
         + st.card("x-c2", "rule", "🔑 מחשבים משמאל; מדלגים על הימני כשהתוצאה ידועה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: and אמת כששני הצדדים אמת, or כשאחד מהם אמת, ו-not הופך.", do=show("r-1")),
    P("הסדר: השוואות, אחר כך not, אחר כך and, ובסוף or.", do=show("r-2")),
    P("פייתון מחשבת משמאל לימין ומדלגת על הצד הימני כשהתוצאה כבר ידועה. כך שומרים מפני שגיאות.", do=show("r-3")),
    P("ואפס, None ומחרוזת ריקה הם שקר. כל השאר, גם המחרוזת \"0\", אמת. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 <b>and</b> שניהם, <b>or</b> אחד מהם, <b>not</b> הופך")
         + st.card("r-2", "rule", "🔑 סדר: השוואות, <b>not</b>, <b>and</b>, <b>or</b>")
         + st.card("r-3", "ex", "קיצור דרך: צד ימין <b>לא מחושב</b> כשהתוצאה ידועה; שומר בצד שמאל")
         + st.card("r-4", "trap", "⚠️ שקר: 0, None, \"\". כל השאר אמת")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
wl.plain_subs(SCENES)
w_py.no_latin(SCENES)
VIDEO = Video("L01", "loops", "ביטויים בוליאניים", SCENES, bank={})
