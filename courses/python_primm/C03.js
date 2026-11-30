/* python_primm, level 3 - חשבון: / // % ** ושליליים. */
COURSE_LEVEL("python_primm", {
  id: "C03", order: 3, icon: "➗", title: "חשבון: / // % ** ושליליים",
  goal: "אחרי השלב הזה אפשר לחשב את / // % ** בפייתון, כולל מספרים שליליים וסדר פעולות.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <table><thead><tr><th>אופרטור</th><th>משמעות</th><th>דוגמה</th></tr></thead>
    <tbody><tr><td><code>/</code></td><td>חילוק, תמיד <code>float</code></td><td><code>7 / 2</code> = <code>3.5</code></td></tr>
    <tr><td><code>//</code></td><td>חילוק שלם: מעגל <b>כלפי מטה</b></td><td><code>7 // 2</code> = <code>3</code></td></tr>
    <tr><td><code>%</code></td><td>שארית</td><td><code>7 % 2</code> = <code>1</code></td></tr>
    <tr><td><code>**</code></td><td>חזקה</td><td><code>2 ** 3</code> = <code>8</code></td></tr></tbody></table>
    <h3>שליליים</h3>
    <p><code>//</code> מעגל כלפי מטה (לכיוון מינוס אינסוף), ולכן <code>-7 // 2</code> הוא <code>-4</code> ולא <code>-3</code>. השארית מקיימת תמיד <code>a == (a // b) * b + a % b</code>, ולכן <code>-7 % 2</code> הוא <code>1</code>.</p>
    <h3>סדר פעולות</h3>
    <p><code>**</code> קודם (ומימין לשמאל: <code>2 ** 3 ** 2</code> הוא <code>2 ** 9</code>), אחריו מינוס אונרי, אחריו <code>* / // %</code> משמאל לימין, ובסוף <code>+ -</code>.</p>
    <pre><code>print(-2 ** 2)       # -4: קודם 2 ** 2, אחר כך המינוס
print(10 - 4 / 2)    # 8.0</code></pre>
    <div class="lesson-ex">ספרות של מספר: <code>n % 10</code> היא ספרת האחדות, ו-<code>n // 10</code> מוחק אותה. לכן <code>n // 10 % 10</code> היא ספרת העשרות.</div>
    <div class="lesson-trap">⚠️ <code>-3 ** 2</code> הוא <code>-9</code>. כדי לקבל 9 כותבים <code>(-3) ** 2</code>.</div>` },
  questions: [
    {"id": "C03-Q1", "question": "מה ידפיס הקוד?\n```python\nprint(7 / 2, 7 // 2, 7 % 2)\n```", "options": [{"id": "a", "value": "`3.5 3.5 1`"}, {"id": "b", "value": "`3.5 3 3`"}, {"id": "c", "value": "`3.5 3 1`"}, {"id": "d", "value": "`3 3 1`"}], "correctId": "c", "explanation": "`/` הוא חילוק רגיל ונותן `3.5`; `//` הוא חילוק שלם, 3; `%` היא השארית, 1 (כי $7 = 3 \\cdot 2 + 1$).", "recap": "/ עשרוני, // שלם, % שארית."},
    {"id": "C03-Q2", "question": "מה ידפיס הקוד?\n```python\nprint(-9 // 4, -9 % 4)\n```", "options": [{"id": "a", "value": "`-2 1`"}, {"id": "b", "value": "`-3 3`"}, {"id": "c", "value": "`-3 -3`"}, {"id": "d", "value": "`-2 -1`"}], "correctId": "b", "explanation": "$-9 / 4 = -2.25$, ו-`//` מעגל **כלפי מטה** ל-`-3` (לא ל-`-2`). השארית מקיימת $(-3) \\cdot 4 + r = -9$, ולכן $r = 3$. התשובה `-2 -1` מעגלת כלפי אפס, כמו בשפות אחרות.", "recap": "// מעגל כלפי מטה; השארית עם סימן המחלק."},
    {"id": "C03-Q3", "question": "מה ידפיס הקוד?\n```python\nprint(-3 ** 2, (-3) ** 2)\n```", "options": [{"id": "a", "value": "`9 -9`"}, {"id": "b", "value": "`9 9`"}, {"id": "c", "value": "`-9 9`"}, {"id": "d", "value": "`-9 -9`"}], "correctId": "c", "explanation": "`**` חזק מהמינוס האונרי, ולכן `-3 ** 2` הוא $-(3^2) = -9$. בסוגריים `(-3) ** 2` הוא 9.", "recap": "** חזק ממינוס אונרי."},
    {"id": "C03-Q4", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\nn = 4827\nprint(n // 10 % 10)\n```", "answer": 2, "tol": 0, "explain": "`n // 10` הוא 482 (מוחק את ספרת האחדות), ו-`482 % 10` הוא 2: ספרת העשרות של 4827. `//` ו-`%` באותה רמה ומחושבים משמאל לימין."}, "recap": "n // 10 % 10 = ספרת העשרות."},
    {"id": "C03-Q5", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\nprint(1 + 2 * 3 ** 2 // 4)\n```", "answer": 5, "tol": 0, "explain": "קודם `3 ** 2` = 9. אחר כך משמאל לימין: `2 * 9` = 18, ו-`18 // 4` = 4. בסוף `1 + 4` = 5."}, "recap": "** ואז * // משמאל לימין ואז +."},
    {"id": "C03-Q6", "question": "מה ידפיס הקוד?\n```python\nprint(8 / 4, 8 // 4.0, 2 ** 3)\n```", "options": [{"id": "a", "value": "`2.0 2.0 6`"}, {"id": "b", "value": "`2.0 2.0 8`"}, {"id": "c", "value": "`2.0 2 8`"}, {"id": "d", "value": "`2 2 8`"}], "correctId": "b", "explanation": "`8 / 4` הוא `2.0` כי `/` תמיד `float`. `8 // 4.0` הוא `2.0` כי אחד האופרנדים `float`. `2 ** 3` הוא 8 (חזקה, לא כפל: `6` הוא $2 \\cdot 3$).", "recap": "/ תמיד float; // עם float נותן float."},
  ],
});
