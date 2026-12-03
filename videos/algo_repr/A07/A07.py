# -*- coding: utf-8 -*-
"""A07 · רמות הפשטה, מפרש ומהדר — video script (build: tools/video/vid.py A07).

Source: courses/algo_repr/C07.js (goal: order the abstraction levels of a computer, tell interpreter from compiler, predict
when a Python error appears: runtime error only when its line runs, syntax error before anything runs).
No real exam bank: the exam scene is an original "שאלה בסגנון מבחן", bank={}.
Exam-style question (own): x = 5; if x > 10: print(1 / 0); print("done") -> prints done, no error (the error line never runs).
Avoided on purpose: every question of the eight algo_repr levels (C07: the ordering question, compiler vs interpreter
wording, start/x/0/end, hello/x+1 SyntaxError, machine-language statement) and the lesson's own example (a / 1 / 0 / b).
The ladder is shown top-down with a bytecode level added and each level explained by what it hides (the ordering itself is
lesson content).
Worked examples (own): total = price + tax and its bytecode (compile + instructions, really computed on the build machine);
print("one") / int("x7") / print("two") -> ValueError after "one"; print("start") / if 3 > 2 (no colon) -> SyntaxError, nothing printed.
Every output and error name is produced by really running the code (w_algo_repr.run_full).
"""
import dis
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m
from w_algo_repr import run_full, clean_subs

# ---------------------------------------------------------------- example 1: one line, its steps
LINE_SRC = """price = 40
tax = 7
total = price + tax
print(total)"""
LINE_OUT = w_py.check(LINE_SRC, "47")
ins = [i for i in dis.get_instructions(compile("total = price + tax", "<line>", "exec"))
       if i.opname not in ("RESUME", "RETURN_VALUE", "RETURN_CONST", "NOP", "CACHE")]
assert len(ins) == 4 and [i.opname for i in ins][0] == "LOAD_NAME" and ins[-1].opname == "STORE_NAME", [i.opname for i in ins]
assert [i.argrepr for i in ins if i.opname != "BINARY_OP"][:2] == ["price", "tax"] and ins[-1].argrepr == "total"
BC_ROWS = [[i.opname, i.argrepr] for i in ins]

# ---------------------------------------------------------------- example 2: a runtime error
RT_SRC = """print("one")
print(int("x7"))
print("two")"""
RT_OUT, RT_ERR = run_full(RT_SRC)
assert RT_OUT == "one" and RT_ERR == "ValueError"

# ---------------------------------------------------------------- example 3: a syntax error
SY_SRC = """print("start")
if 3 > 2
    print("yes")"""
SY_OUT, SY_ERR = run_full(SY_SRC)
assert SY_OUT == "" and SY_ERR == "SyntaxError"
SY_FIXED = SY_SRC.replace("if 3 > 2\n", "if 3 > 2:\n")
assert run_full(SY_FIXED) == ("start\nyes", "")
CMP_ROWS = [["ValueError", "when the line runs", "yes: one"], ["SyntaxError", "before anything runs", "no"]]

