/* python_primm, level 8 - אתגר הסיום: חזו את הפלט. */
COURSE_LEVEL("python_primm", {
  id: "C08", order: 8, icon: "🏆", title: "אתגר הסיום: חזו את הפלט",
  goal: "אחרי השלב הזה אפשר לפתור שאלות \"מה ידפיס הקוד\" בסגנון מבחן על חשבון, טיפוסים, קלט והדפסה.",
  boss: true,
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>אתגר סיום: שש שאלות בסגנון מבחן מהמאגר. לפני כל תשובה, חזו את הפלט ביד:</p>
    <ul>
      <li><code>//</code> מעגל כלפי מטה, גם בשליליים; <code>**</code> מימין לשמאל וחזק ממינוס אונרי.</li>
      <li>מחרוזת ועוד מספר: <code>TypeError</code>.</li>
      <li><code>input()</code> מחזירה מחרוזת; <code>int</code> רק כשממירים במפורש.</li>
      <li><code>sep</code> בין ערכים, <code>end</code> בסוף.</li>
      <li>בבאג: עוקבים אחרי הקוד שורה אחר שורה ומשווים לפלט הרצוי.</li>
    </ul>
    <div class="lesson-rule">🔑 PRIMM: קודם חוזים, רק אחר כך בוחרים.</div>` },
  questions: [
    {"bankId": "SAMP-04-Q7", "recap": "// מעגל כלפי מטה; השארית עם סימן המחלק."},
    {"bankId": "SAMP-04-Q8", "recap": "** מימין לשמאל וחזק ממינוס אונרי."},
    {"bankId": "SAMP-04-Q12", "recap": "מחרוזת ועוד מספר: TypeError."},
    {"bankId": "SAMP-04-Q16", "recap": "input() מחזירה מחרוזת; int רק במפורש."},
    {"bankId": "SAMP-04-Q17", "recap": "sep בין ערכים, end בסוף."},
    {"bankId": "SAMP-04-Q21", "recap": "עוקבים שורה אחר שורה עד שהפלט נשבר."},
  ],
});
