"""SAMP-06: original exam-style set, week 6 (for loops, range and strings).
Run:  PYTHONUTF8=1 py tools/gen/gen_SAMP-06.py   (from the app root)"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pyq import Exam  # noqa: E402

T = "for_strings"
ex = Exam("SAMP-06", "סט מקורי בסגנון מבחן · שבוע 6: לולאת for, range ומחרוזות")


def c(s):
    return s.strip("\n")


# ---------------------------------------------------------------- MCQ 1: range with a step
ex.predict(T, code=c('''
for i in range(2, 11, 3):
    print(i, end=" ")
'''),
    wrong=["2 5 8 11", "3 6 9", "2 5 8 10"],
    explanation="`range(a, b, step)` מתחיל ב-`a`, מתקדם ב-`step`, ועוצר **לפני** `b`. לכן 2, 5, 8; הערך הבא, 11, "
                "כבר אינו קטן מ-11. מי שבחר רשימה שמסתיימת ב-11 כלל את הגבול העליון, ו-`3 6 9` מתחיל מ-`step` במקום מ-`a`.")

# ---------------------------------------------------------------- MCQ 2: negative step
ex.predict(T, code=c('''
for i in range(5, -1, -2):
    print(i, end=" ")
'''),
    wrong=["5 3 1 -1", "5 3", "4 2 0"],
    explanation="צעד שלילי סופר אחורה, ושוב הגבול `-1` **לא נכלל**: מתחילים ב-5, יורדים ב-2, ועוצרים לפני שמגיעים "
                "ל-`-1` או עוברים אותו. מתקבל `5 3 1`. מי שבחר רשימה שמסתיימת ב-`-1` כלל את הגבול, ו-`4 2 0` "
                "התחיל מ-4 כאילו ההתחלה לא נכללת.")

# ---------------------------------------------------------------- MCQ 3: length of a range
ex.predict(T, code=c('''
print(len(range(10, 0, -2)), len(range(3, 3)), len(range(0, 10, 4)))
'''),
    wrong=["6 1 3", "5 0 2", "5 1 3"],
    explanation="`range(10, 0, -2)` הוא `10, 8, 6, 4, 2` (בלי 0): 5 איברים. `range(3, 3)` ריק, כי ההתחלה כבר אינה "
                "קטנה מהסוף: 0. `range(0, 10, 4)` הוא `0, 4, 8`: 3 איברים. מי שבחר `6 1 3` כלל את הגבולות, "
                "ומי שבחר `5 0 2` שכח שההתחלה 0 נספרת.")

# ---------------------------------------------------------------- MCQ 4: empty range
RANGES = ["range(5, 1)", "range(5, 1, -1)", "range(1, 5)", "range(-3, 0)"]
ex.mcq(T, "איזו מהלולאות הבאות **לא תבצע אף סיבוב**? (בכל אחת הגוף הוא `print(i)`)",
    right="`for i in range(5, 1):`", wrong=[f"`for i in {r}:`" for r in RANGES[1:]],
    explanation="בלי צעד, `range` סופר קדימה בצעד 1, ומ-5 אי אפשר להגיע קדימה ל-1: הטווח ריק והלולאה לא רצה. "
                "`range(5, 1, -1)` סופר אחורה ונותן `5, 4, 3, 2`. `range(1, 5)` נותן `1, 2, 3, 4`. "
                "`range(-3, 0)` נותן `-3, -2, -1`: התחלה שלילית אינה בעיה כל עוד היא קטנה מהסוף.",
    claim={"type": "stdout", "fmt": "raw", "code":
           "for r in " + repr(RANGES) + ":\n"
           "    if len(eval(r)) == 0:\n"
           "        print('`for i in ' + r + ':`')"})

# ---------------------------------------------------------------- MCQ 5: counting characters
ex.predict(T, code=c('''
s = "banana"
count = 0
for ch in s:
    if ch == "a":
        count += 1
print(count, s.count("an"), s.count("ana"))
'''),
    wrong=["3 2 2", "3 3 1", "2 2 1"],
    explanation="הלולאה סופרת את האותיות `a`: יש שלוש. `s.count(\"an\")` סופר מופעים של תת-המחרוזת: `b` `an` `an` `a`, כלומר 2. "
                "`s.count(\"ana\")` סופר מופעים **שאינם חופפים**: אחרי שנמצא `ana` במקומות 1 עד 3, החיפוש ממשיך ממקום 4, "
                "ושם נשאר רק `na`. לכן 1, אף ש-`ana` מופיע פעמיים אם מרשים חפיפה. מי שבחר `3 2 2` ספר מופעים חופפים.")

# ---------------------------------------------------------------- MCQ 6: building a string
ex.predict(T, code=c('''
s = "abc"
r = ""
t = ""
for ch in s:
    r = ch + r
    t = t + ch * 2
print(r, t)
'''),
    wrong=["abc aabbcc", "cba abcabc", "cba ccbbaa"],
    explanation="`r = ch + r` מצמיד כל תו **משמאל** למה שנבנה עד כה, ולכן המחרוזת מתהפכת: `a`, `ba`, `cba`. "
                "`t = t + ch * 2` מצמיד מימין את התו פעמיים (`*` על מחרוזת היא חזרה): `aa`, `aabb`, `aabbcc`. "
                "מי שבחר `abc` עבור `r` בלבל בין `ch + r` ל-`r + ch`, ומי שבחר `abcabc` חשב ש-`ch * 2` חוזר על כל המחרוזת.")

# ---------------------------------------------------------------- MCQ 7: slicing
ex.predict(T, code=c('''
s = "computer"
print(s[1:4], s[-3:], s[::2])
'''),
    wrong=["ompu ter cmue", "omp ute cmue", "omp ter optr"],
    explanation="האינדקסים: `c=0 o=1 m=2 p=3 u=4 t=5 e=6 r=7`. `s[1:4]` לוקח את 1, 2, 3 (בלי 4): `omp`. `s[-3:]` "
                "לוקח את שלושת התווים האחרונים: `ter`. `s[::2]` לוקח כל תו שני מההתחלה: אינדקסים 0, 2, 4, 6, כלומר `cmue`. "
                "מי שבחר `ompu` כלל את הגבול העליון, ו-`optr` התחיל מאינדקס 1 במקום 0.")

# ---------------------------------------------------------------- MCQ 8: negative slicing
ex.predict(T, code=c('''
s = "python"
print(s[::-1], s[4:1:-1], s[-1])
'''),
    wrong=["nohtyp hty n", "nohtyp oht p", "nohtyp ohty n"],
    explanation="`s[::-1]` הופך את כל המחרוזת: `nohtyp`. `s[4:1:-1]` מתחיל באינדקס 4 (`o`) והולך אחורה עד לפני "
                "אינדקס 1: אינדקסים 4, 3, 2, כלומר `oht`. `s[-1]` הוא התו האחרון, `n`. מי שבחר `hty` הניח שהחיתוך "
                "לוקח את 1 עד 4 ואז הופך, ומי שבחר `p` עבור `s[-1]` חשב שאינדקס שלילי סופר מההתחלה.")

# ---------------------------------------------------------------- MCQ 9: string methods
ex.predict(T, code=c('''
s = "Hello World"
print(s.find("o"), s.find("z"))
print(s.replace("l", "L"))
print(s.count("l"), "W" in s, "w" in s)
'''),
    wrong=["5 -1\nHeLLo WorLd\n3 True False", "4 -1\nHeLlo World\n3 True False",
           "4 -1\nHeLLo WorLd\n3 True True"],
    explanation="`find` מחזירה את האינדקס של המופע **הראשון** (האינדקסים מתחילים ב-0, ולכן `o` הראשון הוא באינדקס 4), "
                "ו-`-1` כשאין מופע. `replace` בלי מספר שלישי מחליפה **את כל** המופעים: `HeLLo WorLd`. `count(\"l\")` הוא 3, "
                "ו-`in` רגיש לאותיות גדולות וקטנות: `\"W\" in s` אמת אבל `\"w\" in s` שקר. מי שבחר 5 ספר מ-1, "
                "ומי שבחר `HeLlo World` חשב ש-`replace` מחליפה רק מופע אחד.")

# ---------------------------------------------------------------- MCQ 10: immutability
ex.predict(T, code=c('''
s = "cat"
s[0] = "b"
print(s)
'''),
    wrong=["bat", "cat", "ERROR:IndexError"],
    explanation="מחרוזות בפייתון הן **בלתי ניתנות לשינוי** (immutable): אי אפשר להציב לתו בודד, והשורה `s[0] = \"b\"` "
                "מעלה `TypeError` לפני שמשהו מודפס. כדי לקבל `bat` בונים מחרוזת חדשה: `s = \"b\" + s[1:]`. "
                "`IndexError` היה מתקבל רק באינדקס שמחוץ לטווח, ו-0 הוא אינדקס חוקי.")

# ---------------------------------------------------------------- MCQ 11: methods return new strings
ex.predict(T, code=c('''
s = "Mix"
t = s.upper()
s.lower()
print(s, t)
'''),
    wrong=["mix MIX", "MIX MIX", "Mix Mix"],
    explanation="מתודות של מחרוזת **לא משנות** את המחרוזת: הן מחזירות מחרוזת חדשה. `t` מקבל את `MIX`. "
                "בשורה `s.lower()` התוצאה החדשה לא נשמרת בשום משתנה, ולכן היא אובדת ו-`s` נשאר `Mix`. "
                "מי שבחר `mix` עבור `s` חשב ש-`lower()` משנה את `s` במקום; כדי לשנות צריך `s = s.lower()`.")

# ---------------------------------------------------------------- MCQ 12: nested loops pattern
ex.predict(T, code=c('''
for i in range(1, 4):
    line = ""
    for j in range(i):
        line += "*"
    print(line)
'''),
    wrong=["**\n***\n****", "*\n**\n***\n****", "***\n***\n***"],
    explanation="הלולאה החיצונית רצה עבור `i = 1, 2, 3`. הפנימית רצה `i` פעמים, ולכן בכל שורה יש `i` כוכביות: "
                "1, 2, 3. `line` מאופס בתחילת כל שורה, כי הוא מוגדר **בתוך** הלולאה החיצונית. מי שבחר ארבע שורות "
                "חשב ש-`range(1, 4)` כולל את 4, ומי שבחר שלוש שורות של `***` הניח שהפנימית רצה תמיד 3 פעמים.")

# ---------------------------------------------------------------- MCQ 13: nested loop count
ex.predict(T, code=c('''
count = 0
for i in range(4):
    for j in range(i, 4):
        count += 1
print(count)
'''),
    wrong=["16", "6", "4"],
    explanation="הלולאה הפנימית מתחילה ב-`i`, ולכן מספר הסיבובים שלה הוא `4 - i`: עבור `i = 0, 1, 2, 3` זה "
                "$4+3+2+1=10$. מי שבחר 16 הניח שהפנימית רצה תמיד 4 פעמים ($4\\cdot 4$), ו-6 הוא מספר הזוגות עם `i < j` "
                "בלבד (בלי `j == i`).")

# ---------------------------------------------------------------- MCQ 14: invariant
INV = [("`total` שווה לסכום הספרות של `s[:i]`", "total == sum(int(d) for d in s[:i])"),
       ("`total` שווה לסכום הספרות של `s[:i + 1]`", "total == sum(int(d) for d in s[:i + 1])"),
       ("`total` שווה לסכום כל הספרות של `s`", "total == sum(int(d) for d in s)"),
       ("`total` שווה ל-`i`", "total == i")]
ex.mcq(T, "מה נכון לגבי הערך של `total` בנקודה המסומנת, **בתחילת כל סיבוב**?\n" + c('''
```python
s = "31415"
total = 0
for i in range(len(s)):
    # <-- here
    total += int(s[i])
print(total)
```'''),
    right=INV[0][0], wrong=[x[0] for x in INV[1:]],
    explanation="זו **שמורת לולאה** (invariant): טענה שנכונה בכל פעם שמגיעים לתחילת הסיבוב. בסיבוב עם אינדקס `i` "
                "כבר נוספו הספרות באינדקסים `0` עד `i - 1`, כלומר בדיוק `s[:i]` (בפעם הראשונה `s[:0]` ריק והסכום 0, "
                "ואכן `total = 0`). `s[:i + 1]` כולל גם את הספרה שעוד לא נוספה, וזה נכון רק **אחרי** השורה `total += ...`. "
                "סכום כל הספרות נכון רק בסוף, ו-`total == i` נכון רק במקרה בסיבוב הראשון. מהשמורה נובע מיד שבסוף "
                "(`i == len(s)`) `total` הוא סכום כל הספרות.",
    claim={"type": "stdout", "fmt": "raw", "code":
           "CANDS = " + repr(INV) + "\n"
           "for text, e in CANDS:\n"
           "    ok = True\n"
           "    for s in ['31415', '', '7', '909']:\n"
           "        total = 0\n"
           "        for i in range(len(s)):\n"
           "            if not eval(e):\n"
           "                ok = False\n"
           "            total += int(s[i])\n"
           "    if ok:\n"
           "        print(text)"})

# ---------------------------------------------------------------- MCQ 15: edge cases of slicing
ex.predict(T, code=c('''
s = "a"
print(s[-1] + s[1:] + s[::-1])
print(len(s[1:]), len(s[5:]))
'''),
    wrong=["ERROR:IndexError", "a\n0 0", "aa\n0 1"],
    explanation="במחרוזת בת תו אחד, `s[-1]` הוא `a`, `s[1:]` היא המחרוזת **הריקה** ו-`s[::-1]` הוא שוב `a`: יחד `aa`. "
                "חיתוך (slice) לעולם לא מעלה שגיאה, גם כשהגבולות מחוץ לטווח: `s[5:]` פשוט ריק, באורך 0. "
                "מי שבחר `IndexError` בלבל בין חיתוך לגישה לתו בודד: `s[5]` כן היה מעלה `IndexError`.")

# ---------------------------------------------------------------- MCQ 16: sliding window predict
ex.predict(T, code=c('''
digits = "3172946"
k = 3
best = 0
for i in range(len(digits) - k + 1):
    w = digits[i:i + k]
    total = int(w[0]) + int(w[1]) + int(w[2])
    if total > best:
        best = total
print(best)
'''),
    wrong=["18", "946", "15"],
    explanation="**חלון מחליק** בגודל 3 עובר על כל רצף של 3 ספרות סמוכות: `317`=11, `172`=10, `729`=18, `294`=15, "
                "`946`=19. יש `len(digits) - k + 1 = 5` חלונות, והמקסימום 19. מי שבחר 18 השתמש ב-`range(len(digits) - k)` "
                "ופספס את החלון האחרון, ו-`946` הוא החלון עצמו ולא הסכום שלו.")

# ---------------------------------------------------------------- MCQ 17: find the bug (sliding window)
ex.findbug_mcq(T,
    code=c('''
digits = "3172946"
k = 3
best = 0
for i in range(len(digits) - k):
    total = 0
    for j in range(i, i + k):
        total += int(digits[j])
    if total > best:
        best = total
print(best)
'''),
    bug_line=4, fix="for i in range(len(digits) - k + 1):",
    tests="assert best == 19",
    wrong_lines=[6, 3, 8],
    question="כלי AI כתב את הקוד הבא כדי למצוא את הסכום הגדול ביותר של 3 ספרות סמוכות (התשובה צריכה להיות 19). "
             "בקוד יש באג אחד. באיזו שורה הוא נמצא?",
    explanation="החלון האחרון מתחיל באינדקס `len(digits) - k` (כאן 4, החלון `946`), ו-`range(len(digits) - k)` עוצר "
                "**לפני** 4. לכן הקוד מדפיס 18 במקום 19. התיקון: `range(len(digits) - k + 1)`. שורה 6 נכונה: "
                "`range(i, i + k)` עובר בדיוק על `k` הספרות של החלון. שורה 3 מאתחלת ל-0, וזה בסדר כי סכום ספרות אינו "
                "שלילי, ושורה 8 היא עדכון מקסימום רגיל. off-by-one בגבול של `range` הוא הבאג הנפוץ ביותר בקוד של חלון.")

# ================================================================ open 1: palindrome
PAL_TESTS = ('assert is_palindrome("abba")\nassert is_palindrome("racecar")\nassert not is_palindrome("abca")\n'
             'assert is_palindrome("")\nassert is_palindrome("x")\nassert not is_palindrome("ab")')
st = ex.steps()
st.numeric("כמה סיבובים תבצע הלולאה בקריאה `is_palindrome(\"racecar\")`?",
    code='s = "racecar"\nc = 0\nfor i in range(len(s) // 2):\n    c += 1\nprint(c)',
    explain="`len(s) // 2` הוא `7 // 2 = 3`: משווים את הזוגות `(0, 6)`, `(1, 5)`, `(2, 4)`. התו האמצעי (אינדקס 3) "
            "אינו צריך השוואה.")
st.fillblank("השלימו את התנאי.",
    lines=["def is_palindrome(s):", "    for i in range(len(s) // 2):", "___", "            return False",
           "    return True"],
    right="        if s[i] != s[len(s) - 1 - i]:",
    wrong=["        if s[i] != s[len(s) - i]:", "        if s[i] == s[len(s) - 1 - i]:",
           "        if s[i] != s[i + 1]:"],
    tests=PAL_TESTS,
    explain="התו שמול `s[i]` הוא `s[len(s) - 1 - i]` (עבור `i = 0` זה האחרון, `s[-1]`). `s[len(s) - i]` חורג מהטווח "
            "ב-`i = 0` ומעלה `IndexError`; `==` הופך את הלוגיקה; ו-`s[i + 1]` משווה לשכן ולא לתו הנגדי.")
st.predict("מה ידפיס הקוד הבא?",
    code=c('''
def is_palindrome(s):
    for i in range(len(s) // 2):
        if s[i] != s[len(s) - 1 - i]:
            return False
    return True

print(is_palindrome("Abba"), is_palindrome("abba"), is_palindrome(""))
'''),
    wrong=["True True True", "False True False", "True True False"],
    explain="`A` ו-`a` הם תווים שונים, ולכן `\"Abba\"` אינו פלינדרום לפי הפונקציה. במחרוזת הריקה הלולאה לא רצה "
            "(`range(0)` ריק) ומוחזר `True`: מקרה קצה שכדאי לבדוק תמיד.")
st.findbug("בגרסה הבאה הפונקציה מחזירה `True` עבור `\"abca\"`. באיזו שורה הבאג?",
    lines=["def is_palindrome(s):", "    for i in range(len(s) // 2):", "        if s[i] != s[len(s) - 1 - i]:",
           "            return False", "        return True"],
    bug_index=4, fix="    return True",
    tests=PAL_TESTS,
    explain="`return True` מוזח בתוך הלולאה, ולכן הפונקציה חוזרת כבר אחרי הזוג הראשון (`a` מול `a`). "
            "\"פלינדרום\" אפשר לקבוע רק אחרי שכל הזוגות נבדקו, כלומר **אחרי** הלולאה. זה באג נפוץ גם בקוד שכלי AI מייצר.")
ex.open(T, "code",
    question="כתבו פונקציה `is_palindrome(s)` שמחזירה `True` אם המחרוזת `s` נקראת אותו דבר משני הכיוונים, ו-`False` "
             "אחרת. השתמשו בלולאת `for` שמשווה תווים נגדיים (בלי `s[::-1]`). מחרוזת ריקה ומחרוזת בת תו אחד הן פלינדרום.",
    solution="```python\ndef is_palindrome(s):\n    for i in range(len(s) // 2):\n        if s[i] != s[len(s) - 1 - i]:\n"
             "            return False\n    return True\n```\n"
             "משווים את התו ה-`i` מההתחלה לתו ה-`i` מהסוף. מספיק לעבור על החצי הראשון. ברגע שנמצא זוג שונה אפשר להחזיר "
             "`False`; רק אחרי שכל הזוגות שווים מחזירים `True`. במחרוזת ריקה או בת תו אחד הלולאה לא רצה ומוחזר `True`.",
    rubric=[("לולאה על החצי הראשון `range(len(s) // 2)`", 3), ("השוואה לאינדקס הנגדי `len(s) - 1 - i`", 4),
            ("`return False` בתוך הלולאה ו-`return True` אחריה", 3)],
    pitfalls=["`return True` בתוך הלולאה מחליט אחרי זוג אחד.",
              "`s[len(s) - i]` במקום `s[len(s) - 1 - i]` חורג מהטווח.",
              "שכחת מקרי הקצה: מחרוזת ריקה או בת תו אחד."],
    steps=st,
    tests=PAL_TESTS,
    points=10)

# ================================================================ open 2: count vowels
VOW_TESTS = ('assert count_vowels("Apple") == 2\nassert count_vowels("") == 0\nassert count_vowels("rhythm") == 0\n'
             'assert count_vowels("EDUCATION") == 5')
st = ex.steps()
st.predict("מה ידפיס הקוד הבא?",
    code=c('''
s = "Banana Split"
count = 0
for ch in s:
    if ch in "aeiou":
        count += 1
print(count)
'''),
    wrong=["3", "5", "12"],
    explain="`ch in \"aeiou\"` בודק אם התו מופיע במחרוזת התנועות. `Banana` תורמת שלוש פעמים `a`, ו-`Split` תורמת `i` אחת: "
            "סך הכול 4. הרווח והאותיות הגדולות `B`, `S` אינם תנועות. 12 הוא אורך המחרוזת כולה.")
st.findbug("עבור `\"Apple\"` הפונקציה הבאה מחזירה 1 במקום 2. באיזו שורה הבאג?",
    lines=["def count_vowels(s):", "    count = 0", "    for ch in s:", "        if ch in \"aeiou\":",
           "            count += 1", "    return count"],
    bug_index=3, fix="        if ch.lower() in \"aeiou\":",
    tests=VOW_TESTS,
    explain="`\"A\" in \"aeiou\"` שקר, כי ההשוואה רגישה לגודל האות. צריך להמיר כל תו לאות קטנה לפני הבדיקה: "
            "`ch.lower() in \"aeiou\"` (או להשתמש ב-`s.lower()` לפני הלולאה).")
st.numeric("כמה פעמים יתבצע `count += 1` בקריאה `count_vowels(\"EDUCATION\")` בפתרון הנכון?",
    code='s = "EDUCATION"\ncount = 0\nfor ch in s:\n    if ch.lower() in "aeiou":\n        count += 1\nprint(count)',
    explain="התנועות הן `E`, `U`, `A`, `I`, `O`: חמש.")
ex.open(T, "code",
    question="כתבו פונקציה `count_vowels(s)` שמחזירה כמה תנועות באנגלית (`a`, `e`, `i`, `o`, `u`) יש במחרוזת `s`, "
             "בלי הבחנה בין אותיות גדולות לקטנות. למשל `count_vowels(\"Apple\")` מחזירה `2`.",
    solution="```python\ndef count_vowels(s):\n    count = 0\n    for ch in s:\n        if ch.lower() in \"aeiou\":\n"
             "            count += 1\n    return count\n```\n"
             "עוברים על התווים אחד אחד. `ch.lower()` מחזיר את התו כאות קטנה (בלי לשנות את `s`), ו-`in` בודק אם הוא אחת "
             "התנועות. במחרוזת ריקה הלולאה לא רצה ומוחזר 0.",
    rubric=[("לולאת `for` על תווי המחרוזת", 3), ("בדיקת שייכות עם `in` למחרוזת התנועות", 3),
            ("טיפול באותיות גדולות (`lower`)", 2), ("מונה והחזרה", 2)],
    pitfalls=["שכחת האותיות הגדולות: `\"A\"` לא נספר.",
              "`s.lower()` בלי השמה לא משנה את `s`.",
              "`ch == \"aeiou\"` משווה תו אחד למחרוזת שלמה ותמיד שקר."],
    steps=st,
    tests=VOW_TESTS,
    points=10)

# ================================================================ open 3: longest run
RUN = c('''
def longest_run(s):
    if s == "":
        return 0
    best = 1
    cur = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            cur += 1
        else:
            cur = 1
        if cur > best:
            best = cur
    return best
''')
RUN_TESTS = ('assert longest_run("") == 0\nassert longest_run("a") == 1\nassert longest_run("aabbb") == 3\n'
             'assert longest_run("abb") == 2\nassert longest_run("abab") == 1\nassert longest_run("aaab") == 3')
RL = RUN.split("\n")
st = ex.steps()
st.predict("מה ידפיס הקוד הבא?", code=RUN + '\n\nprint(longest_run("xxyyyyxx"), longest_run("abcd"))',
    wrong=["8 0", "4 4", "3 1"],
    explain="ב-`xxyyyyxx` הרצף הארוך ביותר הוא `yyyy`, באורך 4. ב-`abcd` כל תו שונה מקודמו, `cur` מתאפס כל פעם ל-1, "
            "והתשובה 1.")
st.fillblank("השלימו את השורה בענף ה-`else`.",
    lines=RL[:9] + ["___"] + RL[10:],
    right="            cur = 1",
    wrong=["            cur = 0", "            best = 1", "            cur += 1"],
    tests=RUN_TESTS,
    explain="תו שונה מקודמו פותח רצף חדש, והרצף הזה כבר מכיל תו אחד, לכן `cur = 1`. עם `cur = 0` כל רצף נספר קצר "
            "באחד; `best = 1` מוחק את המקסימום ולא מאפס את הרצף; ו-`cur += 1` סופר את כל המחרוזת.")
st.choice("מה נכון בתחילת כל סיבוב של הלולאה (לפני הבדיקה של `s[i]`)?",
    right="`cur` הוא אורך הרצף שמסתיים ב-`s[i - 1]`, ו-`best` הוא הרצף הארוך ביותר ב-`s[:i]`",
    wrong=["`cur` הוא אורך הרצף שמסתיים ב-`s[i]`, ו-`best` הוא הרצף הארוך ביותר ב-`s[:i + 1]`",
           "`cur` ו-`best` תמיד שווים",
           "`best` הוא הרצף הארוך ביותר בכל המחרוזת `s`"],
    explain="בתחילת הסיבוב התו `s[i]` עוד לא נבדק, ולכן כל מה שידוע מתייחס ל-`s[:i]`. השמורה נכונה גם בהתחלה "
            "(`i = 1`: רצף באורך 1 של התו הראשון) ונשמרת בכל סיבוב, ולכן בסוף הלולאה `best` הוא התשובה. "
            "`cur` ו-`best` אינם תמיד שווים: ב-`aaab`, אחרי ה-`b`, הרצף הנוכחי באורך 1 והמקסימום 3.",
    claim={"type": "stdout", "fmt": "raw", "code": c('''
def longest(t):
    m = 0
    for a in range(len(t)):
        for b in range(a, len(t)):
            if t[a:b + 1] == t[a] * (b - a + 1) and b - a + 1 > m:
                m = b - a + 1
    return m
CANDS = [
    ("`cur` הוא אורך הרצף שמסתיים ב-`s[i - 1]`, ו-`best` הוא הרצף הארוך ביותר ב-`s[:i]`",
     "cur == run_end(s, i - 1) and best == longest(s[:i])"),
    ("`cur` הוא אורך הרצף שמסתיים ב-`s[i]`, ו-`best` הוא הרצף הארוך ביותר ב-`s[:i + 1]`",
     "cur == run_end(s, i) and best == longest(s[:i + 1])"),
    ("`cur` ו-`best` תמיד שווים", "cur == best"),
    ("`best` הוא הרצף הארוך ביותר בכל המחרוזת `s`", "best == longest(s)"),
]
def run_end(t, j):
    n = 1
    while j - n >= 0 and t[j - n] == t[j]:
        n += 1
    return n
for text, e in CANDS:
    ok = True
    for s in ["aabbb", "abab", "aaab", "xxyyyyxx", "baa"]:
        best = 1
        cur = 1
        for i in range(1, len(s)):
            if not eval(e):
                ok = False
            if s[i] == s[i - 1]:
                cur += 1
            else:
                cur = 1
            if cur > best:
                best = cur
    if ok:
        print(text)
''')})
ex.open(T, "code",
    question="כתבו פונקציה `longest_run(s)` שמחזירה את אורך הרצף הארוך ביותר של תווים **זהים וסמוכים** במחרוזת `s`. "
             "למשל `longest_run(\"aabbb\")` מחזירה `3`, `longest_run(\"abab\")` מחזירה `1` ו-`longest_run(\"\")` מחזירה `0`.",
    solution="```python\n" + RUN + "\n```\n"
             "`cur` סופר את אורך הרצף הנוכחי ו-`best` את הארוך ביותר עד כה. כל תו משווים לקודמו: אם הוא זהה הרצף מתארך, "
             "ואחרת מתחיל רצף חדש באורך 1. את `best` מעדכנים בכל סיבוב, כך שגם רצף שמסתיים בסוף המחרוזת נספר. "
             "המחרוזת הריקה מטופלת לפני הלולאה.",
    rubric=[("מעבר על התווים מאינדקס 1 והשוואה ל-`s[i - 1]`", 3), ("עדכון `cur`: הגדלה או איפוס ל-1", 3),
            ("עדכון `best` כך שגם הרצף האחרון נספר", 2), ("מקרי קצה: מחרוזת ריקה ותו אחד", 2)],
    pitfalls=["עדכון `best` רק בענף ה-`else` מפספס רצף שמסתיים בסוף המחרוזת (`\"abbb\"`).",
              "איפוס `cur` ל-0 במקום 1.",
              "לולאה מאינדקס 0 עם `s[i - 1]`: עבור `i = 0` זה התו האחרון (`s[-1]`), לא שגיאה אלא באג שקט."],
    steps=st,
    tests=RUN_TESTS + '\nassert longest_run("abbb") == 3',
    points=10)

# ================================================================ open 4: sliding window max sum
WIN = c('''
def max_window_sum(digits, k):
    total = 0
    for i in range(k):
        total += int(digits[i])
    best = total
    for i in range(k, len(digits)):
        total = total + int(digits[i]) - int(digits[i - k])
        if total > best:
            best = total
    return best
''')
WIN_TESTS = ('assert max_window_sum("3172946", 3) == 19\nassert max_window_sum("90001", 2) == 9\n'
             'assert max_window_sum("5", 1) == 5\nassert max_window_sum("12345", 5) == 15\n'
             'assert max_window_sum("1119", 2) == 10')
WL = WIN.split("\n")
st = ex.steps()
st.numeric("מה תחזיר `max_window_sum(\"40817263\", 3)`?",
    code=WIN + '\n\nprint(max_window_sum("40817263", 3))',
    explain="החלונות: `408`=12, `081`=9, `817`=16, `172`=10, `726`=15, `263`=11. המקסימום 16.")
st.choice("בקריאה `max_window_sum(\"40817263\", 3)`, מה ערכו של `total` אחרי הסיבוב הראשון של הלולאה **השנייה** (`i = 3`)?",
    right="`9`", wrong=["`12`", "`13`", "`16`"],
    explain="לפני הלולאה השנייה `total` הוא סכום החלון הראשון `408`, כלומר 12. ב-`i = 3` מוסיפים את `digits[3]` (1) "
            "ומחסירים את `digits[0]` (4): $12+1-4=9$, סכום החלון `081`. מי שבחר 13 הוסיף בלי להחסיר.",
    claim={"type": "stdout", "fmt": "raw", "code":
           'digits, k = "40817263", 3\ntotal = 0\nfor i in range(k):\n    total += int(digits[i])\n'
           'i = k\ntotal = total + int(digits[i]) - int(digits[i - k])\nprint("`" + str(total) + "`")'})
st.fillblank("השלימו את עדכון החלון.",
    lines=WL[:6] + ["___"] + WL[7:],
    right="        total = total + int(digits[i]) - int(digits[i - k])",
    wrong=["        total = total + int(digits[i]) - int(digits[i - k + 1])",
           "        total = total + int(digits[i]) - int(digits[i - 1])",
           "        total = total + int(digits[i])"],
    tests=WIN_TESTS,
    explain="החלון החדש מסתיים ב-`i` ומתחיל ב-`i - k + 1`, ולכן התו שיוצא ממנו הוא `digits[i - k]`. "
            "`i - k + 1` מוציא תו שעדיין בתוך החלון, `i - 1` מוציא את השכן, ובלי חיסור `total` הוא סכום כל הקידומת.")
st.numeric("לכמה תווים ניגשת הפונקציה (כמה פעמים מתבצע `int(...)`) בקריאה על מחרוזת באורך 1000 עם `k = 50`? "
           "(לשם השוואה: חישוב כל חלון מחדש היה עולה $951\\cdot 50=47550$.)",
    code="n, k = 1000, 50\nprint(k + 2 * (n - k))",
    explain="בלולאה הראשונה `k = 50` קריאות, ובכל אחד מ-`n - k = 950` הסיבובים של השנייה שתי קריאות: $50+1900=1950$. "
            "זה היתרון של חלון מחליק: עדכון בעלות קבועה במקום לחשב כל חלון מחדש.")
ex.open(T, "code",
    question="כתבו פונקציה `max_window_sum(digits, k)` שמקבלת מחרוזת של ספרות ומספר $1\\le k\\le$ `len(digits)`, "
             "ומחזירה את הסכום הגדול ביותר של $k$ ספרות **סמוכות**. השתמשו בחלון מחליק: אל תחשבו כל חלון מחדש, אלא "
             "עדכנו את הסכום כשהחלון זז. למשל `max_window_sum(\"3172946\", 3)` מחזירה `19`.",
    solution="```python\n" + WIN + "\n```\n"
             "קודם מחשבים את סכום החלון הראשון (`k` הספרות הראשונות). כל הזזה של החלון ימינה מכניסה את `digits[i]` "
             "ומוציאה את `digits[i - k]`, ולכן העדכון עולה שתי פעולות בלבד. אחרי כל עדכון משווים למקסימום. "
             "סך הכול עוברים על המחרוזת פעם אחת.",
    rubric=[("סכום החלון הראשון", 3), ("עדכון `+ digits[i] - digits[i - k]` עם אינדקסים נכונים", 4),
            ("עדכון מקסימום, כולל החלון הראשון", 2), ("המרה `int(...)` של כל ספרה", 1)],
    pitfalls=["אתחול `best = 0` ולא לסכום החלון הראשון עובד כאן (ספרות אינן שליליות), אבל לא היה עובד למספרים שליליים.",
              "off-by-one באינדקס התו שיוצא (`i - k + 1` במקום `i - k`).",
              "חיבור תווים בלי `int`: `\"3\" + \"1\"` הוא `\"31\"`."],
    steps=st,
    tests=WIN_TESTS,
    points=10)

# ================================================================ open 5: overlapping occurrences
OV = c('''
def count_overlapping(s, sub):
    count = 0
    for i in range(len(s) - len(sub) + 1):
        if s[i:i + len(sub)] == sub:
            count += 1
    return count
''')
OV_TESTS = ('assert count_overlapping("aaaa", "aa") == 3\nassert count_overlapping("banana", "ana") == 2\n'
            'assert count_overlapping("abc", "abcd") == 0\nassert count_overlapping("abab", "ab") == 2\n'
            'assert count_overlapping("xyz", "z") == 1')
OL = OV.split("\n")
st = ex.steps()
st.predict("מה ידפיס הקוד הבא?", code=OV + '\n\nprint("aaaa".count("aa"), count_overlapping("aaaa", "aa"))',
    wrong=["3 3", "2 2", "4 3"],
    explain="`str.count` סופרת מופעים **שאינם חופפים**: אחרי `aa` במקומות 0 עד 1 היא ממשיכה ממקום 2, ולכן 2. "
            "הפונקציה בודקת כל נקודת התחלה 0, 1, 2, ומוצאת 3 מופעים.")
st.numeric("כמה פעמים מתבצעת ההשוואה `s[i:i + len(sub)] == sub` בקריאה `count_overlapping(\"mississippi\", \"issi\")`?",
    code='s, sub = "mississippi", "issi"\nprint(len(range(len(s) - len(sub) + 1)))',
    explain="נקודות ההתחלה האפשריות הן `0` עד `len(s) - len(sub)`, כלומר $11-4+1=8$ השוואות.")
st.fillblank("השלימו את שורת הלולאה.",
    lines=OL[:2] + ["___"] + OL[3:],
    right="    for i in range(len(s) - len(sub) + 1):",
    wrong=["    for i in range(len(s) - len(sub)):", "    for i in range(len(sub)):",
           "    for i in range(1, len(s) - len(sub) + 1):"],
    tests=OV_TESTS,
    explain="נקודת ההתחלה האחרונה שבה `sub` עוד נכנסת היא `len(s) - len(sub)`, ו-`range` לא כולל את הגבול, לכן `+ 1`. "
            "בלי `+ 1` מפספסים מופע בסוף (`\"xyz\"`, `\"z\"`), `range(len(sub))` בודק רק את ההתחלה, ו-`range(1, ...)` "
            "מפספס מופע בתחילת המחרוזת.")
st.findbug("כלי AI הציע את הגרסה הבאה. באיזו שורה הבאג?",
    lines=["def count_overlapping(s, sub):", "    count = 0", "    for i in range(len(s) - len(sub) + 1):",
           "        if s[i:i + len(sub) - 1] == sub:", "            count += 1", "    return count"],
    bug_index=3, fix="        if s[i:i + len(sub)] == sub:",
    tests=OV_TESTS,
    explain="החיתוך `s[i:i + len(sub) - 1]` קצר בתו אחד מ-`sub` (הגבול העליון של slice לא נכלל), ולכן הוא לעולם לא שווה "
            "ל-`sub` והפונקציה מחזירה 0. החיתוך הנכון באורך `len(sub)` הוא `s[i:i + len(sub)]`.")
ex.open(T, "code",
    question="המתודה `s.count(sub)` לא סופרת מופעים חופפים: `\"aaaa\".count(\"aa\")` היא 2. כתבו פונקציה "
             "`count_overlapping(s, sub)` שסופרת **גם** מופעים חופפים, בעזרת לולאת `for` וחיתוך. למשל "
             "`count_overlapping(\"aaaa\", \"aa\")` מחזירה `3`. אם `sub` ארוכה מ-`s` התשובה 0.",
    solution="```python\n" + OV + "\n```\n"
             "בודקים כל נקודת התחלה `i` שבה `sub` עוד נכנסת בתוך `s`, וחותכים חלון באורך `len(sub)`. מכיוון שמתקדמים "
             "בצעד 1 ולא קופצים אחרי מופע שנמצא, גם מופעים חופפים נספרים. אם `sub` ארוכה מ-`s`, הטווח ריק ומוחזר 0.",
    rubric=[("טווח נקודות ההתחלה `range(len(s) - len(sub) + 1)`", 4), ("חיתוך באורך `len(sub)` והשוואה", 4),
            ("מונה והחזרה", 2)],
    pitfalls=["שימוש ב-`s.count(sub)`: לא סופר חפיפות.",
              "off-by-one בגבול הלולאה מפספס מופע בסוף המחרוזת.",
              "חיתוך באורך שגוי (`- 1`): אף השוואה לא מצליחה."],
    steps=st,
    tests=OV_TESTS,
    points=10)

ex.save()
