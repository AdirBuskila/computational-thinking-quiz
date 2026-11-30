"""SAMP-08: week 8, functions, modularity and debugging.
Run:  PYTHONUTF8=1 py tools/gen/gen_SAMP-08.py   (from the app root)"""
import pathlib
import sys
import textwrap

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pyq import Exam  # noqa: E402

T = "functions_debugging"


def C(s):
    return textwrap.dedent(s).strip("\n")


ex = Exam("SAMP-08", "סט מקורי בסגנון מבחן · שבוע 8: פונקציות וניפוי שגיאות")

# ---------------------------------------------------------------- MCQ
# Q1 print vs return
ex.predict(T, C('''
    def double(x):
        print(x * 2)

    y = double(4)
    print(y)
    '''),
    wrong=["8\n8", "8", "None"],
    explanation="הקריאה `double(4)` מדפיסה `8` בתוך הפונקציה, אבל הפונקציה לא מחזירה דבר (אין `return`), ולכן היא מחזירה `None` ו-`y` מקבל `None`. "
                "השורה השנייה מדפיסה `None`. מי שבחר `8` פעמיים בלבל בין הדפסה להחזרה: `print` מציג ערך על המסך, `return` מוסר אותו לקורא. "
                "מי שבחר רק `8` שכח שגם `print(y)` מדפיס משהו, והוא `None`.")

# Q2 local vs global
ex.predict(T, C('''
    count = 10

    def reset():
        count = 0
        return count

    print(reset())
    print(count)
    '''),
    wrong=["0\n0", "10\n10", "ERROR:UnboundLocalError"],
    explanation="ההשמה `count = 0` בתוך הפונקציה יוצרת משתנה **מקומי** חדש בשם `count`. הפונקציה מחזירה אותו (`0`), אבל ה-`count` הגלובלי לא השתנה ונשאר `10`. "
                "מי שבחר `0` פעמיים חשב שההשמה בפונקציה משנה את המשתנה הגלובלי. אין כאן `UnboundLocalError` כי בתוך הפונקציה קודם משימים ל-`count` ורק אחר כך קוראים אותו.")

# Q3 UnboundLocalError
ex.predict(T, C('''
    total = 5

    def add_one():
        total = total + 1
        return total

    print(add_one())
    '''),
    wrong=["6", "1", "5"],
    explanation="בגלל שיש השמה ל-`total` בתוך הפונקציה, פייתון מחליט שכל `total` בפונקציה הוא משתנה מקומי. "
                "בצד ימין של `total = total + 1` קוראים את המשתנה המקומי לפני שקיבל ערך, וזו שגיאת `UnboundLocalError`. "
                "מי שבחר `6` הניח שהפונקציה קוראת את הגלובלי ואז כותבת אותו. הדרך הנכונה: להעביר את הערך כפרמטר ולהחזיר את התוצאה, למשל `def add_one(t): return t + 1`.")

# Q4 default arguments
ex.predict(T, C('''
    def power(base, exp=2):
        return base ** exp

    print(power(3))
    print(power(2, 5))
    '''),
    wrong=["6\n10", "9\n25", "ERROR:TypeError"],
    explanation="ל-`exp` יש ערך ברירת מחדל `2`. בקריאה `power(3)` לא הועבר ארגומנט שני, ולכן `exp=2` והתוצאה $3^2=9$. "
                "בקריאה `power(2, 5)` הארגומנט השני מחליף את ברירת המחדל: $2^5=32$. "
                "מי שבחר `6` ו-`10` בלבל בין `**` (חזקה) לבין כפל. מי שבחר `25` החליף בין הבסיס למעריך. אין `TypeError`: מותר להשמיט פרמטר שיש לו ברירת מחדל.")

# Q5 functions calling functions
ex.predict(T, C('''
    def sq(x):
        return x * x

    def f(x):
        return sq(x) + sq(x + 1)

    def g(x):
        return f(x - 1) * 2

    print(g(3))
    '''),
    wrong=["50", "13", "20"],
    explanation="עוקבים מבחוץ פנימה: `g(3)` קוראת ל-`f(2)`. `f(2)` מחשבת `sq(2) + sq(3)`, כלומר $4+9=13$. "
                "`g` מכפילה ב-2 ומחזירה `26`. מי שבחר `50` חישב `f(3)` במקום `f(2)` (שכח את ה-`x - 1`). "
                "מי שבחר `13` עצר אחרי `f` ושכח את הכפל ב-2 שב-`g`.")

# Q6 parameters vs arguments (names do not matter, order does)
ex.predict(T, C('''
    def minus(a, b):
        return a - b

    a = 10
    b = 3
    print(minus(b, a))
    '''),
    wrong=["7", "13", "ERROR:NameError"],
    explanation="`a` ו-`b` בשורת ה-`def` הם **פרמטרים**: שמות מקומיים. מה שמועבר בקריאה הם **ארגומנטים**, והם מוצמדים לפרמטרים לפי **הסדר**, לא לפי השם. "
                "בקריאה `minus(b, a)` הפרמטר `a` מקבל `3` והפרמטר `b` מקבל `10`, ולכן התוצאה $3-10=-7$. "
                "מי שבחר `7` הניח שהשמות זהים ולכן הערכים מוצמדים לפי שם.")

