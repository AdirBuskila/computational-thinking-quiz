# -*- coding: utf-8 -*-
"""A01 · מבעיה מילולית למפרט — video script (build: tools/video/vid.py A01).

Source: courses/algo_repr/C01.js (lesson + goal: turn a customer's verbal request into an input/output spec, split it
into sub-problems in the right order, and name the edge cases).
This app has NO real exam bank: every question is original and exam-STYLE. The exam scene is therefore an
"שאלה בסגנון מבחן" (w_py.stem labels it so) and bank={} (never a bank id, never "from a real exam").
Exam-style question (own, original): parse("0503") / parse("503") with d[:2] / d[2:], a short input silently shifts the cut.
Avoided on purpose: every question of the eight algo_repr levels (C01: zip-code spec, int("0123456"), "0" * (7 - len(s)),
the ID-number padding, the parking-fee decomposition, the e-mail check) and the lesson's own examples (zip code,
"0" * (9 - len(s)) + s, the ID-number decomposition).
Worked examples (own): "minutes since midnight" from a typed time "0745" (int of the whole string loses the zero),
the decomposition trace of "0745", and the edge cases of to_minutes.
Every output, trace row and function result below is produced by really running the code (w_py.run / trace_table).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
from w_py import m

# ---------------------------------------------------------------- code (verified by running it)
SPEC_SRC = """t = "0745"
print(int(t))
print(int(t[:2]) * 60 + int(t[2:]))"""
SPEC_OUT = w_py.check(SPEC_SRC, "745\n465").split("\n")
assert SPEC_OUT == ["745", "465"] and int("0745") == 745 and 7 * 60 + 45 == 465

STEPS_SRC = """t = "0745"
ok = len(t) == 4 and t.isdigit()
hh = t[:2]
mm = t[2:]
h = int(hh)
m = int(mm)
total = h * 60 + m"""
NAMES = ["t", "ok", "hh", "mm", "h", "m", "total"]
TR = w_py.trace_table(STEPS_SRC, NAMES)
assert [ln for ln, _ in TR] == [1, 2, 3, 4, 5, 6, 7]
assert TR[-1][1] == {"t": "'0745'", "ok": "True", "hh": "'07'", "mm": "'45'", "h": "7", "m": "45", "total": "465"}
assert TR[0][1]["ok"] is None and TR[2][1]["hh"] == "'07'" and TR[3][1]["mm"] == "'45'" and TR[4][1]["h"] == "7"
STEPS_ROWS = [[("–" if r[n] is None else r[n]) for n in NAMES] for _, r in TR]

FUNC_SRC = """def to_minutes(t):
    if len(t) != 4 or not t.isdigit():
        return None
    h = int(t[:2])
    m = int(t[2:])
    if h > 23 or m > 59:
        return None
    return h * 60 + m"""
EDGE = [("0745", "465"), ("0000", "0"), ("2359", "1439"), ("2400", "None"), ("0760", "None"), ("745", "None"),
        ("07a5", "None")]
for inp, res in EDGE:                           # every row is the real result of the function
    assert w_py.run(FUNC_SRC + f'\nprint(to_minutes("{inp}"))') == res, inp
EDGE_ROWS = [[f'"{i}"', r] for i, r in EDGE]
assert 23 * 60 + 59 == 1439

# exam-style question (own, original)
EXAM_SRC = """def parse(d):
    day = int(d[:2])
    month = int(d[2:])
    return day, month

