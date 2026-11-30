/* loops, level 2 - if/elif/else and covering all cases */
COURSE_LEVEL("loops", {
  id: "C02", order: 2, icon: "🔀", title: "if, elif ו-else", goal: "אחרי השלב הזה אפשר לקבוע איזה ענף ירוץ בשרשרת if/elif/else, להבדיל בינה לבין כמה if נפרדים, ולבדוק שהתנאים מכסים את כל המקרים.",
  source: "ai-verified",
  lesson: { html: String.raw`    <p>שרשרת <code>if</code> / <code>elif</code> / <code>else</code> נבדקת <b>מלמעלה למטה</b>. הענף הראשון שהתנאי שלו אמת רץ, וכל השאר מדלגים. <code>else</code> רץ רק אם אף תנאי לא התקיים.</p>
    <pre><code>t = 25
if t &gt; 30:
    print("hot")
elif t &gt; 20:
    print("warm")
else:
    print("cold")</code></pre>
    <p>כאן מודפס רק <code>warm</code>. גם <code>t &gt; 10</code> היה אמת, אבל אחרי שענף אחד רץ השרשרת נגמרת.</p>
    <p>לעומת זאת, שני <code>if</code> נפרדים הם שתי שאלות נפרדות: כל אחד נבדק, ושניהם יכולים לרוץ. <code>if</code> בתוך <code>if</code> (קינון) נבדק רק אם התנאי החיצוני אמת.</p>
    <h3>כיסוי כל המקרים</h3>
    <p>מציירים את ציר הערכים ובודקים שכל ערך נופל בדיוק לענף אחד, ובמיוחד <b>ערכי הגבול</b>: אם המעבר הוא ב-10, בודקים 9, 10 ו-11.</p>
    <div class="lesson-rule">🔑 מתכון: עוברים על התנאים לפי הסדר עם הערכים הנוכחיים, מבצעים את הענף הראשון שמתקיים, ומדלגים לסוף השרשרת. בשרשרת עם <code>else</code> רץ בדיוק ענף אחד.</div>
    <div class="lesson-ex">דוגמה: עבור "קטן מ-10, 10 עד 99, 100 ומעלה" כותבים <code>if n &lt; 10</code>, אחר כך <code>elif n &lt; 100</code>, ואחר כך <code>else</code>. ה-<code>elif</code> לא צריך לבדוק <code>n &gt;= 10</code>, כי אם הגענו אליו התנאי הראשון כבר נכשל.</div>
    <div class="lesson-trap">⚠️ סדר התנאים חשוב: אם <code>score &gt;= 60</code> בא לפני <code>score &gt;= 90</code>, הענף של 90 לא ירוץ אף פעם. וגבול שנכתב עם <code>&gt;</code> במקום <code>&gt;=</code> משאיר ערך אחד בלי ענף.</div>` },
  questions: [
    {"id": "C02-Q1", "question": "מה ידפיס הקוד הבא?\n```python\nt = 25\nif t > 30:\n    print(\"hot\")\nelif t > 20:\n    print(\"warm\")\nelif t > 10:\n    print(\"mild\")\nelse:\n    print(\"cold\")\n```", "options": [{"id": "a", "value": "`mild`"}, {"id": "b", "value": "`hot`"}, {"id": "c", "value": "`warm`"}, {"id": "d", "value": "`warm`\n`mild`"}], "correctId": "c", "explanation": "`t > 30` שקר, `t > 20` אמת, ולכן מודפס `warm` והשרשרת נגמרת. `t > 10` היה אמת גם הוא, אבל `elif` נבדק רק אם כל התנאים שלפניו נכשלו.", "recap": "בשרשרת elif רץ רק הענף הראשון שמתקיים."},
    {"id": "C02-Q2", "question": "מה ידפיס הקוד הבא?\n```python\nn = 12\nif n % 2 == 0:\n    print(\"even\")\nif n % 3 == 0:\n    print(\"three\")\nelif n % 4 == 0:\n    print(\"four\")\n```", "options": [{"id": "a", "value": "`even`\n`three`\n`four`"}, {"id": "b", "value": "`even`"}, {"id": "c", "value": "`even`\n`three`"}, {"id": "d", "value": "`three`"}], "correctId": "c", "explanation": "ה-`if` הראשון עומד לבד ומדפיס `even`. ה-`if` השני פותח שרשרת חדשה: 12 מתחלק ב-3, ולכן מודפס `three` וה-`elif` מדלג, למרות ש-12 מתחלק גם ב-4.", "recap": "if נפרד נבדק תמיד; elif רק אם מה שלפניו נכשל."},
    {"id": "C02-Q3", "step": {"type": "numeric", "prompt": "מה יודפס?\n```python\nx = 7\ny = 0\nif x > 5:\n    y += 1\n    if x > 8:\n        y += 10\n    else:\n        y += 100\nelse:\n    y += 1000\nprint(y)\n```", "answer": 101, "tol": 0, "explain": "`x > 5` אמת, ולכן נכנסים: `y` נהיה 1. בפנים `x > 8` שקר, ולכן ה-`else` הפנימי מוסיף 100. ה-`else` החיצוני לא רץ. התוצאה 101."}, "recap": "if מקונן נבדק רק כשהתנאי החיצוני אמת."},
    {"id": "C02-Q4", "step": {"type": "choice", "prompt": "הקוד אמור להדפיס מילה אחת לכל מספר שלם `n` מ-0 ומעלה:\n```python\nif n < 10:\n    print(\"small\")\nelif n > 10 and n < 100:\n    print(\"medium\")\nelif n >= 100:\n    print(\"big\")\n```\nעבור איזה ערך של `n` הקוד **לא מדפיס כלום**?", "options": [{"id": "a", "value": "`100`"}, {"id": "b", "value": "`99`"}, {"id": "c", "value": "`9`"}, {"id": "d", "value": "`10`"}], "correctId": "d", "explain": "עבור 10: `n < 10` שקר, `n > 10` שקר, ו-`n >= 100` שקר. אף ענף לא רץ. 9 נופל ל-`small`, 99 ל-`medium` ו-100 ל-`big`. התיקון: `elif n < 100` (או `n >= 10`)."}, "recap": "בודקים בדיוק את ערך הגבול: > מול >= משאיר חור."},
    {"id": "C02-Q5", "question": "מה ידפיס הקוד הבא?\n```python\nx = -3\nif x:\n    print(\"A\")\nelif x < 0:\n    print(\"B\")\nelse:\n    print(\"C\")\n```", "options": [{"id": "a", "value": "`A`"}, {"id": "b", "value": "`B`"}, {"id": "c", "value": "`C`"}, {"id": "d", "value": "`A`\n`B`"}], "correctId": "a", "explanation": "`-3` אינו אפס, ולכן הוא אמת והענף הראשון מדפיס `A`. השרשרת נגמרת שם, אז `elif x < 0` לא נבדק למרות שהוא נכון. רק `0` היה מגיע ל-`else`.", "recap": "כל מספר שאינו 0 הוא אמת, גם מספר שלילי."},
  ],
});