# Q7 mystery function (reading someone else's code)
ex.predict(T, C('''
    def mystery(s):
        out = ""
        for ch in s:
            if ch not in out:
                out = out + ch
        return out

    print(mystery("banana"))
    '''),
    question="קיבלתם מחבר לצוות פונקציה בלי תיעוד. מה ידפיס הקוד הבא (ומה בעצם הפונקציה עושה)?",
    wrong=["bnn", "banana", "nab"],
    explanation="`out` מתחיל ריק, וכל תו נוסף אליו רק אם הוא **עוד לא** מופיע בו. עבור `banana`: `b` נוסף, `a` נוסף, `n` נוסף, ומכאן כל התווים כבר קיימים. "
                "התוצאה `ban`: הפונקציה מסירה תווים כפולים ושומרת את סדר ההופעה הראשונה. "
                "מי שבחר `banana` התעלם מהתנאי, ומי שבחר `nab` הניח שהסדר מתהפך. כשקוראים קוד של מישהו אחר כדאי להריץ אותו בראש על דוגמה קטנה ולתת לו שם שמתאר מה הוא עושה, למשל `unique_chars`.")

# Q8 debug print
ex.predict(T, C('''
    def total_price(prices):
        total = 0
        for p in prices:
            total = p
            print("debug:", p, total)
        return total

    print(total_price("534"))
    '''),
    question="מתכנת חשד שהפונקציה הבאה לא מסכמת נכון, והוסיף הדפסת דיבאג בתוך הלולאה. מה ידפיס הקוד?",
    wrong=["debug: 5 5\ndebug: 3 8\ndebug: 4 12\n12", "debug: 5 5\ndebug: 3 3\ndebug: 4 4\n12", "534"],
    explanation="המחרוזת `\"534\"` נסרקת תו אחר תו, וכל תו מודפס כמו שהוא. בכל סיבוב `total = p` **דורס** את הערך הקודם במקום לצבור, ולכן ההדפסה מראה ש-`total` תמיד שווה לתו הנוכחי, והערך המוחזר הוא התו האחרון `4`. "
                "זה בדיוק מה שהדפסת דיבאג אמורה לחשוף: הערך של `total` לא גדל. האפשרות עם `8` ו-`12` היא מה שהמתכנת **ציפה** לראות. "
                "(גם אחרי התיקון ל-`total = total + p` צריך להמיר את התו ל-`int`, אחרת יתקבל `TypeError`.)")

# Q9 contract: pre/post conditions (concept)
ex.mcq(T, C('''
    לפונקציה הבאה כתוב חוזה:
    ```python
    def average_digit(n):
        # pre:  n is an int, n > 0
        # post: returns the average of the digits of n
        s = 0
        k = 0
        while n > 0:
            s += n % 10
            k += 1
            n //= 10
        return s / k
    ```
    הקריאה `average_digit(0)` מסתיימת בשגיאה `ZeroDivisionError`. מה המסקנה הנכונה?
    '''),
    right="הקריאה מפרה את תנאי הקדם (`n > 0`), ולכן האחריות היא של הקורא; הפונקציה מקיימת את החוזה שלה",
    wrong=["יש באג בפונקציה: תנאי האחר מחייב אותה להחזיר `0` על כל קלט",
           "תנאי הקדם מתאר מה הפונקציה מחזירה, ולכן צריך לשנות את ה-`post`",
           "החוזה לא תקף כי הוא כתוב כהערה, ופייתון לא בודק הערות"],
    explanation="חוזה של פונקציה מורכב מ**תנאי קדם** (מה הקורא מתחייב לספק) ו**תנאי אחר** (מה הפונקציה מתחייבת להחזיר, **בהנחה** שתנאי הקדם התקיים). "
                "`0` אינו מקיים `n > 0`, ולכן הפונקציה לא מחויבת לשום דבר על קלט כזה. "
                "תנאי האחר לא מבטיח דבר על קלט שמפר את תנאי הקדם, ותנאי הקדם מתאר את הקלט ולא את הפלט. העובדה שהחוזה כתוב כהערה לא מבטלת אותו: הוא הסכם בין כותב הפונקציה לבין מי שקורא לה. "
                "אם רוצים להתמודד גם עם `0`, מרחיבים את החוזה ומטפלים במקרה במפורש.",
    claim={"type": "concept", "why": "pre/post-condition semantics (week 8 syllabus: input/output contract); the ZeroDivisionError for n=0 follows from k staying 0"})

# Q10 modular decomposition (concept)
ex.mcq(T, "צריך לכתוב תוכנית שקוראת מהמשתמש מספר זהות בן 9 ספרות, בודקת את ספרת הביקורת ומדפיסה \"תקין\" או \"לא תקין\". איזו חלוקה לפונקציות היא הטובה ביותר?",
    right="`is_valid_id(id_str)` שמקבלת מחרוזת ומחזירה `True`/`False` בלי להדפיס, והקוד הראשי קורא קלט, קורא לה ומדפיס",
    wrong=["פונקציה אחת `check()` שקוראת קלט, מחשבת ומדפיסה, כדי שהכול יהיה במקום אחד",
           "`is_valid_id(id_str)` שמדפיסה \"תקין\" או \"לא תקין\" במקום להחזיר ערך",
           "פונקציה נפרדת לכל שורת קוד: `add_digit`, `double_digit`, `print_result` וכו'"],
    explanation="פונקציה טובה עושה דבר אחד ומחזירה תוצאה, בלי קלט ופלט מעורבבים בתוכה. כך אפשר **לבדוק** אותה (`assert is_valid_id(\"123456782\")`) ו**לעשות בה שימוש חוזר**, למשל בטופס או בקובץ. "
                "פונקציה אחת שעושה הכול אי אפשר לבדוק בלי להקליד קלט ידנית. פונקציה שמדפיסה במקום להחזיר אי אפשר לשלב בחישוב אחר (היא מחזירה `None`). "
                "פירוק לפונקציה לכל שורה מוסיף רעש ולא מוסיף הפשטה.",
    claim={"type": "concept", "why": "modular decomposition principle from the week 8 syllabus: separate pure computation from I/O"})

