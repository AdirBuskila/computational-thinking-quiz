/* functions_debug, level 1 - def/return and calling */
COURSE_LEVEL("functions_debug", {
  id: "C01", order: 1, icon: "🧩", title: "def, return וקריאה", goal: "אחרי השלב הזה אפשר להגדיר פונקציה, לקרוא לה, ולחשב מה היא מחזירה ומתי היא מסתיימת.",
  source: "ai-verified",
  lesson: { html: String.raw`    <p>פונקציה היא קטע קוד עם שם. <code>def</code> רק <b>מגדיר</b> אותה; הגוף רץ רק כשקוראים לה.</p>
    <pre><code>def area(w, h):
    return w * h

print(area(3, 4))    # 12</code></pre>
    <ul>
      <li>בקריאה <code>area(3, 4)</code> הפרמטרים מקבלים את הארגומנטים לפי הסדר: <code>w = 3</code>, <code>h = 4</code>.</li>
      <li><code>return</code> מחזיר ערך למקום שקרא לפונקציה, ו<b>מסיים</b> אותה מיד. שורות אחרי <code>return</code> שבוצע לא רצות.</li>
      <li>הקריאה עצמה היא ביטוי: אפשר לחבר אותה, להדפיס אותה, או לשמור אותה במשתנה.</li>
      <li>פייתון מריצה מלמעלה למטה: קריאה לפונקציה לפני שורת ה-<code>def</code> שלה זורקת <code>NameError</code>.</li>
    </ul>
    <div class="lesson-rule">🔑 מתכון: בכל קריאה מציבים את הארגומנטים בפרמטרים, מריצים את הגוף עד ה-<code>return</code> הראשון שמתבצע, ומחליפים את הקריאה בערך שהוחזר.</div>
    <div class="lesson-ex">דוגמה: <code>area(2, 5) + area(1, 1)</code> הוא <code>10 + 1</code>, כלומר 11.</div>
    <div class="lesson-trap">⚠️ פונקציה שהוגדרה ולא נקראה לא עושה כלום, גם אם יש בה <code>print</code>.</div>` },
  questions: [
    {"id": "C01-Q1", "question": "מה ידפיס הקוד הבא?\n```python\ndef triple(x):\n    return x * 3\n\nprint(triple(4) + triple(1))\n```", "options": [{"id": "a", "value": "`15`"}, {"id": "b", "value": "`13`"}, {"id": "c", "value": "שגיאה: `TypeError`"}, {"id": "d", "value": "`12`"}], "correctId": "a", "explanation": "`triple(4)` מחזיר 12 ו-`triple(1)` מחזיר 3, וכל קריאה מוחלפת בערך שלה: `12 + 3 = 15`. 12 יוצא אם שוכחים להוסיף את `triple(1)` ומדפיסים רק את `triple(4)`, ו-13 יוצא אם מחברים את הארגומנט 1 עצמו במקום הערך המוחזר 3 (`12 + 1`).", "recap": "קריאה לפונקציה מוחלפת בערך שהיא מחזירה."},
    {"id": "C01-Q2", "question": "מה ידפיס הקוד הבא?\n```python\ndef f(n):\n    if n > 5:\n        return \"big\"\n    return \"small\"\n    print(\"end\")\n\nprint(f(7), f(2))\n```", "options": [{"id": "a", "value": "`big small`\n`end`"}, {"id": "b", "value": "`big`\n`small`"}, {"id": "c", "value": "`big small`"}, {"id": "d", "value": "`small small`"}], "correctId": "c", "explanation": "עבור 7 ה-`return \"big\"` מסיים את הפונקציה, ועבור 2 ה-`return \"small\"` מסיים אותה. השורה `print(\"end\")` באה אחרי `return` ולכן אף פעם לא רצה. שני הערכים מודפסים באותה שורה כי זה `print` אחד.", "recap": "return מסיים את הפונקציה מיד."},
    {"id": "C01-Q3", "step": {"type": "numeric", "prompt": "מה יודפס?\n```python\ndef g(a, b):\n    return a * 10 + b\n\nprint(g(3, 4) + g(4, 3))\n```", "answer": 77, "tol": 0, "explain": "בקריאה הראשונה `a = 3, b = 4` ומוחזר 34; בשנייה `a = 4, b = 3` ומוחזר 43. סדר הארגומנטים קובע מי נכנס לאיזה פרמטר. `34 + 43 = 77`."}, "recap": "הארגומנטים נכנסים לפרמטרים לפי הסדר."},
    {"id": "C01-Q4", "question": "מה ידפיס הקוד הבא?\n```python\ndef hello():\n    print(\"hi\")\n\nprint(\"start\")\n```", "options": [{"id": "a", "value": "`hi`\n`start`"}, {"id": "b", "value": "`start`"}, {"id": "c", "value": "`start`\n`hi`"}, {"id": "d", "value": "(אין פלט)"}], "correctId": "b", "explanation": "`def` רק מגדיר את `hello`, ואף שורה לא קוראת לה (`hello()`), ולכן `hi` לא מודפס. רק `print(\"start\")` רץ.", "recap": "פונקציה שלא נקראה לא רצה."},
    {"id": "C01-Q5", "question": "מה ידפיס הקוד הבא?\n```python\nprint(sq(3))\n\ndef sq(x):\n    return x * x\n```", "options": [{"id": "a", "value": "(אין פלט)"}, {"id": "b", "value": "שגיאה: `SyntaxError`"}, {"id": "c", "value": "`9`"}, {"id": "d", "value": "שגיאה: `NameError`"}], "correctId": "d", "explanation": "פייתון מריצה מלמעלה. בשורה הראשונה `sq` עוד לא הוגדרה, ולכן נזרקת `NameError`. אין כאן שגיאת תחביר: הקוד כתוב נכון, רק הסדר שגוי.", "recap": "מגדירים פונקציה לפני שקוראים לה."},
  ],
});
