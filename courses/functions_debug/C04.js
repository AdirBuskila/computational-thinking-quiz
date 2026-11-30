/* functions_debug, level 4 - functions calling functions, trace */
COURSE_LEVEL("functions_debug", {
  id: "C04", order: 4, icon: "🔗", title: "פונקציות שקוראות לפונקציות", goal: "אחרי השלב הזה אפשר לעקוב אחרי שרשרת קריאות, לקבוע את סדר ההדפסות ולחשב את הערך הסופי.",
  source: "ai-verified",
  lesson: { html: String.raw`    <p>כש-<code>f</code> קוראת ל-<code>g</code>, <code>f</code> <b>מחכה</b>: <code>g</code> רצה עד הסוף, הערך שלה מחליף את הקריאה, ו-<code>f</code> ממשיכה מאותה נקודה. לכל קריאה יש משתנים מקומיים משלה, גם אם יש להם אותו שם.</p>
    <pre><code>def sq(x):
    return x * x

def f(x):
    return sq(x) + sq(x + 1)

print(f(2))    # 4 + 9 = 13</code></pre>
    <p>בקריאה מקוננת כמו <code>inc(inc(x))</code> מחשבים <b>מבפנים החוצה</b>: קודם הקריאה הפנימית, והתוצאה שלה היא הארגומנט של החיצונית.</p>
    <div class="lesson-rule">🔑 מתכון: כותבים כל קריאה בשורה, עם הארגומנטים שלה. כשהיא מגיעה ל-<code>return</code>, מחליפים את הקריאה בערך וחוזרים לשורה של מי שקרא. הדפסות מופיעות בסדר שבו השורות שלהן <b>רצות</b>.</div>
    <div class="lesson-ex">דוגמה: <code>f(2)</code> קוראת ל-<code>sq(2)</code> שמחזירה 4, ואז ל-<code>sq(3)</code> שמחזירה 9, ו-<code>f</code> מחזירה 13.</div>
    <div class="lesson-trap">⚠️ <code>y</code> מקומי ב-<code>f</code> ו-<code>y</code> מקומי ב-<code>g</code> הם שני משתנים שונים. קריאה ל-<code>f</code> מתוך <code>g</code> לא משנה את ה-<code>y</code> של <code>g</code>.</div>` },
  questions: [
    {"id": "C04-Q1", "step": {"type": "numeric", "prompt": "מה יודפס?\n```python\ndef inc(x):\n    return x + 1\n\ndef twice(x):\n    return inc(inc(x)) * 2\n\nprint(twice(3))\n```", "answer": 10, "tol": 0, "explain": "מבפנים החוצה: `inc(3)` הוא 4, `inc(4)` הוא 5, ואז `5 * 2 = 10`. הכפל ב-2 חל על התוצאה של שתי הקריאות."}, "recap": "בקריאה מקוננת מחשבים מבפנים החוצה."},
    {"id": "C04-Q2", "question": "מה ידפיס הקוד הבא?\n```python\ndef a():\n    print(\"a start\")\n    b()\n    print(\"a end\")\n\ndef b():\n    print(\"b\")\n\na()\n```", "options": [{"id": "a", "value": "`b`\n`a start`\n`a end`"}, {"id": "b", "value": "`a start`\n`a end`\n`b`"}, {"id": "c", "value": "`a start`\n`a end`"}, {"id": "d", "value": "`a start`\n`b`\n`a end`"}], "correctId": "d", "explanation": "`a` מדפיסה `a start`, ואז קוראת ל-`b` ומחכה: `b` מדפיסה `b` וחוזרת. רק אז `a` ממשיכה ומדפיסה `a end`. זה בסדר ש-`b` מוגדרת אחרי `a`, כי הקריאה `a()` באה אחרי שתי ההגדרות.", "recap": "הפונקציה הקוראת מחכה עד שהנקראת מסתיימת."},
    {"id": "C04-Q3", "question": "מה ידפיס הקוד הבא?\n```python\ndef half(n):\n    return n // 2\n\ndef steps(n):\n    count = 0\n    while n > 1:\n        n = half(n)\n        count += 1\n    return count\n\nprint(steps(20), steps(1))\n```", "options": [{"id": "a", "value": "`5 0`"}, {"id": "b", "value": "`4 0`"}, {"id": "c", "value": "`3 0`"}, {"id": "d", "value": "`4 1`"}], "correctId": "b", "explanation": "עבור 20: 10, 5, 2, 1, ארבע קריאות ל-`half`, ולכן 4. עבור 1 התנאי `n > 1` שקר מההתחלה, והלולאה לא רצה: 0. כל קריאה ל-`steps` מתחילה עם `count` חדש.", "recap": "לכל קריאה יש משתנים מקומיים חדשים."},
    {"id": "C04-Q4", "step": {"type": "numeric", "prompt": "מה יודפס?\n```python\ndef digit_sum(n):\n    s = 0\n    while n > 0:\n        s += n % 10\n        n //= 10\n    return s\n\ndef root(n):\n    while n >= 10:\n        n = digit_sum(n)\n    return n\n\nprint(root(9875))\n```", "answer": 2, "tol": 0, "explain": "`digit_sum(9875)` הוא 29, עדיין 10 ומעלה. `digit_sum(29)` הוא 11, ו-`digit_sum(11)` הוא 2. עכשיו `2 >= 10` שקר, ו-`root` מחזירה 2."}, "recap": "פונקציה יכולה לקרוא לפונקציה אחרת בתוך לולאה עד שהתנאי נכשל."},
    {"id": "C04-Q5", "question": "מה ידפיס הקוד הבא?\n```python\ndef f(x):\n    y = x * 2\n    return y\n\ndef g(x):\n    y = f(x) + f(x + 1)\n    return y + x\n\nprint(g(3))\n```", "options": [{"id": "a", "value": "`20`"}, {"id": "b", "value": "`17`"}, {"id": "c", "value": "`16`"}, {"id": "d", "value": "`14`"}], "correctId": "b", "explanation": "`f(3)` מחזירה 6 ו-`f(4)` מחזירה 8, ולכן ה-`y` של `g` הוא 14, ו-`g` מחזירה `14 + 3 = 17`. ה-`y` בתוך `f` הוא משתנה אחר ולא דורס את ה-`y` של `g`. 14 שוכח את `+ x`.", "recap": "y של f ו-y של g הם משתנים נפרדים."},
  ],
});