# Q11 systematic debugging order (concept)
ex.mcq(T, "סטודנטית גילתה שהפונקציה שלה מחזירה תוצאה שגויה על חלק מהקלטים. מהו סדר העבודה השיטתי לניפוי השגיאה?",
    right="לשחזר את הבאג על קלט קטן וקבוע ← לבודד את המקום בעזרת הדפסות ביניים ← לנסח השערה מה שגוי ← לתקן ולהריץ שוב את כל הבדיקות",
    wrong=["לשנות שורות באקראי עד שהדוגמה שנכשלה עוברת ← להגיש",
           "לנסח השערה ← לתקן ← לשחזר את הבאג כדי לוודא שהוא היה קיים",
           "לבקש מכלי AI לכתוב את הפונקציה מחדש ← להגיש בלי להריץ"],
    explanation="ניפוי שיטתי מתחיל ב**שחזור**: בלי קלט שמראה את הבאג בכל פעם, אי אפשר לדעת אם תיקון עבד. אחר כך **מבודדים** (הדפסות ביניים מראות איפה הערכים מתחילים להיות שגויים), **משערים** סיבה, ו**בודקים** את התיקון על כל הבדיקות, לא רק על הדוגמה שנכשלה. "
                "שינויים אקראיים עלולים \"לתקן\" דוגמה אחת ולשבור אחרות. שחזור אחרי התיקון הוא מאוחר מדי. "
                "קוד שכלי AI כתב מחדש צריך את אותה בדיקה בדיוק: הוא עלול להכיל באג חדש.",
    claim={"type": "concept", "why": "systematic debugging cycle (reproduce, isolate, hypothesize, test) from the week 8 syllabus"})

# Q12 AI find-the-bug: off-by-one
ex.findbug_mcq(T, C('''
    def count_vowels(s):
        count = 0
        for i in range(1, len(s)):
            if s[i] in "aeiou":
                count += 1
        return count
    '''),
    bug_line=3, fix="    for i in range(len(s)):",
    tests='assert count_vowels("apple") == 2\nassert count_vowels("tree") == 2\nassert count_vowels("") == 0',
    wrong_lines=[2, 4, 6],
    question="ביקשו מכלי AI פונקציה שסופרת כמה אותיות מתוך `aeiou` יש במחרוזת. הוא כתב את הקוד הבא, ועל `\"apple\"` היא מחזירה `1` במקום `2`. באיזו שורה הבאג?",
    explanation="`range(1, len(s))` מתחיל באינדקס 1 ולכן מדלג על התו הראשון. ב-`\"apple\"` התו שמדולג הוא בדיוק `a`. התיקון: `range(len(s))`. "
                "זו שגיאת off-by-one קלאסית. האתחול `count = 0` נכון, התנאי `s[i] in \"aeiou\"` נכון, וה-`return` נמצא מחוץ ללולאה כנדרש.")

# Q13 AI find-the-bug: wrong initial value
ex.findbug_mcq(T, C('''
    def smallest_digit(n):
        smallest = 0
        while n > 0:
            d = n % 10
            if d < smallest:
                smallest = d
            n = n // 10
        return smallest
    '''),
    bug_line=2, fix="    smallest = 9",
    tests="assert smallest_digit(523) == 2\nassert smallest_digit(7) == 7\nassert smallest_digit(908) == 0",
    wrong_lines=[3, 5, 7],
    question="כלי AI כתב פונקציה שמחזירה את הספרה הקטנה ביותר של מספר שלם חיובי. הפונקציה מחזירה `0` כמעט תמיד. באיזו שורה הבאג?",
    explanation="ההתחלה `smallest = 0` היא ערך התחלתי שגוי: אף ספרה אינה קטנה מ-0, ולכן התנאי `d < smallest` אף פעם לא מתקיים והפונקציה מחזירה `0`. "
                "כשמחפשים מינימום מאתחלים לערך שכל מועמד יכול לנצח, למשל `9` (הספרה הגדולה ביותר), או לספרה הראשונה עצמה. "
                "התנאי `while n > 0`, ההשוואה `d < smallest` וחילוק השלם `n // 10` תקינים.")

