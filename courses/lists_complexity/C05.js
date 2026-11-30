/* lists_complexity, level 5 - חיפוש לינארי ובינארי */
COURSE_LEVEL("lists_complexity", {
  id: "C05", order: 5, icon: "🔍", title: "חיפוש לינארי ובינארי",
  goal: "אחרי השלב הזה אפשר לספור השוואות בחיפוש לינארי ולעקוב אחרי lo, hi ו-mid בחיפוש בינארי.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p><b>חיפוש לינארי</b> בודק איבר אחרי איבר: במקרה הגרוע $n$ השוואות, $O(n)$. הוא עובד גם על רשימה לא ממוינת.</p>
    <p><b>חיפוש בינארי</b> עובד רק על רשימה <b>ממוינת</b>. מחזיקים טווח <code>lo</code> עד <code>hi</code>, בודקים את האמצע <code>mid = (lo + hi) // 2</code>, וזורקים חצי בכל סיבוב. מספר הסיבובים במקרה הגרוע הוא $\lfloor\log_2 n\rfloor+1$, כלומר $O(\log n)$.</p>
    <pre><code>def bsearch(lst, target):
    lo, hi = 0, len(lst) - 1
    while lo &lt;= hi:
        mid = (lo + hi) // 2
        print(mid)
        if lst[mid] == target:
            return mid
        if lst[mid] &lt; target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

print(bsearch([2, 5, 8, 12, 16, 23, 38], 23))</code></pre>
    <p>הפלט:</p><pre><code>3
5
5</code></pre>
    <div class="lesson-ex">מעקב: <code>lo=0, hi=6</code>, <code>mid=3</code>, הערך 12 קטן מ-23 ולכן <code>lo=4</code>. אחר כך <code>mid=5</code>, הערך 23 נמצא. הודפסו 3 ו-5, ואז התוצאה 5.</div>
    <div class="lesson-rule">🔑 מתכון: כתבו טבלה עם העמודות lo, hi, mid ו-lst[mid], שורה לכל סיבוב. הלולאה נגמרת כש-<code>lo &gt; hi</code>.</div>
    <div class="lesson-trap">⚠️ על רשימה לא ממוינת חיפוש בינארי יכול "לא למצוא" ערך שנמצא בה: הוא זורק את החצי הלא נכון.</div>` },
  questions: [
    {"id": "C05-Q1", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ndef comparisons(lst, target):\n    count = 0\n    for x in lst:\n        count += 1\n        if x == target:\n            break\n    return count\n\nprint(comparisons([7, 3, 9, 4, 1], 4) + comparisons([7, 3, 9], 5))\n```", "answer": 7, "tol": 0, "explain": "4 נמצא במקום הרביעי: 4 השוואות. 5 לא נמצא, ולכן בודקים את כל 3 האיברים: 3 השוואות. יחד 7."}, "recap": "חיפוש לינארי: ערך שלא נמצא עולה n השוואות."},
    {"id": "C05-Q2", "question": "מה ידפיס הקוד הבא?\n```python\ndef bsearch(lst, target):\n    lo, hi = 0, len(lst) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        print(mid)\n        if lst[mid] == target:\n            return mid\n        if lst[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\n\nprint(bsearch([1, 3, 5, 7, 9, 11, 13, 15, 17], 4))\n```", "options": [{"id": "a", "value": "`4`\n`2`\n`1`\n`-1`"}, {"id": "b", "value": "`4`\n`1`\n`-1`"}, {"id": "c", "value": "`4`\n`1`\n`2`\n`3`\n`-1`"}, {"id": "d", "value": "`4`\n`1`\n`2`\n`-1`"}], "correctId": "d", "explanation": "סיבוב 1: `lo=0, hi=8`, `mid=4`, הערך 9 גדול מ-4, ולכן `hi=3`. סיבוב 2: `mid=1`, הערך 3 קטן מ-4, ולכן `lo=2`. סיבוב 3: `mid=2`, הערך 5 גדול מ-4, ולכן `hi=1`. עכשיו `lo > hi`, הלולאה נגמרת ומוחזר `-1`.", "recap": "בכל סיבוב: mid, השוואה, ועדכון lo או hi."},
    {"id": "C05-Q3", "step": {"type": "numeric", "prompt": "רשימה ממוינת מכילה 60 מספרים שונים. מהו מספר הסיבובים **המקסימלי** של חיפוש בינארי (כמו בשיעור) על הרשימה, כולל חיפוש של ערך שלא נמצא בה?", "answer": 6, "tol": 0, "explain": "כל סיבוב חוצה את הטווח: 60, 30, 15, 7, 3, 1. אחרי 6 סיבובים לא נשאר טווח. הנוסחה: $\\lfloor\\log_2 60\\rfloor+1=5+1=6$."}, "recap": "המקרה הגרוע של חיפוש בינארי: בערך log2(n) + 1 סיבובים."},
    {"id": "C05-Q4", "question": "מה ידפיס הקוד הבא?\n```python\ndef bsearch(lst, target):\n    lo, hi = 0, len(lst) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if lst[mid] == target:\n            return mid\n        if lst[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\n\nprint(bsearch([9, 2, 7, 4, 1], 9))\n```", "options": [{"id": "a", "value": "שגיאה: `IndexError`"}, {"id": "b", "value": "`-1`"}, {"id": "c", "value": "`2`"}, {"id": "d", "value": "`0`"}], "correctId": "b", "explanation": "הרשימה לא ממוינת. `mid=2`, הערך 7 קטן מ-9, ולכן החיפוש עובר ימינה (`lo=3`). אחר כך 4 ו-1, שניהם קטנים מ-9, ו-`lo` עובר את `hi`. מוחזר `-1`, אף ש-9 נמצא באינדקס 0. אין שגיאה: האינדקסים תמיד בטווח.", "recap": "חיפוש בינארי דורש רשימה ממוינת."},
    {"id": "C05-Q5", "step": {"type": "findbug", "prompt": "כלי AI כתב חיפוש בינארי. `bsearch([5], 5)` מחזירה `-1` במקום `0`. באיזו שורה הבאג?", "lines": ["def bsearch(lst, target):", "    lo, hi = 0, len(lst) - 1", "    while lo < hi:", "        mid = (lo + hi) // 2", "        if lst[mid] == target:", "            return mid", "        if lst[mid] < target:", "            lo = mid + 1", "        else:", "            hi = mid - 1", "    return -1"], "bugIndex": 2, "code": true, "explain": "התנאי `lo < hi` עוצר כשנשאר בטווח איבר אחד (`lo == hi`), בלי לבדוק אותו. ברשימה `[5]` הלולאה לא רצה בכלל. התיקון: `while lo <= hi:`."}, "recap": "חיפוש בינארי: while lo <= hi."},
  ],
});
