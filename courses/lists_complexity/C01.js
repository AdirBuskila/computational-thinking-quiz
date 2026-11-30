/* lists_complexity, level 1 - אינדקסים, חיתוך ושינוי רשימה */
COURSE_LEVEL("lists_complexity", {
  id: "C01", order: 1, icon: "📋", title: "אינדקסים, חיתוך ושינוי רשימה",
  goal: "אחרי השלב הזה אפשר לחשב מה מחזירים אינדקס וחיתוך, ומה עושים append, pop, insert ו-remove לרשימה.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>רשימה היא סדרה של ערכים בסוגריים מרובעים. האינדקס של האיבר הראשון הוא <code>0</code>, והאחרון הוא <code>len(a) - 1</code>. אינדקס שלילי סופר מהסוף: <code>a[-1]</code> הוא האיבר האחרון. אינדקס מחוץ לטווח זורק <code>IndexError</code>.</p>
    <p><b>חיתוך</b> <code>a[i:j]</code> יוצר <b>רשימה חדשה</b> עם האיברים מאינדקס <code>i</code> ועד <code>j</code>, <b>לא כולל</b> <code>j</code>. אפשר להשמיט קצה: <code>a[:2]</code> הם שני הראשונים, <code>a[-2:]</code> הם שני האחרונים.</p>
    <table><thead><tr><th>פעולה</th><th>מה היא עושה</th></tr></thead>
    <tbody><tr><td><code>a.append(x)</code></td><td>מוסיפה את <code>x</code> כאיבר <b>אחד</b> בסוף</td></tr>
    <tr><td><code>a.pop()</code></td><td>מוציאה ומחזירה את האחרון; <code>a.pop(i)</code> את האיבר באינדקס <code>i</code></td></tr>
    <tr><td><code>a.insert(i, x)</code></td><td>מכניסה את <code>x</code> במקום <code>i</code> ודוחפת את השאר ימינה</td></tr>
    <tr><td><code>a.remove(x)</code></td><td>מוחקת את המופע <b>הראשון</b> של הערך <code>x</code></td></tr>
    <tr><td><code>a + b</code></td><td>שרשור: רשימה חדשה עם האיברים של שתיהן</td></tr></tbody></table>
    <pre><code>a = [10, 20, 30, 40]
print(a[0], a[-1], a[1:3])
a.append(50)
x = a.pop(0)
a.insert(1, 99)
print(x, a)</code></pre>
    <p>הפלט:</p><pre><code>10 40 [20, 30]
10 [20, 99, 30, 40, 50]</code></pre>
    <div class="lesson-rule">🔑 מתכון: כתבו את הרשימה עם האינדקסים מתחתיה, ועדכנו אותה שורה אחרי שורה.</div>
    <div class="lesson-trap">⚠️ <code>a.append([3, 4])</code> מוסיפה איבר <b>אחד</b> שהוא רשימה, ואילו <code>a + [3, 4]</code> מוסיפה שני איברים.</div>` },
  questions: [
    {"id": "C01-Q1", "question": "מה ידפיס הקוד הבא?\n```python\na = [4, 8, 15, 16, 23, 42]\nprint(a[2], a[-2], len(a))\n```", "options": [{"id": "a", "value": "`15 23 6`"}, {"id": "b", "value": "`15 16 6`"}, {"id": "c", "value": "`15 23 5`"}, {"id": "d", "value": "`8 16 6`"}], "correctId": "a", "explanation": "האינדקס מתחיל ב-0, לכן `a[2]` הוא האיבר השלישי, `15`. `a[-2]` הוא השני מהסוף, `23`. ברשימה 6 איברים. התשובות עם `8` או `16` סופרות מ-1 במקום מ-0, ו-`5` הוא האינדקס האחרון, לא האורך.", "recap": "האינדקס מתחיל ב-0; a[-1] הוא האחרון."},
    {"id": "C01-Q2", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\na = [5, 10, 15, 20, 25]\nb = a[1:4]\nprint(len(b))\n```", "answer": 3, "tol": 0, "explain": "החיתוך `a[1:4]` לוקח את האינדקסים 1, 2 ו-3 (בלי 4): `[10, 15, 20]`, שלושה איברים."}, "recap": "a[i:j] כולל את i ולא כולל את j."},
    {"id": "C01-Q3", "question": "מה ידפיס הקוד הבא?\n```python\na = [1, 2, 3]\nprint(a[3])\n```", "options": [{"id": "a", "value": "שגיאה: `TypeError`"}, {"id": "b", "value": "שגיאה: `IndexError`"}, {"id": "c", "value": "`None`"}, {"id": "d", "value": "`3`"}], "correctId": "b", "explanation": "ברשימה באורך 3 האינדקסים החוקיים הם 0, 1 ו-2. `a[3]` מחוץ לטווח ולכן נזרקת `IndexError`. פייתון לא מחזירה `None` ולא את האיבר האחרון.", "recap": "האינדקס האחרון הוא len(a) - 1."},
    {"id": "C01-Q4", "question": "מה ידפיס הקוד הבא?\n```python\na = [3, 1, 4]\na.append(1)\nx = a.pop()\na.insert(0, x + 5)\nprint(a)\n```", "options": [{"id": "a", "value": "`[3, 1, 4, 6]`"}, {"id": "b", "value": "`[6, 3, 1, 4]`"}, {"id": "c", "value": "`[6, 3, 1, 4, 1]`"}, {"id": "d", "value": "`[3, 6, 1, 4]`"}], "correctId": "b", "explanation": "`append(1)` מוסיפה 1 בסוף, ו-`pop()` מוציאה אותו שוב, כך ש-`x` הוא 1 והרשימה חוזרת ל-`[3, 1, 4]`. `insert(0, 6)` מכניסה 6 **בהתחלה**. מי שלא שם לב ש-`pop` מוציאה את האיבר מקבל רשימה עם חמישה איברים, ומי שמבלבל את `insert` עם `append` מקבל את 6 בסוף.", "recap": "pop מוציאה ומחזירה; insert(0, x) מכניסה בהתחלה."},
    {"id": "C01-Q5", "question": "מה ידפיס הקוד הבא?\n```python\na = [1, 2]\na.append([3])\nb = [1, 2] + [3]\nprint(len(a), len(b), a[2])\n```", "options": [{"id": "a", "value": "`4 3 [3]`"}, {"id": "b", "value": "`2 3 [3]`"}, {"id": "c", "value": "`3 3 3`"}, {"id": "d", "value": "`3 3 [3]`"}], "correctId": "d", "explanation": "`append([3])` מוסיפה איבר אחד, והאיבר הזה הוא הרשימה `[3]`. לכן `a` היא `[1, 2, [3]]`: באורך 3, ו-`a[2]` הוא `[3]` ולא המספר 3. השרשור `[1, 2] + [3]` נותן `[1, 2, 3]`, גם הוא באורך 3.", "recap": "append מוסיפה איבר אחד, גם אם הוא רשימה."},
    {"id": "C01-Q6", "question": "מה ידפיס הקוד הבא?\n```python\na = [10, 20, 30, 40, 50]\nb = a[-2:]\nb.append(60)\nprint(a[-1], b)\n```", "options": [{"id": "a", "value": "`50 [40, 50]`"}, {"id": "b", "value": "`50 [40, 50, 60]`"}, {"id": "c", "value": "`60 [40, 50, 60]`"}, {"id": "d", "value": "`50 [50, 60]`"}], "correctId": "b", "explanation": "`a[-2:]` הם שני האיברים האחרונים, `[40, 50]`, ברשימה **חדשה**. ה-`append` משנה רק את `b`, ולכן `a[-1]` נשאר `50`. מי שחושב שחיתוך מחזיר את אותה רשימה מקבל `60`.", "recap": "חיתוך יוצר רשימה חדשה."},
  ],
});