# Q14 AI find-the-bug: return inside the loop
ex.findbug_mcq(T, C('''
    def is_palindrome(s):
        for i in range(len(s) // 2):
            if s[i] != s[len(s) - 1 - i]:
                return False
            return True
    '''),
    bug_line=5, fix="    return True",
    tests='assert is_palindrome("abca") is False\nassert is_palindrome("racecar") is True\nassert is_palindrome("") is True\nassert is_palindrome("ab") is False',
    wrong_lines=[2, 3, 4],
    question="כלי AI כתב פונקציה שבודקת אם מחרוזת היא פלינדרום. היא מחזירה `True` עבור `\"abca\"`. באיזו שורה הבאג?",
    explanation="ה-`return True` מוזח **בתוך** הלולאה, ולכן הפונקציה מחזירה `True` כבר אחרי השוואת הזוג הראשון (`a` מול `a`) בלי לבדוק את השאר. "
                "צריך להחזיר `True` רק **אחרי** שכל הזוגות נבדקו: להוציא את השורה מהלולאה (`    return True`). "
                "באג נוסף שמתוקן באותו שינוי: על מחרוזת ריקה הלולאה לא רצה, והגרסה השבורה מחזירה `None`. "
                "שורת ה-`range` וההשוואה `s[len(s) - 1 - i]` נכונות.")

# Q15 AI find-the-bug: boundary / wrong condition
ex.findbug_mcq(T, C('''
    def grade(score):
        if score > 90:
            return "excellent"
        elif score >= 60:
            return "pass"
        else:
            return "fail"
    '''),
    bug_line=2, fix="    if score >= 90:",
    tests='assert grade(90) == "excellent"\nassert grade(95) == "excellent"\nassert grade(89) == "pass"\nassert grade(60) == "pass"\nassert grade(59) == "fail"',
    wrong_lines=[4, 6, 7],
    question="החוזה: ציון 90 ומעלה הוא `\"excellent\"`, ציון 60 עד 89 הוא `\"pass\"`, ומתחת ל-60 `\"fail\"`. כלי AI כתב את הקוד הבא. באיזו שורה הבאג?",
    explanation="לפי החוזה 90 בדיוק הוא `\"excellent\"`, אבל `score > 90` לא מתקיים עבור 90 והציון נופל ל-`\"pass\"`. התיקון: `score >= 90`. "
                "זה באג של מקרה קצה: בדיקות על 95 ועל 70 עוברות, ורק בדיקה **בגבול** חושפת אותו. "
                "התנאי `score >= 60` נכון (60 הוא עובר), וה-`else` מכסה את כל השאר כנדרש.")

# Q16 which test exposes the bug (count_digits, edge case 0)
CD_BUG = C('''
    def count_digits(n):
        count = 0
        while n > 0:
            count += 1
            n = n // 10
        return count
    ''')
ex.mcq(T, "החוזה: `count_digits(n)` מקבלת שלם $n\\ge 0$ ומחזירה כמה ספרות יש בו בכתיב עשרוני. כלי AI כתב את הגרסה הבאה. איזו מהבדיקות הבאות **תיכשל** (כלומר תחשוף את הבאג)?\n" + "```python\n" + CD_BUG + "\n```",
    right="`count_digits(0)` אמורה להחזיר `1`",
    wrong=["`count_digits(7)` אמורה להחזיר `1`",
           "`count_digits(100)` אמורה להחזיר `3`",
           "`count_digits(98765)` אמורה להחזיר `5`"],
    explanation="ל-`0` יש ספרה אחת, אבל עבור `n = 0` התנאי `n > 0` שקרי מההתחלה, הלולאה לא רצה, והפונקציה מחזירה `0`. "
                "שאר הבדיקות עוברות: `7` עובר סיבוב אחד, `100` שלושה סיבובים (האפסים נספרים כי `n` עדיין חיובי), ו-`98765` חמישה. "
                "המסקנה: בדיקות טובות כוללות מקרי קצה (אפס, ריק, גבול), לא רק \"מספר רגיל\".",
    claim={"type": "stdout", "fmt": "raw", "code": CD_BUG + "\n\n" + C('''

        tests = [(7, 1), (100, 3), (98765, 5), (0, 1)]
        for n, want in tests:
            if count_digits(n) != want:
                print("`count_digits(" + str(n) + ")` אמורה להחזיר `" + str(want) + "`")
        ''')})

# Q17 which test exposes the bug (last_index, range stop)
LI_BUG = C('''
    def last_index(s, ch):
        for i in range(len(s) - 1, 0, -1):
            if s[i] == ch:
                return i
        return -1
    ''')
ex.mcq(T, "החוזה: `last_index(s, ch)` מחזירה את האינדקס של ההופעה **האחרונה** של התו `ch` במחרוזת `s`, או `-1` אם הוא לא מופיע. כלי AI כתב את הקוד הבא. איזו בדיקה חושפת את הבאג?\n" + "```python\n" + LI_BUG + "\n```",
    right='`last_index("banana", "b")` אמורה להחזיר `0`',
    wrong=['`last_index("banana", "a")` אמורה להחזיר `5`',
           '`last_index("banana", "z")` אמורה להחזיר `-1`',
           '`last_index("abc", "c")` אמורה להחזיר `2`'],
    explanation="`range(len(s) - 1, 0, -1)` רץ מהאינדקס האחרון **עד 1 כולל**, כי ערך העצירה `0` לא נכלל. לכן התו באינדקס 0 לעולם לא נבדק. "
                "ב-`\"banana\"` האות `b` מופיעה רק באינדקס 0, והפונקציה מחזירה `-1`. התיקון: `range(len(s) - 1, -1, -1)`. "
                "שאר הבדיקות עוברות: `a` נמצא כבר באינדקס 5, `c` באינדקס 2, ו-`z` לא קיים בכלל ולכן `-1` נכון גם בגרסה השבורה.",
    claim={"type": "stdout", "fmt": "raw", "code": LI_BUG + "\n\n" + C('''

        tests = [("banana", "a", 5), ("banana", "z", -1), ("abc", "c", 2), ("banana", "b", 0)]
        for s, c, want in tests:
            if last_index(s, c) != want:
                print('`last_index("' + s + '", "' + c + '")` אמורה להחזיר `' + str(want) + '`')
        ''')})

