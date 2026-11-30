"""SAMP-05: original exam-style set, week 5 (conditions and while loops).
Run:  PYTHONUTF8=1 py tools/gen/gen_SAMP-05.py   (from the app root)"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pyq import Exam  # noqa: E402

T = "conditions_while"
ex = Exam("SAMP-05", "סט מקורי בסגנון מבחן · שבוע 5: תנאים ולולאת while")


def c(s):
    return s.strip("\n")


def stops_harness(variants):
    """variants: [(option text, code)]. Builds a program that runs every variant with a loop guard
    (silenced stdout) and prints the text of each variant that terminates and prints `done`."""
    lines = ["import io, contextlib", "class Stuck(Exception): pass",
             "def _guard(c):", "    c[0] += 1", "    if c[0] > 100000:", "        raise Stuck()", "CASES = []"]
    for text, code in variants:
        inst = []
        for ln in code.split("\n"):
            inst.append(ln)
            if ln.lstrip().startswith("while ") and ln.rstrip().endswith(":"):
                ind = len(ln) - len(ln.lstrip()) + 4
                inst.append(" " * ind + "_tick()")
        lines.append(f"CASES.append(({text!r}, {chr(10).join(inst)!r}))")
    lines += ["for text, code in CASES:",
              "    buf = io.StringIO()",
              "    try:",
              "        with contextlib.redirect_stdout(buf):",
              "            exec(code, {'_tick': (lambda c=[0]: _guard(c))})",
              "    except Stuck:",
              "        continue",
              "    if buf.getvalue().strip() == 'done':",
              "        print(text)"]
    return "\n".join(lines)


# ---------------------------------------------------------------- MCQ 1: and / or / not
ex.predict(T, code=c('''
x = 5
print(x > 3 and x < 10, x > 7 or x == 5, not x == 5)
'''),
    wrong=["True False False", "True True True", "False True False"],
    explanation="`x > 3 and x < 10`: שני החלקים אמת, לכן `True`. `x > 7 or x == 5`: החלק הראשון שקר אבל השני אמת, "
                "ו-`or` צריך רק אחד, לכן `True`. `not x == 5`: ההשוואה `x == 5` מחושבת קודם (היא חזקה מ-`not`) "
                "ונותנת `True`, ו-`not` הופך אותה ל-`False`. מי שבחר `True False False` חשב ש-`or` דורש ששני "
                "החלקים יהיו אמת, ומי שבחר `True True True` חשב ש-`not` פועל רק על `x`.")

# ---------------------------------------------------------------- MCQ 2: or / and return operands
ex.predict(T, code=c('''
print(0 or "abc", 3 and 0, "" or 0)
'''),
    wrong=["True False False", "abc 3 0", "True 0 False"],
    explanation="`or` ו-`and` לא מחזירים בהכרח `True`/`False`: הם מחזירים **את אחד האופרנדים**. "
                "`0 or \"abc\"`: `0` הוא שקר, לכן מוחזר האופרנד השני, `abc`. `3 and 0`: `3` אמת, לכן `and` "
                "מחזיר את השני, `0`. `\"\" or 0`: המחרוזת הריקה שקר, לכן מוחזר `0`. מי שבחר `True False False` "
                "הניח שהתוצאה תמיד בוליאנית, ומי שבחר `abc 3 0` חשב ש-`and` מחזיר את האופרנד הראשון כשהוא אמת.")

# ---------------------------------------------------------------- MCQ 3: short-circuit protects division
ex.predict(T, code=c('''
d = 0
if d != 0 and 10 // d > 1:
    print("big")
else:
    print("safe")
'''),
    wrong=["ERROR:ZeroDivisionError", "big", "NONE"],
    explanation="`and` מחשב משמאל לימין ועוצר ברגע שהתשובה ידועה (short-circuit). `d != 0` הוא `False`, ולכן כל "
                "הביטוי `False` והחלק `10 // d` **לא מחושב כלל**: אין חילוק באפס. מתבצע ה-`else` ומודפס `safe`. "
                "מי שבחר שגיאה `ZeroDivisionError` חישב את שני הצדדים; היא הייתה מתקבלת אילו סדר התנאים היה הפוך: "
                "`10 // d > 1 and d != 0`.")

# ---------------------------------------------------------------- MCQ 4: comparison chaining
ex.predict(T, code=c('''
x = 7
print(1 < x < 5, 5 < x <= 7, 3 > x < 10)
'''),
    wrong=["True True True", "False True True", "True True False"],
    explanation="בפייתון שרשרת השוואות `a < b < c` פירושה `a < b and b < c`. לכן `1 < x < 5` הוא `1 < 7 and 7 < 5` "
                "שהוא `False`; `5 < x <= 7` הוא `True`; `3 > x < 10` הוא `3 > 7 and 7 < 10`, כלומר `False`. "
                "מי שבחר `True True True` קרא את הביטוי משמאל לימין כמו בשפת C: `(1 < x) < 5` הופך ל-`True < 5`, "
                "ו-`True` שווה 1, ולכן הכול נראה אמת.")

# ---------------------------------------------------------------- MCQ 5: truthiness
ex.predict(T, code=c('''
a = 0
b = ""
c = "0"
d = -1
if a:
    print("a")
if b:
    print("b")
if c:
    print("c")
if d:
    print("d")
'''),
    wrong=["d", "c", "a\nc\nd"],
    explanation="בתנאי, ערכים \"ריקים\" נחשבים שקר: המספר `0` והמחרוזת הריקה `\"\"`. כל מספר אחר (גם שלילי, `-1`) "
                "וכל מחרוזת לא ריקה הם אמת. `\"0\"` היא מחרוזת באורך 1, ולכן אמת, אף שהתו שבה הוא אפס. "
                "מכאן מודפסים `c` ו-`d`. מי שבחר רק `d` בלבל בין המחרוזת `\"0\"` למספר `0`, ומי שבחר רק `c` "
                "חשב שמספר שלילי הוא שקר.")

# ---------------------------------------------------------------- MCQ 6: elif order matters
ex.predict(T, code=c('''
score = 95
if score >= 60:
    print("pass")
elif score >= 90:
    print("excellent")
else:
    print("fail")
'''),
    wrong=["excellent", "pass\nexcellent", "fail"],
    explanation="בשרשרת `if`/`elif`/`else` רץ **רק הענף הראשון** שהתנאי שלו אמת, וכל השאר מדולגים. `95 >= 60` אמת, "
                "לכן מודפס `pass` והבדיקה `score >= 90` לא מתבצעת בכלל. הענף `excellent` לעולם לא ירוץ בקוד הזה: "
                "כל ציון שגדול או שווה 90 גדול גם מ-60. התיקון הוא לבדוק את התנאי הצר קודם (`>= 90` ואחריו `>= 60`). "
                "מי שבחר שתי שורות חשב ש-`elif` נבדק גם אחרי שענף קודם רץ.")

# ---------------------------------------------------------------- MCQ 7: covering all cases
ex.mcq(T, "לקוד הבא אין ענף `else`:\n" + "```python\nif x > 0:\n    print(\"pos\")\nelif x < 0:\n    print(\"neg\")\n```"
          "\nעבור איזה ערך של `x` הקוד **לא ידפיס דבר**?",
    right="`0`", wrong=["`-1`", "`0.5`", "`1`"],
    explanation="שני התנאים מכסים את החיוביים ואת השליליים, אבל לא את המקרה $x=0$: `0 > 0` שקר וגם `0 < 0` שקר, "
                "ובלי `else` לא רץ אף ענף. `0.5` חיובי ולכן מודפס `pos`, ו-`-1` שלילי ולכן `neg`. זה בדיוק מה שנקרא "
                "\"כיסוי כל המקרים\": כשכותבים שרשרת תנאים, בודקים גם את ערכי הגבול.",
    claim={"type": "stdout", "fmt": "raw", "code": c('''
for x in [0, -1, 0.5, 1]:
    out = ""
    if x > 0:
        out = "pos"
    elif x < 0:
        out = "neg"
    if out == "":
        print("`" + str(x) + "`")
''')})

# ---------------------------------------------------------------- MCQ 8: nested if
ex.predict(T, code=c('''
x = 4
y = 9
if x > 3:
    if y < 5:
        print("A")
    else:
        print("B")
elif y > 5:
    print("C")
else:
    print("D")
'''),
    wrong=["C", "B\nC", "A"],
    explanation="`x > 3` אמת, לכן נכנסים ל-`if` החיצוני. בפנים `y < 5` שקר, לכן רץ ה-`else` הפנימי ומודפס `B`. "
                "ה-`elif y > 5` שייך ל-`if` **החיצוני** (לפי ההזחה), ומכיוון שהענף החיצוני הראשון כבר רץ, הוא מדולג. "
                "מי שבחר `C` או `B` ואחריו `C` חיבר את ה-`elif` ל-`if` הפנימי או חשב שהוא נבדק בנפרד.")

# ---------------------------------------------------------------- MCQ 9: while trace
ex.predict(T, code=c('''
n = 1
count = 0
while n < 100:
    n = n * 3
    count += 1
print(n, count)
'''),
    wrong=["81 4", "243 4", "81 5"],
    explanation="עוקבים אחרי המשתנים: `n` עובר `1 → 3 → 9 → 27 → 81 → 243`, ו-`count` גדל ב-1 בכל סיבוב, כלומר 5 סיבובים. "
                "כש-`n` הוא 81 התנאי `81 < 100` עדיין אמת, ולכן מתבצע סיבוב נוסף שמביא את `n` ל-243, ורק אז התנאי "
                "נכשל. מי שבחר `81 4` עצר לפני הסיבוב האחרון: התנאי נבדק **לפני** כל סיבוב, לא אחרי העדכון.")

# ---------------------------------------------------------------- MCQ 10: accumulator + stop value
ex.predict(T, code=c('''
i = 10
total = 0
while i > 0:
    total += i
    i -= 3
print(total, i)
'''),
    wrong=["21 1", "22 1", "18 -2"],
    explanation="הסיבובים: `i` הוא 10, 7, 4, 1, וכל ערך נוסף ל-`total`: $10+7+4+1=22$. אחרי הסיבוב עם `i == 1` "
                "מחסירים 3 ומקבלים `-2`, ורק אז `i > 0` נכשל. לכן מודפס `22 -2`. מי שבחר `21 1` שכח את הסיבוב "
                "של `i == 1` (הרי `1 > 0`), ומי שבחר `22 1` שכח שהעדכון `i -= 3` מתבצע גם בסיבוב האחרון.")

# ---------------------------------------------------------------- MCQ 11: which change makes it stop
LOOP = 'n = 10\nwhile n != 0:\n    n -= 3\nprint("done")'
ex.mcq(T, "הלולאה הבאה לעולם לא נעצרת:\n" + "```python\n" + LOOP + "\n```\n"
          "איזה שינוי **יחיד** יגרום לה להיעצר ולהדפיס `done`?",
    right="להחליף את `n != 0` ב-`n > 0`",
    wrong=["להחליף את `n -= 3` ב-`n -= 4`", "להחליף את `n = 10` ב-`n = 11`", "להחליף את `n -= 3` ב-`n += 3`"],
    explanation="`n` עובר `10, 7, 4, 1, -2, ...` ומדלג מעל 0, ולכן התנאי `n != 0` נשאר אמת לנצח. תנאי עצירה בעזרת "
                "`>` עמיד לדילוגים: עם `n > 0` הלולאה נעצרת ברגע ש-`n` נהיה `-2`. הורדה של 4 נותנת `10, 6, 2, -2` "
                "ושוב מדלגת על 0; התחלה מ-11 נותנת `11, 8, 5, 2, -1` ומדלגת גם היא; והוספה של 3 מרחיקה את `n` מ-0 "
                "לגמרי. הלקח: כשהצעד אינו 1, תנאי `!=` מסוכן.",
    claim={"type": "stdout", "fmt": "raw", "code": stops_harness([
        ("להחליף את `n != 0` ב-`n > 0`", LOOP.replace("n != 0", "n > 0")),
        ("להחליף את `n -= 3` ב-`n -= 4`", LOOP.replace("n -= 3", "n -= 4")),
        ("להחליף את `n = 10` ב-`n = 11`", LOOP.replace("n = 10", "n = 11")),
        ("להחליף את `n -= 3` ב-`n += 3`", LOOP.replace("n -= 3", "n += 3")),
    ])})

# ---------------------------------------------------------------- MCQ 12: reverse digits
ex.predict(T, code=c('''
n = 5207
r = 0
while n > 0:
    r = r * 10 + n % 10
    n //= 10
print(r)
'''),
    wrong=["725", "5207", "14"],
    explanation="`n % 10` היא ספרת האחדות ו-`n //= 10` מקצץ אותה. בכל סיבוב `r` \"מזיז\" את מה שצבר ספרה אחת שמאלה "
                "ומוסיף את הספרה החדשה: `r` עובר `7 → 70 → 702 → 7025`. האפס האמצעי נשמר כי `70 * 10 + 2` הוא 702. "
                "מי שבחר `725` דילג על האפס, ו-`14` הוא סכום הספרות, חישוב אחר לגמרי.")

# ---------------------------------------------------------------- MCQ 13: counter on digits
ex.predict(T, code=c('''
n = 40213
count = 0
while n > 0:
    if n % 2 == 0:
        count += 1
    n //= 10
print(count)
'''),
    wrong=["2", "5", "4"],
    explanation="הלולאה עוברת על הספרות מהסוף להתחלה: 3, 1, 2, 0, 4. הספרות הזוגיות הן 2, 0, 4, כלומר `3`. "
                "שימו לב: `n % 2` כאן בודק את זוגיות **המספר כולו**, אבל זוגיות של מספר נקבעת בדיוק לפי ספרת האחדות שלו, "
                "ולכן זה עובד. מי שבחר `2` שכח ש-0 זוגי, ומי שבחר `5` ספר את כל הספרות.")

# ---------------------------------------------------------------- MCQ 14: break
ex.predict(T, code=c('''
n = 1
while True:
    n = n * 2
    if n > 20:
        break
    print(n)
'''),
    wrong=["2\n4\n8\n16\n32", "1\n2\n4\n8\n16", "32"],
    explanation="`while True` רץ עד ש-`break` יוצא ממנו. `n` מוכפל **לפני** ההדפסה, לכן מודפסים 2, 4, 8, 16. כש-`n` "
                "נהיה 32 התנאי `n > 20` אמת, `break` יוצא מהלולאה מיד וה-`print` של אותו סיבוב לא מתבצע. "
                "מי שבחר רשימה שמסתיימת ב-32 הדפיס לפני הבדיקה, ומי שבחר רשימה שמתחילה ב-1 הדפיס לפני ההכפלה.")

# ---------------------------------------------------------------- MCQ 15: find the bug (AI code)
ex.findbug_mcq(T,
    code=c('''
n = 4096
s = 0
while n > 9:
    s = s + n % 10
    n = n // 10
print(s)
'''),
    bug_line=3, fix="while n > 0:",
    tests="assert s == 19",
    wrong_lines=[4, 5, 2],
    question="כלי AI כתב את הקוד הבא כדי לחשב את סכום הספרות של `n` (עבור 4096 התשובה צריכה להיות 19). "
             "בקוד יש באג אחד. באיזו שורה הוא נמצא?",
    explanation="התנאי `n > 9` עוצר את הלולאה כשנשארת ספרה אחת, ולכן הספרה השמאלית ביותר (4) לא נספרת: הקוד מדפיס "
                "$6+9+0=15$ במקום 19. התנאי הנכון הוא `n > 0`: ממשיכים עד שלא נשארו ספרות. שורות 4 ו-5 הן התבנית "
                "הנכונה (צבירה של `n % 10` וקיצוץ ב-`// 10`), ושורה 2 מאתחלת נכון את הסכום ל-0.")

# ---------------------------------------------------------------- MCQ 16: De Morgan
DM = [("`x <= 0 or y <= 0`", "x <= 0 or y <= 0"),
      ("`x <= 0 and y <= 0`", "x <= 0 and y <= 0"),
      ("`not x > 0 and y > 0`", "not x > 0 and y > 0"),
      ("`x < 0 or y < 0`", "x < 0 or y < 0")]
ex.mcq(T, "איזה ביטוי שקול ל-`not (x > 0 and y > 0)` עבור **כל** ערך שלם של `x` ושל `y`?",
    right=DM[0][0], wrong=[d[0] for d in DM[1:]],
    explanation="הביטוי אמת כשלא נכון ששניהם חיוביים, כלומר כשלפחות אחד מהם **אינו** חיובי. לפי כלל דה-מורגן, "
                "`not (A and B)` שווה ל-`not A or not B`, וההיפך של `x > 0` הוא `x <= 0` (לא `x < 0`: גם 0 אינו חיובי). "
                "`x <= 0 and y <= 0` דורש ששניהם לא חיוביים, וזו טעות נפוצה (שכחו להפוך את `and` ל-`or`). "
                "`not x > 0 and y > 0` מחיל את `not` רק על החלק הראשון, ו-`x < 0 or y < 0` מפספס את המקרה `x == 0`.",
    claim={"type": "stdout", "fmt": "raw", "code":
           "CANDS = " + repr(DM) + "\n"
           "for text, e in CANDS:\n"
           "    ok = True\n"
           "    for x in range(-3, 4):\n"
           "        for y in range(-3, 4):\n"
           "            if eval(e) != (not (x > 0 and y > 0)):\n"
           "                ok = False\n"
           "    if ok:\n"
           "        print(text)"})

# ---------------------------------------------------------------- MCQ 17: sentinel input
ex.predict(T, code=c('''
total = 0
x = int(input())
while x != 0:
    total += x
    x = int(input())
print(total)
'''),
    stdin="4\n-2\n5\n0\n8\n",
    wrong=["15", "9", "4"],
    explanation="זו לולאת זקיף (sentinel): קוראים ערך ראשון לפני הלולאה, ובכל סיבוב מעבדים את הערך וקוראים את הבא. "
                "הערך `0` מסמן סוף, ולכן נצברים רק `4`, `-2`, `5`: $4-2+5=7$. הקלט `8` שאחרי האפס לא נקרא כלל. "
                "מי שבחר `15` המשיך לקרוא אחרי האפס, ומי שבחר `9` התעלם מהמספר השלילי.")

# ================================================================ open 1: count digits
st = ex.steps()
st.predict("גרסה ראשונה של הפתרון, בלי טיפול מיוחד ב-0. מה ידפיס הקוד?",
    code=c('''
n = 0
count = 0
while n > 0:
    count += 1
    n //= 10
print(count)
'''),
    wrong=["1", "ERROR:ZeroDivisionError", "NONE"],
    explain="עבור $n=0$ התנאי `n > 0` שקר כבר בבדיקה הראשונה, הלולאה לא רצה אף פעם ומודפס `0`. "
            "אבל למספר 0 יש ספרה אחת, ולכן צריך לטפל במקרה הזה בנפרד.")
st.numeric("כמה סיבובים תבצע הלולאה עבור `count_digits(70500)`?",
    code="n = 70500\nc = 0\nwhile n > 0:\n    c += 1\n    n //= 10\nprint(c)",
    explain="כל סיבוב מוריד ספרה אחת: `70500 → 7050 → 705 → 70 → 7 → 0`, כלומר 5 סיבובים. האפסים נספרים כמו כל ספרה.")
st.fillblank("השלימו את השורה החסרה בפתרון.",
    lines=["def count_digits(n):", "    if n == 0:", "        return 1", "    count = 0", "___",
           "        count += 1", "        n //= 10", "    return count"],
    right="    while n > 0:",
    wrong=["    while n > 9:", "    while n >= 0:", "    while n > 1:"],
    tests="assert count_digits(0) == 1\nassert count_digits(7) == 1\nassert count_digits(70500) == 5\n"
          "assert count_digits(10) == 2",
    explain="ממשיכים כל עוד נשארו ספרות, כלומר `n > 0`. `n > 9` עוצר ספרה אחת מוקדם מדי, `n > 1` מפספס את המספר 10 "
            "(אחרי סיבוב אחד `n` הוא 1), ו-`n >= 0` לעולם לא נעצר, כי `0 // 10` הוא שוב 0.")
st.findbug("כלי AI הציע את הגרסה הבאה. באיזו שורה הבאג?",
    lines=["def count_digits(n):", "    if n == 0:", "        return 1", "    count = 0", "    while n > 0:",
           "        count += 1", "        n = n / 10", "    return count"],
    bug_index=6, fix="        n = n // 10",
    tests="assert count_digits(0) == 1\nassert count_digits(7) == 1\nassert count_digits(70500) == 5",
    explain="`/` מחזיר `float`: `7 / 10` הוא `0.7`, וזה עדיין גדול מ-0. `n` ממשיך להתחלק עשרות פעמים עד שהוא מתאפס "
            "בייצוג הממשי, ולכן הספירה שגויה לגמרי. צריך חילוק שלם `//`.")
ex.open(T, "code",
    question="כתבו פונקציה `count_digits(n)` שמקבלת מספר שלם $n\\ge 0$ ומחזירה את מספר הספרות שלו, בעזרת לולאת `while` "
             "(בלי להמיר למחרוזת). למשל `count_digits(70500)` מחזירה `5` ו-`count_digits(0)` מחזירה `1`.",
    solution="```python\ndef count_digits(n):\n    if n == 0:\n        return 1\n    count = 0\n    while n > 0:\n"
             "        count += 1\n        n //= 10\n    return count\n```\n"
             "כל סיבוב מוריד את ספרת האחדות (`n //= 10`) וסופר אותה. הלולאה נעצרת כשלא נשארו ספרות ($n=0$). "
             "המקרה $n=0$ מטופל לפני הלולאה, כי עבורו הלולאה לא רצה כלל, אבל יש לו ספרה אחת.",
    rubric=[("לולאה עם תנאי עצירה נכון `n > 0`", 3), ("קידום בחילוק שלם `n //= 10`", 3),
            ("מונה שמאותחל ל-0 וגדל בכל סיבוב", 2), ("טיפול במקרה הקצה $n=0$", 2)],
    pitfalls=["שכחת המקרה $n=0$: הלולאה לא רצה ומוחזר 0 במקום 1.",
              "`n / 10` במקום `n // 10` מייצר מספר ממשי שלא מגיע ל-0 אחרי מספר הספרות.",
              "תנאי `n > 9` מפספס את הספרה האחרונה."],
    steps=st,
    tests="assert count_digits(0) == 1\nassert count_digits(7) == 1\nassert count_digits(70500) == 5\n"
          "assert count_digits(999999) == 6",
    points=10)

# ================================================================ open 2: reverse a number
st = ex.steps()
st.predict("מה ידפיס הקוד הבא, שמשתמש בפונקציה מהפתרון?",
    code=c('''
def reverse_number(n):
    r = 0
    while n > 0:
        r = r * 10 + n % 10
        n //= 10
    return r

print(reverse_number(1200), reverse_number(907))
'''),
    wrong=["0021 709", "21 79", "12 709"],
    explain="`1200` מתהפך ל-`0021`, אבל זה מספר ולא מחרוזת, ולכן האפסים המובילים נעלמים: `21`. ב-`907` האפס "
            "האמצעי נשמר: `709`.")
st.choice("מה ערכם של `r` ושל `n` אחרי **שני** סיבובים בקריאה `reverse_number(4731)`?",
    right="`r = 13`, `n = 47`",
    wrong=["`r = 31`, `n = 47`", "`r = 13`, `n = 473`", "`r = 137`, `n = 4`"],
    explain="סיבוב 1: `r = 0 * 10 + 1 = 1`, `n = 473`. סיבוב 2: `r = 1 * 10 + 3 = 13`, `n = 47`. "
            "`r` בונה את המספר ההפוך משמאל לימין, ולכן הספרה הראשונה שנלקחה (1) היא השמאלית.",
    claim={"type": "stdout", "fmt": "raw", "code":
           "n, r = 4731, 0\nfor _ in range(2):\n    r = r * 10 + n % 10\n    n //= 10\n"
           "print('`r = ' + str(r) + '`, `n = ' + str(n) + '`')"})
st.order("סדרו את שורות הפתרון.",
    lines=["def reverse_number(n):", "    r = 0", "    while n > 0:", "        r = r * 10 + n % 10",
           "        n //= 10", "    return r"],
    tests="assert reverse_number(4731) == 1374\nassert reverse_number(5) == 5\nassert reverse_number(1200) == 21",
    explain="אתחול הצובר, לולאה עם תנאי עצירה, הוספת הספרה הנוכחית ל-`r` **לפני** שמקצצים אותה מ-`n`, והחזרה אחרי הלולאה.")
st.findbug("באיזו שורה הבאג בגרסה הזו?",
    lines=["def reverse_number(n):", "    r = 0", "    while n > 0:", "        r = r + n % 10",
           "        n //= 10", "    return r"],
    bug_index=3, fix="        r = r * 10 + n % 10",
    tests="assert reverse_number(4731) == 1374\nassert reverse_number(5) == 5",
    explain="בלי הכפלה ב-10, `r` רק מחבר את הספרות (מתקבל סכום הספרות 15 במקום 1374). ההכפלה ב-10 \"מפנה מקום\" "
            "לספרה החדשה בצד ימין.")
ex.open(T, "code",
    question="כתבו פונקציה `reverse_number(n)` שמקבלת מספר שלם $n\\ge 0$ ומחזירה את המספר שספרותיו בסדר הפוך, "
             "בעזרת `%` ו-`//` בלבד (בלי מחרוזות). למשל `reverse_number(4731)` מחזירה `1374` "
             "ו-`reverse_number(1200)` מחזירה `21`.",
    solution="```python\ndef reverse_number(n):\n    r = 0\n    while n > 0:\n        r = r * 10 + n % 10\n"
             "        n //= 10\n    return r\n```\n"
             "בכל סיבוב לוקחים את ספרת האחדות של `n` ומצרפים אותה מימין ל-`r` (הכפלה ב-10 ואז חיבור). "
             "כש-`n` מגיע ל-0 כל הספרות הועברו. עבור $n=0$ הלולאה לא רצה ומוחזר 0, כנדרש.",
    rubric=[("לולאה שרצה כל עוד `n > 0`", 3), ("עדכון `r = r * 10 + n % 10`", 4), ("קיצוץ `n //= 10`", 2),
            ("החזרת `r` אחרי הלולאה", 1)],
    pitfalls=["שכחת ההכפלה ב-10 נותנת את סכום הספרות.",
              "עדכון `n` לפני השימוש ב-`n % 10` מאבד את ספרת האחדות.",
              "ציפייה ש-`reverse_number(1200)` יחזיר `0021`: מספר לא שומר אפסים מובילים."],
    steps=st,
    tests="assert reverse_number(4731) == 1374\nassert reverse_number(0) == 0\nassert reverse_number(1200) == 21\n"
          "assert reverse_number(9) == 9",
    points=10)

# ================================================================ open 3: Collatz steps
st = ex.steps()
st.numeric("מה תחזיר `collatz_steps(6)`?",
    code="n, s = 6, 0\nwhile n != 1:\n    if n % 2 == 0:\n        n = n // 2\n    else:\n        n = 3 * n + 1\n"
         "    s += 1\nprint(s)",
    explain="הסדרה: `6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1`. יש בה 8 מעברים, ולכן 8 צעדים.")
st.numeric("מהו הערך **הגדול ביותר** ש-`n` מקבל במהלך `collatz_steps(7)`?",
    code="n, m = 7, 7\nwhile n != 1:\n    if n % 2 == 0:\n        n = n // 2\n    else:\n        n = 3 * n + 1\n"
         "    if n > m:\n        m = n\nprint(m)",
    explain="`7 → 22 → 11 → 34 → 17 → 52 → 26 → 13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1`. הערך הגדול ביותר הוא 52. "
            "הסדרה עולה ויורדת, ולכן אי אפשר לנחש את מספר הסיבובים מראש: זו בדיוק דוגמה ללולאת `while`.")
st.fillblank("השלימו את תנאי הלולאה.",
    lines=["def collatz_steps(n):", "    steps = 0", "___", "        if n % 2 == 0:", "            n = n // 2",
           "        else:", "            n = 3 * n + 1", "        steps += 1", "    return steps"],
    right="    while n != 1:",
    wrong=["    while n > 2:", "    while n % 2 == 0:", "    while n != 2:"],
    tests="assert collatz_steps(1) == 0\nassert collatz_steps(2) == 1\nassert collatz_steps(6) == 8\n"
          "assert collatz_steps(7) == 16",
    explain="עוצרים בדיוק כשמגיעים ל-1. `n > 2` עוצר כבר ב-2 (צעד אחד מוקדם), `n % 2 == 0` עוצר במספר האי-זוגי הראשון, "
            "ו-`n != 2` עוצר צעד לפני הסוף.")
st.findbug("בגרסה הבאה הפונקציה מחזירה 1 כמעט תמיד. באיזו שורה הבאג?",
    lines=["def collatz_steps(n):", "    steps = 0", "    while n != 1:", "        if n % 2 == 0:",
           "            n = n // 2", "        else:", "            n = 3 * n + 1", "    steps += 1", "    return steps"],
    bug_index=7, fix="        steps += 1",
    tests="assert collatz_steps(6) == 8\nassert collatz_steps(1) == 0",
    explain="`steps += 1` מוזח ברמה של גוף הפונקציה, ולכן הוא מחוץ ללולאה ומתבצע פעם אחת בלבד אחריה. "
            "בפייתון ההזחה היא שקובעת מה בתוך הלולאה: צריך להזיח את השורה פנימה, לאותה רמה של ה-`if`.")
ex.open(T, "code",
    question="סדרת קולץ: מתחילים ממספר שלם $n\\ge 1$. אם $n$ זוגי מחלקים אותו ב-2, ואחרת מחליפים אותו ב-$3n+1$. "
             "חוזרים על זה עד שמגיעים ל-1.\nכתבו פונקציה `collatz_steps(n)` שמחזירה כמה צעדים נדרשים כדי להגיע ל-1. "
             "למשל `collatz_steps(6)` מחזירה `8` ו-`collatz_steps(1)` מחזירה `0`.",
    solution="```python\ndef collatz_steps(n):\n    steps = 0\n    while n != 1:\n        if n % 2 == 0:\n"
             "            n = n // 2\n        else:\n            n = 3 * n + 1\n        steps += 1\n    return steps\n```\n"
             "אין דרך לדעת מראש כמה סיבובים יידרשו, ולכן זו לולאת `while` עם תנאי עצירה `n != 1`. "
             "בכל סיבוב בוחרים ענף לפי הזוגיות וסופרים צעד. עבור $n=1$ הלולאה לא רצה ומוחזר 0. "
             "משתמשים ב-`//` ולא ב-`/` כדי ש-`n` יישאר שלם.",
    rubric=[("תנאי עצירה `n != 1`", 3), ("ענף זוגי `n // 2` וענף אי-זוגי `3 * n + 1` עם `if`/`else`", 4),
            ("מונה צעדים בתוך הלולאה", 2), ("החזרת המונה", 1)],
    pitfalls=["מונה שמוזח מחוץ ללולאה נספר פעם אחת בלבד.",
              "שני `if` נפרדים במקום `if`/`else`: אחרי החילוק ב-2 המספר נבדק שוב באותו סיבוב.",
              "`n / 2` הופך את `n` ל-`float`."],
    steps=st,
    tests="assert collatz_steps(1) == 0\nassert collatz_steps(6) == 8\nassert collatz_steps(7) == 16\n"
          "assert collatz_steps(27) == 111",
    points=10)

# ================================================================ open 4: guessing loop (sentinel input)
GUESS = c('''
def guess_game(secret):
    tries = 0
    guess = -1
    while guess != secret:
        guess = int(input())
        tries += 1
        if guess < secret:
            print("higher")
        elif guess > secret:
            print("lower")
    print("correct")
    return tries
''')
GUESS_TESTS = ('feed = iter(["50", "25", "37"])\ninput = lambda *a: next(feed)\nassert guess_game(37) == 3\n'
               'feed = iter(["8"])\nassert guess_game(8) == 1\nfeed = iter(["1", "99", "2", "3"])\n'
               'assert guess_game(3) == 4')
st = ex.steps()
st.predict("מה ידפיס הקוד הבא?",
    code=GUESS + "\n\nprint(guess_game(37))", stdin="50\n25\n37\n",
    wrong=["lower\nhigher\ncorrect\n2", "higher\nlower\ncorrect\n3", "lower\nhigher\n3"],
    explain="50 גדול מ-37 ולכן `lower`; 25 קטן ולכן `higher`; 37 שווה, אף ענף לא מדפיס, והלולאה נעצרת. אחרי הלולאה "
            "מודפס `correct`, ואז הערך המוחזר 3 (שלושה ניחושים, כולל הנכון).")
st.numeric("משתמש מקליד `10`, `90`, `55`, `60` כש-`secret` הוא 60. כמה פעמים תיקרא `input()`?",
    code="secret, tries, guess = 60, 0, -1\nwhile guess != secret:\n    guess = int(input())\n    tries += 1\nprint(tries)",
    stdin="10\n90\n55\n60\n",
    explain="קריאה אחת בכל סיבוב, והלולאה נעצרת מיד אחרי הניחוש 60: ארבע קריאות.")
st.predict("מה יקרה אם נאתחל `guess = secret` במקום `guess = -1`? מה ידפיס הקוד?",
    code=GUESS.replace("guess = -1", "guess = secret") + "\n\nprint(guess_game(5))", stdin="5\n",
    wrong=["correct\n1", "ERROR:NameError", "NONE"],
    explain="התנאי `guess != secret` נבדק **לפני** הסיבוב הראשון ומיד שקר, לכן הלולאה לא רצה אף פעם, לא נקרא שום קלט, "
            "ומוחזר 0. בשביל זה מאתחלים את `guess` לערך שבטוח שונה מהסוד.")
st.fillblank("השלימו את השורה החסרה.",
    lines=GUESS.split("\n")[:3] + ["___"] + GUESS.split("\n")[4:],
    right="    while guess != secret:",
    wrong=["    while guess == secret:", "    while guess < secret:", "    while tries < 3:"],
    tests=GUESS_TESTS,
    explain="ממשיכים לבקש ניחוש כל עוד הניחוש **שונה** מהסוד. `guess == secret` לא נכנס ללולאה בכלל, `guess < secret` "
            "נעצר אחרי ניחוש גבוה מדי, ו-`tries < 3` סופר ניסיונות במקום לבדוק את הניחוש.")
ex.open(T, "code",
    question="כתבו פונקציה `guess_game(secret)` שקוראת ניחושים מהמשתמש (מספר שלם בכל שורה, עם `input()`) עד שהמשתמש "
             "מנחש את `secret`. אחרי כל ניחוש שגוי היא מדפיסה `higher` אם הסוד גדול מהניחוש, או `lower` אם הוא קטן ממנו. "
             "כשהניחוש נכון היא מדפיסה `correct` ומחזירה את מספר הניחושים (כולל הנכון).",
    solution="```python\n" + GUESS + "\n```\n"
             "מספר הסיבובים תלוי במשתמש, ולכן זו לולאת `while` שתנאי העצירה שלה הוא \"הניחוש שווה לסוד\". "
             "`guess` מאותחל ל-`-1` כדי שהתנאי יהיה אמת בבדיקה הראשונה (בהנחה שהסוד אינו שלילי). "
             "בכל סיבוב קוראים, סופרים ומדפיסים רמז; כשהניחוש נכון שני התנאים שקר ולא מודפס רמז.",
    rubric=[("לולאה שנעצרת בדיוק כשהניחוש שווה לסוד", 4), ("קריאה והמרה `int(input())` בתוך הלולאה", 2),
            ("רמז נכון עם `if`/`elif`", 3), ("ספירת ניסיונות והחזרה, הדפסת `correct`", 3)],
    pitfalls=["אתחול `guess` לערך שעלול להיות שווה לסוד: הלולאה לא רצה.",
              "שכחת `int(...)`: השוואה בין מחרוזת למספר (`\"5\" != 5` תמיד אמת, והלולאה לא נעצרת).",
              "הדפסת `lower`/`higher` הפוכים: הרמז מתאר את הסוד ביחס לניחוש."],
    steps=st,
    tests=GUESS_TESTS,
    points=12)

# ================================================================ open 5: first k whose sum passes a limit
st = ex.steps()
st.numeric("בקריאה `first_sum_over(20)`, מה ערכו של `total` כשהלולאה נעצרת?",
    code="limit, k, total = 20, 0, 0\nwhile total <= limit:\n    k += 1\n    total += k\nprint(total)",
    explain="`total` עובר `1, 3, 6, 10, 15, 21`. רק כש-`total` הוא 21 התנאי `21 <= 20` נכשל. הפונקציה מחזירה `k = 6`.")
st.predict("מה ידפיס הקוד הבא?",
    code=c('''
limit = 0
k = 0
total = 0
while total <= limit:
    k += 1
    total += k
print(k, total)
'''),
    wrong=["0 0", "1 0", "2 3"],
    explain="בבדיקה הראשונה `0 <= 0` אמת, ולכן מתבצע סיבוב אחד: `k = 1`, `total = 1`. עכשיו `1 <= 0` שקר. "
            "התנאי `<=` (ולא `<`) הוא שגורם לסיבוב הזה, כי מחפשים סכום **גדול ממש** מהגבול.")
st.findbug("באיזו שורה הבאג? (הפונקציה צריכה להחזיר את ה-$k$ הקטן ביותר שעבורו הסכום **גדול ממש** מהגבול.)",
    lines=["def first_sum_over(limit):", "    k = 0", "    total = 0", "    while total < limit:", "        k += 1",
           "        total += k", "    return k"],
    bug_index=3, fix="    while total <= limit:",
    tests="assert first_sum_over(10) == 5\nassert first_sum_over(0) == 1\nassert first_sum_over(11) == 5",
    explain="עם `<` הלולאה נעצרת כשהסכום **שווה** לגבול. עבור `limit = 10` היא נעצרת ב-`total = 10` ומחזירה 4, אבל "
            "$1+2+3+4=10$ אינו גדול מ-10. בעיית גבול קלאסית: תמיד לבדוק את המקרה שבו הסכום שווה בדיוק לגבול.")
ex.open(T, "code",
    question="כתבו פונקציה `first_sum_over(limit)` שמקבלת מספר שלם $limit\\ge 0$ ומחזירה את המספר הקטן ביותר $k$ "
             "שעבורו $1+2+\\dots+k > limit$. השתמשו בלולאת `while` ובצובר. למשל `first_sum_over(10)` מחזירה `5` "
             "(כי $1+2+3+4=10$ אינו גדול מ-10, אבל $1+\\dots+5=15$ כן).",
    solution="```python\ndef first_sum_over(limit):\n    k = 0\n    total = 0\n    while total <= limit:\n"
             "        k += 1\n        total += k\n    return k\n```\n"
             "הלולאה ממשיכה כל עוד הסכום **עדיין לא** עבר את הגבול (`total <= limit`). בכל סיבוב מוסיפים את המספר הבא. "
             "כשהלולאה נעצרת, `total` גדול מהגבול בפעם הראשונה ו-`k` הוא המספר האחרון שנוסף.",
    rubric=[("תנאי `total <= limit` (כולל המקרה של שוויון)", 4), ("קידום `k` לפני הוספתו לצובר", 3),
            ("אתחול נכון של `k` ושל `total`", 2), ("החזרת `k`", 1)],
    pitfalls=["`<` במקום `<=`: שגיאה כשהסכום שווה בדיוק לגבול.",
              "הוספת `k` לצובר לפני הקידום מוסיפה 0 בסיבוב הראשון ומזיזה את כל התשובה באחד."],
    steps=st,
    tests="assert first_sum_over(10) == 5\nassert first_sum_over(0) == 1\nassert first_sum_over(20) == 6\n"
          "assert first_sum_over(14) == 5\nassert first_sum_over(15) == 6",
    points=10)

ex.save()
