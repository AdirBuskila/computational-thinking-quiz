/* recursion, level 1 - מקרה בסיס וצעד רקורסיבי */
COURSE_LEVEL("recursion", {
  id: "C01", order: 1, icon: "🧱", title: "מקרה בסיס וצעד רקורסיבי",
  goal: "אחרי השלב הזה אפשר לזהות את מקרה הבסיס ואת הצעד בפונקציה רקורסיבית ולחשב את ערכה על קלט קטן.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>פונקציה <b>רקורסיבית</b> קוראת לעצמה. יש לה תמיד שני חלקים:</p>
    <ul><li><b>מקרה בסיס</b>: קלט קטן שהתשובה עליו ידועה מיד, בלי קריאה נוספת.</li>
    <li><b>צעד רקורסיבי</b>: פותרים את הבעיה בעזרת אותה פונקציה על קלט <b>קטן יותר</b>, שמתקרב למקרה הבסיס.</li></ul>
    <pre><code>def sum_to(n):
    if n == 0:
        return 0
    return n + sum_to(n - 1)

print(sum_to(4))</code></pre>
    <p>הפלט:</p><pre><code>10</code></pre>
    <div class="lesson-ex">פריסה: <code>sum_to(4) = 4 + sum_to(3) = 4 + 3 + sum_to(2) = 4 + 3 + 2 + 1 + sum_to(0) = 4 + 3 + 2 + 1 + 0 = 10</code>.</div>
    <div class="lesson-rule">🔑 מתכון: מצאו את מקרה הבסיס, כתבו את שרשרת הקריאות עד אליו, ואז חברו את התוצאות בדרך חזרה.</div>
    <div class="lesson-trap">⚠️ <code>return</code> של הקריאה הפנימית חוזר רק לקורא שלה. כדי שהערך יגיע עד למעלה, גם הצעד צריך <code>return</code>.</div>` },
  questions: [
    {"id": "C01-Q1", "question": "מה ידפיס הקוד הבא?\n```python\ndef count(n):\n    if n == 0:\n        return 0\n    return 1 + count(n - 1)\n\nprint(count(5))\n```", "options": [{"id": "a", "value": "`5`"}, {"id": "b", "value": "`6`"}, {"id": "c", "value": "`15`"}, {"id": "d", "value": "`0`"}], "correctId": "a", "explanation": "כל קריאה מוסיפה 1 ומקטינה את `n` ב-1. יש 5 קריאות עם צעד (5, 4, 3, 2, 1) ואחריהן מקרה הבסיס שמחזיר 0: סך הכול 5. `15` הוא $5+4+3+2+1$, אבל כאן מוסיפים 1 ולא `n`.", "recap": "count מוסיפה 1 לכל צעד עד הבסיס."},
    {"id": "C01-Q2", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ndef s(n):\n    if n <= 0:\n        return 0\n    return n + s(n - 2)\n\nprint(s(7))\n```", "answer": 16, "tol": 0, "explain": "הקריאות הן `s(7)`, `s(5)`, `s(3)`, `s(1)` ואז `s(-1)`, שהיא מקרה בסיס (`n <= 0`) ומחזירה 0. הסכום: $7+5+3+1+0=16$."}, "recap": "קפיצה ב-2: מקרה הבסיס צריך לתפוס גם מספרים שליליים."},
    {"id": "C01-Q3", "step": {"type": "fillblank", "prompt": "השלימו את מקרה הבסיס כך ש-`mult(a, b)` תחזיר $a\\cdot b$ עבור $b\\ge 0$ שלם, בעזרת חיבורים בלבד.", "lines": ["def mult(a, b):", "    if b == 0:", "        ___", "    return a + mult(a, b - 1)"], "blankIndex": 2, "options": [{"id": "a", "value": "        return b - 1"}, {"id": "b", "value": "        return 0"}, {"id": "c", "value": "        return 1"}, {"id": "d", "value": "        return a"}], "correctId": "b", "code": true, "explain": "$a\\cdot 0=0$, וכל צעד מוסיף `a` אחד, כך שאחרי `b` צעדים מקבלים $a\\cdot b$. `return a` מוסיף `a` מיותר, ו-`return 1` מוסיף 1 מיותר לכל תוצאה."}, "recap": "מקרה הבסיס הוא התשובה לקלט הקטן ביותר."},
    {"id": "C01-Q4", "step": {"type": "order", "prompt": "סדרו את השורות לפונקציה רקורסיבית `digits(n)` שמחזירה כמה ספרות יש למספר שלם $n\\ge 0$ (למשל `digits(345)` מחזירה 3).", "lines": ["def digits(n):", "    if n < 10:", "        return 1", "    return 1 + digits(n // 10)"], "code": true, "explain": "מקרה הבסיס (מספר חד-ספרתי) נבדק **לפני** הקריאה הרקורסיבית; אחרת הקריאות לא נעצרות. הצעד מוריד ספרה אחת עם `n // 10` ומוסיף 1."}, "recap": "קודם מקרה הבסיס, אחריו הצעד."},
    {"id": "C01-Q5", "question": "מה ידפיס הקוד הבא?\n```python\ndef f(n):\n    if n == 0:\n        return \"done\"\n    return f(n - 1)\n\nprint(f(3))\n```", "options": [{"id": "a", "value": "`None`"}, {"id": "b", "value": "`0`"}, {"id": "c", "value": "`3`"}, {"id": "d", "value": "`done`"}], "correctId": "d", "explanation": "`f(3)` מחזירה את מה ש-`f(2)` מחזירה, וכך הלאה עד `f(0)`, שמחזירה `\"done\"`. בזכות ה-`return` בצעד, הערך עובר כמו שהוא עד הקריאה הראשונה. `None` היה מתקבל רק בלי `return` בצעד.", "recap": "return בצעד מעביר את הערך למעלה."},
  ],
});
