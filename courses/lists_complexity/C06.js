/* lists_complexity, level 6 - מיון: המצב אחרי k מעברים */
COURSE_LEVEL("lists_complexity", {
  id: "C06", order: 6, icon: "🫧", title: "מיון: המצב אחרי k מעברים",
  goal: "אחרי השלב הזה אפשר לכתוב את הרשימה אחרי מעבר אחד או שניים של מיון בועות ומיון בחירה, ולהבדיל בין sorted ל-sort.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p><b>מיון בועות:</b> במעבר אחד משווים כל זוג שכנים משמאל לימין ומחליפים אם הם בסדר הפוך. בסוף המעבר הגדול ביותר "מבעבע" לסוף. מיון מלא: $n-1$ מעברים, $O(n^2)$.</p>
    <pre><code>lst = [4, 2, 5, 1]
for j in range(len(lst) - 1):
    if lst[j] &gt; lst[j + 1]:
        lst[j], lst[j + 1] = lst[j + 1], lst[j]
print(lst)</code></pre>
    <p>הפלט:</p><pre><code>[2, 4, 1, 5]</code></pre>
    <p><b>מיון בחירה:</b> במעבר <code>i</code> מוצאים את הקטן ביותר מאינדקס <code>i</code> והלאה, ומחליפים אותו עם האיבר במקום <code>i</code>. אחרי $k$ מעברים $k$ האיברים הראשונים במקומם הסופי. גם הוא $O(n^2)$.</p>
    <pre><code>lst = [3, 8, 1, 6]
for i in range(1):
    m = i
    for j in range(i + 1, len(lst)):
        if lst[j] &lt; lst[m]:
            m = j
    lst[i], lst[m] = lst[m], lst[i]
print(lst)</code></pre>
    <p>הפלט:</p><pre><code>[1, 8, 3, 6]</code></pre>
    <p><code>sorted(a)</code> מחזירה <b>רשימה חדשה</b> ממוינת ולא משנה את <code>a</code>. <code>a.sort()</code> ממיינת <b>במקום</b> ומחזירה <code>None</code>. שתיהן $O(n\log n)$.</p>
    <div class="lesson-rule">🔑 מתכון: כתבו את הרשימה מחדש אחרי <b>כל</b> החלפה, ולא רק בסוף המעבר.</div>
    <div class="lesson-trap">⚠️ <code>a = a.sort()</code> הורסת את הרשימה: <code>a</code> מקבל <code>None</code>.</div>` },
  questions: [
    {"id": "C06-Q1", "question": "מה ידפיס הקוד הבא?\n```python\nlst = [6, 3, 8, 2, 7]\nfor j in range(len(lst) - 1):\n    if lst[j] > lst[j + 1]:\n        lst[j], lst[j + 1] = lst[j + 1], lst[j]\nprint(lst)\n```", "options": [{"id": "a", "value": "`[2, 3, 6, 7, 8]`"}, {"id": "b", "value": "`[3, 2, 6, 7, 8]`"}, {"id": "c", "value": "`[3, 6, 2, 7, 8]`"}, {"id": "d", "value": "`[3, 6, 2, 8, 7]`"}], "correctId": "c", "explanation": "6 ו-3 מתחלפים: `[3, 6, 8, 2, 7]`. 6 ו-8 בסדר. 8 ו-2 מתחלפים: `[3, 6, 2, 8, 7]`. 8 ו-7 מתחלפים: `[3, 6, 2, 7, 8]`. מעבר אחד שם רק את הגדול בסוף; הרשימה עדיין לא ממוינת.", "recap": "מעבר בועות אחד: הגדול מגיע לסוף."},
    {"id": "C06-Q2", "question": "מה ידפיס הקוד הבא?\n```python\nlst = [7, 5, 9, 1, 4]\nfor i in range(2):\n    m = i\n    for j in range(i + 1, len(lst)):\n        if lst[j] < lst[m]:\n            m = j\n    lst[i], lst[m] = lst[m], lst[i]\nprint(lst)\n```", "options": [{"id": "a", "value": "`[1, 4, 9, 5, 7]`"}, {"id": "b", "value": "`[1, 4, 5, 7, 9]`"}, {"id": "c", "value": "`[1, 5, 9, 7, 4]`"}, {"id": "d", "value": "`[1, 4, 9, 7, 5]`"}], "correctId": "d", "explanation": "מעבר 1: הקטן ביותר הוא 1 (אינדקס 3), והוא מתחלף עם 7: `[1, 5, 9, 7, 4]`. מעבר 2: הקטן ביותר מאינדקס 1 הוא 4 (אינדקס 4), והוא מתחלף עם 5: `[1, 4, 9, 7, 5]`. שאר האיברים נשארים כפי שההחלפות השאירו אותם.", "recap": "מיון בחירה: k מעברים מקבעים k איברים ראשונים."},
    {"id": "C06-Q3", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\nlst = [4, 3, 1, 2]\nswaps = 0\nfor i in range(len(lst) - 1):\n    for j in range(len(lst) - 1 - i):\n        if lst[j] > lst[j + 1]:\n            lst[j], lst[j + 1] = lst[j + 1], lst[j]\n            swaps += 1\nprint(swaps)\n```", "answer": 5, "tol": 0, "explain": "מעבר 1: `[3, 4, 1, 2]`, `[3, 1, 4, 2]`, `[3, 1, 2, 4]` (3 החלפות). מעבר 2: `[1, 3, 2, 4]`, `[1, 2, 3, 4]` (2 החלפות). מעבר 3: אין החלפות. סך הכול 5."}, "recap": "סופרים החלפות מעבר אחרי מעבר."},
    {"id": "C06-Q4", "question": "מה ידפיס הקוד הבא?\n```python\na = [3, 1, 2]\nb = sorted(a)\na.append(0)\nc = a.sort()\nprint(a, b, c)\n```", "options": [{"id": "a", "value": "`[0, 1, 2, 3] [1, 2, 3] [0, 1, 2, 3]`"}, {"id": "b", "value": "`[0, 1, 2, 3] [0, 1, 2, 3] None`"}, {"id": "c", "value": "`[3, 1, 2, 0] [1, 2, 3] None`"}, {"id": "d", "value": "`[0, 1, 2, 3] [1, 2, 3] None`"}], "correctId": "d", "explanation": "`sorted(a)` יצרה רשימה חדשה `[1, 2, 3]` לפני ה-`append`, ולכן `b` לא כוללת את 0. `a.sort()` ממיינת את `a` במקום ומחזירה `None`, ולכן `c` הוא `None`.", "recap": "sorted מחזירה חדשה; sort ממיינת במקום ומחזירה None."},
    {"id": "C06-Q5", "question": "מהי סיבוכיות זמן הריצה של מיון בועות, כאשר $n$ הוא אורך `lst`?\n```python\ndef bubble_sort(lst):\n    n = len(lst)\n    for i in range(n - 1):\n        for j in range(n - 1 - i):\n            if lst[j] > lst[j + 1]:\n                lst[j], lst[j + 1] = lst[j + 1], lst[j]\n```", "options": [{"id": "a", "value": "$O(n\\log n)$"}, {"id": "b", "value": "$O(n)$"}, {"id": "c", "value": "$O(2^n)$"}, {"id": "d", "value": "$O(n^2)$"}], "correctId": "d", "explanation": "הלולאה הפנימית רצה $n-1$, $n-2$, ... , 1 פעמים: סך הכול $\\frac{n(n-1)}{2}$ השוואות, כלומר $O(n^2)$. $O(n\\log n)$ היא הסיבוכיות של `sorted`, לא של מיון בועות.", "recap": "מיון בועות ומיון בחירה: $O(n^2)$."},
  ],
});
