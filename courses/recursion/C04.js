/* recursion, level 4 - כמה קריאות? (פיבונאצ'י) */
COURSE_LEVEL("recursion", {
  id: "C04", order: 4, icon: "🌳", title: "כמה קריאות? (פיבונאצ'י)",
  goal: "אחרי השלב הזה אפשר לספור קריאות רקורסיביות בעזרת עץ קריאות ולהבחין בין קריאה אחת, שתי קריאות וחציה.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>מספר הקריאות תלוי במבנה הצעד:</p>
    <ul><li><b>קריאה אחת שמקטינה ב-1</b> (עצרת, חזקה): בערך $n$ קריאות.</li>
    <li><b>שתי קריאות</b> בכל צעד (פיבונאצ'י): עץ שמתפצל, ומספר הקריאות גדל <b>מעריכית</b>. אותם ערכים מחושבים שוב ושוב.</li>
    <li><b>חציה</b> של הקלט בכל קריאה: בערך $\log_2 n$ קריאות.</li></ul>
    <p>כדי לספור, מוסיפים מונה בתוך רשימה, <code>calls[0] += 1</code>, בתחילת הפונקציה.</p>
    <pre><code>calls = [0]

def fib(n):
    calls[0] += 1
    if n &lt;= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(4), calls[0])</code></pre>
    <p>הפלט:</p><pre><code>3 9</code></pre>
    <div class="lesson-ex">עץ הקריאות של <code>fib(4)</code>: היא קוראת ל-<code>fib(3)</code> ול-<code>fib(2)</code>; <code>fib(3)</code> קוראת ל-<code>fib(2)</code> ול-<code>fib(1)</code>; כל <code>fib(2)</code> קוראת ל-<code>fib(1)</code> ול-<code>fib(0)</code>. סופרים צמתים: 1 + 2 + 4 + 2 = 9.</div>
    <div class="lesson-rule">🔑 מתכון: ציירו את עץ הקריאות וספרו צמתים. ספירה לפי ערך: $C(n)=1+C(n-1)+C(n-2)$, עם $C(0)=C(1)=1$.</div>
    <div class="lesson-trap">⚠️ הקריאה הראשונה נספרת גם היא.</div>` },
  questions: [
    {"id": "C04-Q1", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ncalls = [0]\n\ndef f(n):\n    calls[0] += 1\n    if n == 0:\n        return 1\n    return n * f(n - 1)\n\nf(6)\nprint(calls[0])\n```", "answer": 7, "tol": 0, "explain": "הקריאות הן `f(6)`, `f(5)`, ..., `f(1)` ו-`f(0)`: שבע קריאות. מי ששוכח את קריאת הבסיס `f(0)` עונה 6."}, "recap": "קריאה אחת שמקטינה ב-1: n + 1 קריאות."},
    {"id": "C04-Q2", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ncalls = [0]\n\ndef fib(n):\n    calls[0] += 1\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nfib(6)\nprint(calls[0])\n```", "answer": 25, "tol": 0, "explain": "לפי $C(n)=1+C(n-1)+C(n-2)$: $C(0)=C(1)=1$, $C(2)=3$, $C(3)=5$, $C(4)=9$, $C(5)=15$, $C(6)=1+15+9=25$."}, "recap": "פיבונאצ'י: C(n) = 1 + C(n-1) + C(n-2)."},
    {"id": "C04-Q3", "step": {"type": "numeric", "prompt": "כמה פעמים מחושבת `fib(2)` בתוך החישוב של `fib(6)`? הקוד סופר זאת.\n```python\ntwos = [0]\n\ndef fib(n):\n    if n == 2:\n        twos[0] += 1\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nfib(6)\nprint(twos[0])\n```", "answer": 5, "tol": 0, "explain": "נסמן $T(n)$ = מספר הקריאות ל-`fib(2)`. $T(2)=1$, $T(3)=1$, $T(4)=T(3)+T(2)=2$, $T(5)=3$, $T(6)=5$. אותו חישוב חוזר 5 פעמים, וזו הסיבה לבזבוז."}, "recap": "בעץ של fib אותם ערכים מחושבים שוב ושוב."},
    {"id": "C04-Q4", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\ncalls = [0]\n\ndef h(n):\n    calls[0] += 1\n    if n <= 1:\n        return 0\n    return 1 + h(n // 2)\n\nh(100)\nprint(calls[0])\n```", "answer": 7, "tol": 0, "explain": "הערכים הם 100, 50, 25, 12, 6, 3, 1: שבע קריאות. הקלט נחצה בכל קריאה, ולכן מספר הקריאות הוא בערך $\\log_2 n$."}, "recap": "חציה בכל קריאה: בערך log2(n) קריאות."},
    {"id": "C04-Q5", "question": "מהי סיבוכיות זמן הריצה של `fast_power(b, n)`, כפונקציה של המעריך $n$?\n```python\ndef fast_power(b, n):\n    if n == 0:\n        return 1\n    half = fast_power(b, n // 2)\n    if n % 2 == 0:\n        return half * half\n    return half * half * b\n```", "options": [{"id": "a", "value": "$O(n^2)$"}, {"id": "b", "value": "$O(\\log n)$"}, {"id": "c", "value": "$O(1)$"}, {"id": "d", "value": "$O(n)$"}], "correctId": "b", "explanation": "כל קריאה קוראת **פעם אחת** בלבד, עם `n // 2`. המעריך נחצה עד 0, ולכן יש בערך $\\log_2 n$ קריאות. $O(n)$ הייתה התשובה לגרסה שמקטינה את `n` ב-1.", "recap": "קריאה אחת עם חציה: $O(\\log n)$."},
  ],
});
