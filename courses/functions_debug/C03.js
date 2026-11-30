/* functions_debug, level 3 - parameters, local vs global scope */
COURSE_LEVEL("functions_debug", {
  id: "C03", order: 3, icon: "🔒", title: "פרמטרים, משתנים מקומיים וגלובליים", goal: "אחרי השלב הזה אפשר לקבוע אילו ערכים רואה פונקציה, מה משתנה אחרי קריאה, ומתי נזרקת UnboundLocalError.",
  source: "ai-verified",
  lesson: { html: String.raw`    <p>פרמטר הוא <b>משתנה מקומי</b> שמקבל את ערך הארגומנט בתחילת הקריאה. גם כל משתנה שמקבל השמה בתוך הפונקציה הוא מקומי: הוא נוצר בקריאה ונעלם בסופה.</p>
    <ul>
      <li>השמה לפרמטר בתוך הפונקציה <b>לא משנה</b> את המשתנה של הקורא (במספרים ובמחרוזות).</li>
      <li>השמות של הארגומנטים לא קשורים לשמות הפרמטרים: ב-<code>diff(b, a)</code> הערך של <code>b</code> נכנס לפרמטר הראשון, מה ששמו לא יהיה.</li>
      <li>פונקציה יכולה <b>לקרוא</b> משתנה גלובלי (שהוגדר מחוץ לה). היא רואה את הערך שלו <b>בזמן הקריאה</b>, לא בזמן ההגדרה.</li>
      <li>ערך ברירת מחדל: <code>def greet(name, times=2)</code>. אם לא מעבירים <code>times</code>, הוא 2.</li>
    </ul>
    <div class="lesson-rule">🔑 כלל: אם יש <b>השמה</b> למשתנה איפשהו בפונקציה, הוא מקומי <b>בכל</b> הפונקציה. קריאה שלו לפני ההשמה זורקת <code>UnboundLocalError</code>, גם אם יש משתנה גלובלי באותו שם.</div>
    <pre><code>x = 5

def change(x):
    x = x + 10
    return x

print(change(x), x)    # 15 5</code></pre>
    <div class="lesson-ex">דוגמה: בתוך <code>change</code> יש <code>x</code> מקומי (הפרמטר). הוא נהיה 15 ומוחזר, וה-<code>x</code> הגלובלי נשאר 5.</div>
    <div class="lesson-trap">⚠️ <code>total = total + 1</code> בתוך פונקציה, כשאין <code>total</code> מקומי קודם, זורק <code>UnboundLocalError</code>: צד ימין קורא משתנה מקומי שעוד אין לו ערך.</div>` },
  questions: [
    {"id": "C03-Q1", "question": "מה ידפיס הקוד הבא?\n```python\nx = 5\n\ndef change(x):\n    x = x + 10\n    return x\n\nprint(change(x), x)\n```", "options": [{"id": "a", "value": "`5 5`"}, {"id": "b", "value": "`10 5`"}, {"id": "c", "value": "`15 5`"}, {"id": "d", "value": "`15 15`"}], "correctId": "c", "explanation": "הפרמטר `x` הוא משתנה מקומי: הוא מקבל 5, נהיה 15 ומוחזר. ה-`x` הגלובלי לא השתנה ונשאר 5. השמה לפרמטר לא משנה את המשתנה של הקורא.", "recap": "השמה לפרמטר לא משנה את המשתנה שמחוץ לפונקציה."},
    {"id": "C03-Q2", "question": "מה ידפיס הקוד הבא?\n```python\ndef diff(a, b):\n    return a - b\n\na = 2\nb = 9\nprint(diff(b, a), diff(a, b))\n```", "options": [{"id": "a", "value": "`7 7`"}, {"id": "b", "value": "`7 -7`"}, {"id": "c", "value": "`-7 -7`"}, {"id": "d", "value": "`-7 7`"}], "correctId": "b", "explanation": "בקריאה `diff(b, a)` הערך 9 נכנס לפרמטר הראשון ו-2 לשני: `9 - 2 = 7`. בקריאה `diff(a, b)` מקבלים `2 - 9 = -7`. השמות `a`, `b` בחוץ לא קשורים לשמות הפרמטרים; קובע רק המיקום.", "recap": "ארגומנטים נכנסים לפי מיקום, לא לפי שם."},
    {"id": "C03-Q3", "question": "מה ידפיס הקוד הבא?\n```python\nn = 10\n\ndef show():\n    print(n)\n    n = 5\n\nshow()\n```", "options": [{"id": "a", "value": "שגיאה: `NameError`"}, {"id": "b", "value": "`10`"}, {"id": "c", "value": "שגיאה: `UnboundLocalError`"}, {"id": "d", "value": "`5`"}], "correctId": "c", "explanation": "יש השמה `n = 5` בתוך הפונקציה, ולכן `n` מקומי בכל הפונקציה. ה-`print(n)` קורא אותו לפני שקיבל ערך, וזו `UnboundLocalError`. ה-`n` הגלובלי לא נראה, כי השם המקומי מסתיר אותו.", "recap": "השמה בפונקציה הופכת את השם למקומי בכולה."},
    {"id": "C03-Q4", "question": "מה ידפיס הקוד הבא?\n```python\nrate = 3\n\ndef price(x):\n    return x * rate\n\nrate = 5\nprint(price(2))\n```", "options": [{"id": "a", "value": "שגיאה: `NameError`"}, {"id": "b", "value": "`6`"}, {"id": "c", "value": "שגיאה: `UnboundLocalError`"}, {"id": "d", "value": "`10`"}], "correctId": "d", "explanation": "אין השמה ל-`rate` בתוך הפונקציה, ולכן היא קוראת את הגלובלי. היא רואה את הערך **בזמן הקריאה**, כשהוא כבר 5: `2 * 5 = 10`. 6 היה נכון אילו הערך נקבע בזמן ההגדרה.", "recap": "פונקציה רואה את הערך הגלובלי בזמן הקריאה."},
    {"id": "C03-Q5", "question": "מה ידפיס הקוד הבא?\n```python\ndef greet(name, times=2):\n    return name * times\n\nprint(greet(\"ab\"), greet(\"c\", 3))\n```", "options": [{"id": "a", "value": "`abab cc`"}, {"id": "b", "value": "שגיאה: `TypeError`"}, {"id": "c", "value": "`ab ccc`"}, {"id": "d", "value": "`abab ccc`"}], "correctId": "d", "explanation": "בקריאה הראשונה לא הועבר `times`, ולכן הוא 2 ו-`\"ab\" * 2` הוא `abab`. בשנייה `times` הוא 3: `ccc`. כפל מחרוזת במספר חוזר עליה.", "recap": "פרמטר עם ברירת מחדל מקבל אותה כשלא מעבירים ערך."},
  ],
});
