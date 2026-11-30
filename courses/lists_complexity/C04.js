/* lists_complexity, level 4 - ספירת צעדים ו-O גדול */
COURSE_LEVEL("lists_complexity", {
  id: "C04", order: 4, icon: "⏱️", title: "ספירת צעדים ו-O גדול",
  goal: "אחרי השלב הזה אפשר לספור צעדים של לולאות ולזהות את סיבוכיות הזמן שלהן.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>סיבוכיות זמן מתארת <b>איך מספר הצעדים גדל</b> כשגודל הקלט $n$ גדל. שומרים רק את האיבר הדומיננטי ומוותרים על קבועים: $3n+7$ הוא $O(n)$, ו-$\frac{n(n-1)}{2}$ הוא $O(n^2)$. מהמהיר לאיטי: $O(1)$, $O(\log n)$, $O(n)$, $O(n\log n)$, $O(n^2)$, $O(2^n)$.</p>
    <ul><li>לולאה אחת על $n$ עם עבודה קבועה: $O(n)$.</li>
    <li>לולאה בתוך לולאה, שתיהן עד $n$: <b>כופלים</b>, $O(n^2)$. גם לולאה פנימית עד <code>i</code> נותנת $0+1+\dots+(n-1)$, כלומר $O(n^2)$.</li>
    <li>שתי לולאות <b>בזו אחר זו</b>: מחברים, $n+n=O(n)$.</li>
    <li>לולאה שחוצה (<code>n = n // 2</code>) או מכפילה (<code>i = i * 2</code>): בערך $\log_2 n$ סיבובים.</li>
    <li>לולאה פנימית שרצה מספר <b>קבוע</b> של פעמים (למשל <code>range(10)</code>) מוסיפה רק קבוע: $10n$ הוא $O(n)$.</li></ul>
    <pre><code>def count_steps(n):
    c = 0
    for i in range(n):
        for j in range(i):
            c += 1
    return c

print(count_steps(10), count_steps(20))</code></pre>
    <p>הפלט:</p><pre><code>45 190</code></pre>
    <div class="lesson-ex">כש-$n$ גדל פי 2 מספר הצעדים גדל בערך פי 4 (45 ל-190): זה הסימן של $O(n^2)$.</div>
    <div class="lesson-rule">🔑 מתכון: לכל לולאה כתבו כמה פעמים היא רצה; לולאות מקוננות כופלים, לולאות רצופות מחברים, ובסוף משאירים את האיבר הגדול.</div>
    <div class="lesson-trap">⚠️ <code>x in lst</code>, <code>sum(lst)</code>, <code>max(lst)</code> וחיתוך הם <b>לולאות סמויות</b> של $O(n)$. לולאה שבתוכה <code>in</code> על רשימה באורך $n$ היא $O(n^2)$, אף שרואים רק <code>for</code> אחד.</div>` },
  questions: [
    {"id": "C04-Q1", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\nc = 0\nfor i in range(4):\n    for j in range(3):\n        c += 1\nprint(c)\n```", "answer": 12, "tol": 0, "explain": "הלולאה הפנימית רצה 3 פעמים בכל אחד מ-4 הסיבובים של החיצונית: $4\\cdot 3=12$."}, "recap": "לולאות מקוננות: כופלים."},
    {"id": "C04-Q2", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\nc = 0\nfor i in range(6):\n    for j in range(i):\n        c += 1\nprint(c)\n```", "answer": 15, "tol": 0, "explain": "הלולאה הפנימית רצה `i` פעמים: $0+1+2+3+4+5=15$."}, "recap": "פנימית עד i: סוכמים 0+1+...+(n-1)."},
    {"id": "C04-Q3", "question": "מהי סיבוכיות זמן הריצה של הפונקציה, כאשר $n$ הוא אורך `nums`?\n```python\ndef f(nums):\n    n = len(nums)\n    total = 0\n    for x in nums:\n        total += x\n    for i in range(n):\n        for j in range(10):\n            total += i * j\n    return total\n```", "options": [{"id": "a", "value": "$O(n^2)$"}, {"id": "b", "value": "$O(n)$"}, {"id": "c", "value": "$O(n\\log n)$"}, {"id": "d", "value": "$O(1)$"}], "correctId": "b", "explanation": "הלולאה הראשונה רצה $n$ פעמים. בלולאה הכפולה הפנימית רצה 10 פעמים בלבד, ולכן היא $10n$. יחד $11n$, כלומר $O(n)$. התשובה $O(n^2)$ נכונה רק כשהלולאה הפנימית תלויה ב-$n$.", "recap": "לולאה פנימית קבועה לא מוסיפה חזקה."},
    {"id": "C04-Q4", "question": "מהי סיבוכיות זמן הריצה של הקוד הבא, כפונקציה של $n$?\n```python\ndef g(n):\n    c = 0\n    i = 1\n    while i < n:\n        i = i * 2\n        c += 1\n    return c\n```", "options": [{"id": "a", "value": "$O(n^2)$"}, {"id": "b", "value": "$O(n)$"}, {"id": "c", "value": "$O(1)$"}, {"id": "d", "value": "$O(\\log n)$"}], "correctId": "d", "explanation": "`i` מוכפל בכל סיבוב: 1, 2, 4, 8, ... עד שהוא מגיע ל-$n$. זה קורה אחרי בערך $\\log_2 n$ סיבובים. הלולאה לא עוברת על כל המספרים עד $n$, ולכן היא לא $O(n)$.", "recap": "הכפלה או חציה בכל סיבוב: log n."},
    {"id": "C04-Q5", "question": "מהי סיבוכיות זמן הריצה של הפונקציה במקרה הגרוע, כאשר `a` ו-`b` הן רשימות באורך $n$?\n```python\ndef count_common(a, b):\n    c = 0\n    for x in a:\n        if x in b:\n            c += 1\n    return c\n```", "options": [{"id": "a", "value": "$O(n\\log n)$"}, {"id": "b", "value": "$O(n^2)$"}, {"id": "c", "value": "$O(1)$"}, {"id": "d", "value": "$O(n)$"}], "correctId": "b", "explanation": "`x in b` עוברת על `b` איבר איבר, ובמקרה הגרוע (הערך לא נמצא) בודקת את כל $n$ האיברים. היא רצה בתוך לולאה של $n$ סיבובים, ולכן $n\\cdot n=O(n^2)$. התשובה $O(n)$ מתעלמת מהלולאה הסמויה.", "recap": "x in list היא לולאה סמויה."},
  ],
});
