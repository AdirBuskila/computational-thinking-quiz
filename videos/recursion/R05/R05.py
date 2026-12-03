# -*- coding: utf-8 -*-
"""R05 · רקורסיה על מחרוזות ורשימות — video script (build: tools/video/vid.py R05).

Source: courses/recursion/C05.js (goal: write and follow recursion that splits a string or a list into its first element and
the rest). Syllabus week 11: solving a problem through sub-cases.
This app has NO real exam bank: the exam scenes are "שאלה בסגנון מבחן" (w_py.stem labels them); bank = the plan's anchors.
Exam-style anchors: SAMP-11-Q10 (rev("abcd"), correct option a) and SAMP-11-Q11 (count([3, 1, 3, 3, 2], 3) and count([], 3),
correct option b), non-quiz bank items.
Avoided on purpose: every question of the eight recursion levels (C05: mirror("ab"), evens([3, 8, 5, 2, 6]); the lesson's own
count_a("banana")), the boss ids (SAMP-11-Q6/7/9/12/13/15) and the R08 anchor SAMP-11-Q16 (count_char over "banana").
Worked examples (own): vowels("ocean") on a string, has_neg([4, 7, -2, 9]) on a list (it stops early, before the base case).
Every call, returned value and output comes from really running the code (w_recursion.trace, w_py.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_recursion as wr
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
V_FN = """def vowels(s):
    if s == "":
        return 0
    if s[0] in "aeiou":
        return 1 + vowels(s[1:])
    return vowels(s[1:])"""
V_SRC = V_FN + '\n\nprint(vowels("ocean"))'
w_py.check(V_SRC, "3")
T1 = wr.trace(V_FN, 'vowels("ocean")')
assert T1.labels() == ["vowels('ocean')", "vowels('cean')", "vowels('ean')", "vowels('an')", "vowels('n')", "vowels('')"]
assert [c["ret"] for c in T1.calls] == ["3", "2", "2", "1", "0", "0"]
assert w_py.run('print("ocean"[0], "ocean"[1:])') == "o cean"
S1 = wr.stack_steps("s1", T1)

N_FN = """def has_neg(lst):
    if lst == []:
        return False
    if lst[0] < 0:
        return True
    return has_neg(lst[1:])"""
N_SRC = N_FN + "\n\nprint(has_neg([4, 7, -2, 9]))\nprint(has_neg([3, 5]))"
w_py.check(N_SRC, "True\nFalse")
T2 = wr.trace(N_FN, "has_neg([4, 7, -2, 9])")
assert T2.labels() == ["has_neg([4, 7, -2, 9])", "has_neg([7, -2, 9])", "has_neg([-2, 9])"] and T2.value == "True"
assert [c["ret"] for c in T2.calls] == ["True", "True", "True"]        # stops at the first negative: no call on []
T2b = wr.trace(N_FN, "has_neg([3, 5])")
assert T2b.labels() == ["has_neg([3, 5])", "has_neg([5])", "has_neg([])"] and T2b.value == "False"
S2 = wr.stack_steps("s2", T2)
S2b = wr.stack_steps("s3", T2b)

# exam-style anchor SAMP-11-Q10
REV_FN = """def rev(s):
    if s == "":
        return ""
    return rev(s[1:]) + s[0]"""
REV_SRC = REV_FN + '\n\nprint(rev("abcd"))'
w_py.check(REV_SRC, "dcba")
TA = wr.trace(REV_FN, 'rev("abcd")')
assert TA.labels() == ["rev('abcd')", "rev('bcd')", "rev('cd')", "rev('d')", "rev('')"]
assert [c["ret"] for c in TA.calls] == ["'dcba'", "'dcb'", "'dc'", "'d'", "''"]
SA = wr.stack_steps("sa", TA)
A_OPTS = [("a", m("dcba")), ("b", "שגיאה: " + m("IndexError")), ("c", m("bcda")), ("d", m("abcd"))]
assert w_py.run(REV_FN + '\nprint(rev("abcd")[0:])') == "dcba"
assert w_py.run('print("a" + "bcd"[1:])') == "abcd"[:1] + "cd"            # a one-step reading gives something else than the answer

# exam-style anchor SAMP-11-Q11
CNT_FN = """def count(lst, x):
    if len(lst) == 0:
        return 0
    if lst[0] == x:
        return 1 + count(lst[1:], x)
    return count(lst[1:], x)"""
CNT_SRC = CNT_FN + "\n\nprint(count([3, 1, 3, 3, 2], 3), count([], 3))"
w_py.check(CNT_SRC, "3 0")
TB = wr.trace(CNT_FN, "count([3, 1, 3, 3, 2], 3)")
assert TB.n == 6 and [c["ret"] for c in TB.calls] == ["3", "2", "2", "1", "0", "0"]
assert TB.calls[-1]["label"] == "count([], 3)"
SB = wr.stack_steps("sb", TB)
B_OPTS = [("a", "שגיאה: " + m("IndexError")), ("b", f"{m('3')} ואז {m('0')}"), ("c", f"{m('1')} ואז {m('0')}"),
          ("d", f"{m('3')} ואז {m('None')}")]
assert w_py.run(CNT_FN + "\nprint(count([], 3))") == "0"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד רקורסיה על מחרוזות ועל רשימות."),
    P("נפרק אותן לאיבר הראשון ולשאר, ונעקוב אחרי הקריאות."),
    P("ובסוף נפתור שתי שאלות בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R05 · רקורסיה</div><h1>רקורסיה על מחרוזות ורשימות</h1>'
         '<p>לכתוב ולעקוב אחרי רקורסיה שמפרקת מחרוזת או רשימה לאיבר הראשון ולשאר.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("איך מקטינים מחרוזת או רשימה בכל קריאה? מפרקים אותה לשני חלקים."),
    P("החלק הראשון הוא האיבר הראשון: במחרוזת התו הראשון, ברשימה האיבר הראשון.", do=show("i-c1")),
    P("החלק השני הוא כל השאר, ואותו מעבירים לקריאה הרקורסיבית. הוא קצר באחד.", do=show("i-c2")),
    P("מקרה הבסיס הוא מחרוזת ריקה או רשימה ריקה. אין עוד מה לפרק.", do=show("i-c3")),
    P("והשאלה שמנחה אותנו: מה עושים עם הראשון, ומה מחזירה הרקורסיה על השאר?", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 <b>הראשון</b>: {m('s[0]')} או {m('lst[0]')}")
         + st.card("i-c2", "rule", f"🔑 <b>השאר</b>: {m('s[1:]')} או {m('lst[1:]')}, קצר ב-1")
         + st.card("i-c3", "rule", f"🔑 <b>בסיס</b>: {m('s == \"\"')} או {m('lst == []')}")
         + st.card("i-c4", "ex", "מה עושים עם <b>הראשון</b>? מה מחזירה הרקורסיה על <b>השאר</b>?")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: מחרוזת", [
    P("נספור תנועות, כלומר אותיות שהן א, ה, י, או, בתוך מילה באנגלית.", do=show("e1"),
      say="נספור תנועות, כלומר אותיות מתוך אֵיי, אִי, אַיי, אוֹ, יוּ, בתוך מילה באנגלית."),
    P("הבסיס: מחרוזת ריקה, ואין בה אף תנועה. מחזירים אפס.", do=wr.mark("e1", None, 1, 2)),
    P("אם התו הראשון הוא תנועה, מחזירים אחת ועוד התנועות בשאר המחרוזת.",
      do=hide("e1-m1", "e1-m2") + show("e1-m3", "e1-m4")),
    P("אחרת, התו הראשון לא נספר, ומחזירים רק את התנועות בשאר המחרוזת.", do=hide("e1-m3", "e1-m4") + show("e1-m5")),
    P("נריץ על המילה ocean. הקריאה הראשונה מקבלת את כל המילה.", do=S1[0],
      say="נריץ על המילה אוֹשֶׁן. הקריאה הראשונה מקבלת את כל המילה."),
    P("הקריאה השנייה מקבלת את המילה בלי האות הראשונה. ואחריה עוד אחת, ועוד אחת.", do=S1[1] + S1[2] + S1[3]),
    P("עד שמגיעים למחרוזת עם אות אחת, ואחריה מחרוזת ריקה.", do=S1[4] + S1[5]),
    P("הבסיס מחזיר אפס, ועכשיו הקריאות חוזרות.", do=S1[6] + hide("e1-m5") + show("e1-m1", "e1-m2")),
    P("האות האחרונה, n, לא תנועה, ולכן מחזירים אפס.", do=S1[7],
      say="האות האחרונה, אֶן, לא תנועה, ולכן מחזירים אפס."),
    P("האות a היא תנועה: אחת ועוד אפס, כלומר אחת.", do=S1[8] + hide("e1-m1", "e1-m2") + show("e1-m3", "e1-m4"),
      say="האות אֵיי היא תנועה: אחת ועוד אפס, כלומר אחת."),
    P("האות e היא תנועה: אחת ועוד אחת, כלומר שתיים. האות c לא נספרת, ונשארות שתיים.", do=S1[9] + S1[10],
      say="האות אִי היא תנועה: אחת ועוד אחת, כלומר שתיים. האות סִי לא נספרת, ונשארות שתיים."),
    P("והאות o היא תנועה, ולכן הקריאה הראשונה מחזירה שלוש.", do=S1[11] + show("e1-o"), hold=0.3,
      say="והאות אוֹ היא תנועה, ולכן הקריאה הראשונה מחזירה שלוש."),
    P("בכל קריאה בדקנו רק את התו הראשון, והשאר נשאר לרקורסיה.", do=show("e1-c1"), hold=0.5),
], stage='<div class="py-stack" style="gap:16px">' + w_py.code("e1", V_SRC, size=24, hidden=True)
         + wr.stack("s1", T1, size=24, indent=22) + '</div>',
   panel=w_py.out("e1-o", "3", size=34)
         + st.card("e1-c1", "rule", f"🔑 בודקים את {m('s[0]')}, ומעבירים את {m('s[1:]')} הלאה"))

ex2 = Scene("ex2", "דוגמה: רשימה", [
    P("עכשיו רשימה. הפונקציה בודקת אם יש ברשימה מספר שלילי.", do=show("e2")),
    P("הבסיס: רשימה ריקה. לא מצאנו שלילי, אז מחזירים False.", do=wr.mark("e2", None, 1, 2),
      say="הבסיס: רשימה ריקה. לא מצאנו שלילי, אז מחזירים פוֹלְס."),
    P("אם האיבר הראשון שלילי, מחזירים True ומסיימים מיד.", do=hide("e2-m1", "e2-m2") + show("e2-m3", "e2-m4"),
      say="אם האיבר הראשון שלילי, מחזירים טְרוּ ומסיימים מיד."),
    P("אחרת בודקים את שאר הרשימה.", do=hide("e2-m3", "e2-m4") + show("e2-m5")),
    P("נריץ על ארבע, שבע, מינוס שתיים, תשע. הקריאה הראשונה מקבלת את כל הרשימה.", do=S2[0]),
    P("הראשון הוא ארבע, לא שלילי. קוראים על השאר.", do=S2[1]),
    P("שבע גם לא שלילי. קוראים על מינוס שתיים ותשע.", do=S2[2]),
    P("כאן האיבר הראשון שלילי, ולכן מחזירים True. בלי להמשיך!", do=S2[3] + hide("e2-m5") + show("e2-m3", "e2-m4"),
      say="כאן האיבר הראשון שלילי, ולכן מחזירים טְרוּ. בלי להמשיך!"),
    P("הערך חוזר דרך הקריאות, כמו שהוא: True, True, True.", do=S2[4] + S2[5],
      say="הערך חוזר דרך הקריאות, כמו שהוא: טְרוּ, טְרוּ, טְרוּ."),
    P("שימו לב: הקריאות עם הרשימה הריקה לא קרו בכלל. לא תמיד מגיעים לבסיס.", do=show("e2-c1")),
    P("ברשימה בלי שליליים, כמו שלוש וחמש, כן מגיעים לבסיס, ומחזירים False.", do=show("e2-o2") + S2b[0] + S2b[1] + S2b[2] + S2b[3]
      + S2b[4] + S2b[5], hold=0.3,
      say="ברשימה בלי שליליים, כמו שלוש וחמש, כן מגיעים לבסיס, ומחזירים פוֹלְס."),
    P("בכל קריאה הרשימה מתקצרת באיבר אחד, ולכן זה תמיד נעצר.", do=show("e2-c2"), hold=0.5),
], stage='<div class="py-stack" style="gap:14px">' + w_py.code("e2", N_FN, size=24, hidden=True)
         + wr.boxrow(wr.stack("s2", T2, size=22, indent=18), wr.stack("s3", T2b, size=22, indent=18), gap=40) + '</div>',
   panel=w_py.out("e2-o2", "True\nFalse", size=30)
         + st.card("e2-c1", "trap", "⚠️ <b>return</b> באמצע עוצר את הרקורסיה לפני הבסיס")
         + st.card("e2-c2", "rule", "🔑 כל קריאה <b>מקצרת</b> את הרשימה ב-1"))

exam1 = Scene("exam1", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("xa")),
    P("הבסיס הוא מחרוזת ריקה. אחרת הפונקציה קוראת על השאר, ומצמידה את התו הראשון בסוף.", do=wr.mark("xa", None, 1, 2, 3)),
    P("נפתח את הקריאות: אבגד, בגד, גד, ד, ואז מחרוזת ריקה.", do=sum(SA[:5], []),
      say="נפתח את הקריאות: אֵיי בִּי סִי דִּי, בִּי סִי דִּי, סִי דִּי, דִּי, ואז מחרוזת ריקה."),
    P("הבסיס מחזיר מחרוזת ריקה.", do=SA[5]),
    P("הקריאה עם ד מחזירה ריק ועוד ד, כלומר ד.", do=SA[6], say="הקריאה עם דִּי מחזירה ריק ועוד דִּי, כלומר דִּי."),
    P("עם סי וד: ד ועוד סי. התו הראשון עבר לסוף.", do=SA[7],
      say="עם סִי דִּי: דִּי ועוד סִי. התו הראשון עבר לסוף."),
    P("וכך הלאה, עד שהקריאה הראשונה מחזירה את כל המחרוזת הפוכה.", do=SA[8] + SA[9] + show("x-oa")),
    P("אז התשובה: המחרוזת הפוכה. שגיאה לא נזרקת, כי הבסיס נבדק לפני הגישה לתו הראשון.",
      do=show("qa-ok-a", "qa-x-b", "qa-x-c", "qa-x-d"), hold=0.3),
    P("והמלכודת: לעצור אחרי צעד אחד, ולענות בגד א. צריך לפתוח את כל השרשרת עד הבסיס.",
      do=show("qa-n-c", "xa-c"), hold=0.5,
      say="והמלכודת: לעצור אחרי צעד אחד, ולענות בִּי סִי דִּי אֵיי. צריך לפתוח את כל השרשרת עד הבסיס."),
], stage='<div class="py-stack" style="gap:16px">' + w_py.code("xa", REV_SRC, size=26, hidden=True)
         + wr.stack("sa", TA, size=24, indent=24) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?")
         + st.options("qa", A_OPTS, notes={"c": "צעד אחד בלבד"})
         + w_py.out("x-oa", "dcba", size=30)
         + st.card("xa-c", "rule", "🔑 הבסיס נבדק <b>לפני</b> הגישה ל-s[0]"))

exam2 = Scene("exam2", "שאלה בסגנון מבחן", [
    P("ועוד שאלה בסגנון מבחן, הפעם על רשימה. מה ידפיס הקוד?", do=show("xb")),
    P("הפונקציה סופרת כמה פעמים x מופיע ברשימה. כל קריאה בודקת רק את האיבר הראשון.", do=wr.mark("xb", None, 3, 4, 5),
      say="הפונקציה סופרת כמה פעמים אִקְס מופיע ברשימה. כל קריאה בודקת רק את האיבר הראשון."),
    P("הקריאה הראשונה עם חמישה איברים, ואחריה עוד חמש קריאות, עד הרשימה הריקה.", do=sum(SB[:6], [])),
    P("הרשימה הריקה מחזירה אפס. עכשיו עולים.", do=SB[6]),
    P("שתיים לא שווה לשלוש, ולכן אפס. אחריה שלוש שווה לשלוש, ולכן אחת ועוד אפס: אחת.", do=SB[7] + SB[8]),
    P("אחריה עוד שלוש: שתיים. ואחת לא נספר: עדיין שתיים.", do=SB[9] + SB[10]),
    P("והקריאה הראשונה, עם שלוש בהתחלה: שלוש.", do=SB[11] + show("x-ob")),
    P("הקריאה השנייה עם רשימה ריקה מחזירה אפס מיד, בלי שגיאה. אז: שלוש, ואחריה אפס.",
      do=show("qb-ok-b", "qb-x-a", "qb-x-c", "qb-x-d"), hold=0.3),
    P("והמלכודת: None. הוא היה מתקבל רק אם הבסיס היה return בלי ערך.",
      do=show("qb-n-d", "xb-c"), hold=0.5, say="והמלכודת: נוֹן. הוא היה מתקבל רק אם הבסיס היה רִיטֶרְן בלי ערך."),
], stage='<div class="py-stack" style="gap:12px">' + w_py.code("xb", CNT_SRC, size=22, hidden=True)
         + wr.stack("sb", TB, size=22, indent=16) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?")
         + st.options("qb", B_OPTS, notes={"d": "בסיס עם ערך"})
         + w_py.out("x-ob", "3 0", size=30)
         + st.card("xb-c", "rule", "🔑 בסיס מחזיר <b>0</b>, לא None"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ברקורסיה על מחרוזת או רשימה מפרקים לראשון ולשאר.", do=show("r-1")),
    P("מקרה הבסיס הוא מחרוזת או רשימה ריקה, והוא נבדק לפני שניגשים לראשון.", do=show("r-2")),
    P("שואלים: מה עושים עם הראשון, ומה מחזירה הרקורסיה על השאר.", do=show("r-3")),
    P("ולפעמים return באמצע עוצר הכול לפני הבסיס. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", f"🔑 <b>ראשון</b> ו<b>שאר</b>: {m('s[0]')} ו-{m('s[1:]')}")
         + st.card("r-2", "rule", "🔑 בסיס: <b>ריק</b>, ונבדק קודם")
         + st.card("r-3", "ex", "<b>ראשון</b> + <b>רקורסיה על השאר</b>")
         + st.card("r-4", "trap", "⚠️ <b>return</b> באמצע עוצר לפני הבסיס")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, exam1, exam2, recap]
w_py.no_latin(SCENES)
VIDEO = Video("R05", "recursion", "רקורסיה על מחרוזות ורשימות", SCENES,
              bank={"SAMP-11-Q10": "a", "SAMP-11-Q11": "b"})
