/* python_primm, level 4 - מחרוזות: + * len ואינדקסים. */
COURSE_LEVEL("python_primm", {
  id: "C04", order: 4, icon: "🔤", title: "מחרוזות: + * len ואינדקסים",
  goal: "אחרי השלב הזה אפשר לחזות שרשור, הכפלה, len ואינדקסים של מחרוזות, כולל אינדקס שלילי ואינדקס מחוץ לטווח.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <ul>
      <li><code>+</code> בין שתי מחרוזות משרשר: <code>"3" + "4"</code> הוא <code>"34"</code>.</li>
      <li><code>*</code> בין מחרוזת למספר שלם חוזר: <code>"ab" * 3</code> הוא <code>"ababab"</code>.</li>
      <li><code>len(s)</code> הוא מספר התווים, כולל רווחים.</li>
      <li><code>s[0]</code> הוא התו הראשון, <code>s[len(s) - 1]</code> האחרון, ו-<code>s[-1]</code> גם הוא האחרון.</li>
    </ul>
    <pre><code>s = "Python"
print(len(s), s[0], s[-1], s[2])   # 6 P n t</code></pre>
    <div class="lesson-rule">🔑 האינדקסים של מחרוזת באורך <code>n</code> הם <code>0</code> עד <code>n - 1</code>. <code>s[n]</code> זורק <code>IndexError</code>.</div>
    <div class="lesson-trap">⚠️ <code>*</code> חזק מ-<code>+</code>: <code>"a" + "b" * 2</code> הוא <code>"abb"</code>, לא <code>"abab"</code>.</div>` },
  questions: [
    {"id": "C04-Q1", "question": "מה ידפיס הקוד?\n```python\ns = \"ab\"\nprint(s + \"c\" * 3)\n```", "options": [{"id": "a", "value": "`abccc`"}, {"id": "b", "value": "`ababab`"}, {"id": "c", "value": "שגיאה: `TypeError`"}, {"id": "d", "value": "`abcabcabc`"}], "correctId": "a", "explanation": "`*` חזק מ-`+`, ולכן קודם `\"c\" * 3` = `ccc`, ואז השרשור נותן `abccc`. `abcabcabc` היה יוצא מ-`(s + \"c\") * 3`.", "recap": "* לפני +, גם במחרוזות."},
    {"id": "C04-Q2", "question": "מה ידפיס הקוד?\n```python\ns = \"hello\"\nprint(len(s), s[1], s[-2])\n```", "options": [{"id": "a", "value": "`4 e l`"}, {"id": "b", "value": "`5 h l`"}, {"id": "c", "value": "`5 e o`"}, {"id": "d", "value": "`5 e l`"}], "correctId": "d", "explanation": "`len` הוא 5. האינדקס מתחיל מ-0, ולכן `s[1]` הוא `e` (לא `h`). `s[-2]` הוא התו השני מהסוף, `l`; `o` הוא `s[-1]`.", "recap": "אינדקס מתחיל ב-0; ‎-1 הוא האחרון."},
    {"id": "C04-Q3", "question": "מה ידפיס הקוד?\n```python\ns = \"abc\"\nprint(s[3])\n```", "options": [{"id": "a", "value": "`c`"}, {"id": "b", "value": "שגיאה: `IndexError`"}, {"id": "c", "value": "שגיאה: `TypeError`"}, {"id": "d", "value": "(אין פלט)"}], "correctId": "b", "explanation": "האינדקסים של `\"abc\"` הם 0, 1, 2. `s[3]` מחוץ לטווח, ולכן נזרקת `IndexError`. התו האחרון `c` הוא `s[2]`.", "recap": "s[len(s)] מחוץ לטווח."},
    {"id": "C04-Q4", "question": "מה ידפיס הקוד?\n```python\nprint(\"3\" + \"4\", \"3\" * 4)\n```", "options": [{"id": "a", "value": "`7 3333`"}, {"id": "b", "value": "`7 12`"}, {"id": "c", "value": "`34 12`"}, {"id": "d", "value": "`34 3333`"}], "correctId": "d", "explanation": "שתי מחרוזות עם `+` משורשרות: `34`, לא 7. מחרוזת כפול מספר חוזרת: `3333`, לא 12. פייתון לא ממירה מחרוזת למספר לבד.", "recap": "מחרוזות: + משרשר, * חוזר."},
    {"id": "C04-Q5", "step": {"type": "numeric", "prompt": "מה ידפיס הקוד?\n```python\nprint(len(\"a b c\"))\n```", "answer": 5, "tol": 0, "explain": "`len` סופרת כל תו, כולל שני הרווחים: `a`, רווח, `b`, רווח, `c`. סך הכול 5, לא 3."}, "recap": "len סופרת גם רווחים."},
    {"id": "C04-Q6", "step": {"type": "findbug", "prompt": "התוכנית אמורה להדפיס את התו האחרון של המילה (`n`). באיזו שורה הבאג?", "code": true, "lines": ["word = \"python\"", "last = word[len(word)]", "print(last)"], "bugIndex": 1, "explain": "האינדקס האחרון הוא `len(word) - 1`, כלומר 5. `word[len(word)]` הוא `word[6]`, מחוץ לטווח, וזורק `IndexError`. אפשר גם `word[-1]`."}, "recap": "התו האחרון: s[len(s) - 1] או s[-1]."},
  ],
});