# ---------------------------------------------------------------- exam-style question (own)
EXAM_SRC = """x = 5
if x > 10:
    print(1 / 0)
print("done")"""
EXAM_OUT, EXAM_ERR = run_full(EXAM_SRC)
assert EXAM_OUT == "done" and EXAM_ERR == ""
assert run_full("print(1 / 0)")[1] == "ZeroDivisionError"                 # the line is bad, but only if it runs
assert run_full(EXAM_SRC.replace("x = 5", "x = 50")) == ("", "ZeroDivisionError")
EX_OPTS = [("t1", f"יודפס {m('done')} ואחריו תופיע שגיאה"), ("ok", f"יודפס {m('done')}, ולא תופיע שגיאה"),
           ("t2", f"תופיע {m('ZeroDivisionError')} ולא יודפס דבר"), ("t3", f"תופיע {m('SyntaxError')} ולא יודפס דבר")]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעלה ונרד בין רמות ההפשטה של מחשב."),
    P("נבין מה עושה מפרש, ומתי פייתון מגלה שגיאה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">A07 · חשיבה אלגוריתמית</div><h1>רמות הפשטה, מפרש ומהדר</h1>'
         '<p>לסדר את רמות ההפשטה של מחשב ולחזות מתי מופיעה שגיאה בתוכנית פייתון.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("מחשב בנוי משכבות. כל שכבה מסתירה את הפרטים של השכבה שמתחתיה, וזו הפשטה."),
    P("למעלה כותבים בפייתון: שפה עילית, שקל לאדם לקרוא.", do=show("i-c1")),
    P("פייתון מתרגמת את השורות לבייטקוד: צעדים קטנים בשפת ביניים.", do=show("i-c2")),
    P("בסוף מגיעים לשפת מכונה: פקודות בינאריות שהמעבד מבצע, והן שונות בין משפחות מעבדים.", do=show("i-c3")),
    P("המעבד בנוי ממעגלים, המעגלים משערים לוגיים, והשערים מטרנזיסטורים: מתגים חשמליים.", do=show("i-c4")),
    P("מי שכותב קוד לא צריך להכיר טרנזיסטורים. בזה כוחה של ההפשטה.", do=show("i-c5"), hold=0.5),
], stage='<div class="py-stack" style="gap:14px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>שפה עילית</b> (פייתון): קריאה לאדם")
         + st.card("i-c2", "ex", "<b>בייטקוד</b>: צעדים קטנים, שפת ביניים של פייתון")
         + st.card("i-c3", "ex", "<b>שפת מכונה</b>: פקודות בינאריות למעבד")
         + st.card("i-c4", "ex", "<b>מעבד, מעגלים ושערים</b> לוגיים, ובתחתית <b>טרנזיסטורים</b>")
         + st.card("i-c5", "rule", "🔑 כל רמה <b>מסתירה</b> את הפרטים של זו שמתחתיה")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: שורה ובייטקוד", [
    P("נסתכל על תוכנית קצרה: מחיר ומס, והסכום ביניהם.", do=show("a-code", "a-m2")),
    P("שורה אחת בפייתון, אבל המחשב לא מבצע אותה בבת אחת. פייתון מפרקת אותה לצעדים קטנים.", do=show("a-tb")),
    P("קודם טוענים את המחיר, אחר כך טוענים את המס.", do=show("a-r0", "a-r1")),
    P("אחר כך מחברים את שני הערכים שנטענו.", do=show("a-r2")),
    P("ובסוף שומרים את התוצאה בשם סך הכול.", do=show("a-r3")),
    P("בהרצה מודפס ארבעים ושבע. את הצעדים האלה בפייתון רואים בכלי שמציג בייטקוד.",
      do=show("a-o1", "a-m3"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="a-code" class="h">{w_py.code("a", LINE_SRC, size=30)}</div>'
         + f'<div id="a-tb" class="h">{w_py.table("at", ["step", "arg"], BC_ROWS, size=30)}</div>' + w_py.out("a-o1", LINE_OUT, size=30) + '</div>',
   panel=st.card("a-c1", "rule", "🔑 שורה אחת = כמה <b>צעדים קטנים</b>"))
ex1.stage = ex1.stage.replace('id="at-', 'id="a-')
ex1.panel = st.card("a-c1", "rule", "🔑 שורה אחת = כמה <b>צעדים קטנים</b>") + st.card("a-c2", "ex", f"הצעדים של {m('total = price + tax')}")
ex1.phrases[1].do += show("a-c2")
ex1.phrases[-1].do += show("a-c1")

ex2 = Scene("ex2", "דוגמה: שגיאת ריצה", [
    P("מפרש קורא פקודה אחת, מתרגם ומבצע אותה, ורק אז עובר לבאה. כמו מתורגמן בזמן אמת.", do=show("b-c1")),
    P("נראה תוכנית עם שלוש שורות, כשהשנייה שגויה.", do=show("b-code")),
    P("השורה הראשונה רצה בלי בעיה, ומודפס אחת.", do=show("b-m0", "b-o1")),
    P("בשורה השנייה מנסים להפוך את הטקסט איקס שבע למספר. זה לא מספר, ונזרקת שגיאה.",
      do=hide("b-m0") + show("b-x1", "b-c2"),
      say="בשורה השנייה מנסים להפוך את הטקסט אִקְס שבע למספר. זה לא מספר, ונזרקת שגיאה."),
    P("התוכנית נעצרת כאן. השורה השלישית אף פעם לא רצה.", do=show("b-x2", "b-c3")),
    P("זו שגיאת ריצה: השורות שלפניה כבר רצו, והפלט שלהן כבר הופיע.", do=show("b-c4"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="b-code" class="h">{w_py.code("b", RT_SRC, size=34, tags={2: "לא רצה"})}</div>'
         + w_py.out("b-o1", RT_OUT, size=34) + '</div>',
   panel=st.card("b-c1", "ex", "מפרש: <b>שורה אחר שורה</b>, מתרגם ומבצע")
         + st.card("b-c2", "trap", f"⚠️ {RT_ERR}: אי אפשר להפוך ״x7״ למספר")
         + st.card("b-c3", "ex", "שורה 3 לא רצה")
         + st.card("b-c4", "rule", "🔑 שגיאת ריצה: מה שלפניה <b>כבר רץ</b>"))
ex2.phrases[4].do += show("b-t2")

ex3 = Scene("ex3", "דוגמה: שגיאת תחביר", [
    P("עכשיו תוכנית אחרת: בשורה השנייה חסרות נקודותיים אחרי התנאי.", do=show("c-code", "c-x1")),
    P("הפעם לא יודפס כלום, אפילו לא השורה הראשונה, שהיא תקינה לגמרי.", do=show("c-o1", "c-c1")),
    P("הסיבה: פייתון קוראת קודם את כל הקובץ, ומתרגמת אותו לבייטקוד. רק אחר כך מריצים.", do=show("c-c2")),
    P("בשלב הקריאה היא מגלה שהמשפט לא כתוב נכון, ועוצרת לפני שהרצה התחילה. זו שגיאת תחביר.",
      do=show("c-tb")),
    P("נשווה: שגיאת ריצה מתגלה בשורה שלה, ושורות קודמות כבר פעלו. שגיאת תחביר מתגלה מראש.", do=show("c-r0", "c-r1")),
    P("מי שתיקן את הנקודותיים רואה: התוכנית רצה, ומדפיסה גם את השורה הראשונה.", do=show("c-c3"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="c-code" class="h">{w_py.code("c", SY_SRC, size=34)}</div>'
         + f'<div id="c-o1" class="py-out h" dir="ltr" style="font-size:30px">{SY_ERR}</div>'
         + f'<div id="c-tb" class="h">{w_py.table("ct", ["error", "found", "earlier lines ran"], CMP_ROWS, size=26)}</div></div>',
   panel=st.card("c-c1", "trap", "⚠️ שורה 1 תקינה, ובכל זאת <b>לא יודפס כלום</b>")
         + st.card("c-c2", "rule", "🔑 שגיאת תחביר: נתפסת <b>לפני</b> שאיזו שורה רצה")
         + st.card("c-c3", "ex", "אחרי תיקון: מודפסים <b>start</b> ו-<b>yes</b>"))
ex3.stage = ex3.stage.replace('id="ct-', 'id="c-')

ex4 = Scene("ex4", "מהדר ומפרש", [
    P("יש שתי דרכים לתרגם תוכנית. הראשונה כמו תרגום של ספר שלם לפני שמוציאים אותו לאור.", do=show("d-c1")),
    P("זה מהדר: מתרגם את כל התוכנית מראש, ומייצר קובץ שאפשר להריץ שוב ושוב.", do=show("d-c2")),
    P("הדרך השנייה כמו מתורגמן בשיחה: תרגום משפט אחר משפט, תוך כדי הדיבור.", do=show("d-c3")),
    P("זה מפרש. פייתון עובדת בדרך הזו: קוראת פקודה, מבצעת אותה, ועוברת לבאה.", do=show("d-c4")),
    P("שימו לב לפרט: לפני ההרצה פייתון עושה בדיקה ראשונה של התחביר. לכן שגיאת תחביר מתגלה מיד.", do=show("d-c5"), hold=0.5),
], stage='<div class="py-stack" style="gap:16px;max-width:1500px;margin:auto">'
         + st.card("d-c1", "ex", "תרגום של <b>ספר שלם</b> מראש, ואז קוראים")
         + st.card("d-c2", "rule", "🔑 <b>מהדר</b>: כל התוכנית מראש, קובץ להרצה חוזרת")
         + st.card("d-c3", "ex", "<b>מתורגמן</b> בשיחה: משפט אחר משפט")
         + st.card("d-c4", "rule", "🔑 <b>מפרש</b>: פקודה, ביצוע, וממשיכים")
         + st.card("d-c5", "trap", "⚠️ קודם בודקים תחביר, ורק אז מריצים")
         + '</div>', layout="full")

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה יקרה כשמריצים את התוכנית?", do=show("x-code")),
    P(f"בשורה האחרונה מודפס {m('done')}, ובתוך התנאי יש חלוקה באפס.", do=show("x-x2"),
      say="בשורה האחרונה מודפס דאן, ובתוך התנאי יש חלוקה באפס."),
    P("קודם בודקים את התחביר: כל השורות כתובות נכון, אז אין שגיאת תחביר.", do=hide("x-x2") + show("x-m0", "x-m1", "x-m2", "x-m3")),
    P("עכשיו מריצים. איקס הוא חמש, והתנאי שואל אם חמש גדול מעשר.", do=hide("x-m2", "x-m3") + show("x-m0", "x-m1"),
      say="עכשיו מריצים. אִקְס הוא חמש, והתנאי שואל אם חמש גדול מעשר."),
    P("התשובה היא לא, ולכן הגוף של התנאי מדולג. החלוקה באפס אף פעם לא מתבצעת.", do=show("x-x2")),
    P(f"השורה האחרונה רצה, ומודפס {m('done')}.", do=hide("x-m1") + show("x-m3", "x-o1"),
      say="השורה האחרונה רצה, ומודפס דאן."),
    P(f"התשובה: מודפס {m('done')}, בלי שגיאה.", do=show("q-ok-ok", "q-x-t1", "q-x-t2", "q-x-t3"),
      say="התשובה: מודפס דאן, בלי שגיאה."),
    P("והמלכודת: שורה שגויה היא לא שגיאה כל עוד היא לא רצה. פייתון מגלה שגיאת ריצה רק כשמגיעים אליה.",
      do=show("x-c1"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("x", EXAM_SRC, size=34)}</div>'
         + w_py.out("x-o1", EXAM_OUT, size=34) + '</div>',
   panel=w_py.stem("מה יקרה כשמריצים את התוכנית?") + st.options("q", EX_OPTS)
         + st.card("x-c1", "trap", "⚠️ שורה שגויה שלא רצה <b>לא</b> זורקת שגיאה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מחשב בנוי מרמות, וכל רמה מסתירה את זו שמתחתיה.", do=show("rc-1")),
    P("פייתון היא מפרש: היא קוראת פקודה, מבצעת אותה, ועוברת לבאה.", do=show("rc-2")),
    P("שגיאת ריצה מופיעה כשהשורה שלה רצה, ושורות קודמות כבר פעלו.", do=show("rc-3")),
    P("שגיאת תחביר נתפסת לפני ההרצה, ולכן שום שורה לא רצה. נתראה בשלב הבא.", do=show("rc-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("rc-1", "rule", "🔑 כל רמה <b>מסתירה</b> את זו שמתחתיה")
         + st.card("rc-2", "ex", "<b>מפרש</b>: פקודה אחר פקודה")
         + st.card("rc-3", "rule", "🔑 שגיאת ריצה: מה שלפניה <b>כבר רץ</b>")
         + st.card("rc-4", "trap", "⚠️ שגיאת תחביר: <b>שום שורה</b> לא רצה")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, ex4, exam, recap]
clean_subs(SCENES)
w_py.no_latin(SCENES)
VIDEO = Video("A07", "algo_repr", "רמות הפשטה, מפרש ומהדר", SCENES, bank={})
