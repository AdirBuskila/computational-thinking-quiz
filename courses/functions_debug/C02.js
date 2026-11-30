/* functions_debug, level 2 - return vs print, None */
COURSE_LEVEL("functions_debug", {
  id: "C02", order: 2, icon: "🖨️", title: "return מול print, ו-None", goal: "אחרי השלב הזה אפשר להבדיל בין פונקציה שמדפיסה לפונקציה שמחזירה, ולזהות מתי מקבלים None.",
  source: "ai-verified",
  lesson: { html: String.raw`    <p><code>print</code> ו-<code>return</code> נראים דומים אבל עושים דברים שונים:</p>
    <table><thead><tr><th></th><th>מה זה עושה</th></tr></thead>
    <tbody><tr><td><code>print(v)</code></td><td>מציג את <code>v</code> על המסך. הקוד שקרא לא מקבל ממנו כלום.</td></tr>
    <tr><td><code>return v</code></td><td>מחזיר את <code>v</code> לקוד שקרא, שיכול לחשב איתו. לא מדפיס כלום.</td></tr></tbody></table>
    <p>פונקציה שמסתיימת בלי <code>return</code>, או עם <code>return</code> בלי ערך, מחזירה את הערך המיוחד <code>None</code>. חישוב עם <code>None</code> (למשל <code>None + 1</code>) זורק <code>TypeError</code>.</p>
    <pre><code>def show(x):
    print(x * 2)

r = show(5)    # prints 10
print(r)       # None</code></pre>
    <div class="lesson-rule">🔑 מתכון: עוקבים אחרי שני דברים נפרדים בכל קריאה: מה הודפס בזמן שהיא רצה, ומה היא החזירה. מה שהוחזר הוא מה שהקריאה שווה.</div>
    <div class="lesson-ex">דוגמה: ב-<code>print(f(f(1)))</code> הקריאה הפנימית רצה קודם, ואז החיצונית, ורק בסוף ה-<code>print</code> החיצוני מדפיס את הערך שהוחזר.</div>
    <div class="lesson-trap">⚠️ פונקציה שאמורה לחשב ערך כמעט תמיד צריכה <code>return</code>. <code>print</code> בתוכה נראה נכון על המסך, אבל אי אפשר להמשיך לחשב עם התוצאה.</div>` },
  questions: [
    {"id": "C02-Q1", "question": "מה ידפיס הקוד הבא?\n```python\ndef show(x):\n    print(x + 1)\n\nr = show(3)\nprint(r)\n```", "options": [{"id": "a", "value": "`None`"}, {"id": "b", "value": "`4`"}, {"id": "c", "value": "`4`\n`None`"}, {"id": "d", "value": "`4`\n`4`"}], "correctId": "c", "explanation": "הקריאה `show(3)` מדפיסה 4, אבל אין בה `return`, ולכן היא מחזירה `None` ו-`r` הוא `None`. ה-`print(r)` מדפיס `None`. שתי שורות פלט.", "recap": "פונקציה בלי return מחזירה None."},
    {"id": "C02-Q2", "question": "מה ידפיס הקוד הבא?\n```python\ndef add(a, b):\n    s = a + b\n\nprint(add(2, 3) * 2)\n```", "options": [{"id": "a", "value": "`None`"}, {"id": "b", "value": "`10`"}, {"id": "c", "value": "שגיאה: `TypeError`"}, {"id": "d", "value": "(אין פלט)"}], "correctId": "c", "explanation": "`add` מחשבת `s` אבל לא מחזירה אותו, ולכן הקריאה שווה `None`. `None * 2` זורק `TypeError` לפני שמשהו מודפס. `s` הוא משתנה מקומי ולא יוצא מהפונקציה.", "recap": "חישוב עם None זורק TypeError."},
    {"id": "C02-Q3", "question": "מה ידפיס הקוד הבא?\n```python\ndef check(n):\n    if n < 0:\n        return\n    return n * 2\n\nprint(check(-1), check(3))\n```", "options": [{"id": "a", "value": "`6`"}, {"id": "b", "value": "`None 6`"}, {"id": "c", "value": "`-1 6`"}, {"id": "d", "value": "`0 6`"}], "correctId": "b", "explanation": "עבור `-1` מתבצע `return` בלי ערך, והפונקציה מחזירה `None`. עבור 3 מוחזר 6. `print` עם שני ערכים מדפיס את שניהם, גם כשאחד מהם `None`.", "recap": "return בלי ערך מחזיר None."},
    {"id": "C02-Q4", "question": "מה ידפיס הקוד הבא?\n```python\ndef f(x):\n    print(\"f\", x)\n    return x + 1\n\nprint(f(f(1)))\n```", "options": [{"id": "a", "value": "`f 1`\n`f 2`\n`None`"}, {"id": "b", "value": "`f 2`\n`f 1`\n`3`"}, {"id": "c", "value": "`f 1`\n`3`"}, {"id": "d", "value": "`f 1`\n`f 2`\n`3`"}], "correctId": "d", "explanation": "הקריאה הפנימית `f(1)` רצה קודם: מדפיסה `f 1` ומחזירה 2. אחר כך `f(2)` מדפיסה `f 2` ומחזירה 3, וה-`print` החיצוני מדפיס 3. `f` מחזירה ערך, ולכן לא `None`.", "recap": "קריאה פנימית רצה לפני החיצונית."},
    {"id": "C02-Q5", "step": {"type": "fillblank", "prompt": "השלימו את גוף הפונקציה כך שבסוף `total` יהיה 25.", "lines": ["def square(x):", "___", "total = square(3) + square(4)"], "blankIndex": 1, "options": [{"id": "a", "value": "    return x * x"}, {"id": "b", "value": "    print(x * x)"}, {"id": "c", "value": "    x * x"}, {"id": "d", "value": "    x = x * x"}], "correctId": "a", "code": true, "explain": "רק `return` מחזיר את הערך לקוד שקרא. בשלוש האפשרויות האחרות הפונקציה מחזירה `None`, ו-`None + None` זורק `TypeError`: `print` מציג בלבד, וחישוב או השמה בתוך הפונקציה לא יוצאים ממנה."}, "recap": "רק return מעביר ערך החוצה."},
  ],
});
