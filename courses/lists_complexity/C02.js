/* lists_complexity, level 2 - מעבר על רשימה ווקטורים */
COURSE_LEVEL("lists_complexity", {
  id: "C02", order: 2, icon: "🔄", title: "מעבר על רשימה ווקטורים",
  goal: "אחרי השלב הזה אפשר לדעת מתי לולאה משנה רשימה ומתי לא, ולחשב מכפלה סקלרית וחיבור וקטורים.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>יש שתי דרכים לעבור על רשימה:</p>
    <ul><li><code>for x in nums</code>: המשתנה <code>x</code> מקבל <b>עותק של הערך</b>. השמה ל-<code>x</code> לא משנה את הרשימה.</li>
    <li><code>for i in range(len(nums))</code>: עוברים על האינדקסים, ו-<code>nums[i] = ...</code> <b>כן</b> משנה את הרשימה.</li></ul>
    <pre><code>nums = [1, 2, 3]
for x in nums:
    x = x * 2
print(nums)
for i in range(len(nums)):
    nums[i] = nums[i] * 2
print(nums)</code></pre>
    <p>הפלט:</p><pre><code>[1, 2, 3]
[2, 4, 6]</code></pre>
    <p><b>וקטור</b> באורך $n$ הוא רשימה של $n$ מספרים. מכפלה סקלרית: $u\cdot v=\sum_i u_i v_i$. חיבור וקטורים: איבר איבר. שימו לב: <code>u + v</code> על רשימות הוא <b>שרשור</b>, לא חיבור וקטורים.</p>
    <pre><code>u = [1, 2, 3]
v = [4, 0, -1]
s = 0
w = []
for i in range(len(u)):
    s += u[i] * v[i]
    w.append(u[i] + v[i])
print(s, w, u + v)</code></pre>
    <p>הפלט:</p><pre><code>1 [5, 2, 2] [1, 2, 3, 4, 0, -1]</code></pre>
    <p>פונקציות מובנות: <code>sum(a)</code>, <code>max(a)</code>, <code>min(a)</code>, <code>a.index(x)</code> (האינדקס של המופע <b>הראשון</b> של <code>x</code>), ו-<code>x in a</code> (האם <code>x</code> ברשימה: <code>True</code> או <code>False</code>).</p>
    <div class="lesson-rule">🔑 מתכון: רוצים לשנות את הרשימה? עברו על <b>אינדקסים</b>. רק קוראים? מספיק <code>for x in a</code>.</div>
    <div class="lesson-trap">⚠️ אל תמחקו איברים מרשימה בזמן שעוברים עליה ב-<code>for x in a</code>: אחרי מחיקה האיברים זזים שמאלה, והלולאה <b>מדלגת</b> על האיבר שבא מיד אחרי המחוק.</div>` },
  questions: [
    {"id": "C02-Q1", "question": "מה ידפיס הקוד הבא?\n```python\na = [2, 5, 8]\nfor x in a:\n    x += 1\nprint(a)\n```", "options": [{"id": "a", "value": "`9`"}, {"id": "b", "value": "`[2, 5, 8, 1]`"}, {"id": "c", "value": "`[2, 5, 8]`"}, {"id": "d", "value": "`[3, 6, 9]`"}], "correctId": "c", "explanation": "`x` מקבל בכל סיבוב את הערך של האיבר, ו-`x += 1` משנה רק את המשתנה `x`. הרשימה לא משתנה. כדי לקבל `[3, 6, 9]` צריך לולאה על אינדקסים ו-`a[i] += 1`.", "recap": "השמה למשתנה הלולאה לא משנה את הרשימה."},
    {"id": "C02-Q2", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד (מכפלה סקלרית)?\n```python\nu = [2, 0, -1]\nv = [3, 5, 4]\ns = 0\nfor i in range(len(u)):\n    s += u[i] * v[i]\nprint(s)\n```", "answer": 2, "tol": 0, "explain": "$2\\cdot 3+0\\cdot 5+(-1)\\cdot 4=6+0-4=2$."}, "recap": "מכפלה סקלרית: כופלים איבר איבר וסוכמים."},
    {"id": "C02-Q3", "step": {"type": "fillblank", "prompt": "השלימו את השורה החסרה כך ש-`vec_add` תחזיר את הסכום של שני וקטורים באורך שווה (למשל `vec_add([1, 2], [3, 4])` מחזירה `[4, 6]`).", "lines": ["def vec_add(u, v):", "    w = []", "    for i in range(len(u)):", "        ___", "    return w"], "blankIndex": 3, "options": [{"id": "a", "value": "        w[i] = u[i] + v[i]"}, {"id": "b", "value": "        w.append(u[i] + v[i])"}, {"id": "c", "value": "        w.append(u + v)"}, {"id": "d", "value": "        w = u + v"}], "correctId": "b", "code": true, "explain": "בכל סיבוב מוסיפים ל-`w` את סכום האיברים במקום `i`. `u + v` הוא שרשור (רשימה באורך כפול), ו-`w[i] = ...` נכשלת ב-`IndexError` כי `w` ריקה."}, "recap": "חיבור וקטורים: append של u[i] + v[i]."},
    {"id": "C02-Q4", "question": "מה ידפיס הקוד הבא?\n```python\nnums = [1, 3, 3, 5]\nfor x in nums:\n    if x == 3:\n        nums.remove(x)\nprint(nums)\n```", "options": [{"id": "a", "value": "שגיאה: `IndexError`"}, {"id": "b", "value": "`[1, 3, 3, 5]`"}, {"id": "c", "value": "`[1, 5]`"}, {"id": "d", "value": "`[1, 3, 5]`"}], "correctId": "d", "explanation": "בסיבוב השני `x` הוא ה-3 הראשון, והוא נמחק. הרשימה הופכת ל-`[1, 3, 5]`, והלולאה ממשיכה לאינדקס 2, שבו עכשיו נמצא 5. ה-3 השני דולג ונשאר. מי שעונה `[1, 5]` מניח שהלולאה רואה כל איבר; אין שגיאה, כי הלולאה פשוט נעצרת כשהרשימה נגמרת.", "recap": "מחיקה בזמן מעבר מדלגת על האיבר הבא."},
    {"id": "C02-Q5", "question": "מה ידפיס הקוד הבא?\n```python\na = [4, 9, 2, 9]\nprint(sum(a), max(a), a.index(9), 7 in a)\n```", "options": [{"id": "a", "value": "`24 9 1 False`"}, {"id": "b", "value": "`24 9 3 False`"}, {"id": "c", "value": "`23 9 1 False`"}, {"id": "d", "value": "`24 9 1 True`"}], "correctId": "a", "explanation": "הסכום הוא $4+9+2+9=24$ והמקסימום 9. `a.index(9)` מחזירה את המופע **הראשון**, באינדקס 1 (לא 3). 7 לא ברשימה, ולכן `7 in a` הוא `False`.", "recap": "index מחזירה את המופע הראשון."},
  ],
});
