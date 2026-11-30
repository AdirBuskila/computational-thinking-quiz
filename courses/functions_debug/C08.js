/* functions_debug, level 8 - boss: bank questions */
COURSE_LEVEL("functions_debug", {
  id: "C08", order: 8, icon: "🏆", title: "אתגר הפונקציות והבאגים", goal: "אחרי השלב הזה אפשר לפתור שאלות בסגנון המבחן על print מול return, משתנים מקומיים, שרשרת קריאות ובאגים בקוד של AI.",
  boss: true,
  source: "ai-verified",
  lesson: { html: String.raw`    <p>אתגר סיום: שש שאלות מבנק השאלות של הקורס. לפני שעונים, מפעילים את הכללים מהשלבים הקודמים:</p>
    <ul>
      <li>פונקציה בלי <code>return</code> מחזירה <code>None</code>, גם אם היא מדפיסה.</li>
      <li>השמה למשתנה בתוך פונקציה הופכת אותו למקומי בכולה, וקריאה שלו לפני ההשמה זורקת <code>UnboundLocalError</code>.</li>
      <li>בשרשרת קריאות מחשבים מבפנים החוצה ומחליפים כל קריאה בערך שלה.</li>
      <li><code>return</code> בתוך הלולאה מחליט אחרי האיבר הראשון.</li>
      <li>לולאה אחורה שצריכה להגיע לאינדקס 0 עוצרת ב-<code>-1</code>; <code>range</code> לא כולל את הסוף.</li>
    </ul>
    <div class="lesson-rule">🔑 בשאלות על קוד של AI: משווים את מה שהקוד עושה בפועל למה שהחוזה (או ה-AI) טוען, ומחפשים קלט שבו הם לא מסכימים.</div>` },
  questions: [
    {"bankId": "SAMP-08-Q1", "recap": "print בתוך הפונקציה מדפיס, אבל היא מחזירה None."},
    {"bankId": "SAMP-08-Q3", "recap": "השמה בפונקציה הופכת את total למקומי: UnboundLocalError."},
    {"bankId": "SAMP-08-Q5", "recap": "מבפנים החוצה: g(3) = f(2) * 2 = (4 + 9) * 2."},
    {"bankId": "SAMP-08-Q14", "recap": "return True בתוך הלולאה מחליט אחרי הזוג הראשון."},
    {"bankId": "SAMP-08-Q17", "recap": "range(len(s) - 1, 0, -1) לא מגיע לאינדקס 0."},
    {"bankId": "SAMP-07-Q7", "recap": "range לא כולל את הסוף: 0 לא מודפס."},
  ],
});
