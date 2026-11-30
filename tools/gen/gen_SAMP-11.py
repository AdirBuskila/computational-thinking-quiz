"""SAMP-11: original exam-style set, week 11 (recursion + AI as a code assistant).
Run:  PYTHONUTF8=1 py tools/gen/gen_SAMP-11.py   (from the app root)"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pyq import Exam

T = "recursion"
ex = Exam("SAMP-11", "סט מקורי בסגנון מבחן · שבוע 11: רקורסיה")

# ---------------------------------------------------------------- tracing: order of prints
ex.predict(T,
    code='''def f(n):
    if n == 0:
        return
    print(n)
    f(n - 1)

f(3)''',
    wrong=["1\n2\n3", "3\n2\n1\n0", "3"],
    explanation="ההדפסה קורית **לפני** הקריאה הרקורסיבית, ולכן כל קריאה מדפיסה את `n` שלה ורק אז יורדת: `3`, `2`, `1`. בקריאה `f(0)` מתקיים מקרה הבסיס, והיא חוזרת בלי להדפיס, ולכן `0` לא מודפס. `1 2 3` הוא הסדר שהיה מתקבל אילו ההדפסה הייתה **אחרי** הקריאה.")

ex.predict(T,
    code='''def g(n):
    if n == 0:
        return
    g(n - 1)
    print(n)

g(3)''',
    wrong=["3\n2\n1", "0\n1\n2\n3", "NONE"],
    explanation="כאן ההדפסה **אחרי** הקריאה. `g(3)` קוראת ל-`g(2)` לפני שהיא מדפיסה, `g(2)` קוראת ל-`g(1)`, ו-`g(1)` קוראת ל-`g(0)`, שחוזרת מיד. רק בדרך חזרה כל קריאה ממשיכה מהשורה שאחרי הקריאה ומדפיסה: קודם `1`, אחר כך `2`, ולבסוף `3`. מי שעונה `3 2 1` קורא את הקוד מלמעלה למטה ושוכח שכל קריאה \"מחכה\" עד שהקריאה הפנימית מסתיימת.")

ex.predict(T,
    code='''def h(n):
    if n == 0:
        print("*")
        return
    print(n)
    h(n - 1)
    print(n)

h(2)''',
    wrong=["2\n1\n*\n2\n1", "2\n1\n*", "2\n2\n1\n1\n*"],
    explanation="כל קריאה מדפיסה את `n` לפני הירידה ושוב אחרי החזרה. בירידה: `2`, `1`, ואז `h(0)` מדפיסה `*`. בעלייה הקריאות חוזרות בסדר **הפוך**: קודם `h(1)` מסיימת ומדפיסה `1`, ורק אחריה `h(2)` מדפיסה `2`. לכן הפלט סימטרי: `2 1 * 1 2`. `2 1 * 2 1` מניח שהחזרה היא באותו סדר כמו הירידה, וזו בדיוק הטעות.")

# ---------------------------------------------------------------- return values
ex.predict(T,
    code='''def ds(n):
    if n < 10:
        return n
    return n % 10 + ds(n // 10)

print(ds(4072))''',
    wrong=["2", "4", "4072"],
    explanation="`ds` מחברת את ספרת האחדות לסכום הספרות של שאר המספר: `2 + ds(407)` = `2 + 7 + ds(40)` = `2 + 7 + 0 + ds(4)` = `2 + 7 + 0 + 4` = `13`. `4` הוא רק הערך שמקרה הבסיס מחזיר, ו-`2` היא רק הספרה הראשונה שנחתכה: שתי התשובות שוכחות שהערכים **מתחברים** בדרך חזרה.")

ex.predict(T,
    code='''def power(b, e):
    if e == 0:
        return 1
    return b * power(b, e - 1)

print(power(3, 4), power(5, 0))''',
    wrong=["81 0", "27 1", "12 1"],
    explanation="`power(3, 4)` = `3 * 3 * 3 * 3 * power(3, 0)` = `81 * 1` = `81`. `power(5, 0)` מגיעה מיד למקרה הבסיס ומחזירה `1` (כל מספר בחזקת 0 הוא 1). `81 0` מתקבל אם חושבים שמקרה הבסיס מחזיר 0, אבל אז כל המכפלה הייתה 0. `27` הוא טעות של כפל אחד חסר, ו-`12` הוא `3 * 4` במקום חזקה.")

ex.predict(T,
    code='''def m(n):
    if n <= 1:
        return n
    return m(n - 1) + m(n - 2)

print(m(7))''',
    wrong=["8", "21", "7"],
    explanation="זו סדרת פיבונאצ'י: `m(0) = 0`, `m(1) = 1`, וכל איבר הוא סכום שני הקודמים: `0, 1, 1, 2, 3, 5, 8, 13`. האיבר באינדקס 7 הוא `13`. `8` ו-`21` הם השכנים שלו בסדרה, ומתקבלים מטעות של אחד באינדקס (למשל ספירה שמתחילה מ-1).")

ex.mcq(T,
    "כמה פעמים **בסך הכול** נקראת הפונקציה `fib` (כולל הקריאה הראשונה) בחישוב `fib(5)`?\n```python\ndef fib(n):\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nprint(fib(5))\n```",
    right="`15`", wrong=["`5`", "`6`", "`9`"],
    explanation="כל קריאה עם `n >= 2` מולידה שתי קריאות, ולכן עץ הקריאות מסתעף. נסמן ב-$C(n)$ את מספר הקריאות: $C(0)=C(1)=1$ ו-$C(n)=1+C(n-1)+C(n-2)$. מכאן $C(2)=3$, $C(3)=5$, $C(4)=9$, $C(5)=15$. `5` או `6` מניחים קריאה אחת לכל ערך של `n`, כמו בלולאה. `9` הוא $C(4)$. אותם ערכים מחושבים שוב ושוב (`fib(2)` נקראת 3 פעמים), ולכן מספר הקריאות גדל מעריכית.",
    claim={"type": "stdout", "fmt": "raw", "code": '''calls = [0]
def fib(n):
    calls[0] += 1
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
fib(5)
print(f"`{calls[0]}`")'''})

# ---------------------------------------------------------------- base case
ex.predict(T,
    code='''def total(n):
    return n + total(n - 1)

print(total(3))''',
    wrong=["6", "3", "0"],
    explanation="לפונקציה אין **מקרה בסיס**: `total(3)` קוראת ל-`total(2)`, ל-`total(1)`, ל-`total(0)`, ל-`total(-1)` וכן הלאה בלי סוף. כל קריאה תופסת מקום במחסנית הקריאות, ופייתון עוצרת אחרי כאלף קריאות עם `RecursionError`. מי שעונה `6` מניח שהרקורסיה \"יודעת\" לעצור ב-0, אבל רק תנאי מפורש עוצר אותה.")

ex.mcq(T,
    "הפונקציה הבאה אמורה להחזיר $n+(n-2)+(n-4)+\\dots$ עבור כל $n\\ge 0$ שלם. היא עובדת עבור `half_sum(6)`, אבל `half_sum(5)` זורקת `RecursionError`.\n```python\ndef half_sum(n):\n    if n == 0:\n        return 0\n    return n + half_sum(n - 2)\n```\nבאיזה תנאי צריך להחליף את `if n == 0:` כדי שהפונקציה תעבוד עבור כל $n\\ge 0$?",
    right="`if n <= 0:`", wrong=["`if n == 1:`", "`if n == 0 or n == 2:`", "`if n == -1:`"],
    explanation="ממספר אי-זוגי יורדים ב-2 ועוברים מ-1 ישר ל-`-1`, בלי לפגוש את 0, ולכן `n == 0` לא מתקיים לעולם. `n <= 0` תופס גם את 0 וגם את המספרים השליליים, ו-`half_sum(5)` מחזירה `5 + 3 + 1 + 0 = 9`. `n == 1` מתקן את האי-זוגיים אבל שובר את הזוגיים (שעוברים מ-0 ל-`-2`). `n == 0 or n == 2` לא עוזר לאי-זוגיים. `n == -1` מתקן את האי-זוגיים, אבל מספר זוגי עובר מ-0 ל-`-2` ומדלג עליו. מקרה בסיס צריך לכסות **כל** מסלול אפשרי של הקריאות.",
    claim={"type": "tests", "code": '''def half_sum(n):
    if n <= 0:
        return 0
    return n + half_sum(n - 2)
def bad(cond):
    def hs(n):
        if cond(n):
            return 0
        return n + hs(n - 2)
    def works():
        try:
            return all(hs(n) == sum(range(n, 0, -2)) for n in range(12))
        except RecursionError:
            return False
    return works()''', "tests": '''for n in range(20):
    assert half_sum(n) == sum(range(n, 0, -2))
assert not bad(lambda n: n == 1)
assert not bad(lambda n: n == 0 or n == 2)
assert not bad(lambda n: n == -1)'''})

# ---------------------------------------------------------------- strings and lists
ex.predict(T,
    code='''def rev(s):
    if s == "":
        return ""
    return rev(s[1:]) + s[0]

print(rev("abcd"))''',
    wrong=["abcd", "bcda", "ERROR:IndexError"],
    explanation="`rev(\"abcd\")` = `rev(\"bcd\") + \"a\"` = `rev(\"cd\") + \"b\" + \"a\"` = ... = `\"\" + \"d\" + \"c\" + \"b\" + \"a\"`. התו הראשון מוצמד **בסוף**, ולכן המחרוזת מתהפכת: `dcba`. `bcda` הוא מה שקורה אחרי צעד אחד בלבד. `IndexError` לא קורה כי מקרה הבסיס (`s == \"\"`) נבדק לפני הגישה ל-`s[0]`.")

ex.predict(T,
    code='''def count(lst, x):
    if len(lst) == 0:
        return 0
    if lst[0] == x:
        return 1 + count(lst[1:], x)
    return count(lst[1:], x)

print(count([3, 1, 3, 3, 2], 3), count([], 3))''',
    wrong=["1 0", "3 None", "ERROR:IndexError"],
    explanation="כל קריאה בודקת רק את האיבר הראשון ומעבירה את שאר הרשימה (`lst[1:]`) לקריאה הבאה. `3` מופיע שלוש פעמים, ולכן מתקבל `3`. רשימה ריקה מגיעה ישר למקרה הבסיס ומחזירה `0`. `None` היה מתקבל אילו מקרה הבסיס היה `return` בלי ערך. `1` מתקבל אם חושבים שהפונקציה עוצרת בהתאמה הראשונה.")

# ---------------------------------------------------------------- iterative vs recursive
ex.mcq(T,
    "נתונה הפונקציה הרקורסיבית:\n```python\ndef r(n):\n    if n == 0:\n        return 0\n    return 2 * n - 1 + r(n - 1)\n```\nרוצים לכתוב גרסה **איטרטיבית** שמחזירה את אותו ערך לכל $n\\ge 0$. אחרי `s = 0`, איזו לולאה צריכה לבוא (ואחריה `return s`)?",
    right="`for i in range(1, n + 1): s += 2 * i - 1`",
    wrong=["`for i in range(n): s += 2 * i - 1`",
           "`for i in range(1, n): s += 2 * i - 1`",
           "`for i in range(1, n + 1): s += 2 * i`"],
    explanation="הרקורסיה מחברת את $2n-1$, אחר כך את $2(n-1)-1$, וכן הלאה עד $2\\cdot 1-1$. מקרה הבסיס $n=0$ מוסיף 0. כלומר זה סכום של $2i-1$ עבור $i$ מ-1 עד $n$, שווה ל-$n^2$, ובלולאה זה `range(1, n + 1)`. `range(n)` מתחיל מ-0 ומוסיף $-1$ במקום $2n-1$, ו-`range(1, n)` מפספס את האיבר האחרון (טעות off-by-one). `s += 2 * i` מחשב סכום אחר לגמרי. העיקרון: הצעד הרקורסיבי הוא גוף הלולאה, ומקרה הבסיס הוא הערך ההתחלתי.",
    claim={"type": "tests", "code": '''def r(n):
    if n == 0:
        return 0
    return 2 * n - 1 + r(n - 1)
def it(n, start, stop_extra, mult, sub):
    s = 0
    for i in range(start, n + stop_extra):
        s += mult * i - sub
    return s''', "tests": '''for n in range(30):
    assert it(n, 1, 1, 2, 1) == r(n)
assert any(it(n, 0, 0, 2, 1) != r(n) for n in range(5))
assert any(it(n, 1, 0, 2, 1) != r(n) for n in range(5))
assert any(it(n, 1, 1, 2, 0) != r(n) for n in range(5))'''})

# ---------------------------------------------------------------- recursive binary search
ex.predict(T,
    code='''def bs(lst, t, lo, hi):
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    print(mid)
    if lst[mid] == t:
        return mid
    if lst[mid] < t:
        return bs(lst, t, mid + 1, hi)
    return bs(lst, t, lo, mid - 1)

lst = [1, 4, 6, 9, 13, 20, 25]
print(bs(lst, 20, 0, len(lst) - 1))''',
    wrong=["3\n5", "5", "3\n4\n5\n5"],
    question="חיפוש בינארי רקורסיבי שמדפיס את `mid` בכל קריאה. מה ידפיס הקוד?",
    explanation="קריאה ראשונה: `lo = 0`, `hi = 6`, `mid = 3`, מודפס `3`. `lst[3] = 9 < 20`, ולכן קוראים עם `lo = 4`. קריאה שנייה: `mid = 5`, מודפס `5`, ו-`lst[5] = 20`, נמצא. הערך `5` חוזר דרך ה-`return` לקריאה הראשונה, ומשם ל-`print` שבחוץ: `5` מודפס שוב. `3 5` שוכח את ההדפסה של הערך המוחזר. `3 4 5 5` מתאר חיפוש שמתקדם צעד אחד בכל פעם, כמו חיפוש לינארי.")

# ---------------------------------------------------------------- AI as a code assistant
ex.findbug_mcq(T,
    code='''def factorial(n):
    if n == 0:
        return 0
    return n * factorial(n - 1)''',
    bug_line=3, fix='        return 1',
    tests='assert factorial(0) == 1\nassert factorial(1) == 1\nassert factorial(5) == 120',
    wrong_lines=[2, 4, 1],
    question="כלי AI כתב את הפונקציה הבאה לחישוב עצרת ($n!$). היא מחזירה `0` לכל קלט. באיזו שורה הבאג?",
    explanation="מקרה הבסיס מחזיר `0`, וכל שאר הקריאות **כופלות** בו, ולכן התוצאה תמיד `0`. לפי ההגדרה $0!=1$, והתיקון הוא `return 1`. התנאי `n == 0` עצמו בסדר: הוא עוצר ב-0. גם הצעד הרקורסיבי `n * factorial(n - 1)` נכון. כשתוצאה של רקורסיה שגויה **בכל** הקלטים, מתחילים לבדוק ממקרה הבסיס, כי כל הערכים נבנים ממנו.")

ex.mcq(T,
    "כלי AI כתב פונקציה רקורסיבית לסכום של רשימה:\n```python\ndef list_sum(lst):\n    if len(lst) == 1:\n        return lst[0]\n    return lst[0] + list_sum(lst[1:])\n```\nלפני שמשתמשים בה כותבים כמה בדיקות. איזו מהקריאות הבאות **תיכשל** (תזרוק שגיאה)?",
    right="`list_sum([])`",
    wrong=["`list_sum([7])`", "`list_sum([-3, -8, -1])`", "`list_sum([0, 0, 0])`"],
    explanation="עבור רשימה ריקה `len(lst) == 1` לא מתקיים, ולכן הפונקציה ניגשת ל-`lst[0]`, ונזרקת `IndexError`. ברשימה עם איבר אחד מקרה הבסיס עובד, ומספרים שליליים או אפסים לא מפריעים לחיבור. זו הסיבה שבודקים קוד של AI קודם כול על **מקרי קצה**: קלט ריק, איבר אחד, ערכים שליליים, ערכים חוזרים. התיקון: מקרה בסיס `if len(lst) == 0: return 0`, שמכסה גם את הרשימה הריקה.",
    claim={"type": "stdout", "fmt": "raw", "code": '''def list_sum(lst):
    if len(lst) == 1:
        return lst[0]
    return lst[0] + list_sum(lst[1:])
for arg in ([], [7], [-3, -8, -1], [0, 0, 0]):
    try:
        list_sum(arg)
    except Exception:
        print(f"`list_sum({arg})`")'''})

# ================================================================ open questions
# ---- O1: count_char
CC = ['def count_char(s, c):',
      '    if s == "":',
      '        return 0',
      '    if s[0] == c:',
      '        return 1 + count_char(s[1:], c)',
      '    return count_char(s[1:], c)']
CC_TESTS = '''assert count_char("banana", "a") == 3
assert count_char("banana", "n") == 2
assert count_char("", "a") == 0
assert count_char("a", "a") == 1
assert count_char("xyz", "a") == 0
assert count_char("aaaa", "a") == 4'''
st = ex.steps()
st.numeric("כמה פעמים **בסך הכול** נקראת `count_char` (כולל הקריאה הראשונה) בחישוב `count_char(\"banana\", \"a\")`?",
    code='''calls = [0]
def count_char(s, c):
    calls[0] += 1
    if s == "":
        return 0
    if s[0] == c:
        return 1 + count_char(s[1:], c)
    return count_char(s[1:], c)
count_char("banana", "a")
print(calls[0])''',
    explain="קריאה אחת לכל סיפא של המחרוזת: `banana`, `anana`, `nana`, `ana`, `na`, `a`, ועוד קריאה עם המחרוזת הריקה. 6 תווים ועוד מקרה הבסיס: 7 קריאות.")
st.fillblank("השלימו את מקרה הבסיס.",
    lines=CC[:2] + ['___'] + CC[3:],
    right='        return 0', wrong=['        return 1', '        return s', '        return None'],
    tests=CC_TESTS,
    explain="במחרוזת ריקה אין אף תו, ולכן המספר הוא 0. `return 1` מוסיף 1 לכל תוצאה. `return s` מחזיר `\"\"`, ו-`1 + \"\"` זורק `TypeError`. `return None` נכשל באותו אופן.")
st.findbug("כלי AI הציע את הגרסה הבאה, והיא זורקת `IndexError`. איזו שורה שגויה?",
    lines=CC[:3] + ['    if s[1] == c:'] + CC[4:],
    bug_index=3, fix='    if s[0] == c:', tests=CC_TESTS,
    explain="כל קריאה בודקת את התו **הראשון** (`s[0]`) ומעבירה את השאר (`s[1:]`). `s[1]` בודק את התו השני, מפספס את הראשון, ובמחרוזת של תו אחד זורק `IndexError`.")
st.order("סדרו את שורות הפתרון.",
    lines=CC, tests=CC_TESTS,
    explain="קודם מקרה הבסיס (אחרת `s[0]` על מחרוזת ריקה נכשל), אחר כך הבדיקה של התו הראשון, ולבסוף הקריאה על שאר המחרוזת.")
ex.open(T, "code",
    question="כתבו פונקציה **רקורסיבית** `count_char(s, c)` שמחזירה כמה פעמים התו `c` מופיע במחרוזת `s`. אין להשתמש בלולאות או ב-`s.count`. למשל `count_char(\"banana\", \"a\")` מחזירה `3`.",
    solution="```python\n" + "\n".join(CC) + "\n```\n**מקרה בסיס:** מחרוזת ריקה מכילה 0 מופעים. **צעד:** בודקים את התו הראשון, סופרים 1 אם הוא `c`, ומוסיפים את התשובה עבור שאר המחרוזת `s[1:]`, שקצרה בתו אחד, ולכן הרקורסיה מתקדמת אל מקרה הבסיס.",
    rubric=[("מקרה בסיס נכון למחרוזת ריקה", 3), ("בדיקת התו הראשון `s[0]`", 2),
            ("קריאה רקורסיבית על `s[1:]` והוספת 1 רק בהתאמה", 4), ("בלי לולאות ובלי `count`", 1)],
    pitfalls=["לבדוק את `s[0]` לפני מקרה הבסיס זורק `IndexError` על מחרוזת ריקה.",
              "לקרוא שוב עם `s` במקום `s[1:]` יוצר רקורסיה אינסופית (`RecursionError`).",
              "לשכוח את ה-`return` בשורת הקריאה הרקורסיבית מחזיר `None`."],
    steps=st, tests=CC_TESTS, points=10)

# ---- O2: is_palindrome
PL = ['def is_palindrome(s):',
      '    if len(s) <= 1:',
      '        return True',
      '    if s[0] != s[-1]:',
      '        return False',
      '    return is_palindrome(s[1:-1])']
PL_TESTS = '''assert is_palindrome("racecar") is True
assert is_palindrome("abba") is True
assert is_palindrome("aba") is True
assert is_palindrome("") is True
assert is_palindrome("x") is True
assert is_palindrome("ab") is False
assert is_palindrome("abca") is False
assert is_palindrome("abcda") is False'''
st = ex.steps()
st.predict("בגרסה הבאה הוסיפו הדפסה בתחילת כל קריאה. מה ידפיס הקוד?",
    code='''def is_palindrome(s):
    print(s)
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])

print(is_palindrome("abca"))''',
    wrong=["abca\nbc\nb\nFalse", "abca\nFalse", "abca\nbca\nca\nFalse"],
    explain="הקריאה הראשונה מדפיסה `abca`. הקצוות `a` ו-`a` שווים, ולכן קוראים עם `s[1:-1]`, שהוא `bc`. שם `b != c`, ומוחזר `False` בלי קריאה נוספת. `bca` ו-`ca` מתקבלים אם מקצצים רק מההתחלה (`s[1:]`).")
st.numeric("כמה קריאות בסך הכול מתבצעות בחישוב `is_palindrome(\"racecar\")`?",
    code="calls = [0]\n" + "\n".join(PL).replace('def is_palindrome(s):', 'def is_palindrome(s):\n    calls[0] += 1') + '\nis_palindrome("racecar")\nprint(calls[0])',
    explain="`racecar`, `aceca`, `cec`, `e`. בכל קריאה מקצצים שני תווים, ומחרוזת של תו אחד היא מקרה בסיס: 4 קריאות.")
st.fillblank("השלימו את תנאי מקרה הבסיס.",
    lines=PL[:1] + ['___'] + PL[2:],
    right='    if len(s) <= 1:', wrong=['    if len(s) == 1:', '    if len(s) <= 2:', '    if s[0] == s[-1]:'],
    tests=PL_TESTS,
    explain="מחרוזת ריקה או של תו אחד היא תמיד פלינדרום. אורך זוגי מגיע בסוף למחרוזת **ריקה** ואורך אי-זוגי לתו אחד, ולכן צריך לכסות את שניהם. `== 1` נכשל באורך זוגי (`s[0]` על מחרוזת ריקה), `<= 2` מחזיר `True` עבור `ab`, ו-`s[0] == s[-1]` מחליט לפי הקצוות בלבד.")
st.findbug("כלי AI כתב את הגרסה הבאה. איזו שורה שגויה?",
    lines=PL[:5] + ['    return is_palindrome(s[1:])'],
    bug_index=5, fix='    return is_palindrome(s[1:-1])', tests=PL_TESTS,
    explain="אחרי שבדקנו את שני הקצוות צריך להוריד **את שניהם**. `s[1:]` מוריד רק את הראשון, ואז הקריאה הבאה משווה את התו השני לתו האחרון. למשל `aba` הופך ל-`ba`, ומוחזר `False`.")
ex.open(T, "code",
    question="כתבו פונקציה **רקורסיבית** `is_palindrome(s)` שמחזירה `True` אם המחרוזת `s` נקראת אותו דבר משני הכיוונים, ו-`False` אחרת. אין להשתמש בלולאות או ב-`s[::-1]`. למשל `is_palindrome(\"racecar\")` מחזירה `True`, ו-`is_palindrome(\"abca\")` מחזירה `False`.",
    solution="```python\n" + "\n".join(PL) + "\n```\n**מקרה בסיס:** מחרוזת באורך 0 או 1 היא פלינדרום. **צעד:** אם התו הראשון שונה מהאחרון, זה לא פלינדרום. אחרת התשובה היא התשובה עבור האמצע `s[1:-1]`, שקצר בשני תווים, ולכן הרקורסיה מגיעה בסוף למקרה הבסיס.",
    rubric=[("מקרה בסיס שמכסה אורך 0 ואורך 1", 4), ("השוואת `s[0]` עם `s[-1]` והחזרת `False`", 3),
            ("קריאה רקורסיבית על `s[1:-1]` והחזרת התוצאה שלה", 3)],
    pitfalls=["מקרה בסיס `len(s) == 1` בלבד נכשל במחרוזות באורך זוגי.",
              "`s[1:]` במקום `s[1:-1]` מוריד רק צד אחד.",
              "לשכוח `return` לפני הקריאה הרקורסיבית מחזיר `None` במקום `True`."],
    steps=st, tests=PL_TESTS, points=10)

# ---- O3: rec_max
RM = ['def rec_max(lst):',
      '    if len(lst) == 1:',
      '        return lst[0]',
      '    m = rec_max(lst[1:])',
      '    if lst[0] > m:',
      '        return lst[0]',
      '    return m']
RM_TESTS = '''assert rec_max([3, 9, 2]) == 9
assert rec_max([7]) == 7
assert rec_max([-5, -2, -9]) == -2
assert rec_max([4, 4, 1]) == 4
assert rec_max([1, 2, 3, 10]) == 10
assert rec_max([10, 2, 3, 1]) == 10'''
st = ex.steps()
st.numeric("כמה קריאות בסך הכול מתבצעות בחישוב `rec_max([4, 8, 1, 6, 3, 5])`?",
    code="calls = [0]\n" + "\n".join(RM).replace('def rec_max(lst):', 'def rec_max(lst):\n    calls[0] += 1') + '\nrec_max([4, 8, 1, 6, 3, 5])\nprint(calls[0])',
    explain="כל קריאה מקצרת את הרשימה באיבר אחד, מ-6 איברים ועד איבר אחד: 6 קריאות.")
st.fillblank("השלימו את מקרה הבסיס.",
    lines=RM[:2] + ['___'] + RM[3:],
    right='        return lst[0]', wrong=['        return 0', '        return lst', '        return lst[1]'],
    tests=RM_TESTS,
    explain="ברשימה עם איבר אחד הוא עצמו המקסימום. `return 0` נראה סביר, אבל נכשל כשכל המספרים שליליים (`[-5, -2, -9]` היה מחזיר `0`). `lst[1]` לא קיים ברשימה של איבר אחד.")
st.findbug("כלי AI כתב את הגרסה הבאה. איזו שורה שגויה?",
    lines=RM[:4] + ['    if lst[0] < m:'] + RM[5:],
    bug_index=4, fix='    if lst[0] > m:', tests=RM_TESTS,
    explain="`m` הוא המקסימום של שאר הרשימה. מחזירים את `lst[0]` רק אם הוא **גדול** מ-`m`. עם `<` הפונקציה מחזירה ערך שגוי, למשל עבור `[3, 9, 2]` היא מחזירה `3`.")
st.choice("רוצים לבדוק את `rec_max` לפני שמשתמשים בה. איזו קבוצת בדיקות היא הטובה ביותר?",
    right="איבר אחד, מקסימום בהתחלה, מקסימום בסוף, כל המספרים שליליים, ערך מקסימלי שחוזר פעמיים",
    wrong=["שלוש רשימות אקראיות ארוכות של מספרים חיוביים",
           "רשימה אחת גדולה מאוד, כדי לבדוק מהירות",
           "אין צורך בבדיקות אם כלי ה-AI אמר שהקוד נכון"],
    explain="בדיקות טובות מכוונות ל**מקרי קצה**, שבהם קוד נשבר: מקרה הבסיס (איבר אחד), המקסימום בכל אחד מהקצוות, מספרים שליליים (שתופסים את הבאג `return 0`) וערכים חוזרים. רשימות אקראיות של חיוביים מפספסות בדיוק את הבאגים האלה. ההבטחה של כלי AI שהקוד נכון היא לא בדיקה.",
    claim={"type": "concept", "why": "week-11 syllabus: AI as a code assistant, write tests and review output; choosing edge-case tests is judgment, not executable"})
ex.open(T, "code",
    question="כתבו פונקציה **רקורסיבית** `rec_max(lst)` שמקבלת רשימה **לא ריקה** של מספרים ומחזירה את הגדול ביותר. אין להשתמש בלולאות או ב-`max`/`sorted`.",
    solution="```python\n" + "\n".join(RM) + "\n```\n**מקרה בסיס:** ברשימה של איבר אחד הוא המקסימום. **צעד:** מחשבים ברקורסיה את המקסימום `m` של שאר הרשימה ומחזירים את הגדול מבין `lst[0]` ו-`m`. הרשימה קצרה באיבר אחד בכל קריאה. מקרה הבסיס **לא** `return 0`, כי אז רשימה של מספרים שליליים תחזיר 0.",
    rubric=[("מקרה בסיס לרשימה של איבר אחד שמחזיר את האיבר", 3), ("קריאה רקורסיבית על `lst[1:]`", 3),
            ("השוואה נכונה בין `lst[0]` למקסימום של השאר", 3), ("בלי לולאות ובלי `max`", 1)],
    pitfalls=["מקרה בסיס שמחזיר `0` נכשל כשכל המספרים שליליים.",
              "לקרוא ל-`rec_max(lst[1:])` פעמיים (פעם בהשוואה ופעם ב-`return`) מכפיל את מספר הקריאות בכל רמה, והזמן הופך למעריכי."],
    steps=st, tests=RM_TESTS, points=10)

# ---- O4: fast power
FP = ['def power(b, e):',
      '    if e == 0:',
      '        return 1',
      '    half = power(b, e // 2)',
      '    if e % 2 == 0:',
      '        return half * half',
      '    return b * half * half']
FP_TESTS = '''assert power(3, 4) == 81
assert power(3, 5) == 243
assert power(2, 10) == 1024
assert power(7, 0) == 1
assert power(5, 1) == 5
assert power(3, 2) == 9
assert power(2, 13) == 8192'''
st = ex.steps()
st.numeric("כמה קריאות בסך הכול מתבצעות בחישוב `power(2, 13)` בפתרון היעיל?",
    code="calls = [0]\n" + "\n".join(FP).replace('def power(b, e):', 'def power(b, e):\n    calls[0] += 1') + '\npower(2, 13)\nprint(calls[0])',
    explain="המעריך בכל קריאה: `13`, `6`, `3`, `1`, `0`. חמש קריאות, כי המעריך קטן בחצי בכל פעם.")
st.numeric("ובגרסה הפשוטה `return b * power(b, e - 1)` (עם אותו מקרה בסיס), כמה קריאות יש בחישוב `power(2, 13)`?",
    code='''calls = [0]
def power(b, e):
    calls[0] += 1
    if e == 0:
        return 1
    return b * power(b, e - 1)
power(2, 13)
print(calls[0])''',
    explain="המעריך יורד ב-1: `13, 12, ..., 0`, כלומר 14 קריאות. ככל שהמעריך גדל, ההבדל בין $e+1$ לבין בערך $\\log_2 e$ קריאות הופך עצום.")
st.choice("מהי סיבוכיות זמן הריצה של הפתרון היעיל כפונקציה של המעריך $n$ (מספר הקריאות)?",
    right="$O(\\log n)$", wrong=["$O(n)$", "$O(1)$", "$O(n^2)$"],
    explain="המעריך קטן בחצי בכל קריאה, ולכן יש בערך $\\log_2 n+1$ קריאות, כמו בחיפוש בינארי. $O(n)$ היא הסיבוכיות של הגרסה הפשוטה.",
    claim={"type": "growth", "cls": "log n", "count": "calls = [0]\n" + "\n".join(FP).replace('def power(b, e):', 'def power(b, e):\n    calls[0] += 1') + '''
def steps(n):
    calls[0] = 0
    power(1, n)
    return calls[0]'''})
st.fillblank("השלימו את המקרה של מעריך זוגי.",
    lines=FP[:5] + ['___'] + FP[6:],
    right='        return half * half', wrong=['        return half * 2', '        return b * half', '        return half'],
    tests=FP_TESTS,
    explain="אם $e$ זוגי אז $b^e=b^{e/2}\\cdot b^{e/2}$, כלומר `half * half`. `half * 2` מכפיל ב-2 במקום להעלות בריבוע. `b * half` נכון רק במקרה עבור $e=2$, ונכשל למשל ב-`power(3, 4)`.")
st.findbug("כלי AI כתב את הגרסה הבאה, והיא זורקת `RecursionError`. איזו שורה שגויה?",
    lines=FP[:3] + ['    half = power(b, e / 2)'] + FP[4:],
    bug_index=3, fix='    half = power(b, e // 2)', tests=FP_TESTS,
    explain="`e / 2` מחזיר `float`: `13 / 2` הוא `6.5`, אחר כך `3.25` וכן הלאה. המעריך אף פעם לא יוצא בדיוק `0` אחרי מספר סביר של קריאות, ולכן מקרה הבסיס לא מתקיים ונזרקת `RecursionError`. צריך חילוק שלם `//`.")
ex.open(T, "code",
    question="כתבו פונקציה **רקורסיבית** `power(b, e)` שמחשבת $b^e$ עבור $e\\ge 0$ שלם, ומבצעת רק בערך $\\log_2 e$ קריאות רקורסיביות. רמז: $b^{e}=b^{e/2}\\cdot b^{e/2}$ כאשר $e$ זוגי. אין להשתמש ב-`**` או ב-`pow`.",
    solution="```python\n" + "\n".join(FP) + "\n```\n**מקרה בסיס:** $b^0=1$. **צעד:** מחשבים **פעם אחת** את `half = power(b, e // 2)`. אם $e$ זוגי התוצאה היא `half * half`. אם $e$ אי-זוגי, `e // 2` מעגל למטה, ולכן צריך עוד כפל אחד ב-`b`. המעריך קטן בחצי בכל קריאה, ולכן יש $O(\\log e)$ קריאות.",
    rubric=[("מקרה בסיס `e == 0` מחזיר 1", 3), ("קריאה רקורסיבית אחת בלבד עם `e // 2`", 5),
            ("טיפול נכון במעריך זוגי ובמעריך אי-זוגי", 5), ("בלי `**` ובלי `pow`", 1)],
    pitfalls=["לכתוב `power(b, e // 2) * power(b, e // 2)` מבצע שתי קריאות בכל רמה, ומספר הקריאות חוזר להיות $O(e)$.",
              "`e / 2` במקום `e // 2` מייצר `float` שלא מגיע ל-0.",
              "לשכוח את הכפל הנוסף ב-`b` במעריך אי-זוגי."],
    steps=st, tests=FP_TESTS, points=14)

ex.save()
