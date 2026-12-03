# -*- coding: utf-8 -*-
"""L08 · אתגר התנאים והלולאות — boss video (build: tools/video/vid.py L08).

Source: courses/loops/C08.js (boss: short-circuit, stop condition, digit loops, range, slicing, sliding window).
Syllabus weeks 5-6: conditions, while / stop conditions, for / range / strings, invariants, edge cases, sliding window.
This app has NO real exam bank: all three questions are original "שאלה בסגנון מבחן" items (w_py.stem), bank={}. The
level's six bank questions (SAMP-05-Q3, Q11, Q12, SAMP-06-Q3, Q8, Q16) are NOT solved here, and neither are twins of them.
Exam-style questions (own):
  Q1 items = "abc", i = 5: `if i < len(items) and items[i] == "a"` / `elif i >= len(items) or items[i] == "b"` -> B
     (both index reads are short-circuited away, no IndexError).
  Q2 n = 48253: `while n % 10 != 2: n //= 10; pos += 1` -> "2 482"; then the edge: with no digit 2 in n the loop never
     stops (n reaches 0, 0 % 10 != 2 forever; shown by a capped trace).
  Q3 s = "abracadabra": for i in range(len(s) - 2) counting "bra", then print(c, s[::4], s[-3:]) -> "2 acb bra".
Avoided on purpose: every question of the eight loops levels and their lesson examples, and the bank's d != 0 and 10 // d,
n = 10 / n -= 3, 5207 reversed, len(range(10, 0, -2)), "python"[::-1], "3172946" windows.
Every output, trace row and value below comes from really running the code (w_py.run / check / expr, wl.before_after,
wl.capped_snaps).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_py
import w_loops as wl
from w_py import m

# ---------------------------------------------------------------- Q1: short-circuit + elif
Q1_SRC = """items = "abc"
i = 5
if i < len(items) and items[i] == "a":
    print("A")
elif i >= len(items) or items[i] == "b":
    print("B")
else:
    print("C")"""
Q1_OUT = w_py.check(Q1_SRC, "B")
assert w_py.expr("5 < 3") == "False" and w_py.expr("5 >= 3") == "True"
assert w_py.run('items = "abc"\nprint(items[5])') == "EXC:IndexError"
Q1_ROWS = [["i < len(items)", "False"], ["items[i] == a", "לא מחושב"], ["i >= len(items)", "True"], ["items[i] == b", "לא מחושב"]]
Q1_OPTS = [("a", m("A")), ("err", f"שגיאה: {m('IndexError')}"), ("ok", m("B")), ("c", m("C"))]
assert Q1_OUT == "B"

# ---------------------------------------------------------------- Q2: digit search with a while
Q2_SRC = """n = 48253
pos = 0
while n % 10 != 2:
    n //= 10
    pos += 1
print(pos, n)"""
Q2_OUT = w_py.check(Q2_SRC, "2 482")
Q2_BA = wl.before_after(Q2_SRC, ["n", "pos"], 5, {"n": "48253", "pos": "0"})
assert [(a["n"], a["pos"]) for _, a in Q2_BA] == [("4825", "1"), ("482", "2")]
Q2_ROWS = [[b["n"], str(int(b["n"]) % 10), str(int(b["n"]) % 10 != 2), a["pos"]] for b, a in Q2_BA]
Q2_ROWS.append(["482", "2", "False", "יוצאים"])
assert [r[1] for r in Q2_ROWS] == ["3", "5", "2"]
Q2_OPTS = [("p3", m("3 82")), ("ok", m(Q2_OUT)), ("p2", m("2 48")), ("zero", m("5 0"))]
assert Q2_OUT not in ("3 82", "2 48", "5 0")
Q2_NO2 = wl.capped_snaps(Q2_SRC.replace("48253", "4853"), ["n", "pos"], 5, 6)
assert [s["n"] for s in Q2_NO2] == ["485", "48", "4", "0", "0", "0"] and 0 % 10 != 2
Q2_NO2_ROWS = [[s["n"], s["pos"]] for s in Q2_NO2[2:]] + [["...", "..."]]

# ---------------------------------------------------------------- Q3: range, slicing and a window count
Q3_SRC = """s = "abracadabra"
c = 0
for i in range(len(s) - 2):
    if s[i:i + 3] == "bra":
        c += 1
