/* recursion, level 5 - רקורסיה על מחרוזות ורשימות */
COURSE_LEVEL("recursion", {
  id: "C05", order: 5, icon: "🔤", title: "רקורסיה על מחרוזות ורשימות",
  goal: "אחרי השלב הזה אפשר לכתוב ולעקוב אחרי רקורסיה שמפרקת מחרוזת או רשימה לאיבר הראשון ולשאר.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>על מחרוזת או רשימה מפרקים ל<b>איבר הראשון</b> <code>s[0]</code> ול<b>שאר</b> <code>s[1:]</code>, שקצר ב-1. מקרה הבסיס: מחרוזת ריקה <code>""</code> או רשימה ריקה <code>[]</code>. אפשר גם להוריד משני הקצוות: <code>s[1:-1]</code>.</p>
    <pre><code>def count_a(s):
    if s == "":
        return 0
    if s[0] == "a":
        return 1 + count_a(s[1:])
    return count_a(s[1:])

print(count_a("banana"))</code></pre>
    <p>הפלט:</p><pre><code>3</code></pre>
    <p>כשהתוצאה היא רשימה, מחברים רשימות: <code>[lst[0]] + f(lst[1:])</code> שם את האיבר הראשון לפני התוצאה של השאר.</p>
    <div class="lesson-rule">🔑 מתכון: "מה עושים עם הראשון?" ו"מה מחזירה הרקורסיה על השאר?". התשובה היא שילוב של השניים.</div>
    <div class="lesson-trap">⚠️ <code>s[0]</code> על מחרוזת ריקה זורק <code>IndexError</code>, ולכן מקרה הבסיס נבדק לפני שניגשים ל-<code>s[0]</code>.</div>` },
  questions: [
    {"id": "C05-Q1", "question": "מה ידפיס הקוד הבא?\n```python\ndef mirror(s):\n    if s == \"\":\n        return \"\"\n    return s[0] + mirror(s[1:]) + s[0]\n\nprint(mirror(\"ab\"))\n```", "options": [{"id": "a", "value": "`ab`"}, {"id": "b", "value": "`baab`"}, {"id": "c", "value": "`abab`"}, {"id": "d", "value": "`abba`"}], "correctId": "d", "explanation": "`mirror(\"b\")` מחזירה `\"b\" + \"\" + \"b\"`, כלומר `bb`. `mirror(\"ab\")` עוטפת אותה ב-`a` משני הצדדים: `abba`.", "recap": "מפרקים לראשון ולשאר, ומשלבים בדרך חזרה."},
    {"id": "C05-Q2", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ndef total(lst):\n    if lst == []:\n        return 0\n    return lst[0] + total(lst[1:])\n\nprint(total([4, -1, 6, 2]))\n```", "answer": 11, "tol": 0, "explain": "$4+(-1)+6+2+0=11$. מקרה הבסיס הוא הרשימה הריקה, שסכומה 0."}, "recap": "סכום רשימה: הראשון ועוד סכום השאר."},
    {"id": "C05-Q3", "question": "מה ידפיס הקוד הבא?\n```python\ndef evens(lst):\n    if len(lst) == 0:\n        return []\n    if lst[0] % 2 == 0:\n        return [lst[0]] + evens(lst[1:])\n    return evens(lst[1:])\n\nprint(evens([3, 8, 5, 2, 6]))\n```", "options": [{"id": "a", "value": "`[3, 5]`"}, {"id": "b", "value": "`[8]`"}, {"id": "c", "value": "`[8, 2, 6]`"}, {"id": "d", "value": "`[6, 2, 8]`"}], "correctId": "c", "explanation": "הזוגיים נשמרים והאי-זוגיים מדולגים. כל זוגי נכנס **לפני** התוצאה של השאר, ולכן הסדר המקורי נשמר: `[8, 2, 6]`.", "recap": "[lst[0]] + f(lst[1:]) שומר על הסדר."},
    {"id": "C05-Q4", "step": {"type": "fillblank", "prompt": "השלימו את השורה החסרה כך ש-`is_pal(s)` תחזיר `True` בדיוק כשהמחרוזת `s` היא פלינדרום.", "lines": ["def is_pal(s):", "    if len(s) <= 1:", "        return True", "    if s[0] != s[-1]:", "        return False", "    ___"], "blankIndex": 5, "options": [{"id": "a", "value": "    return True"}, {"id": "b", "value": "    return is_pal(s[1:-1])"}, {"id": "c", "value": "    is_pal(s[1:-1])"}, {"id": "d", "value": "    return is_pal(s[1:])"}], "correctId": "b", "code": true, "explain": "אחרי שהקצוות שווים בודקים את האמצע, `s[1:-1]`. `return True` לא בודק את האמצע (`abca` יוצא פלינדרום), `s[1:]` מוריד רק את הקצה השמאלי, ובלי `return` הפונקציה מחזירה `None`."}, "recap": "פלינדרום: קצוות שווים ואמצע פלינדרום."},
    {"id": "C05-Q5", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ndef find(lst, x):\n    if lst == []:\n        return -1\n    if lst[0] == x:\n        return 0\n    r = find(lst[1:], x)\n    if r == -1:\n        return -1\n    return r + 1\n\nprint(find([5, 9, 7, 9], 9) + find([1, 2], 3))\n```", "answer": 0, "tol": 0, "explain": "`find([5, 9, 7, 9], 9)`: הראשון 5 לא מתאים, `find([9, 7, 9], 9)` מחזירה 0, ולכן מתקבל $0+1=1$ (המופע הראשון). `find([1, 2], 3)` מגיעה לרשימה ריקה ומחזירה `-1`, וה-`-1` מועבר למעלה בלי שינוי. $1+(-1)=0$."}, "recap": "אינדקס ברקורסיה: +1 על כל איבר שדולג."},
  ],
});
