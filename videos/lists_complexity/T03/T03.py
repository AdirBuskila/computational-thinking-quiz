# -*- coding: utf-8 -*-
"""T03 · שוויון, זהות, כינוי והעתקות — video script (build: tools/video/vid.py T03).

Source: courses/lists_complexity/C03.js (goal: == vs is, aliasing, copying a list correctly, predicting what a function does
to the list it receives). Syllabus week 9: equality, identity, copy. No real exam bank: the exam scene is an original
"שאלה בסגנון מבחן", bank={}.
Exam-style question (own): def grow(lst): lst += [0]; lst = lst + [1]; return lst; a = [3]; b = grow(a); print(a, b)
-> "[3, 0] [3, 0, 1]" (the trap is that += on a list changes the object in place).
Avoided on purpose: every question of the eight levels (C03: a==b/is on [1,2], b[0]=50 on [5,6], b = b + [3] on [1,2],
f(lst) with lst[0] = 100, rows.copy() with cp[1][0] = 5, doubled()), the lesson's examples (a/b/c on [1,2], the
m = [[1,2],[3,4]] shallow copy, add_zero), the bank anchor SAMP-09-Q12 (twin of a[:] / list(a) with b = a) and the boss items
SAMP-09-Q13 (grid.copy()) and SAMP-09-Q7 (deleting in a loop).
Worked examples (own): p = [5, 8], q = p, r = [5, 8] with a memory picture; q.append(1) then q = q + [2]; s.copy() and
b = s then b += [1]; a shallow list(src) of [["a"], ["b"]] with cp[0].append("z").
Every output below comes from really running the code (w_py.run).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_lists_complexity as lc
from w_py import m

# ---------------------------------------------------------------- ex1: == vs is
EQ_SRC = """p = [5, 8]
q = p
r = [5, 8]
print(p == r, p is r, p is q)"""
EQ_OUT = w_py.check(EQ_SRC, "True False True")

# ---------------------------------------------------------------- ex1b: change in place vs a new list
MU_SRC = """p = [5, 8]
q = p
q.append(1)
q = q + [2]
print(p, q)"""
MU_OUT = w_py.check(MU_SRC, "[5, 8, 1] [5, 8, 1, 2]")

# ---------------------------------------------------------------- ex2: copy and +=
CP_SRC = """s = [4, 9]
t = s.copy()
b = s
b += [1]
print(s, t, b)"""
CP_OUT = w_py.check(CP_SRC, "[4, 9, 1] [4, 9] [4, 9, 1]")
assert w_py.run("a = [1]\nb = a\nb += [2]\nprint(a is b)") == "True" and w_py.run("a = [1]\nb = a\nb = b + [2]\nprint(a is b)") == "False"

# ---------------------------------------------------------------- ex3: shallow copy
SH_SRC = """src = [["a"], ["b"]]
cp = list(src)
cp[0].append("z")
print(src)"""
SH_OUT = w_py.check(SH_SRC, "[['a', 'z'], ['b']]")
assert w_py.run('src = [["a"], ["b"]]\ncp = list(src)\nprint(src is cp, src[0] is cp[0])') == "False True"

# ---------------------------------------------------------------- exam-style question (own, original)
EXAM_SRC = """def grow(lst):
    lst += [0]
    lst = lst + [1]
    return lst

