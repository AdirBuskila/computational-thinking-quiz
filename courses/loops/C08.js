/* loops, level 8 - boss: bank questions */
COURSE_LEVEL("loops", {
  id: "C08", order: 8, icon: "🏆", title: "אתגר התנאים והלולאות", goal: "אחרי השלב הזה אפשר לפתור שאלות בסגנון המבחן על קיצור דרך, תנאי עצירה, לולאות ספרות, range, חיתוך וחלון מחליק.",
  boss: true,
  source: "ai-verified",
  lesson: { html: String.raw`    <p>אתגר סיום: שש שאלות מבנק השאלות של הקורס. לפני שעונים, מפעילים את הכללים מהשלבים הקודמים:</p>
    <ul>
      <li><code>and</code> עוצר כשהצד השמאלי שקר, ולכן הצד הימני לא מחושב.</li>
      <li><code>!=</code> עם צעד שמדלג מעל המטרה נותן לולאה אינסופית; <code>&gt;</code> או <code>&lt;</code> בטוחים.</li>
      <li>היפוך מספר: <code>r = r * 10 + n % 10</code> ואז <code>n //= 10</code>.</li>
      <li><code>range</code> עוצר לפני הסוף, וצעד שלילי צריך התחלה גדולה מהסוף.</li>
      <li>חיתוך <code>s[a:b:k]</code> כולל את <code>a</code> ולא את <code>b</code>.</li>
      <li>יש <code>len(s) - k + 1</code> חלונות באורך <code>k</code>.</li>
    </ul>
    <div class="lesson-rule">🔑 בכל שאלה עם לולאה בונים טבלת מעקב קצרה לפני שבוחרים תשובה.</div>` },
  questions: [
    {"bankId": "SAMP-05-Q3", "recap": "and עוצר כשהצד השמאלי שקר: אין חילוק באפס."},
    {"bankId": "SAMP-05-Q11", "recap": "n > 0 עוצר גם כשהצעד מדלג מעל 0."},
    {"bankId": "SAMP-05-Q12", "recap": "היפוך: r = r * 10 + n % 10, ואפס באמצע נשמר."},
    {"bankId": "SAMP-06-Q3", "recap": "len של range: מונים את האיברים עד לפני הסוף."},
    {"bankId": "SAMP-06-Q8", "recap": "s[4:1:-1] הולך אחורה מ-4 ועוצר לפני 1."},
    {"bankId": "SAMP-06-Q16", "recap": "יש len - k + 1 חלונות; בודקים את כולם."},
  ],
});
