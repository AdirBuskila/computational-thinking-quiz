# -*- coding: utf-8 -*-
"""R08 · אתגר הרקורסיה — boss video script (build: tools/video/vid.py R08).

Source: courses/recursion/C08.js (boss level: returned values, call counts, an unreachable base case, binary search, AI code).
Walkthrough of three exam-style questions (all from the bank, none of them in the boss quiz ids):
  SAMP-11-Q3  print on both sides of the call, h(2) prints 2 1 * 1 2 (correct option d),
  SAMP-11-Q8  total(n) with no base case: RecursionError (correct option d),
  SAMP-11-Q16 an open question: write the recursive count_char(s, c) (bank answer None: open).
This app has NO real exam bank: every scene is an "שאלה בסגנון מבחן" (w_py.stem labels it).
Avoided on purpose: the six boss quiz ids (SAMP-11-Q6/7/9/12/13/15) and every question of the eight recursion levels' own items;
no content twin of a boss item is solved here (no fibonacci, no half_sum, no list_sum with len == 1, no r(n) loop conversion,
no bs on [1, 4, 6, 9, 13, 20, 25]).
Every output, call, error message and variant result below comes from really running the code (w_recursion, w_py).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_recursion as wr
from w_py import m

# ---------------------------------------------------------------- Q3: print on both sides
H_FN = """def h(n):
    if n == 0:
        print("*")
        return
    print(n)
    h(n - 1)
    print(n)"""
H_SRC = H_FN + "\n\nh(2)"
w_py.check(H_SRC, "2\n1\n*\n1\n2")
T1 = wr.trace(H_FN, "h(2)")
assert T1.labels() == ["h(2)", "h(1)", "h(0)"] and T1.out == ["2", "1", "*", "1", "2"]
assert T1.events == [("call", 0), ("out", 0), ("call", 1), ("out", 1), ("call", 2), ("out", 2), ("ret", 2), ("out", 3),
                     ("ret", 1), ("out", 4), ("ret", 0)]
S1 = wr.run_steps("s1", "c1", T1)
Q3_OPTS = [("a", m("2 · 2 · 1 · 1 · *")), ("b", m("2 · 1 · * · 2 · 1")), ("c", m("2 · 1 · *")), ("d", m("2 · 1 · * · 1 · 2"))]
assert " · ".join(T1.out) == "2 · 1 · * · 1 · 2"

# ---------------------------------------------------------------- Q8: no base case
TOT_FN = """def total(n):
    return n + total(n - 1)"""
TOT_SRC = TOT_FN + "\n\nprint(total(3))"
E2 = wr.error_line(TOT_SRC)
assert E2.startswith("RecursionError") and w_py.run(TOT_SRC) == "EXC:RecursionError"
T2 = wr.trace(TOT_FN, "total(3)", max_calls=7)
assert T2.truncated and T2.labels() == ["total(3)", "total(2)", "total(1)", "total(0)", "total(-1)", "total(-2)", "total(-3)"]
S2 = wr.stack_steps("s2", T2)
TOT_FIX = "def total(n):\n    if n == 0:\n        return 0\n    return n + total(n - 1)"
w_py.check(TOT_FIX + "\n\nprint(total(3))", "6")
Q8_OPTS = [("a", m("6")), ("b", m("0")), ("c", m("3")), ("d", "שגיאה: " + m("RecursionError"))]

# ---------------------------------------------------------------- Q16: write count_char
CC_FN = """def count_char(s, c):
    if s == "":
        return 0
    if s[0] == c:
        return 1 + count_char(s[1:], c)
    return count_char(s[1:], c)"""
CC_CALL = '\nprint(count_char("banana", "a"))'
CC_SRC = CC_FN + "\n" + CC_CALL
w_py.check(CC_SRC, "3")
assert w_py.run(CC_FN + '\nprint(count_char("", "a"), count_char("xyz", "a"), count_char("aaa", "a"))') == "0 0 3"
T3 = wr.trace(CC_FN, 'count_char("banana", "a")')
assert T3.n == 7 and [c["ret"] for c in T3.calls] == ["3", "3", "2", "2", "1", "1", "0"]
assert T3.labels()[0] == "count_char('banana', 'a')" and T3.labels()[-1] == "count_char('', 'a')"
S3 = wr.stack_steps("s3", T3)
V_IDX = """def count_char(s, c):
    if s[0] == c:
        return 1 + count_char(s[1:], c)
    if s == "":
        return 0
    return count_char(s[1:], c)"""
R_IDX = w_py.run(V_IDX + '\nprint(count_char("banana", "a"))')
assert R_IDX == "EXC:IndexError"                                         # s[0] on the empty string, before the base
V_SAME = CC_FN.replace("1 + count_char(s[1:], c)", "1 + count_char(s, c)")
assert w_py.run(V_SAME + CC_CALL) == "EXC:RecursionError"      # the same string again: endless
V_NORET = CC_FN.replace("    return count_char(s[1:], c)", "    count_char(s[1:], c)")
assert w_py.run(V_NORET + CC_CALL) == "EXC:TypeError"          # no return in the last line: 1 + None
assert w_py.run(V_NORET + '''
print(count_char("xyz", "a"))''') == "None"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה אתגר הרקורסיה. נפתור יחד שלוש שאלות בסגנון מבחן."),
    P("בכל שאלה נבחר קודם את הכלל שעליו נסתמך, ורק אחר כך נפתור."),
    P("הדפסה משני צדי הקריאה, בסיס חסר, וכתיבת פונקציה רקורסיבית.", hold=0.4),
], stage='<div class="kicker">R08 · רקורסיה</div><h1>אתגר הרקורסיה</h1>'
         '<p>שאלות בגודל מבחן על ערכים מוחזרים, ספירת קריאות, בסיס שלא נתפס, חיפוש בינארי וקוד של AI.</p>', layout="title")

idea = Scene("idea", "הכללים", [
    P("לפני שמתחילים, נזכיר את הכללים שעובדים בכל שאלה בנושא."),
    P("ערכים מוחזרים מחשבים בטבלה או במחסנית, מהבסיס למעלה.", do=show("i-c1")),
    P("הדפסה לפני הקריאה יוצאת בדרך למטה, והדפסה אחריה בדרך חזרה, בסדר הפוך.", do=show("i-c2")),
    P("ספירת קריאות עושים בעץ קריאות. והצעד חייב להגיע בדיוק למקרה הבסיס.", do=show("i-c3")),
    P("וקוד שכלי AI כתב, או שאנחנו כתבנו, בודקים על מקרי קצה: אפס, וקלט ריק.", do=show("i-c4"), hold=0.5,
      say="וקוד שכלי אֵיי אַיי כתב, או שאנחנו כתבנו, בודקים על מקרי קצה: אפס, וקלט ריק."),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 ערכים מוחזרים: <b>מהבסיס למעלה</b>")
         + st.card("i-c2", "rule", f"🔑 {m('print')} לפני הקריאה: בסדר הקריאות. אחריה: <b>הפוך</b>")
         + st.card("i-c3", "rule", "🔑 קריאות: <b>עץ</b>. והצעד חייב <b>להגיע</b> לבסיס")
         + st.card("i-c4", "trap", "⚠️ קוד של AI: בודקים <b>מקרי קצה</b>")
         + '</div>', layout="full")

q1 = Scene("q1", "שאלה 1: הדפסה משני צדדים", [
    P("שאלה ראשונה, בסגנון מבחן: מה ידפיס הקוד? כל ערך בשורה משלו.", do=show("a")),
    P("הכלל: מה שלפני הקריאה הרקורסיבית יוצא בדרך למטה, ומה שאחריה בדרך חזרה.", do=show("a-c")),
    P("הקריאה הראשונה, עם שתיים. היא מדפיסה שתיים, לפני שהיא קוראת.", do=wr.mark("a", None, 4) + S1[0] + S1[1] + show("c1-w")),
    P("הקריאה עם אחת מדפיסה אחת, וקוראת עם אפס.", do=S1[2] + S1[3]),
    P("עם אפס זה הבסיס. הוא מדפיס כוכבית, וחוזר.", do=S1[4] + S1[5] + hide("a-m4") + show("a-m2", "a-m3")),
    P("עכשיו הקריאה עם אחת ממשיכה לשורה שאחרי הקריאה, ומדפיסה אחת שוב.", do=S1[6] + S1[7] + hide("a-m2", "a-m3") + show("a-m6")),
    P("ואחריה הקריאה עם שתיים מדפיסה שתיים שוב. הקריאות נסגרות בסדר הפוך.", do=S1[8] + S1[9] + S1[10]),
    P("אז הפלט הוא שתיים, אחת, כוכבית, אחת, שתיים. סימטרי.", do=show("q1-ok-d", "q1-x-a", "q1-x-b", "q1-x-c"), hold=0.3),
    P("והמלכודת: לחשוב שהחזרה היא באותו סדר כמו הירידה. אבל הקריאה האחרונה שנפתחה, היא הראשונה שנסגרת.",
      do=show("q1-n-b"), hold=0.5),
], stage='<div class="py-stack" style="gap:16px">' + w_py.code("a", H_SRC, size=24, hidden=True)
         + wr.boxrow(wr.stack("s1", T1, size=24, indent=24), wr.console("c1", T1.out, size=28, hidden=True), gap=60) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד? כל ערך בשורה משלו")
         + st.options("q1", Q3_OPTS, notes={"b": "אותו סדר"})
         + st.card("a-c", "rule", "🔑 לפני: בדרך למטה. אחרי: בדרך חזרה, <b>הפוך</b>"))

q2 = Scene("q2", "שאלה 2: בסיס חסר", [
    P("שאלה שנייה: מה ידפיס הקוד?", do=show("b")),
    P("נחפש קודם מקרה בסיס, כלומר תנאי שעוצר את הקריאות. כאן אין אחד.", do=wr.mark("b", None, 1)),
    P("נריץ עם שלוש. הקריאה הראשונה קוראת עם שתיים, ואחר כך אחת.", do=S2[0] + S2[1] + S2[2]),
    P("עם אפס אין שום דבר שעוצר. היא קוראת עם מינוס אחת.", do=S2[3] + S2[4]),
    P("ועם מינוס שתיים, ומינוס שלוש. המספר ממשיך לרדת, ואף קריאה לא מחזירה.", do=S2[5] + S2[6]),
    P("כל קריאה תופסת מקום במחסנית. אחרי בערך אלף קריאות פייתון עוצרת ומדווחת על שגיאה.", do=show("b-con-w", "b-con-0"),
      say="כל קריאה תופסת מקום במחסנית. אחרי בערך אלף קריאות פַּייתוֹן עוצרת ומדווחת על שגיאה."),
    P("אז לא מודפס שש. הפונקציה אף פעם לא מחזירה, ולכן אין מה להדפיס.", do=show("q2-ok-d", "q2-x-a", "q2-x-b", "q2-x-c"), hold=0.3),
    P("והמלכודת: לחשוב שהרקורסיה יודעת לעצור באפס. רק תנאי שכתבנו עוצר אותה.", do=show("q2-n-a", "b-c"), hold=0.5),
    P("עם בסיס אחד, כש-n שווה לאפס מחזירים אפס, התוצאה היא שש.", do=show("b-fix"), hold=0.5,
      say="עם בסיס אחד, כשאֶן שווה לאפס מחזירים אפס, התוצאה היא שש."),
], stage='<div class="py-stack" style="gap:16px">' + w_py.code("b", TOT_SRC, size=24, hidden=True)
         + wr.stack("s2", T2, size=22, indent=20)
         + wr.console("b-con", [E2], size=22, hidden=True) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?")
         + st.options("q2", Q8_OPTS, notes={"a": "אין בסיס"})
         + st.card("b-c", "rule", "🔑 רק <b>תנאי עצירה</b> עוצר רקורסיה")
         + st.card("b-fix", "ex", f"עם בסיס אחד, {m('total(3)')} נותנת <b>6</b>"))

q3 = Scene("q3", "שאלה 3: כתיבת פונקציה", [
    P("שאלה שלישית: לא לבחור, אלא לכתוב. פונקציה רקורסיבית שסופרת כמה פעמים תו מופיע במחרוזת. בלי לולאות.", do=show("c0")),
    P("המפרט: הקלט הוא מחרוזת ותו, והפלט הוא מספר שלם. למשל בננה ואות a: שלוש.", do=show("c0-t"),
      say="המפרט: הקלט הוא מחרוזת ותו, והפלט הוא מספר שלם. למשל המחרוזת בננה והתו אֵיי: שלוש."),
    P("קודם מקרה הבסיס: מחרוזת ריקה. אין בה אף תו, אז מחזירים אפס.", do=show("c-l0", "c-l1", "c-l2")),
    P("עכשיו הצעד: מסתכלים רק על התו הראשון.", do=show("c-l3")),
    P("אם הוא שווה לתו שחיפשנו, סופרים אחד, ומוסיפים את התשובה על שאר המחרוזת.", do=show("c-l4")),
    P("אחרת, לא סופרים כלום, ורק מחזירים את התשובה על שאר המחרוזת.", do=show("c-l5")),
    P("בשתי הקריאות מעבירים את המחרוזת בלי התו הראשון, והיא קצרה באחד. לכן מגיעים לבסיס.", do=show("c-l7")),
    P("נריץ: הקריאה הראשונה עם כל המילה, ואחריה שש קריאות, עד המחרוזת הריקה.", do=sum(S3[:7], [])),
    P("הבסיס מחזיר אפס. הקריאה עם האות a האחרונה מוסיפה אחת.", do=S3[7] + S3[8],
      say="הבסיס מחזיר אפס. הקריאה עם האות אֵיי האחרונה מוסיפה אחת."),
    P("הקריאה עם n מעבירה את אחת הלאה, בלי לשנות. אחריה a, שמוסיפה עוד אחת: שתיים.", do=S3[9] + S3[10],
      say="הקריאה עם אֶן מעבירה את אחת הלאה, בלי לשנות. אחריה אֵיי, שמוסיפה עוד אחת: שתיים."),
    P("שוב n מעבירה, וה-a הראשונה מוסיפה אחת: שלוש.", do=S3[11] + S3[12],
      say="שוב אֶן מעבירה, וה-אֵיי הראשונה מוסיפה אחת: שלוש."),
    P("והקריאה הראשונה, עם b, מעבירה את שלוש הלאה. שבע קריאות: שש אותיות ועוד הבסיס.", do=S3[13] + show("c-o"), hold=0.3,
      say="והקריאה הראשונה, עם בִּי, מעבירה את שלוש הלאה. שבע קריאות: שש אותיות ועוד הבסיס."),
    P("עכשיו שלוש טעויות נפוצות. הראשונה: לבדוק את התו הראשון לפני שבודקים שהמחרוזת ריקה.", do=show("p1"),
      say="עכשיו שלוש טעויות נפוצות. הראשונה: לבדוק את התו הראשון לפני שבודקים שהמחרוזת ריקה. זה נכשל במחרוזת ריקה."),
    P("השנייה: לקרוא שוב עם אותה מחרוזת, במקום עם השאר. אז הקריאות אינסופיות.", do=show("p2")),
    P("והשלישית: לשכוח return בשורה האחרונה, ואז מקבלים None, ובחיבור גם TypeError.", do=show("p3"), hold=0.3,
      say="והשלישית: לשכוח רִיטֶרְן בשורה האחרונה, ואז מקבלים נוֹן, ובחיבור גם טַייפּ אֶרוֹר."),
    P("רק פתרון עם בסיס נכון, בדיקה של התו הראשון, וקריאה על השאר הוא פתרון מלא.", hold=0.5),
], stage='<div class="py-stack" style="gap:14px">'
         + f'<div id="c0" class="h">{w_py.code("c", CC_SRC, size=22, lines_hidden=tuple(range(8)))}</div>'
         + wr.stack("s3", T3, size=20, indent=18) + '</div>',
   panel=f'<div id="c0-t" class="h">{w_py.stem("כתבו פונקציה רקורסיבית " + m("count_char(s, c)") + " (בלי לולאות)")}</div>'
         + w_py.out("c-o", "3", size=30)
         + f'<div id="p1" class="card trap h">⚠️ {m("s[0]")} לפני הבסיס: {m("IndexError")}</div>'
         + f'<div id="p2" class="card trap h">⚠️ קריאה עם {m("s")} במקום {m("s[1:]")}: {m("RecursionError")}</div>'
         + f'<div id="p3" class="card trap h">⚠️ בלי {m("return")} בשורה האחרונה: {m("None")}, ואז {m("TypeError")}</div>'
         )

recap = Scene("recap", "סיכום", [
    P("סיכמנו את האתגר. בכל שאלה קודם בוחרים את הכלל.", do=show("r-1")),
    P("הדפסה משני צדדים: בדרך למטה לפי הסדר, ובדרך חזרה הפוך.", do=show("r-2")),
    P("בסיס חסר או לא נתפס נותן RecursionError, ובדרך כלל רק תנאי עצירה עוצר.", do=show("r-3"),
      say="בסיס חסר או לא נתפס נותן רִיקֶרְז'ן אֶרוֹר, רק תנאי עצירה עוצר רקורסיה."),
    P("וכשכותבים פונקציה: בסיס, ראשון, ורקורסיה על השאר. בהצלחה במבחן.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 קודם <b>הכלל</b>, אחר כך הפתרון")
         + st.card("r-2", "rule", f"🔑 {m('print')} <b>משני צדדים</b>: למטה לפי הסדר, חזרה הפוך")
         + st.card("r-3", "trap", f"⚠️ בלי בסיס: {m('RecursionError')}")
         + st.card("r-4", "ex", "כותבים: <b>בסיס</b>, <b>ראשון</b>, <b>רקורסיה על השאר</b>")
         + '</div>', layout="full")

SCENES = [title, idea, q1, q2, q3, recap]
w_py.no_latin(SCENES)
VIDEO = Video("R08", "recursion", "אתגר הרקורסיה", SCENES, bank={"SAMP-11-Q3": "d", "SAMP-11-Q8": "d", "SAMP-11-Q16": None})
