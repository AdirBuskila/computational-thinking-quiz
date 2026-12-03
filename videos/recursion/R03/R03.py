# -*- coding: utf-8 -*-
"""R03 · הדפסה לפני ואחרי הקריאה — video script (build: tools/video/vid.py R03).

Source: courses/recursion/C03.js (goal: predict the order of the prints when the print is before the recursive call, after
it, or on both sides). Syllabus week 11: reading recursion through its call stack.
This app has NO real exam bank: the exam scenes are "שאלה בסגנון מבחן" (w_py.stem labels them); bank = the plan's anchors.
Exam-style anchors: SAMP-11-Q1 (print before the call, correct option d) and SAMP-11-Q2 (print after the call, correct option
d), non-quiz bank items.
Avoided on purpose: every question of the eight recursion levels (C03: a/b/t/r with n * 10, n * n, "*", x = r(n - 1) + n; the
lesson's own down_up(2)), the boss ids (SAMP-11-Q6/7/9/12/13/15), and SAMP-11-Q3 (the boss-walkthrough question of R08).
Worked examples (own): spell("cat") printing the letters before the call, and the same function with the print after the call.
Every printed line and every call/return comes from really running the code (w_recursion.trace, w_py.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_recursion as wr
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
GO_FN = """def spell(s):
    if s == "":
        return
    print(s[0])
    spell(s[1:])"""
GO_SRC = GO_FN + '\n\nspell("cat")'
w_py.check(GO_SRC, "c\na\nt")
T1 = wr.trace(GO_FN, 'spell("cat")')
assert T1.labels() == ["spell('cat')", "spell('at')", "spell('t')", "spell('')"] and T1.out == ["c", "a", "t"]
# the real order of events: each print comes right after its call starts, before the next call
assert T1.events == [("call", 0), ("out", 0), ("call", 1), ("out", 1), ("call", 2), ("out", 2), ("call", 3),
                     ("ret", 3), ("ret", 2), ("ret", 1), ("ret", 0)]
S1 = wr.run_steps("s1", "c1", T1)

BACK_FN = """def spell_back(s):
    if s == "":
        return
    spell_back(s[1:])
    print(s[0])"""
BACK_SRC = BACK_FN + '\n\nspell_back("cat")'
w_py.check(BACK_SRC, "t\na\nc")
T2 = wr.trace(BACK_FN, 'spell_back("cat")')
assert T2.out == ["t", "a", "c"]
assert T2.events == [("call", 0), ("call", 1), ("call", 2), ("call", 3), ("ret", 3), ("out", 0), ("ret", 2), ("out", 1),
                     ("ret", 1), ("out", 2), ("ret", 0)]
S2 = wr.run_steps("s2", "c2", T2)

# exam-style anchor SAMP-11-Q1 (print before the call)
Q1_FN = """def f(n):
    if n == 0:
        return
    print(n)
    f(n - 1)"""
Q1_SRC = Q1_FN + "\n\nf(3)"
w_py.check(Q1_SRC, "3\n2\n1")
TQ1 = wr.trace(Q1_FN, "f(3)")
assert TQ1.out == ["3", "2", "1"] and TQ1.labels() == ["f(3)", "f(2)", "f(1)", "f(0)"]
SQ1 = wr.run_steps("sa", "ca", TQ1)
Q1_OPTS = [("a", m("3")), ("b", m("1 · 2 · 3")), ("c", m("3 · 2 · 1 · 0")), ("d", m("3 · 2 · 1"))]
assert TQ1.out == ["3", "2", "1"] and " · ".join(TQ1.out) == "3 · 2 · 1"

# exam-style anchor SAMP-11-Q2 (print after the call)
Q2_FN = """def g(n):
    if n == 0:
        return
    g(n - 1)
    print(n)"""
Q2_SRC = Q2_FN + "\n\ng(3)"
w_py.check(Q2_SRC, "1\n2\n3")
TQ2 = wr.trace(Q2_FN, "g(3)")
assert TQ2.out == ["1", "2", "3"] and TQ2.labels() == ["g(3)", "g(2)", "g(1)", "g(0)"]
SQ2 = wr.run_steps("sb", "cb", TQ2)
Q2_OPTS = [("a", m("3 · 2 · 1")), ("b", "אין פלט"), ("c", m("0 · 1 · 2 · 3")), ("d", m("1 · 2 · 3"))]
assert " · ".join(TQ2.out) == "1 · 2 · 3"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבדוק מה קורה כשפונקציה רקורסיבית מדפיסה."),
    P("נראה שהמקום של ה-print חשוב: לפני הקריאה או אחריה, והסדר מתהפך.",
      say="נראה שהמקום של ה-פְּרִינְט חשוב: לפני הקריאה או אחריה, והסדר מתהפך."),
    P("ובסוף נפתור שתי שאלות בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R03 · רקורסיה</div><h1>הדפסה לפני ואחרי הקריאה</h1>'
         '<p>לחזות את סדר ההדפסות כש-print נמצא לפני הקריאה הרקורסיבית, אחריה או משני צדיה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("כל קריאה מבצעת את השורות שלה לפי הסדר, מלמעלה למטה."),
    P("שורה שנמצאת לפני הקריאה הרקורסיבית רצה בדרך למטה, כשהקריאות נפתחות.", do=show("i-c1")),
    P("שורה שנמצאת אחרי הקריאה רצה רק כשהקריאה הפנימית חוזרת, כלומר בדרך חזרה.", do=show("i-c2")),
    P("ובדרך חזרה הקריאות נסגרות בסדר הפוך: הקריאה האחרונה שנפתחה היא הראשונה שנסגרת.", do=show("i-c3")),
    P("זו מחסנית: מי שנכנס אחרון, יוצא ראשון.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 {m('print')} <b>לפני</b> הקריאה: בדרך למטה, בסדר הקריאות")
         + st.card("i-c2", "rule", f"🔑 {m('print')} <b>אחרי</b> הקריאה: בדרך חזרה")
         + st.card("i-c3", "rule", "🔑 בדרך חזרה הסדר <b>הפוך</b>")
         + st.card("i-c4", "ex", "מחסנית: <b>הנכנס אחרון יוצא ראשון</b>")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: הדפסה לפני", [
    P("נתחיל בפונקציה שמדפיסה את האות הראשונה, ואחר כך קוראת לעצמה על שאר המילה.", do=show("e1")),
    P("מקרה הבסיס: מחרוזת ריקה. אין מה להדפיס, והפונקציה חוזרת.", do=wr.mark("e1", None, 1, 2)),
    P("הצעד: קודם הדפסה, ורק אחריה הקריאה הרקורסיבית.", do=hide("e1-m1", "e1-m2") + show("e1-m3", "e1-m4")),
    P("נריץ עם המילה cat. הקריאה הראשונה מקבלת את כל המילה.", do=S1[0],
      say="נריץ עם המילה קֶאט. הקריאה הראשונה מקבלת את כל המילה."),
    P("היא מדפיסה את האות הראשונה, סי, ורק אחר כך קוראת עם שאר המילה.", do=S1[1] + show("c1-w"),
      say="היא מדפיסה את האות הראשונה, סִי, ורק אחר כך קוראת עם שאר המילה."),
    P("הקריאה השנייה מדפיסה אֵיי, וקוראת עם האות האחרונה.", do=S1[2] + S1[3]),
    P("השלישית מדפיסה טי, וקוראת עם מחרוזת ריקה.", do=S1[4] + S1[5]),
    P("הקריאה האחרונה היא הבסיס. היא לא מדפיסה כלום, והקריאות נסגרות.", do=S1[6] + S1[7] + S1[8] + S1[9] + S1[10]),
    P("ההדפסות יצאו בסדר שבו הקריאות נפתחו: סי, איי, טי.", do=show("e1-c1"), hold=0.5,
      say="ההדפסות יצאו בסדר שבו הקריאות נפתחו: סִי, אֵיי, טִי."),
], stage='<div class="py-stack" style="gap:18px">' + w_py.code("e1", GO_SRC, size=28, hidden=True)
         + wr.boxrow(wr.stack("s1", T1, size=26, indent=26), wr.console("c1", T1.out, size=30, hidden=True), gap=60)
         + '</div>',
   panel=st.card("e1-c1", "rule", f"🔑 {m('print')} לפני הקריאה: <b>בסדר הקריאות</b>"))

ex2 = Scene("ex2", "דוגמה: הדפסה אחרי", [
    P("עכשיו נזיז את ה-print שורה אחת למטה, אחרי הקריאה הרקורסיבית.", do=show("e2"),
      say="עכשיו נזיז את ה-פְּרִינְט שורה אחת למטה, אחרי הקריאה הרקורסיבית."),
    P("הקריאות יורדות בדיוק כמו קודם, ועוד אף אחת לא הדפיסה.", do=S2[0] + S2[1] + S2[2] + S2[3] + wr.mark("e2", None, 3)),
    P("הקריאה עם המחרוזת הריקה היא הבסיס, והיא חוזרת.", do=S2[4] + hide("e2-m3") + show("e2-m1", "e2-m2")),
    P("עכשיו הקריאה עם האות טי ממשיכה מהשורה שאחרי הקריאה, ומדפיסה טי.", do=S2[5] + S2[6] + hide("e2-m1", "e2-m2") + show("e2-m4", "c2-w"),
      say="עכשיו הקריאה עם האות טִי ממשיכה מהשורה שאחרי הקריאה, ומדפיסה טִי."),
    P("אחריה הקריאה עם אֵיי, שמדפיסה אֵיי.", do=S2[7] + S2[8]),
    P("ולבסוף הקריאה הראשונה מדפיסה סי.", do=S2[9] + S2[10],
      say="ולבסוף הקריאה הראשונה מדפיסה סִי."),
    P("אותה מילה, ואותן קריאות, אבל המילה יצאה הפוכה: טי, איי, סי.", do=show("e2-c1"), hold=0.5,
      say="אותה מילה, ואותן קריאות, אבל המילה יצאה הפוכה: טִי, אֵיי, סִי."),
], stage='<div class="py-stack" style="gap:18px">' + w_py.code("e2", BACK_SRC, size=28, hidden=True)
         + wr.boxrow(wr.stack("s2", T2, size=26, indent=26), wr.console("c2", T2.out, size=30, hidden=True), gap=60)
         + '</div>',
   panel=st.card("e2-c1", "rule", f"🔑 {m('print')} אחרי הקריאה: <b>בסדר הפוך</b>")
         + st.card("e2-c2", "trap", "⚠️ הבסיס חוזר <b>בלי</b> להדפיס, ולכן אין הדפסה של המחרוזת הריקה"))

exam1 = Scene("exam1", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד? כל מספר מודפס בשורה משלו.", do=show("xa")),
    P("זה הבסיס: כש-n שווה לאפס, חוזרים. הדפסה לפני הקריאה: בדרך למטה.", do=wr.mark("xa", None, 3),
      say="זה הבסיס: כשאֶן שווה לאפס, חוזרים. ההדפסה לפני הקריאה: בדרך למטה."),
    P("הקריאה הראשונה היא עם שלוש. היא מדפיסה שלוש, ואז קוראת עם שתיים.", do=SQ1[0] + SQ1[1] + SQ1[2] + show("ca-w")),
    P("הקריאה עם שתיים מדפיסה שתיים, והקריאה עם אחת מדפיסה אחת.", do=SQ1[3] + SQ1[4]),
    P("הקריאה עם אפס חוזרת בלי להדפיס, ואחריה הקריאות נסגרות.", do=SQ1[5] + SQ1[6] + SQ1[7] + SQ1[8]),
    P("אז הפלט הוא שלוש, שתיים, אחת. בלי אפס.", do=show("q1-ok-d", "q1-x-a", "q1-x-b", "q1-x-c"), hold=0.3),
    P("והמלכודת: להדפיס גם את האפס. אבל הבסיס חוזר מיד, לפני שיש לו מה להדפיס.",
      do=show("q1-n-c", "x1-c"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px">' + w_py.code("xa", Q1_SRC, size=28, hidden=True)
         + wr.boxrow(wr.stack("sa", TQ1, size=26, indent=26), wr.console("ca", TQ1.out, size=30, hidden=True), gap=60)
         + '</div>',
   panel=w_py.stem("מה ידפיס הקוד? כל מספר בשורה משלו")
         + st.options("q1", Q1_OPTS, notes={"c": "הבסיס לא מדפיס"})
         + st.card("x1-c", "rule", "🔑 בסיס עם <b>return</b> בלבד לא מדפיס"))

exam2 = Scene("exam2", "שאלה בסגנון מבחן", [
    P("ועוד שאלה בסגנון מבחן, עם אותו מבנה, אבל ה-print זז אחרי הקריאה.", do=show("xb"),
      say="ועוד שאלה בסגנון מבחן, עם אותו מבנה, אבל ה-פְּרִינְט זז אחרי הקריאה."),
    P("הקריאות יורדות: שלוש, שתיים, אחת, ואפס. עד עכשיו לא הודפס כלום.", do=SQ2[0] + SQ2[1] + SQ2[2] + SQ2[3]),
    P("אפס חוזרת. עכשיו הקריאה עם אחת ממשיכה ומדפיסה אחת.", do=SQ2[4] + SQ2[5] + SQ2[6] + show("cb-w")),
    P("אחריה הקריאה עם שתיים מדפיסה שתיים.", do=SQ2[7] + SQ2[8]),
    P("ולבסוף שלוש מדפיסה שלוש.", do=SQ2[9] + SQ2[10]),
    P("אז הפלט הוא אחת, שתיים, שלוש. הסדר הפוך מסדר הקריאות.", do=show("q2-ok-d", "q2-x-a", "q2-x-b", "q2-x-c"), hold=0.3),
    P("והמלכודת: לקרוא את הקוד מלמעלה למטה ולהדפיס שלוש קודם. אבל הקריאה מחכה עד שהפנימית מסתיימת.",
      do=show("q2-n-a", "x2-c"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px">' + w_py.code("xb", Q2_SRC, size=28, hidden=True)
         + wr.boxrow(wr.stack("sb", TQ2, size=26, indent=26), wr.console("cb", TQ2.out, size=30, hidden=True), gap=60)
         + '</div>',
   panel=w_py.stem("מה ידפיס הקוד? כל מספר בשורה משלו")
         + st.options("q2", Q2_OPTS, notes={"a": "סדר הקריאות"})
         + st.card("x2-c", "rule", "🔑 מדפיסים <b>אחרי</b> החזרה: הסדר הפוך"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כל קריאה מבצעת את השורות שלה לפי הסדר.", do=show("r-1")),
    P("הדפסה לפני הקריאה הרקורסיבית יוצאת בדרך למטה, בסדר הקריאות.", do=show("r-2")),
    P("הדפסה אחרי הקריאה יוצאת בדרך חזרה, בסדר הפוך.", do=show("r-3")),
    P("ומקרה הבסיס מדפיס רק אם יש בו print. נתראה בשלב הבא.", do=show("r-4"), hold=0.6,
      say="ומקרה הבסיס מדפיס רק אם יש בו פְּרִינְט. נתראה בשלב הבא."),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 כל קריאה: שורות <b>לפי הסדר</b>")
         + st.card("r-2", "rule", f"🔑 {m('print')} <b>לפני</b>: בדרך למטה")
         + st.card("r-3", "rule", f"🔑 {m('print')} <b>אחרי</b>: בדרך חזרה, הפוך")
         + st.card("r-4", "trap", "⚠️ בסיס בלי <b>print</b> לא מדפיס")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, exam1, exam2, recap]
w_py.no_latin(SCENES)
VIDEO = Video("R03", "recursion", "הדפסה לפני ואחרי הקריאה", SCENES, bank={"SAMP-11-Q1": "d", "SAMP-11-Q2": "d"})
