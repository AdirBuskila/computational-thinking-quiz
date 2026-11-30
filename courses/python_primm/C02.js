/* python_primm, level 2 - טיפוסים ו-type(). */
COURSE_LEVEL("python_primm", {
  id: "C02", order: 2, icon: "🏷️", title: "טיפוסים ו-type()",
  goal: "אחרי השלב הזה אפשר לקבוע את הטיפוס של כל ערך וביטוי פשוט, ולחזות מה מדפיסה type().",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>לכל ערך בפייתון יש <b>טיפוס</b>. ארבעת הבסיסיים:</p>
    <table><thead><tr><th>טיפוס</th><th>דוגמאות</th></tr></thead>
    <tbody><tr><td><code>int</code> (שלם)</td><td><code>7</code>, <code>-3</code>, <code>0</code></td></tr>
    <tr><td><code>float</code> (עשרוני)</td><td><code>3.0</code>, <code>2.5</code></td></tr>
    <tr><td><code>str</code> (מחרוזת)</td><td><code>"7"</code>, <code>'abc'</code></td></tr>
    <tr><td><code>bool</code> (אמת)</td><td><code>True</code>, <code>False</code></td></tr></tbody></table>
    <p><code>type(x)</code> מחזירה את הטיפוס, ו-<code>print</code> מציגה אותו כך: <code>&lt;class 'int'&gt;</code>.</p>
    <pre><code>print(type(7), type("7"))   # &lt;class 'int'&gt; &lt;class 'str'&gt;
print(type(4 / 2), 4 / 2)    # &lt;class 'float'&gt; 2.0
print(type(3 &gt; 2))          # &lt;class 'bool'&gt;</code></pre>
    <div class="lesson-rule">🔑 <code>/</code> נותן תמיד <code>float</code>, גם כשהחלוקה שלמה. פעולה בין <code>int</code> ל-<code>float</code> נותנת <code>float</code>. השוואה נותנת <code>bool</code>.</div>
    <div class="lesson-rule">🔑 <code>//</code> הוא חילוק שלם (מעגל כלפי מטה): <code>7 // 2</code> הוא <code>3</code>. גם הוא נותן <code>float</code> אם אחד הצדדים <code>float</code>: <code>7 // 2.0</code> הוא <code>3.0</code>. נרחיב עליו ברמה הבאה.</div>
    <div class="lesson-trap">⚠️ <code>"7"</code> עם מרכאות היא מחרוזת, לא מספר. הטיפוס נקבע לפי הערך, לא לפי מה שהוא "נראה".</div>` },
  questions: [
    {"id": "C02-Q1", "question": "מה ידפיס הקוד?\n```python\nprint(type(3.0))\n```", "options": [{"id": "a", "value": "`3.0`"}, {"id": "b", "value": "`float`"}, {"id": "c", "value": "`<class 'float'>`"}, {"id": "d", "value": "`<class 'int'>`"}], "correctId": "c", "explanation": "`3.0` נכתב עם נקודה עשרונית, ולכן הוא `float` גם אם ערכו שלם. `print` מציגה טיפוס בצורה `<class 'float'>`, לא רק את השם.", "recap": "נקודה עשרונית = float."},
    {"id": "C02-Q2", "question": "מה ידפיס הקוד?\n```python\nprint(type(\"7\"), type(7))\n```", "options": [{"id": "a", "value": "`<class 'str'> <class 'str'>`"}, {"id": "b", "value": "`<class 'int'> <class 'int'>`"}, {"id": "c", "value": "`<class 'str'> <class 'int'>`"}, {"id": "d", "value": "`<class 'int'> <class 'str'>`"}], "correctId": "c", "explanation": "`\"7\"` במרכאות היא מחרוזת (`str`), ו-`7` בלי מרכאות הוא שלם (`int`). המרכאות קובעות את הטיפוס, לא התוכן.", "recap": "מרכאות = str."},
    {"id": "C02-Q3", "question": "מה ידפיס הקוד?\n```python\nprint(type(4 / 2), 4 / 2)\n```", "options": [{"id": "a", "value": "`<class 'int'> 2.0`"}, {"id": "b", "value": "`<class 'float'> 2.0`"}, {"id": "c", "value": "`<class 'float'> 2`"}, {"id": "d", "value": "`<class 'int'> 2`"}], "correctId": "b", "explanation": "`/` נותן תמיד `float`, גם כשהחלוקה יוצאת שלמה, ולכן הערך הוא `2.0` והטיפוס `float`. `2` שלם היה יוצא מ-`//`.", "recap": "/ תמיד float."},
    {"id": "C02-Q4", "question": "מה ידפיס הקוד?\n```python\nx = 5 > 3\nprint(x, type(x))\n```", "options": [{"id": "a", "value": "`1 <class 'bool'>`"}, {"id": "b", "value": "`True <class 'str'>`"}, {"id": "c", "value": "`5 <class 'int'>`"}, {"id": "d", "value": "`True <class 'bool'>`"}], "correctId": "d", "explanation": "`5 > 3` היא השוואה, והתוצאה ערך אמת `True` מטיפוס `bool`. `print` מציגה `True`, לא 1, ו-`x` לא מקבל את 5.", "recap": "השוואה = bool."},
    {"id": "C02-Q5", "step": {"type": "choice", "prompt": "מה הטיפוס של `x` בסוף?\n```python\nx = 7\nx = x / 7\n```", "options": [{"id": "a", "value": "`float`"}, {"id": "b", "value": "`int`"}, {"id": "c", "value": "`bool`"}, {"id": "d", "value": "`str`"}], "correctId": "a", "explain": "`7 / 7` הוא `1.0`: חילוק `/` נותן `float` תמיד. ההשמה מחליפה את הערך הקודם, ולכן גם הטיפוס של `x` מתחלף מ-`int` ל-`float`."}, "recap": "משתנה מקבל את הטיפוס של הערך האחרון."},
    {"id": "C02-Q6", "question": "מה ידפיס הקוד?\n```python\nprint(3 + 2.0, 7 // 2.0)\n```", "options": [{"id": "a", "value": "`5.0 3`"}, {"id": "b", "value": "`5.0 3.0`"}, {"id": "c", "value": "`5 3`"}, {"id": "d", "value": "`5.0 3.5`"}], "correctId": "b", "explanation": "פעולה בין `int` ל-`float` נותנת `float`: `3 + 2.0` הוא `5.0`. גם `//` עם `float` מחזיר `float`: `7 // 2.0` הוא `3.0` (חילוק שלם, אבל בטיפוס `float`). `3.5` היה יוצא מ-`/`.", "recap": "int עם float = float, גם ב-//."},
  ],
});
