/* recursion, level 7 - איטרטיבי ↔ רקורסיבי, חיפוש בינארי ובדיקות */
COURSE_LEVEL("recursion", {
  id: "C07", order: 7, icon: "🔁", title: "איטרטיבי ↔ רקורסיבי, חיפוש בינארי ובדיקות",
  goal: "אחרי השלב הזה אפשר להמיר רקורסיה פשוטה ללולאה ולהפך, לעקוב אחרי חיפוש בינארי רקורסיבי ולבחור בדיקות שחושפות באג.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>רקורסיה עם קריאה אחת שמקטינה ב-1 הופכת ללולאה: <b>מקרה הבסיס</b> הוא הערך ההתחלתי, ו<b>הצעד</b> הוא גוף הלולאה. הלולאה חוסכת את מחסנית הקריאות ואת המגבלה של כאלף קריאות.</p>
    <pre><code>def fact_r(n):
    if n == 0:
        return 1
    return n * fact_r(n - 1)

def fact_i(n):
    x = 1
    for i in range(1, n + 1):
        x = x * i
    return x

print(fact_r(5), fact_i(5))</code></pre>
    <p>הפלט:</p><pre><code>120 120</code></pre>
    <p><b>חיפוש בינארי רקורסיבי</b>: במקום לולאה, כל קריאה מקבלת את הטווח <code>lo</code>, <code>hi</code> וקוראת לעצמה על החצי הנכון. מקרה הבסיס: טווח ריק (<code>lo &gt; hi</code>) מחזיר <code>-1</code>.</p>
    <pre><code>def bs(lst, t, lo, hi):
    if lo &gt; hi:
        return -1
    mid = (lo + hi) // 2
    if lst[mid] == t:
        return mid
    if lst[mid] &lt; t:
        return bs(lst, t, mid + 1, hi)
    return bs(lst, t, lo, mid - 1)

nums = [3, 6, 9, 12, 15]
print(bs(nums, 12, 0, len(nums) - 1))</code></pre>
    <p>הפלט:</p><pre><code>3</code></pre>
    <p><b>כתיבת בדיקות</b> (למשל עם <code>assert</code>) לפני שסומכים על קוד, במיוחד של כלי AI: קלט ריק, איבר אחד, ערך בהתחלה ובסוף, ערך שלא קיים, ומקרים שבהם הסדר "כמעט" נכון.</p>
    <div class="lesson-rule">🔑 מתכון: לכל בדיקה כתבו מראש את התשובה הנכונה, ורק אז הריצו את הפונקציה ובדקו.</div>
    <div class="lesson-trap">⚠️ בדיקות "קלות" (רשימה ממוינת, ערך שנמצא באמצע) עוברות גם בקוד שגוי. בדיקה טובה מכוונת למקום שבו הקוד עלול להישבר.</div>` },
  questions: [
    {"id": "C07-Q1", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ndef r(n):\n    if n == 0:\n        return 1\n    return 3 * r(n - 1)\n\ndef it(n):\n    x = 1\n    for i in range(n):\n        x = x * 3\n    return x\n\nprint(r(4) + it(2))\n```", "answer": 90, "tol": 0, "explain": "שתי הפונקציות מחשבות $3^n$: הבסיס 1 הוא הערך ההתחלתי, והכפל ב-3 הוא גוף הלולאה. $3^4+3^2=81+9=90$."}, "recap": "בסיס = ערך התחלתי, צעד = גוף הלולאה."},
    {"id": "C07-Q2", "step": {"type": "fillblank", "prompt": "הפונקציה הרקורסיבית `ds(n)` מחזירה `n % 10 + ds(n // 10)` (ו-`n` עבור $n<10$). השלימו את השורה החסרה בגרסה האיטרטיבית כך שתחזיר את סכום הספרות של $n\\ge 0$.", "lines": ["def ds_iter(n):", "    s = 0", "    while n > 0:", "        ___", "        n = n // 10", "    return s"], "blankIndex": 3, "options": [{"id": "a", "value": "        s = n % 10"}, {"id": "b", "value": "        s = s + n"}, {"id": "c", "value": "        s = s + n // 10"}, {"id": "d", "value": "        s = s + n % 10"}], "correctId": "d", "code": true, "explain": "בכל סיבוב מוסיפים את הספרה האחרונה, `n % 10`, ואז מורידים אותה. `s = n % 10` דורס את הסכום במקום לצבור, ו-`n // 10` הוא המספר בלי הספרה, לא הספרה."}, "recap": "צבירה בלולאה: s = s + ספרה."},
    {"id": "C07-Q3", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ncalls = [0]\n\ndef bs(lst, t, lo, hi):\n    calls[0] += 1\n    if lo > hi:\n        return -1\n    mid = (lo + hi) // 2\n    if lst[mid] == t:\n        return mid\n    if lst[mid] < t:\n        return bs(lst, t, mid + 1, hi)\n    return bs(lst, t, lo, mid - 1)\n\nnums = [2, 4, 6, 8, 10, 12, 14]\nbs(nums, 5, 0, len(nums) - 1)\nprint(calls[0])\n```", "answer": 4, "tol": 0, "explain": "קריאה 1: טווח 0..6, `mid=3`, 8 גדול מ-5. קריאה 2: טווח 0..2, `mid=1`, 4 קטן מ-5. קריאה 3: טווח 2..2, `mid=2`, 6 גדול מ-5. קריאה 4: טווח 2..1 ריק, מחזירה `-1`. סך הכול 4 קריאות."}, "recap": "ערך שלא נמצא: הקריאה האחרונה היא על טווח ריק."},
    {"id": "C07-Q4", "step": {"type": "findbug", "prompt": "חיפוש בינארי רקורסיבי, אבל `bs([5], 5, 0, 0)` מחזירה `-1`. באיזו שורה הבאג?", "lines": ["def bs(lst, t, lo, hi):", "    if lo >= hi:", "        return -1", "    mid = (lo + hi) // 2", "    if lst[mid] == t:", "        return mid", "    if lst[mid] < t:", "        return bs(lst, t, mid + 1, hi)", "    return bs(lst, t, lo, mid - 1)"], "bugIndex": 1, "code": true, "explain": "טווח עם איבר אחד (`lo == hi`) אינו ריק, אבל `lo >= hi` מחזיר `-1` בלי לבדוק אותו. הטווח ריק רק כש-`lo > hi`."}, "recap": "בסיס החיפוש הבינארי: lo > hi."},
    {"id": "C07-Q5", "question": "כלי AI כתב פונקציה רקורסיבית שבודקת אם רשימה ממוינת בסדר עולה:\n```python\ndef is_sorted(lst):\n    if len(lst) <= 1:\n        return True\n    if lst[0] > lst[1]:\n        return False\n    return is_sorted(lst[2:])\n```\nעל איזה מהקלטים הבאים היא מחזירה תשובה **שגויה**?", "options": [{"id": "a", "value": "`[]`"}, {"id": "b", "value": "`[2, 1]`"}, {"id": "c", "value": "`[1, 3, 2, 4]`"}, {"id": "d", "value": "`[1, 2, 3, 4]`"}], "correctId": "c", "explanation": "הצעד מקדם ב-2 (`lst[2:]`) ולכן משווה רק את הזוגות (1, 3) ו-(2, 4), ולא את הזוג (3, 2) שביניהם. על `[1, 3, 2, 4]` היא מחזירה `True`. ברשימה ריקה, ב-`[2, 1]` וברשימה ממוינת התשובה נכונה; התיקון הוא `lst[1:]`.", "recap": "בדיקה טובה מכוונת לזוג שהקוד מדלג עליו."},
  ],
});
