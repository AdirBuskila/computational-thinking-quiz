/* lists_complexity, level 7 - השוואת פתרונות: זמן מול זיכרון */
COURSE_LEVEL("lists_complexity", {
  id: "C07", order: 7, icon: "⚖️", title: "השוואת פתרונות: זמן מול זיכרון",
  goal: "אחרי השלב הזה אפשר להשוות שני פתרונות לפי זמן ריצה וזיכרון נוסף, ולמצוא מאיזה n פתרון אחד עדיף.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>לאותה בעיה יש לרוב כמה פתרונות. משווים שני דברים:</p>
    <ul><li><b>זמן</b>: מספר הצעדים כפונקציה של $n$.</li>
    <li><b>זיכרון נוסף</b>: כמה מקום הפתרון צריך מעבר לקלט. פתרון שעובד <b>במקום</b> צריך $O(1)$; פתרון שבונה רשימה חדשה באורך $n$ צריך $O(n)$.</li></ul>
    <table><thead><tr><th>בדיקת כפילויות ברשימה</th><th>זמן</th><th>זיכרון נוסף</th></tr></thead>
    <tbody><tr><td>לולאה כפולה על כל הזוגות</td><td>$O(n^2)$</td><td>$O(1)$</td></tr>
    <tr><td><code>sorted</code> ואז השוואת שכנים</td><td>$O(n\log n)$</td><td>$O(n)$</td></tr></tbody></table>
    <p>פתרון עם סיבוכיות טובה יותר יכול להיות איטי יותר בקלטים <b>קטנים</b>, בגלל קבועים. מוצאים את נקודת החיתוך בהשוואת מספרי הצעדים:</p>
    <pre><code>n = 1
while 50 * n &gt;= n * n:
    n += 1
print(n)</code></pre>
    <p>הפלט:</p><pre><code>51</code></pre>
    <div class="lesson-ex">פתרון של $50n$ צעדים ופתרון של $n^2$ צעדים: עד $n=50$ פתרון ה-$n^2$ לא איטי יותר, ומ-$n=51$ הוא איטי יותר, ומשם הפער רק גדל.</div>
    <div class="lesson-rule">🔑 מתכון: לכל פתרון כתבו זמן וזיכרון נוסף; בקלט גדול מנצחת הסיבוכיות הנמוכה, בקלט קטן משווים את המספרים עצמם.</div>
    <div class="lesson-trap">⚠️ <code>sorted(nums)</code> יוצרת עותק, ולכן היא עולה $O(n)$ זיכרון נוסף, אבל לא משנה את <code>nums</code>.</div>` },
  questions: [
    {"id": "C07-Q1", "step": {"type": "numeric", "prompt": "פתרון A מבצע $20n+100$ צעדים ופתרון B מבצע $n^2$ צעדים. מהו ה-$n$ השלם החיובי **הקטן ביותר** שעבורו B מבצע **יותר** צעדים מ-A?", "answer": 25, "tol": 0, "explain": "עבור $n=24$: $576$ מול $580$, B עדיין לא איטי יותר. עבור $n=25$: $625$ מול $600$, B מבצע יותר צעדים. ובקטנים מ-24 הפער לטובת B עוד גדול יותר."}, "recap": "נקודת חיתוך: משווים את מספרי הצעדים עצמם."},
    {"id": "C07-Q2", "question": "מהי סיבוכיות זמן הריצה של הפונקציה, כאשר $n$ הוא אורך `nums`?\n```python\ndef prefix(nums):\n    out = []\n    s = 0\n    for x in nums:\n        s += x\n        out.append(s)\n    return out\n```", "options": [{"id": "a", "value": "$O(n\\log n)$"}, {"id": "b", "value": "$O(1)$"}, {"id": "c", "value": "$O(n^2)$"}, {"id": "d", "value": "$O(n)$"}], "correctId": "d", "explanation": "יש לולאה אחת, ובכל סיבוב עבודה קבועה: חיבור אחד ו-`append` אחד. לכן $O(n)$. מי שעונה $O(n^2)$ חושב על הגרסה שמחשבת כל סכום מחדש עם `sum`.", "recap": "סכום מצטבר: לולאה אחת, $O(n)$."},
    {"id": "C07-Q3", "question": "שתי פונקציות הופכות רשימה באורך $n$:\n```python\ndef rev_new(lst):\n    out = []\n    for i in range(len(lst) - 1, -1, -1):\n        out.append(lst[i])\n    return out\n\ndef rev_in_place(lst):\n    i, j = 0, len(lst) - 1\n    while i < j:\n        lst[i], lst[j] = lst[j], lst[i]\n        i += 1\n        j -= 1\n```\nמה נכון לגבי הזמן והזיכרון הנוסף שלהן?", "options": [{"id": "a", "value": "`rev_in_place` היא $O(\\log n)$ בזמן כי היא עוצרת באמצע; הזיכרון של שתיהן $O(1)$"}, {"id": "b", "value": "`rev_new` היא $O(n^2)$ בזמן בגלל ה-`append` בתוך הלולאה"}, {"id": "c", "value": "שתיהן צריכות $O(n)$ זיכרון נוסף, כי שתיהן עוברות על כל הרשימה"}, {"id": "d", "value": "שתיהן $O(n)$ בזמן; `rev_new` צריכה $O(n)$ זיכרון נוסף ו-`rev_in_place` רק $O(1)$"}], "correctId": "d", "explanation": "`rev_in_place` מבצעת $n/2$ החלפות, וזה עדיין $O(n)$, לא $O(\\log n)$: חצי מ-$n$ אינו חציה חוזרת. היא משתמשת רק בשני אינדקסים, $O(1)$ זיכרון. `rev_new` בונה רשימה חדשה באורך $n$, ולכן $O(n)$ זיכרון; כל `append` הוא צעד אחד, ולכן הזמן $O(n)$ ולא $O(n^2)$.", "recap": "במקום: $O(1)$ זיכרון; רשימה חדשה: $O(n)$ זיכרון."},
    {"id": "C07-Q4", "step": {"type": "numeric", "prompt": "פתרון \"כל הזוגות\" משווה כל זוג אינדקסים פעם אחת. מה ידפיס הקוד?\n```python\ndef pair_checks(n):\n    c = 0\n    for i in range(n):\n        for j in range(i + 1, n):\n            c += 1\n    return c\n\nprint(pair_checks(50))\n```", "answer": 1225, "tol": 0, "explain": "הלולאה הפנימית רצה $49+48+\\dots+0$ פעמים, כלומר $\\frac{50\\cdot 49}{2}=1225$. זה הסדר של $n^2/2$, ולכן $O(n^2)$."}, "recap": "כל הזוגות: n(n-1)/2 השוואות."},
    {"id": "C07-Q5", "question": "מה ידפיס הקוד הבא?\n```python\nnums = [5, 3, 8, 3]\ns = sorted(nums)\ndup = False\nfor i in range(len(s) - 1):\n    if s[i] == s[i + 1]:\n        dup = True\nprint(dup, nums)\n```", "options": [{"id": "a", "value": "`True [3, 3, 5, 8]`"}, {"id": "b", "value": "`False [5, 3, 8, 3]`"}, {"id": "c", "value": "`True [5, 3, 8, 3]`"}, {"id": "d", "value": "`False [3, 3, 5, 8]`"}], "correctId": "c", "explanation": "אחרי מיון הכפילויות יושבות זו ליד זו: `s` היא `[3, 3, 5, 8]`, ושני ה-3 שכנים, ולכן `dup` הוא `True`. `sorted` יצרה עותק, ו-`nums` לא השתנתה. זה המחיר בזיכרון: עותק באורך $n$.", "recap": "אחרי מיון, כפילויות הן שכנות."},
    {"id": "C07-Q6", "question": "מהי סיבוכיות זמן הריצה של הפונקציה במקרה הגרוע (אין כפילויות), כאשר $n$ הוא אורך `nums`?\n```python\ndef has_dup_sorted(nums):\n    s = sorted(nums)\n    for i in range(len(s) - 1):\n        if s[i] == s[i + 1]:\n            return True\n    return False\n```", "options": [{"id": "a", "value": "$O(n^2)$"}, {"id": "b", "value": "$O(\\log n)$"}, {"id": "c", "value": "$O(n)$"}, {"id": "d", "value": "$O(n\\log n)$"}], "correctId": "d", "explanation": "`sorted` עולה $O(n\\log n)$, והלולאה אחריה $O(n)$. מחברים, ונשאר האיבר הגדול: $O(n\\log n)$. התשובה $O(n)$ שוכחת שהמיון עצמו אינו לינארי.", "recap": "מיון ואז מעבר: $O(n \\log n)$."},
  ],
});
