/* recursion, level 2 - מעקב אחרי ערכים מוחזרים */
COURSE_LEVEL("recursion", {
  id: "C02", order: 2, icon: "🔙", title: "מעקב אחרי ערכים מוחזרים",
  goal: "אחרי השלב הזה אפשר לחשב ערך מוחזר של עצרת, סכום ספרות וחזקה רקורסיביים בעזרת טבלת קריאות.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>הקריאות יורדות עד מקרה הבסיס, והערכים <b>מחושבים בדרך חזרה</b>: כל קריאה מחכה לתשובה של הקריאה שמתחתיה, ורק אז משלימה את החישוב שלה.</p>
    <p>שלוש תבניות נפוצות:</p>
    <ul><li>עצרת: <code>n * fact(n - 1)</code>, בסיס <code>fact(0) = 1</code>.</li>
    <li>סכום ספרות: <code>n % 10 + ds(n // 10)</code> (הספרה האחרונה ועוד סכום השאר), בסיס: מספר חד-ספרתי.</li>
    <li>חזקה: <code>b * power(b, e - 1)</code>, בסיס <code>power(b, 0) = 1</code>.</li></ul>
    <pre><code>def ds(n):
    if n &lt; 10:
        return n
    return n % 10 + ds(n // 10)

print(ds(482))</code></pre>
    <p>הפלט:</p><pre><code>14</code></pre>
    <table><thead><tr><th>קריאה</th><th>מחכה ל-</th><th>מחזירה</th></tr></thead>
    <tbody><tr><td><code>ds(4)</code></td><td>(בסיס)</td><td>4</td></tr>
    <tr><td><code>ds(48)</code></td><td><code>8 + ds(4)</code></td><td>12</td></tr>
    <tr><td><code>ds(482)</code></td><td><code>2 + ds(48)</code></td><td>14</td></tr></tbody></table>
    <div class="lesson-rule">🔑 מתכון: טבלה. בעמודה אחת הקריאות מלמעלה למטה; מלאו את עמודת "מחזירה" מלמטה (הבסיס) למעלה.</div>
    <div class="lesson-trap">⚠️ <code>n % 10</code> היא הספרה האחרונה, ו-<code>n // 10</code> הוא המספר בלי הספרה האחרונה.</div>` },
  questions: [
    {"id": "C02-Q1", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ndef fact(n):\n    if n == 0:\n        return 1\n    return n * fact(n - 1)\n\nprint(fact(5))\n```", "answer": 120, "tol": 0, "explain": "$5\\cdot 4\\cdot 3\\cdot 2\\cdot 1\\cdot 1=120$. מקרה הבסיס מחזיר 1 ולא 0, אחרת כל המכפלה הייתה 0."}, "recap": "עצרת: בסיס 1, צעד n * fact(n - 1)."},
    {"id": "C02-Q2", "question": "מה ידפיס הקוד הבא?\n```python\ndef dp(n):\n    if n < 10:\n        return n\n    return (n % 10) * dp(n // 10)\n\nprint(dp(2341))\n```", "options": [{"id": "a", "value": "`1`"}, {"id": "b", "value": "`10`"}, {"id": "c", "value": "`24`"}, {"id": "d", "value": "`2341`"}], "correctId": "c", "explanation": "זו מכפלת הספרות: `dp(2)` מחזירה 2, `dp(23)` מחזירה $3\\cdot 2=6$, `dp(234)` מחזירה $4\\cdot 6=24$, ו-`dp(2341)` מחזירה $1\\cdot 24=24$. `10` הוא סכום הספרות, לא המכפלה.", "recap": "n % 10 היא הספרה האחרונה; n // 10 היא השאר."},
    {"id": "C02-Q3", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ndef power(b, e):\n    if e == 0:\n        return 1\n    return b * power(b, e - 1)\n\nprint(power(3, 4))\n```", "answer": 81, "tol": 0, "explain": "`power(3, 0)` מחזירה 1, ובדרך חזרה כופלים ב-3 ארבע פעמים: $3^4=81$."}, "recap": "חזקה: e קריאות עם צעד, ובסיס 1."},
    {"id": "C02-Q4", "question": "מה ידפיס הקוד הבא?\n```python\ndef g(n):\n    if n == 1:\n        return 1\n    return g(n - 1) * 2 + 1\n\nprint(g(4))\n```", "options": [{"id": "a", "value": "`9`"}, {"id": "b", "value": "`16`"}, {"id": "c", "value": "`8`"}, {"id": "d", "value": "`15`"}], "correctId": "d", "explanation": "מהבסיס למעלה: `g(1)=1`, `g(2)=1*2+1=3`, `g(3)=3*2+1=7`, `g(4)=7*2+1=15`. `8` ו-`16` הם חזקות של 2 שמתעלמות מה-`+1` בכל שלב.", "recap": "ממלאים את הטבלה מהבסיס למעלה."},
    {"id": "C02-Q5", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ndef count7(n):\n    if n == 0:\n        return 0\n    if n % 10 == 7:\n        return 1 + count7(n // 10)\n    return count7(n // 10)\n\nprint(count7(77170))\n```", "answer": 3, "tol": 0, "explain": "בודקים את הספרות מהסוף: 0 (לא), 7 (כן), 1 (לא), 7 (כן), 7 (כן). שלוש ספרות 7."}, "recap": "ספירה ברקורסיה: 1 + ... רק כשהתנאי מתקיים."},
  ],
});
