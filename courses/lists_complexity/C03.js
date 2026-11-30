/* lists_complexity, level 3 - שוויון, זהות, כינוי והעתקות */
COURSE_LEVEL("lists_complexity", {
  id: "C03", order: 3, icon: "🔗", title: "שוויון, זהות, כינוי והעתקות",
  goal: "אחרי השלב הזה אפשר להבחין בין == ל-is, לזהות כינוי, להעתיק רשימה נכון ולחזות מה פונקציה עושה לרשימה שקיבלה.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p><code>a == b</code> בודק אם התוכן שווה. <code>a is b</code> בודק אם זה <b>אותו אובייקט</b> בזיכרון. ההשמה <code>b = a</code> לא מעתיקה: היא נותנת לאותה רשימה <b>שם נוסף</b> (כינוי). שינוי דרך שם אחד נראה דרך השני.</p>
    <pre><code>a = [1, 2]
b = a
c = [1, 2]
b.append(3)
print(a, a == c, a is b)</code></pre>
    <p>הפלט:</p><pre><code>[1, 2, 3] False True</code></pre>
    <p>שני סוגי שורות: <b>שינוי</b> אובייקט קיים (<code>append</code>, <code>x[i] = ...</code>) מול <b>הפניית שם</b> לאובייקט אחר (<code>x = ...</code>, למשל <code>b = b + [3]</code> שיוצר רשימה חדשה). רק שינוי נראה דרך כל הכינויים.</p>
    <p><b>העתקה:</b> <code>a[:]</code>, <code>list(a)</code> ו-<code>a.copy()</code> יוצרים רשימה חדשה. אבל ברשימת רשימות (<code>m[i][j]</code> היא שורה <code>i</code>, עמודה <code>j</code>) זה <b>עותק רדוד</b>: הרשימה החיצונית חדשה, והרשימות הפנימיות משותפות.</p>
    <pre><code>m = [[1, 2], [3, 4]]
c = list(m)
c[1][1] = 0
c[0] = [5]
print(m, c)</code></pre>
    <p>הפלט:</p><pre><code>[[1, 2], [3, 0]] [[5], [3, 0]]</code></pre>
    <p><b>רשימה כפרמטר:</b> הפונקציה מקבלת את <b>אותה</b> רשימה. שינוי בתוכה נראה אצל הקורא; השמה חדשה לשם הפרמטר מנתקת אותו, ומשם הוא לא משפיע.</p>
    <pre><code>def add_zero(lst):
    lst.append(0)
    lst = []

x = [7]
add_zero(x)
print(x)</code></pre>
    <p>הפלט:</p><pre><code>[7, 0]</code></pre>
    <div class="lesson-rule">🔑 מתכון: בכל שורה שאלו "האם היא משנה אובייקט קיים, או מפנה שם לאובייקט אחר?", וציירו חץ מכל שם לרשימה שלו.</div>
    <div class="lesson-trap">⚠️ <code>c[1][1] = 0</code> בעותק רדוד משנה גם את המקור, כי השורה הפנימית משותפת. <code>c[0] = [5]</code> מחליף רק תא בעותק.</div>` },
  questions: [
    {"id": "C03-Q1", "question": "מה ידפיס הקוד הבא?\n```python\na = [1, 2]\nb = [1, 2]\nc = b\nprint(a == b, a is b, c is b)\n```", "options": [{"id": "a", "value": "`False False True`"}, {"id": "b", "value": "`True False False`"}, {"id": "c", "value": "`True False True`"}, {"id": "d", "value": "`True True True`"}], "correctId": "c", "explanation": "`a` ו-`b` נוצרו בנפרד: התוכן שווה (`==` הוא `True`) אבל אלה שני אובייקטים (`is` הוא `False`). `c = b` לא מעתיקה, ולכן `c is b` הוא `True`.", "recap": "== משווה תוכן, is משווה זהות."},
    {"id": "C03-Q2", "question": "מה ידפיס הקוד הבא?\n```python\na = [5, 6]\nb = a\nb[0] = 50\na.append(7)\nprint(b)\n```", "options": [{"id": "a", "value": "`[5, 6, 7]`"}, {"id": "b", "value": "`[50, 6, 7]`"}, {"id": "c", "value": "`[5, 6]`"}, {"id": "d", "value": "`[50, 6]`"}], "correctId": "b", "explanation": "`a` ו-`b` הם שני שמות לאותה רשימה. השינוי דרך `b` והשינוי דרך `a` פועלים על אותו אובייקט, ולכן `b` היא `[50, 6, 7]`. התשובות האחרות מניחות ש-`b = a` יצרה עותק.", "recap": "b = a יוצרת כינוי, לא עותק."},
    {"id": "C03-Q3", "question": "מה ידפיס הקוד הבא?\n```python\na = [1, 2]\nb = a\nb = b + [3]\nprint(a, b)\n```", "options": [{"id": "a", "value": "`[1, 2, 3] [1, 2]`"}, {"id": "b", "value": "`[1, 2, 3] [1, 2, 3]`"}, {"id": "c", "value": "`[1, 2] [1, 2, 3]`"}, {"id": "d", "value": "`[1, 2] [1, 2]`"}], "correctId": "c", "explanation": "`b + [3]` יוצר רשימה **חדשה**, וההשמה מפנה את `b` אליה. `a` עדיין מצביע על הרשימה המקורית, שלא השתנתה. אילו היה כתוב `b.append(3)` גם `a` הייתה משתנה.", "recap": "x = ... מפנה שם; append משנה אובייקט."},
    {"id": "C03-Q4", "question": "מה ידפיס הקוד הבא?\n```python\ndef f(lst):\n    lst[0] = 100\n    lst = [1, 2, 3]\n    lst.append(4)\n\na = [9, 9]\nf(a)\nprint(a)\n```", "options": [{"id": "a", "value": "`[1, 2, 3, 4]`"}, {"id": "b", "value": "`[9, 9]`"}, {"id": "c", "value": "`[100, 9, 4]`"}, {"id": "d", "value": "`[100, 9]`"}], "correctId": "d", "explanation": "`lst[0] = 100` משנה את הרשימה של הקורא. אחרי `lst = [1, 2, 3]` השם `lst` מצביע על רשימה אחרת, וה-`append` פועל עליה בלבד. לכן `a` היא `[100, 9]`.", "recap": "שינוי פרמטר נראה בחוץ; השמה לפרמטר לא."},
    {"id": "C03-Q5", "question": "מה ידפיס הקוד הבא?\n```python\nrows = [[0, 0], [1, 1]]\ncp = rows.copy()\ncp[1][0] = 5\ncp[0] = [9, 9]\nprint(rows)\n```", "options": [{"id": "a", "value": "`[[0, 0], [1, 1]]`"}, {"id": "b", "value": "`[[9, 9], [1, 1]]`"}, {"id": "c", "value": "`[[9, 9], [5, 1]]`"}, {"id": "d", "value": "`[[0, 0], [5, 1]]`"}], "correctId": "d", "explanation": "`copy()` יוצרת רשימה חיצונית חדשה, אבל השורות הפנימיות משותפות. `cp[1][0] = 5` משנה את השורה המשותפת, ולכן גם את `rows`. `cp[0] = [9, 9]` מחליף תא רק ב-`cp`. התשובה `[[0, 0], [1, 1]]` מניחה עותק עמוק.", "recap": "עותק רדוד: השורות הפנימיות משותפות."},
    {"id": "C03-Q6", "step": {"type": "fillblank", "prompt": "השלימו את השורה החסרה כך ש-`doubled` תחזיר רשימה חדשה עם כל איבר כפול 2, **בלי לשנות** את הרשימה שקיבלה.", "lines": ["def doubled(lst):", "    ___", "    for i in range(len(new)):", "        new[i] = new[i] * 2", "    return new"], "blankIndex": 1, "options": [{"id": "a", "value": "    new = lst[0]"}, {"id": "b", "value": "    new = lst[:]"}, {"id": "c", "value": "    new = []"}, {"id": "d", "value": "    new = lst"}], "correctId": "b", "code": true, "explain": "`lst[:]` יוצר עותק, ולכן הלולאה משנה רק אותו. עם `new = lst` הלולאה משנה את הרשימה של הקורא. עם `new = []` הלולאה לא רצה ומוחזרת רשימה ריקה, ו-`lst[0]` הוא מספר ולא רשימה."}, "recap": "רשימה חדשה: lst[:], list(lst) או lst.copy()."},
  ],
});
