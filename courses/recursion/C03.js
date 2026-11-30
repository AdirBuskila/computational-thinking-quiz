/* recursion, level 3 - הדפסה לפני ואחרי הקריאה */
COURSE_LEVEL("recursion", {
  id: "C03", order: 3, icon: "🖨️", title: "הדפסה לפני ואחרי הקריאה",
  goal: "אחרי השלב הזה אפשר לחזות את סדר ההדפסות כשה-print נמצא לפני הקריאה הרקורסיבית, אחריה או משני צדיה.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>כל קריאה מבצעת את השורות שלה <b>לפי הסדר</b>. מה שלפני הקריאה הרקורסיבית קורה <b>בדרך למטה</b>; מה שאחריה קורה רק כשהקריאה הפנימית חוזרת, כלומר <b>בדרך חזרה</b>, בסדר הפוך.</p>
    <ul><li><code>print</code> לפני הקריאה: הסדר של הקריאות (למשל 3, 2, 1).</li>
    <li><code>print</code> אחרי הקריאה: הסדר ההפוך (1, 2, 3).</li></ul>
    <pre><code>def down_up(n):
    if n == 0:
        return
    print(n)
    down_up(n - 1)
    print(n)

down_up(2)</code></pre>
    <p>הפלט:</p><pre><code>2
1
1
2</code></pre>
    <div class="lesson-ex">מחסנית: <code>down_up(2)</code> מדפיסה 2 וקוראת ל-<code>down_up(1)</code>, שמדפיסה 1 וקוראת ל-<code>down_up(0)</code>, שחוזרת מיד. עכשיו <code>down_up(1)</code> ממשיכה ומדפיסה 1, חוזרת, ו-<code>down_up(2)</code> מדפיסה 2.</div>
    <div class="lesson-rule">🔑 מתכון: כתבו את הקריאות בעמודה, את ההדפסות "לפני" מלמעלה למטה, ואת ההדפסות "אחרי" מלמטה למעלה.</div>
    <div class="lesson-trap">⚠️ מקרה הבסיס מדפיס רק אם יש בו <code>print</code>. <code>return</code> ריק לא מדפיס כלום.</div>` },
  questions: [
    {"id": "C03-Q1", "question": "מה ידפיס הקוד הבא?\n```python\ndef a(n):\n    if n == 0:\n        return\n    print(n * 10)\n    a(n - 1)\n\na(3)\n```", "options": [{"id": "a", "value": "`30`\n`20`\n`10`\n`0`"}, {"id": "b", "value": "`30`"}, {"id": "c", "value": "`30`\n`20`\n`10`"}, {"id": "d", "value": "`10`\n`20`\n`30`"}], "correctId": "c", "explanation": "ההדפסה לפני הקריאה, ולכן בסדר הקריאות: 30, 20, 10. `a(0)` חוזרת בלי להדפיס, ולכן אין 0.", "recap": "print לפני הקריאה: בסדר הקריאות."},
    {"id": "C03-Q2", "question": "מה ידפיס הקוד הבא?\n```python\ndef b(n):\n    if n == 0:\n        return\n    b(n - 1)\n    print(n * n)\n\nb(3)\n```", "options": [{"id": "a", "value": "`1`\n`2`\n`3`"}, {"id": "b", "value": "`1`\n`4`\n`9`"}, {"id": "c", "value": "`9`"}, {"id": "d", "value": "`9`\n`4`\n`1`"}], "correctId": "b", "explanation": "ההדפסה אחרי הקריאה. `b(3)` מחכה ל-`b(2)`, שמחכה ל-`b(1)`. הראשונה שמסיימת ומדפיסה היא `b(1)` (1), אחריה `b(2)` (4), ובסוף `b(3)` (9).", "recap": "print אחרי הקריאה: בסדר הפוך."},
    {"id": "C03-Q3", "question": "מה ידפיס הקוד הבא?\n```python\ndef t(n):\n    if n == 0:\n        print(\"*\")\n        return\n    print(n)\n    t(n - 1)\n    print(-n)\n\nt(2)\n```", "options": [{"id": "a", "value": "`-1`\n`-2`\n`*`\n`1`\n`2`"}, {"id": "b", "value": "`2`\n`1`\n`*`\n`-2`\n`-1`"}, {"id": "c", "value": "`2`\n`1`\n`*`\n`-1`\n`-2`"}, {"id": "d", "value": "`2`\n`1`\n`*`"}], "correctId": "c", "explanation": "בדרך למטה מודפסים 2 ו-1, במקרה הבסיס `*`, ובדרך חזרה `-1` (מ-`t(1)`) ואז `-2` (מ-`t(2)`). ההדפסות שאחרי הקריאה יוצאות בסדר הפוך לקריאות.", "recap": "לפני: בדרך למטה; אחרי: בדרך חזרה."},
    {"id": "C03-Q4", "step": {"type": "numeric", "prompt": "כמה שורות ידפיס הקוד?\n```python\ndef p(n):\n    if n <= 0:\n        return\n    print(n)\n    p(n - 2)\n    print(n)\n\np(5)\n```", "answer": 6, "tol": 0, "explain": "הקריאות עם צעד הן `p(5)`, `p(3)`, `p(1)`, וכל אחת מדפיסה פעמיים (5, 3, 1, 1, 3, 5). `p(-1)` היא מקרה בסיס ואינה מדפיסה. סך הכול 6 שורות."}, "recap": "כל קריאה שאינה בסיס מדפיסה פעמיים."},
    {"id": "C03-Q5", "question": "מה ידפיס הקוד הבא?\n```python\ndef r(n):\n    if n == 0:\n        return 0\n    print(n)\n    x = r(n - 1) + n\n    print(x)\n    return x\n\nr(3)\n```", "options": [{"id": "a", "value": "`3`\n`2`\n`1`\n`1`\n`3`"}, {"id": "b", "value": "`1`\n`3`\n`6`\n`3`\n`2`\n`1`"}, {"id": "c", "value": "`3`\n`2`\n`1`\n`6`\n`3`\n`1`"}, {"id": "d", "value": "`3`\n`2`\n`1`\n`1`\n`3`\n`6`"}], "correctId": "d", "explanation": "בדרך למטה מודפסים 3, 2, 1. בדרך חזרה כל קריאה מחשבת את `x` ומדפיסה אותו: `r(1)` מחשבת $0+1=1$, `r(2)` מחשבת $1+2=3$, `r(3)` מחשבת $3+3=6$. מקרה הבסיס לא מדפיס.", "recap": "ערכים מוחזרים מודפסים בדרך חזרה, מהבסיס למעלה."},
  ],
});