print(parse("0503"))
print(parse("503"))"""
EXAM_OUT = w_py.check(EXAM_SRC, "(5, 3)\n(50, 3)").split("\n")
assert w_py.run('print("503"[:2], "503"[2:])') == "50 3" and w_py.run('print("0503"[:2], "0503"[2:])') == "05 03"
EX_OPTS = {"ok": ("(5, 3)", "(50, 3)"), "same": ("(5, 3)", "(5, 3)"), "err": ("(5, 3)", "שגיאה"), "big": ("(5, 3)", "(503, 0)")}
assert EX_OPTS["ok"] == tuple(EXAM_OUT) and all(v != tuple(EXAM_OUT) for k, v in EX_OPTS.items() if k != "ok")
OPTS = [(k, f"{m(a)} ואז " + (m(b) if b != "שגיאה" else "שגיאה")) for k, (a, b) in
        [("same", EX_OPTS["same"]), ("ok", EX_OPTS["ok"]), ("err", EX_OPTS["err"]), ("big", EX_OPTS["big"])]]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד להפוך בקשה של לקוח למפרט ברור."),
    P("נפרק אותה לתת-בעיות בסדר הנכון, ונחפש מקרי קצה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">A01 · חשיבה אלגוריתמית</div><h1>מבעיה מילולית למפרט</h1>'
         '<p>להפוך בקשה של לקוח למפרט קלט ופלט, לפרק אותה לתת-בעיות בסדר נכון, ולזהות מקרי קצה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לפני שכותבים שורת קוד אחת, עונים על ארבע שאלות."),
    P("קודם: מי הלקוח, ומה הוא באמת צריך?", do=show("i-c1")),
    P("שנית: מה נכנס ומה יוצא. זה המפרט.", do=show("i-c2")),
    P("שלישית: לאילו תת-בעיות מפרקים, ובאיזה סדר.", do=show("i-c3")),
    P("ורביעית: אילו מקרי קצה יכולים לשבור את הפתרון.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 <b>הצורך</b>: מה הלקוח רוצה לדעת או לקבל, ולמה")
         + st.card("i-c2", "rule", "🔑 <b>מפרט</b>: מה הקלט (טיפוס וצורה), ומה הפלט")
         + st.card("i-c3", "rule", "🔑 <b>פירוק</b>: תת-בעיות, וכל אחת משתמשת בתוצאה של הקודמת")
         + st.card("i-c4", "trap", "⚠️ <b>מקרי קצה</b>: הכי קטן, הכי גדול, קצר מדי, תו לא חוקי")
         + '</div>', layout="full")

ex1 = Scene("ex1", "דוגמה: מפרט", [
    P("הלקוח מקליד שעה, כמו אפס שבע ארבע חמש, ורוצה לדעת כמה דקות עברו מחצות.", do=show("e1-c0"),
      say="הלקוח מקליד שעה, כמו אפס שבע ארבע חמש, ורוצה לדעת כמה דקות עברו מחצות."),
    P("המפרט: הקלט הוא מחרוזת של ארבעה תווים, והפלט הוא מספר שלם של דקות.", do=show("e1-c1")),
    P("למה מחרוזת ולא מספר? כי מה שמקלידים הוא טקסט, והאפס בהתחלה חייב להישמר.", do=show("e1-code")),
    P("נראה מה קורה אם הופכים את כל הקלט למספר.", do=show("e1-m1")),
    P(f"{m('int')} של כל המחרוזת נותנת שבע מאות ארבעים וחמש. האפס נעלם, ואיתו המשמעות של שעה.",
      do=show("e1-o1", "e1-c2"),
      say="אִינְט של כל המחרוזת נותנת שבע מאות ארבעים וחמש. האפס נעלם, ואיתו המשמעות של שעה."),
    P("לכן חותכים קודם: שני התווים הראשונים הם השעות, והשאר הם הדקות.", do=hide("e1-m1") + show("e1-m2")),
    P("שבע כפול שישים ועוד ארבעים וחמש: ארבע מאות שישים וחמש דקות.", do=show("e1-o2"), hold=0.5),
], stage='<div class="py-stack">'
         f'<div id="e1-code" class="h">{w_py.code("e1", SPEC_SRC, size=34)}</div>'
         + w_py.out("e1-o1", SPEC_OUT[0], size=34) + w_py.out("e1-o2", SPEC_OUT[1], size=34) + '</div>',
   panel=st.card("e1-c0", "ex", "הבקשה: ״כמה דקות עברו מחצות?״")
         + st.card("e1-c1", "rule", "🔑 מפרט: <b>קלט</b> מחרוזת של 4 תווים, <b>פלט</b> מספר שלם")
         + st.card("e1-c2", "trap", f"⚠️ {m('int(t)')} על כל המחרוזת מוחקת את האפס המוביל"))

ex2 = Scene("ex2", "דוגמה: פירוק", [
    P("עכשיו נפרק את הבעיה לתת-בעיות, ונראה שכל אחת צריכה את התוצאה של הקודמת.", do=show("e2-code", "e2-r0")),
    P("קודם בודקים שהקלט בנוי נכון: ארבעה תווים, וכולם ספרות.", do=show("e2-m1", "e2-r1", "e2-a1", "e2-c1")),
    P("אחר כך חותכים את התווים של השעות.", do=hide("e2-m1", "e2-a1") + show("e2-m2", "e2-r2", "e2-a2")),
    P("ואז את התווים של הדקות.", do=hide("e2-m2", "e2-a2") + show("e2-m3", "e2-r3", "e2-a3")),
    P("רק עכשיו אפשר להפוך לשלמים: שבע, וארבעים וחמש.",
      do=hide("e2-m3", "e2-a3") + show("e2-m4", "e2-m5", "e2-r4", "e2-r5", "e2-a5")),
    P("ובסוף מחשבים: שבע כפול שישים ועוד ארבעים וחמש.",
      do=hide("e2-m4", "e2-m5", "e2-a5") + show("e2-m6", "e2-r6", "e2-a6")),
    P("הסדר נקבע לפי התלות: אי אפשר להפוך לשלם לפני שחתכנו, ולא לחתוך לפני שבדקנו.", do=show("e2-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="e2-code" class="h">{w_py.code("e2", STEPS_SRC, size=28)}</div>'
         + w_py.table("e2t", ["t", "ok", "hh", "mm", "h", "m", "total"], STEPS_ROWS, size=26) + '</div>',
   panel=st.card("e2-c1", "ex", f"שלב ראשון: {m('ok')} אומר אם אפשר להמשיך")
         + st.card("e2-c2", "rule", "🔑 כל תת-בעיה משתמשת בתוצאה של <b>הקודמת</b>, ולכן הסדר קבוע"))
# the table's own ids are e2t-r<k> / e2t-a<k>; map the short names used above
ex2.stage = ex2.stage.replace('id="e2t-', 'id="e2-')

ex3 = Scene("ex3", "מקרי קצה", [
    P("ככה נראית הפונקציה המלאה, עם הבדיקה בהתחלה.", do=show("e3-code", "e3-r0")),
    P("מקרי קצה: חצות בדיוק, אפס אפס אפס אפס, והתשובה היא אפס.", do=show("e3-r1")),
    P("הקצה העליון: עשרים ושלוש חמישים ותשע, דקה לפני חצות. אלף ארבע מאות שלושים ותשע.", do=show("e3-r2")),
    P("קלט לא חוקי: עשרים וארבע ואפס אפס, או שעה עם שישים דקות. כאן מחזירים None.",
      do=show("e3-r3", "e3-r4", "e3-m5"),
      say="קלט לא חוקי: עשרים וארבע ואפס אפס, או שעה עם שישים דקות. כאן מחזירים נוֹן."),
    P("קלט קצר מדי, שלוש ספרות, נדחה כבר בבדיקה הראשונה.", do=hide("e3-m5") + show("e3-m1", "e3-r5")),
    P("וגם אות בתוך הקלט נדחית, כי לא כל התווים הם ספרות.", do=show("e3-r6")),
    P("מקרי קצה לא ממציאים: שואלים מה הכי קטן, מה הכי גדול, מה קצר מדי, ומה לא חוקי.", do=show("e3-c1"), hold=0.5),
], stage=f'<div id="e3-code" class="h">{w_py.code("e3", FUNC_SRC, size=30)}</div>',
   panel=w_py.table("e3t", ["to_minutes(t)", "result"], EDGE_ROWS, size=30)
         + st.card("e3-c1", "rule", "🔑 בודקים את <b>הקצוות</b> ואת מה שלא חוקי"))
ex3.panel = ex3.panel.replace('id="e3t-', 'id="e3-')

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד, ומה אפשר ללמוד ממנו על המפרט?", do=show("x-code")),
    P(f"הפונקציה חותכת שני תווים ליום, והשאר לחודש.", do=show("xc-m1", "xc-m2")),
    P("בקריאה הראשונה הקלט הוא אפס חמש אפס שלוש: יום חמש, חודש שלוש.", do=hide("xc-m1", "xc-m2") + show("xc-m5", "x-o1")),
    P("בקריאה השנייה המשתמש שכח את האפס: חמש אפס שלוש, שלושה תווים בלבד.", do=hide("xc-m5") + show("xc-m6")),
    P("שני התווים הראשונים הם חמש ואפס, כלומר חמישים. והשאר הוא שלוש.", do=hide("xc-m6") + show("xc-m1", "xc-x1", "x-o2")),
    P("שגיאה לא נזרקת. הפונקציה פשוט נותנת תשובה שגויה, בשקט.", do=hide("xc-m1")),
    P("אז התשובה: חמש ושלוש, ואחר כך חמישים ושלוש.", do=show("q-ok-ok", "q-x-same", "q-x-err", "q-x-big"), hold=0.3),
    P("והמלכודת: להניח שפייתון תשלים אפס לבד. המפרט חייב לדרוש ארבעה תווים, ולבדוק אורך לפני החיתוך.",
      do=show("q-n-same", "x-c2"), hold=0.5,
      say="והמלכודת: להניח שפַּייתוֹן תשלים אפס לבד. המפרט חייב לדרוש ארבעה תווים, ולבדוק אורך לפני החיתוך."),
], stage='<div class="py-stack">' + f'<div id="x-code" class="h">{w_py.code("xc", EXAM_SRC, size=30)}</div>'
         + w_py.out("x-o1", EXAM_OUT[0], size=30) + w_py.out("x-o2", EXAM_OUT[1], size=30) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?")
         + st.options("q", OPTS, notes={"same": "המלכודת"})
         + st.card("x-c2", "rule", "🔑 במפרט: אורך 4 בדיוק, ובודקים לפני שחותכים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: קודם מבררים מה הלקוח באמת צריך.", do=show("r-1")),
    P("כותבים מפרט: קלט וטיפוס, ופלט. מה שהמשתמש מקליד הוא מחרוזת.", do=show("r-2")),
    P("מפרקים לתת-בעיות בסדר הנכון, כשכל אחת משתמשת בתוצאה של הקודמת.", do=show("r-3")),
    P("ובודקים מקרי קצה: הכי קטן, הכי גדול, קצר מדי ולא חוקי. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 קודם <b>הצורך</b> של הלקוח")
         + st.card("r-2", "rule", "🔑 <b>מפרט</b>: קלט מוקלד = מחרוזת, ופלט")
         + st.card("r-3", "ex", "<b>פירוק</b> לתת-בעיות, בסדר שנקבע לפי התלות")
         + st.card("r-4", "trap", "⚠️ <b>מקרי קצה</b>: קצר מדי, גבולות, תו לא חוקי")
         + '</div>', layout="full")

SCENES = [title, idea, ex1, ex2, ex3, exam, recap]
w_py.no_latin(SCENES)
VIDEO = Video("A01", "algo_repr", "מבעיה מילולית למפרט", SCENES, bank={})
