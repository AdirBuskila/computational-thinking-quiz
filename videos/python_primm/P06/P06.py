# -*- coding: utf-8 -*-
"""P06 · print: sep, end ו-f-strings — video script (build: tools/video/vid.py P06).

Source: courses/python_primm/C06.js (goal: predict exactly what print outputs with several values, with sep and end, and with an f-string).
This app has NO real exam bank: the exam scene is an original "שאלה בסגנון מבחן" (bank={}).
Exam-style question (own, original): a = 3; b = "4"; print(a, b, sep="+", end="="); print(a + int(b)); print(f"{b}" * a).
Plan anchor SAMP-04-Q14 (int(3.9), float("2"), str(4) + "1") not used: it is a conversion item (the P05 topic) and close to C05-Q3.
Avoided on purpose: every question of the eight python_primm levels (C06: sep="" on a, b, c; 1, 2, 3 with sep=", "; "x" end="-" then "y";
f"{n} + {n} = {n + n}"; input 5 with f"{x}{x}"; "a", "b", sep="*", end="!" then "c", end="?" then print()), the lesson's own
examples (1, 2, 3 with sep="-"; "a" end="" then "b"; f"{n} * 2 = {n * 2}") and the boss ids ("a", "b", sep="-", end="!" then "c").
Worked examples (own): print("2026", "12", "03", sep="/") and "loading" end="..." then "done" (modify: sep="\\n"); f-strings with
{score + 5}, a missing f, f"{score}%" and f"{name * 2}"; a five-line mix of end="", end="-", sep="" and a bare print() (blank line).
Every output below is produced by really running the code (w_py.run / check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
import w_python_primm as pp

# ---------------------------------------------------------------- code (verified by running it)
EX1_SRC = """print("2026", "12", "03", sep="/")
print("loading", end="...")
print("done")"""
EX1_OUT = w_py.check(EX1_SRC, "2026/12/03\nloading...done").split("\n")
EX1_P1 = w_py.run('print("loading", end="...")')
assert EX1_P1 == "loading..."
EX1_MOD_E = 'print(4, 5, 6, sep="\\n")'
EX1_MOD = w_py.run(EX1_MOD_E)
assert EX1_MOD == "4\n5\n6"

EX2_SRC = """name = "Noa"
score = 87
print(f"{name}: {score + 5} points")
print("{score}")
print(f"{score}%")
print(f"{name * 2}")"""
EX2_OUT = pp.lines(EX2_SRC)
assert EX2_OUT == ["Noa: 92 points", "{score}", "87%", "NoaNoa"]

EX3_SRC = """print("a", end="")
print("b", end="-")
print("c", "d", sep="")
print()
print("e")"""
EX3_O1 = w_py.run(EX3_SRC.split("\n")[0] + "\n" + EX3_SRC.split("\n")[1])
EX3_O2 = w_py.run("\n".join(EX3_SRC.split("\n")[:3]))
EX3_O4 = w_py.run("\n".join(EX3_SRC.split("\n")[:4]))
EX3_OUT = w_py.run(EX3_SRC)
assert (EX3_O1, EX3_O2, EX3_O4, EX3_OUT) == ("ab-", "ab-cd", "ab-cd", "ab-cd\n\ne")
assert w_py.run("print()") == ""            # a bare print() only writes a newline

# exam-style question (own, original)
EXAM_SRC = """a = 3
b = "4"
print(a, b, sep="+", end="=")
print(a + int(b))
print(f"{b}" * a)"""
EXAM_OUT = w_py.check(EXAM_SRC, "3+4=7\n444")
EXAM_P3 = w_py.run("\n".join(EXAM_SRC.split("\n")[:3]))
EXAM_P4 = w_py.run("\n".join(EXAM_SRC.split("\n")[:4]))
assert (EXAM_P3, EXAM_P4) == ("3+4=", "3+4=7")


def lines_txt(out):
    return " ואז ".join(m(x) for x in out.split("\n"))


W_NOEND = w_py.run(EXAM_SRC.replace(', end="="', ""))                      # forgot that end replaces the newline
W_NOSEP = w_py.run(EXAM_SRC.replace(', sep="+"', ""))                      # forgot sep
W_NUM = w_py.run(EXAM_SRC.replace('print(f"{b}" * a)', "print(int(b) * a)"))   # multiplied the number
assert (W_NOEND, W_NOSEP, W_NUM) == ("3+4\n7\n444", "3 4=7\n444", "3+4=7\n12")
pp.distinct(EXAM_OUT, W_NOEND, W_NOSEP, W_NUM)
OPTS = [("noend", lines_txt(W_NOEND)), ("num", lines_txt(W_NUM)), ("ok", lines_txt(EXAM_OUT)), ("nosep", lines_txt(W_NOSEP))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לחזות בדיוק מה print מדפיסה."),
    P("נכיר את sep ואת end, ואת מחרוזת f שמחשבת ביטויים בתוך הטקסט."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">P06 · יסודות פייתון: קרא-חזה-הרץ</div><h1>print: sep, end ו-f-strings</h1>'
         '<p>לחזות בדיוק מה print מדפיסה עם כמה ערכים, עם sep ו-end, ועם f-string.</p>', layout="title")
title.phrases[0].say_override = "בסרטון הזה נלמד לחזות בדיוק מה פְּרִינְט מדפיסה."
title.phrases[1].say_override = "נכיר את סֶפּ ואת אֶנְד, ואת מחרוזת אֶף שמחשבת ביטויים בתוך הטקסט."

idea = Scene("idea", "הרעיון", [
    P("הפונקציה print מדפיסה את הערכים עם רווח ביניהם, ויורדת שורה בסוף.", say="הפונקציה פְּרִינְט מדפיסה את הערכים עם רווח ביניהם, ויורדת שורה בסוף.", do=show("i-c1")),
    P("אפשר לשנות את שניהם. sep הוא מה שבין הערכים.", say="אפשר לשנות את שניהם. סֶפּ הוא מה שבין הערכים.", do=show("i-c2")),
    P("end הוא מה שבסוף. ואם הוא לא ירידת שורה, ה-print הבאה ממשיכה באותה שורה.",
      say="אֶנְד הוא מה שבסוף. ואם הוא לא ירידת שורה, ה-פְּרִינְט הבאה ממשיכה באותה שורה.", do=show("i-c3")),
    P("ומחרוזת f, עם אות f לפני המרכאות, מחשבת כל ביטוי שבתוך סוגריים מסולסלים.",
      say="ומחרוזת אֶף, עם האות אֶף לפני המרכאות, מחשבת כל ביטוי שבתוך סוגריים מסולסלים.", do=show("i-c4")),
    P("בלי ה-f הסוגריים המסולסלים מודפסים כמו שהם.", say="בלי האות אֶף הסוגריים המסולסלים מודפסים כמו שהם.", do=show("i-c5"), hold=0.5),
], stage='<div class="py-stack" style="gap:14px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 ברירת מחדל: רווח <b>בין</b> הערכים, ירידת שורה <b>בסוף</b>")
         + st.card("i-c2", "rule", "🔑 <code>sep=...</code>: מה שמודפס <b>בין</b> הערכים")
         + st.card("i-c3", "rule", "🔑 <code>end=...</code>: מה שמודפס <b>בסוף</b> הקריאה")
         + st.card("i-c4", "ex", "<code>f\"{x + 1}\"</code>: מחשבים את מה שבתוך <code>{ }</code>")
         + st.card("i-c5", "trap", "⚠️ בלי <code>f</code>, <code>\"{x}\"</code> מודפס כפשוטו")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: קרא וחזה", [
    P("קוראים: שלוש הדפסות. הראשונה עם sep, והשנייה עם end.", say="קוראים: שלוש הדפסות. הראשונה עם סֶפּ, והשנייה עם אֶנְד.", do=show("e1-code")),
    P("חוזים: מה מודפס, ובכמה שורות? עצרו את הסרטון וכתבו.", do=show("e1-q"), hold=2.5),
    P("הראשונה: שלושה ערכים, ובין כל שניים קו נטוי. כולם בשורה אחת: שנה, חודש ויום.", do=show("e1-m0", "e1-o0")),
    P("השנייה: במקום ירידת שורה מודפסות שלוש נקודות. לכן אין שורה חדשה.", do=hide("e1-m0") + show("e1-m1", "e1-o1")),
    P("השלישית ממשיכה מאותה נקודה: הפלט הוא loading, שלוש נקודות, ואז done.", say="השלישית ממשיכה מאותה נקודה: הפלט הוא לוֹדִינְג, שלוש נקודות, ואז דאן.",
      do=hide("e1-m1", "e1-o1", "e1-q") + show("e1-m2", "e1-o2")),
    P("ועכשיו שנה: מה קורה אם sep הוא ירידת שורה? עצרו וחזו.", say="ועכשיו שנה: מה קורה אם סֶפּ הוא ירידת שורה? עצרו וחזו.",
      do=hide("e1-m2") + show("e1-c1"), hold=2.5),
    P("כל ערך בשורה משלו: ארבע, חמש, שש.", do=show("e1-o3"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e1-code">{w_py.code("e1", EX1_SRC, size=30)}</div>'
         + w_py.out("e1-o0", EX1_OUT[0], size=30) + w_py.out("e1-o1", EX1_P1, size=30) + w_py.out("e1-o2", EX1_OUT[1], size=30) + '</div>',
   panel=st.card("e1-q", "ex", "✋ חזו: מה מודפס?") + st.card("e1-c1", "ex", f"✏️ שנה: {m(EX1_MOD_E)}")
         + w_py.out("e1-o3", EX1_MOD, size=34))

ex2 = Scene("ex2", "דוגמה: f-string", [
    P("עכשיו מחרוזות f. קוראים: שם, ציון, וארבע הדפסות.", do=show("e2-code")),
    P("חוזים: מה מדפיסה כל שורה? שימו לב מי עם f ומי בלי. עצרו וכתבו.", hold=2.5),
    P("הראשונה: השם, נקודתיים, והציון ועוד חמש מחושב בתוך הסוגריים. תשעים ושתיים.", do=show("e2-m2", "e2-o0")),
    P("השנייה בלי f. הסוגריים המסולסלים מודפסים כפשוטם, ושום דבר לא מחושב.", do=hide("e2-m2") + show("e2-m3", "e2-o1")),
    P("השלישית: הציון, ואחריו סימן אחוז. הסימן מחוץ לסוגריים, ולכן הוא טקסט.", do=hide("e2-m3") + show("e2-m4", "e2-o2")),
    P("והרביעית: הביטוי בתוך הסוגריים הוא מחרוזת כפול שתיים, ולכן השם חוזר פעמיים.", do=hide("e2-m4") + show("e2-m5", "e2-o3")),
    P("בתוך הסוגריים הטיפוס קובע מה הפעולה: מספר מחושב, מחרוזת חוזרת.", do=hide("e2-m5") + show("e2-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e2-code">{w_py.code("e2", EX2_SRC, size=28)}</div>'
         + "".join(w_py.out(f"e2-o{k}", EX2_OUT[k], size=28) for k in range(4)) + '</div>',
   panel=st.card("e2-c1", "rule", "🔑 בתוך <code>{ }</code> הביטוי מחושב לפי הטיפוס שלו"))

ex3 = Scene("ex3", "דוגמה: end, sep ושורה ריקה", [
    P("עוד דוגמה, עם שילוב: end ריק, end עם מקף, sep ריק, ו-print בלי כלום.", say="עוד דוגמה, עם שילוב: אֶנְד ריק, אֶנְד עם מקף, סֶפּ ריק, ו-פְּרִינְט בלי כלום.",
      do=show("e3-code")),
    P("חוזים: מה הפלט המלא, כולל שורות ריקות? עצרו וכתבו.", hold=2.5),
    P("שתי ההדפסות הראשונות נשארות באותה שורה: האות א, ואחריה ב ומקף.", say="שתי ההדפסות הראשונות נשארות באותה שורה: האות אֵיי, ואחריה בִּי ומקף.",
      do=show("e3-m0", "e3-m1", "e3-o1")),
    P("השלישית: שני ערכים בלי כלום ביניהם, ואחריהם ירידת שורה. השורה הראשונה נסגרה.",
      do=hide("e3-m0", "e3-m1") + show("e3-m2", "e3-o2")),
    P("print בלי כלום רק יורדת שורה. מכיוון שהשורה כבר נסגרה, נוצרת שורה ריקה.", say="פְּרִינְט בלי כלום רק יורדת שורה. מכיוון שהשורה כבר נסגרה, נוצרת שורה ריקה.",
      do=hide("e3-m2") + show("e3-m3")),
    P("ובסוף ההדפסה האחרונה: שלוש שורות, והאמצעית ריקה.", do=hide("e3-m3") + show("e3-m4", "e3-o3", "e3-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e3-code">{w_py.code("e3", EX3_SRC, size=30)}</div>' + '</div>',
   panel=w_py.out("e3-o1", EX3_O1, size=34) + w_py.out("e3-o2", EX3_O2, size=34) + w_py.out("e3-o3", EX3_OUT, size=34)
         + st.card("e3-c1", "trap", "⚠️ <code>print()</code> אחרי שורה סגורה = שורה ריקה"))
# the three boxes share one spot on the panel: show only the current one
ex3.phrases[3].do = hide("e3-m0", "e3-m1", "e3-o1") + show("e3-m2", "e3-o2")
ex3.phrases[5].do = hide("e3-m3", "e3-o2") + show("e3-m4", "e3-o3", "e3-c1")

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("קוראים: a הוא מספר, b הוא מחרוזת. ההדפסה הראשונה עם sep ועם end.", say="קוראים: a הוא מספר, b הוא מחרוזת. ההדפסה הראשונה עם סֶפּ ועם אֶנְד."),
    P("עוצרים וחוזים. עצרו את הסרטון וכתבו מה לדעתכם יודפס, שורה אחרי שורה.", hold=2.5),
    P("הראשונה: שלוש, פלוס, ארבע, ובסוף שווה במקום ירידת שורה.", do=show("x-m2", "x-o1")),
    P("השנייה ממשיכה באותה שורה: שלוש ועוד int של ארבע, שבע.", say="השנייה ממשיכה באותה שורה: שלוש ועוד אִינְט של ארבע, שבע.",
      do=hide("x-m2", "x-o1") + show("x-m3", "x-o2")),
    P("השלישית: ה-f רק מכניסה את b, וכפול שלוש חוזר על המחרוזת: ארבע ארבע ארבע.", say="השלישית: האות אֶף רק מכניסה את b, וכפול שלוש חוזר על המחרוזת: ארבע ארבע ארבע.",
      do=hide("x-m3", "x-o2") + show("x-m4", "x-o3")),
    P("התשובה: שלוש ועוד ארבע שווה שבע, ובשורה הבאה ארבע ארבע ארבע.", do=hide("x-m4") + show("q-ok-ok", "q-x-noend", "q-x-num", "q-x-nosep")),
    P("והמלכודת: לשכוח שהקריאה הראשונה לא יורדת שורה, ולקבל שלוש שורות.", do=show("q-n-noend", "x-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code">{w_py.code("x", EXAM_SRC, size=28)}</div>'
         + w_py.out("x-o1", EXAM_P3, size=28) + w_py.out("x-o2", EXAM_P4, size=28) + w_py.out("x-o3", EXAM_OUT, size=28) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("q", OPTS, notes={"noend": "מלכודת"})
         + st.card("x-c2", "rule", "🔑 <code>end</code> מחליף את ירידת השורה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: print שמה רווח בין הערכים וירידת שורה בסוף.", say="לסיכום: פְּרִינְט שמה רווח בין הערכים וירידת שורה בסוף.", do=show("r-1")),
    P("sep מחליף את מה שבין הערכים, ו-end מחליף את מה שבסוף.", say="סֶפּ מחליף את מה שבין הערכים, ואֶנְד מחליף את מה שבסוף.", do=show("r-2")),
    P("מחרוזת f מחשבת כל ביטוי בתוך סוגריים מסולסלים, לפי הטיפוס שלו. בלי f הם מודפסים כפשוטם.",
      say="מחרוזת אֶף מחשבת כל ביטוי בתוך סוגריים מסולסלים, לפי הטיפוס שלו. בלי אֶף הם מודפסים כפשוטם.", do=show("r-3")),
    P("ולפני כל תשובה: קרא, חזה, הרץ, שנה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 ברירת מחדל: רווח בין ערכים, ירידת שורה בסוף")
         + st.card("r-2", "rule", "🔑 <code>sep</code> בין הערכים · <code>end</code> בסוף")
         + st.card("r-3", "trap", "⚠️ <code>f\"{x}\"</code> מחשבת · <code>\"{x}\"</code> בלי f מודפסת כפשוטה")
         + st.card("r-4", "ex", "קרא · חזה · הרץ · שנה")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("P06", "python_primm", "print: sep, end ו-f-strings", SCENES, bank={})
