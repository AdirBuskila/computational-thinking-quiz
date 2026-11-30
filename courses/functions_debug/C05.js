/* functions_debug, level 5 - contract pre/post and decomposition */
COURSE_LEVEL("functions_debug", {
  id: "C05", order: 5, icon: "📜", title: "חוזה ופירוק לפונקציות", goal: "אחרי השלב הזה אפשר לקרוא חוזה של פונקציה, לזהות קריאה שמפרה אותו, לכתוב בדיקת assert נכונה, ולחלק תוכנית לפונקציות.",
  source: "ai-verified",
  lesson: { html: String.raw`    <p><b>חוזה</b> של פונקציה הוא הבטחה בין מי שכותב אותה למי שקורא לה:</p>
    <ul>
      <li><b>תנאי קדם (pre)</b>: מה חייב להיות נכון בקלט. אם הקורא מפר אותו, הפונקציה לא חייבת כלום (היא יכולה גם לקרוס).</li>
      <li><b>תנאי אחר (post)</b>: מה הפונקציה מבטיחה להחזיר כשתנאי הקדם מתקיים.</li>
    </ul>
    <pre><code>def last_digit(n):
    # pre:  n is an int, n &gt;= 0
    # post: returns the last digit of n
    return n % 10

assert last_digit(907) == 7</code></pre>
    <p><code>assert</code> בודק תנאי ושותק אם הוא אמת, וזורק <code>AssertionError</code> אם הוא שקר. בדיקה טובה משווה את מה שהפונקציה מחזירה לתנאי האחר, על קלט שמקיים את תנאי הקדם.</p>
    <h3>פירוק לפונקציות</h3>
    <p>כל פונקציה עושה <b>דבר אחד</b> ומחזירה תוצאה. קלט ופלט (<code>input</code>, <code>print</code>) נשארים בקוד הראשי. כך אפשר לבדוק כל פונקציה עם <code>assert</code> ולהשתמש בה שוב.</p>
    <div class="lesson-rule">🔑 מתכון: קוראים את תנאי הקדם ובודקים שהקלט מקיים אותו; מחשבים לבד את מה שתנאי האחר מבטיח; ומשווים לפלט של הפונקציה.</div>
    <div class="lesson-ex">דוגמה: לפי החוזה, <code>last_digit(50)</code> חייב להיות 0. בדיקה <code>assert last_digit(50) == 5</code> היא בדיקה <b>שגויה</b>: היא תיכשל גם על פונקציה נכונה.</div>
    <div class="lesson-rule">🔑 תזכורת: <code>ch in "aeiou"</code> בודק אם התו <code>ch</code> מופיע במחרוזת <code>"aeiou"</code>, ומחזיר <code>True</code> או <code>False</code>. כך בודקים "האם זו תנועה" בשורה אחת.</div>
    <div class="lesson-trap">⚠️ פונקציה שמדפיסה במקום להחזיר, או שקוראת <code>input()</code> בעצמה, אי אפשר לבדוק עם <code>assert</code>.</div>` },
  questions: [
    {"id": "C05-Q1", "step": {"type": "choice", "prompt": "נתונה פונקציה עם חוזה:\n```python\ndef safe_div(a, b):\n    # pre:  a, b are ints, b != 0\n    # post: returns a // b\n    return a // b\n```\nאיזו קריאה **מפרה את תנאי הקדם**?", "options": [{"id": "a", "value": "`safe_div(0, 5)`"}, {"id": "b", "value": "`safe_div(-6, 3)`"}, {"id": "c", "value": "`safe_div(7, 2)`"}, {"id": "d", "value": "`safe_div(5, 0)`"}], "correctId": "d", "explain": "תנאי הקדם דורש `b != 0`, ורק ב-`safe_div(5, 0)` המחלק הוא 0 (והקריאה תזרוק `ZeroDivisionError`). `a = 0` ו-`a` שלילי מותרים: החוזה מגביל רק את `b`."}, "recap": "תנאי קדם מגביל את הקלט; קוראים בדיוק מה הוא אוסר."},
    {"id": "C05-Q2", "step": {"type": "choice", "prompt": "החוזה של `last_digit(n)`: **תנאי קדם** `n` שלם, $n\\ge 0$; **תנאי אחר** מחזירה את הספרה האחרונה של `n`. איזו בדיקה **שגויה**, כלומר תיכשל גם על פונקציה שמקיימת את החוזה?", "options": [{"id": "a", "value": "`assert last_digit(9) == 9`"}, {"id": "b", "value": "`assert last_digit(0) == 0`"}, {"id": "c", "value": "`assert last_digit(907) == 7`"}, {"id": "d", "value": "`assert last_digit(50) == 5`"}], "correctId": "d", "explain": "הספרה האחרונה של 50 היא 0, לא 5, ולכן הבדיקה הזו נכשלת על פונקציה נכונה: הטעות בבדיקה, לא בקוד. שלוש האחרות תואמות את תנאי האחר: 7, 0 ו-9."}, "recap": "בדיקה משווה לתנאי האחר; בדיקה שגויה נכשלת על קוד נכון."},
    {"id": "C05-Q3", "step": {"type": "order", "prompt": "סדרו את השורות כך שהפונקציה תקיים את החוזה: **תנאי קדם** `s` מחרוזת של אותיות קטנות; **תנאי אחר** מחזירה את מספר התנועות (`a`, `e`, `i`, `o`, `u`) ב-`s`.", "lines": ["def count_vowels(s):", "    count = 0", "    for ch in s:", "        if ch in \"aeiou\":", "            count += 1", "    return count"], "explain": "מאתחלים את המונה **לפני** הלולאה (אחרת הוא מתאפס בכל סיבוב), בודקים כל תו בתוך הלולאה, ומחזירים **אחרי** הלולאה, כשכל התווים נבדקו. על מחרוזת ריקה הלולאה לא רצה ומוחזר 0, כמו שהחוזה דורש.", "code": true}, "recap": "אתחול לפני הלולאה, return אחריה."},
    {"id": "C05-Q4", "question": "רוצים תוכנית שקוראת מספר שלם מהמשתמש, מחשבת את סכום הספרות שלו, ומדפיסה אם הסכום זוגי. איזו חלוקה לפונקציות היא הטובה ביותר?", "options": [{"id": "a", "value": "`digit_sum()` קוראת בעצמה `input()`, מחשבת ומחזירה את הסכום"}, {"id": "b", "value": "`digit_sum(n)` מחזירה את סכום הספרות; הקוד הראשי קורא `input()`, קורא ל-`digit_sum` ומדפיס את התשובה"}, {"id": "c", "value": "פונקציה אחת `main()` שקוראת קלט, מחשבת את הסכום ומדפיסה, בלי `return`"}, {"id": "d", "value": "`digit_sum(n)` מדפיסה את סכום הספרות במקום להחזיר אותו, והקוד הראשי בודק זוגיות"}], "correctId": "b", "explanation": "בחלוקה הנכונה `digit_sum` עושה דבר אחד ומחזירה ערך, ולכן אפשר לבדוק אותה עם `assert digit_sum(472) == 13` ולהשתמש בה שוב. פונקציה שמדפיסה מחזירה `None` והקוד הראשי לא יכול לבדוק זוגיות; פונקציה שקוראת `input()` אי אפשר לבדוק בלי משתמש; ופונקציה אחת גדולה לא ניתנת לבדיקה ולשימוש חוזר.", "recap": "פונקציה מחשבת ומחזירה; input ו-print בקוד הראשי."},
    {"id": "C05-Q5", "question": "הקריאה בשורה האחרונה מפרה את תנאי הקדם. מה יקרה?\n```python\ndef avg_digit(n):\n    # pre:  n is an int, n > 0\n    # post: returns the average of the digits of n\n    s = 0\n    c = 0\n    while n > 0:\n        s += n % 10\n        c += 1\n        n //= 10\n    return s / c\n\nprint(avg_digit(0))\n```", "options": [{"id": "a", "value": "`0`"}, {"id": "b", "value": "`None`"}, {"id": "c", "value": "שגיאה: `ZeroDivisionError`"}, {"id": "d", "value": "`0.0`"}], "correctId": "c", "explanation": "הקריאה מפרה את תנאי הקדם ($n > 0$). עבור 0 הלולאה לא רצה, `c` נשאר 0, ו-`s / c` זורק `ZeroDivisionError`. הפונקציה לא חייבת לטפל בקלט כזה, כי החוזה אסר אותו.", "recap": "קריאה שמפרה את תנאי הקדם יכולה לקרוס."},
  ],
});