# ---------------------------------------------------------------- open questions
# O1 password_ok (write to a contract)
PW = C('''
    def password_ok(pw):
        if len(pw) < 8:
            return False
        has_digit = False
        has_upper = False
        for ch in pw:
            if ch.isdigit():
                has_digit = True
            if ch.isupper():
                has_upper = True
        return has_digit and has_upper
    ''')
PW_TESTS = C('''
    assert password_ok("Abcdefg1") is True
    assert password_ok("12345678A") is True
    assert password_ok("Abc1") is False
    assert password_ok("abcdefg1") is False
    assert password_ok("ABCDEFGH") is False
    assert password_ok("") is False
    ''')
st = ex.steps()
st.predict("מה ידפיס הקוד הבא, שמשתמש בפונקציה מהפתרון?",
    code=PW + '\n\nprint(password_ok("Abcdefg1"), password_ok("Abcdef1"))',
    wrong=["True True", "False False", "False True"],
    explain="`\"Abcdefg1\"` באורך 8 (מותר), יש בה ספרה ואות גדולה: `True`. `\"Abcdef1\"` באורך 7 בלבד ולכן נכשלת כבר בבדיקת האורך: `False`.")
st.fillblank("השלימו את שורת ההחזרה.",
    lines=PW.split("\n")[:-1] + ["___"],
    right="    return has_digit and has_upper",
    wrong=["    return has_digit or has_upper", "    return True", "    return has_upper"],
    tests=PW_TESTS,
    explain="החוזה דורש **גם** ספרה **וגם** אות גדולה, ולכן `and`. עם `or` הסיסמה `\"abcdefg1\"` הייתה מתקבלת. `return True` מתעלם מהבדיקות, ו-`has_upper` לבדו מקבל את `\"ABCDEFGH\"`.")
st.findbug("כלי AI הציע את הגרסה הבאה. בדיקה אחת נכשלת: `password_ok(\"Abcdefg1\")` מחזירה `False`. איזו שורה שגויה?",
    lines=['def password_ok(pw):', '    if len(pw) <= 8:'] + PW.split("\n")[2:],
    bug_index=1, fix="    if len(pw) < 8:",
    tests=PW_TESTS,
    explain="החוזה אומר \"לפחות 8 תווים\", ולכן צריך לדחות רק אורך **קטן** מ-8. `len(pw) <= 8` דוחה גם סיסמה באורך 8 בדיוק. זה באג גבול, ובדיקה על אורך 8 בדיוק היא מה שחושף אותו.")
ex.open(T, "code",
    question=C('''
        כתבו פונקציה `password_ok(pw)` לפי החוזה הבא:
        - **תנאי קדם:** `pw` היא מחרוזת (ייתכן ריקה).
        - **תנאי אחר:** הפונקציה מחזירה `True` אם ורק אם `pw` באורך **8 תווים לפחות**, מכילה **לפחות ספרה אחת** ומכילה **לפחות אות גדולה אחת** באנגלית. אחרת היא מחזירה `False`.

        הפונקציה לא מדפיסה דבר. מותר להשתמש ב-`ch.isdigit()` וב-`ch.isupper()`.
        '''),
    solution="```python\n" + PW + "\n```\n"
             "קודם בודקים את האורך ויוצאים מוקדם אם הוא קצר מדי. אחר כך עוברים על כל התווים ומדליקים שני דגלים בוליאניים, ורק **אחרי** הלולאה מחזירים את שניהם יחד עם `and`. "
             "מחרוזת ריקה נדחית כבר בבדיקת האורך.",
    rubric=[("בדיקת אורך נכונה (`< 8` נדחה, 8 בדיוק מתקבל)", 3), ("מעבר על כל התווים וזיהוי ספרה", 3),
            ("זיהוי אות גדולה", 2), ("החזרה של `and` אחרי הלולאה (לא בתוכה), בלי הדפסה", 2)],
    pitfalls=["`<= 8` במקום `< 8` דוחה סיסמה באורך 8 בדיוק.",
              "`return` בתוך הלולאה מחליט לפי התו הראשון בלבד.",
              "הדפסה של `\"OK\"` במקום החזרה: הקורא מקבל `None`."],
    steps=st, tests=PW_TESTS, points=10)

# O2 fix an AI-written is_prime
IP_BUG = C('''
    def is_prime(n):
        for d in range(2, n):
            if n % d == 0:
                return False
            else:
                return True
    ''')
IP = C('''
    def is_prime(n):
        if n < 2:
            return False
        for d in range(2, n):
            if n % d == 0:
                return False
        return True
    ''')
IP_TESTS = C('''
    assert [k for k in range(20) if is_prime(k)] == [2, 3, 5, 7, 11, 13, 17, 19]
    assert is_prime(97) is True
    assert is_prime(91) is False
    assert is_prime(1) is False
    ''')
