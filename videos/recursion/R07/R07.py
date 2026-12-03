# -*- coding: utf-8 -*-
"""R07 · איטרטיבי ↔ רקורסיבי, חיפוש בינארי ובדיקות — video script (build: tools/video/vid.py R07).

Source: courses/recursion/C07.js (goal: convert a simple recursion into a loop and back, follow a recursive binary search and
choose tests that expose a bug). Syllabus week 11: moving between iterative and recursive thinking; AI as a code assistant:
writing tests and criticising the output.
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (w_py.stem labels it), bank={}.
Exam-style question (own, original): contains(lst, x, lo, hi) is a recursive binary search whose base case is lo >= hi instead of
lo > hi; which test input exposes the bug (x = 9 at the end of [1, 3, 5, 7, 9]); the easy tests pass.
Avoided on purpose: every question of the eight recursion levels (C07: is_sorted with lst[2:]; the lesson's fact_r/fact_i and its
bs on [3, 6, 9, 12, 15]), the boss items SAMP-11-Q12 (r(n) = 2n - 1 + r(n - 1) as a loop) and SAMP-11-Q13 (bs on
[1, 4, 6, 9, 13, 20, 25] printing mid).
Worked examples (own): rep(s, k) recursive vs a loop, lead(n) (leading digit) loop vs recursion, find(lst, t, lo, hi) on
[3, 8, 14, 21, 29, 36, 44, 51] with a missing target.
Every output, call, trace row and test result comes from really running the code (w_recursion.trace, w_py.run / trace_table).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_recursion as wr
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
REC_FN = """def rep(s, k):
    if k == 0:
        return ""
    return s + rep(s, k - 1)"""
LOOP_FN = """def rep_loop(s, k):
    out = ""
    for _ in range(k):
        out = out + s
    return out"""
REP_CASES = [('"ab"', 3), ('"x"', 1), ('"ab"', 0), ('"hi "', 2)]
REP_ROWS = []
for a, k in REP_CASES:
    r1 = w_py.run(REC_FN + f"\nprint(repr(rep({a}, {k})))")
    r2 = w_py.run(LOOP_FN + f"\nprint(repr(rep_loop({a}, {k})))")
    assert r1 == r2 and not r1.startswith("EXC"), (a, k)
    REP_ROWS.append([f"{a}, {k}", r1, r2])
assert REP_ROWS[0][1:] == ["'ababab'", "'ababab'"] and REP_ROWS[2][1] == "''"
assert w_py.run(REC_FN + '\nprint(len(rep("a", 5000)))') == "EXC:RecursionError"          # the call stack has a limit
assert w_py.run(LOOP_FN + '\nprint(len(rep_loop("a", 5000)))') == "5000"                  # the loop has none

LEAD_LOOP = """def lead_loop(n):
    while n >= 10:
        n = n // 10
    return n"""
LEAD_REC = """def lead(n):
    if n < 10:
        return n
    return lead(n // 10)"""
assert all(w_py.run(LEAD_LOOP + f"\nprint(lead_loop({v}))") == w_py.run(LEAD_REC + f"\nprint(lead({v}))") for v in (4821, 7, 90, 10, 65432))
T2 = wr.trace(LEAD_REC, "lead(4821)")
assert T2.labels() == ["lead(4821)", "lead(482)", "lead(48)", "lead(4)"] and T2.value == "4"
TR = w_py.trace_table("n = 4821\nwhile n >= 10:\n    n = n // 10", ["n"])
LOOP_N = ["4821"] + [r["n"] for ln, r in TR if ln == 3]                    # n after each pass of the body
assert LOOP_N == ["4821", "482", "48", "4"] == [str(int(c["args"][0])) for c in T2.calls]
LEAD_ROWS = [[v] for v in LOOP_N]
S2 = wr.stack_steps("s2", T2)

FIND_FN = """def find(lst, t, lo, hi):
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if lst[mid] == t:
        return mid
    if lst[mid] < t:
        return find(lst, t, mid + 1, hi)
    return find(lst, t, lo, mid - 1)"""
L8 = [3, 8, 14, 21, 29, 36, 44, 51]
FIND_SRC = FIND_FN + f"\n\nnums = {L8}\nprint(find(nums, 10, 0, len(nums) - 1))"
w_py.check(FIND_SRC, "-1")
T3 = wr.trace(FIND_FN + f"\nnums = {L8}\n", "find(nums, 10, 0, len(nums) - 1)", name="find", shown=("lo", "hi"))
assert T3.labels() == ["find(0, 7)", "find(0, 2)", "find(2, 2)", "find(2, 1)"] and T3.value == "-1", T3.labels()
assert [c["ret"] for c in T3.calls] == ["-1"] * 4
S3 = wr.stack_steps("s3", T3)
mids = [(0 + 7) // 2, (0 + 2) // 2, (2 + 2) // 2]
assert mids == [3, 1, 2] and [L8[i] for i in mids] == [21, 8, 14]           # 21 > 10, 8 < 10, 14 > 10
FIND_TESTS = [("3", "0"), ("51", "7"), ("36", "5"), ("1", "-1"), ("60", "-1"), ("10", "-1")]
for t, want in FIND_TESTS:
    assert w_py.run(FIND_FN + f"\nnums = {L8}\nprint(find(nums, {t}, 0, 7))") == want, t
assert w_py.run(FIND_FN + "\nprint(find([], 5, 0, -1))") == "-1"
FIND_ROWS = [[f"find(nums, {t}, ...)", w] for t, w in FIND_TESTS] + [["find([], 5, 0, -1)", "-1"]]

# exam-style question (own): a base case with >= instead of >
EXAM_FN = """def contains(lst, x, lo, hi):
    if lo >= hi:
        return False
    mid = (lo + hi) // 2
    if lst[mid] == x:
        return True
    if lst[mid] < x:
        return contains(lst, x, mid + 1, hi)
    return contains(lst, x, lo, mid - 1)"""
GOOD_FN = EXAM_FN.replace("lo >= hi", "lo > hi")
LST = [1, 3, 5, 7, 9]
RES = {}
for x in (5, 4, 7, 9):
    bad = w_py.run(EXAM_FN + f"\nprint(contains({LST}, {x}, 0, 4))")
    good = w_py.run(GOOD_FN + f"\nprint(contains({LST}, {x}, 0, 4))")
    RES[x] = (bad, good)
assert RES == {5: ("True", "True"), 4: ("False", "False"), 7: ("True", "True"), 9: ("False", "True")}
assert [x for x, (b, g) in RES.items() if b != g] == [9]
TX = wr.trace(EXAM_FN + f"\nlst = {LST}\n", "contains(lst, 9, 0, 4)", name="contains", shown=("lo", "hi"))
assert TX.labels() == ["contains(0, 4)", "contains(3, 4)", "contains(4, 4)"] and [c["ret"] for c in TX.calls] == ["False"] * 3
SX = wr.stack_steps("xs", TX)
assert w_py.run(GOOD_FN + f"\nprint(contains({LST}, 9, 0, 4))") == "True"
OPTS = [("a", m("contains(lst, 5, 0, 4)")), ("b", m("contains(lst, 4, 0, 4)")), ("c", m("contains(lst, 9, 0, 4)")),
        ("d", m("contains(lst, 7, 0, 4)"))]
EXAM_SHOW = EXAM_FN

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור בין רקורסיה ללולאה, ובחזרה."),
    P("נעקוב אחרי חיפוש בינארי רקורסיבי, ונלמד לבחור בדיקות שחושפות באג."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R07 · רקורסיה</div><h1>איטרטיבי ↔ רקורסיבי, חיפוש בינארי ובדיקות</h1>'
         '<p>להמיר רקורסיה פשוטה ללולאה ולהפך, לעקוב אחרי חיפוש בינארי רקורסיבי ולבחור בדיקות שחושפות באג.</p>',
         layout="title")

idea = Scene("idea", "הרעיון", [
    P("את אותה בעיה אפשר לפתור בשתי דרכים: בלולאה, ובקריאה לעצמנו."),
    P("רקורסיה עם קריאה אחת שמקטינה את הקלט הופכת ללולאה. מקרה הבסיס הוא הערך ההתחלתי.", do=show("i-c1")),
    P("והצעד הרקורסיבי הוא גוף הלולאה. הלולאה חוסכת את מחסנית הקריאות.", do=show("i-c2")),
    P("חיפוש בינארי אפשר לכתוב רקורסיבית: כל קריאה מקבלת טווח, ובודקת את האמצע.", do=show("i-c3")),
    P("וכשכותבים קוד, או מקבלים אותו מכלי AI, בודקים אותו בדיקות שמכוונות למקום שבו הוא עלול להישבר.", do=show("i-c4"),
      hold=0.5, say="וכשכותבים קוד, או מקבלים אותו מכלי אֵיי אַיי, בודקים אותו בדיקות שמכוונות למקום שבו הוא עלול להישבר."),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>מקרה בסיס</b> = ערך התחלתי של הלולאה")
         + st.card("i-c2", "rule", "🔑 <b>צעד</b> = גוף הלולאה, והלולאה בלי מחסנית קריאות")
         + st.card("i-c3", "rule", f"🔑 חיפוש בינארי רקורסיבי: טווח {m('lo')}, {m('hi')} ו-{m('mid')} בכל קריאה")
         + st.card("i-c4", "trap", "⚠️ בדיקה טובה מכוונת <b>לשבירה</b>, לא לדרך הקלה")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: רקורסיה ללולאה", [
    P("נתחיל בפונקציה שחוזרת על מחרוזת k פעמים. קודם הגרסה הרקורסיבית.", do=show("e1"),
      say="נתחיל בפונקציה שחוזרת על מחרוזת קֵיי פעמים. קודם הגרסה הרקורסיבית."),
    P("הבסיס: אפס חזרות, מחרוזת ריקה.", do=wr.mark("e1", None, 1, 2)),
    P("הצעד: מצמידים עותק אחד, וקוראים עם k פחות אחת.", do=hide("e1-m1", "e1-m2") + show("e1-m3"),
      say="הצעד: מצמידים עותק אחד, וקוראים עם קֵיי פחות אחת."),
    P("עכשיו אותה פונקציה בלולאה.", do=show("e1l") + hide("e1-m3")),
    P("הבסיס הפך לערך ההתחלתי: משתנה שמתחיל כמחרוזת ריקה.", do=show("e1-m2") + wr.mark("e1l", None, 1)),
    P("והצעד הפך לגוף הלולאה: מצמידים עותק אחד, k פעמים.", do=hide("e1-m2") + show("e1-m3") + wr.mark("e1l", 1, 2, 3),
      say="והצעד הפך לגוף הלולאה: מצמידים עותק אחד, קֵיי פעמים."),
    P("נריץ את שתיהן על אותם קלטים: אותן תוצאות בכל שורה, גם כשהמספר הוא אפס.",
      do=hide("e1-m3") + show("e1t-r0", "e1t-r1", "e1t-r2", "e1t-r3")),
    P("יש הבדל אחד: ברקורסיה כל חזרה היא קריאה, ולפייתון יש גבול של בערך אלף קריאות.", do=show("e1-c1"),
      say="יש הבדל אחד: ברקורסיה כל חזרה היא קריאה, ולפַּייתוֹן יש גבול של בערך אלף קריאות."),
    P("עם חמשת אלפים חזרות הרקורסיה נכשלת, והלולאה ממשיכה לעבוד.", do=show("e1-o1", "e1-o2"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px">'
         + wr.boxrow(w_py.code("e1", REC_FN, size=22, hidden=True), w_py.code("e1l", LOOP_FN, size=22, hidden=True), gap=30)
         + w_py.table("e1t", ["rep(s, k)", "recursive", "loop"], REP_ROWS, size=22, hidden=True) + '</div>',
   panel=st.card("e1-c1", "trap", "⚠️ <b>~1000</b> קריאות הוא הגבול ברקורסיה, ללולאה אין")
         + w_py.out("e1-o1", "rep: RecursionError", size=26) + w_py.out("e1-o2", "rep_loop: 5000", size=26))

ex2 = Scene("ex2", "דוגמה: מלולאה לרקורסיה", [
    P("עכשיו בכיוון ההפוך: לולאה שמוצאת את הספרה הראשונה של מספר.", do=show("e2")),
    P("כל עוד המספר גדול או שווה לעשר, מוחקים ספרה אחרונה. כשנשאר מספר חד-ספרתי, מחזירים אותו.",
      do=wr.mark("e2", None, 1, 2)),
    P("איך הופכים את זה לרקורסיה? תנאי העצירה של הלולאה הופך לבסיס. המספר קטן מעשר, ומחזירים אותו.",
      do=hide("e2-m1", "e2-m2") + show("e2r") + wr.mark("e2r", None, 1, 2)),
    P("והעדכון של המשתנה הופך לארגומנט של הקריאה: חילוק שלם בעשר.", do=wr.mark("e2r", 2, 3)),
    P("נריץ את הלולאה על ארבעת אלפים שמונה מאות עשרים ואחד, ונרשום את המספר אחרי כל סיבוב: 482, 48 ו-4.",
      do=show("e2t-r0", "e2t-r1", "e2t-r2", "e2t-r3"),
      say="נריץ את הלולאה על ארבעת אלפים שמונה מאות עשרים ואחד, ונרשום את המספר אחרי כל סיבוב: ארבע מאות שמונים ושתיים, ארבעים ושמונה, וארבע."),
    P("עכשיו הרקורסיה, עם אותו קלט. הקריאה הראשונה עם ארבעת אלפים שמונה מאות עשרים ואחד.", do=S2[0]),
    P("אחריה ארבע מאות שמונים ושתיים, ארבעים ושמונה, וארבע.", do=S2[1] + S2[2] + S2[3]),
    P("הלולאה והרקורסיה עברו בדיוק באותם מספרים, ושתיהן נותנות ארבע. רק הדרך שונה.",
      do=S2[4] + S2[5] + S2[6] + S2[7] + show("e2-c1"), hold=0.5),
], stage='<div class="py-stack" style="gap:18px">'
         + wr.boxrow(w_py.code("e2", LEAD_LOOP, size=22, hidden=True), w_py.code("e2r", LEAD_REC, size=22, hidden=True), gap=30)
         + wr.boxrow(w_py.table("e2t", ["n (loop)"], LEAD_ROWS, size=22, hidden=True), wr.stack("s2", T2, size=22, indent=18), gap=50)
         + '</div>',
   panel=st.card("e2-c1", "rule", "🔑 תנאי העצירה ↔ <b>בסיס</b>, העדכון ↔ <b>ארגומנט</b>"))

ex3 = Scene("ex3", "חיפוש בינארי רקורסיבי", [
    P("עכשיו חיפוש בינארי רקורסיבי, ברשימה ממוינת של שמונה מספרים.", do=show("e3")),
    P("כל קריאה מקבלת את הטווח lo ו-hi. מקרה הבסיס: טווח ריק, כש-lo גדול מ-hi, והתשובה מינוס אחת.",
      do=wr.mark("e3", None, 1, 2),
      say="כל קריאה מקבלת את הטווח לוֹ והַאי. מקרה הבסיס: טווח ריק, כשלוֹ גדול מהַאי, והתשובה מינוס אחת."),
    P("אחרת בודקים את האמצע. נמצא, מחזירים את המקום. קטן מדי, ממשיכים בחצי הימני. גדול מדי, בחצי השמאלי.",
      do=hide("e3-m1", "e3-m2") + wr.mark("e3", None, 3, 4, 5, 6, 7, 8)),
    P("נחפש את עשר, שלא ברשימה. הקריאה הראשונה היא על כל הטווח, מאפס עד שבע.", do=S3[0]),
    P("האמצע הוא שלוש, והאיבר שם עשרים ואחד, גדול מעשר. ממשיכים בחצי השמאלי.", do=S3[1]),
    P("הטווח עכשיו מאפס עד שתיים. האמצע הוא אחת, ושם שמונה, קטן מעשר. ממשיכים ימינה.", do=S3[2]),
    P("הטווח הוא רק איבר אחד, שתיים. שם ארבעה עשר, גדול מעשר, ולכן ממשיכים שמאלה.", do=S3[3]),
    P("עכשיו הטווח ריק: התחלה שתיים, סוף אחת. זה הבסיס, והתשובה מינוס אחת.", do=hide("e3-m3", "e3-m4", "e3-m5", "e3-m6", "e3-m7", "e3-m8") + show("e3-m1", "e3-m2")),
    P("הערך חוזר דרך כל הקריאות בלי שינוי: מינוס אחת.", do=S3[4] + S3[5] + S3[6] + S3[7] + show("e3-o")),
    P("עכשיו רשימת בדיקות: הקצוות, ערכים מחוץ לרשימה, ערך שבין איברים, ורשימה ריקה. אלה ששוברות קוד שגוי.",
      do=show("e3t-r0", "e3t-r1", "e3t-r2", "e3t-r3", "e3t-r4", "e3t-r5", "e3t-r6"), hold=0.5),
], stage='<div class="py-stack" style="gap:14px">' + w_py.code("e3", FIND_SRC, size=22, hidden=True)
         + wr.stack("s3", T3, size=22, indent=22) + '</div>',
   panel=w_py.table("e3t", ["test", "result"], FIND_ROWS, size=22, hidden=True)
         + w_py.out("e3-o", "-1", size=30))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: זה חיפוש בינארי רקורסיבי, ויש בו באג אחד. איזו בדיקה תחשוף אותו?", do=show("xc")),
    P("שימו לב לבסיס: הוא מחזיר False כש-lo גדול או שווה ל-hi. בחיפוש הנכון זה רק כש-lo גדול מ-hi.", do=wr.mark("xc", None, 1, 2),
      say="שימו לב לבסיס: הוא מחזיר פוֹלְס כשלוֹ גדול או שווה להַאי. בחיפוש הנכון זה רק כשלוֹ גדול מהַאי."),
    P("כשהטווח הוא איבר אחד, lo שווה ל-hi, והקוד מחזיר False בלי לבדוק את האיבר הזה.", do=show("x-x1"),
      say="כשהטווח הוא איבר אחד, לוֹ שווה להַאי, והקוד מחזיר פוֹלְס בלי לבדוק את האיבר הזה."),
    P("לכן בדיקה שמוצאת את הערך כבר באמצע לא תחשוף כלום. חמש נמצא בקריאה הראשונה.", do=hide("xc-m1", "xc-m2") + show("xc-m3") + show("q-n-a"),
      say="לכן בדיקה שמוצאת את הערך כבר באמצע לא תחשוף כלום. חמש נמצא בקריאה הראשונה."),
    P("וגם ערך שלא קיים, כמו ארבע, מחזיר פוֹלְס בכל מקרה, ולכן לא חושף.", do=show("q-n-b"),
      say="וגם ערך שלא קיים, כמו ארבע, מחזיר פוֹלְס בכל מקרה, ולכן לא חושף."),
    P("נריץ את תשע, האיבר האחרון. הקריאה הראשונה היא מאפס עד ארבע.", do=SX[0]),
    P("האמצע הוא חמש, קטן מתשע. ממשיכים בטווח משלוש עד ארבע.", do=SX[1]),
    P("שבע קטן מתשע, והטווח הופך להיות ארבע עד ארבע: איבר אחד, התשע שלנו.", do=SX[2]),
    P("אבל ארבע גדול או שווה לארבע, ולכן הפונקציה מחזירה False בלי לבדוק את התשע.", do=SX[3] + SX[4] + SX[5] + show("x-o")),
    P("עם התנאי הנכון, אותה בדיקה הייתה מחזירה True. אז תשע חושפת את הבאג.",
      do=show("q-ok-c", "q-x-a", "q-x-b", "q-x-d"), hold=0.3),
    P("והמלכודת: לבחור בדיקות קלות, כמו הערך שבאמצע. הן עוברות גם בקוד שגוי.",
      do=show("x-c2"), hold=0.5),
], stage='<div class="py-stack" style="gap:14px">' + w_py.code("xc", EXAM_SHOW, size=22, hidden=True)
         + wr.stack("xs", TX, size=22, indent=24)
         + st.card("x-x1", "trap", f"⚠️ {m('lo == hi')}: איבר אחד נשאר, והקוד מוותר עליו") + '</div>',
   panel=w_py.stem("איזו בדיקה על הרשימה " + m("[1, 3, 5, 7, 9]") + " תחשוף את הבאג?")
         + st.options("q", OPTS, notes={"a": "נמצא באמצע", "b": "לא קיים"})
         + w_py.out("x-o", "contains(lst, 9, 0, 4) -> False", size=22)
         + st.card("x-c2", "rule", "🔑 בדיקה טובה מכוונת ל<b>קצה</b> של הטווח"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: רקורסיה פשוטה היא לולאה. הבסיס הוא הערך ההתחלתי, והצעד הוא הגוף.", do=show("r-1")),
    P("ולולאה אפשר לכתוב כרקורסיה: תנאי העצירה הוא הבסיס, והעדכון הוא הארגומנט.", do=show("r-2")),
    P("חיפוש בינארי רקורסיבי מקבל טווח, ומחזיר מינוס אחת כשהטווח ריק.", do=show("r-3")),
    P("ובדיקות טובות מכוונות לקצוות. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 בסיס = <b>ערך התחלתי</b>, צעד = <b>גוף הלולאה</b>")
         + st.card("r-2", "rule", "🔑 תנאי עצירה = <b>בסיס</b>, עדכון = <b>ארגומנט</b>")
         + st.card("r-3", "ex", "חיפוש בינארי: טווח <b>lo, hi</b>, בסיס כשהטווח ריק")
         + st.card("r-4", "trap", "⚠️ בדיקות <b>קלות</b> עוברות גם בקוד שגוי")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("R07", "recursion", "איטרטיבי ↔ רקורסיבי, חיפוש בינארי ובדיקות", SCENES, bank={})
