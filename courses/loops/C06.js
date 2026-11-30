/* loops, level 6 - for + range, strings in loops, slicing */
COURSE_LEVEL("loops", {
  id: "C06", order: 6, icon: "🔤", title: "for, range ומחרוזות", goal: "אחרי השלב הזה אפשר לפרוש range (גם עם צעד שלילי), לספור את אורכו, לעבור על מחרוזת בלולאה ולחשב חיתוכים.",
  source: "ai-verified",
  lesson: { html: String.raw`    <p><code>for x in ...:</code> מריץ את הגוף פעם אחת לכל איבר. <code>range</code> מייצר מספרים:</p>
    <ul>
      <li><code>range(5)</code>: 0, 1, 2, 3, 4. <code>range(2, 6)</code>: 2, 3, 4, 5. <b>הסוף לא כלול</b>.</li>
      <li><code>range(a, b, k)</code>: מתחילים ב-<code>a</code> וקופצים ב-<code>k</code> כל עוד לא הגענו ל-<code>b</code>. <code>range(2, 11, 3)</code>: 2, 5, 8.</li>
      <li>צעד שלילי סופר אחורה, וצריך <code>a &gt; b</code>: <code>range(5, 0, -2)</code>: 5, 3, 1. אם הכיוון לא מתאים, ה-range <b>ריק</b>: <code>range(4, 1)</code>.</li>
      <li><code>len(range(...))</code> הוא מספר האיברים. לסדרה עד 0 כולל כותבים <code>range(n - 1, -1, -1)</code>.</li>
    </ul>
    <h3>מחרוזות</h3>
    <p><code>for ch in s</code> עובר על התווים. <code>s[i]</code> הוא התו באינדקס <code>i</code> (מתחילים מ-0), ו-<code>s[-1]</code> הוא האחרון. חיתוך <code>s[a:b]</code> נותן את התווים מ-<code>a</code> עד לפני <code>b</code>; <code>s[a:b:k]</code> עם צעד; <code>s[::-1]</code> הפוכה. חיתוך שחורג מהגבולות לא זורק שגיאה, ורק <code>s[i]</code> מחוץ לטווח זורק <code>IndexError</code>.</p>
    <pre><code>s = "abc"
r = ""
for ch in s:
    r = ch + r
print(r)    # cba</code></pre>
    <div class="lesson-rule">🔑 מתכון ל-range: כותבים את האיבר הראשון, מוסיפים את הצעד שוב ושוב, ועוצרים <b>לפני</b> שמגיעים לסוף או עוברים אותו.</div>
    <div class="lesson-ex">דוגמה: <code>s = "python"</code>. <code>s[1:4]</code> הוא <code>yth</code>, <code>s[-2:]</code> הוא <code>on</code>, <code>s[::2]</code> הוא <code>pto</code>.</div>
    <div class="lesson-trap">⚠️ <code>ch + r</code> מוסיף את התו <b>לפני</b> מה שנבנה (הופך), ו-<code>r + ch</code> מוסיף אחריו (מעתיק).</div>` },
  questions: [
    {"id": "C06-Q1", "question": "מה ידפיס הקוד הבא?\n```python\nfor i in range(1, 12, 4):\n    print(i, end=\" \")\n```", "options": [{"id": "a", "value": "`1 5 9 13`"}, {"id": "b", "value": "`4 8 12`"}, {"id": "c", "value": "`1 5 9`"}, {"id": "d", "value": "`1 4 8`"}], "correctId": "c", "explanation": "מתחילים ב-1 וקופצים ב-4: 1, 5, 9. האיבר הבא, 13, כבר עובר את 12 ולכן לא נכלל. ההתחלה כלולה תמיד, ולא מתחילים מהצעד.", "recap": "range(a, b, k) מתחיל ב-a ועוצר לפני b."},
    {"id": "C06-Q2", "question": "מה ידפיס הקוד הבא?\n```python\nfor i in range(8, 0, -3):\n    print(i, end=\" \")\n```", "options": [{"id": "a", "value": "(אין פלט)"}, {"id": "b", "value": "`8 5 2 -1`"}, {"id": "c", "value": "`8 5 2 0`"}, {"id": "d", "value": "`8 5 2`"}], "correctId": "d", "explanation": "צעד שלילי סופר אחורה: 8, 5, 2. האיבר הבא הוא -1, והוא כבר מעבר ל-0, אז עוצרים. 0 לא נכלל כי הוא הסוף. ה-range אינו ריק כי ההתחלה גדולה מהסוף, כנדרש בצעד שלילי.", "recap": "בצעד שלילי סופרים אחורה ועוצרים לפני הסוף."},
    {"id": "C06-Q3", "question": "מה ידפיס הקוד הבא?\n```python\nprint(len(range(5)), len(range(2, 9, 2)), len(range(4, 1)))\n```", "options": [{"id": "a", "value": "`4 4 0`"}, {"id": "b", "value": "`5 4 0`"}, {"id": "c", "value": "`5 4 3`"}, {"id": "d", "value": "`5 3 0`"}], "correctId": "b", "explanation": "`range(5)` הוא 0 עד 4: חמישה איברים. `range(2, 9, 2)` הוא 2, 4, 6, 8: ארבעה. `range(4, 1)` ריק, כי הצעד הוא +1 וההתחלה כבר אחרי הסוף.", "recap": "range שהכיוון שלו לא מתאים לצעד הוא ריק."},
    {"id": "C06-Q4", "question": "מה ידפיס הקוד הבא?\n```python\ns = \"loops\"\nprint(s[1:3], s[-2:], s[::-1])\n```", "options": [{"id": "a", "value": "`loo ps spool`"}, {"id": "b", "value": "`oop ps spool`"}, {"id": "c", "value": "`oo ps sool`"}, {"id": "d", "value": "`oo ps spool`"}], "correctId": "d", "explanation": "`s[1:3]` הוא האינדקסים 1 ו-2: `oo` (3 לא כלול). `s[-2:]` הוא שני התווים האחרונים: `ps`. `s[::-1]` הופך את כל המחרוזת: `spool`.", "recap": "s[a:b] כולל את a ולא את b."},
    {"id": "C06-Q5", "step": {"type": "numeric", "prompt": "מה יודפס?\n```python\ns = \"mississippi\"\ncount = 0\nfor ch in s:\n    if ch == \"s\" or ch == \"p\":\n        count += 1\nprint(count)\n```", "answer": 6, "tol": 0, "explain": "במילה ארבעה `s` ושני `p`, ולכן 6. הלולאה עוברת על כל אחד מ-11 התווים ובודקת כל אחד בנפרד."}, "recap": "for ch in s עובר על כל תו, גם על חזרות."},
    {"id": "C06-Q6", "question": "מה ידפיס הקוד הבא?\n```python\ns = \"abcd\"\nr = \"\"\nfor i in range(len(s) - 1, -1, -2):\n    r = r + s[i]\nprint(r)\n```", "options": [{"id": "a", "value": "`bd`"}, {"id": "b", "value": "`ca`"}, {"id": "c", "value": "`db`"}, {"id": "d", "value": "`dcba`"}], "correctId": "c", "explanation": "`range(3, -1, -2)` נותן 3, 1. `s[3]` הוא `d` ו-`s[1]` הוא `b`, ו-`r + s[i]` מוסיף בסוף: `db`. `ca` הוא האינדקסים 2, 0, ו-`bd` היה יוצא עם `s[i] + r`.", "recap": "מפרשים את ה-range קודם, ואז את סדר ההוספה."},
  ],
});