st = ex.steps()
st.predict("מה ידפיס הקוד הבא, שמריץ את הגרסה **השבורה** על `9`?",
    code=IP_BUG + "\n\nprint(is_prime(9))",
    wrong=["False", "None", "ERROR:ZeroDivisionError"],
    explain="בסיבוב הראשון `d = 2`, ו-`9 % 2` הוא `1`. ה-`else` מחזיר מיד `True`, בלי לבדוק את `d = 3`. זה באג \"return בתוך הלולאה\".")
st.predict("ומה ידפיס הקוד הבא?",
    code=IP_BUG + "\n\nprint(is_prime(2), is_prime(1))",
    wrong=["True False", "False False", "True None"],
    explain="עבור `2` ועבור `1` הטווח `range(2, n)` ריק, הלולאה לא רצה, ואין `return` אחרי הלולאה. לכן הפונקציה מחזירה `None` בשני המקרים. זה מקרה הקצה השני שהגרסה השבורה פספסה.")
st.findbug("ניסיון תיקון ראשון נראה כך, ועדיין `is_prime(9)` מחזירה `True`. איזו שורה עדיין שגויה?",
    lines=IP.split("\n")[:-1] + ["        return True"],
    bug_index=6, fix="    return True",
    tests=IP_TESTS,
    explain="ה-`return True` עדיין מוזח בתוך הלולאה, ולכן הוא מתבצע אחרי בדיקת המחלק הראשון בלבד. הוא צריך להיות ברמת הפונקציה, אחרי שכל המחלקים נבדקו.")
st.order("סדרו את שורות הפונקציה המתוקנת.",
    lines=IP.split("\n"), tests=IP_TESTS,
    explain="קודם מקרה הקצה (`n < 2`), אחר כך לולאה שמחזירה `False` ברגע שנמצא מחלק, ורק אחרי הלולאה `return True`.")
ex.open(T, "code",
    question="ביקשו מכלי AI פונקציה `is_prime(n)` (תנאי קדם: `n` שלם, $n\\ge 0$; תנאי אחר: מחזירה `True` אם ורק אם `n` ראשוני). הוא החזיר:\n"
             "```python\n" + IP_BUG + "\n```\n"
             "מצאו את כל הבאגים (תנו לכל אחד קלט שחושף אותו) וכתבו גרסה מתוקנת.",
    solution="שני באגים:\n"
             "1. `return True` בתוך הלולאה (ב-`else`): הפונקציה מחליטה אחרי המחלק הראשון. `is_prime(9)` מחזירה `True`.\n"
             "2. אין טיפול במקרים שבהם הלולאה לא רצה: `is_prime(0)`, `is_prime(1)` ו-`is_prime(2)` מחזירות `None`.\n"
             "```python\n" + IP + "\n```\n"
             "מחזירים `False` מיד כשנמצא מחלק, ו-`True` רק אחרי שכל המחלקים נבדקו. המקרים 0 ו-1 נדחים מראש, ו-2 עובר את הלולאה הריקה ומגיע ל-`return True`.",
    rubric=[("זיהוי ה-`return` בתוך הלולאה עם קלט שחושף אותו (למשל 9)", 4), ("זיהוי מקרה הקצה שמחזיר `None` (0, 1 או 2)", 3),
            ("גרסה מתוקנת שעוברת את כל הבדיקות", 5)],
    pitfalls=["לתקן רק את הדוגמה `9` ולהשאיר את `None` עבור 2.",
              "להוסיף `if n == 9: return False`: זה מסתיר את הבאג ולא מתקן אותו.",
              "לשכוח ש-1 אינו ראשוני."],
    steps=st, tests=IP_TESTS, points=12)

# O3 sum_digits + digital_root (functions calling functions)
DR = C('''
    def sum_digits(n):
        s = 0
        while n > 0:
            s += n % 10
            n //= 10
        return s

    def digital_root(n):
        while n >= 10:
            n = sum_digits(n)
        return n
    ''')
DR_TESTS = C('''
    assert sum_digits(9875) == 29
    assert sum_digits(0) == 0
    assert digital_root(9875) == 2
    assert digital_root(0) == 0
    assert digital_root(7) == 7
    assert digital_root(10) == 1
    ''')
st = ex.steps()
st.numeric("כמה פעמים תיקרא `sum_digits` במהלך `digital_root(9875)`?",
    code=C('''
        calls = 0
        def sum_digits(n):
            global calls
            calls += 1
            s = 0
            while n > 0:
                s += n % 10
                n //= 10
            return s

        def digital_root(n):
            while n >= 10:
                n = sum_digits(n)
            return n

        digital_root(9875)
        print(calls)
        '''),
    explain="$9875 \\to 29 \\to 11 \\to 2$: שלוש קריאות. אחרי הקריאה השלישית `n` הוא 2, והתנאי `n >= 10` נכשל.")
st.predict("סטודנט כתב את `sum_digits` עם `print` במקום `return`. מה ידפיס הקוד הבא?",
    code=C('''
        def sum_digits(n):
            s = 0
            while n > 0:
                s += n % 10
                n //= 10
            print(s)

        x = sum_digits(29)
        print(x)
        '''),
    wrong=["11\n11", "11", "29\nNone"],
    explain="הפונקציה מדפיסה `11` אבל מחזירה `None`. לכן `digital_root` שמשתמשת בה הייתה מקבלת `None` ונופלת. פונקציה שאחרים קוראים לה חייבת **להחזיר** את התוצאה.")