print(c, s[::4], s[-3:])"""
Q3_OUT = w_py.check(Q3_SRC, "2 acb bra")
S3 = "abracadabra"
assert len(S3) == 11 and list(range(len(S3) - 2)) == list(range(9)) and len(S3) - 3 + 1 == 9
Q3_HITS = [i for i in range(len(S3) - 2) if S3[i:i + 3] == "bra"]
assert Q3_HITS == [1, 8] and S3[::4] == "acb" and S3[-3:] == "bra"
Q3_ROWS = [["range(len(s) - 2)", "0 ... 8 (9 windows)"], ["s[i:i + 3] == bra", "i = 1, i = 8"], ["s[::4]", "acb"], ["s[-3:]", "bra"]]
Q3_OPTS = [("one", m("1 acb bra")), ("first", m("2 acb abr")), ("ok", m(Q3_OUT)), ("step", m("2 ab bra"))]
assert w_py.run(Q3_SRC.replace("len(s) - 2", "len(s) - 3")) == "1 acb bra"
assert w_py.run(Q3_SRC.replace("s[-3:]", "s[:3]")) == "2 acb abr"
assert Q3_OUT not in ("1 acb bra", "2 acb abr", "2 ab bra")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה אתגר הסיום של תנאים ולולאות. נפתור שלוש שאלות בסגנון מבחן."),
    P("בכל שאלה נשתמש בכללים מהשלבים הקודמים: קיצור דרך, תנאי עצירה, טבלת מעקב, range וחיתוך.", hold=0.4),
], stage='<div class="kicker">L08 · תנאים ולולאות</div><h1>אתגר התנאים והלולאות</h1>'
         '<p>לפתור שאלות בסגנון מבחן על קיצור דרך, תנאי עצירה, לולאות ספרות, range, חיתוך וחלון מחליק.</p>', layout="title")

idea = Scene("idea", "לפני שפותרים", [
    P("לפני כל שאלה עם קוד, שולפים את הכללים. הראשון: בביטוי and ו-or מחשבים משמאל, ועוצרים כשהתוצאה ידועה.", do=show("i-c1")),
    P("בשרשרת if ו-elif רץ רק הענף הראשון שמתקיים.", do=show("i-c2")),
    P("בלולאה בונים טבלת מעקב, ובודקים מתי התנאי נכשל, ומה עוד יכול לעצור אותה.", do=show("i-c3")),
    P("ובחיתוכים וב-range ההתחלה כלולה, והסוף לא.", do=show("i-c4"), hold=0.5),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("i-c1", "rule", "🔑 and / or: משמאל לימין, וצד ימין <b>מדולג</b> כשהתוצאה ידועה")
         + st.card("i-c2", "rule", "🔑 if / elif: רק הענף <b>הראשון</b> שמתקיים")
         + st.card("i-c3", "ex", "לולאה: <b>טבלת מעקב</b> ותנאי עצירה")
         + st.card("i-c4", "trap", "⚠️ range וחיתוך: הסוף <b>לא כלול</b>")
         + '</div>', layout="full")

q1 = Scene("q1", "שאלה 1", [
    P("שאלה ראשונה, בסגנון מבחן: מה ידפיס הקוד?", do=show("a-code")),
    P("יש כאן מחרוזת באורך שלוש, ואינדקס חמש, שנמצא מחוץ למחרוזת.", do=show("a-m0", "a-m1")),
    P("התנאי של ה-if: חמש קטן משלוש. זה שקר.", do=hide("a-m0", "a-m1") + show("a-m2", "at-r0")),
    P("ב-and, כשהצד השמאלי שקר, הצד הימני לא מחושב. לכן items בסוגריים מרובעים חמש אפילו לא נקרא.", do=show("at-r1", "a-c1"),
      say="ב-אֶנְד, כשהצד השמאלי שקר, הצד הימני לא מחושב. לכן הפנייה לאינדקס חמש אפילו לא מתבצעת."),
    P("הענף נדלג, ועוברים ל-elif. חמש גדול או שווה לשלוש. זה אמת.", do=hide("a-m2") + show("a-m4", "at-r2")),
    P("ב-or, כשהצד השמאלי אמת, הצד הימני לא מחושב. גם כאן אין שגיאה.", do=show("at-r3", "a-c2"),
      say="ב-אוֹר, כשהצד השמאלי אמת, הצד הימני לא מחושב. גם כאן אין שגיאה."),
    P("הענף של ה-elif רץ, ומודפס B.", do=hide("a-m4") + show("a-m5", "a-o1"),
      say="הענף של האֶלְאִיף רץ, ומודפסת האות בִּי."),
    P("התשובה: B.", do=show("a-ok-ok", "a-x-a", "a-x-err", "a-x-c"), hold=0.3, say="התשובה: בִּי."),
    P("המלכודת: לראות אינדקס מחוץ לטווח ולחשוב שתהיה שגיאה. שגיאה קורית רק אם הקוד באמת מגיע לשם.",
      do=show("a-n-err"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="a-code" class="h">{w_py.code("a", Q1_SRC, size=26)}</div>'
         + w_py.table("at", ["condition", "value"], Q1_ROWS, size=24) + w_py.out("a-o1", "B", size=26) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("a", Q1_OPTS, notes={"err": "מלכודת"})
         + st.card("a-c1", "rule", "🔑 and עם שמאל שקר: מדלגים על הימני")
         + st.card("a-c2", "rule", "🔑 or עם שמאל אמת: מדלגים על הימני"))

q2 = Scene("q2", "שאלה 2", [
    P("שאלה שנייה, בסגנון מבחן: מה ידפיס הקוד? הלולאה מחפשת את הספרה שתיים.", do=show("b-code")),
    P("בכל סיבוב היא בודקת את הספרה האחרונה. כל עוד היא לא שתיים, מוחקים אותה וסופרים צעד.", do=show("b-m2"),
      say="בכל סיבוב היא בודקת את הספרה האחרונה. כל עוד היא לא שתיים, מוחקים אותה וסופרים צעד."),
    P("בהתחלה אֶן הוא 48253, והספרה האחרונה שלוש. שלוש שונה משתיים, ולכן נכנסים.", do=show("b-tw1") + wl.step("bt", 0),
      say="בהתחלה אֶן הוא ארבעים ושמונה אלף מאתיים חמישים ושלוש, והספרה האחרונה שלוש. שלוש שונה משתיים, ולכן נכנסים."),
    P("אֶן נהיה 4825, והמונה אחד. עכשיו הספרה האחרונה חמש. גם היא שונה משתיים.", do=wl.step("bt", 1),
      say="אֶן נהיה ארבעת אלפים שמונה מאות עשרים וחמש, והמונה אחד. עכשיו הספרה האחרונה חמש. גם היא שונה משתיים."),
    P("אֶן נהיה 482, והמונה שתיים. הספרה האחרונה היא שתיים, ולכן התנאי שקר ויוצאים.", do=wl.step("bt", 2) + show("b-m5", "b-o1"),
      say="אֶן נהיה ארבע מאות שמונים ושתיים, והמונה שתיים. הספרה האחרונה היא שתיים, ולכן התנאי שקר ויוצאים."),
    P("מודפס שתיים וארבע מאות שמונים ושתיים. הלולאה עצרה על הספרה שחיפשנו, והיא לא נמחקה.", do=show("b-ok-ok", "b-x-p3", "b-x-p2", "b-x-zero"), hold=0.3),
    P("ועכשיו שאלת המשך: מה אם אין שתיים במספר? נניח ארבעים ושמונה חמישים ושלוש.", do=hide("b-tw1", "b-m5", "b-o1") + show("b-tw2", "b-c1")),
    P("אֶן הולך וקטן עד אפס, ואפס שונה משתיים. התנאי אמת לתמיד, והלולאה אינסופית.", do=show(*[f"b2-r{k}" for k in range(5)]),
      say="אֶן הולך וקטן עד אפס, ואפס שונה משתיים. התנאי אמת לתמיד, והלולאה אינסופית."),
    P("תנאי עצירה בטוח היה מוסיף גם בדיקה שאֶן גדול מאפס.", do=show("b-c2"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="b-code" class="h">{w_py.code("b", Q2_SRC, size=26)}</div>'
         + '<div class="swap" style="--swap-h:260px;width:560px"><div id="b-tw1" class="h">'
         + w_py.table("bt", ["n", "n % 10", "!= 2", "pos"], Q2_ROWS, size=24)
         + '</div><div id="b-tw2" class="h">' + w_py.table("b2", ["n", "pos"], Q2_NO2_ROWS, size=24) + '</div></div>'
         + w_py.out("b-o1", Q2_OUT, size=26) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("b", Q2_OPTS)
         + st.card("b-c1", "trap", "⚠️ אין ספרה 2: n נהיה 0, והלולאה לא נעצרת")
         + st.card("b-c2", "rule", "🔑 בטוח: <b>n > 0 and n % 10 != 2</b>"))

q3 = Scene("q3", "שאלה 3", [
    P("שאלה שלישית, בסגנון מבחן: מה ידפיס הקוד? יש כאן לולאה, וגם שני חיתוכים.", do=show("c-code")),
    P("המחרוזת abracadabra באורך אחד עשר. ה-range הוא אחד עשר פחות שניים, כלומר תשעה.", do=show("c-m2", "ct-r0"),
      say="המחרוזת אַבְּרָקָדַבְּרָה באורך אחד עשר. הרֵינְג' הוא אחד עשר פחות שניים, כלומר תשעה."),
    P("האינדקסים הם אפס עד שמונה. וחלון באורך שלוש מתחיל בכל אחד מהם: אורך פחות שלוש ועוד אחת, תשעה חלונות. הכול נבדק.",
      do=show("c-c1")),
    P("מחפשים את הרצף bra. הוא מופיע באינדקס אחת, ושוב באינדקס שמונה, בסוף המחרוזת.",
      do=show("ct-r1", "c-m3"),
      say="מחפשים את הרצף בִּי אָר אֵיי. הוא מתחיל באינדקס אחת, וגם באינדקס שמונה, בסוף המחרוזת."),
    P("אינדקס שמונה הוא החלון האחרון, והוא נכלל כי ה-range מגיע עד שמונה. המונה הוא שתיים.", do=show("c-c2")),
    P("עכשיו החיתוך הראשון: מההתחלה בצעד ארבע. אינדקסים אפס, ארבע ושמונה: a, c, b.", do=hide("c-m2", "c-m3") + show("c-m5", "ct-r2"),
      say="עכשיו החיתוך הראשון: מההתחלה בצעד ארבע. אינדקסים אפס, ארבע ושמונה: אֵיי, סִי, בִּי."),
    P("והחיתוך האחרון: שלושת התווים האחרונים. זה bra.", do=show("ct-r3", "c-o1"), say="והחיתוך האחרון: שלושת התווים האחרונים. זה בִּי אָר אֵיי."),
    P("התשובה: שתיים, acb, bra.", do=show("c-ok-ok", "c-x-one", "c-x-first", "c-x-step"), hold=0.3,
      say="התשובה: שתיים, אֵיי סִי בִּי, בִּי אָר אֵיי."),
    P("המלכודות: לחשוב שהלולאה מפספסת את החלון האחרון, או להתבלבל בין סוף המחרוזת להתחלה.", do=show("c-n-one", "c-n-first"), hold=0.5),
], stage='<div class="py-stack">' + f'<div id="c-code" class="h">{w_py.code("c", Q3_SRC, size=26)}</div>'
         + w_py.table("ct", ["expression", "value"], Q3_ROWS, size=24) + w_py.out("c-o1", Q3_OUT, size=26) + '</div>',
   panel=w_py.stem("מה ידפיס הקוד?") + st.options("c", Q3_OPTS, notes={"one": "מלכודת", "first": "מלכודת"})
         + st.card("c-c1", "ex", "חלונות: <b>len - 3 + 1</b> = 9")
         + st.card("c-c2", "rule", "🔑 החלון האחרון נכלל; סוף החיתוך לא כלול"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ב-and וב-or פייתון מחשבת משמאל, ומדלגת על הימני כשהתוצאה ידועה.", do=show("r-1")),
    P("בלולאה בונים טבלת מעקב, ובודקים מה עוצר אותה, ומה קורה כשהתנאי אף פעם לא נכשל.", do=show("r-2")),
    P("ב-range ובחיתוך ההתחלה כלולה והסוף לא. וחלון באורך k נותן אורך פחות k ועוד אחד חלונות.", do=show("r-3")),
    P("סיימתם את כל השלבים. עכשיו נשאר לתרגל. בהצלחה!", do=show("r-4"), hold=0.6),
], stage='<div class="py-stack" style="gap:20px;max-width:1500px;margin:auto">'
         + st.card("r-1", "rule", "🔑 משמאל לימין, ומדלגים כשהתוצאה ידועה")
         + st.card("r-2", "rule", "🔑 טבלת מעקב, ותנאי עצירה שמובטח להתקיים")
         + st.card("r-3", "trap", "⚠️ הסוף לא כלול; <b>len - k + 1</b> חלונות")
         + st.card("r-4", "ex", "סיימתם! מתרגלים עוד שאלות")
         + '</div>', layout="full")

SCENES = [title, idea, q1, q2, q3, recap]
wl.plain_subs(SCENES)
w_py.no_latin(SCENES)
VIDEO = Video("L08", "loops", "אתגר התנאים והלולאות", SCENES, bank={})