a = [3]
b = grow(a)
print(a, b)"""
EXAM_OUT = w_py.check(EXAM_SRC, "[3, 0] [3, 0, 1]")
TAIL = "\n\na = [3]\nb = grow(a)\nprint(a, b)"
V_REB = w_py.run("def grow(lst):\n    lst = lst + [0]\n    lst = lst + [1]\n    return lst" + TAIL)      # += as a new list
V_INP = w_py.run("def grow(lst):\n    lst += [0]\n    lst += [1]\n    return lst" + TAIL)              # both in place
V_NO1 = w_py.run("def grow(lst):\n    lst += [0]\n    return lst" + TAIL)                              # forgets the second line
assert (V_REB, V_INP, V_NO1) == ("[3] [3, 0, 1]", "[3, 0, 1] [3, 0, 1]", "[3, 0] [3, 0]")
assert len({EXAM_OUT, V_REB, V_INP, V_NO1}) == 4
OPTS = [("reb", m(V_REB)), ("inp", m(V_INP)), ("ok", m(EXAM_OUT)), ("no1", m(V_NO1))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבין מה ההבדל בין שוויון לזהות."),
    P("נראה מתי שני שמות מצביעים על אותה רשימה, ואיך מעתיקים נכון."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">T03 · רשימות וסיבוכיות</div><h1>שוויון, זהות, כינוי והעתקות</h1>'
         '<p>להבחין בין == ל-is, לזהות כינוי, להעתיק רשימה נכון ולחזות מה פונקציה עושה לרשימה שקיבלה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("משתנה ברשימה הוא שם שמצביע על אובייקט בזיכרון."),
    P("שווה שווה שואל: האם התוכן זהה? איז שואל: האם זה אותו אובייקט?", do=show("i-c1")),
    P("השמה של שם לשם לא מעתיקה. היא נותנת לאותה רשימה כינוי נוסף.", do=show("i-c2")),
    P("שינוי של אובייקט נראה דרך כל השמות. שם שמופנה מחדש לא משפיע על האחרים.", do=show("i-c3")),
    P("ורשימה שמקבלת פונקציה היא אותה רשימה של הקורא.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", f"🔑 {m('==')}: אותו <b>תוכן</b>? &nbsp; {m('is')}: אותו <b>אובייקט</b>?")
         + st.card("i-c2", "trap", f"⚠️ {m('b = a')} לא מעתיקה: זה <b>כינוי</b>")
         + st.card("i-c3", "rule", "🔑 <b>שינוי</b> אובייקט נראה בכל השמות; <b>הפניה מחדש</b> לא")
         + st.card("i-c4", "ex", "פרמטר רשימה = <b>אותה</b> רשימה של הקורא")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: שוויון וזהות", [
    P("נצייר את הזיכרון. השורה הראשונה יוצרת רשימה, ופִּי הוא שם שמצביע עליה.", do=show("a-code", "ac-m0", "a-m1") + show("a1-n-p")),
    P("השורה השנייה לא יוצרת רשימה חדשה. קיו הוא שם נוסף לאותה רשימה.",
      do=hide("ac-m0") + show("ac-m1", "a1-n-q")),
    P("השורה השלישית כן יוצרת רשימה חדשה, עם אותו תוכן. אר מצביע עליה.",
      do=hide("ac-m1") + show("ac-m2", "a2w", "a2-n-r")),
    P("שני האובייקטים מכילים חמש ושמונה, ולכן פִּי שווה שווה אר: אמת.", do=hide("ac-m2") + show("ac-m3", "a-o1")),
    P("אבל אלה שני אובייקטים שונים, ולכן פִּי איז אר הוא שקר.", do=show("a-c1")),
    P("ופִּי איז קיו הוא אמת, כי זה אותו אובייקט עם שני שמות.", do=show("a-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="a-code" class="h">{w_py.code("ac", EQ_SRC, size=28)}</div>'
         + lc.hbox([lc.memcard("a1", "אובייקט 1".replace("אובייקט", "obj"), [["5", "8"]], ["p", "q"], size=34),
                    f'<div id="a2w" class="h">{lc.memcard("a2", "obj 2", [["5", "8"]], ["r"], size=34)}</div>'], gap=60)
         + w_py.out("a-o1", EQ_OUT, size=32) + '</div>',
   panel=st.card("a-c1", "rule", "🔑 <b>==</b> משווה תוכן, <b>is</b> משווה אובייקט")
         + st.card("a-c2", "ex", "שני שמות לאותו אובייקט: <b>is</b> אמת"))
ex1.stage = ex1.stage.replace('id="a-m1"', 'id="a-m1"')
ex1.phrases[0].do = show("a-code", "ac-m0", "a1-n-p")

ex1b = Scene("ex1b", "דוגמה: שינוי מול רשימה חדשה", [
    P("עכשיו נראה מה קורה כשמשנים. פִּי וקיו שוב מצביעים על אותה רשימה.", do=show("b-code", "bc-m1") + show("b1-n-p", "b1-n-q")),
    P("אפֵּנד משנה את האובייקט עצמו: נוסף איבר אחד.", do=hide("bc-m1") + show("bc-m2") + hide("b1-v0") + show("b1-v1")),
    P("שני השמות מצביעים עליו, ולכן פִּי רואה את השינוי.", do=show("b-c1")),
    P("קיו שווה קיו ועוד רשימה בת איבר אחד. הפלוס יוצר רשימה חדשה לגמרי.",
      do=hide("bc-m2") + show("bc-m3", "b3w")),
    P("קיו מופנה לרשימה החדשה, ופִּי נשאר מצביע על הישנה.", do=hide("b1-n-q") + show("b3-n-q")),
    P("אז מודפס פִּי עם שלושה איברים, וקיו עם ארבעה.", do=hide("bc-m3") + show("b-o1", "b-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="b-code" class="h">{w_py.code("bc", MU_SRC, size=28)}</div>'
         + lc.hbox([lc.memcard("b1", "obj 1", [["5", "8"], ["5", "8", "1"]], ["p", "q"], size=34),
                    f'<div id="b3w" class="h">{lc.memcard("b3", "obj 3", [["5", "8", "1", "2"]], ["q"], size=34)}</div>'], gap=60)
         + w_py.out("b-o1", MU_OUT, size=30) + '</div>',
   panel=st.card("b-c1", "rule", "🔑 <b>שינוי</b> אובייקט נראה דרך כל השמות")
         + st.card("b-c2", "trap", f"⚠️ {m('q = q + [2]')} <b>מפנה</b> את q לרשימה חדשה; p לא מושפע"))

ex2 = Scene("ex2", "דוגמה: העתקה ופלוס שווה", [
    P("איך מעתיקים באמת? מתודת קופי יוצרת רשימה חדשה עם אותם איברים.", do=show("c-code", "cc-m1", "c1-n-s", "c2w", "c2-n-t"),
      say="איך מעתיקים באמת? המתודה קוֹפִּי יוצרת רשימה חדשה עם אותם איברים."),
    P("בי הוא שוב כינוי לאותה רשימה של אס.", do=hide("cc-m1") + show("cc-m2", "c1-n-b")),
    P("עכשיו פלוס שווה על רשימה. היא לא יוצרת רשימה חדשה: היא מרחיבה את הקיימת.",
      do=hide("cc-m2") + show("cc-m3") + hide("c1-v0") + show("c1-v1"),
      say="עכשיו ועוד שווה על רשימה. היא לא יוצרת רשימה חדשה: היא מרחיבה את הקיימת."),
    P("לכן אס רואה את האחד, כי בי ואס הם אותו אובייקט.", do=show("c-c1")),
    P("והעותק, טי, לא השתנה, כי הוא אובייקט נפרד.", do=hide("cc-m3") + show("c-o1", "c-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="c-code" class="h">{w_py.code("cc", CP_SRC, size=28)}</div>'
         + lc.hbox([lc.memcard("c1", "obj 1", [["4", "9"], ["4", "9", "1"]], ["s", "b"], size=34),
                    f'<div id="c2w" class="h">{lc.memcard("c2", "obj 2", [["4", "9"]], ["t"], size=34)}</div>'], gap=60)
         + w_py.out("c-o1", CP_OUT, size=30) + '</div>',
   panel=st.card("c-c1", "trap", f"⚠️ {m('b += [1]')} <b>משנה</b> את הרשימה, ו-{m('b = b + [1]')} יוצרת חדשה")
         + st.card("c-c2", "rule", f"🔑 עותק: {m('s.copy()')}, {m('list(s)')} או {m('s[:]')}"))
ex2.stage = ex2.stage.replace('id="c1-n-s"', 'id="c1-n-s"')
ex2.phrases[0].do = show("c-code", "cc-m1", "c1-n-s")
ex2.phrases[0].do += show("c2w", "c2-n-t")

ex3 = Scene("ex3", "דוגמה: עותק רדוד", [
    P("ומה אם איברי הרשימה הם בעצמם רשימות? נבנה רשימה של שתי רשימות קטנות.", do=show("d-code", "dc-m0", "d-mem")),
    P("ליסט יוצרת רשימה חיצונית חדשה, אבל התאים שלה מצביעים על אותן רשימות פנימיות.", do=hide("dc-m0") + show("dc-m1", "d-cp"),
      say="ליסט יוצרת רשימה חיצונית חדשה, אבל התאים שלה מצביעים על אותן רשימות פנימיות."),
    P("זה עותק רדוד: רק השכבה החיצונית הועתקה.", do=show("d-c1")),
    P("אפֵּנד לרשימה הפנימית הראשונה של העותק משנה אובייקט משותף.", do=hide("dc-m1") + show("dc-m2") + hide("dA-v0") + show("dA-v1")),
    P("לכן גם המקור רואה את הזד. מודפס שתי רשימות, והראשונה כבר ארוכה יותר.", do=hide("dc-m2") + show("dc-m3", "d-o1", "d-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="d-code" class="h">{w_py.code("dc", SH_SRC, size=28)}</div>'
         + lc.hbox([
             '<div style="display:flex;flex-direction:column;gap:18px">'
             + lc.memcard("dO", "outer 1", [["→ A", "→ B"]], ["src"], shown=("src",), size=28)
             + f'<div id="d-cp" class="h">{lc.memcard("dP", "outer 2", [["→ A", "→ B"]], ["cp"], shown=("cp",), size=28)}</div></div>',
             '<div style="display:flex;flex-direction:column;gap:18px">'
             + lc.memcard("dA", "A", [["'a'"], ["'a'", "'z'"]], [], size=28)
             + lc.memcard("dB", "B", [["'b'"]], [], size=28) + '</div>'], gap=70).replace('class="lc-row" id="dO-v0"', 'class="lc-row" id="dO-v0"')
         + w_py.out("d-o1", SH_OUT, size=30) + '</div>',
   panel=st.card("d-c1", "rule", "🔑 עותק <b>רדוד</b>: החיצונית חדשה, הפנימיות <b>משותפות</b>")
         + st.card("d-c2", "trap", "⚠️ שינוי בתוך רשימה פנימית נראה גם במקור"))
ex3.stage = ex3.stage.replace('id="d-mem"', 'id="d-mem"')
ex3.phrases[0].do = show("d-code", "dc-m0")

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("הפונקציה מקבלת רשימה. הקריאה שולחת אליה את אותה רשימה של הקורא, ולא עותק.", do=show("x1-n-a", "x1-n-lst", "xc-m6")),
    P("השורה הראשונה בפונקציה היא ועוד שווה. היא מרחיבה את הרשימה במקום.", do=hide("xc-m6") + show("xc-m1") + hide("x1-v0") + show("x1-v1")),
    P("לכן הרשימה של הקורא כבר ארוכה: שלוש ואפס.", do=hide("xc-m1")),
    P("השורה השנייה היא השמה עם פלוס. היא יוצרת רשימה חדשה, ולפרמטר מופנה אליה.", do=show("xc-m2", "x2w") + hide("x1-n-lst") + show("x2-n-lst")),
    P("הפונקציה מחזירה את החדשה, ובי מצביע עליה: שלוש, אפס, אחד.", do=hide("xc-m2") + show("xc-m3", "x2-n-b")),
    P("אז מודפס אי: שלוש ואפס, ואחריה בי: שלוש, אפס, אחד.", do=hide("xc-m3") + show("x-o1", "q-ok-ok", "q-x-reb", "q-x-inp", "q-x-no1"), hold=0.3),
    P("והמלכודת: לחשוב שועוד שווה יוצרת רשימה חדשה, ואז אי נשארת כמו שהייתה.",
      do=show("q-n-reb", "x-c1"), hold=0.5,
      say="והמלכודת: לחשוב שֶ ועוד שווה יוצרת רשימה חדשה, ואז אֵיי נשארת כמו שהייתה."),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=26)}</div>'
         + lc.hbox([lc.memcard("x1", "obj 1", [["3"], ["3", "0"]], ["a", "lst"], size=30),
                    f'<div id="x2w" class="h">{lc.memcard("x2", "obj 2", [["3", "0", "1"]], ["lst", "b"], size=30)}</div>'], gap=60)
         + w_py.out("x-o1", EXAM_OUT, size=30) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"reb": "המלכודת"})
         + st.card("x-c1", "trap", f"⚠️ {m('+=')} על רשימה משנה את האובייקט"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: שווה שווה משווה תוכן, ואיז משווה אובייקט.", do=show("r-1")),
    P("השמה של שם לשם יוצרת כינוי, ושינוי נראה דרך כל השמות.", do=show("r-2")),
    P("עותק אמיתי הוא קופי, ליסט או חיתוך מלא, אבל הוא רדוד: הרשימות הפנימיות משותפות.", do=show("r-3"),
      say="עותק אמיתי הוא קוֹפִּי, לִיסְט או חיתוך מלא, אבל הוא רדוד: הרשימות הפנימיות משותפות."),
    P("ופונקציה שמקבלת רשימה יכולה לשנות אותה, אבל השמה חדשה לפרמטר מנתקת אותו. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", f"🔑 {m('==')} תוכן, {m('is')} אובייקט")
         + st.card("r-2", "rule", "🔑 <b>שינוי</b> נראה בכל הכינויים; <b>השמה חדשה</b> לא")
         + st.card("r-3", "ex", "עותק <b>רדוד</b>: רק השכבה החיצונית חדשה")
         + st.card("r-4", "trap", "⚠️ <b>+=</b> משנה במקום; <b>= ... +</b> יוצרת חדשה")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex1b, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("T03", "lists_complexity", "שוויון, זהות, כינוי והעתקות", SCENES, bank={})