st.fillblank("השלימו את תנאי הלולאה ב-`digital_root`.",
    lines=[l for l in DR.split("\n")[:8] if l] + ["___"] + DR.split("\n")[9:],
    right="    while n >= 10:",
    wrong=["    while n > 10:", "    if n >= 10:", "    while n >= 100:"],
    tests=DR_TESTS,
    explain="ממשיכים כל עוד יש יותר מספרה אחת, כלומר $n\\ge 10$. עם `> 10` המספר 10 עצמו לא מצטמצם ל-1. `if` מבצע צמצום אחד בלבד (9875 נותן 29). `>= 100` עוצר על מספר דו-ספרתי.")
ex.open(T, "code",
    question=C('''
        **השורש הספרתי** של מספר מתקבל כך: מחליפים את המספר בסכום ספרותיו, וחוזרים על כך עד שנשאר מספר בן ספרה אחת. למשל $9875 \\to 29 \\to 11 \\to 2$.

        כתבו שתי פונקציות:
        1. `sum_digits(n)`: מקבלת שלם $n\\ge 0$ ומחזירה את סכום ספרותיו.
        2. `digital_root(n)`: מקבלת שלם $n\\ge 0$ ומחזירה את השורש הספרתי שלו, **תוך שימוש** ב-`sum_digits`.
        '''),
    solution="```python\n" + DR + "\n```\n"
             "`sum_digits` עושה דבר אחד ומחזירה ערך, ולכן אפשר לבדוק אותה לבד ולהשתמש בה שוב. `digital_root` רק חוזרת על הקריאה כל עוד יש יותר מספרה אחת. "
             "עבור `0` עד `9` הלולאה לא רצה והמספר מוחזר כמו שהוא.",
    rubric=[("`sum_digits` נכונה: צבירת `n % 10` וקידום `n //= 10`", 4), ("`sum_digits` מחזירה ולא מדפיסה", 2),
            ("`digital_root` משתמשת ב-`sum_digits` בלולאה עם תנאי עצירה `n >= 10`", 3), ("מקרי קצה: ספרה בודדת ו-0", 1)],
    pitfalls=["`print` במקום `return` ב-`sum_digits` שובר את `digital_root`.",
              "צמצום אחד בלבד (`if` במקום `while`).",
              "שכפול קוד סכום הספרות בתוך `digital_root` במקום לקרוא לפונקציה."],
    steps=st, tests=DR_TESTS, points=10)

# O4 run-length compress
RL = C('''
    def compress(s):
        if s == "":
            return ""
        out = ""
        count = 1
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                count += 1
            else:
                out += s[i - 1] + str(count)
                count = 1
        out += s[-1] + str(count)
        return out
    ''')
RL_TESTS = C('''
    assert compress("aaabcc") == "a3b1c2"
    assert compress("") == ""
    assert compress("z") == "z1"
    assert compress("abab") == "a1b1a1b1"
    assert compress("xxxx") == "x4"
    ''')
RLL = RL.split("\n")
st = ex.steps()
st.predict("כלי AI כתב גרסה ששוכחת את השורה שאחרי הלולאה. מה ידפיס הקוד הבא?",
    code="\n".join(RLL[:11] + RLL[12:]) + '\n\nprint(compress("aaabcc"))',
    wrong=["a3b1c2", "a3b1c", "a2b1c1"],
    explain="רצף נכתב ל-`out` רק כשהוא **נגמר**, כלומר כשמגיעים לתו שונה. הרצף האחרון (`cc`) לא נגמר בתוך הלולאה, ולכן בלי השורה שאחרי הלולאה הוא הולך לאיבוד.")
st.numeric("כמה פעמים יתבצע ענף ה-`else` בקריאה `compress(\"aaabcc\")`?",
    code=C('''
        s = "aaabcc"
        k = 0
        for i in range(1, len(s)):
            if s[i] != s[i - 1]:
                k += 1
        print(k)
        '''),
    explain="ה-`else` רץ בכל מעבר בין רצפים: `a`←`b` ו-`b`←`c`, כלומר פעמיים. הרצף השלישי נכתב אחרי הלולאה.")
st.fillblank("השלימו את השורה שכותבת רצף שנגמר.",
    lines=RLL[:9] + ["___"] + RLL[10:],
    right="            out += s[i - 1] + str(count)",
    wrong=["            out += s[i] + str(count)", "            out += s[i - 1] + count", "            out += str(count) + s[i - 1]"],
    tests=RL_TESTS,
    explain="הרצף שנגמר הוא של התו **הקודם** (`s[i - 1]`); `s[i]` כבר שייך לרצף החדש. צריך `str(count)` כי חיבור מחרוזת למספר הוא `TypeError`, והפורמט הוא תו ואחריו המספר.")
st.findbug("בגרסה הבאה `compress(\"aaabcc\")` מחזירה `a3b0c1`. איזו שורה שגויה?",
    lines=RLL[:10] + ["            count = 0"] + RLL[11:],
    bug_index=10, fix="            count = 1",
    tests=RL_TESTS,
    explain="כשמתחיל רצף חדש, התו `s[i]` הוא כבר המופע הראשון שלו, ולכן המונה צריך להתחיל ב-1. אתחול ל-0 מחסיר אחד מכל רצף חוץ מהראשון.")
