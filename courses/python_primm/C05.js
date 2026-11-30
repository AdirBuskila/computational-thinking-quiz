/* python_primm, level 5 - input() מחזירה מחרוזת, והמרות. */
COURSE_LEVEL("python_primm", {
  id: "C05", order: 5, icon: "⌨️", title: "input() מחזירה מחרוזת, והמרות",
  goal: "אחרי השלב הזה אפשר לחזות מה קורה לקלט מ-input(), להמיר אותו נכון ולזהות המרה שנכשלת.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p><code>input()</code> קוראת שורה אחת מהמשתמש ומחזירה <b>תמיד מחרוזת</b>, גם אם הוקלד מספר.</p>
    <pre><code>x = input()        # המשתמש הקליד 7
print(x * 2)       # 77   (מחרוזת כפול 2)
n = int(input())   # המשתמש הקליד 7
print(n * 2)       # 14</code></pre>
    <h3>המרות</h3>
    <table><thead><tr><th>ביטוי</th><th>תוצאה</th></tr></thead>
    <tbody><tr><td><code>int("12")</code></td><td><code>12</code></td></tr>
    <tr><td><code>int(3.9)</code></td><td><code>3</code> (חותך, לא מעגל)</td></tr>
    <tr><td><code>float("2.5")</code></td><td><code>2.5</code></td></tr>
    <tr><td><code>str(4) + "1"</code></td><td><code>"41"</code></td></tr>
    <tr><td><code>int("3.5")</code></td><td><code>ValueError</code></td></tr>
    <tr><td><code>"5" + 5</code></td><td><code>TypeError</code></td></tr></tbody></table>
    <div class="lesson-rule">🔑 <code>ValueError</code>: הטיפוס נכון אבל הערך לא ניתן להמרה (<code>int("abc")</code>, <code>int("3.5")</code>). <code>TypeError</code>: פעולה בין טיפוסים שלא מתאימים (<code>"5" + 5</code>).</div>
    <div class="lesson-trap">⚠️ <code>int</code> של מחרוזת עם נקודה עשרונית נכשל. ממירים קודם ל-<code>float</code>: <code>int(float("3.5"))</code> הוא 3.</div>` },
  questions: [
    {"id": "C05-Q1", "question": "הקלט מהמשתמש (שורה אחרי שורה): `4`\nמה ידפיס הקוד?\n```python\nx = input()\nprint(x * 2)\n```", "options": [{"id": "a", "value": "`4 4`"}, {"id": "b", "value": "שגיאה: `TypeError`"}, {"id": "c", "value": "`8`"}, {"id": "d", "value": "`44`"}], "correctId": "d", "explanation": "`input()` מחזירה את המחרוזת `\"4\"`, ומחרוזת כפול 2 חוזרת פעמיים: `44`. כדי לקבל 8 צריך `int(input())`. אין שגיאה: מחרוזת כפול מספר שלם היא פעולה חוקית.", "recap": "input() מחזירה מחרוזת."},
    {"id": "C05-Q2", "question": "הקלט מהמשתמש (שורה אחרי שורה): `4`\nמה ידפיס הקוד?\n```python\nx = int(input())\nprint(x * 2)\n```", "options": [{"id": "a", "value": "`4`"}, {"id": "b", "value": "שגיאה: `ValueError`"}, {"id": "c", "value": "`44`"}, {"id": "d", "value": "`8`"}], "correctId": "d", "explanation": "`int` ממירה את `\"4\"` למספר 4, ולכן `x * 2` הוא 8. `44` היה יוצא בלי ההמרה.", "recap": "int(input()) נותן מספר."},
    {"id": "C05-Q3", "question": "מה ידפיס הקוד?\n```python\nprint(float(\"2.5\") + 1, int(2.9))\n```", "options": [{"id": "a", "value": "`3.5 3`"}, {"id": "b", "value": "שגיאה: `ValueError`"}, {"id": "c", "value": "`3.5 2`"}, {"id": "d", "value": "`2.51 2`"}], "correctId": "c", "explanation": "`float(\"2.5\")` הוא 2.5, ועוד 1 זה 3.5. `int(2.9)` **חותך** את החלק העשרוני ונותן 2, לא מעגל ל-3. ההמרה של מחרוזת ל-`float` חוקית, ולכן אין שגיאה.", "recap": "int של float חותך."},
    {"id": "C05-Q4", "question": "מה ידפיס הקוד?\n```python\nprint(int(\"2.5\"))\n```", "options": [{"id": "a", "value": "`3`"}, {"id": "b", "value": "שגיאה: `ValueError`"}, {"id": "c", "value": "שגיאה: `TypeError`"}, {"id": "d", "value": "`2`"}], "correctId": "b", "explanation": "`int` של מחרוזת מקבל רק ספרות של מספר שלם, ו-`\"2.5\"` מכיל נקודה, ולכן נזרקת `ValueError`. הטיפוס (`str`) מותר ל-`int`, ולכן זו לא `TypeError`. כדי לקבל 2: `int(float(\"2.5\"))`.", "recap": "int(\"2.5\") הוא ValueError."},
    {"id": "C05-Q5", "step": {"type": "fillblank", "prompt": "המשתנה `text` מכיל מחרוזת שהגיעה מ-`input()`. השלימו את השורה כך שיודפס `13`.", "code": true, "lines": ["text = \"12\"", "n = ___", "print(n + 1)"], "blankIndex": 1, "options": [{"id": "a", "value": "n = text"}, {"id": "b", "value": "n = float(text)"}, {"id": "c", "value": "n = int(text)"}, {"id": "d", "value": "n = str(text)"}], "correctId": "c", "explain": "רק `int(text)` הופך את `\"12\"` למספר שלם, ו-`n + 1` מדפיס 13. `text` ו-`str(text)` נשארים מחרוזת, ו-`n + 1` זורק `TypeError`. `float(text)` מדפיס `13.0`."}, "recap": "מחרוזת ממירים ב-int לפני חשבון."},
    {"id": "C05-Q6", "question": "הקלט מהמשתמש (שורה אחרי שורה): `3`, `4`\nמה ידפיס הקוד?\n```python\na = input()\nb = input()\nprint(a + b, int(a) + int(b))\n```", "options": [{"id": "a", "value": "`7 7`"}, {"id": "b", "value": "`34 7`"}, {"id": "c", "value": "`34 34`"}, {"id": "d", "value": "`7 34`"}], "correctId": "b", "explanation": "`a` ו-`b` הן המחרוזות `\"3\"` ו-`\"4\"`, ולכן `a + b` משרשר ל-`34`. אחרי `int` הן מספרים, והחיבור נותן 7.", "recap": "שתי מחרוזות מ-input() משורשרות."},
  ],
});
