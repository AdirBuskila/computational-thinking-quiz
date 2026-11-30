/* python_primm, level 6 - print: sep, end ו-f-strings. */
COURSE_LEVEL("python_primm", {
  id: "C06", order: 6, icon: "🖨️", title: "print: sep, end ו-f-strings",
  goal: "אחרי השלב הזה אפשר לחזות בדיוק מה print מדפיסה עם כמה ערכים, עם sep ו-end, ועם f-string.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p><code>print(a, b, c)</code> מדפיסה את הערכים עם <b>רווח</b> ביניהם ו<b>ירידת שורה</b> בסוף. אפשר לשנות את שניהם:</p>
    <ul>
      <li><code>sep</code>: מה שמודפס <b>בין</b> הערכים (ברירת מחדל: רווח).</li>
      <li><code>end</code>: מה שמודפס <b>בסוף</b> (ברירת מחדל: ירידת שורה).</li>
    </ul>
    <pre><code>print(1, 2, 3, sep="-")   # 1-2-3
print("a", end="")
print("b")                # ab  (באותה שורה)</code></pre>
    <h3>f-string</h3>
    <p>מחרוזת עם <code>f</code> לפני המרכאות: כל ביטוי בתוך <code>{ }</code> מחושב ומוכנס לטקסט.</p>
    <pre><code>n = 4
print(f"{n} * 2 = {n * 2}")   # 4 * 2 = 8</code></pre>
    <div class="lesson-rule">🔑 בתוך <code>{ }</code> הביטוי מחושב לפי הטיפוס שלו: אם <code>x</code> מחרוזת, <code>{x * 2}</code> חוזר על המחרוזת.</div>
    <div class="lesson-trap">⚠️ <code>end</code> משפיע רק על ה-<code>print</code> שבה הוא נכתב. ה-<code>print</code> הבאה ממשיכה באותה שורה.</div>` },
  questions: [
    {"id": "C06-Q1", "question": "מה ידפיס הקוד?\n```python\nprint(\"a\", \"b\", \"c\", sep=\"\")\n```", "options": [{"id": "a", "value": "`a b c`"}, {"id": "b", "value": "`a`\n`b`\n`c`"}, {"id": "c", "value": "`abc`"}, {"id": "d", "value": "`a,b,c`"}], "correctId": "c", "explanation": "`sep=\"\"` אומר שבין הערכים לא מודפס כלום, ולכן `abc`. בלי `sep` היה מודפס `a b c`.", "recap": "sep קובע מה בין הערכים."},
    {"id": "C06-Q2", "question": "מה ידפיס הקוד?\n```python\nprint(1, 2, 3, sep=\", \")\n```", "options": [{"id": "a", "value": "`(1, 2, 3)`"}, {"id": "b", "value": "`1,2,3`"}, {"id": "c", "value": "`1 2 3`"}, {"id": "d", "value": "`1, 2, 3`"}], "correctId": "d", "explanation": "`sep` הוא פסיק ורווח, ולכן הוא מודפס בין כל שני ערכים: `1, 2, 3`. אין סוגריים, כי מודפסים שלושה ערכים ולא tuple.", "recap": "sep מודפס בין כל שני ערכים."},
    {"id": "C06-Q3", "question": "מה ידפיס הקוד?\n```python\nprint(\"x\", end=\"-\")\nprint(\"y\")\n```", "options": [{"id": "a", "value": "`x-`\n`y`"}, {"id": "b", "value": "`x-y`"}, {"id": "c", "value": "`x -y`"}, {"id": "d", "value": "`x`\n`y`"}], "correctId": "b", "explanation": "ה-`print` הראשונה מסיימת ב-`-` במקום ירידת שורה, ולכן ה-`print` השנייה ממשיכה באותה שורה: `x-y`.", "recap": "end מחליף את ירידת השורה."},
    {"id": "C06-Q4", "question": "מה ידפיס הקוד?\n```python\nn = 3\nprint(f\"{n} + {n} = {n + n}\")\n```", "options": [{"id": "a", "value": "`{n} + {n} = {n + n}`"}, {"id": "b", "value": "`n + n = 6`"}, {"id": "c", "value": "`3 + 3 = 33`"}, {"id": "d", "value": "`3 + 3 = 6`"}], "correctId": "d", "explanation": "ב-f-string כל `{ }` מחושב: `n` הוא 3, ו-`n + n` הוא 6 (מספרים, לכן חיבור). בלי ה-`f` היו מודפסים הסוגריים המסולסלים כמו שהם.", "recap": "f-string מחשב את מה שבתוך { }."},
    {"id": "C06-Q5", "question": "הקלט מהמשתמש (שורה אחרי שורה): `5`\nמה ידפיס הקוד?\n```python\nx = input()\nprint(f\"{x}{x}\", f\"{int(x) * 2}\")\n```", "options": [{"id": "a", "value": "`55 55`"}, {"id": "b", "value": "`10 10`"}, {"id": "c", "value": "`5 5 10`"}, {"id": "d", "value": "`55 10`"}], "correctId": "d", "explanation": "`x` הוא המחרוזת `\"5\"`. `{x}{x}` מצמיד אותה פעמיים: `55`. `{int(x) * 2}` מחשב מספר: 10. בין שני הערכים `print` שמה רווח.", "recap": "בתוך { } הטיפוס קובע את הפעולה."},
    {"id": "C06-Q6", "question": "מה ידפיס הקוד?\n```python\nprint(\"a\", \"b\", sep=\"*\", end=\"!\")\nprint(\"c\", end=\"?\")\nprint()\n```", "options": [{"id": "a", "value": "`a*b*!c?`"}, {"id": "b", "value": "`a*b!`\n`c?`"}, {"id": "c", "value": "`a*b!c?`"}, {"id": "d", "value": "`a b!c?`"}], "correctId": "c", "explanation": "`sep=\"*\"` שם כוכבית רק **בין** `a` ל-`b`, ו-`end=\"!\"` מחליף את ירידת השורה. ה-`print` השנייה ממשיכה באותה שורה ומסיימת ב-`?`, וה-`print()` האחרונה רק יורדת שורה. כל הפלט בשורה אחת: `a*b!c?`.", "recap": "sep בין ערכים, end בסוף, באותה שורה."},
  ],
});