ex.open(T, "code",
    question=C('''
        כתבו פונקציה `compress(s)` שמקבלת מחרוזת ומחזירה את **דחיסת הרצפים** שלה: כל רצף של תו זהה מוחלף בתו ואחריו אורך הרצף.

        - `compress("aaabcc")` מחזירה `"a3b1c2"`
        - `compress("abab")` מחזירה `"a1b1a1b1"`
        - `compress("")` מחזירה `""`
        '''),
    solution="```python\n" + RL + "\n```\n"
             "סופרים את אורך הרצף הנוכחי. כשהתו משתנה, כותבים את הרצף שנגמר (התו הקודם ומונה) ומתחילים מונה חדש מ-1. "
             "אחרי הלולאה כותבים את הרצף האחרון, שלא נסגר בתוכה. המחרוזת הריקה מטופלת בנפרד, כי `s[-1]` עליה היה נכשל.",
    rubric=[("ספירת רצף והשוואה לתו הקודם", 4), ("כתיבת רצף שנגמר עם `str(count)` ואיפוס ל-1", 4),
            ("כתיבת הרצף האחרון אחרי הלולאה", 3), ("טיפול במחרוזת ריקה", 2), ("הפונקציה מחזירה ולא מדפיסה", 1)],
    pitfalls=["שכחת הרצף האחרון אחרי הלולאה.", "איפוס המונה ל-0 במקום ל-1.", "`s[-1]` על מחרוזת ריקה זורק `IndexError`."],
    steps=st, tests=RL_TESTS, points=14)

# O5 reverse_num to a contract
RN = C('''
    def reverse_num(n):
        rev = 0
        while n > 0:
            rev = rev * 10 + n % 10
            n = n // 10
        return rev
    ''')
RN_TESTS = C('''
    assert reverse_num(123) == 321
    assert reverse_num(120) == 21
    assert reverse_num(0) == 0
    assert reverse_num(7) == 7
    assert reverse_num(1000) == 1
    ''')
st = ex.steps()
st.numeric("מה ערכו של `rev` אחרי **שני** סיבובים של הלולאה בקריאה `reverse_num(4567)`?",
    code=C('''
        n = 4567
        rev = 0
        for _ in range(2):
            rev = rev * 10 + n % 10
            n = n // 10
        print(rev)
        '''),
    explain="סיבוב 1: `rev = 7`, `n = 456`. סיבוב 2: `rev = 70 + 6 = 76`, `n = 45`.")
st.predict("מה ידפיס הקוד הבא?",
    code=RN + "\n\nprint(reverse_num(reverse_num(120)))",
    wrong=["120", "21", "210"],
    explain="`reverse_num(120)` מחזירה `21` (האפס המוביל `021` נעלם, כי זה מספר). היפוך של `21` הוא `12`. לכן היפוך פעמיים לא תמיד מחזיר את המספר המקורי.")
st.order("סדרו את שורות הפונקציה.",
    lines=RN.split("\n"), tests=RN_TESTS,
    explain="אתחול `rev`, לולאה עם תנאי עצירה, הזזת `rev` שמאלה והוספת ספרת האחדות, קיצוץ `n`, ואז החזרה.")
st.findbug("בגרסה הבאה `reverse_num(123)` מחזירה `1321`. איזו שורה שגויה?",
    lines=["def reverse_num(n):", "    rev = 1"] + RN.split("\n")[2:],
    bug_index=1, fix="    rev = 0",
    tests=RN_TESTS,
    explain="ערך התחלתי שגוי: `rev` צריך להתחיל מ-0 (סכום ריק). עם 1 הספרה \"1\" נשארת בהתחלה ומוזזת שמאלה עם כל סיבוב.")
ex.open(T, "code",
    question=C('''
        כתבו פונקציה `reverse_num(n)` לפי החוזה:
        - **תנאי קדם:** `n` שלם, $n\\ge 0$.
        - **תנאי אחר:** מחזירה את המספר שספרותיו בסדר הפוך (כמספר, בלי אפסים מובילים). למשל `reverse_num(123)` מחזירה `321`, ו-`reverse_num(120)` מחזירה `21`.

        אין להמיר את המספר למחרוזת.
        '''),
    solution="```python\n" + RN + "\n```\n"
             "בכל סיבוב לוקחים את ספרת האחדות (`n % 10`), מזיזים את `rev` מקום אחד שמאלה (כפל ב-10) ומוסיפים אותה. "
             "עבור `0` הלולאה לא רצה ומוחזר `0`, כנדרש. אפסים בסוף המספר המקורי הופכים לאפסים מובילים ונעלמים מעצמם.",
    rubric=[("אתחול `rev = 0`", 2), ("`rev = rev * 10 + n % 10`", 4), ("קידום `n = n // 10` ותנאי עצירה", 3), ("החזרה (לא הדפסה) ומקרה 0", 1)],
    pitfalls=["`n / 10` במקום `n // 10` יוצר `float` ולולאה ארוכה מאוד.", "אתחול `rev = 1`.", "הדפסה של הספרות במקום בניית מספר."],
    steps=st, tests=RN_TESTS, points=10)

ex.save()
