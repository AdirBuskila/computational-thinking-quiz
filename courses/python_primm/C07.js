/* python_primm, level 7 - PRIMM: מעקב מלא אחר תוכנית. */
COURSE_LEVEL("python_primm", {
  id: "C07", order: 7, icon: "🔍", title: "PRIMM: מעקב מלא אחר תוכנית",
  goal: "אחרי השלב הזה אפשר לבנות טבלת מעקב לתוכנית קצרה עם קלט, חשבון והדפסה, ולמצוא בה באג.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p><b>PRIMM</b>: <b>P</b>redict (חזו), <b>R</b>un (הריצו), <b>I</b>nvestigate (חקרו), <b>M</b>odify (שנו), <b>M</b>ake (צרו). במבחן עושים את החיזוי ביד, עם <b>טבלת מעקב</b>.</p>
    <h3>מתכון</h3>
    <ul>
      <li>עמודה לכל משתנה, שורה לכל פקודה.</li>
      <li>בכל השמה מחשבים את הצד הימני עם הערכים <b>הנוכחיים</b>, ורושמים את הערך החדש.</li>
      <li>רושמים גם את <b>הטיפוס</b> כשיש <code>input()</code> או המרה: <code>"7"</code> ו-<code>7</code> מתנהגים אחרת.</li>
      <li>ב-<code>print</code> מפעילים <code>sep</code> ו-<code>end</code>.</li>
    </ul>
    <table><thead><tr><th>שורה</th><th>קוד</th><th>t</th><th>h</th><th>m</th></tr></thead>
    <tbody><tr><td>1</td><td><code>t = 3725</code></td><td>3725</td><td></td><td></td></tr>
    <tr><td>2</td><td><code>h = t // 3600</code></td><td>3725</td><td>1</td><td></td></tr>
    <tr><td>3</td><td><code>t = t % 3600</code></td><td>125</td><td>1</td><td></td></tr>
    <tr><td>4</td><td><code>m = t // 60</code></td><td>125</td><td>1</td><td>2</td></tr></tbody></table>
    <div class="lesson-ex">דוגמה: אחרי ארבע השורות <code>print(h, m, t % 60)</code> מדפיסה <code>1 2 5</code>.</div>
    <div class="lesson-rule">🔑 משתנה שמשנה ערך באמצע: כל שורה אחרי השינוי רואה את הערך החדש.</div>` },
  questions: [
    {"id": "C07-Q1", "question": "מה ידפיס הקוד?\n```python\nx = 7\ny = x // 2\nx = x - y\ny = y * x\nprint(x, y)\n```", "options": [{"id": "a", "value": "`3.5 12`"}, {"id": "b", "value": "`4 21`"}, {"id": "c", "value": "`4 3`"}, {"id": "d", "value": "`4 12`"}], "correctId": "d", "explanation": "מעקב: `y = 7 // 2` = 3; `x = 7 - 3` = 4; `y = 3 * 4` = 12 (עם `x` החדש). התשובה `4 21` משתמשת ב-`x` הישן (7), ו-`3.5` היה יוצא מ-`/`.", "recap": "כל שורה משתמשת בערכים הנוכחיים."},
    {"id": "C07-Q2", "step": {"type": "numeric", "prompt": "מה ערכו של `b` בסוף התוכנית?\n```python\na = 5\nb = a * 2\na = b - a\nb = b + a\n```", "answer": 15, "tol": 0, "explain": "מעקב: `b = 10`; `a = 10 - 5 = 5`; `b = 10 + 5 = 15`."}, "recap": "טבלת מעקב: שורה לכל פקודה."},
    {"id": "C07-Q3", "question": "הקלט מהמשתמש (שורה אחרי שורה): `125`\nמה ידפיס הקוד?\n```python\ns = int(input())\nm = s // 60\ns = s % 60\nprint(f\"{m}:{s}\")\n```", "options": [{"id": "a", "value": "`2:05`"}, {"id": "b", "value": "`2.08:5`"}, {"id": "c", "value": "`2:125`"}, {"id": "d", "value": "`2:5`"}], "correctId": "d", "explanation": "`s` הוא 125. `m = 125 // 60` = 2, ואחר כך `s = 125 % 60` = 5. ה-f-string מדפיסה את המספר כמו שהוא, בלי אפס מוביל: `2:5`. `2:125` שוכח ש-`s` השתנה בשורה 3.", "recap": "אחרי s = s % 60 הערך הישן אבד."},
    {"id": "C07-Q4", "step": {"type": "findbug", "prompt": "התוכנית אמורה להדפיס את הממוצע של שני המספרים (`7.5`). באיזו שורה הבאג?", "code": true, "lines": ["a = int(\"6\")", "b = int(\"9\")", "avg = a + b / 2", "print(avg)"], "bugIndex": 2, "explain": "`/` חזק מ-`+`, ולכן בשורה 3 מחושב $6 + 4.5 = 10.5$. צריך סוגריים: `(a + b) / 2`. ההמרות בשורות 1-2 תקינות."}, "recap": "ממוצע: (a + b) / 2, עם סוגריים."},
    {"id": "C07-Q5", "step": {"type": "order", "prompt": "סדרו את השורות כך שהתוכנית תדפיס את ספרת האחדות ואת ספרת העשרות של 4827 (`7 2`).", "lines": ["n = 4827", "last = n % 10", "n = n // 10", "second = n % 10", "print(last, second)"], "explain": "`last` חייב להיקבע **לפני** ש-`n` מאבד את ספרת האחדות, ו-`second` רק **אחרי** `n = n // 10`. בסדר אחר אחת הספרות יוצאת שגויה.", "code": true}, "recap": "מסדרים לפי מה שכל שורה צריכה."},
    {"id": "C07-Q6", "question": "מה ידפיס הקוד?\n```python\na = \"3\"\nb = int(a) * 2\na = a * b\nprint(a, len(a), b)\n```", "options": [{"id": "a", "value": "`33 2 6`"}, {"id": "b", "value": "`333333 6 18`"}, {"id": "c", "value": "`18 2 6`"}, {"id": "d", "value": "`333333 6 6`"}], "correctId": "d", "explanation": "`b = 3 * 2` = 6 (מספר). `a` נשאר מחרוזת, ולכן `a * b` חוזר על `\"3\"` שש פעמים: `333333`, באורך 6. התשובה `18` מניחה ש-`a` מספר.", "recap": "מחרוזת כפול מספר חוזרת; עוקבים גם אחרי טיפוס."},
  ],
});
