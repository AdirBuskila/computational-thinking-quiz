/* recursion, level 6 - באגים ברקורסיה ובקוד של AI */
COURSE_LEVEL("recursion", {
  id: "C06", order: 6, icon: "🐞", title: "באגים ברקורסיה ובקוד של AI",
  goal: "אחרי השלב הזה אפשר לזהות מקרה בסיס חסר או שלא נתפס, return חסר וצעד שגוי, גם בקוד שכלי AI כתב.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>ארבעה באגים נפוצים:</p>
    <ul><li><b>אין מקרה בסיס</b>, או שהצעד לא מגיע אליו (למשל <code>n - 2</code> ממספר אי-זוגי מדלג על 0): הקריאות לא נעצרות, ופייתון זורקת <code>RecursionError</code> אחרי כאלף קריאות.</li>
    <li><b>מקרה בסיס שגוי</b>: הערך שהוא מחזיר נכנס לכל תוצאה.</li>
    <li><b>חסר <code>return</code></b> בצעד: הקריאה מחזירה <code>None</code>.</li>
    <li><b>מקרה קצה</b> שהבסיס לא מכסה, כמו רשימה ריקה כשהבסיס הוא <code>len(lst) == 1</code>.</li></ul>
    <pre><code>def countdown(n):
    print(n)
    countdown(n - 1)</code></pre>
    <div class="lesson-ex">ל-<code>countdown</code> אין מקרה בסיס: היא מדפיסה 3, 2, 1, 0, -1, ... עד שנזרקת <code>RecursionError</code>.</div>
    <p>קוד של כלי AI נראה לרוב נכון. בודקים אותו כך: האם יש מקרה בסיס, האם כל צעד <b>באמת</b> מתקרב אליו, האם יש <code>return</code>, ומה קורה במקרי קצה (0, קלט ריק, איבר אחד).</p>
    <div class="lesson-rule">🔑 מתכון: הריצו בראש את הפונקציה על הקלט הקטן ביותר, ואז על הקלט שאחריו. רוב הבאגים מתגלים כבר שם.</div>
    <div class="lesson-trap">⚠️ "הכלי אמר שהקוד נכון" אינו בדיקה. רק הרצה על מקרי קצה היא בדיקה.</div>` },
  questions: [
    {"id": "C06-Q1", "question": "מה ידפיס הקוד הבא?\n```python\ndef f(n):\n    if n == 0:\n        return \"done\"\n    f(n - 1)\n\nprint(f(3))\n```", "options": [{"id": "a", "value": "`done`"}, {"id": "b", "value": "(אין פלט)"}, {"id": "c", "value": "`None`"}, {"id": "d", "value": "שגיאה: `RecursionError`"}], "correctId": "c", "explanation": "`f(0)` מחזירה `\"done\"`, אבל `f(1)` קוראת ל-`f(0)` ולא מחזירה את התוצאה, ולכן מחזירה `None`; כך גם `f(2)` ו-`f(3)`. הקריאות נעצרות כרגיל, ולכן אין שגיאה, ו-`print` מדפיסה `None`.", "recap": "בלי return בצעד הפונקציה מחזירה None."},
    {"id": "C06-Q2", "question": "מה ידפיס הקוד הבא?\n```python\ndef g(n):\n    if n == 0:\n        return 0\n    return n + g(n - 2)\n\nprint(g(5))\n```", "options": [{"id": "a", "value": "`0`"}, {"id": "b", "value": "שגיאה: `TypeError`"}, {"id": "c", "value": "`9`"}, {"id": "d", "value": "שגיאה: `RecursionError`"}], "correctId": "d", "explanation": "הקריאות הן 5, 3, 1, -1, -3, ... : המספר האי-זוגי מדלג על 0, ומקרה הבסיס `n == 0` לא נתפס לעולם. אחרי כאלף קריאות נזרקת `RecursionError`. `9` היה נכון אילו הבסיס היה `n <= 0`.", "recap": "הצעד חייב להגיע בדיוק למקרה הבסיס."},
    {"id": "C06-Q3", "step": {"type": "findbug", "prompt": "כלי AI כתב פונקציה שסופרת את הספרות של מספר שלם $n\\ge 0$. אבל `count_digits(5)` מחזירה 2. באיזו שורה הבאג?", "lines": ["def count_digits(n):", "    if n == 0:", "        return 1", "    return 1 + count_digits(n // 10)"], "bugIndex": 1, "code": true, "explain": "`count_digits(5)` מחשבת `1 + count_digits(0)`, ו-`count_digits(0)` מחזירה 1, כלומר ספרה נוספת שלא קיימת. מקרה הבסיס צריך להיות מספר חד-ספרתי: `if n < 10:`."}, "recap": "מקרה בסיס שגוי מוסיף ערך לכל תוצאה."},
    {"id": "C06-Q4", "step": {"type": "findbug", "prompt": "הפונקציה אמורה להחזיר את האיבר **הקטן** ביותר ברשימה לא ריקה, אבל `rec_min([4, 2, 9])` מחזירה 9. באיזו שורה הבאג?", "lines": ["def rec_min(lst):", "    if len(lst) == 1:", "        return lst[0]", "    rest = rec_min(lst[1:])", "    if lst[0] > rest:", "        return lst[0]", "    return rest"], "bugIndex": 4, "code": true, "explain": "`rest` הוא המינימום של השאר. הפונקציה צריכה להחזיר את `lst[0]` רק כשהוא **קטן** מ-`rest`. התנאי `>` הופך אותה לפונקציית מקסימום. מקרה הבסיס והקריאה עצמה תקינים."}, "recap": "בדקו כל השוואה על דוגמה קטנה."},
    {"id": "C06-Q5", "question": "כלי AI כתב פונקציה שמחזירה את האינדקס של המופע **האחרון** של התו `c` במחרוזת `s`:\n```python\ndef last_index(s, c):\n    if s[-1] == c:\n        return len(s) - 1\n    return last_index(s[:-1], c)\n```\nהיא עברה את הבדיקה `last_index(\"banana\", \"n\") == 4`. איזו מהקריאות הבאות **נכשלת בשגיאה**?", "options": [{"id": "a", "value": "`last_index(\"abc\", \"a\")`"}, {"id": "b", "value": "`last_index(\"a\", \"a\")`"}, {"id": "c", "value": "`last_index(\"nn\", \"n\")`"}, {"id": "d", "value": "`last_index(\"banana\", \"x\")`"}], "correctId": "d", "explanation": "כשהתו לא נמצא, המחרוזת מתקצרת עד `\"\"`, ואז `s[-1]` זורק `IndexError`: חסר מקרה בסיס למחרוזת ריקה. בשאר הקריאות התו נמצא, והפונקציה עוצרת לפני שהמחרוזת מתרוקנת. התיקון: `if s == \"\": return -1` בתחילת הפונקציה.", "recap": "בדקו גם קלט שבו הערך לא נמצא."},
  ],
});
