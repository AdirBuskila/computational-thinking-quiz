/* algo_repr, level 6 - שערים לוגיים ומעגלים קטנים. */
COURSE_LEVEL("algo_repr", {
  id: "C06", order: 6, icon: "🔌", title: "שערים לוגיים ומעגלים קטנים",
  goal: "אחרי השלב הזה אפשר לכתוב טבלת אמת של שער, לזהות שער לפי טבלה ולחשב יציאה של מעגל קטן.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>שער לוגי מקבל ביטים ומוציא ביט. טבלאות האמת לשתי כניסות, בסדר $(A,B) = (0,0), (0,1), (1,0), (1,1)$:</p>
    <table><thead><tr><th>שער</th><th>יציאה</th><th>מתי 1</th></tr></thead>
    <tbody><tr><td>AND</td><td><code>0001</code></td><td>שתי הכניסות 1</td></tr>
    <tr><td>OR</td><td><code>0111</code></td><td>לפחות אחת 1</td></tr>
    <tr><td>XOR</td><td><code>0110</code></td><td>בדיוק אחת 1</td></tr>
    <tr><td>NAND</td><td><code>1110</code></td><td>לא שתיהן 1</td></tr>
    <tr><td>NOR</td><td><code>1000</code></td><td>שתיהן 0</td></tr></tbody></table>
    <p>NOT מקבל כניסה אחת והופך אותה: $0 \to 1$, $1 \to 0$.</p>
    <p><b>מעגל</b>: מחשבים מבפנים החוצה, קודם את הסוגריים. עם 3 כניסות יש $2^3 = 8$ צירופים.</p>
    <div class="lesson-ex">דוגמה: $(\text{NOT } A) \text{ AND } (B \text{ OR } C)$ עם $A=0, B=0, C=1$: $\text{NOT } 0 = 1$, $0 \text{ OR } 1 = 1$, ו-$1 \text{ AND } 1 = 1$.</div>
    <p>בפייתון האופרטורים <code>&amp;</code>, <code>|</code>, <code>^</code> מפעילים AND, OR, XOR על כל זוג ביטים מתאימים: <code>6 &amp; 3</code> הוא <code>110 &amp; 011 = 010</code>, כלומר 2.</p>
    <div class="lesson-rule">🔑 NAND ו-NOR הם AND ו-OR עם NOT על היציאה: הופכים כל ביט בעמודה.</div>` },
  questions: [
    {"id": "C06-Q1", "step": {"type": "text", "prompt": "כתבו את עמודת היציאה של השער NAND, ארבעה ביטים לפי סדר השורות $(0,0), (0,1), (1,0), (1,1)$.", "accept": ["1110"], "explain": "NAND הוא NOT של AND. עמודת AND היא `0001`, והופכים כל ביט: `1110`. היציאה 0 רק כששתי הכניסות 1."}, "recap": "NAND = הפוך של AND."},
    {"id": "C06-Q2", "question": "לשער עם שתי כניסות יש עמודת יציאה `0110` (בסדר $(0,0), (0,1), (1,0), (1,1)$). איזה שער זה?", "options": [{"id": "a", "value": "AND"}, {"id": "b", "value": "NAND"}, {"id": "c", "value": "OR"}, {"id": "d", "value": "XOR"}], "correctId": "d", "explanation": "היציאה 1 רק כשבדיוק כניסה אחת 1, וזו ההגדרה של XOR. OR נותן גם בשורה $(1,1)$ את 1 (`0111`), NAND נותן 1 גם ב-$(0,0)$ (`1110`), ו-AND נותן `0001`.", "recap": "XOR: בדיוק אחת 1."},
    {"id": "C06-Q3", "step": {"type": "numeric", "prompt": "מה היציאה של המעגל $(A \\text{ OR } B) \\text{ AND } (\\text{NOT } C)$ כאשר $A = 1$, $B = 0$, $C = 1$?", "answer": 0, "tol": 0, "explain": "$1 \\text{ OR } 0 = 1$, אבל $\\text{NOT } 1 = 0$, ו-$1 \\text{ AND } 0 = 0$. מי ששוכח את ה-NOT מקבל 1."}, "recap": "מחשבים מבפנים החוצה, כולל ה-NOT."},
    {"id": "C06-Q4", "step": {"type": "numeric", "prompt": "במעגל עם שלוש כניסות היציאה היא $(A \\text{ AND } (\\text{NOT } B)) \\text{ OR } C$. בכמה מתוך שמונת הצירופים של $A, B, C$ היציאה 1?", "answer": 5, "tol": 0, "explain": "כש-$C = 1$ היציאה 1 תמיד: 4 צירופים. כש-$C = 0$ צריך $A = 1$ ו-$B = 0$: עוד צירוף אחד. סך הכול 5."}, "recap": "מפצלים לפי כניסה אחת וסופרים."},
    {"id": "C06-Q5", "question": "איזה ביטוי נותן את אותה טבלת אמת כמו $\\text{NOT } (A \\text{ AND } B)$?", "options": [{"id": "a", "value": "$\\text{NOT } (A \\text{ OR } B)$"}, {"id": "b", "value": "$(\\text{NOT } A) \\text{ AND } (\\text{NOT } B)$"}, {"id": "c", "value": "$A \\text{ XOR } B$"}, {"id": "d", "value": "$(\\text{NOT } A) \\text{ OR } (\\text{NOT } B)$"}], "correctId": "d", "explanation": "$\\text{NOT } (A \\text{ AND } B)$ הוא NAND, `1110`: 0 רק כששתיהן 1. $(\\text{NOT } A) \\text{ OR } (\\text{NOT } B)$ הוא 0 רק כששתיהן 1, אותה טבלה. $(\\text{NOT } A) \\text{ AND } (\\text{NOT } B)$ ו-$\\text{NOT } (A \\text{ OR } B)$ הם NOR (`1000`), ו-XOR הוא `0110`.", "recap": "NOT של AND = OR של ההיפוכים."},
    {"id": "C06-Q6", "question": "מה ידפיס הקוד?\n```python\nprint(5 & 3, 5 | 3, 5 ^ 3)\n```", "options": [{"id": "a", "value": "`0 1 1`"}, {"id": "b", "value": "`1 7 7`"}, {"id": "c", "value": "`1 7 6`"}, {"id": "d", "value": "`8 1 6`"}], "correctId": "c", "explanation": "`5` הוא `101` ו-`3` הוא `011`. AND ביט ביט: `001` = 1. OR: `111` = 7. XOR: `110` = 6. `8` הוא $5 + 3$, לא OR.", "recap": "& | ^ פועלים ביט ביט."},
  ],
});
