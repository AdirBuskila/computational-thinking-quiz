window.COURSES = {
 "algo_repr": {
  "levels": [
   {
    "id": "C01",
    "order": 1,
    "icon": "📋",
    "title": "מבעיה מילולית למפרט",
    "goal": "אחרי השלב הזה אפשר להפוך בקשה מילולית של לקוח למפרט קלט ופלט, לפרק אותה לתת-בעיות בסדר נכון ולזהות מקרי קצה.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>לפני שכותבים שורת קוד, עונים על ארבע שאלות:</p>\n    <ul>\n      <li><b>מי הלקוח ומה הצורך?</b> ולפעמים: האם הוא מבקש את מה שהוא באמת צריך?</li>\n      <li><b>מפרט קלט ופלט</b>: מה נכנס (טיפוס, צורה, אילו ערכים ייתכנו) ומה יוצא.</li>\n      <li><b>פירוק לתת-בעיות</b>: כל שלב משתמש בתוצאה של קודמו, ולכן התלות קובעת את הסדר.</li>\n      <li><b>מקרי קצה</b>: קלט ריק, קצר מדי, ארוך מדי, עם תווים לא חוקיים.</li>\n    </ul>\n    <p>מה שמשתמש מקליד הוא <b>מחרוזת</b>. מספר שלם מאבד אפסים מובילים: <code>int(\"0123\")</code> הוא <code>123</code>. כדי להשלים מחרוזת קצרה באפסים משמאל מכפילים מחרוזת במספר: <code>\"0\" * 3</code> הוא <code>\"000\"</code>.</p>\n    <pre><code>s = \"4827\"\ns = \"0\" * (9 - len(s)) + s\nprint(s)       # 000004827</code></pre>\n    <div class=\"lesson-rule\">🔑 קלט שהמשתמש מקליד = מחרוזת. תשובת כן/לא = ערך אמת (<code>True</code> או <code>False</code>).</div>\n    <div class=\"lesson-ex\">דוגמה: \"בדיקת מספר זהות\" מתפרקת ל: בדיקת הקלט והשלמת אפסים, חישוב התרומה של ספרה, סכימת התרומות, בדיקת התחלקות ב-10. כל שלב צריך את תוצאת קודמו.</div>\n    <div class=\"lesson-trap\">⚠️ פתרון נכון לבעיה הלא נכונה הוא עדיין פתרון לא נכון. אם הלקוח מבקש משהו שהבדיקה לא יכולה לתת, קודם מבהירים איתו את הצורך.</div>"
    },
    "questions": [
     {
      "id": "C01-Q1",
      "question": "רוצים לכתוב פונקציה שבודקת אם מיקוד (7 ספרות) שהמשתמש הקליד בטופס תקין. מהו מפרט הקלט והפלט המתאים ביותר?",
      "options": [
       {
        "id": "a",
        "value": "קלט: מחרוזת, כפי שהמשתמש הקליד. פלט: `True` או `False`",
        "type": "text",
        "html": "קלט: מחרוזת, כפי שהמשתמש הקליד. פלט: <code class=\"tok\" dir=\"ltr\">True</code> או <code class=\"tok\" dir=\"ltr\">False</code>"
       },
       {
        "id": "b",
        "value": "קלט: מחרוזת. פלט: המיקוד המתוקן",
        "type": "text",
        "html": "קלט: מחרוזת. פלט: המיקוד המתוקן"
       },
       {
        "id": "c",
        "value": "קלט: מספר שלם. פלט: הודעה מודפסת",
        "type": "text",
        "html": "קלט: מספר שלם. פלט: הודעה מודפסת"
       },
       {
        "id": "d",
        "value": "קלט: מספר שלם. פלט: `True` או `False`",
        "type": "text",
        "html": "קלט: מספר שלם. פלט: <code class=\"tok\" dir=\"ltr\">True</code> או <code class=\"tok\" dir=\"ltr\">False</code>"
       }
      ],
      "correctId": "a",
      "explanation": "המשתמש מקליד טקסט, ולכן הקלט הוא מחרוזת: היא שומרת אפסים מובילים ויכולה להכיל גם תו לא חוקי שצריך לדחות. השאלה היא שאלת כן/לא, ולכן הפלט הוא ערך אמת. מספר שלם מאבד את האפס של `0123456`, ותיקון המיקוד אינו מה שהתבקש.",
      "recap": "קלט מוקלד = מחרוזת; כן/לא = True/False.",
      "questionHtml": "רוצים לכתוב פונקציה שבודקת אם מיקוד (7 ספרות) שהמשתמש הקליד בטופס תקין. מהו מפרט הקלט והפלט המתאים ביותר?",
      "explanationHtml": "המשתמש מקליד טקסט, ולכן הקלט הוא מחרוזת: היא שומרת אפסים מובילים ויכולה להכיל גם תו לא חוקי שצריך לדחות. השאלה היא שאלת כן/לא, ולכן הפלט הוא ערך אמת. מספר שלם מאבד את האפס של <code class=\"tok\" dir=\"ltr\">0123456</code>, ותיקון המיקוד אינו מה שהתבקש.",
      "recapHtml": "קלט מוקלד = מחרוזת; כן/לא = True/False."
     },
     {
      "id": "C01-Q2",
      "question": "שומרים מיקוד שהמשתמש הקליד.\nמה ידפיס הקוד?\n```python\nzip_text = \"0123456\"\nprint(int(zip_text))\n```",
      "options": [
       {
        "id": "a",
        "value": "`0123456`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0123456</code>"
       },
       {
        "id": "b",
        "value": "שגיאה: `ValueError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">ValueError</code>"
       },
       {
        "id": "c",
        "value": "`123456`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">123456</code>"
       },
       {
        "id": "d",
        "value": "`\"0123456\"`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">\"0123456\"</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`int` ממירה את המחרוזת למספר, ולמספר אין אפסים מובילים, ולכן מודפס `123456`. ההמרה חוקית (כל התווים ספרות), אז אין שגיאה. זו הסיבה שקלט כזה נשמר כמחרוזת.",
      "recap": "מספר שלם מאבד אפסים מובילים.",
      "questionHtml": "שומרים מיקוד שהמשתמש הקליד.<br>מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>zip_text = \"0123456\"\nprint(int(zip_text))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">int</code> ממירה את המחרוזת למספר, ולמספר אין אפסים מובילים, ולכן מודפס <code class=\"tok\" dir=\"ltr\">123456</code>. ההמרה חוקית (כל התווים ספרות), אז אין שגיאה. זו הסיבה שקלט כזה נשמר כמחרוזת.",
      "recapHtml": "מספר שלם מאבד אפסים מובילים."
     },
     {
      "id": "C01-Q3",
      "question": "משלימים מיקוד קצר ל-7 ספרות.\nמה ידפיס הקוד?\n```python\ns = \"51\"\ns = \"0\" * (7 - len(s)) + s\nprint(s)\n```",
      "options": [
       {
        "id": "a",
        "value": "`0000000051`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0000000051</code>"
       },
       {
        "id": "b",
        "value": "`0000051`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0000051</code>"
       },
       {
        "id": "c",
        "value": "`51`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">51</code>"
       },
       {
        "id": "d",
        "value": "`5100000`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5100000</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`len(s)` הוא 2, ולכן מוסיפים $7 - 2 = 5$ אפסים **משמאל** ומקבלים 7 תווים: `0000051`. התשובה `5100000` מוסיפה את האפסים מימין, ו-`0000000051` מוסיפה 7 אפסים במקום 5.",
      "recap": "משלימים אפסים משמאל עד האורך הדרוש.",
      "questionHtml": "משלימים מיקוד קצר ל-7 ספרות.<br>מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>s = \"51\"\ns = \"0\" * (7 - len(s)) + s\nprint(s)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">len(s)</code> הוא 2, ולכן מוסיפים <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>7</mn><mo>−</mo><mn>2</mn><mo>=</mo><mn>5</mn></mrow><annotation encoding=\"application/x-tex\">7 - 2 = 5</annotation></semantics></math></span> אפסים <strong>משמאל</strong> ומקבלים 7 תווים: <code class=\"tok\" dir=\"ltr\">0000051</code>. התשובה <code class=\"tok\" dir=\"ltr\">5100000</code> מוסיפה את האפסים מימין, ו-<code class=\"tok\" dir=\"ltr\">0000000051</code> מוסיפה 7 אפסים במקום 5.",
      "recapHtml": "משלימים אפסים משמאל עד האורך הדרוש."
     },
     {
      "id": "C01-Q4",
      "question": "פונקציה בודקת מספר זהות שהמשתמש הקליד. קלט קצר מ-9 ספרות היא משלימה באפסים משמאל (כמו בשיעור). עבור איזה מהקלטים היא צריכה להחזיר `False` **עוד לפני** כל חישוב של ספרת ביקורת?",
      "options": [
       {
        "id": "a",
        "value": "`4827`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4827</code>"
       },
       {
        "id": "b",
        "value": "`12a456789`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">12a456789</code>"
       },
       {
        "id": "c",
        "value": "`000000018`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">000000018</code>"
       },
       {
        "id": "d",
        "value": "`123456782`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">123456782</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`12a456789` מכיל אות, ולכן הוא נדחה מיד (ממילא `int` של אות זורקת שגיאה). `4827` קצר, אבל הוא מושלם באפסים משמאל ונבדק כרגיל. `000000018` ו-`123456782` הם 9 ספרות, ולכן עוברים לחישוב.",
      "recap": "תו שאינו ספרה, ריק או ארוך מדי: False לפני כל חישוב.",
      "questionHtml": "פונקציה בודקת מספר זהות שהמשתמש הקליד. קלט קצר מ-9 ספרות היא משלימה באפסים משמאל (כמו בשיעור). עבור איזה מהקלטים היא צריכה להחזיר <code class=\"tok\" dir=\"ltr\">False</code> <strong>עוד לפני</strong> כל חישוב של ספרת ביקורת?",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">12a456789</code> מכיל אות, ולכן הוא נדחה מיד (ממילא <code class=\"tok\" dir=\"ltr\">int</code> של אות זורקת שגיאה). <code class=\"tok\" dir=\"ltr\">4827</code> קצר, אבל הוא מושלם באפסים משמאל ונבדק כרגיל. <code class=\"tok\" dir=\"ltr\">000000018</code> ו-<code class=\"tok\" dir=\"ltr\">123456782</code> הם 9 ספרות, ולכן עוברים לחישוב.",
      "recapHtml": "תו שאינו ספרה, ריק או ארוך מדי: False לפני כל חישוב."
     },
     {
      "id": "C01-Q5",
      "step": {
       "type": "order",
       "prompt": "**מחשבון חניה:** הלקוח מקליד שעת כניסה ושעת יציאה, ומשלמים 12 ש\"ח על כל שעה שהתחילה. סדרו את תת-הבעיות לפי סדר הפתרון.",
       "lines": [
        "קריאת שתי השעות ובדיקה שהן חוקיות",
        "חישוב משך החניה בדקות",
        "חישוב מספר השעות לתשלום (שעה שהתחילה נספרת כשלמה)",
        "חישוב המחיר והדפסתו"
       ],
       "explain": "כל שלב צריך את התוצאה של קודמו: אי אפשר לחשב משך בלי קלט תקין, שעות לתשלום בלי משך, ומחיר בלי מספר השעות.",
       "promptHtml": "<strong>מחשבון חניה:</strong> הלקוח מקליד שעת כניסה ושעת יציאה, ומשלמים 12 ש\"ח על כל שעה שהתחילה. סדרו את תת-הבעיות לפי סדר הפתרון.",
       "explainHtml": "כל שלב צריך את התוצאה של קודמו: אי אפשר לחשב משך בלי קלט תקין, שעות לתשלום בלי משך, ומחיר בלי מספר השעות.",
       "linesHtml": [
        "קריאת שתי השעות ובדיקה שהן חוקיות",
        "חישוב משך החניה בדקות",
        "חישוב מספר השעות לתשלום (שעה שהתחילה נספרת כשלמה)",
        "חישוב המחיר והדפסתו"
       ]
      },
      "recap": "התלות בין תת-הבעיות קובעת את הסדר.",
      "recapHtml": "התלות בין תת-הבעיות קובעת את הסדר."
     },
     {
      "id": "C01-Q6",
      "question": "לקוח מבקש: \"תכתבו בדיקה שתוודא שכתובת המייל שאדם מקליד בטופס שייכת לו\". אתם יודעים לבדוק רק שהכתובת **בנויה נכון** (יש `@`, יש נקודה אחריו). מה הצעד הנכון?",
      "options": [
       {
        "id": "a",
        "value": "לבקש מהמשתמש להקליד את הכתובת פעמיים, וזה מוכיח בעלות",
        "type": "text",
        "html": "לבקש מהמשתמש להקליד את הכתובת פעמיים, וזה מוכיח בעלות"
       },
       {
        "id": "b",
        "value": "להבהיר ללקוח שהבדיקה תופסת רק טעויות מבנה ולא בעלות, ולברר מה הצורך האמיתי שלו",
        "type": "text",
        "html": "להבהיר ללקוח שהבדיקה תופסת רק טעויות מבנה ולא בעלות, ולברר מה הצורך האמיתי שלו"
       },
       {
        "id": "c",
        "value": "לממש את בדיקת המבנה ולמסור אותה כפתרון לבקשה",
        "type": "text",
        "html": "לממש את בדיקת המבנה ולמסור אותה כפתרון לבקשה"
       },
       {
        "id": "d",
        "value": "לסרב לבקשה, כי אי אפשר לפתור אותה",
        "type": "text",
        "html": "לסרב לבקשה, כי אי אפשר לפתור אותה"
       }
      ],
      "correctId": "b",
      "explanation": "בדיקת מבנה לא מוכיחה שהכתובת שייכת למקליד, ולכן מסירתה כפתרון פותרת בעיה אחרת. הקלדה כפולה תופסת רק טעויות הקלדה. סירוב מוחלט מוותר על הבירור: אולי הלקוח בכלל צריך רק לתפוס טעויות הקלדה.",
      "recap": "קודם מוודאים שפותרים את הבעיה הנכונה.",
      "questionHtml": "לקוח מבקש: \"תכתבו בדיקה שתוודא שכתובת המייל שאדם מקליד בטופס שייכת לו\". אתם יודעים לבדוק רק שהכתובת <strong>בנויה נכון</strong> (יש <code class=\"tok\" dir=\"ltr\">@</code>, יש נקודה אחריו). מה הצעד הנכון?",
      "explanationHtml": "בדיקת מבנה לא מוכיחה שהכתובת שייכת למקליד, ולכן מסירתה כפתרון פותרת בעיה אחרת. הקלדה כפולה תופסת רק טעויות הקלדה. סירוב מוחלט מוותר על הבירור: אולי הלקוח בכלל צריך רק לתפוס טעויות הקלדה.",
      "recapHtml": "קודם מוודאים שפותרים את הבעיה הנכונה."
     }
    ]
   },
   {
    "id": "C02",
    "order": 2,
    "icon": "🪪",
    "title": "ספרת הביקורת צעד אחר צעד",
    "goal": "אחרי השלב הזה אפשר לחשב ביד את הסכום המשוקלל של מספר זהות ולקבוע אם הוא תקין.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>למספר זהות 9 ספרות, והאחרונה היא <b>ספרת ביקורת</b>. הבדיקה:</p>\n    <ol>\n      <li>מכפילים כל ספרה, משמאל לימין, במשקל <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo separator=\"true\">,</mo><mn>2</mn><mo separator=\"true\">,</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>2</mn><mo separator=\"true\">,</mo><mo>…</mo><mo separator=\"true\">,</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">1, 2, 1, 2, \\ldots, 1</annotation></semantics></math></span> לסירוגין.</li>\n      <li>מכפלה דו-ספרתית מוחלפת בסכום ספרותיה: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>12</mn><mo>→</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">12 \\to 3</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>16</mn><mo>→</mo><mn>7</mn></mrow><annotation encoding=\"application/x-tex\">16 \\to 7</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>18</mn><mo>→</mo><mn>9</mn></mrow><annotation encoding=\"application/x-tex\">18 \\to 9</annotation></semantics></math></span>.</li>\n      <li>סוכמים את כל התרומות. המספר תקין אם ורק אם הסכום מתחלק ב-10.</li>\n    </ol>\n    <p>בפייתון, עבור מכפלה <code>p</code> (לכל היותר 18): <code>p // 10</code> היא ספרת העשרות ו-<code>p % 10</code> ספרת האחדות, ולכן התרומה היא <code>p // 10 + p % 10</code>.</p>\n    <table><thead><tr><th>ספרה</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>2</th></tr></thead>\n    <tbody><tr><td>משקל</td><td>1</td><td>2</td><td>1</td><td>2</td><td>1</td><td>2</td><td>1</td><td>2</td><td>1</td></tr>\n    <tr><td>תרומה</td><td>1</td><td>4</td><td>3</td><td>8</td><td>5</td><td>3</td><td>7</td><td>7</td><td>2</td></tr></tbody></table>\n    <div class=\"lesson-ex\">דוגמה: עבור <code>123456782</code> הסכום הוא 40, ולכן המספר תקין.</div>\n    <div class=\"lesson-trap\">⚠️ מי ששוכח להחליף 12 ו-16 בסכום ספרותיהם מקבל 58. מי שלוקח רק את ספרת האחדות (<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>16</mn><mo>→</mo><mn>6</mn></mrow><annotation encoding=\"application/x-tex\">16 \\to 6</annotation></semantics></math></span>) מקבל 38. שתי הטעויות נותנות \"לא תקין\".</div>\n    <div class=\"lesson-rule\">🔑 ספרה אחת שגויה תמיד מתגלה: במשקל 2 הספרות 0 עד 9 תורמות <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn><mo separator=\"true\">,</mo><mn>2</mn><mo separator=\"true\">,</mo><mn>4</mn><mo separator=\"true\">,</mo><mn>6</mn><mo separator=\"true\">,</mo><mn>8</mn><mo separator=\"true\">,</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>3</mn><mo separator=\"true\">,</mo><mn>5</mn><mo separator=\"true\">,</mo><mn>7</mn><mo separator=\"true\">,</mo><mn>9</mn></mrow><annotation encoding=\"application/x-tex\">0, 2, 4, 6, 8, 1, 3, 5, 7, 9</annotation></semantics></math></span>, כל אחת ערך אחר. החלפה של שתי ספרות סמוכות מתגלה כמעט תמיד, חוץ מהחלפת 0 ו-9.</div>"
    },
    "questions": [
     {
      "id": "C02-Q1",
      "step": {
       "type": "numeric",
       "prompt": "מה התרומה לסכום של הספרה 7 כשהיא במקום עם משקל 2?",
       "answer": 5,
       "tol": 0,
       "explain": "$7 \\cdot 2 = 14$, ומכפלה דו-ספרתית מוחלפת בסכום ספרותיה: $1 + 4 = 5$.",
       "promptHtml": "מה התרומה לסכום של הספרה 7 כשהיא במקום עם משקל 2?",
       "explainHtml": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>7</mn><mo>⋅</mo><mn>2</mn><mo>=</mo><mn>14</mn></mrow><annotation encoding=\"application/x-tex\">7 \\cdot 2 = 14</annotation></semantics></math></span>, ומכפלה דו-ספרתית מוחלפת בסכום ספרותיה: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mn>4</mn><mo>=</mo><mn>5</mn></mrow><annotation encoding=\"application/x-tex\">1 + 4 = 5</annotation></semantics></math></span>."
      },
      "recap": "מכפלה דו-ספרתית: סוכמים את ספרותיה.",
      "recapHtml": "מכפלה דו-ספרתית: סוכמים את ספרותיה."
     },
     {
      "id": "C02-Q2",
      "question": "מה ידפיס הקוד?\n```python\np = 9 * 2\nprint(p // 10, p % 10, p // 10 + p % 10)\n```",
      "options": [
       {
        "id": "a",
        "value": "`18 0 18`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">18 0 18</code>"
       },
       {
        "id": "b",
        "value": "`1.8 8 9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1.8 8 9</code>"
       },
       {
        "id": "c",
        "value": "`1 8 9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1 8 9</code>"
       },
       {
        "id": "d",
        "value": "`1 8 18`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1 8 18</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`p` הוא 18. `p // 10` הוא חילוק שלם, 1 (ספרת העשרות), `p % 10` הוא השארית, 8 (ספרת האחדות), וסכומן 9. `1.8` היה יוצא מ-`/`, לא מ-`//`.",
      "recap": "p // 10 + p % 10 = סכום הספרות של p.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>p = 9 * 2\nprint(p // 10, p % 10, p // 10 + p % 10)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">p</code> הוא 18. <code class=\"tok\" dir=\"ltr\">p // 10</code> הוא חילוק שלם, 1 (ספרת העשרות), <code class=\"tok\" dir=\"ltr\">p % 10</code> הוא השארית, 8 (ספרת האחדות), וסכומן 9. <code class=\"tok\" dir=\"ltr\">1.8</code> היה יוצא מ-<code class=\"tok\" dir=\"ltr\">/</code>, לא מ-<code class=\"tok\" dir=\"ltr\">//</code>.",
      "recapHtml": "p // 10 + p % 10 = סכום הספרות של p."
     },
     {
      "id": "C02-Q3",
      "step": {
       "type": "numeric",
       "prompt": "מהו הסכום המשוקלל (אחרי החלפת מכפלות דו-ספרתיות בסכום ספרותיהן) של מספר הזהות `314159265`?",
       "answer": 35,
       "tol": 0,
       "explain": "התרומות: $3, 2, 4, 2, 5, 9, 2, 3, 5$ (כאן $9 \\cdot 2 = 18 \\to 9$ ו-$6 \\cdot 2 = 12 \\to 3$). הסכום 35, ולכן המספר אינו תקין.",
       "promptHtml": "מהו הסכום המשוקלל (אחרי החלפת מכפלות דו-ספרתיות בסכום ספרותיהן) של מספר הזהות <code class=\"tok\" dir=\"ltr\">314159265</code>?",
       "explainHtml": "התרומות: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>3</mn><mo separator=\"true\">,</mo><mn>2</mn><mo separator=\"true\">,</mo><mn>4</mn><mo separator=\"true\">,</mo><mn>2</mn><mo separator=\"true\">,</mo><mn>5</mn><mo separator=\"true\">,</mo><mn>9</mn><mo separator=\"true\">,</mo><mn>2</mn><mo separator=\"true\">,</mo><mn>3</mn><mo separator=\"true\">,</mo><mn>5</mn></mrow><annotation encoding=\"application/x-tex\">3, 2, 4, 2, 5, 9, 2, 3, 5</annotation></semantics></math></span> (כאן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>9</mn><mo>⋅</mo><mn>2</mn><mo>=</mo><mn>18</mn><mo>→</mo><mn>9</mn></mrow><annotation encoding=\"application/x-tex\">9 \\cdot 2 = 18 \\to 9</annotation></semantics></math></span> ו-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>6</mn><mo>⋅</mo><mn>2</mn><mo>=</mo><mn>12</mn><mo>→</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">6 \\cdot 2 = 12 \\to 3</annotation></semantics></math></span>). הסכום 35, ולכן המספר אינו תקין."
      },
      "recap": "משקלים 1,2,1,2,... מתחילים בספרה השמאלית.",
      "recapHtml": "משקלים 1,2,1,2,... מתחילים בספרה השמאלית."
     },
     {
      "id": "C02-Q4",
      "question": "האם מספר הזהות `987654324` תקין? בחרו את הסכום המשוקלל הנכון ואת המסקנה.",
      "options": [
       {
        "id": "a",
        "value": "סכום 48, לא תקין",
        "type": "text",
        "html": "סכום 48, לא תקין"
       },
       {
        "id": "b",
        "value": "סכום 49, לא תקין",
        "type": "text",
        "html": "סכום 49, לא תקין"
       },
       {
        "id": "c",
        "value": "סכום 68, לא תקין",
        "type": "text",
        "html": "סכום 68, לא תקין"
       },
       {
        "id": "d",
        "value": "סכום 50, תקין",
        "type": "text",
        "html": "סכום 50, תקין"
       }
      ],
      "correctId": "d",
      "explanation": "התרומות: $9, 7, 7, 3, 5, 8, 3, 4, 4$ (כי $8 \\cdot 2 = 16 \\to 7$ ו-$6 \\cdot 2 = 12 \\to 3$), והסכום 50 מתחלק ב-10. סכום 68 יוצא כששוכחים להחליף את 16 ב-7 ואת 12 ב-3, סכום 48 כשלוקחים רק את ספרת האחדות שלהם, וסכום 49 כשמתחילים במשקל 2 במקום 1.",
      "recap": "סכום שמתחלק ב-10 = תקין.",
      "questionHtml": "האם מספר הזהות <code class=\"tok\" dir=\"ltr\">987654324</code> תקין? בחרו את הסכום המשוקלל הנכון ואת המסקנה.",
      "explanationHtml": "התרומות: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>9</mn><mo separator=\"true\">,</mo><mn>7</mn><mo separator=\"true\">,</mo><mn>7</mn><mo separator=\"true\">,</mo><mn>3</mn><mo separator=\"true\">,</mo><mn>5</mn><mo separator=\"true\">,</mo><mn>8</mn><mo separator=\"true\">,</mo><mn>3</mn><mo separator=\"true\">,</mo><mn>4</mn><mo separator=\"true\">,</mo><mn>4</mn></mrow><annotation encoding=\"application/x-tex\">9, 7, 7, 3, 5, 8, 3, 4, 4</annotation></semantics></math></span> (כי <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>8</mn><mo>⋅</mo><mn>2</mn><mo>=</mo><mn>16</mn><mo>→</mo><mn>7</mn></mrow><annotation encoding=\"application/x-tex\">8 \\cdot 2 = 16 \\to 7</annotation></semantics></math></span> ו-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>6</mn><mo>⋅</mo><mn>2</mn><mo>=</mo><mn>12</mn><mo>→</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">6 \\cdot 2 = 12 \\to 3</annotation></semantics></math></span>), והסכום 50 מתחלק ב-10. סכום 68 יוצא כששוכחים להחליף את 16 ב-7 ואת 12 ב-3, סכום 48 כשלוקחים רק את ספרת האחדות שלהם, וסכום 49 כשמתחילים במשקל 2 במקום 1.",
      "recapHtml": "סכום שמתחלק ב-10 = תקין."
     },
     {
      "id": "C02-Q5",
      "question": "איזו טעות הקלדה במספר זהות תקין בדיקת ספרת הביקורת **לא תמיד** תופסת?",
      "options": [
       {
        "id": "a",
        "value": "החלפת המקומות של שתי ספרות סמוכות",
        "type": "text",
        "html": "החלפת המקומות של שתי ספרות סמוכות"
       },
       {
        "id": "b",
        "value": "שינוי של ספרה אחת",
        "type": "text",
        "html": "שינוי של ספרה אחת"
       },
       {
        "id": "c",
        "value": "שינוי של הספרה הראשונה",
        "type": "text",
        "html": "שינוי של הספרה הראשונה"
       },
       {
        "id": "d",
        "value": "שינוי של ספרת הביקורת עצמה",
        "type": "text",
        "html": "שינוי של ספרת הביקורת עצמה"
       }
      ],
      "correctId": "a",
      "explanation": "החלפה של 0 ו-9 סמוכים לא משנה את הסכום (0 תורם 0 בשני המשקלים, ו-9 תורם 9 בשניהם), ולכן לא מתגלה. שינוי של ספרה אחת, בכל מקום, משנה את הסכום ב-1 עד 9 ולכן תמיד מתגלה.",
      "recap": "ספרה אחת: תמיד. החלפה סמוכה: כמעט תמיד (0 ו-9 לא).",
      "questionHtml": "איזו טעות הקלדה במספר זהות תקין בדיקת ספרת הביקורת <strong>לא תמיד</strong> תופסת?",
      "explanationHtml": "החלפה של 0 ו-9 סמוכים לא משנה את הסכום (0 תורם 0 בשני המשקלים, ו-9 תורם 9 בשניהם), ולכן לא מתגלה. שינוי של ספרה אחת, בכל מקום, משנה את הסכום ב-1 עד 9 ולכן תמיד מתגלה.",
      "recapHtml": "ספרה אחת: תמיד. החלפה סמוכה: כמעט תמיד (0 ו-9 לא)."
     }
    ]
   },
   {
    "id": "C03",
    "order": 3,
    "icon": "🧩",
    "title": "השלמת ספרת ביקורת חסרה",
    "goal": "אחרי השלב הזה אפשר לחשב את ספרת הביקורת החסרה של 8 ספרות, כולל המקרה שבו היא 0.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>נתונות 8 הספרות הראשונות. הספרה התשיעית נמצאת במקום עם משקל 1, ולכן היא תורמת בדיוק את ערכה. אם הסכום המשוקלל של 8 הספרות הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>S</mi></mrow><annotation encoding=\"application/x-tex\">S</annotation></semantics></math></span>, מחפשים ספרה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>d</mi></mrow><annotation encoding=\"application/x-tex\">d</annotation></semantics></math></span> בין 0 ל-9 כך ש-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>S</mi><mo>+</mo><mi>d</mi></mrow><annotation encoding=\"application/x-tex\">S + d</annotation></semantics></math></span> יתחלק ב-10:</p>\n    <div class=\"lesson-formula\"><span class=\"math-block\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\" display=\"block\"><semantics><mrow><mi>d</mi><mo>=</mo><mo stretchy=\"false\">(</mo><mn>10</mn><mo>−</mo><mi>S</mi><mtext> </mtext><mo lspace=\"0.22em\" rspace=\"0.22em\"><mrow><mi mathvariant=\"normal\">m</mi><mi mathvariant=\"normal\">o</mi><mi mathvariant=\"normal\">d</mi></mrow></mo><mtext> </mtext><mn>10</mn><mo stretchy=\"false\">)</mo><mtext> </mtext><mo lspace=\"0.22em\" rspace=\"0.22em\"><mrow><mi mathvariant=\"normal\">m</mi><mi mathvariant=\"normal\">o</mi><mi mathvariant=\"normal\">d</mi></mrow></mo><mtext> </mtext><mn>10</mn></mrow><annotation encoding=\"application/x-tex\">d = (10 - S \\bmod 10) \\bmod 10</annotation></semantics></math></span></div>\n    <p>בפייתון: <code>d = (10 - S % 10) % 10</code>.</p>\n    <div class=\"lesson-ex\">דוגמה: עבור <code>13579246</code> התרומות הן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo separator=\"true\">,</mo><mn>6</mn><mo separator=\"true\">,</mo><mn>5</mn><mo separator=\"true\">,</mo><mn>5</mn><mo separator=\"true\">,</mo><mn>9</mn><mo separator=\"true\">,</mo><mn>4</mn><mo separator=\"true\">,</mo><mn>4</mn><mo separator=\"true\">,</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">1, 6, 5, 5, 9, 4, 4, 3</annotation></semantics></math></span> והסכום <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>S</mi><mo>=</mo><mn>37</mn></mrow><annotation encoding=\"application/x-tex\">S = 37</annotation></semantics></math></span>. אז <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>S</mi><mtext> </mtext><mo lspace=\"0.22em\" rspace=\"0.22em\"><mrow><mi mathvariant=\"normal\">m</mi><mi mathvariant=\"normal\">o</mi><mi mathvariant=\"normal\">d</mi></mrow></mo><mtext> </mtext><mn>10</mn><mo>=</mo><mn>7</mn></mrow><annotation encoding=\"application/x-tex\">S \\bmod 10 = 7</annotation></semantics></math></span> ו-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>d</mi><mo>=</mo><mn>10</mn><mo>−</mo><mn>7</mn><mo>=</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">d = 10 - 7 = 3</annotation></semantics></math></span>, ולכן <code>135792463</code> תקין.</div>\n    <div class=\"lesson-trap\">⚠️ התשובה אינה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>S</mi><mtext> </mtext><mo lspace=\"0.22em\" rspace=\"0.22em\"><mrow><mi mathvariant=\"normal\">m</mi><mi mathvariant=\"normal\">o</mi><mi mathvariant=\"normal\">d</mi></mrow></mo><mtext> </mtext><mn>10</mn></mrow><annotation encoding=\"application/x-tex\">S \\bmod 10</annotation></semantics></math></span> (כאן 7): זה העודף מעל הכפולה של 10, לא מה שחסר עד אליה.</div>\n    <div class=\"lesson-trap\">⚠️ אם <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>S</mi></mrow><annotation encoding=\"application/x-tex\">S</annotation></semantics></math></span> כבר מתחלק ב-10, ספרת הביקורת היא 0 ולא 10. בשביל זה ה-<code>% 10</code> החיצוני.</div>\n    <p>בשאלות כאן החישוב עטוף ב<b>פונקציה</b>: <code>def check_digit(S):</code> פותח קוד שמקבל ערך בשם <code>S</code>, ו-<code>return d</code> מחזיר את התוצאה למי שקרא לו. מספיק להבין שהשורות שבפנים מחשבות את <code>d</code> מתוך <code>S</code>; פונקציות נלמד לעומק בשבוע 8.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: מחשבים את <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>S</mi></mrow><annotation encoding=\"application/x-tex\">S</annotation></semantics></math></span> של 8 הספרות, ואז משלימים לכפולה הבאה של 10.</div>"
    },
    "questions": [
     {
      "id": "C03-Q1",
      "step": {
       "type": "numeric",
       "prompt": "מהו הסכום המשוקלל $S$ של 8 הספרות `12345678`?",
       "answer": 38,
       "tol": 0,
       "explain": "התרומות: $1, 4, 3, 8, 5, 3, 7, 7$ ($12 \\to 3$ ו-$16 \\to 7$), והסכום 38.",
       "promptHtml": "מהו הסכום המשוקלל <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>S</mi></mrow><annotation encoding=\"application/x-tex\">S</annotation></semantics></math></span> של 8 הספרות <code class=\"tok\" dir=\"ltr\">12345678</code>?",
       "explainHtml": "התרומות: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo separator=\"true\">,</mo><mn>4</mn><mo separator=\"true\">,</mo><mn>3</mn><mo separator=\"true\">,</mo><mn>8</mn><mo separator=\"true\">,</mo><mn>5</mn><mo separator=\"true\">,</mo><mn>3</mn><mo separator=\"true\">,</mo><mn>7</mn><mo separator=\"true\">,</mo><mn>7</mn></mrow><annotation encoding=\"application/x-tex\">1, 4, 3, 8, 5, 3, 7, 7</annotation></semantics></math></span> (<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>12</mn><mo>→</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">12 \\to 3</annotation></semantics></math></span> ו-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>16</mn><mo>→</mo><mn>7</mn></mrow><annotation encoding=\"application/x-tex\">16 \\to 7</annotation></semantics></math></span>), והסכום 38."
      },
      "recap": "S = סכום התרומות של 8 הספרות.",
      "recapHtml": "S = סכום התרומות של 8 הספרות."
     },
     {
      "id": "C03-Q2",
      "step": {
       "type": "numeric",
       "prompt": "מהי ספרת הביקורת החסרה עבור `12345678`? (הסכום המשוקלל של 8 הספרות הוא 38.)",
       "answer": 2,
       "tol": 0,
       "explain": "$38 \\bmod 10 = 8$, ולכן חסרים $10 - 8 = 2$ עד 40. המספר המלא `123456782` תקין. התשובה 8 היא העודף, לא מה שחסר.",
       "promptHtml": "מהי ספרת הביקורת החסרה עבור <code class=\"tok\" dir=\"ltr\">12345678</code>? (הסכום המשוקלל של 8 הספרות הוא 38.)",
       "explainHtml": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>38</mn><mtext> </mtext><mo lspace=\"0.22em\" rspace=\"0.22em\"><mrow><mi mathvariant=\"normal\">m</mi><mi mathvariant=\"normal\">o</mi><mi mathvariant=\"normal\">d</mi></mrow></mo><mtext> </mtext><mn>10</mn><mo>=</mo><mn>8</mn></mrow><annotation encoding=\"application/x-tex\">38 \\bmod 10 = 8</annotation></semantics></math></span>, ולכן חסרים <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>10</mn><mo>−</mo><mn>8</mn><mo>=</mo><mn>2</mn></mrow><annotation encoding=\"application/x-tex\">10 - 8 = 2</annotation></semantics></math></span> עד 40. המספר המלא <code class=\"tok\" dir=\"ltr\">123456782</code> תקין. התשובה 8 היא העודף, לא מה שחסר."
      },
      "recap": "d = (10 - S % 10) % 10.",
      "recapHtml": "d = (10 - S % 10) % 10."
     },
     {
      "id": "C03-Q3",
      "question": "איזה ביטוי פייתון נותן את ספרת הביקורת `d` הנכונה **לכל** סכום `S` של 8 ספרות?",
      "options": [
       {
        "id": "a",
        "value": "`10 - S // 10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10 - S // 10</code>"
       },
       {
        "id": "b",
        "value": "`10 - S % 10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10 - S % 10</code>"
       },
       {
        "id": "c",
        "value": "`(10 - S % 10) % 10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">(10 - S % 10) % 10</code>"
       },
       {
        "id": "d",
        "value": "`S % 10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">S % 10</code>"
       }
      ],
      "correctId": "c",
      "explanation": "רק `(10 - S % 10) % 10` נותן תמיד ספרה בין 0 ל-9 שמשלימה לכפולה של 10. `10 - S % 10` נותן 10 כש-`S` מתחלק ב-10. `S % 10` הוא העודף ולא החסר, ו-`S // 10` הוא ספרת העשרות של הסכום ולא קשור לחסר.",
      "recap": "ה-% 10 החיצוני הופך 10 ל-0.",
      "questionHtml": "איזה ביטוי פייתון נותן את ספרת הביקורת <code class=\"tok\" dir=\"ltr\">d</code> הנכונה <strong>לכל</strong> סכום <code class=\"tok\" dir=\"ltr\">S</code> של 8 ספרות?",
      "explanationHtml": "רק <code class=\"tok\" dir=\"ltr\">(10 - S % 10) % 10</code> נותן תמיד ספרה בין 0 ל-9 שמשלימה לכפולה של 10. <code class=\"tok\" dir=\"ltr\">10 - S % 10</code> נותן 10 כש-<code class=\"tok\" dir=\"ltr\">S</code> מתחלק ב-10. <code class=\"tok\" dir=\"ltr\">S % 10</code> הוא העודף ולא החסר, ו-<code class=\"tok\" dir=\"ltr\">S // 10</code> הוא ספרת העשרות של הסכום ולא קשור לחסר.",
      "recapHtml": "ה-% 10 החיצוני הופך 10 ל-0."
     },
     {
      "id": "C03-Q4",
      "step": {
       "type": "numeric",
       "prompt": "מהי ספרת הביקורת החסרה עבור 8 הספרות `31415926`?",
       "answer": 0,
       "tol": 0,
       "explain": "התרומות: $3, 2, 4, 2, 5, 9, 2, 3$ והסכום 30, שכבר מתחלק ב-10. לכן $d = (10 - 0) \\bmod 10 = 0$, והמספר המלא הוא `314159260`. התשובה 10 אינה ספרה.",
       "promptHtml": "מהי ספרת הביקורת החסרה עבור 8 הספרות <code class=\"tok\" dir=\"ltr\">31415926</code>?",
       "explainHtml": "התרומות: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>3</mn><mo separator=\"true\">,</mo><mn>2</mn><mo separator=\"true\">,</mo><mn>4</mn><mo separator=\"true\">,</mo><mn>2</mn><mo separator=\"true\">,</mo><mn>5</mn><mo separator=\"true\">,</mo><mn>9</mn><mo separator=\"true\">,</mo><mn>2</mn><mo separator=\"true\">,</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">3, 2, 4, 2, 5, 9, 2, 3</annotation></semantics></math></span> והסכום 30, שכבר מתחלק ב-10. לכן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>d</mi><mo>=</mo><mo stretchy=\"false\">(</mo><mn>10</mn><mo>−</mo><mn>0</mn><mo stretchy=\"false\">)</mo><mtext> </mtext><mo lspace=\"0.22em\" rspace=\"0.22em\"><mrow><mi mathvariant=\"normal\">m</mi><mi mathvariant=\"normal\">o</mi><mi mathvariant=\"normal\">d</mi></mrow></mo><mtext> </mtext><mn>10</mn><mo>=</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">d = (10 - 0) \\bmod 10 = 0</annotation></semantics></math></span>, והמספר המלא הוא <code class=\"tok\" dir=\"ltr\">314159260</code>. התשובה 10 אינה ספרה."
      },
      "recap": "S מתחלק ב-10: ספרת הביקורת 0.",
      "recapHtml": "S מתחלק ב-10: ספרת הביקורת 0."
     },
     {
      "id": "C03-Q5",
      "step": {
       "type": "fillblank",
       "prompt": "השלימו את השורה החסרה כך שהפונקציה תחזיר את ספרת הביקורת עבור כל סכום `S`.",
       "code": true,
       "lines": [
        "def check_digit(S):",
        "    d = ___",
        "    return d"
       ],
       "blankIndex": 1,
       "options": [
        {
         "id": "a",
         "value": "    d = S % 10",
         "type": "text",
         "html": "    d = S % 10"
        },
        {
         "id": "b",
         "value": "    d = (S + 10) % 10",
         "type": "text",
         "html": "    d = (S + 10) % 10"
        },
        {
         "id": "c",
         "value": "    d = 10 - S % 10",
         "type": "text",
         "html": "    d = 10 - S % 10"
        },
        {
         "id": "d",
         "value": "    d = (10 - S % 10) % 10",
         "type": "text",
         "html": "    d = (10 - S % 10) % 10"
        }
       ],
       "correctId": "d",
       "explain": "רק `(10 - S % 10) % 10` משלים לכפולה הבאה של 10 ונשאר ספרה. `10 - S % 10` מחזיר 10 עבור $S = 40$. `S % 10` ו-`(S + 10) % 10` מחזירים את העודף, למשל 3 במקום 7 עבור $S = 43$.",
       "promptHtml": "השלימו את השורה החסרה כך שהפונקציה תחזיר את ספרת הביקורת עבור כל סכום <code class=\"tok\" dir=\"ltr\">S</code>.",
       "explainHtml": "רק <code class=\"tok\" dir=\"ltr\">(10 - S % 10) % 10</code> משלים לכפולה הבאה של 10 ונשאר ספרה. <code class=\"tok\" dir=\"ltr\">10 - S % 10</code> מחזיר 10 עבור <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>S</mi><mo>=</mo><mn>40</mn></mrow><annotation encoding=\"application/x-tex\">S = 40</annotation></semantics></math></span>. <code class=\"tok\" dir=\"ltr\">S % 10</code> ו-<code class=\"tok\" dir=\"ltr\">(S + 10) % 10</code> מחזירים את העודף, למשל 3 במקום 7 עבור <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>S</mi><mo>=</mo><mn>43</mn></mrow><annotation encoding=\"application/x-tex\">S = 43</annotation></semantics></math></span>.",
       "linesHtml": [
        "def check_digit(S):",
        "    d = ___",
        "    return d"
       ]
      },
      "recap": "d = (10 - S % 10) % 10.",
      "recapHtml": "d = (10 - S % 10) % 10."
     },
     {
      "id": "C03-Q6",
      "step": {
       "type": "numeric",
       "prompt": "מהי ספרת הביקורת החסרה עבור 8 הספרות `12481632` (החזקות של 2: 1, 2, 4, 8, 16, 32)?",
       "answer": 3,
       "tol": 0,
       "explain": "התרומות: $1, 4, 4, 7, 1, 3, 3, 4$ ($16 \\to 7$ ו-$12 \\to 3$), הסכום 27, וחסרים 3 עד 30. המספר המלא `124816323` תקין.",
       "promptHtml": "מהי ספרת הביקורת החסרה עבור 8 הספרות <code class=\"tok\" dir=\"ltr\">12481632</code> (החזקות של 2: 1, 2, 4, 8, 16, 32)?",
       "explainHtml": "התרומות: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo separator=\"true\">,</mo><mn>4</mn><mo separator=\"true\">,</mo><mn>4</mn><mo separator=\"true\">,</mo><mn>7</mn><mo separator=\"true\">,</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>3</mn><mo separator=\"true\">,</mo><mn>3</mn><mo separator=\"true\">,</mo><mn>4</mn></mrow><annotation encoding=\"application/x-tex\">1, 4, 4, 7, 1, 3, 3, 4</annotation></semantics></math></span> (<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>16</mn><mo>→</mo><mn>7</mn></mrow><annotation encoding=\"application/x-tex\">16 \\to 7</annotation></semantics></math></span> ו-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>12</mn><mo>→</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">12 \\to 3</annotation></semantics></math></span>), הסכום 27, וחסרים 3 עד 30. המספר המלא <code class=\"tok\" dir=\"ltr\">124816323</code> תקין."
      },
      "recap": "מחשבים S ומשלימים לכפולה הבאה של 10.",
      "recapHtml": "מחשבים S ומשלימים לכפולה הבאה של 10."
     }
    ]
   },
   {
    "id": "C04",
    "order": 4,
    "icon": "🔢",
    "title": "בינארי ועשרוני",
    "goal": "אחרי השלב הזה אפשר להמיר מספר מבינארי לעשרוני ומעשרוני לבינארי.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>בבסיס 2 יש רק שתי ספרות, 0 ו-1 (ביטים). כל מקום שווה פי 2 מהמקום שמימינו: מימין לשמאל <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo separator=\"true\">,</mo><mn>2</mn><mo separator=\"true\">,</mo><mn>4</mn><mo separator=\"true\">,</mo><mn>8</mn><mo separator=\"true\">,</mo><mn>16</mn><mo separator=\"true\">,</mo><mn>32</mn><mo separator=\"true\">,</mo><mo>…</mo></mrow><annotation encoding=\"application/x-tex\">1, 2, 4, 8, 16, 32, \\ldots</annotation></semantics></math></span></p>\n    <h3>בינארי לעשרוני</h3>\n    <p>סוכמים את ערכי המקומות שבהם יש 1. למשל <code>1011</code> הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>8</mn><mo>+</mo><mn>2</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>11</mn></mrow><annotation encoding=\"application/x-tex\">8 + 2 + 1 = 11</annotation></semantics></math></span>.</p>\n    <h3>עשרוני לבינארי: חלוקה חוזרת ב-2</h3>\n    <p>מחלקים ב-2 שוב ושוב ורושמים את השאריות, עד שהמנה 0. את השאריות קוראים <b>מהאחרונה לראשונה</b>.</p>\n    <pre><code>13 / 2 = 6  שארית 1\n 6 / 2 = 3  שארית 0\n 3 / 2 = 1  שארית 1\n 1 / 2 = 0  שארית 1     -&gt;  1101</code></pre>\n    <p>בפייתון: <code>bin(13)</code> מחזירה את המחרוזת <code>'0b1101'</code> (הקידומת <code>0b</code> מסמנת בינארי), ו-<code>int(\"1101\", 2)</code> מחזירה 13.</p>\n    <div class=\"lesson-rule\">🔑 1 ואחריו <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>k</mi></mrow><annotation encoding=\"application/x-tex\">k</annotation></semantics></math></span> אפסים בבינארי שווה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mi>k</mi></msup></mrow><annotation encoding=\"application/x-tex\">2^k</annotation></semantics></math></span>. למשל <code>1000</code> הוא 8.</div>\n    <div class=\"lesson-trap\">⚠️ השארית הראשונה היא הביט הימני (הקטן). מי שקורא את השאריות מלמעלה למטה הופך את המספר.</div>"
    },
    "questions": [
     {
      "id": "C04-Q1",
      "step": {
       "type": "numeric",
       "prompt": "מהו הערך העשרוני של המספר הבינארי `10110`?",
       "answer": 22,
       "tol": 0,
       "explain": "ערכי המקומות מימין: $1, 2, 4, 8, 16$. יש 1 במקומות 16, 4 ו-2, ולכן $16 + 4 + 2 = 22$.",
       "promptHtml": "מהו הערך העשרוני של המספר הבינארי <code class=\"tok\" dir=\"ltr\">10110</code>?",
       "explainHtml": "ערכי המקומות מימין: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo separator=\"true\">,</mo><mn>2</mn><mo separator=\"true\">,</mo><mn>4</mn><mo separator=\"true\">,</mo><mn>8</mn><mo separator=\"true\">,</mo><mn>16</mn></mrow><annotation encoding=\"application/x-tex\">1, 2, 4, 8, 16</annotation></semantics></math></span>. יש 1 במקומות 16, 4 ו-2, ולכן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>16</mn><mo>+</mo><mn>4</mn><mo>+</mo><mn>2</mn><mo>=</mo><mn>22</mn></mrow><annotation encoding=\"application/x-tex\">16 + 4 + 2 = 22</annotation></semantics></math></span>."
      },
      "recap": "בינארי לעשרוני: סוכמים ערכי מקומות שבהם 1.",
      "recapHtml": "בינארי לעשרוני: סוכמים ערכי מקומות שבהם 1."
     },
     {
      "id": "C04-Q2",
      "step": {
       "type": "text",
       "prompt": "כתבו את הייצוג הבינארי של המספר העשרוני 45 (בלי קידומת, בלי אפסים מובילים).",
       "accept": [
        "101101"
       ],
       "explain": "$45 = 32 + 8 + 4 + 1$, ולכן יש 1 במקומות 32, 8, 4, 1 ו-0 במקומות 16 ו-2: `101101`. בחלוקה חוזרת השאריות הן $1, 0, 1, 1, 0, 1$, וקוראים אותן מהסוף.",
       "promptHtml": "כתבו את הייצוג הבינארי של המספר העשרוני 45 (בלי קידומת, בלי אפסים מובילים).",
       "explainHtml": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>45</mn><mo>=</mo><mn>32</mn><mo>+</mo><mn>8</mn><mo>+</mo><mn>4</mn><mo>+</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">45 = 32 + 8 + 4 + 1</annotation></semantics></math></span>, ולכן יש 1 במקומות 32, 8, 4, 1 ו-0 במקומות 16 ו-2: <code class=\"tok\" dir=\"ltr\">101101</code>. בחלוקה חוזרת השאריות הן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo separator=\"true\">,</mo><mn>0</mn><mo separator=\"true\">,</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>0</mn><mo separator=\"true\">,</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">1, 0, 1, 1, 0, 1</annotation></semantics></math></span>, וקוראים אותן מהסוף."
      },
      "recap": "חלוקה חוזרת ב-2, קוראים שאריות מהסוף.",
      "recapHtml": "חלוקה חוזרת ב-2, קוראים שאריות מהסוף."
     },
     {
      "id": "C04-Q3",
      "question": "מהו הערך העשרוני של המספר הבינארי `100000`?",
      "options": [
       {
        "id": "a",
        "value": "`100000`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">100000</code>"
       },
       {
        "id": "b",
        "value": "`32`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">32</code>"
       },
       {
        "id": "c",
        "value": "`64`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">64</code>"
       },
       {
        "id": "d",
        "value": "`16`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">16</code>"
       }
      ],
      "correctId": "b",
      "explanation": "1 ואחריו 5 אפסים הוא $2^5 = 32$. 16 הוא $2^4$ (4 אפסים) ו-64 הוא $2^6$ (6 אפסים). `100000` הוא קריאת הספרות כאילו היו עשרוניות.",
      "recap": "1 ואחריו k אפסים = 2 בחזקת k.",
      "questionHtml": "מהו הערך העשרוני של המספר הבינארי <code class=\"tok\" dir=\"ltr\">100000</code>?",
      "explanationHtml": "1 ואחריו 5 אפסים הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mn>5</mn></msup><mo>=</mo><mn>32</mn></mrow><annotation encoding=\"application/x-tex\">2^5 = 32</annotation></semantics></math></span>. 16 הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mn>4</mn></msup></mrow><annotation encoding=\"application/x-tex\">2^4</annotation></semantics></math></span> (4 אפסים) ו-64 הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mn>6</mn></msup></mrow><annotation encoding=\"application/x-tex\">2^6</annotation></semantics></math></span> (6 אפסים). <code class=\"tok\" dir=\"ltr\">100000</code> הוא קריאת הספרות כאילו היו עשרוניות.",
      "recapHtml": "1 ואחריו k אפסים = 2 בחזקת k."
     },
     {
      "id": "C04-Q4",
      "step": {
       "type": "text",
       "prompt": "בחלוקה חוזרת של מספר ב-2 התקבלו השאריות, לפי סדר הופעתן: $1, 1, 0, 0, 1$ (והמנה האחרונה 0). מהו הייצוג הבינארי של המספר?",
       "accept": [
        "10011"
       ],
       "explain": "השארית הראשונה היא הביט הימני, ולכן קוראים מהסוף: `10011`, כלומר $16 + 2 + 1 = 19$. הקריאה `11001` מהתחלה נותנת 25, מספר אחר.",
       "promptHtml": "בחלוקה חוזרת של מספר ב-2 התקבלו השאריות, לפי סדר הופעתן: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo separator=\"true\">,</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>0</mn><mo separator=\"true\">,</mo><mn>0</mn><mo separator=\"true\">,</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">1, 1, 0, 0, 1</annotation></semantics></math></span> (והמנה האחרונה 0). מהו הייצוג הבינארי של המספר?",
       "explainHtml": "השארית הראשונה היא הביט הימני, ולכן קוראים מהסוף: <code class=\"tok\" dir=\"ltr\">10011</code>, כלומר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>16</mn><mo>+</mo><mn>2</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>19</mn></mrow><annotation encoding=\"application/x-tex\">16 + 2 + 1 = 19</annotation></semantics></math></span>. הקריאה <code class=\"tok\" dir=\"ltr\">11001</code> מהתחלה נותנת 25, מספר אחר."
      },
      "recap": "השארית הראשונה = הביט הימני.",
      "recapHtml": "השארית הראשונה = הביט הימני."
     },
     {
      "id": "C04-Q5",
      "question": "מה ידפיס הקוד?\n```python\nprint(bin(6), int(\"110\", 2) + 1)\n```",
      "options": [
       {
        "id": "a",
        "value": "`0b110 111`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0b110 111</code>"
       },
       {
        "id": "b",
        "value": "`0b110 7`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0b110 7</code>"
       },
       {
        "id": "c",
        "value": "`0b110 1101`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0b110 1101</code>"
       },
       {
        "id": "d",
        "value": "`110 7`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">110 7</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`bin(6)` מחזירה מחרוזת עם הקידומת `0b`, כלומר `0b110`. `int(\"110\", 2)` היא 6 כמספר שלם, ולכן `+ 1` נותן 7. `111` היה נכון רק אם היינו מחברים בבינארי ומדפיסים בבינארי.",
      "recap": "bin מחזירה מחרוזת עם 0b; int(s, 2) מחזירה מספר.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(bin(6), int(\"110\", 2) + 1)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">bin(6)</code> מחזירה מחרוזת עם הקידומת <code class=\"tok\" dir=\"ltr\">0b</code>, כלומר <code class=\"tok\" dir=\"ltr\">0b110</code>. <code class=\"tok\" dir=\"ltr\">int(\"110\", 2)</code> היא 6 כמספר שלם, ולכן <code class=\"tok\" dir=\"ltr\">+ 1</code> נותן 7. <code class=\"tok\" dir=\"ltr\">111</code> היה נכון רק אם היינו מחברים בבינארי ומדפיסים בבינארי.",
      "recapHtml": "bin מחזירה מחרוזת עם 0b; int(s, 2) מחזירה מספר."
     }
    ]
   },
   {
    "id": "C05",
    "order": 5,
    "icon": "➕",
    "title": "ביטים, טווחים וחיבור בינארי",
    "goal": "אחרי השלב הזה אפשר לחשב כמה ערכים נכנסים ב-k ביטים, כמה ביטים צריך, לחבר בבינארי ולקרוא הקסדצימלי.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>ב-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>k</mi></mrow><annotation encoding=\"application/x-tex\">k</annotation></semantics></math></span> ביטים יש <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mi>k</mi></msup></mrow><annotation encoding=\"application/x-tex\">2^k</annotation></semantics></math></span> צירופים שונים, ולכן אפשר לייצג <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mi>k</mi></msup></mrow><annotation encoding=\"application/x-tex\">2^k</annotation></semantics></math></span> ערכים: המספרים <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">0</annotation></semantics></math></span> עד <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mi>k</mi></msup><mo>−</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">2^k - 1</annotation></semantics></math></span>. ב-8 ביטים: 256 ערכים, הגדול 255.</p>\n    <p>כמה ביטים צריך ל-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> ערכים שונים? את ה-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>k</mi></mrow><annotation encoding=\"application/x-tex\">k</annotation></semantics></math></span> הקטן ביותר שעבורו <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mi>k</mi></msup><mo>≥</mo><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">2^k \\ge n</annotation></semantics></math></span>. ל-200 ערכים: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mn>7</mn></msup><mo>=</mo><mn>128</mn></mrow><annotation encoding=\"application/x-tex\">2^7 = 128</annotation></semantics></math></span> קטן מדי, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mn>8</mn></msup><mo>=</mo><mn>256</mn></mrow><annotation encoding=\"application/x-tex\">2^8 = 256</annotation></semantics></math></span> מספיק, ולכן 8 ביטים.</p>\n    <h3>חיבור בינארי</h3>\n    <p>מחברים מימין לשמאל כמו בעשרוני: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn><mo>+</mo><mn>0</mn><mo>=</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">0+0=0</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">0+1=1</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>10</mn></mrow><annotation encoding=\"application/x-tex\">1+1=10</annotation></semantics></math></span> (כותבים 0, נושאים 1), <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mn>1</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>11</mn></mrow><annotation encoding=\"application/x-tex\">1+1+1=11</annotation></semantics></math></span> (כותבים 1, נושאים 1).</p>\n    <pre><code>  0110      (6)\n+ 0011      (3)\n------\n  1001      (9)</code></pre>\n    <h3>הקסדצימלי (בסיס 16)</h3>\n    <p>הספרות <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">0</annotation></semantics></math></span> עד <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>9</mn></mrow><annotation encoding=\"application/x-tex\">9</annotation></semantics></math></span> ואחריהן <code>A</code>=10 עד <code>F</code>=15. כל מקום שווה פי 16: <code>2F</code> הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>2</mn><mo>⋅</mo><mn>16</mn><mo>+</mo><mn>15</mn><mo>=</mo><mn>47</mn></mrow><annotation encoding=\"application/x-tex\">2 \\cdot 16 + 15 = 47</annotation></semantics></math></span>.</p>\n    <div class=\"lesson-rule\">🔑 <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>k</mi></mrow><annotation encoding=\"application/x-tex\">k</annotation></semantics></math></span> ביטים: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mi>k</mi></msup></mrow><annotation encoding=\"application/x-tex\">2^k</annotation></semantics></math></span> ערכים, מ-0 עד <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mi>k</mi></msup><mo>−</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">2^k - 1</annotation></semantics></math></span>.</div>\n    <div class=\"lesson-trap\">⚠️ 8 ביטים נותנים 256 ערכים, אבל הגדול הוא 255 ולא 256, כי מתחילים מ-0.</div>"
    },
    "questions": [
     {
      "id": "C05-Q1",
      "step": {
       "type": "numeric",
       "prompt": "כמה ערכים שונים אפשר לייצג בעזרת 5 ביטים?",
       "answer": 32,
       "tol": 0,
       "explain": "כל ביט הוא 0 או 1, ולכן יש $2^5 = 32$ צירופים: המספרים 0 עד 31. התשובה 10 ($5 \\cdot 2$) סופרת ביטים, לא צירופים.",
       "promptHtml": "כמה ערכים שונים אפשר לייצג בעזרת 5 ביטים?",
       "explainHtml": "כל ביט הוא 0 או 1, ולכן יש <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mn>5</mn></msup><mo>=</mo><mn>32</mn></mrow><annotation encoding=\"application/x-tex\">2^5 = 32</annotation></semantics></math></span> צירופים: המספרים 0 עד 31. התשובה 10 (<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>5</mn><mo>⋅</mo><mn>2</mn></mrow><annotation encoding=\"application/x-tex\">5 \\cdot 2</annotation></semantics></math></span>) סופרת ביטים, לא צירופים."
      },
      "recap": "k ביטים: 2 בחזקת k ערכים.",
      "recapHtml": "k ביטים: 2 בחזקת k ערכים."
     },
     {
      "id": "C05-Q2",
      "step": {
       "type": "numeric",
       "prompt": "מהו המספר הגדול ביותר (אי-שלילי) שאפשר לייצג ב-6 ביטים?",
       "answer": 63,
       "tol": 0,
       "explain": "6 ביטים נותנים $2^6 = 64$ ערכים, מ-0 עד 63. הגדול הוא `111111`, כלומר $32+16+8+4+2+1 = 63$. 64 כבר דורש ביט שביעי.",
       "promptHtml": "מהו המספר הגדול ביותר (אי-שלילי) שאפשר לייצג ב-6 ביטים?",
       "explainHtml": "6 ביטים נותנים <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mn>6</mn></msup><mo>=</mo><mn>64</mn></mrow><annotation encoding=\"application/x-tex\">2^6 = 64</annotation></semantics></math></span> ערכים, מ-0 עד 63. הגדול הוא <code class=\"tok\" dir=\"ltr\">111111</code>, כלומר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>32</mn><mo>+</mo><mn>16</mn><mo>+</mo><mn>8</mn><mo>+</mo><mn>4</mn><mo>+</mo><mn>2</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>63</mn></mrow><annotation encoding=\"application/x-tex\">32+16+8+4+2+1 = 63</annotation></semantics></math></span>. 64 כבר דורש ביט שביעי."
      },
      "recap": "הגדול ב-k ביטים: 2 בחזקת k פחות 1.",
      "recapHtml": "הגדול ב-k ביטים: 2 בחזקת k פחות 1."
     },
     {
      "id": "C05-Q3",
      "step": {
       "type": "numeric",
       "prompt": "רוצים לתת לכל אחד מ-300 נגנים בתזמורת קוד בינארי שונה, כל הקודים באותו אורך. מהו מספר הביטים המינימלי?",
       "answer": 9,
       "tol": 0,
       "explain": "$2^8 = 256$ קטן מ-300, ו-$2^9 = 512$ מספיק. לכן 9 ביטים. 8 ביטים משאירים 44 נגנים בלי קוד.",
       "promptHtml": "רוצים לתת לכל אחד מ-300 נגנים בתזמורת קוד בינארי שונה, כל הקודים באותו אורך. מהו מספר הביטים המינימלי?",
       "explainHtml": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mn>8</mn></msup><mo>=</mo><mn>256</mn></mrow><annotation encoding=\"application/x-tex\">2^8 = 256</annotation></semantics></math></span> קטן מ-300, ו-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mn>9</mn></msup><mo>=</mo><mn>512</mn></mrow><annotation encoding=\"application/x-tex\">2^9 = 512</annotation></semantics></math></span> מספיק. לכן 9 ביטים. 8 ביטים משאירים 44 נגנים בלי קוד."
      },
      "recap": "הקטן ביותר שעבורו 2 בחזקת k לפחות n.",
      "recapHtml": "הקטן ביותר שעבורו 2 בחזקת k לפחות n."
     },
     {
      "id": "C05-Q4",
      "step": {
       "type": "text",
       "prompt": "חברו בבינארי: `1011 + 0111`. כתבו את התוצאה בבינארי (בלי אפסים מובילים).",
       "accept": [
        "10010"
       ],
       "explain": "מימין: $1+1 = 10$ (0, נושאים 1), $1+1+1 = 11$ (1, נושאים 1), $0+1+1 = 10$ (0, נושאים 1), $1+0+1 = 10$ (0, נושאים 1), והנשא האחרון נכתב משמאל: `10010`. בדיקה בעשרוני: $11 + 7 = 18$.",
       "promptHtml": "חברו בבינארי: <code class=\"tok\" dir=\"ltr\">1011 + 0111</code>. כתבו את התוצאה בבינארי (בלי אפסים מובילים).",
       "explainHtml": "מימין: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>10</mn></mrow><annotation encoding=\"application/x-tex\">1+1 = 10</annotation></semantics></math></span> (0, נושאים 1), <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mn>1</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>11</mn></mrow><annotation encoding=\"application/x-tex\">1+1+1 = 11</annotation></semantics></math></span> (1, נושאים 1), <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn><mo>+</mo><mn>1</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>10</mn></mrow><annotation encoding=\"application/x-tex\">0+1+1 = 10</annotation></semantics></math></span> (0, נושאים 1), <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mn>0</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>10</mn></mrow><annotation encoding=\"application/x-tex\">1+0+1 = 10</annotation></semantics></math></span> (0, נושאים 1), והנשא האחרון נכתב משמאל: <code class=\"tok\" dir=\"ltr\">10010</code>. בדיקה בעשרוני: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>11</mn><mo>+</mo><mn>7</mn><mo>=</mo><mn>18</mn></mrow><annotation encoding=\"application/x-tex\">11 + 7 = 18</annotation></semantics></math></span>."
      },
      "recap": "1+1 = 10: כותבים 0 ונושאים 1.",
      "recapHtml": "1+1 = 10: כותבים 0 ונושאים 1."
     },
     {
      "id": "C05-Q5",
      "question": "מהי תוצאת החיבור הבינארי `1101 + 1011`?",
      "options": [
       {
        "id": "a",
        "value": "`10110`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10110</code>"
       },
       {
        "id": "b",
        "value": "`11010`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">11010</code>"
       },
       {
        "id": "c",
        "value": "`11000`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">11000</code>"
       },
       {
        "id": "d",
        "value": "`2112`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2112</code>"
       }
      ],
      "correctId": "c",
      "explanation": "בעשרוני זה $13 + 11 = 24$, ו-24 בבינארי הוא `11000`. `2112` חיבר ספרה ספרה בלי נשא, כאילו זה עשרוני. `10110` (22) ו-`11010` (26) הם טעויות בנשא.",
      "recap": "חיבור בינארי עם נשא; בודקים בעשרוני.",
      "questionHtml": "מהי תוצאת החיבור הבינארי <code class=\"tok\" dir=\"ltr\">1101 + 1011</code>?",
      "explanationHtml": "בעשרוני זה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>13</mn><mo>+</mo><mn>11</mn><mo>=</mo><mn>24</mn></mrow><annotation encoding=\"application/x-tex\">13 + 11 = 24</annotation></semantics></math></span>, ו-24 בבינארי הוא <code class=\"tok\" dir=\"ltr\">11000</code>. <code class=\"tok\" dir=\"ltr\">2112</code> חיבר ספרה ספרה בלי נשא, כאילו זה עשרוני. <code class=\"tok\" dir=\"ltr\">10110</code> (22) ו-<code class=\"tok\" dir=\"ltr\">11010</code> (26) הם טעויות בנשא.",
      "recapHtml": "חיבור בינארי עם נשא; בודקים בעשרוני."
     },
     {
      "id": "C05-Q6",
      "step": {
       "type": "numeric",
       "prompt": "מהו הערך העשרוני של המספר ההקסדצימלי `1A`?",
       "answer": 26,
       "tol": 0,
       "explain": "`A` הוא 10, ולכן $1 \\cdot 16 + 10 = 26$. התשובה 110 מצמידה את 1 ו-10 כמחרוזת, ו-11 מחברת $1 + 10$ בלי ערך המקום.",
       "promptHtml": "מהו הערך העשרוני של המספר ההקסדצימלי <code class=\"tok\" dir=\"ltr\">1A</code>?",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">A</code> הוא 10, ולכן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>⋅</mo><mn>16</mn><mo>+</mo><mn>10</mn><mo>=</mo><mn>26</mn></mrow><annotation encoding=\"application/x-tex\">1 \\cdot 16 + 10 = 26</annotation></semantics></math></span>. התשובה 110 מצמידה את 1 ו-10 כמחרוזת, ו-11 מחברת <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mn>10</mn></mrow><annotation encoding=\"application/x-tex\">1 + 10</annotation></semantics></math></span> בלי ערך המקום."
      },
      "recap": "הקסדצימלי: A=10 ... F=15, כל מקום פי 16.",
      "recapHtml": "הקסדצימלי: A=10 ... F=15, כל מקום פי 16."
     }
    ]
   },
   {
    "id": "C06",
    "order": 6,
    "icon": "🔌",
    "title": "שערים לוגיים ומעגלים קטנים",
    "goal": "אחרי השלב הזה אפשר לכתוב טבלת אמת של שער, לזהות שער לפי טבלה ולחשב יציאה של מעגל קטן.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>שער לוגי מקבל ביטים ומוציא ביט. טבלאות האמת לשתי כניסות, בסדר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mi>A</mi><mo separator=\"true\">,</mo><mi>B</mi><mo stretchy=\"false\">)</mo><mo>=</mo><mo stretchy=\"false\">(</mo><mn>0</mn><mo separator=\"true\">,</mo><mn>0</mn><mo stretchy=\"false\">)</mo><mo separator=\"true\">,</mo><mo stretchy=\"false\">(</mo><mn>0</mn><mo separator=\"true\">,</mo><mn>1</mn><mo stretchy=\"false\">)</mo><mo separator=\"true\">,</mo><mo stretchy=\"false\">(</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>0</mn><mo stretchy=\"false\">)</mo><mo separator=\"true\">,</mo><mo stretchy=\"false\">(</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">(A,B) = (0,0), (0,1), (1,0), (1,1)</annotation></semantics></math></span>:</p>\n    <table><thead><tr><th>שער</th><th>יציאה</th><th>מתי 1</th></tr></thead>\n    <tbody><tr><td>AND</td><td><code>0001</code></td><td>שתי הכניסות 1</td></tr>\n    <tr><td>OR</td><td><code>0111</code></td><td>לפחות אחת 1</td></tr>\n    <tr><td>XOR</td><td><code>0110</code></td><td>בדיוק אחת 1</td></tr>\n    <tr><td>NAND</td><td><code>1110</code></td><td>לא שתיהן 1</td></tr>\n    <tr><td>NOR</td><td><code>1000</code></td><td>שתיהן 0</td></tr></tbody></table>\n    <p>NOT מקבל כניסה אחת והופך אותה: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn><mo>→</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">0 \\to 1</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>→</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">1 \\to 0</annotation></semantics></math></span>.</p>\n    <p><b>מעגל</b>: מחשבים מבפנים החוצה, קודם את הסוגריים. עם 3 כניסות יש <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mn>3</mn></msup><mo>=</mo><mn>8</mn></mrow><annotation encoding=\"application/x-tex\">2^3 = 8</annotation></semantics></math></span> צירופים.</p>\n    <div class=\"lesson-ex\">דוגמה: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mtext>NOT </mtext><mi>A</mi><mo stretchy=\"false\">)</mo><mtext> AND </mtext><mo stretchy=\"false\">(</mo><mi>B</mi><mtext> OR </mtext><mi>C</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">(\\text{NOT } A) \\text{ AND } (B \\text{ OR } C)</annotation></semantics></math></span> עם <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>A</mi><mo>=</mo><mn>0</mn><mo separator=\"true\">,</mo><mi>B</mi><mo>=</mo><mn>0</mn><mo separator=\"true\">,</mo><mi>C</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">A=0, B=0, C=1</annotation></semantics></math></span>: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mtext>NOT </mtext><mn>0</mn><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">\\text{NOT } 0 = 1</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn><mtext> OR </mtext><mn>1</mn><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">0 \\text{ OR } 1 = 1</annotation></semantics></math></span>, ו-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mtext> AND </mtext><mn>1</mn><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">1 \\text{ AND } 1 = 1</annotation></semantics></math></span>.</div>\n    <p>בפייתון האופרטורים <code>&amp;</code>, <code>|</code>, <code>^</code> מפעילים AND, OR, XOR על כל זוג ביטים מתאימים: <code>6 &amp; 3</code> הוא <code>110 &amp; 011 = 010</code>, כלומר 2.</p>\n    <div class=\"lesson-rule\">🔑 NAND ו-NOR הם AND ו-OR עם NOT על היציאה: הופכים כל ביט בעמודה.</div>"
    },
    "questions": [
     {
      "id": "C06-Q1",
      "step": {
       "type": "text",
       "prompt": "כתבו את עמודת היציאה של השער NAND, ארבעה ביטים לפי סדר השורות $(0,0), (0,1), (1,0), (1,1)$.",
       "accept": [
        "1110"
       ],
       "explain": "NAND הוא NOT של AND. עמודת AND היא `0001`, והופכים כל ביט: `1110`. היציאה 0 רק כששתי הכניסות 1.",
       "promptHtml": "כתבו את עמודת היציאה של השער NAND, ארבעה ביטים לפי סדר השורות <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mn>0</mn><mo separator=\"true\">,</mo><mn>0</mn><mo stretchy=\"false\">)</mo><mo separator=\"true\">,</mo><mo stretchy=\"false\">(</mo><mn>0</mn><mo separator=\"true\">,</mo><mn>1</mn><mo stretchy=\"false\">)</mo><mo separator=\"true\">,</mo><mo stretchy=\"false\">(</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>0</mn><mo stretchy=\"false\">)</mo><mo separator=\"true\">,</mo><mo stretchy=\"false\">(</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">(0,0), (0,1), (1,0), (1,1)</annotation></semantics></math></span>.",
       "explainHtml": "NAND הוא NOT של AND. עמודת AND היא <code class=\"tok\" dir=\"ltr\">0001</code>, והופכים כל ביט: <code class=\"tok\" dir=\"ltr\">1110</code>. היציאה 0 רק כששתי הכניסות 1."
      },
      "recap": "NAND = הפוך של AND.",
      "recapHtml": "NAND = הפוך של AND."
     },
     {
      "id": "C06-Q2",
      "question": "לשער עם שתי כניסות יש עמודת יציאה `0110` (בסדר $(0,0), (0,1), (1,0), (1,1)$). איזה שער זה?",
      "options": [
       {
        "id": "a",
        "value": "AND",
        "type": "text",
        "html": "AND"
       },
       {
        "id": "b",
        "value": "NAND",
        "type": "text",
        "html": "NAND"
       },
       {
        "id": "c",
        "value": "OR",
        "type": "text",
        "html": "OR"
       },
       {
        "id": "d",
        "value": "XOR",
        "type": "text",
        "html": "XOR"
       }
      ],
      "correctId": "d",
      "explanation": "היציאה 1 רק כשבדיוק כניסה אחת 1, וזו ההגדרה של XOR. OR נותן גם בשורה $(1,1)$ את 1 (`0111`), NAND נותן 1 גם ב-$(0,0)$ (`1110`), ו-AND נותן `0001`.",
      "recap": "XOR: בדיוק אחת 1.",
      "questionHtml": "לשער עם שתי כניסות יש עמודת יציאה <code class=\"tok\" dir=\"ltr\">0110</code> (בסדר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mn>0</mn><mo separator=\"true\">,</mo><mn>0</mn><mo stretchy=\"false\">)</mo><mo separator=\"true\">,</mo><mo stretchy=\"false\">(</mo><mn>0</mn><mo separator=\"true\">,</mo><mn>1</mn><mo stretchy=\"false\">)</mo><mo separator=\"true\">,</mo><mo stretchy=\"false\">(</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>0</mn><mo stretchy=\"false\">)</mo><mo separator=\"true\">,</mo><mo stretchy=\"false\">(</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">(0,0), (0,1), (1,0), (1,1)</annotation></semantics></math></span>). איזה שער זה?",
      "explanationHtml": "היציאה 1 רק כשבדיוק כניסה אחת 1, וזו ההגדרה של XOR. OR נותן גם בשורה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mn>1</mn><mo separator=\"true\">,</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">(1,1)</annotation></semantics></math></span> את 1 (<code class=\"tok\" dir=\"ltr\">0111</code>), NAND נותן 1 גם ב-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mn>0</mn><mo separator=\"true\">,</mo><mn>0</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">(0,0)</annotation></semantics></math></span> (<code class=\"tok\" dir=\"ltr\">1110</code>), ו-AND נותן <code class=\"tok\" dir=\"ltr\">0001</code>.",
      "recapHtml": "XOR: בדיוק אחת 1."
     },
     {
      "id": "C06-Q3",
      "step": {
       "type": "numeric",
       "prompt": "מה היציאה של המעגל $(A \\text{ OR } B) \\text{ AND } (\\text{NOT } C)$ כאשר $A = 1$, $B = 0$, $C = 1$?",
       "answer": 0,
       "tol": 0,
       "explain": "$1 \\text{ OR } 0 = 1$, אבל $\\text{NOT } 1 = 0$, ו-$1 \\text{ AND } 0 = 0$. מי ששוכח את ה-NOT מקבל 1.",
       "promptHtml": "מה היציאה של המעגל <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mi>A</mi><mtext> OR </mtext><mi>B</mi><mo stretchy=\"false\">)</mo><mtext> AND </mtext><mo stretchy=\"false\">(</mo><mtext>NOT </mtext><mi>C</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">(A \\text{ OR } B) \\text{ AND } (\\text{NOT } C)</annotation></semantics></math></span> כאשר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>A</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">A = 1</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>B</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">B = 0</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">C = 1</annotation></semantics></math></span>?",
       "explainHtml": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mtext> OR </mtext><mn>0</mn><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">1 \\text{ OR } 0 = 1</annotation></semantics></math></span>, אבל <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mtext>NOT </mtext><mn>1</mn><mo>=</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">\\text{NOT } 1 = 0</annotation></semantics></math></span>, ו-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mtext> AND </mtext><mn>0</mn><mo>=</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">1 \\text{ AND } 0 = 0</annotation></semantics></math></span>. מי ששוכח את ה-NOT מקבל 1."
      },
      "recap": "מחשבים מבפנים החוצה, כולל ה-NOT.",
      "recapHtml": "מחשבים מבפנים החוצה, כולל ה-NOT."
     },
     {
      "id": "C06-Q4",
      "step": {
       "type": "numeric",
       "prompt": "במעגל עם שלוש כניסות היציאה היא $(A \\text{ AND } (\\text{NOT } B)) \\text{ OR } C$. בכמה מתוך שמונת הצירופים של $A, B, C$ היציאה 1?",
       "answer": 5,
       "tol": 0,
       "explain": "כש-$C = 1$ היציאה 1 תמיד: 4 צירופים. כש-$C = 0$ צריך $A = 1$ ו-$B = 0$: עוד צירוף אחד. סך הכול 5.",
       "promptHtml": "במעגל עם שלוש כניסות היציאה היא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mi>A</mi><mtext> AND </mtext><mo stretchy=\"false\">(</mo><mtext>NOT </mtext><mi>B</mi><mo stretchy=\"false\">)</mo><mo stretchy=\"false\">)</mo><mtext> OR </mtext><mi>C</mi></mrow><annotation encoding=\"application/x-tex\">(A \\text{ AND } (\\text{NOT } B)) \\text{ OR } C</annotation></semantics></math></span>. בכמה מתוך שמונת הצירופים של <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>A</mi><mo separator=\"true\">,</mo><mi>B</mi><mo separator=\"true\">,</mo><mi>C</mi></mrow><annotation encoding=\"application/x-tex\">A, B, C</annotation></semantics></math></span> היציאה 1?",
       "explainHtml": "כש-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">C = 1</annotation></semantics></math></span> היציאה 1 תמיד: 4 צירופים. כש-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">C = 0</annotation></semantics></math></span> צריך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>A</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">A = 1</annotation></semantics></math></span> ו-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>B</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">B = 0</annotation></semantics></math></span>: עוד צירוף אחד. סך הכול 5."
      },
      "recap": "מפצלים לפי כניסה אחת וסופרים.",
      "recapHtml": "מפצלים לפי כניסה אחת וסופרים."
     },
     {
      "id": "C06-Q5",
      "question": "איזה ביטוי נותן את אותה טבלת אמת כמו $\\text{NOT } (A \\text{ AND } B)$?",
      "options": [
       {
        "id": "a",
        "value": "$\\text{NOT } (A \\text{ OR } B)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mtext>NOT </mtext><mo stretchy=\"false\">(</mo><mi>A</mi><mtext> OR </mtext><mi>B</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">\\text{NOT } (A \\text{ OR } B)</annotation></semantics></math></span>"
       },
       {
        "id": "b",
        "value": "$(\\text{NOT } A) \\text{ AND } (\\text{NOT } B)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mtext>NOT </mtext><mi>A</mi><mo stretchy=\"false\">)</mo><mtext> AND </mtext><mo stretchy=\"false\">(</mo><mtext>NOT </mtext><mi>B</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">(\\text{NOT } A) \\text{ AND } (\\text{NOT } B)</annotation></semantics></math></span>"
       },
       {
        "id": "c",
        "value": "$A \\text{ XOR } B$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>A</mi><mtext> XOR </mtext><mi>B</mi></mrow><annotation encoding=\"application/x-tex\">A \\text{ XOR } B</annotation></semantics></math></span>"
       },
       {
        "id": "d",
        "value": "$(\\text{NOT } A) \\text{ OR } (\\text{NOT } B)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mtext>NOT </mtext><mi>A</mi><mo stretchy=\"false\">)</mo><mtext> OR </mtext><mo stretchy=\"false\">(</mo><mtext>NOT </mtext><mi>B</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">(\\text{NOT } A) \\text{ OR } (\\text{NOT } B)</annotation></semantics></math></span>"
       }
      ],
      "correctId": "d",
      "explanation": "$\\text{NOT } (A \\text{ AND } B)$ הוא NAND, `1110`: 0 רק כששתיהן 1. $(\\text{NOT } A) \\text{ OR } (\\text{NOT } B)$ הוא 0 רק כששתיהן 1, אותה טבלה. $(\\text{NOT } A) \\text{ AND } (\\text{NOT } B)$ ו-$\\text{NOT } (A \\text{ OR } B)$ הם NOR (`1000`), ו-XOR הוא `0110`.",
      "recap": "NOT של AND = OR של ההיפוכים.",
      "questionHtml": "איזה ביטוי נותן את אותה טבלת אמת כמו <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mtext>NOT </mtext><mo stretchy=\"false\">(</mo><mi>A</mi><mtext> AND </mtext><mi>B</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">\\text{NOT } (A \\text{ AND } B)</annotation></semantics></math></span>?",
      "explanationHtml": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mtext>NOT </mtext><mo stretchy=\"false\">(</mo><mi>A</mi><mtext> AND </mtext><mi>B</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">\\text{NOT } (A \\text{ AND } B)</annotation></semantics></math></span> הוא NAND, <code class=\"tok\" dir=\"ltr\">1110</code>: 0 רק כששתיהן 1. <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mtext>NOT </mtext><mi>A</mi><mo stretchy=\"false\">)</mo><mtext> OR </mtext><mo stretchy=\"false\">(</mo><mtext>NOT </mtext><mi>B</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">(\\text{NOT } A) \\text{ OR } (\\text{NOT } B)</annotation></semantics></math></span> הוא 0 רק כששתיהן 1, אותה טבלה. <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mtext>NOT </mtext><mi>A</mi><mo stretchy=\"false\">)</mo><mtext> AND </mtext><mo stretchy=\"false\">(</mo><mtext>NOT </mtext><mi>B</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">(\\text{NOT } A) \\text{ AND } (\\text{NOT } B)</annotation></semantics></math></span> ו-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mtext>NOT </mtext><mo stretchy=\"false\">(</mo><mi>A</mi><mtext> OR </mtext><mi>B</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">\\text{NOT } (A \\text{ OR } B)</annotation></semantics></math></span> הם NOR (<code class=\"tok\" dir=\"ltr\">1000</code>), ו-XOR הוא <code class=\"tok\" dir=\"ltr\">0110</code>.",
      "recapHtml": "NOT של AND = OR של ההיפוכים."
     },
     {
      "id": "C06-Q6",
      "question": "מה ידפיס הקוד?\n```python\nprint(5 & 3, 5 | 3, 5 ^ 3)\n```",
      "options": [
       {
        "id": "a",
        "value": "`0 1 1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0 1 1</code>"
       },
       {
        "id": "b",
        "value": "`1 7 7`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1 7 7</code>"
       },
       {
        "id": "c",
        "value": "`1 7 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1 7 6</code>"
       },
       {
        "id": "d",
        "value": "`8 1 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8 1 6</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`5` הוא `101` ו-`3` הוא `011`. AND ביט ביט: `001` = 1. OR: `111` = 7. XOR: `110` = 6. `8` הוא $5 + 3$, לא OR.",
      "recap": "& | ^ פועלים ביט ביט.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(5 &amp; 3, 5 | 3, 5 ^ 3)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">5</code> הוא <code class=\"tok\" dir=\"ltr\">101</code> ו-<code class=\"tok\" dir=\"ltr\">3</code> הוא <code class=\"tok\" dir=\"ltr\">011</code>. AND ביט ביט: <code class=\"tok\" dir=\"ltr\">001</code> = 1. OR: <code class=\"tok\" dir=\"ltr\">111</code> = 7. XOR: <code class=\"tok\" dir=\"ltr\">110</code> = 6. <code class=\"tok\" dir=\"ltr\">8</code> הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>5</mn><mo>+</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">5 + 3</annotation></semantics></math></span>, לא OR.",
      "recapHtml": "&amp; | ^ פועלים ביט ביט."
     }
    ]
   },
   {
    "id": "C07",
    "order": 7,
    "icon": "🏗️",
    "title": "רמות הפשטה, מפרש ומהדר",
    "goal": "אחרי השלב הזה אפשר לסדר את רמות ההפשטה של מחשב ולחזות מתי מופיעה שגיאה בתוכנית פייתון.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>רמות ההפשטה, <b>מהנמוכה לגבוהה</b>:</p>\n    <ol>\n      <li><b>טרנזיסטור</b>: מתג חשמלי. אות בכניסת הבקרה קובע אם זרם עובר: 1 או 0.</li>\n      <li><b>שערים לוגיים</b>: כמה טרנזיסטורים יחד מחשבים AND, OR, NOT.</li>\n      <li><b>מעגלים ומעבד</b>: משערים בונים מחבר, זיכרון, ובסוף מעבד.</li>\n      <li><b>שפת מכונה</b>: פקודות בינאריות שהמעבד מבצע ישירות. הן שונות בין משפחות מעבדים.</li>\n      <li><b>שפה עילית</b> (פייתון): קריאה לאדם, ומתורגמת לשפת מכונה.</li>\n    </ol>\n    <p>כל רמה מסתירה את הפרטים של הרמה שמתחתיה: זו <b>הפשטה</b>.</p>\n    <h3>מפרש ומהדר</h3>\n    <ul>\n      <li><b>מהדר</b> (compiler): מתרגם את <b>כל</b> התוכנית לשפת מכונה לפני ההרצה, ומייצר קובץ שאפשר להריץ שוב ושוב.</li>\n      <li><b>מפרש</b> (interpreter): קורא פקודה, מתרגם ומבצע אותה, ועובר לבאה. פייתון עובדת כך.</li>\n    </ul>\n    <pre><code>print(\"a\")\nprint(1 / 0)    # ZeroDivisionError\nprint(\"b\")</code></pre>\n    <div class=\"lesson-ex\">דוגמה: התוכנית למעלה מדפיסה <code>a</code>, ורק כשמגיעים לשורה 2 מופיעה <code>ZeroDivisionError</code>. השורה <code>print(\"b\")</code> לא רצה.</div>\n    <div class=\"lesson-trap\">⚠️ שגיאת <b>תחביר</b> (למשל סוגריים לא סגורים) שונה: פייתון קוראת את כל הקובץ לפני ההרצה ומגלה אותה מיד, ואז אף שורה לא רצה, גם לא הראשונה.</div>\n    <div class=\"lesson-rule\">🔑 שגיאת ריצה: השורות שלפניה כבר רצו. שגיאת תחביר: שום שורה לא רצה.</div>"
    },
    "questions": [
     {
      "id": "C07-Q1",
      "step": {
       "type": "order",
       "prompt": "סדרו את רמות ההפשטה **מהנמוכה לגבוהה**.",
       "lines": [
        "טרנזיסטור",
        "שער לוגי",
        "מעבד",
        "שפת מכונה",
        "פייתון"
       ],
       "explain": "טרנזיסטורים בונים שערים, שערים בונים מעבד, המעבד מבצע שפת מכונה, ופייתון מתורגמת לשפת מכונה. כל רמה בנויה מזו שמתחתיה.",
       "promptHtml": "סדרו את רמות ההפשטה <strong>מהנמוכה לגבוהה</strong>.",
       "explainHtml": "טרנזיסטורים בונים שערים, שערים בונים מעבד, המעבד מבצע שפת מכונה, ופייתון מתורגמת לשפת מכונה. כל רמה בנויה מזו שמתחתיה.",
       "linesHtml": [
        "טרנזיסטור",
        "שער לוגי",
        "מעבד",
        "שפת מכונה",
        "פייתון"
       ]
      },
      "recap": "טרנזיסטור, שער, מעבד, שפת מכונה, שפה עילית.",
      "recapHtml": "טרנזיסטור, שער, מעבד, שפת מכונה, שפה עילית."
     },
     {
      "id": "C07-Q2",
      "question": "מה ההבדל בין מהדר למפרש?",
      "options": [
       {
        "id": "a",
        "value": "מהדר מתרגם לשפה עילית; מפרש מתרגם לשפת מכונה",
        "type": "text",
        "html": "מהדר מתרגם לשפה עילית; מפרש מתרגם לשפת מכונה"
       },
       {
        "id": "b",
        "value": "אין הבדל: שניהם מייצרים קובץ שאפשר להריץ שוב ושוב",
        "type": "text",
        "html": "אין הבדל: שניהם מייצרים קובץ שאפשר להריץ שוב ושוב"
       },
       {
        "id": "c",
        "value": "מהדר מבצע פקודה אחר פקודה; מפרש מתרגם את כל התוכנית מראש",
        "type": "text",
        "html": "מהדר מבצע פקודה אחר פקודה; מפרש מתרגם את כל התוכנית מראש"
       },
       {
        "id": "d",
        "value": "מהדר מתרגם את כל התוכנית לפני ההרצה; מפרש מתרגם ומבצע פקודה אחר פקודה",
        "type": "text",
        "html": "מהדר מתרגם את כל התוכנית לפני ההרצה; מפרש מתרגם ומבצע פקודה אחר פקודה"
       }
      ],
      "correctId": "d",
      "explanation": "המהדר מתרגם הכול מראש ומייצר קובץ הרצה; המפרש (כמו של פייתון) קורא פקודה, מבצע אותה ועובר לבאה. האפשרות ההפוכה מחליפה ביניהם, שניהם מתרגמים **לשפת מכונה** ולא ממנה, ורק המהדר מייצר קובץ הרצה.",
      "recap": "מהדר: הכול מראש. מפרש: פקודה אחר פקודה.",
      "questionHtml": "מה ההבדל בין מהדר למפרש?",
      "explanationHtml": "המהדר מתרגם הכול מראש ומייצר קובץ הרצה; המפרש (כמו של פייתון) קורא פקודה, מבצע אותה ועובר לבאה. האפשרות ההפוכה מחליפה ביניהם, שניהם מתרגמים <strong>לשפת מכונה</strong> ולא ממנה, ורק המהדר מייצר קובץ הרצה.",
      "recapHtml": "מהדר: הכול מראש. מפרש: פקודה אחר פקודה."
     },
     {
      "id": "C07-Q3",
      "question": "מריצים את התוכנית הבאה בפייתון. מה יקרה?\n```python\nprint(\"start\")\nx = 10\nprint(x / 0)\nprint(\"end\")\n```",
      "options": [
       {
        "id": "a",
        "value": "תופיע השגיאה `ZeroDivisionError` ולא יודפס דבר",
        "type": "text",
        "html": "תופיע השגיאה <code class=\"tok\" dir=\"ltr\">ZeroDivisionError</code> ולא יודפס דבר"
       },
       {
        "id": "b",
        "value": "יודפסו `start` ו-`end`, והחלוקה תדלג",
        "type": "text",
        "html": "יודפסו <code class=\"tok\" dir=\"ltr\">start</code> ו-<code class=\"tok\" dir=\"ltr\">end</code>, והחלוקה תדלג"
       },
       {
        "id": "c",
        "value": "יודפסו `start` ו-`end`, ואז תופיע השגיאה",
        "type": "text",
        "html": "יודפסו <code class=\"tok\" dir=\"ltr\">start</code> ו-<code class=\"tok\" dir=\"ltr\">end</code>, ואז תופיע השגיאה"
       },
       {
        "id": "d",
        "value": "יודפס `start`, ואז תופיע השגיאה `ZeroDivisionError`",
        "type": "text",
        "html": "יודפס <code class=\"tok\" dir=\"ltr\">start</code>, ואז תופיע השגיאה <code class=\"tok\" dir=\"ltr\">ZeroDivisionError</code>"
       }
      ],
      "correctId": "d",
      "explanation": "פייתון מבצעת שורה אחר שורה: `start` מודפס, ורק כשמגיעים לשורה 3 החלוקה באפס נכשלת והתוכנית נעצרת, ולכן `end` לא מודפס. \"לא יודפס דבר\" נכון רק לשגיאת תחביר, שמתגלה לפני ההרצה.",
      "recap": "שגיאת ריצה: מה שלפניה כבר רץ.",
      "questionHtml": "מריצים את התוכנית הבאה בפייתון. מה יקרה?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(\"start\")\nx = 10\nprint(x / 0)\nprint(\"end\")</code></pre>",
      "explanationHtml": "פייתון מבצעת שורה אחר שורה: <code class=\"tok\" dir=\"ltr\">start</code> מודפס, ורק כשמגיעים לשורה 3 החלוקה באפס נכשלת והתוכנית נעצרת, ולכן <code class=\"tok\" dir=\"ltr\">end</code> לא מודפס. \"לא יודפס דבר\" נכון רק לשגיאת תחביר, שמתגלה לפני ההרצה.",
      "recapHtml": "שגיאת ריצה: מה שלפניה כבר רץ."
     },
     {
      "id": "C07-Q4",
      "question": "מה יקרה כשמריצים את הקוד הבא?\n```python\nprint(\"hello\")\nx = 5\nprint(x + 1\n```",
      "options": [
       {
        "id": "a",
        "value": "שגיאה: `SyntaxError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">SyntaxError</code>"
       },
       {
        "id": "b",
        "value": "`hello`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">hello</code>"
       },
       {
        "id": "c",
        "value": "`hello`\n`6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">hello</code><br><code class=\"tok\" dir=\"ltr\">6</code>"
       },
       {
        "id": "d",
        "value": "`6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">6</code>"
       }
      ],
      "correctId": "a",
      "explanation": "בשורה 3 חסר סוגר. זו שגיאת תחביר, ופייתון מגלה אותה כשהיא קוראת את כל הקובץ, **לפני** שהיא מריצה שורה כלשהי. לכן גם `hello` לא מודפס.",
      "recap": "שגיאת תחביר: אף שורה לא רצה.",
      "questionHtml": "מה יקרה כשמריצים את הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(\"hello\")\nx = 5\nprint(x + 1</code></pre>",
      "explanationHtml": "בשורה 3 חסר סוגר. זו שגיאת תחביר, ופייתון מגלה אותה כשהיא קוראת את כל הקובץ, <strong>לפני</strong> שהיא מריצה שורה כלשהי. לכן גם <code class=\"tok\" dir=\"ltr\">hello</code> לא מודפס.",
      "recapHtml": "שגיאת תחביר: אף שורה לא רצה."
     },
     {
      "id": "C07-Q5",
      "question": "מה נכון לגבי שפת מכונה?",
      "options": [
       {
        "id": "a",
        "value": "היא זהה בכל המחשבים, ולכן קובץ הרצה רץ בכל מעבד",
        "type": "text",
        "html": "היא זהה בכל המחשבים, ולכן קובץ הרצה רץ בכל מעבד"
       },
       {
        "id": "b",
        "value": "היא שפה עילית שקל לאדם לקרוא",
        "type": "text",
        "html": "היא שפה עילית שקל לאדם לקרוא"
       },
       {
        "id": "c",
        "value": "היא פקודות בינאריות שהמעבד מבצע ישירות, והן שונות בין משפחות מעבדים",
        "type": "text",
        "html": "היא פקודות בינאריות שהמעבד מבצע ישירות, והן שונות בין משפחות מעבדים"
       },
       {
        "id": "d",
        "value": "היא הרמה הנמוכה ביותר, מתחת לטרנזיסטורים",
        "type": "text",
        "html": "היא הרמה הנמוכה ביותר, מתחת לטרנזיסטורים"
       }
      ],
      "correctId": "c",
      "explanation": "שפת מכונה היא מה שהמעבד מבצע ישירות, וכל משפחת מעבדים מגדירה פקודות משלה. לכן היא לא אחידה, לא נוחה לקריאה, ונמצאת **מעל** הטרנזיסטורים, השערים והמעבד.",
      "recap": "שפת מכונה: בינארית ותלויה במעבד.",
      "questionHtml": "מה נכון לגבי שפת מכונה?",
      "explanationHtml": "שפת מכונה היא מה שהמעבד מבצע ישירות, וכל משפחת מעבדים מגדירה פקודות משלה. לכן היא לא אחידה, לא נוחה לקריאה, ונמצאת <strong>מעל</strong> הטרנזיסטורים, השערים והמעבד.",
      "recapHtml": "שפת מכונה: בינארית ותלויה במעבד."
     }
    ]
   },
   {
    "id": "C08",
    "order": 8,
    "icon": "🏆",
    "title": "אתגר הסיום: מספר זהות, בינארי ומעגלים",
    "goal": "אחרי השלב הזה אפשר לפתור שאלות בסגנון מבחן על ספרת ביקורת, ייצוג בינארי, ביטים, מעגלים ומפרש.",
    "source": "ai-verified",
    "boss": true,
    "lesson": {
     "html": "\n    <p>אתגר סיום: שש שאלות בסגנון מבחן מהמאגר. לפני כל שאלה, היזכרו בכלל המתאים:</p>\n    <ul>\n      <li>ספרת ביקורת חסרה: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>d</mi><mo>=</mo><mo stretchy=\"false\">(</mo><mn>10</mn><mo>−</mo><mi>S</mi><mtext> </mtext><mo lspace=\"0.22em\" rspace=\"0.22em\"><mrow><mi mathvariant=\"normal\">m</mi><mi mathvariant=\"normal\">o</mi><mi mathvariant=\"normal\">d</mi></mrow></mo><mtext> </mtext><mn>10</mn><mo stretchy=\"false\">)</mo><mtext> </mtext><mo lspace=\"0.22em\" rspace=\"0.22em\"><mrow><mi mathvariant=\"normal\">m</mi><mi mathvariant=\"normal\">o</mi><mi mathvariant=\"normal\">d</mi></mrow></mo><mtext> </mtext><mn>10</mn></mrow><annotation encoding=\"application/x-tex\">d = (10 - S \\bmod 10) \\bmod 10</annotation></semantics></math></span>.</li>\n      <li>עשרוני לבינארי: חלוקה חוזרת ב-2, קוראים את השאריות מהסוף.</li>\n      <li>חיבור בינארי: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>10</mn></mrow><annotation encoding=\"application/x-tex\">1 + 1 = 10</annotation></semantics></math></span>, כותבים 0 ונושאים 1. בודקים בעשרוני.</li>\n      <li><span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> ערכים דורשים את ה-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>k</mi></mrow><annotation encoding=\"application/x-tex\">k</annotation></semantics></math></span> הקטן ביותר שעבורו <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>2</mn><mi>k</mi></msup><mo>≥</mo><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">2^k \\ge n</annotation></semantics></math></span>.</li>\n      <li>מעגל: מחשבים מבפנים החוצה, ולא שוכחים את ה-NOT.</li>\n      <li>מפרש: השורות שלפני שגיאת ריצה כבר רצו.</li>\n    </ul>\n    <div class=\"lesson-rule\">🔑 בכל שאלה כתבו לעצמכם את הכלל לפני שאתם בוחרים תשובה.</div>"
    },
    "questions": [
     {
      "bankId": "SAMP-02-Q3",
      "recap": "ספרת ביקורת: משלימים את S לכפולה הבאה של 10.",
      "recapHtml": "ספרת ביקורת: משלימים את S לכפולה הבאה של 10."
     },
     {
      "bankId": "SAMP-03-Q1",
      "recap": "חלוקה חוזרת ב-2, שאריות מהסוף.",
      "recapHtml": "חלוקה חוזרת ב-2, שאריות מהסוף."
     },
     {
      "bankId": "SAMP-03-Q3",
      "recap": "חיבור בינארי עם נשא; בודקים בעשרוני.",
      "recapHtml": "חיבור בינארי עם נשא; בודקים בעשרוני."
     },
     {
      "bankId": "SAMP-03-Q5",
      "recap": "הקטן ביותר שעבורו 2 בחזקת k לפחות n.",
      "recapHtml": "הקטן ביותר שעבורו 2 בחזקת k לפחות n."
     },
     {
      "bankId": "SAMP-03-Q9",
      "recap": "מעגל: מבפנים החוצה, כולל NOT.",
      "recapHtml": "מעגל: מבפנים החוצה, כולל NOT."
     },
     {
      "bankId": "SAMP-03-Q15",
      "recap": "מפרש: השורות שלפני השגיאה כבר רצו.",
      "recapHtml": "מפרש: השורות שלפני השגיאה כבר רצו."
     }
    ]
   }
  ]
 },
 "functions_debug": {
  "levels": [
   {
    "id": "C01",
    "order": 1,
    "icon": "🧩",
    "title": "def, return וקריאה",
    "goal": "אחרי השלב הזה אפשר להגדיר פונקציה, לקרוא לה, ולחשב מה היא מחזירה ומתי היא מסתיימת.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p>פונקציה היא קטע קוד עם שם. <code>def</code> רק <b>מגדיר</b> אותה; הגוף רץ רק כשקוראים לה.</p>\n    <pre><code>def area(w, h):\n    return w * h\n\nprint(area(3, 4))    # 12</code></pre>\n    <ul>\n      <li>בקריאה <code>area(3, 4)</code> הפרמטרים מקבלים את הארגומנטים לפי הסדר: <code>w = 3</code>, <code>h = 4</code>.</li>\n      <li><code>return</code> מחזיר ערך למקום שקרא לפונקציה, ו<b>מסיים</b> אותה מיד. שורות אחרי <code>return</code> שבוצע לא רצות.</li>\n      <li>הקריאה עצמה היא ביטוי: אפשר לחבר אותה, להדפיס אותה, או לשמור אותה במשתנה.</li>\n      <li>פייתון מריצה מלמעלה למטה: קריאה לפונקציה לפני שורת ה-<code>def</code> שלה זורקת <code>NameError</code>.</li>\n    </ul>\n    <div class=\"lesson-rule\">🔑 מתכון: בכל קריאה מציבים את הארגומנטים בפרמטרים, מריצים את הגוף עד ה-<code>return</code> הראשון שמתבצע, ומחליפים את הקריאה בערך שהוחזר.</div>\n    <div class=\"lesson-ex\">דוגמה: <code>area(2, 5) + area(1, 1)</code> הוא <code>10 + 1</code>, כלומר 11.</div>\n    <div class=\"lesson-trap\">⚠️ פונקציה שהוגדרה ולא נקראה לא עושה כלום, גם אם יש בה <code>print</code>.</div>"
    },
    "questions": [
     {
      "id": "C01-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef triple(x):\n    return x * 3\n\nprint(triple(4) + triple(1))\n```",
      "options": [
       {
        "id": "a",
        "value": "`15`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">15</code>"
       },
       {
        "id": "b",
        "value": "`13`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">13</code>"
       },
       {
        "id": "c",
        "value": "שגיאה: `TypeError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">TypeError</code>"
       },
       {
        "id": "d",
        "value": "`12`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">12</code>"
       }
      ],
      "correctId": "a",
      "explanation": "`triple(4)` מחזיר 12 ו-`triple(1)` מחזיר 3, וכל קריאה מוחלפת בערך שלה: `12 + 3 = 15`. 12 יוצא אם שוכחים להוסיף את `triple(1)` ומדפיסים רק את `triple(4)`, ו-13 יוצא אם מחברים את הארגומנט 1 עצמו במקום הערך המוחזר 3 (`12 + 1`).",
      "recap": "קריאה לפונקציה מוחלפת בערך שהיא מחזירה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def triple(x):\n    return x * 3\n\nprint(triple(4) + triple(1))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">triple(4)</code> מחזיר 12 ו-<code class=\"tok\" dir=\"ltr\">triple(1)</code> מחזיר 3, וכל קריאה מוחלפת בערך שלה: <code class=\"tok\" dir=\"ltr\">12 + 3 = 15</code>. 12 יוצא אם שוכחים להוסיף את <code class=\"tok\" dir=\"ltr\">triple(1)</code> ומדפיסים רק את <code class=\"tok\" dir=\"ltr\">triple(4)</code>, ו-13 יוצא אם מחברים את הארגומנט 1 עצמו במקום הערך המוחזר 3 (<code class=\"tok\" dir=\"ltr\">12 + 1</code>).",
      "recapHtml": "קריאה לפונקציה מוחלפת בערך שהיא מחזירה."
     },
     {
      "id": "C01-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef f(n):\n    if n > 5:\n        return \"big\"\n    return \"small\"\n    print(\"end\")\n\nprint(f(7), f(2))\n```",
      "options": [
       {
        "id": "a",
        "value": "`big small`\n`end`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">big small</code><br><code class=\"tok\" dir=\"ltr\">end</code>"
       },
       {
        "id": "b",
        "value": "`big`\n`small`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">big</code><br><code class=\"tok\" dir=\"ltr\">small</code>"
       },
       {
        "id": "c",
        "value": "`big small`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">big small</code>"
       },
       {
        "id": "d",
        "value": "`small small`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">small small</code>"
       }
      ],
      "correctId": "c",
      "explanation": "עבור 7 ה-`return \"big\"` מסיים את הפונקציה, ועבור 2 ה-`return \"small\"` מסיים אותה. השורה `print(\"end\")` באה אחרי `return` ולכן אף פעם לא רצה. שני הערכים מודפסים באותה שורה כי זה `print` אחד.",
      "recap": "return מסיים את הפונקציה מיד.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def f(n):\n    if n &gt; 5:\n        return \"big\"\n    return \"small\"\n    print(\"end\")\n\nprint(f(7), f(2))</code></pre>",
      "explanationHtml": "עבור 7 ה-<code class=\"tok\" dir=\"ltr\">return \"big\"</code> מסיים את הפונקציה, ועבור 2 ה-<code class=\"tok\" dir=\"ltr\">return \"small\"</code> מסיים אותה. השורה <code class=\"tok\" dir=\"ltr\">print(\"end\")</code> באה אחרי <code class=\"tok\" dir=\"ltr\">return</code> ולכן אף פעם לא רצה. שני הערכים מודפסים באותה שורה כי זה <code class=\"tok\" dir=\"ltr\">print</code> אחד.",
      "recapHtml": "return מסיים את הפונקציה מיד."
     },
     {
      "id": "C01-Q3",
      "step": {
       "type": "numeric",
       "prompt": "מה יודפס?\n```python\ndef g(a, b):\n    return a * 10 + b\n\nprint(g(3, 4) + g(4, 3))\n```",
       "answer": 77,
       "tol": 0,
       "explain": "בקריאה הראשונה `a = 3, b = 4` ומוחזר 34; בשנייה `a = 4, b = 3` ומוחזר 43. סדר הארגומנטים קובע מי נכנס לאיזה פרמטר. `34 + 43 = 77`.",
       "promptHtml": "מה יודפס?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def g(a, b):\n    return a * 10 + b\n\nprint(g(3, 4) + g(4, 3))</code></pre>",
       "explainHtml": "בקריאה הראשונה <code class=\"tok\" dir=\"ltr\">a = 3, b = 4</code> ומוחזר 34; בשנייה <code class=\"tok\" dir=\"ltr\">a = 4, b = 3</code> ומוחזר 43. סדר הארגומנטים קובע מי נכנס לאיזה פרמטר. <code class=\"tok\" dir=\"ltr\">34 + 43 = 77</code>."
      },
      "recap": "הארגומנטים נכנסים לפרמטרים לפי הסדר.",
      "recapHtml": "הארגומנטים נכנסים לפרמטרים לפי הסדר."
     },
     {
      "id": "C01-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef hello():\n    print(\"hi\")\n\nprint(\"start\")\n```",
      "options": [
       {
        "id": "a",
        "value": "`hi`\n`start`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">hi</code><br><code class=\"tok\" dir=\"ltr\">start</code>"
       },
       {
        "id": "b",
        "value": "`start`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">start</code>"
       },
       {
        "id": "c",
        "value": "`start`\n`hi`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">start</code><br><code class=\"tok\" dir=\"ltr\">hi</code>"
       },
       {
        "id": "d",
        "value": "(אין פלט)",
        "type": "text",
        "html": "(אין פלט)"
       }
      ],
      "correctId": "b",
      "explanation": "`def` רק מגדיר את `hello`, ואף שורה לא קוראת לה (`hello()`), ולכן `hi` לא מודפס. רק `print(\"start\")` רץ.",
      "recap": "פונקציה שלא נקראה לא רצה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def hello():\n    print(\"hi\")\n\nprint(\"start\")</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">def</code> רק מגדיר את <code class=\"tok\" dir=\"ltr\">hello</code>, ואף שורה לא קוראת לה (<code class=\"tok\" dir=\"ltr\">hello()</code>), ולכן <code class=\"tok\" dir=\"ltr\">hi</code> לא מודפס. רק <code class=\"tok\" dir=\"ltr\">print(\"start\")</code> רץ.",
      "recapHtml": "פונקציה שלא נקראה לא רצה."
     },
     {
      "id": "C01-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\nprint(sq(3))\n\ndef sq(x):\n    return x * x\n```",
      "options": [
       {
        "id": "a",
        "value": "(אין פלט)",
        "type": "text",
        "html": "(אין פלט)"
       },
       {
        "id": "b",
        "value": "שגיאה: `SyntaxError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">SyntaxError</code>"
       },
       {
        "id": "c",
        "value": "`9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">9</code>"
       },
       {
        "id": "d",
        "value": "שגיאה: `NameError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">NameError</code>"
       }
      ],
      "correctId": "d",
      "explanation": "פייתון מריצה מלמעלה. בשורה הראשונה `sq` עוד לא הוגדרה, ולכן נזרקת `NameError`. אין כאן שגיאת תחביר: הקוד כתוב נכון, רק הסדר שגוי.",
      "recap": "מגדירים פונקציה לפני שקוראים לה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(sq(3))\n\ndef sq(x):\n    return x * x</code></pre>",
      "explanationHtml": "פייתון מריצה מלמעלה. בשורה הראשונה <code class=\"tok\" dir=\"ltr\">sq</code> עוד לא הוגדרה, ולכן נזרקת <code class=\"tok\" dir=\"ltr\">NameError</code>. אין כאן שגיאת תחביר: הקוד כתוב נכון, רק הסדר שגוי.",
      "recapHtml": "מגדירים פונקציה לפני שקוראים לה."
     }
    ]
   },
   {
    "id": "C02",
    "order": 2,
    "icon": "🖨️",
    "title": "return מול print, ו-None",
    "goal": "אחרי השלב הזה אפשר להבדיל בין פונקציה שמדפיסה לפונקציה שמחזירה, ולזהות מתי מקבלים None.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p><code>print</code> ו-<code>return</code> נראים דומים אבל עושים דברים שונים:</p>\n    <table><thead><tr><th></th><th>מה זה עושה</th></tr></thead>\n    <tbody><tr><td><code>print(v)</code></td><td>מציג את <code>v</code> על המסך. הקוד שקרא לא מקבל ממנו כלום.</td></tr>\n    <tr><td><code>return v</code></td><td>מחזיר את <code>v</code> לקוד שקרא, שיכול לחשב איתו. לא מדפיס כלום.</td></tr></tbody></table>\n    <p>פונקציה שמסתיימת בלי <code>return</code>, או עם <code>return</code> בלי ערך, מחזירה את הערך המיוחד <code>None</code>. חישוב עם <code>None</code> (למשל <code>None + 1</code>) זורק <code>TypeError</code>.</p>\n    <pre><code>def show(x):\n    print(x * 2)\n\nr = show(5)    # prints 10\nprint(r)       # None</code></pre>\n    <div class=\"lesson-rule\">🔑 מתכון: עוקבים אחרי שני דברים נפרדים בכל קריאה: מה הודפס בזמן שהיא רצה, ומה היא החזירה. מה שהוחזר הוא מה שהקריאה שווה.</div>\n    <div class=\"lesson-ex\">דוגמה: ב-<code>print(f(f(1)))</code> הקריאה הפנימית רצה קודם, ואז החיצונית, ורק בסוף ה-<code>print</code> החיצוני מדפיס את הערך שהוחזר.</div>\n    <div class=\"lesson-trap\">⚠️ פונקציה שאמורה לחשב ערך כמעט תמיד צריכה <code>return</code>. <code>print</code> בתוכה נראה נכון על המסך, אבל אי אפשר להמשיך לחשב עם התוצאה.</div>"
    },
    "questions": [
     {
      "id": "C02-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef show(x):\n    print(x + 1)\n\nr = show(3)\nprint(r)\n```",
      "options": [
       {
        "id": "a",
        "value": "`None`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">None</code>"
       },
       {
        "id": "b",
        "value": "`4`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4</code>"
       },
       {
        "id": "c",
        "value": "`4`\n`None`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4</code><br><code class=\"tok\" dir=\"ltr\">None</code>"
       },
       {
        "id": "d",
        "value": "`4`\n`4`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4</code><br><code class=\"tok\" dir=\"ltr\">4</code>"
       }
      ],
      "correctId": "c",
      "explanation": "הקריאה `show(3)` מדפיסה 4, אבל אין בה `return`, ולכן היא מחזירה `None` ו-`r` הוא `None`. ה-`print(r)` מדפיס `None`. שתי שורות פלט.",
      "recap": "פונקציה בלי return מחזירה None.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def show(x):\n    print(x + 1)\n\nr = show(3)\nprint(r)</code></pre>",
      "explanationHtml": "הקריאה <code class=\"tok\" dir=\"ltr\">show(3)</code> מדפיסה 4, אבל אין בה <code class=\"tok\" dir=\"ltr\">return</code>, ולכן היא מחזירה <code class=\"tok\" dir=\"ltr\">None</code> ו-<code class=\"tok\" dir=\"ltr\">r</code> הוא <code class=\"tok\" dir=\"ltr\">None</code>. ה-<code class=\"tok\" dir=\"ltr\">print(r)</code> מדפיס <code class=\"tok\" dir=\"ltr\">None</code>. שתי שורות פלט.",
      "recapHtml": "פונקציה בלי return מחזירה None."
     },
     {
      "id": "C02-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef add(a, b):\n    s = a + b\n\nprint(add(2, 3) * 2)\n```",
      "options": [
       {
        "id": "a",
        "value": "`None`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">None</code>"
       },
       {
        "id": "b",
        "value": "`10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10</code>"
       },
       {
        "id": "c",
        "value": "שגיאה: `TypeError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">TypeError</code>"
       },
       {
        "id": "d",
        "value": "(אין פלט)",
        "type": "text",
        "html": "(אין פלט)"
       }
      ],
      "correctId": "c",
      "explanation": "`add` מחשבת `s` אבל לא מחזירה אותו, ולכן הקריאה שווה `None`. `None * 2` זורק `TypeError` לפני שמשהו מודפס. `s` הוא משתנה מקומי ולא יוצא מהפונקציה.",
      "recap": "חישוב עם None זורק TypeError.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def add(a, b):\n    s = a + b\n\nprint(add(2, 3) * 2)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">add</code> מחשבת <code class=\"tok\" dir=\"ltr\">s</code> אבל לא מחזירה אותו, ולכן הקריאה שווה <code class=\"tok\" dir=\"ltr\">None</code>. <code class=\"tok\" dir=\"ltr\">None * 2</code> זורק <code class=\"tok\" dir=\"ltr\">TypeError</code> לפני שמשהו מודפס. <code class=\"tok\" dir=\"ltr\">s</code> הוא משתנה מקומי ולא יוצא מהפונקציה.",
      "recapHtml": "חישוב עם None זורק TypeError."
     },
     {
      "id": "C02-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef check(n):\n    if n < 0:\n        return\n    return n * 2\n\nprint(check(-1), check(3))\n```",
      "options": [
       {
        "id": "a",
        "value": "`6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">6</code>"
       },
       {
        "id": "b",
        "value": "`None 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">None 6</code>"
       },
       {
        "id": "c",
        "value": "`-1 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">-1 6</code>"
       },
       {
        "id": "d",
        "value": "`0 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0 6</code>"
       }
      ],
      "correctId": "b",
      "explanation": "עבור `-1` מתבצע `return` בלי ערך, והפונקציה מחזירה `None`. עבור 3 מוחזר 6. `print` עם שני ערכים מדפיס את שניהם, גם כשאחד מהם `None`.",
      "recap": "return בלי ערך מחזיר None.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def check(n):\n    if n &lt; 0:\n        return\n    return n * 2\n\nprint(check(-1), check(3))</code></pre>",
      "explanationHtml": "עבור <code class=\"tok\" dir=\"ltr\">-1</code> מתבצע <code class=\"tok\" dir=\"ltr\">return</code> בלי ערך, והפונקציה מחזירה <code class=\"tok\" dir=\"ltr\">None</code>. עבור 3 מוחזר 6. <code class=\"tok\" dir=\"ltr\">print</code> עם שני ערכים מדפיס את שניהם, גם כשאחד מהם <code class=\"tok\" dir=\"ltr\">None</code>.",
      "recapHtml": "return בלי ערך מחזיר None."
     },
     {
      "id": "C02-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef f(x):\n    print(\"f\", x)\n    return x + 1\n\nprint(f(f(1)))\n```",
      "options": [
       {
        "id": "a",
        "value": "`f 1`\n`f 2`\n`None`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">f 1</code><br><code class=\"tok\" dir=\"ltr\">f 2</code><br><code class=\"tok\" dir=\"ltr\">None</code>"
       },
       {
        "id": "b",
        "value": "`f 2`\n`f 1`\n`3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">f 2</code><br><code class=\"tok\" dir=\"ltr\">f 1</code><br><code class=\"tok\" dir=\"ltr\">3</code>"
       },
       {
        "id": "c",
        "value": "`f 1`\n`3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">f 1</code><br><code class=\"tok\" dir=\"ltr\">3</code>"
       },
       {
        "id": "d",
        "value": "`f 1`\n`f 2`\n`3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">f 1</code><br><code class=\"tok\" dir=\"ltr\">f 2</code><br><code class=\"tok\" dir=\"ltr\">3</code>"
       }
      ],
      "correctId": "d",
      "explanation": "הקריאה הפנימית `f(1)` רצה קודם: מדפיסה `f 1` ומחזירה 2. אחר כך `f(2)` מדפיסה `f 2` ומחזירה 3, וה-`print` החיצוני מדפיס 3. `f` מחזירה ערך, ולכן לא `None`.",
      "recap": "קריאה פנימית רצה לפני החיצונית.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def f(x):\n    print(\"f\", x)\n    return x + 1\n\nprint(f(f(1)))</code></pre>",
      "explanationHtml": "הקריאה הפנימית <code class=\"tok\" dir=\"ltr\">f(1)</code> רצה קודם: מדפיסה <code class=\"tok\" dir=\"ltr\">f 1</code> ומחזירה 2. אחר כך <code class=\"tok\" dir=\"ltr\">f(2)</code> מדפיסה <code class=\"tok\" dir=\"ltr\">f 2</code> ומחזירה 3, וה-<code class=\"tok\" dir=\"ltr\">print</code> החיצוני מדפיס 3. <code class=\"tok\" dir=\"ltr\">f</code> מחזירה ערך, ולכן לא <code class=\"tok\" dir=\"ltr\">None</code>.",
      "recapHtml": "קריאה פנימית רצה לפני החיצונית."
     },
     {
      "id": "C02-Q5",
      "step": {
       "type": "fillblank",
       "prompt": "השלימו את גוף הפונקציה כך שבסוף `total` יהיה 25.",
       "lines": [
        "def square(x):",
        "___",
        "total = square(3) + square(4)"
       ],
       "blankIndex": 1,
       "options": [
        {
         "id": "a",
         "value": "    return x * x",
         "type": "text",
         "html": "    return x * x"
        },
        {
         "id": "b",
         "value": "    print(x * x)",
         "type": "text",
         "html": "    print(x * x)"
        },
        {
         "id": "c",
         "value": "    x * x",
         "type": "text",
         "html": "    x * x"
        },
        {
         "id": "d",
         "value": "    x = x * x",
         "type": "text",
         "html": "    x = x * x"
        }
       ],
       "correctId": "a",
       "code": true,
       "explain": "רק `return` מחזיר את הערך לקוד שקרא. בשלוש האפשרויות האחרות הפונקציה מחזירה `None`, ו-`None + None` זורק `TypeError`: `print` מציג בלבד, וחישוב או השמה בתוך הפונקציה לא יוצאים ממנה.",
       "promptHtml": "השלימו את גוף הפונקציה כך שבסוף <code class=\"tok\" dir=\"ltr\">total</code> יהיה 25.",
       "explainHtml": "רק <code class=\"tok\" dir=\"ltr\">return</code> מחזיר את הערך לקוד שקרא. בשלוש האפשרויות האחרות הפונקציה מחזירה <code class=\"tok\" dir=\"ltr\">None</code>, ו-<code class=\"tok\" dir=\"ltr\">None + None</code> זורק <code class=\"tok\" dir=\"ltr\">TypeError</code>: <code class=\"tok\" dir=\"ltr\">print</code> מציג בלבד, וחישוב או השמה בתוך הפונקציה לא יוצאים ממנה.",
       "linesHtml": [
        "def square(x):",
        "___",
        "total = square(3) + square(4)"
       ]
      },
      "recap": "רק return מעביר ערך החוצה.",
      "recapHtml": "רק return מעביר ערך החוצה."
     }
    ]
   },
   {
    "id": "C03",
    "order": 3,
    "icon": "🔒",
    "title": "פרמטרים, משתנים מקומיים וגלובליים",
    "goal": "אחרי השלב הזה אפשר לקבוע אילו ערכים רואה פונקציה, מה משתנה אחרי קריאה, ומתי נזרקת UnboundLocalError.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p>פרמטר הוא <b>משתנה מקומי</b> שמקבל את ערך הארגומנט בתחילת הקריאה. גם כל משתנה שמקבל השמה בתוך הפונקציה הוא מקומי: הוא נוצר בקריאה ונעלם בסופה.</p>\n    <ul>\n      <li>השמה לפרמטר בתוך הפונקציה <b>לא משנה</b> את המשתנה של הקורא (במספרים ובמחרוזות).</li>\n      <li>השמות של הארגומנטים לא קשורים לשמות הפרמטרים: ב-<code>diff(b, a)</code> הערך של <code>b</code> נכנס לפרמטר הראשון, מה ששמו לא יהיה.</li>\n      <li>פונקציה יכולה <b>לקרוא</b> משתנה גלובלי (שהוגדר מחוץ לה). היא רואה את הערך שלו <b>בזמן הקריאה</b>, לא בזמן ההגדרה.</li>\n      <li>ערך ברירת מחדל: <code>def greet(name, times=2)</code>. אם לא מעבירים <code>times</code>, הוא 2.</li>\n    </ul>\n    <div class=\"lesson-rule\">🔑 כלל: אם יש <b>השמה</b> למשתנה איפשהו בפונקציה, הוא מקומי <b>בכל</b> הפונקציה. קריאה שלו לפני ההשמה זורקת <code>UnboundLocalError</code>, גם אם יש משתנה גלובלי באותו שם.</div>\n    <pre><code>x = 5\n\ndef change(x):\n    x = x + 10\n    return x\n\nprint(change(x), x)    # 15 5</code></pre>\n    <div class=\"lesson-ex\">דוגמה: בתוך <code>change</code> יש <code>x</code> מקומי (הפרמטר). הוא נהיה 15 ומוחזר, וה-<code>x</code> הגלובלי נשאר 5.</div>\n    <div class=\"lesson-trap\">⚠️ <code>total = total + 1</code> בתוך פונקציה, כשאין <code>total</code> מקומי קודם, זורק <code>UnboundLocalError</code>: צד ימין קורא משתנה מקומי שעוד אין לו ערך.</div>"
    },
    "questions": [
     {
      "id": "C03-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\nx = 5\n\ndef change(x):\n    x = x + 10\n    return x\n\nprint(change(x), x)\n```",
      "options": [
       {
        "id": "a",
        "value": "`5 5`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 5</code>"
       },
       {
        "id": "b",
        "value": "`10 5`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10 5</code>"
       },
       {
        "id": "c",
        "value": "`15 5`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">15 5</code>"
       },
       {
        "id": "d",
        "value": "`15 15`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">15 15</code>"
       }
      ],
      "correctId": "c",
      "explanation": "הפרמטר `x` הוא משתנה מקומי: הוא מקבל 5, נהיה 15 ומוחזר. ה-`x` הגלובלי לא השתנה ונשאר 5. השמה לפרמטר לא משנה את המשתנה של הקורא.",
      "recap": "השמה לפרמטר לא משנה את המשתנה שמחוץ לפונקציה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = 5\n\ndef change(x):\n    x = x + 10\n    return x\n\nprint(change(x), x)</code></pre>",
      "explanationHtml": "הפרמטר <code class=\"tok\" dir=\"ltr\">x</code> הוא משתנה מקומי: הוא מקבל 5, נהיה 15 ומוחזר. ה-<code class=\"tok\" dir=\"ltr\">x</code> הגלובלי לא השתנה ונשאר 5. השמה לפרמטר לא משנה את המשתנה של הקורא.",
      "recapHtml": "השמה לפרמטר לא משנה את המשתנה שמחוץ לפונקציה."
     },
     {
      "id": "C03-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef diff(a, b):\n    return a - b\n\na = 2\nb = 9\nprint(diff(b, a), diff(a, b))\n```",
      "options": [
       {
        "id": "a",
        "value": "`7 7`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7 7</code>"
       },
       {
        "id": "b",
        "value": "`7 -7`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7 -7</code>"
       },
       {
        "id": "c",
        "value": "`-7 -7`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">-7 -7</code>"
       },
       {
        "id": "d",
        "value": "`-7 7`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">-7 7</code>"
       }
      ],
      "correctId": "b",
      "explanation": "בקריאה `diff(b, a)` הערך 9 נכנס לפרמטר הראשון ו-2 לשני: `9 - 2 = 7`. בקריאה `diff(a, b)` מקבלים `2 - 9 = -7`. השמות `a`, `b` בחוץ לא קשורים לשמות הפרמטרים; קובע רק המיקום.",
      "recap": "ארגומנטים נכנסים לפי מיקום, לא לפי שם.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def diff(a, b):\n    return a - b\n\na = 2\nb = 9\nprint(diff(b, a), diff(a, b))</code></pre>",
      "explanationHtml": "בקריאה <code class=\"tok\" dir=\"ltr\">diff(b, a)</code> הערך 9 נכנס לפרמטר הראשון ו-2 לשני: <code class=\"tok\" dir=\"ltr\">9 - 2 = 7</code>. בקריאה <code class=\"tok\" dir=\"ltr\">diff(a, b)</code> מקבלים <code class=\"tok\" dir=\"ltr\">2 - 9 = -7</code>. השמות <code class=\"tok\" dir=\"ltr\">a</code>, <code class=\"tok\" dir=\"ltr\">b</code> בחוץ לא קשורים לשמות הפרמטרים; קובע רק המיקום.",
      "recapHtml": "ארגומנטים נכנסים לפי מיקום, לא לפי שם."
     },
     {
      "id": "C03-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\nn = 10\n\ndef show():\n    print(n)\n    n = 5\n\nshow()\n```",
      "options": [
       {
        "id": "a",
        "value": "שגיאה: `NameError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">NameError</code>"
       },
       {
        "id": "b",
        "value": "`10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10</code>"
       },
       {
        "id": "c",
        "value": "שגיאה: `UnboundLocalError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">UnboundLocalError</code>"
       },
       {
        "id": "d",
        "value": "`5`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5</code>"
       }
      ],
      "correctId": "c",
      "explanation": "יש השמה `n = 5` בתוך הפונקציה, ולכן `n` מקומי בכל הפונקציה. ה-`print(n)` קורא אותו לפני שקיבל ערך, וזו `UnboundLocalError`. ה-`n` הגלובלי לא נראה, כי השם המקומי מסתיר אותו.",
      "recap": "השמה בפונקציה הופכת את השם למקומי בכולה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>n = 10\n\ndef show():\n    print(n)\n    n = 5\n\nshow()</code></pre>",
      "explanationHtml": "יש השמה <code class=\"tok\" dir=\"ltr\">n = 5</code> בתוך הפונקציה, ולכן <code class=\"tok\" dir=\"ltr\">n</code> מקומי בכל הפונקציה. ה-<code class=\"tok\" dir=\"ltr\">print(n)</code> קורא אותו לפני שקיבל ערך, וזו <code class=\"tok\" dir=\"ltr\">UnboundLocalError</code>. ה-<code class=\"tok\" dir=\"ltr\">n</code> הגלובלי לא נראה, כי השם המקומי מסתיר אותו.",
      "recapHtml": "השמה בפונקציה הופכת את השם למקומי בכולה."
     },
     {
      "id": "C03-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\nrate = 3\n\ndef price(x):\n    return x * rate\n\nrate = 5\nprint(price(2))\n```",
      "options": [
       {
        "id": "a",
        "value": "שגיאה: `NameError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">NameError</code>"
       },
       {
        "id": "b",
        "value": "`6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">6</code>"
       },
       {
        "id": "c",
        "value": "שגיאה: `UnboundLocalError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">UnboundLocalError</code>"
       },
       {
        "id": "d",
        "value": "`10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10</code>"
       }
      ],
      "correctId": "d",
      "explanation": "אין השמה ל-`rate` בתוך הפונקציה, ולכן היא קוראת את הגלובלי. היא רואה את הערך **בזמן הקריאה**, כשהוא כבר 5: `2 * 5 = 10`. 6 היה נכון אילו הערך נקבע בזמן ההגדרה.",
      "recap": "פונקציה רואה את הערך הגלובלי בזמן הקריאה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>rate = 3\n\ndef price(x):\n    return x * rate\n\nrate = 5\nprint(price(2))</code></pre>",
      "explanationHtml": "אין השמה ל-<code class=\"tok\" dir=\"ltr\">rate</code> בתוך הפונקציה, ולכן היא קוראת את הגלובלי. היא רואה את הערך <strong>בזמן הקריאה</strong>, כשהוא כבר 5: <code class=\"tok\" dir=\"ltr\">2 * 5 = 10</code>. 6 היה נכון אילו הערך נקבע בזמן ההגדרה.",
      "recapHtml": "פונקציה רואה את הערך הגלובלי בזמן הקריאה."
     },
     {
      "id": "C03-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef greet(name, times=2):\n    return name * times\n\nprint(greet(\"ab\"), greet(\"c\", 3))\n```",
      "options": [
       {
        "id": "a",
        "value": "`abab cc`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">abab cc</code>"
       },
       {
        "id": "b",
        "value": "שגיאה: `TypeError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">TypeError</code>"
       },
       {
        "id": "c",
        "value": "`ab ccc`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">ab ccc</code>"
       },
       {
        "id": "d",
        "value": "`abab ccc`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">abab ccc</code>"
       }
      ],
      "correctId": "d",
      "explanation": "בקריאה הראשונה לא הועבר `times`, ולכן הוא 2 ו-`\"ab\" * 2` הוא `abab`. בשנייה `times` הוא 3: `ccc`. כפל מחרוזת במספר חוזר עליה.",
      "recap": "פרמטר עם ברירת מחדל מקבל אותה כשלא מעבירים ערך.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def greet(name, times=2):\n    return name * times\n\nprint(greet(\"ab\"), greet(\"c\", 3))</code></pre>",
      "explanationHtml": "בקריאה הראשונה לא הועבר <code class=\"tok\" dir=\"ltr\">times</code>, ולכן הוא 2 ו-<code class=\"tok\" dir=\"ltr\">\"ab\" * 2</code> הוא <code class=\"tok\" dir=\"ltr\">abab</code>. בשנייה <code class=\"tok\" dir=\"ltr\">times</code> הוא 3: <code class=\"tok\" dir=\"ltr\">ccc</code>. כפל מחרוזת במספר חוזר עליה.",
      "recapHtml": "פרמטר עם ברירת מחדל מקבל אותה כשלא מעבירים ערך."
     }
    ]
   },
   {
    "id": "C04",
    "order": 4,
    "icon": "🔗",
    "title": "פונקציות שקוראות לפונקציות",
    "goal": "אחרי השלב הזה אפשר לעקוב אחרי שרשרת קריאות, לקבוע את סדר ההדפסות ולחשב את הערך הסופי.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p>כש-<code>f</code> קוראת ל-<code>g</code>, <code>f</code> <b>מחכה</b>: <code>g</code> רצה עד הסוף, הערך שלה מחליף את הקריאה, ו-<code>f</code> ממשיכה מאותה נקודה. לכל קריאה יש משתנים מקומיים משלה, גם אם יש להם אותו שם.</p>\n    <pre><code>def sq(x):\n    return x * x\n\ndef f(x):\n    return sq(x) + sq(x + 1)\n\nprint(f(2))    # 4 + 9 = 13</code></pre>\n    <p>בקריאה מקוננת כמו <code>inc(inc(x))</code> מחשבים <b>מבפנים החוצה</b>: קודם הקריאה הפנימית, והתוצאה שלה היא הארגומנט של החיצונית.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: כותבים כל קריאה בשורה, עם הארגומנטים שלה. כשהיא מגיעה ל-<code>return</code>, מחליפים את הקריאה בערך וחוזרים לשורה של מי שקרא. הדפסות מופיעות בסדר שבו השורות שלהן <b>רצות</b>.</div>\n    <div class=\"lesson-ex\">דוגמה: <code>f(2)</code> קוראת ל-<code>sq(2)</code> שמחזירה 4, ואז ל-<code>sq(3)</code> שמחזירה 9, ו-<code>f</code> מחזירה 13.</div>\n    <div class=\"lesson-trap\">⚠️ <code>y</code> מקומי ב-<code>f</code> ו-<code>y</code> מקומי ב-<code>g</code> הם שני משתנים שונים. קריאה ל-<code>f</code> מתוך <code>g</code> לא משנה את ה-<code>y</code> של <code>g</code>.</div>"
    },
    "questions": [
     {
      "id": "C04-Q1",
      "step": {
       "type": "numeric",
       "prompt": "מה יודפס?\n```python\ndef inc(x):\n    return x + 1\n\ndef twice(x):\n    return inc(inc(x)) * 2\n\nprint(twice(3))\n```",
       "answer": 10,
       "tol": 0,
       "explain": "מבפנים החוצה: `inc(3)` הוא 4, `inc(4)` הוא 5, ואז `5 * 2 = 10`. הכפל ב-2 חל על התוצאה של שתי הקריאות.",
       "promptHtml": "מה יודפס?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def inc(x):\n    return x + 1\n\ndef twice(x):\n    return inc(inc(x)) * 2\n\nprint(twice(3))</code></pre>",
       "explainHtml": "מבפנים החוצה: <code class=\"tok\" dir=\"ltr\">inc(3)</code> הוא 4, <code class=\"tok\" dir=\"ltr\">inc(4)</code> הוא 5, ואז <code class=\"tok\" dir=\"ltr\">5 * 2 = 10</code>. הכפל ב-2 חל על התוצאה של שתי הקריאות."
      },
      "recap": "בקריאה מקוננת מחשבים מבפנים החוצה.",
      "recapHtml": "בקריאה מקוננת מחשבים מבפנים החוצה."
     },
     {
      "id": "C04-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef a():\n    print(\"a start\")\n    b()\n    print(\"a end\")\n\ndef b():\n    print(\"b\")\n\na()\n```",
      "options": [
       {
        "id": "a",
        "value": "`b`\n`a start`\n`a end`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">b</code><br><code class=\"tok\" dir=\"ltr\">a start</code><br><code class=\"tok\" dir=\"ltr\">a end</code>"
       },
       {
        "id": "b",
        "value": "`a start`\n`a end`\n`b`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">a start</code><br><code class=\"tok\" dir=\"ltr\">a end</code><br><code class=\"tok\" dir=\"ltr\">b</code>"
       },
       {
        "id": "c",
        "value": "`a start`\n`a end`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">a start</code><br><code class=\"tok\" dir=\"ltr\">a end</code>"
       },
       {
        "id": "d",
        "value": "`a start`\n`b`\n`a end`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">a start</code><br><code class=\"tok\" dir=\"ltr\">b</code><br><code class=\"tok\" dir=\"ltr\">a end</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`a` מדפיסה `a start`, ואז קוראת ל-`b` ומחכה: `b` מדפיסה `b` וחוזרת. רק אז `a` ממשיכה ומדפיסה `a end`. זה בסדר ש-`b` מוגדרת אחרי `a`, כי הקריאה `a()` באה אחרי שתי ההגדרות.",
      "recap": "הפונקציה הקוראת מחכה עד שהנקראת מסתיימת.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def a():\n    print(\"a start\")\n    b()\n    print(\"a end\")\n\ndef b():\n    print(\"b\")\n\na()</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">a</code> מדפיסה <code class=\"tok\" dir=\"ltr\">a start</code>, ואז קוראת ל-<code class=\"tok\" dir=\"ltr\">b</code> ומחכה: <code class=\"tok\" dir=\"ltr\">b</code> מדפיסה <code class=\"tok\" dir=\"ltr\">b</code> וחוזרת. רק אז <code class=\"tok\" dir=\"ltr\">a</code> ממשיכה ומדפיסה <code class=\"tok\" dir=\"ltr\">a end</code>. זה בסדר ש-<code class=\"tok\" dir=\"ltr\">b</code> מוגדרת אחרי <code class=\"tok\" dir=\"ltr\">a</code>, כי הקריאה <code class=\"tok\" dir=\"ltr\">a()</code> באה אחרי שתי ההגדרות.",
      "recapHtml": "הפונקציה הקוראת מחכה עד שהנקראת מסתיימת."
     },
     {
      "id": "C04-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef half(n):\n    return n // 2\n\ndef steps(n):\n    count = 0\n    while n > 1:\n        n = half(n)\n        count += 1\n    return count\n\nprint(steps(20), steps(1))\n```",
      "options": [
       {
        "id": "a",
        "value": "`5 0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 0</code>"
       },
       {
        "id": "b",
        "value": "`4 0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 0</code>"
       },
       {
        "id": "c",
        "value": "`3 0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 0</code>"
       },
       {
        "id": "d",
        "value": "`4 1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 1</code>"
       }
      ],
      "correctId": "b",
      "explanation": "עבור 20: 10, 5, 2, 1, ארבע קריאות ל-`half`, ולכן 4. עבור 1 התנאי `n > 1` שקר מההתחלה, והלולאה לא רצה: 0. כל קריאה ל-`steps` מתחילה עם `count` חדש.",
      "recap": "לכל קריאה יש משתנים מקומיים חדשים.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def half(n):\n    return n // 2\n\ndef steps(n):\n    count = 0\n    while n &gt; 1:\n        n = half(n)\n        count += 1\n    return count\n\nprint(steps(20), steps(1))</code></pre>",
      "explanationHtml": "עבור 20: 10, 5, 2, 1, ארבע קריאות ל-<code class=\"tok\" dir=\"ltr\">half</code>, ולכן 4. עבור 1 התנאי <code class=\"tok\" dir=\"ltr\">n &gt; 1</code> שקר מההתחלה, והלולאה לא רצה: 0. כל קריאה ל-<code class=\"tok\" dir=\"ltr\">steps</code> מתחילה עם <code class=\"tok\" dir=\"ltr\">count</code> חדש.",
      "recapHtml": "לכל קריאה יש משתנים מקומיים חדשים."
     },
     {
      "id": "C04-Q4",
      "step": {
       "type": "numeric",
       "prompt": "מה יודפס?\n```python\ndef digit_sum(n):\n    s = 0\n    while n > 0:\n        s += n % 10\n        n //= 10\n    return s\n\ndef root(n):\n    while n >= 10:\n        n = digit_sum(n)\n    return n\n\nprint(root(9875))\n```",
       "answer": 2,
       "tol": 0,
       "explain": "`digit_sum(9875)` הוא 29, עדיין 10 ומעלה. `digit_sum(29)` הוא 11, ו-`digit_sum(11)` הוא 2. עכשיו `2 >= 10` שקר, ו-`root` מחזירה 2.",
       "promptHtml": "מה יודפס?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def digit_sum(n):\n    s = 0\n    while n &gt; 0:\n        s += n % 10\n        n //= 10\n    return s\n\ndef root(n):\n    while n &gt;= 10:\n        n = digit_sum(n)\n    return n\n\nprint(root(9875))</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">digit_sum(9875)</code> הוא 29, עדיין 10 ומעלה. <code class=\"tok\" dir=\"ltr\">digit_sum(29)</code> הוא 11, ו-<code class=\"tok\" dir=\"ltr\">digit_sum(11)</code> הוא 2. עכשיו <code class=\"tok\" dir=\"ltr\">2 &gt;= 10</code> שקר, ו-<code class=\"tok\" dir=\"ltr\">root</code> מחזירה 2."
      },
      "recap": "פונקציה יכולה לקרוא לפונקציה אחרת בתוך לולאה עד שהתנאי נכשל.",
      "recapHtml": "פונקציה יכולה לקרוא לפונקציה אחרת בתוך לולאה עד שהתנאי נכשל."
     },
     {
      "id": "C04-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef f(x):\n    y = x * 2\n    return y\n\ndef g(x):\n    y = f(x) + f(x + 1)\n    return y + x\n\nprint(g(3))\n```",
      "options": [
       {
        "id": "a",
        "value": "`20`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">20</code>"
       },
       {
        "id": "b",
        "value": "`17`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">17</code>"
       },
       {
        "id": "c",
        "value": "`16`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">16</code>"
       },
       {
        "id": "d",
        "value": "`14`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">14</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`f(3)` מחזירה 6 ו-`f(4)` מחזירה 8, ולכן ה-`y` של `g` הוא 14, ו-`g` מחזירה `14 + 3 = 17`. ה-`y` בתוך `f` הוא משתנה אחר ולא דורס את ה-`y` של `g`. 14 שוכח את `+ x`.",
      "recap": "y של f ו-y של g הם משתנים נפרדים.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def f(x):\n    y = x * 2\n    return y\n\ndef g(x):\n    y = f(x) + f(x + 1)\n    return y + x\n\nprint(g(3))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">f(3)</code> מחזירה 6 ו-<code class=\"tok\" dir=\"ltr\">f(4)</code> מחזירה 8, ולכן ה-<code class=\"tok\" dir=\"ltr\">y</code> של <code class=\"tok\" dir=\"ltr\">g</code> הוא 14, ו-<code class=\"tok\" dir=\"ltr\">g</code> מחזירה <code class=\"tok\" dir=\"ltr\">14 + 3 = 17</code>. ה-<code class=\"tok\" dir=\"ltr\">y</code> בתוך <code class=\"tok\" dir=\"ltr\">f</code> הוא משתנה אחר ולא דורס את ה-<code class=\"tok\" dir=\"ltr\">y</code> של <code class=\"tok\" dir=\"ltr\">g</code>. 14 שוכח את <code class=\"tok\" dir=\"ltr\">+ x</code>.",
      "recapHtml": "y של f ו-y של g הם משתנים נפרדים."
     }
    ]
   },
   {
    "id": "C05",
    "order": 5,
    "icon": "📜",
    "title": "חוזה ופירוק לפונקציות",
    "goal": "אחרי השלב הזה אפשר לקרוא חוזה של פונקציה, לזהות קריאה שמפרה אותו, לכתוב בדיקת assert נכונה, ולחלק תוכנית לפונקציות.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p><b>חוזה</b> של פונקציה הוא הבטחה בין מי שכותב אותה למי שקורא לה:</p>\n    <ul>\n      <li><b>תנאי קדם (pre)</b>: מה חייב להיות נכון בקלט. אם הקורא מפר אותו, הפונקציה לא חייבת כלום (היא יכולה גם לקרוס).</li>\n      <li><b>תנאי אחר (post)</b>: מה הפונקציה מבטיחה להחזיר כשתנאי הקדם מתקיים.</li>\n    </ul>\n    <pre><code>def last_digit(n):\n    # pre:  n is an int, n &gt;= 0\n    # post: returns the last digit of n\n    return n % 10\n\nassert last_digit(907) == 7</code></pre>\n    <p><code>assert</code> בודק תנאי ושותק אם הוא אמת, וזורק <code>AssertionError</code> אם הוא שקר. בדיקה טובה משווה את מה שהפונקציה מחזירה לתנאי האחר, על קלט שמקיים את תנאי הקדם.</p>\n    <h3>פירוק לפונקציות</h3>\n    <p>כל פונקציה עושה <b>דבר אחד</b> ומחזירה תוצאה. קלט ופלט (<code>input</code>, <code>print</code>) נשארים בקוד הראשי. כך אפשר לבדוק כל פונקציה עם <code>assert</code> ולהשתמש בה שוב.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: קוראים את תנאי הקדם ובודקים שהקלט מקיים אותו; מחשבים לבד את מה שתנאי האחר מבטיח; ומשווים לפלט של הפונקציה.</div>\n    <div class=\"lesson-ex\">דוגמה: לפי החוזה, <code>last_digit(50)</code> חייב להיות 0. בדיקה <code>assert last_digit(50) == 5</code> היא בדיקה <b>שגויה</b>: היא תיכשל גם על פונקציה נכונה.</div>\n    <div class=\"lesson-rule\">🔑 תזכורת: <code>ch in \"aeiou\"</code> בודק אם התו <code>ch</code> מופיע במחרוזת <code>\"aeiou\"</code>, ומחזיר <code>True</code> או <code>False</code>. כך בודקים \"האם זו תנועה\" בשורה אחת.</div>\n    <div class=\"lesson-trap\">⚠️ פונקציה שמדפיסה במקום להחזיר, או שקוראת <code>input()</code> בעצמה, אי אפשר לבדוק עם <code>assert</code>.</div>"
    },
    "questions": [
     {
      "id": "C05-Q1",
      "step": {
       "type": "choice",
       "prompt": "נתונה פונקציה עם חוזה:\n```python\ndef safe_div(a, b):\n    # pre:  a, b are ints, b != 0\n    # post: returns a // b\n    return a // b\n```\nאיזו קריאה **מפרה את תנאי הקדם**?",
       "options": [
        {
         "id": "a",
         "value": "`safe_div(0, 5)`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">safe_div(0, 5)</code>"
        },
        {
         "id": "b",
         "value": "`safe_div(-6, 3)`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">safe_div(-6, 3)</code>"
        },
        {
         "id": "c",
         "value": "`safe_div(7, 2)`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">safe_div(7, 2)</code>"
        },
        {
         "id": "d",
         "value": "`safe_div(5, 0)`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">safe_div(5, 0)</code>"
        }
       ],
       "correctId": "d",
       "explain": "תנאי הקדם דורש `b != 0`, ורק ב-`safe_div(5, 0)` המחלק הוא 0 (והקריאה תזרוק `ZeroDivisionError`). `a = 0` ו-`a` שלילי מותרים: החוזה מגביל רק את `b`.",
       "promptHtml": "נתונה פונקציה עם חוזה:<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def safe_div(a, b):\n    # pre:  a, b are ints, b != 0\n    # post: returns a // b\n    return a // b</code></pre>איזו קריאה <strong>מפרה את תנאי הקדם</strong>?",
       "explainHtml": "תנאי הקדם דורש <code class=\"tok\" dir=\"ltr\">b != 0</code>, ורק ב-<code class=\"tok\" dir=\"ltr\">safe_div(5, 0)</code> המחלק הוא 0 (והקריאה תזרוק <code class=\"tok\" dir=\"ltr\">ZeroDivisionError</code>). <code class=\"tok\" dir=\"ltr\">a = 0</code> ו-<code class=\"tok\" dir=\"ltr\">a</code> שלילי מותרים: החוזה מגביל רק את <code class=\"tok\" dir=\"ltr\">b</code>."
      },
      "recap": "תנאי קדם מגביל את הקלט; קוראים בדיוק מה הוא אוסר.",
      "recapHtml": "תנאי קדם מגביל את הקלט; קוראים בדיוק מה הוא אוסר."
     },
     {
      "id": "C05-Q2",
      "step": {
       "type": "choice",
       "prompt": "החוזה של `last_digit(n)`: **תנאי קדם** `n` שלם, $n\\ge 0$; **תנאי אחר** מחזירה את הספרה האחרונה של `n`. איזו בדיקה **שגויה**, כלומר תיכשל גם על פונקציה שמקיימת את החוזה?",
       "options": [
        {
         "id": "a",
         "value": "`assert last_digit(9) == 9`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">assert last_digit(9) == 9</code>"
        },
        {
         "id": "b",
         "value": "`assert last_digit(0) == 0`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">assert last_digit(0) == 0</code>"
        },
        {
         "id": "c",
         "value": "`assert last_digit(907) == 7`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">assert last_digit(907) == 7</code>"
        },
        {
         "id": "d",
         "value": "`assert last_digit(50) == 5`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">assert last_digit(50) == 5</code>"
        }
       ],
       "correctId": "d",
       "explain": "הספרה האחרונה של 50 היא 0, לא 5, ולכן הבדיקה הזו נכשלת על פונקציה נכונה: הטעות בבדיקה, לא בקוד. שלוש האחרות תואמות את תנאי האחר: 7, 0 ו-9.",
       "promptHtml": "החוזה של <code class=\"tok\" dir=\"ltr\">last_digit(n)</code>: <strong>תנאי קדם</strong> <code class=\"tok\" dir=\"ltr\">n</code> שלם, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>≥</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">n\\ge 0</annotation></semantics></math></span>; <strong>תנאי אחר</strong> מחזירה את הספרה האחרונה של <code class=\"tok\" dir=\"ltr\">n</code>. איזו בדיקה <strong>שגויה</strong>, כלומר תיכשל גם על פונקציה שמקיימת את החוזה?",
       "explainHtml": "הספרה האחרונה של 50 היא 0, לא 5, ולכן הבדיקה הזו נכשלת על פונקציה נכונה: הטעות בבדיקה, לא בקוד. שלוש האחרות תואמות את תנאי האחר: 7, 0 ו-9."
      },
      "recap": "בדיקה משווה לתנאי האחר; בדיקה שגויה נכשלת על קוד נכון.",
      "recapHtml": "בדיקה משווה לתנאי האחר; בדיקה שגויה נכשלת על קוד נכון."
     },
     {
      "id": "C05-Q3",
      "step": {
       "type": "order",
       "prompt": "סדרו את השורות כך שהפונקציה תקיים את החוזה: **תנאי קדם** `s` מחרוזת של אותיות קטנות; **תנאי אחר** מחזירה את מספר התנועות (`a`, `e`, `i`, `o`, `u`) ב-`s`.",
       "lines": [
        "def count_vowels(s):",
        "    count = 0",
        "    for ch in s:",
        "        if ch in \"aeiou\":",
        "            count += 1",
        "    return count"
       ],
       "explain": "מאתחלים את המונה **לפני** הלולאה (אחרת הוא מתאפס בכל סיבוב), בודקים כל תו בתוך הלולאה, ומחזירים **אחרי** הלולאה, כשכל התווים נבדקו. על מחרוזת ריקה הלולאה לא רצה ומוחזר 0, כמו שהחוזה דורש.",
       "code": true,
       "promptHtml": "סדרו את השורות כך שהפונקציה תקיים את החוזה: <strong>תנאי קדם</strong> <code class=\"tok\" dir=\"ltr\">s</code> מחרוזת של אותיות קטנות; <strong>תנאי אחר</strong> מחזירה את מספר התנועות (<code class=\"tok\" dir=\"ltr\">a</code>, <code class=\"tok\" dir=\"ltr\">e</code>, <code class=\"tok\" dir=\"ltr\">i</code>, <code class=\"tok\" dir=\"ltr\">o</code>, <code class=\"tok\" dir=\"ltr\">u</code>) ב-<code class=\"tok\" dir=\"ltr\">s</code>.",
       "explainHtml": "מאתחלים את המונה <strong>לפני</strong> הלולאה (אחרת הוא מתאפס בכל סיבוב), בודקים כל תו בתוך הלולאה, ומחזירים <strong>אחרי</strong> הלולאה, כשכל התווים נבדקו. על מחרוזת ריקה הלולאה לא רצה ומוחזר 0, כמו שהחוזה דורש.",
       "linesHtml": [
        "def count_vowels(s):",
        "    count = 0",
        "    for ch in s:",
        "        if ch in \"aeiou\":",
        "            count += 1",
        "    return count"
       ]
      },
      "recap": "אתחול לפני הלולאה, return אחריה.",
      "recapHtml": "אתחול לפני הלולאה, return אחריה."
     },
     {
      "id": "C05-Q4",
      "question": "רוצים תוכנית שקוראת מספר שלם מהמשתמש, מחשבת את סכום הספרות שלו, ומדפיסה אם הסכום זוגי. איזו חלוקה לפונקציות היא הטובה ביותר?",
      "options": [
       {
        "id": "a",
        "value": "`digit_sum()` קוראת בעצמה `input()`, מחשבת ומחזירה את הסכום",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">digit_sum()</code> קוראת בעצמה <code class=\"tok\" dir=\"ltr\">input()</code>, מחשבת ומחזירה את הסכום"
       },
       {
        "id": "b",
        "value": "`digit_sum(n)` מחזירה את סכום הספרות; הקוד הראשי קורא `input()`, קורא ל-`digit_sum` ומדפיס את התשובה",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">digit_sum(n)</code> מחזירה את סכום הספרות; הקוד הראשי קורא <code class=\"tok\" dir=\"ltr\">input()</code>, קורא ל-<code class=\"tok\" dir=\"ltr\">digit_sum</code> ומדפיס את התשובה"
       },
       {
        "id": "c",
        "value": "פונקציה אחת `main()` שקוראת קלט, מחשבת את הסכום ומדפיסה, בלי `return`",
        "type": "text",
        "html": "פונקציה אחת <code class=\"tok\" dir=\"ltr\">main()</code> שקוראת קלט, מחשבת את הסכום ומדפיסה, בלי <code class=\"tok\" dir=\"ltr\">return</code>"
       },
       {
        "id": "d",
        "value": "`digit_sum(n)` מדפיסה את סכום הספרות במקום להחזיר אותו, והקוד הראשי בודק זוגיות",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">digit_sum(n)</code> מדפיסה את סכום הספרות במקום להחזיר אותו, והקוד הראשי בודק זוגיות"
       }
      ],
      "correctId": "b",
      "explanation": "בחלוקה הנכונה `digit_sum` עושה דבר אחד ומחזירה ערך, ולכן אפשר לבדוק אותה עם `assert digit_sum(472) == 13` ולהשתמש בה שוב. פונקציה שמדפיסה מחזירה `None` והקוד הראשי לא יכול לבדוק זוגיות; פונקציה שקוראת `input()` אי אפשר לבדוק בלי משתמש; ופונקציה אחת גדולה לא ניתנת לבדיקה ולשימוש חוזר.",
      "recap": "פונקציה מחשבת ומחזירה; input ו-print בקוד הראשי.",
      "questionHtml": "רוצים תוכנית שקוראת מספר שלם מהמשתמש, מחשבת את סכום הספרות שלו, ומדפיסה אם הסכום זוגי. איזו חלוקה לפונקציות היא הטובה ביותר?",
      "explanationHtml": "בחלוקה הנכונה <code class=\"tok\" dir=\"ltr\">digit_sum</code> עושה דבר אחד ומחזירה ערך, ולכן אפשר לבדוק אותה עם <code class=\"tok\" dir=\"ltr\">assert digit_sum(472) == 13</code> ולהשתמש בה שוב. פונקציה שמדפיסה מחזירה <code class=\"tok\" dir=\"ltr\">None</code> והקוד הראשי לא יכול לבדוק זוגיות; פונקציה שקוראת <code class=\"tok\" dir=\"ltr\">input()</code> אי אפשר לבדוק בלי משתמש; ופונקציה אחת גדולה לא ניתנת לבדיקה ולשימוש חוזר.",
      "recapHtml": "פונקציה מחשבת ומחזירה; input ו-print בקוד הראשי."
     },
     {
      "id": "C05-Q5",
      "question": "הקריאה בשורה האחרונה מפרה את תנאי הקדם. מה יקרה?\n```python\ndef avg_digit(n):\n    # pre:  n is an int, n > 0\n    # post: returns the average of the digits of n\n    s = 0\n    c = 0\n    while n > 0:\n        s += n % 10\n        c += 1\n        n //= 10\n    return s / c\n\nprint(avg_digit(0))\n```",
      "options": [
       {
        "id": "a",
        "value": "`0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0</code>"
       },
       {
        "id": "b",
        "value": "`None`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">None</code>"
       },
       {
        "id": "c",
        "value": "שגיאה: `ZeroDivisionError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">ZeroDivisionError</code>"
       },
       {
        "id": "d",
        "value": "`0.0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0.0</code>"
       }
      ],
      "correctId": "c",
      "explanation": "הקריאה מפרה את תנאי הקדם ($n > 0$). עבור 0 הלולאה לא רצה, `c` נשאר 0, ו-`s / c` זורק `ZeroDivisionError`. הפונקציה לא חייבת לטפל בקלט כזה, כי החוזה אסר אותו.",
      "recap": "קריאה שמפרה את תנאי הקדם יכולה לקרוס.",
      "questionHtml": "הקריאה בשורה האחרונה מפרה את תנאי הקדם. מה יקרה?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def avg_digit(n):\n    # pre:  n is an int, n &gt; 0\n    # post: returns the average of the digits of n\n    s = 0\n    c = 0\n    while n &gt; 0:\n        s += n % 10\n        c += 1\n        n //= 10\n    return s / c\n\nprint(avg_digit(0))</code></pre>",
      "explanationHtml": "הקריאה מפרה את תנאי הקדם (<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>&gt;</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">n &gt; 0</annotation></semantics></math></span>). עבור 0 הלולאה לא רצה, <code class=\"tok\" dir=\"ltr\">c</code> נשאר 0, ו-<code class=\"tok\" dir=\"ltr\">s / c</code> זורק <code class=\"tok\" dir=\"ltr\">ZeroDivisionError</code>. הפונקציה לא חייבת לטפל בקלט כזה, כי החוזה אסר אותו.",
      "recapHtml": "קריאה שמפרה את תנאי הקדם יכולה לקרוס."
     }
    ]
   },
   {
    "id": "C06",
    "order": 6,
    "icon": "🐞",
    "title": "ניפוי שגיאות שיטתי",
    "goal": "אחרי השלב הזה אפשר לנפות באג בארבעה שלבים, לקרוא הדפסת דיבאג, ולזהות את סוג השגיאה שקוד זורק.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p>ניפוי שגיאות שיטתי הולך בארבעה שלבים:</p>\n    <ul>\n      <li><b>שחזור</b>: מוצאים קלט קטן וקבוע שמראה את הבאג.</li>\n      <li><b>בידוד</b>: מוסיפים הדפסות ביניים ובודקים איפה הערכים מפסיקים להיות מה שציפינו.</li>\n      <li><b>השערה</b>: מנסחים במשפט אחד מה שגוי.</li>\n      <li><b>תיקון ובדיקה</b>: מתקנים ומריצים <b>את כל</b> הבדיקות, לא רק את הדוגמה שנכשלה.</li>\n    </ul>\n    <p>הדפסת דיבאג טובה מדפיסה גם את הקלט וגם את המצב:</p>\n    <pre><code>def total(n):\n    t = 0\n    i = 1\n    while i &lt;= n:\n        t = i\n        print(\"debug:\", i, t)\n        i += 1\n    return t</code></pre>\n    <p>ההדפסה מראה ש-<code>t</code> שווה תמיד ל-<code>i</code> ולא גדל: ההשערה היא ש-<code>t = i</code> דורס במקום לצבור.</p>\n    <h3>סוגי שגיאות</h3>\n    <p>השורה האחרונה בהודעת השגיאה אומרת מה קרה: <code>NameError</code> (שם שלא הוגדר), <code>TypeError</code> (פעולה על סוגים לא מתאימים, כמו מחרוזת ועוד מספר), <code>ZeroDivisionError</code>, <code>IndexError</code> (אינדקס מחוץ לטווח), <code>UnboundLocalError</code>. באג <b>לוגי</b> לא זורק שגיאה בכלל: הקוד רץ ומחזיר תשובה שגויה.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: לא מנחשים ומתקנים באקראי. משחזרים, מבודדים עם הדפסה, מנסחים השערה, ורק אז מתקנים ומריצים את כל הבדיקות.</div>\n    <div class=\"lesson-trap\">⚠️ מקרי קצה (0, מחרוזת ריקה) הם קלט שחזור מצוין: לולאה שלא רצה בכלל מסבירה הרבה באגים.</div>"
    },
    "questions": [
     {
      "id": "C06-Q1",
      "step": {
       "type": "order",
       "prompt": "סדרו את שלבי ניפוי השגיאות השיטתי.",
       "lines": [
        "מוצאים קלט קטן וקבוע שמראה את הבאג",
        "מוסיפים הדפסות ביניים ומוצאים איפה הערכים מפסיקים להיות נכונים",
        "מנסחים במשפט אחד מה שגוי בקוד",
        "מתקנים ומריצים את כל הבדיקות מחדש"
       ],
       "explain": "קודם צריך קלט שמראה את הבאג (שחזור), אחר כך מוצאים איפה הוא (בידוד), אחר כך מסבירים למה (השערה), ורק בסוף מתקנים ומריצים את כל הבדיקות, כדי לוודא שהתיקון לא שבר משהו אחר.",
       "promptHtml": "סדרו את שלבי ניפוי השגיאות השיטתי.",
       "explainHtml": "קודם צריך קלט שמראה את הבאג (שחזור), אחר כך מוצאים איפה הוא (בידוד), אחר כך מסבירים למה (השערה), ורק בסוף מתקנים ומריצים את כל הבדיקות, כדי לוודא שהתיקון לא שבר משהו אחר.",
       "linesHtml": [
        "מוצאים קלט קטן וקבוע שמראה את הבאג",
        "מוסיפים הדפסות ביניים ומוצאים איפה הערכים מפסיקים להיות נכונים",
        "מנסחים במשפט אחד מה שגוי בקוד",
        "מתקנים ומריצים את כל הבדיקות מחדש"
       ]
      },
      "recap": "שחזור, בידוד, השערה, תיקון ובדיקה.",
      "recapHtml": "שחזור, בידוד, השערה, תיקון ובדיקה."
     },
     {
      "id": "C06-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef total(n):\n    t = 0\n    i = 1\n    while i <= n:\n        t = i\n        print(\"debug:\", i, t)\n        i += 1\n    return t\n\nprint(total(3))\n```",
      "options": [
       {
        "id": "a",
        "value": "`6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">6</code>"
       },
       {
        "id": "b",
        "value": "`debug: 1 1`\n`debug: 2 2`\n`debug: 3 3`\n`6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">debug: 1 1</code><br><code class=\"tok\" dir=\"ltr\">debug: 2 2</code><br><code class=\"tok\" dir=\"ltr\">debug: 3 3</code><br><code class=\"tok\" dir=\"ltr\">6</code>"
       },
       {
        "id": "c",
        "value": "`debug: 1 1`\n`debug: 2 3`\n`debug: 3 6`\n`6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">debug: 1 1</code><br><code class=\"tok\" dir=\"ltr\">debug: 2 3</code><br><code class=\"tok\" dir=\"ltr\">debug: 3 6</code><br><code class=\"tok\" dir=\"ltr\">6</code>"
       },
       {
        "id": "d",
        "value": "`debug: 1 1`\n`debug: 2 2`\n`debug: 3 3`\n`3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">debug: 1 1</code><br><code class=\"tok\" dir=\"ltr\">debug: 2 2</code><br><code class=\"tok\" dir=\"ltr\">debug: 3 3</code><br><code class=\"tok\" dir=\"ltr\">3</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`t = i` דורס את `t` בכל סיבוב, ולכן בכל הדפסה `t` שווה ל-`i`, והפונקציה מחזירה 3. 6 הוא מה שהפונקציה **הייתה** צריכה להחזיר עם `t = t + i`. ההדפסה חושפת את הבאג.",
      "recap": "הדפסת דיבאג מראה מצב בכל סיבוב; t = i דורס.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def total(n):\n    t = 0\n    i = 1\n    while i &lt;= n:\n        t = i\n        print(\"debug:\", i, t)\n        i += 1\n    return t\n\nprint(total(3))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">t = i</code> דורס את <code class=\"tok\" dir=\"ltr\">t</code> בכל סיבוב, ולכן בכל הדפסה <code class=\"tok\" dir=\"ltr\">t</code> שווה ל-<code class=\"tok\" dir=\"ltr\">i</code>, והפונקציה מחזירה 3. 6 הוא מה שהפונקציה <strong>הייתה</strong> צריכה להחזיר עם <code class=\"tok\" dir=\"ltr\">t = t + i</code>. ההדפסה חושפת את הבאג.",
      "recapHtml": "הדפסת דיבאג מראה מצב בכל סיבוב; t = i דורס."
     },
     {
      "id": "C06-Q3",
      "step": {
       "type": "findbug",
       "prompt": "לפי החוזה, `total(n)` מחזירה $1 + 2 + \\dots + n$ (ו-0 עבור $n = 0$). באיזו שורה הבאג?",
       "lines": [
        "def total(n):",
        "    t = 0",
        "    i = 1",
        "    while i <= n:",
        "        t = i",
        "        i += 1",
        "    return t"
       ],
       "bugIndex": 4,
       "code": true,
       "explain": "`t = i` מחליף את הסכום בערך הנוכחי במקום להוסיף אליו. צריך `t = t + i`. שימו לב: `total(1)` ו-`total(0)` עוברים גם עם הבאג, ורק `total(3)` חושף אותו.",
       "promptHtml": "לפי החוזה, <code class=\"tok\" dir=\"ltr\">total(n)</code> מחזירה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mn>2</mn><mo>+</mo><mo>⋯</mo><mo>+</mo><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">1 + 2 + \\dots + n</annotation></semantics></math></span> (ו-0 עבור <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">n = 0</annotation></semantics></math></span>). באיזו שורה הבאג?",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">t = i</code> מחליף את הסכום בערך הנוכחי במקום להוסיף אליו. צריך <code class=\"tok\" dir=\"ltr\">t = t + i</code>. שימו לב: <code class=\"tok\" dir=\"ltr\">total(1)</code> ו-<code class=\"tok\" dir=\"ltr\">total(0)</code> עוברים גם עם הבאג, ורק <code class=\"tok\" dir=\"ltr\">total(3)</code> חושף אותו.",
       "linesHtml": [
        "def total(n):",
        "    t = 0",
        "    i = 1",
        "    while i &lt;= n:",
        "        t = i",
        "        i += 1",
        "    return t"
       ]
      },
      "recap": "צבירה היא t = t + i, לא t = i.",
      "recapHtml": "צבירה היא t = t + i, לא t = i."
     },
     {
      "id": "C06-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\nword = \"cat\"\nn = 3\nprint(word + n)\n```",
      "options": [
       {
        "id": "a",
        "value": "שגיאה: `NameError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">NameError</code>"
       },
       {
        "id": "b",
        "value": "`cat3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">cat3</code>"
       },
       {
        "id": "c",
        "value": "שגיאה: `ValueError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">ValueError</code>"
       },
       {
        "id": "d",
        "value": "שגיאה: `TypeError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">TypeError</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`+` בין מחרוזת למספר אינו מוגדר, ולכן נזרקת `TypeError`. פייתון לא ממירה אוטומטית ל-`cat3`; צריך `word + str(n)`. כל השמות מוגדרים, ולכן אין `NameError`.",
      "recap": "מחרוזת + מספר זורק TypeError.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>word = \"cat\"\nn = 3\nprint(word + n)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">+</code> בין מחרוזת למספר אינו מוגדר, ולכן נזרקת <code class=\"tok\" dir=\"ltr\">TypeError</code>. פייתון לא ממירה אוטומטית ל-<code class=\"tok\" dir=\"ltr\">cat3</code>; צריך <code class=\"tok\" dir=\"ltr\">word + str(n)</code>. כל השמות מוגדרים, ולכן אין <code class=\"tok\" dir=\"ltr\">NameError</code>.",
      "recapHtml": "מחרוזת + מספר זורק TypeError."
     },
     {
      "id": "C06-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef count_digits(n):\n    c = 0\n    while n > 0:\n        n = n // 10\n        c += 1\n        print(\"debug:\", n, c)\n    return c\n\nprint(count_digits(0))\n```",
      "options": [
       {
        "id": "a",
        "value": "`debug: 0 1`\n`1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">debug: 0 1</code><br><code class=\"tok\" dir=\"ltr\">1</code>"
       },
       {
        "id": "b",
        "value": "`1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1</code>"
       },
       {
        "id": "c",
        "value": "(אין פלט)",
        "type": "text",
        "html": "(אין פלט)"
       },
       {
        "id": "d",
        "value": "`0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0</code>"
       }
      ],
      "correctId": "d",
      "explanation": "עבור 0 התנאי `n > 0` שקר מההתחלה, ולכן אין אף הדפסת דיבאג, והפונקציה מחזירה 0. ההיעדר של שורות `debug` הוא הבידוד: הוא מראה שהלולאה לא רצה, וזה הבאג (למספר 0 יש ספרה אחת).",
      "recap": "כשאין הדפסת דיבאג בכלל, הלולאה לא רצה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def count_digits(n):\n    c = 0\n    while n &gt; 0:\n        n = n // 10\n        c += 1\n        print(\"debug:\", n, c)\n    return c\n\nprint(count_digits(0))</code></pre>",
      "explanationHtml": "עבור 0 התנאי <code class=\"tok\" dir=\"ltr\">n &gt; 0</code> שקר מההתחלה, ולכן אין אף הדפסת דיבאג, והפונקציה מחזירה 0. ההיעדר של שורות <code class=\"tok\" dir=\"ltr\">debug</code> הוא הבידוד: הוא מראה שהלולאה לא רצה, וזה הבאג (למספר 0 יש ספרה אחת).",
      "recapHtml": "כשאין הדפסת דיבאג בכלל, הלולאה לא רצה."
     }
    ]
   },
   {
    "id": "C07",
    "order": 7,
    "icon": "🤖",
    "title": "באגים בקוד של AI",
    "goal": "אחרי השלב הזה אפשר למצוא באג בקוד שכלי AI כתב, לבחור בדיקה שחושפת אותו, ולשאול את ה-AI שאלת המשך טובה.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p>כלי AI כותבים קוד שנראה נכון ונכשל במקרים מסוימים. בודקים אותו כמו קוד של אדם אחר: קוראים את החוזה, ומריצים בראש על דוגמה קטנה ועל מקרי קצה. חמשת הבאגים שחוזרים:</p>\n    <table><thead><tr><th>באג</th><th>איך הוא נראה</th></tr></thead>\n    <tbody><tr><td>off-by-one</td><td><code>range(1, len(s))</code> מדלג על הראשון; <code>range(1, n)</code> מדלג על האחרון</td></tr>\n    <tr><td>ערך התחלתי שגוי</td><td>מינימום שמאותחל ל-0</td></tr>\n    <tr><td><code>return</code> בתוך הלולאה</td><td>מחליט אחרי האיבר הראשון</td></tr>\n    <tr><td>תנאי שגוי בגבול</td><td><code>&gt;</code> כשהחוזה אומר \"ומעלה\"</td></tr>\n    <tr><td>מקרה קצה</td><td>לולאה שלא רצה על 0 או על מחרוזת ריקה</td></tr></tbody></table>\n    <h3>איזו בדיקה חושפת את הבאג?</h3>\n    <p>בוחרים קלט שעליו הקוד השבור והחוזה <b>לא מסכימים</b>. בדיקות \"רגילות\" עוברות לרוב גם על קוד שבור; את הבאג חושפים מקרי קצה: 0, מחרוזת ריקה, האיבר הראשון או האחרון, ערך הגבול בדיוק.</p>\n    <pre><code>def count_a(s):\n    count = 0\n    for i in range(1, len(s)):\n        if s[i] == \"a\":\n            count += 1\n    return count</code></pre>\n    <p>על <code>\"banana\"</code> הקוד מחזיר 3, וזה נכון. רק מחרוזת שמתחילה ב-<code>a</code>, כמו <code>\"apple\"</code>, חושפת שאינדקס 0 לא נבדק.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: לכל אפשרות בדיקה מחשבים שני ערכים: מה הקוד מחזיר, ומה החוזה דורש. הבדיקה שחושפת את הבאג היא זו שבה הם שונים.</div>\n    <div class=\"lesson-trap\">⚠️ \"זה עובד, בדקתי\" של AI אינו הוכחה. שאלת המשך טובה מבקשת ממנו הרצה על מקרה קצה מסוים, או דוגמה נגדית.</div>"
    },
    "questions": [
     {
      "id": "C07-Q1",
      "step": {
       "type": "choice",
       "prompt": "החוזה: `count_a(s)` מחזירה כמה פעמים מופיע `a` ב-`s`. כלי AI כתב:\n```python\ndef count_a(s):\n    count = 0\n    for i in range(1, len(s)):\n        if s[i] == \"a\":\n            count += 1\n    return count\n```\nאיזה קלט **חושף** את הבאג?",
       "options": [
        {
         "id": "a",
         "value": "`\"xyz\"`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">\"xyz\"</code>"
        },
        {
         "id": "b",
         "value": "`\"\"`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">\"\"</code>"
        },
        {
         "id": "c",
         "value": "`\"banana\"`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">\"banana\"</code>"
        },
        {
         "id": "d",
         "value": "`\"apple\"`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">\"apple\"</code>"
        }
       ],
       "correctId": "d",
       "explain": "`range(1, len(s))` לא בודק את אינדקס 0. ב-`\"apple\"` ה-`a` היחיד נמצא בהתחלה: הקוד מחזיר 0 והחוזה דורש 1. ב-`\"banana\"` אין `a` בהתחלה ולכן התשובה נכונה (3), ובמחרוזת ריקה וב-`\"xyz\"` שניהם 0.",
       "promptHtml": "החוזה: <code class=\"tok\" dir=\"ltr\">count_a(s)</code> מחזירה כמה פעמים מופיע <code class=\"tok\" dir=\"ltr\">a</code> ב-<code class=\"tok\" dir=\"ltr\">s</code>. כלי AI כתב:<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def count_a(s):\n    count = 0\n    for i in range(1, len(s)):\n        if s[i] == \"a\":\n            count += 1\n    return count</code></pre>איזה קלט <strong>חושף</strong> את הבאג?",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">range(1, len(s))</code> לא בודק את אינדקס 0. ב-<code class=\"tok\" dir=\"ltr\">\"apple\"</code> ה-<code class=\"tok\" dir=\"ltr\">a</code> היחיד נמצא בהתחלה: הקוד מחזיר 0 והחוזה דורש 1. ב-<code class=\"tok\" dir=\"ltr\">\"banana\"</code> אין <code class=\"tok\" dir=\"ltr\">a</code> בהתחלה ולכן התשובה נכונה (3), ובמחרוזת ריקה וב-<code class=\"tok\" dir=\"ltr\">\"xyz\"</code> שניהם 0."
      },
      "recap": "בדיקה חושפת באג רק אם הקוד והחוזה לא מסכימים עליה.",
      "recapHtml": "בדיקה חושפת באג רק אם הקוד והחוזה לא מסכימים עליה."
     },
     {
      "id": "C07-Q2",
      "step": {
       "type": "findbug",
       "prompt": "החוזה: `min_digit(n)` עבור $n > 0$ מחזירה את הספרה הקטנה ביותר של `n`. כלי AI כתב את הקוד, ו-`min_digit(375)` מחזירה 0. באיזו שורה הבאג?",
       "lines": [
        "def min_digit(n):",
        "    best = 0",
        "    while n > 0:",
        "        d = n % 10",
        "        if d < best:",
        "            best = d",
        "        n //= 10",
        "    return best"
       ],
       "bugIndex": 1,
       "code": true,
       "explain": "ערך התחלתי 0 קטן מכל ספרה, ולכן `d < best` אף פעם לא מתקיים והתשובה תמיד 0. מאתחלים לערך הגדול ביותר האפשרי (9), או לספרה הראשונה. על `507` הבאג מוסתר, כי שם התשובה באמת 0.",
       "promptHtml": "החוזה: <code class=\"tok\" dir=\"ltr\">min_digit(n)</code> עבור <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>&gt;</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">n &gt; 0</annotation></semantics></math></span> מחזירה את הספרה הקטנה ביותר של <code class=\"tok\" dir=\"ltr\">n</code>. כלי AI כתב את הקוד, ו-<code class=\"tok\" dir=\"ltr\">min_digit(375)</code> מחזירה 0. באיזו שורה הבאג?",
       "explainHtml": "ערך התחלתי 0 קטן מכל ספרה, ולכן <code class=\"tok\" dir=\"ltr\">d &lt; best</code> אף פעם לא מתקיים והתשובה תמיד 0. מאתחלים לערך הגדול ביותר האפשרי (9), או לספרה הראשונה. על <code class=\"tok\" dir=\"ltr\">507</code> הבאג מוסתר, כי שם התשובה באמת 0.",
       "linesHtml": [
        "def min_digit(n):",
        "    best = 0",
        "    while n &gt; 0:",
        "        d = n % 10",
        "        if d &lt; best:",
        "            best = d",
        "        n //= 10",
        "    return best"
       ]
      },
      "recap": "מינימום מאתחלים לערך גדול, לא ל-0.",
      "recapHtml": "מינימום מאתחלים לערך גדול, לא ל-0."
     },
     {
      "id": "C07-Q3",
      "question": "החוזה: `all_even(n)` מחזירה `True` אם **כל** הספרות של `n` זוגיות. כלי AI כתב את הקוד. מה ידפיס הקוד?\n```python\ndef all_even(n):\n    while n > 0:\n        if n % 2 == 0:\n            return True\n        else:\n            return False\n        n //= 10\n\nprint(all_even(182), all_even(2468))\n```",
      "options": [
       {
        "id": "a",
        "value": "`False True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False True</code>"
       },
       {
        "id": "b",
        "value": "`False False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False False</code>"
       },
       {
        "id": "c",
        "value": "`True False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True False</code>"
       },
       {
        "id": "d",
        "value": "`True True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True True</code>"
       }
      ],
      "correctId": "d",
      "explanation": "יש `return` בשני הענפים, ולכן הפונקציה מחליטה לפי הספרה **האחרונה** בלבד: 2 ו-8 זוגיות, ושתי הקריאות מחזירות `True`. לפי החוזה (\"כל הספרות זוגיות\") `all_even(182)` צריכה להחזיר `False` בגלל ה-1. השורה `n //= 10` אף פעם לא רצה.",
      "recap": "return בתוך הלולאה מחליט אחרי האיבר הראשון.",
      "questionHtml": "החוזה: <code class=\"tok\" dir=\"ltr\">all_even(n)</code> מחזירה <code class=\"tok\" dir=\"ltr\">True</code> אם <strong>כל</strong> הספרות של <code class=\"tok\" dir=\"ltr\">n</code> זוגיות. כלי AI כתב את הקוד. מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def all_even(n):\n    while n &gt; 0:\n        if n % 2 == 0:\n            return True\n        else:\n            return False\n        n //= 10\n\nprint(all_even(182), all_even(2468))</code></pre>",
      "explanationHtml": "יש <code class=\"tok\" dir=\"ltr\">return</code> בשני הענפים, ולכן הפונקציה מחליטה לפי הספרה <strong>האחרונה</strong> בלבד: 2 ו-8 זוגיות, ושתי הקריאות מחזירות <code class=\"tok\" dir=\"ltr\">True</code>. לפי החוזה (\"כל הספרות זוגיות\") <code class=\"tok\" dir=\"ltr\">all_even(182)</code> צריכה להחזיר <code class=\"tok\" dir=\"ltr\">False</code> בגלל ה-1. השורה <code class=\"tok\" dir=\"ltr\">n //= 10</code> אף פעם לא רצה.",
      "recapHtml": "return בתוך הלולאה מחליט אחרי האיבר הראשון."
     },
     {
      "id": "C07-Q4",
      "step": {
       "type": "choice",
       "prompt": "החוזה: `is_teen(age)` מחזירה `True` עבור גיל 13 עד 19 **כולל**. כלי AI כתב:\n```python\ndef is_teen(age):\n    return 13 < age < 19\n```\nאיזו מהבדיקות הבאות **חושפת** את הבאג?",
       "options": [
        {
         "id": "a",
         "value": "`is_teen(19)`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">is_teen(19)</code>"
        },
        {
         "id": "b",
         "value": "`is_teen(15)`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">is_teen(15)</code>"
        },
        {
         "id": "c",
         "value": "`is_teen(25)`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">is_teen(25)</code>"
        },
        {
         "id": "d",
         "value": "`is_teen(8)`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">is_teen(8)</code>"
        }
       ],
       "correctId": "a",
       "explain": "הבאג בגבולות: `<` לא כולל את 13 ואת 19. עבור 19 הקוד מחזיר `False` והחוזה דורש `True`. עבור 15, 25 ו-8 הקוד והחוזה מסכימים (`True`, `False`, `False`), ולכן הבדיקות האלה עוברות על הקוד השבור.",
       "promptHtml": "החוזה: <code class=\"tok\" dir=\"ltr\">is_teen(age)</code> מחזירה <code class=\"tok\" dir=\"ltr\">True</code> עבור גיל 13 עד 19 <strong>כולל</strong>. כלי AI כתב:<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def is_teen(age):\n    return 13 &lt; age &lt; 19</code></pre>איזו מהבדיקות הבאות <strong>חושפת</strong> את הבאג?",
       "explainHtml": "הבאג בגבולות: <code class=\"tok\" dir=\"ltr\">&lt;</code> לא כולל את 13 ואת 19. עבור 19 הקוד מחזיר <code class=\"tok\" dir=\"ltr\">False</code> והחוזה דורש <code class=\"tok\" dir=\"ltr\">True</code>. עבור 15, 25 ו-8 הקוד והחוזה מסכימים (<code class=\"tok\" dir=\"ltr\">True</code>, <code class=\"tok\" dir=\"ltr\">False</code>, <code class=\"tok\" dir=\"ltr\">False</code>), ולכן הבדיקות האלה עוברות על הקוד השבור."
      },
      "recap": "באג גבול נחשף רק בבדיקה על ערך הגבול בדיוק.",
      "recapHtml": "באג גבול נחשף רק בבדיקה על ערך הגבול בדיוק."
     },
     {
      "id": "C07-Q5",
      "step": {
       "type": "fillblank",
       "prompt": "החוזה: `sum_to(n)` עבור $n\\ge 0$ מחזירה $1 + 2 + \\dots + n$. כלי AI כתב `for i in range(1, n):` והתשובה עבור 4 יצאה 6 במקום 10. השלימו את השורה הנכונה.",
       "lines": [
        "def sum_to(n):",
        "    total = 0",
        "___",
        "        total += i",
        "    return total"
       ],
       "blankIndex": 2,
       "options": [
        {
         "id": "a",
         "value": "    for i in range(1, n):",
         "type": "text",
         "html": "    for i in range(1, n):"
        },
        {
         "id": "b",
         "value": "    for i in range(n):",
         "type": "text",
         "html": "    for i in range(n):"
        },
        {
         "id": "c",
         "value": "    for i in range(1, n + 1):",
         "type": "text",
         "html": "    for i in range(1, n + 1):"
        },
        {
         "id": "d",
         "value": "    for i in range(2, n + 1):",
         "type": "text",
         "html": "    for i in range(2, n + 1):"
        }
       ],
       "correctId": "c",
       "code": true,
       "explain": "`range` עוצר לפני הסוף, ולכן כדי לכלול את `n` כותבים `n + 1`. `range(1, n)` ו-`range(n)` מפספסים את `n`, ו-`range(2, n + 1)` מפספס את 1 (ונכשל כבר על `sum_to(1)`).",
       "promptHtml": "החוזה: <code class=\"tok\" dir=\"ltr\">sum_to(n)</code> עבור <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>≥</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">n\\ge 0</annotation></semantics></math></span> מחזירה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mn>2</mn><mo>+</mo><mo>⋯</mo><mo>+</mo><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">1 + 2 + \\dots + n</annotation></semantics></math></span>. כלי AI כתב <code class=\"tok\" dir=\"ltr\">for i in range(1, n):</code> והתשובה עבור 4 יצאה 6 במקום 10. השלימו את השורה הנכונה.",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">range</code> עוצר לפני הסוף, ולכן כדי לכלול את <code class=\"tok\" dir=\"ltr\">n</code> כותבים <code class=\"tok\" dir=\"ltr\">n + 1</code>. <code class=\"tok\" dir=\"ltr\">range(1, n)</code> ו-<code class=\"tok\" dir=\"ltr\">range(n)</code> מפספסים את <code class=\"tok\" dir=\"ltr\">n</code>, ו-<code class=\"tok\" dir=\"ltr\">range(2, n + 1)</code> מפספס את 1 (ונכשל כבר על <code class=\"tok\" dir=\"ltr\">sum_to(1)</code>).",
       "linesHtml": [
        "def sum_to(n):",
        "    total = 0",
        "___",
        "        total += i",
        "    return total"
       ]
      },
      "recap": "כדי לכלול את n: range(1, n + 1).",
      "recapHtml": "כדי לכלול את n: range(1, n + 1)."
     },
     {
      "id": "C07-Q6",
      "question": "כלי AI כתב פונקציה `last_index(s, ch)` ואמר: \"בדקתי, היא עובדת.\" איזו שאלת המשך היא **הטובה ביותר**?",
      "options": [
       {
        "id": "a",
        "value": "תכתוב אותה שוב בצורה אחרת.",
        "type": "text",
        "html": "תכתוב אותה שוב בצורה אחרת."
       },
       {
        "id": "b",
        "value": "תודה, אז אפשר להגיש אותה.",
        "type": "text",
        "html": "תודה, אז אפשר להגיש אותה."
       },
       {
        "id": "c",
        "value": "אתה בטוח שהיא עובדת?",
        "type": "text",
        "html": "אתה בטוח שהיא עובדת?"
       },
       {
        "id": "d",
        "value": "מה הפונקציה מחזירה כש-`ch` מופיע רק באינדקס 0, וכש-`s` ריקה? הראה את ההרצה.",
        "type": "text",
        "html": "מה הפונקציה מחזירה כש-<code class=\"tok\" dir=\"ltr\">ch</code> מופיע רק באינדקס 0, וכש-<code class=\"tok\" dir=\"ltr\">s</code> ריקה? הראה את ההרצה."
       }
      ],
      "correctId": "d",
      "explanation": "שאלת המשך טובה מבקשת **ראיה** על מקרי קצה מסוימים: התו בהתחלה (שם נכשלות לולאות שעוצרות לפני 0) והמחרוזת הריקה. \"אתה בטוח?\" מזמין עוד \"כן\" בלי בדיקה, כתיבה מחדש לא מוכיחה שום דבר, והגשה בלי בדיקה מעבירה את הבאג הלאה.",
      "recap": "שאלת המשך טובה מבקשת הרצה על מקרה קצה מסוים.",
      "questionHtml": "כלי AI כתב פונקציה <code class=\"tok\" dir=\"ltr\">last_index(s, ch)</code> ואמר: \"בדקתי, היא עובדת.\" איזו שאלת המשך היא <strong>הטובה ביותר</strong>?",
      "explanationHtml": "שאלת המשך טובה מבקשת <strong>ראיה</strong> על מקרי קצה מסוימים: התו בהתחלה (שם נכשלות לולאות שעוצרות לפני 0) והמחרוזת הריקה. \"אתה בטוח?\" מזמין עוד \"כן\" בלי בדיקה, כתיבה מחדש לא מוכיחה שום דבר, והגשה בלי בדיקה מעבירה את הבאג הלאה.",
      "recapHtml": "שאלת המשך טובה מבקשת הרצה על מקרה קצה מסוים."
     }
    ]
   },
   {
    "id": "C08",
    "order": 8,
    "icon": "🏆",
    "title": "אתגר הפונקציות והבאגים",
    "goal": "אחרי השלב הזה אפשר לפתור שאלות בסגנון המבחן על print מול return, משתנים מקומיים, שרשרת קריאות ובאגים בקוד של AI.",
    "source": "ai-verified",
    "boss": true,
    "lesson": {
     "html": "    <p>אתגר סיום: שש שאלות מבנק השאלות של הקורס. לפני שעונים, מפעילים את הכללים מהשלבים הקודמים:</p>\n    <ul>\n      <li>פונקציה בלי <code>return</code> מחזירה <code>None</code>, גם אם היא מדפיסה.</li>\n      <li>השמה למשתנה בתוך פונקציה הופכת אותו למקומי בכולה, וקריאה שלו לפני ההשמה זורקת <code>UnboundLocalError</code>.</li>\n      <li>בשרשרת קריאות מחשבים מבפנים החוצה ומחליפים כל קריאה בערך שלה.</li>\n      <li><code>return</code> בתוך הלולאה מחליט אחרי האיבר הראשון.</li>\n      <li>לולאה אחורה שצריכה להגיע לאינדקס 0 עוצרת ב-<code>-1</code>; <code>range</code> לא כולל את הסוף.</li>\n    </ul>\n    <div class=\"lesson-rule\">🔑 בשאלות על קוד של AI: משווים את מה שהקוד עושה בפועל למה שהחוזה (או ה-AI) טוען, ומחפשים קלט שבו הם לא מסכימים.</div>"
    },
    "questions": [
     {
      "bankId": "SAMP-08-Q1",
      "recap": "print בתוך הפונקציה מדפיס, אבל היא מחזירה None.",
      "recapHtml": "print בתוך הפונקציה מדפיס, אבל היא מחזירה None."
     },
     {
      "bankId": "SAMP-08-Q3",
      "recap": "השמה בפונקציה הופכת את total למקומי: UnboundLocalError.",
      "recapHtml": "השמה בפונקציה הופכת את total למקומי: UnboundLocalError."
     },
     {
      "bankId": "SAMP-08-Q5",
      "recap": "מבפנים החוצה: g(3) = f(2) * 2 = (4 + 9) * 2.",
      "recapHtml": "מבפנים החוצה: g(3) = f(2) * 2 = (4 + 9) * 2."
     },
     {
      "bankId": "SAMP-08-Q14",
      "recap": "return True בתוך הלולאה מחליט אחרי הזוג הראשון.",
      "recapHtml": "return True בתוך הלולאה מחליט אחרי הזוג הראשון."
     },
     {
      "bankId": "SAMP-08-Q17",
      "recap": "range(len(s) - 1, 0, -1) לא מגיע לאינדקס 0.",
      "recapHtml": "range(len(s) - 1, 0, -1) לא מגיע לאינדקס 0."
     },
     {
      "bankId": "SAMP-07-Q7",
      "recap": "range לא כולל את הסוף: 0 לא מודפס.",
      "recapHtml": "range לא כולל את הסוף: 0 לא מודפס."
     }
    ]
   }
  ]
 },
 "lists_complexity": {
  "levels": [
   {
    "id": "C01",
    "order": 1,
    "icon": "📋",
    "title": "אינדקסים, חיתוך ושינוי רשימה",
    "goal": "אחרי השלב הזה אפשר לחשב מה מחזירים אינדקס וחיתוך, ומה עושים append, pop, insert ו-remove לרשימה.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>רשימה היא סדרה של ערכים בסוגריים מרובעים. האינדקס של האיבר הראשון הוא <code>0</code>, והאחרון הוא <code>len(a) - 1</code>. אינדקס שלילי סופר מהסוף: <code>a[-1]</code> הוא האיבר האחרון. אינדקס מחוץ לטווח זורק <code>IndexError</code>.</p>\n    <p><b>חיתוך</b> <code>a[i:j]</code> יוצר <b>רשימה חדשה</b> עם האיברים מאינדקס <code>i</code> ועד <code>j</code>, <b>לא כולל</b> <code>j</code>. אפשר להשמיט קצה: <code>a[:2]</code> הם שני הראשונים, <code>a[-2:]</code> הם שני האחרונים.</p>\n    <table><thead><tr><th>פעולה</th><th>מה היא עושה</th></tr></thead>\n    <tbody><tr><td><code>a.append(x)</code></td><td>מוסיפה את <code>x</code> כאיבר <b>אחד</b> בסוף</td></tr>\n    <tr><td><code>a.pop()</code></td><td>מוציאה ומחזירה את האחרון; <code>a.pop(i)</code> את האיבר באינדקס <code>i</code></td></tr>\n    <tr><td><code>a.insert(i, x)</code></td><td>מכניסה את <code>x</code> במקום <code>i</code> ודוחפת את השאר ימינה</td></tr>\n    <tr><td><code>a.remove(x)</code></td><td>מוחקת את המופע <b>הראשון</b> של הערך <code>x</code></td></tr>\n    <tr><td><code>a + b</code></td><td>שרשור: רשימה חדשה עם האיברים של שתיהן</td></tr></tbody></table>\n    <pre><code>a = [10, 20, 30, 40]\nprint(a[0], a[-1], a[1:3])\na.append(50)\nx = a.pop(0)\na.insert(1, 99)\nprint(x, a)</code></pre>\n    <p>הפלט:</p><pre><code>10 40 [20, 30]\n10 [20, 99, 30, 40, 50]</code></pre>\n    <div class=\"lesson-rule\">🔑 מתכון: כתבו את הרשימה עם האינדקסים מתחתיה, ועדכנו אותה שורה אחרי שורה.</div>\n    <div class=\"lesson-trap\">⚠️ <code>a.append([3, 4])</code> מוסיפה איבר <b>אחד</b> שהוא רשימה, ואילו <code>a + [3, 4]</code> מוסיפה שני איברים.</div>"
    },
    "questions": [
     {
      "id": "C01-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\na = [4, 8, 15, 16, 23, 42]\nprint(a[2], a[-2], len(a))\n```",
      "options": [
       {
        "id": "a",
        "value": "`15 23 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">15 23 6</code>"
       },
       {
        "id": "b",
        "value": "`15 16 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">15 16 6</code>"
       },
       {
        "id": "c",
        "value": "`15 23 5`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">15 23 5</code>"
       },
       {
        "id": "d",
        "value": "`8 16 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8 16 6</code>"
       }
      ],
      "correctId": "a",
      "explanation": "האינדקס מתחיל ב-0, לכן `a[2]` הוא האיבר השלישי, `15`. `a[-2]` הוא השני מהסוף, `23`. ברשימה 6 איברים. התשובות עם `8` או `16` סופרות מ-1 במקום מ-0, ו-`5` הוא האינדקס האחרון, לא האורך.",
      "recap": "האינדקס מתחיל ב-0; a[-1] הוא האחרון.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [4, 8, 15, 16, 23, 42]\nprint(a[2], a[-2], len(a))</code></pre>",
      "explanationHtml": "האינדקס מתחיל ב-0, לכן <code class=\"tok\" dir=\"ltr\">a[2]</code> הוא האיבר השלישי, <code class=\"tok\" dir=\"ltr\">15</code>. <code class=\"tok\" dir=\"ltr\">a[-2]</code> הוא השני מהסוף, <code class=\"tok\" dir=\"ltr\">23</code>. ברשימה 6 איברים. התשובות עם <code class=\"tok\" dir=\"ltr\">8</code> או <code class=\"tok\" dir=\"ltr\">16</code> סופרות מ-1 במקום מ-0, ו-<code class=\"tok\" dir=\"ltr\">5</code> הוא האינדקס האחרון, לא האורך.",
      "recapHtml": "האינדקס מתחיל ב-0; a[-1] הוא האחרון."
     },
     {
      "id": "C01-Q2",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\na = [5, 10, 15, 20, 25]\nb = a[1:4]\nprint(len(b))\n```",
       "answer": 3,
       "tol": 0,
       "explain": "החיתוך `a[1:4]` לוקח את האינדקסים 1, 2 ו-3 (בלי 4): `[10, 15, 20]`, שלושה איברים.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [5, 10, 15, 20, 25]\nb = a[1:4]\nprint(len(b))</code></pre>",
       "explainHtml": "החיתוך <code class=\"tok\" dir=\"ltr\">a[1:4]</code> לוקח את האינדקסים 1, 2 ו-3 (בלי 4): <code class=\"tok\" dir=\"ltr\">[10, 15, 20]</code>, שלושה איברים."
      },
      "recap": "a[i:j] כולל את i ולא כולל את j.",
      "recapHtml": "a[i:j] כולל את i ולא כולל את j."
     },
     {
      "id": "C01-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\na = [1, 2, 3]\nprint(a[3])\n```",
      "options": [
       {
        "id": "a",
        "value": "שגיאה: `TypeError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">TypeError</code>"
       },
       {
        "id": "b",
        "value": "שגיאה: `IndexError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">IndexError</code>"
       },
       {
        "id": "c",
        "value": "`None`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">None</code>"
       },
       {
        "id": "d",
        "value": "`3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3</code>"
       }
      ],
      "correctId": "b",
      "explanation": "ברשימה באורך 3 האינדקסים החוקיים הם 0, 1 ו-2. `a[3]` מחוץ לטווח ולכן נזרקת `IndexError`. פייתון לא מחזירה `None` ולא את האיבר האחרון.",
      "recap": "האינדקס האחרון הוא len(a) - 1.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [1, 2, 3]\nprint(a[3])</code></pre>",
      "explanationHtml": "ברשימה באורך 3 האינדקסים החוקיים הם 0, 1 ו-2. <code class=\"tok\" dir=\"ltr\">a[3]</code> מחוץ לטווח ולכן נזרקת <code class=\"tok\" dir=\"ltr\">IndexError</code>. פייתון לא מחזירה <code class=\"tok\" dir=\"ltr\">None</code> ולא את האיבר האחרון.",
      "recapHtml": "האינדקס האחרון הוא len(a) - 1."
     },
     {
      "id": "C01-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\na = [3, 1, 4]\na.append(1)\nx = a.pop()\na.insert(0, x + 5)\nprint(a)\n```",
      "options": [
       {
        "id": "a",
        "value": "`[3, 1, 4, 6]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[3, 1, 4, 6]</code>"
       },
       {
        "id": "b",
        "value": "`[6, 3, 1, 4]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[6, 3, 1, 4]</code>"
       },
       {
        "id": "c",
        "value": "`[6, 3, 1, 4, 1]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[6, 3, 1, 4, 1]</code>"
       },
       {
        "id": "d",
        "value": "`[3, 6, 1, 4]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[3, 6, 1, 4]</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`append(1)` מוסיפה 1 בסוף, ו-`pop()` מוציאה אותו שוב, כך ש-`x` הוא 1 והרשימה חוזרת ל-`[3, 1, 4]`. `insert(0, 6)` מכניסה 6 **בהתחלה**. מי שלא שם לב ש-`pop` מוציאה את האיבר מקבל רשימה עם חמישה איברים, ומי שמבלבל את `insert` עם `append` מקבל את 6 בסוף.",
      "recap": "pop מוציאה ומחזירה; insert(0, x) מכניסה בהתחלה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [3, 1, 4]\na.append(1)\nx = a.pop()\na.insert(0, x + 5)\nprint(a)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">append(1)</code> מוסיפה 1 בסוף, ו-<code class=\"tok\" dir=\"ltr\">pop()</code> מוציאה אותו שוב, כך ש-<code class=\"tok\" dir=\"ltr\">x</code> הוא 1 והרשימה חוזרת ל-<code class=\"tok\" dir=\"ltr\">[3, 1, 4]</code>. <code class=\"tok\" dir=\"ltr\">insert(0, 6)</code> מכניסה 6 <strong>בהתחלה</strong>. מי שלא שם לב ש-<code class=\"tok\" dir=\"ltr\">pop</code> מוציאה את האיבר מקבל רשימה עם חמישה איברים, ומי שמבלבל את <code class=\"tok\" dir=\"ltr\">insert</code> עם <code class=\"tok\" dir=\"ltr\">append</code> מקבל את 6 בסוף.",
      "recapHtml": "pop מוציאה ומחזירה; insert(0, x) מכניסה בהתחלה."
     },
     {
      "id": "C01-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\na = [1, 2]\na.append([3])\nb = [1, 2] + [3]\nprint(len(a), len(b), a[2])\n```",
      "options": [
       {
        "id": "a",
        "value": "`4 3 [3]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 3 [3]</code>"
       },
       {
        "id": "b",
        "value": "`2 3 [3]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2 3 [3]</code>"
       },
       {
        "id": "c",
        "value": "`3 3 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 3 3</code>"
       },
       {
        "id": "d",
        "value": "`3 3 [3]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 3 [3]</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`append([3])` מוסיפה איבר אחד, והאיבר הזה הוא הרשימה `[3]`. לכן `a` היא `[1, 2, [3]]`: באורך 3, ו-`a[2]` הוא `[3]` ולא המספר 3. השרשור `[1, 2] + [3]` נותן `[1, 2, 3]`, גם הוא באורך 3.",
      "recap": "append מוסיפה איבר אחד, גם אם הוא רשימה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [1, 2]\na.append([3])\nb = [1, 2] + [3]\nprint(len(a), len(b), a[2])</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">append([3])</code> מוסיפה איבר אחד, והאיבר הזה הוא הרשימה <code class=\"tok\" dir=\"ltr\">[3]</code>. לכן <code class=\"tok\" dir=\"ltr\">a</code> היא <code class=\"tok\" dir=\"ltr\">[1, 2, [3]]</code>: באורך 3, ו-<code class=\"tok\" dir=\"ltr\">a[2]</code> הוא <code class=\"tok\" dir=\"ltr\">[3]</code> ולא המספר 3. השרשור <code class=\"tok\" dir=\"ltr\">[1, 2] + [3]</code> נותן <code class=\"tok\" dir=\"ltr\">[1, 2, 3]</code>, גם הוא באורך 3.",
      "recapHtml": "append מוסיפה איבר אחד, גם אם הוא רשימה."
     },
     {
      "id": "C01-Q6",
      "question": "מה ידפיס הקוד הבא?\n```python\na = [10, 20, 30, 40, 50]\nb = a[-2:]\nb.append(60)\nprint(a[-1], b)\n```",
      "options": [
       {
        "id": "a",
        "value": "`50 [40, 50]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">50 [40, 50]</code>"
       },
       {
        "id": "b",
        "value": "`50 [40, 50, 60]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">50 [40, 50, 60]</code>"
       },
       {
        "id": "c",
        "value": "`60 [40, 50, 60]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">60 [40, 50, 60]</code>"
       },
       {
        "id": "d",
        "value": "`50 [50, 60]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">50 [50, 60]</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`a[-2:]` הם שני האיברים האחרונים, `[40, 50]`, ברשימה **חדשה**. ה-`append` משנה רק את `b`, ולכן `a[-1]` נשאר `50`. מי שחושב שחיתוך מחזיר את אותה רשימה מקבל `60`.",
      "recap": "חיתוך יוצר רשימה חדשה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [10, 20, 30, 40, 50]\nb = a[-2:]\nb.append(60)\nprint(a[-1], b)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">a[-2:]</code> הם שני האיברים האחרונים, <code class=\"tok\" dir=\"ltr\">[40, 50]</code>, ברשימה <strong>חדשה</strong>. ה-<code class=\"tok\" dir=\"ltr\">append</code> משנה רק את <code class=\"tok\" dir=\"ltr\">b</code>, ולכן <code class=\"tok\" dir=\"ltr\">a[-1]</code> נשאר <code class=\"tok\" dir=\"ltr\">50</code>. מי שחושב שחיתוך מחזיר את אותה רשימה מקבל <code class=\"tok\" dir=\"ltr\">60</code>.",
      "recapHtml": "חיתוך יוצר רשימה חדשה."
     }
    ]
   },
   {
    "id": "C02",
    "order": 2,
    "icon": "🔄",
    "title": "מעבר על רשימה ווקטורים",
    "goal": "אחרי השלב הזה אפשר לדעת מתי לולאה משנה רשימה ומתי לא, ולחשב מכפלה סקלרית וחיבור וקטורים.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>יש שתי דרכים לעבור על רשימה:</p>\n    <ul><li><code>for x in nums</code>: המשתנה <code>x</code> מקבל <b>עותק של הערך</b>. השמה ל-<code>x</code> לא משנה את הרשימה.</li>\n    <li><code>for i in range(len(nums))</code>: עוברים על האינדקסים, ו-<code>nums[i] = ...</code> <b>כן</b> משנה את הרשימה.</li></ul>\n    <pre><code>nums = [1, 2, 3]\nfor x in nums:\n    x = x * 2\nprint(nums)\nfor i in range(len(nums)):\n    nums[i] = nums[i] * 2\nprint(nums)</code></pre>\n    <p>הפלט:</p><pre><code>[1, 2, 3]\n[2, 4, 6]</code></pre>\n    <p><b>וקטור</b> באורך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> הוא רשימה של <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> מספרים. מכפלה סקלרית: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>u</mi><mo>⋅</mo><mi>v</mi><mo>=</mo><msub><mo>∑</mo><mi>i</mi></msub><msub><mi>u</mi><mi>i</mi></msub><msub><mi>v</mi><mi>i</mi></msub></mrow><annotation encoding=\"application/x-tex\">u\\cdot v=\\sum_i u_i v_i</annotation></semantics></math></span>. חיבור וקטורים: איבר איבר. שימו לב: <code>u + v</code> על רשימות הוא <b>שרשור</b>, לא חיבור וקטורים.</p>\n    <pre><code>u = [1, 2, 3]\nv = [4, 0, -1]\ns = 0\nw = []\nfor i in range(len(u)):\n    s += u[i] * v[i]\n    w.append(u[i] + v[i])\nprint(s, w, u + v)</code></pre>\n    <p>הפלט:</p><pre><code>1 [5, 2, 2] [1, 2, 3, 4, 0, -1]</code></pre>\n    <p>פונקציות מובנות: <code>sum(a)</code>, <code>max(a)</code>, <code>min(a)</code>, <code>a.index(x)</code> (האינדקס של המופע <b>הראשון</b> של <code>x</code>), ו-<code>x in a</code> (האם <code>x</code> ברשימה: <code>True</code> או <code>False</code>).</p>\n    <div class=\"lesson-rule\">🔑 מתכון: רוצים לשנות את הרשימה? עברו על <b>אינדקסים</b>. רק קוראים? מספיק <code>for x in a</code>.</div>\n    <div class=\"lesson-trap\">⚠️ אל תמחקו איברים מרשימה בזמן שעוברים עליה ב-<code>for x in a</code>: אחרי מחיקה האיברים זזים שמאלה, והלולאה <b>מדלגת</b> על האיבר שבא מיד אחרי המחוק.</div>"
    },
    "questions": [
     {
      "id": "C02-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\na = [2, 5, 8]\nfor x in a:\n    x += 1\nprint(a)\n```",
      "options": [
       {
        "id": "a",
        "value": "`9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">9</code>"
       },
       {
        "id": "b",
        "value": "`[2, 5, 8, 1]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[2, 5, 8, 1]</code>"
       },
       {
        "id": "c",
        "value": "`[2, 5, 8]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[2, 5, 8]</code>"
       },
       {
        "id": "d",
        "value": "`[3, 6, 9]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[3, 6, 9]</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`x` מקבל בכל סיבוב את הערך של האיבר, ו-`x += 1` משנה רק את המשתנה `x`. הרשימה לא משתנה. כדי לקבל `[3, 6, 9]` צריך לולאה על אינדקסים ו-`a[i] += 1`.",
      "recap": "השמה למשתנה הלולאה לא משנה את הרשימה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [2, 5, 8]\nfor x in a:\n    x += 1\nprint(a)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">x</code> מקבל בכל סיבוב את הערך של האיבר, ו-<code class=\"tok\" dir=\"ltr\">x += 1</code> משנה רק את המשתנה <code class=\"tok\" dir=\"ltr\">x</code>. הרשימה לא משתנה. כדי לקבל <code class=\"tok\" dir=\"ltr\">[3, 6, 9]</code> צריך לולאה על אינדקסים ו-<code class=\"tok\" dir=\"ltr\">a[i] += 1</code>.",
      "recapHtml": "השמה למשתנה הלולאה לא משנה את הרשימה."
     },
     {
      "id": "C02-Q2",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד (מכפלה סקלרית)?\n```python\nu = [2, 0, -1]\nv = [3, 5, 4]\ns = 0\nfor i in range(len(u)):\n    s += u[i] * v[i]\nprint(s)\n```",
       "answer": 2,
       "tol": 0,
       "explain": "$2\\cdot 3+0\\cdot 5+(-1)\\cdot 4=6+0-4=2$.",
       "promptHtml": "מה ידפיס הקוד (מכפלה סקלרית)?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>u = [2, 0, -1]\nv = [3, 5, 4]\ns = 0\nfor i in range(len(u)):\n    s += u[i] * v[i]\nprint(s)</code></pre>",
       "explainHtml": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>2</mn><mo>⋅</mo><mn>3</mn><mo>+</mo><mn>0</mn><mo>⋅</mo><mn>5</mn><mo>+</mo><mo stretchy=\"false\">(</mo><mo>−</mo><mn>1</mn><mo stretchy=\"false\">)</mo><mo>⋅</mo><mn>4</mn><mo>=</mo><mn>6</mn><mo>+</mo><mn>0</mn><mo>−</mo><mn>4</mn><mo>=</mo><mn>2</mn></mrow><annotation encoding=\"application/x-tex\">2\\cdot 3+0\\cdot 5+(-1)\\cdot 4=6+0-4=2</annotation></semantics></math></span>."
      },
      "recap": "מכפלה סקלרית: כופלים איבר איבר וסוכמים.",
      "recapHtml": "מכפלה סקלרית: כופלים איבר איבר וסוכמים."
     },
     {
      "id": "C02-Q3",
      "step": {
       "type": "fillblank",
       "prompt": "השלימו את השורה החסרה כך ש-`vec_add` תחזיר את הסכום של שני וקטורים באורך שווה (למשל `vec_add([1, 2], [3, 4])` מחזירה `[4, 6]`).",
       "lines": [
        "def vec_add(u, v):",
        "    w = []",
        "    for i in range(len(u)):",
        "        ___",
        "    return w"
       ],
       "blankIndex": 3,
       "options": [
        {
         "id": "a",
         "value": "        w[i] = u[i] + v[i]",
         "type": "text",
         "html": "        w[i] = u[i] + v[i]"
        },
        {
         "id": "b",
         "value": "        w.append(u[i] + v[i])",
         "type": "text",
         "html": "        w.append(u[i] + v[i])"
        },
        {
         "id": "c",
         "value": "        w.append(u + v)",
         "type": "text",
         "html": "        w.append(u + v)"
        },
        {
         "id": "d",
         "value": "        w = u + v",
         "type": "text",
         "html": "        w = u + v"
        }
       ],
       "correctId": "b",
       "code": true,
       "explain": "בכל סיבוב מוסיפים ל-`w` את סכום האיברים במקום `i`. `u + v` הוא שרשור (רשימה באורך כפול), ו-`w[i] = ...` נכשלת ב-`IndexError` כי `w` ריקה.",
       "promptHtml": "השלימו את השורה החסרה כך ש-<code class=\"tok\" dir=\"ltr\">vec_add</code> תחזיר את הסכום של שני וקטורים באורך שווה (למשל <code class=\"tok\" dir=\"ltr\">vec_add([1, 2], [3, 4])</code> מחזירה <code class=\"tok\" dir=\"ltr\">[4, 6]</code>).",
       "explainHtml": "בכל סיבוב מוסיפים ל-<code class=\"tok\" dir=\"ltr\">w</code> את סכום האיברים במקום <code class=\"tok\" dir=\"ltr\">i</code>. <code class=\"tok\" dir=\"ltr\">u + v</code> הוא שרשור (רשימה באורך כפול), ו-<code class=\"tok\" dir=\"ltr\">w[i] = ...</code> נכשלת ב-<code class=\"tok\" dir=\"ltr\">IndexError</code> כי <code class=\"tok\" dir=\"ltr\">w</code> ריקה.",
       "linesHtml": [
        "def vec_add(u, v):",
        "    w = []",
        "    for i in range(len(u)):",
        "        ___",
        "    return w"
       ]
      },
      "recap": "חיבור וקטורים: append של u[i] + v[i].",
      "recapHtml": "חיבור וקטורים: append של u[i] + v[i]."
     },
     {
      "id": "C02-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\nnums = [1, 3, 3, 5]\nfor x in nums:\n    if x == 3:\n        nums.remove(x)\nprint(nums)\n```",
      "options": [
       {
        "id": "a",
        "value": "שגיאה: `IndexError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">IndexError</code>"
       },
       {
        "id": "b",
        "value": "`[1, 3, 3, 5]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 3, 3, 5]</code>"
       },
       {
        "id": "c",
        "value": "`[1, 5]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 5]</code>"
       },
       {
        "id": "d",
        "value": "`[1, 3, 5]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 3, 5]</code>"
       }
      ],
      "correctId": "d",
      "explanation": "בסיבוב השני `x` הוא ה-3 הראשון, והוא נמחק. הרשימה הופכת ל-`[1, 3, 5]`, והלולאה ממשיכה לאינדקס 2, שבו עכשיו נמצא 5. ה-3 השני דולג ונשאר. מי שעונה `[1, 5]` מניח שהלולאה רואה כל איבר; אין שגיאה, כי הלולאה פשוט נעצרת כשהרשימה נגמרת.",
      "recap": "מחיקה בזמן מעבר מדלגת על האיבר הבא.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>nums = [1, 3, 3, 5]\nfor x in nums:\n    if x == 3:\n        nums.remove(x)\nprint(nums)</code></pre>",
      "explanationHtml": "בסיבוב השני <code class=\"tok\" dir=\"ltr\">x</code> הוא ה-3 הראשון, והוא נמחק. הרשימה הופכת ל-<code class=\"tok\" dir=\"ltr\">[1, 3, 5]</code>, והלולאה ממשיכה לאינדקס 2, שבו עכשיו נמצא 5. ה-3 השני דולג ונשאר. מי שעונה <code class=\"tok\" dir=\"ltr\">[1, 5]</code> מניח שהלולאה רואה כל איבר; אין שגיאה, כי הלולאה פשוט נעצרת כשהרשימה נגמרת.",
      "recapHtml": "מחיקה בזמן מעבר מדלגת על האיבר הבא."
     },
     {
      "id": "C02-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\na = [4, 9, 2, 9]\nprint(sum(a), max(a), a.index(9), 7 in a)\n```",
      "options": [
       {
        "id": "a",
        "value": "`24 9 1 False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">24 9 1 False</code>"
       },
       {
        "id": "b",
        "value": "`24 9 3 False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">24 9 3 False</code>"
       },
       {
        "id": "c",
        "value": "`23 9 1 False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">23 9 1 False</code>"
       },
       {
        "id": "d",
        "value": "`24 9 1 True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">24 9 1 True</code>"
       }
      ],
      "correctId": "a",
      "explanation": "הסכום הוא $4+9+2+9=24$ והמקסימום 9. `a.index(9)` מחזירה את המופע **הראשון**, באינדקס 1 (לא 3). 7 לא ברשימה, ולכן `7 in a` הוא `False`.",
      "recap": "index מחזירה את המופע הראשון.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [4, 9, 2, 9]\nprint(sum(a), max(a), a.index(9), 7 in a)</code></pre>",
      "explanationHtml": "הסכום הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>4</mn><mo>+</mo><mn>9</mn><mo>+</mo><mn>2</mn><mo>+</mo><mn>9</mn><mo>=</mo><mn>24</mn></mrow><annotation encoding=\"application/x-tex\">4+9+2+9=24</annotation></semantics></math></span> והמקסימום 9. <code class=\"tok\" dir=\"ltr\">a.index(9)</code> מחזירה את המופע <strong>הראשון</strong>, באינדקס 1 (לא 3). 7 לא ברשימה, ולכן <code class=\"tok\" dir=\"ltr\">7 in a</code> הוא <code class=\"tok\" dir=\"ltr\">False</code>.",
      "recapHtml": "index מחזירה את המופע הראשון."
     }
    ]
   },
   {
    "id": "C03",
    "order": 3,
    "icon": "🔗",
    "title": "שוויון, זהות, כינוי והעתקות",
    "goal": "אחרי השלב הזה אפשר להבחין בין == ל-is, לזהות כינוי, להעתיק רשימה נכון ולחזות מה פונקציה עושה לרשימה שקיבלה.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p><code>a == b</code> בודק אם התוכן שווה. <code>a is b</code> בודק אם זה <b>אותו אובייקט</b> בזיכרון. ההשמה <code>b = a</code> לא מעתיקה: היא נותנת לאותה רשימה <b>שם נוסף</b> (כינוי). שינוי דרך שם אחד נראה דרך השני.</p>\n    <pre><code>a = [1, 2]\nb = a\nc = [1, 2]\nb.append(3)\nprint(a, a == c, a is b)</code></pre>\n    <p>הפלט:</p><pre><code>[1, 2, 3] False True</code></pre>\n    <p>שני סוגי שורות: <b>שינוי</b> אובייקט קיים (<code>append</code>, <code>x[i] = ...</code>) מול <b>הפניית שם</b> לאובייקט אחר (<code>x = ...</code>, למשל <code>b = b + [3]</code> שיוצר רשימה חדשה). רק שינוי נראה דרך כל הכינויים.</p>\n    <p><b>העתקה:</b> <code>a[:]</code>, <code>list(a)</code> ו-<code>a.copy()</code> יוצרים רשימה חדשה. אבל ברשימת רשימות (<code>m[i][j]</code> היא שורה <code>i</code>, עמודה <code>j</code>) זה <b>עותק רדוד</b>: הרשימה החיצונית חדשה, והרשימות הפנימיות משותפות.</p>\n    <pre><code>m = [[1, 2], [3, 4]]\nc = list(m)\nc[1][1] = 0\nc[0] = [5]\nprint(m, c)</code></pre>\n    <p>הפלט:</p><pre><code>[[1, 2], [3, 0]] [[5], [3, 0]]</code></pre>\n    <p><b>רשימה כפרמטר:</b> הפונקציה מקבלת את <b>אותה</b> רשימה. שינוי בתוכה נראה אצל הקורא; השמה חדשה לשם הפרמטר מנתקת אותו, ומשם הוא לא משפיע.</p>\n    <pre><code>def add_zero(lst):\n    lst.append(0)\n    lst = []\n\nx = [7]\nadd_zero(x)\nprint(x)</code></pre>\n    <p>הפלט:</p><pre><code>[7, 0]</code></pre>\n    <div class=\"lesson-rule\">🔑 מתכון: בכל שורה שאלו \"האם היא משנה אובייקט קיים, או מפנה שם לאובייקט אחר?\", וציירו חץ מכל שם לרשימה שלו.</div>\n    <div class=\"lesson-trap\">⚠️ <code>c[1][1] = 0</code> בעותק רדוד משנה גם את המקור, כי השורה הפנימית משותפת. <code>c[0] = [5]</code> מחליף רק תא בעותק.</div>"
    },
    "questions": [
     {
      "id": "C03-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\na = [1, 2]\nb = [1, 2]\nc = b\nprint(a == b, a is b, c is b)\n```",
      "options": [
       {
        "id": "a",
        "value": "`False False True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False False True</code>"
       },
       {
        "id": "b",
        "value": "`True False False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True False False</code>"
       },
       {
        "id": "c",
        "value": "`True False True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True False True</code>"
       },
       {
        "id": "d",
        "value": "`True True True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True True True</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`a` ו-`b` נוצרו בנפרד: התוכן שווה (`==` הוא `True`) אבל אלה שני אובייקטים (`is` הוא `False`). `c = b` לא מעתיקה, ולכן `c is b` הוא `True`.",
      "recap": "== משווה תוכן, is משווה זהות.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [1, 2]\nb = [1, 2]\nc = b\nprint(a == b, a is b, c is b)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">a</code> ו-<code class=\"tok\" dir=\"ltr\">b</code> נוצרו בנפרד: התוכן שווה (<code class=\"tok\" dir=\"ltr\">==</code> הוא <code class=\"tok\" dir=\"ltr\">True</code>) אבל אלה שני אובייקטים (<code class=\"tok\" dir=\"ltr\">is</code> הוא <code class=\"tok\" dir=\"ltr\">False</code>). <code class=\"tok\" dir=\"ltr\">c = b</code> לא מעתיקה, ולכן <code class=\"tok\" dir=\"ltr\">c is b</code> הוא <code class=\"tok\" dir=\"ltr\">True</code>.",
      "recapHtml": "== משווה תוכן, is משווה זהות."
     },
     {
      "id": "C03-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\na = [5, 6]\nb = a\nb[0] = 50\na.append(7)\nprint(b)\n```",
      "options": [
       {
        "id": "a",
        "value": "`[5, 6, 7]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[5, 6, 7]</code>"
       },
       {
        "id": "b",
        "value": "`[50, 6, 7]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[50, 6, 7]</code>"
       },
       {
        "id": "c",
        "value": "`[5, 6]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[5, 6]</code>"
       },
       {
        "id": "d",
        "value": "`[50, 6]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[50, 6]</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`a` ו-`b` הם שני שמות לאותה רשימה. השינוי דרך `b` והשינוי דרך `a` פועלים על אותו אובייקט, ולכן `b` היא `[50, 6, 7]`. התשובות האחרות מניחות ש-`b = a` יצרה עותק.",
      "recap": "b = a יוצרת כינוי, לא עותק.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [5, 6]\nb = a\nb[0] = 50\na.append(7)\nprint(b)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">a</code> ו-<code class=\"tok\" dir=\"ltr\">b</code> הם שני שמות לאותה רשימה. השינוי דרך <code class=\"tok\" dir=\"ltr\">b</code> והשינוי דרך <code class=\"tok\" dir=\"ltr\">a</code> פועלים על אותו אובייקט, ולכן <code class=\"tok\" dir=\"ltr\">b</code> היא <code class=\"tok\" dir=\"ltr\">[50, 6, 7]</code>. התשובות האחרות מניחות ש-<code class=\"tok\" dir=\"ltr\">b = a</code> יצרה עותק.",
      "recapHtml": "b = a יוצרת כינוי, לא עותק."
     },
     {
      "id": "C03-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\na = [1, 2]\nb = a\nb = b + [3]\nprint(a, b)\n```",
      "options": [
       {
        "id": "a",
        "value": "`[1, 2, 3] [1, 2]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 2, 3] [1, 2]</code>"
       },
       {
        "id": "b",
        "value": "`[1, 2, 3] [1, 2, 3]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 2, 3] [1, 2, 3]</code>"
       },
       {
        "id": "c",
        "value": "`[1, 2] [1, 2, 3]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 2] [1, 2, 3]</code>"
       },
       {
        "id": "d",
        "value": "`[1, 2] [1, 2]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 2] [1, 2]</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`b + [3]` יוצר רשימה **חדשה**, וההשמה מפנה את `b` אליה. `a` עדיין מצביע על הרשימה המקורית, שלא השתנתה. אילו היה כתוב `b.append(3)` גם `a` הייתה משתנה.",
      "recap": "x = ... מפנה שם; append משנה אובייקט.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [1, 2]\nb = a\nb = b + [3]\nprint(a, b)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">b + [3]</code> יוצר רשימה <strong>חדשה</strong>, וההשמה מפנה את <code class=\"tok\" dir=\"ltr\">b</code> אליה. <code class=\"tok\" dir=\"ltr\">a</code> עדיין מצביע על הרשימה המקורית, שלא השתנתה. אילו היה כתוב <code class=\"tok\" dir=\"ltr\">b.append(3)</code> גם <code class=\"tok\" dir=\"ltr\">a</code> הייתה משתנה.",
      "recapHtml": "x = ... מפנה שם; append משנה אובייקט."
     },
     {
      "id": "C03-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef f(lst):\n    lst[0] = 100\n    lst = [1, 2, 3]\n    lst.append(4)\n\na = [9, 9]\nf(a)\nprint(a)\n```",
      "options": [
       {
        "id": "a",
        "value": "`[1, 2, 3, 4]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 2, 3, 4]</code>"
       },
       {
        "id": "b",
        "value": "`[9, 9]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[9, 9]</code>"
       },
       {
        "id": "c",
        "value": "`[100, 9, 4]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[100, 9, 4]</code>"
       },
       {
        "id": "d",
        "value": "`[100, 9]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[100, 9]</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`lst[0] = 100` משנה את הרשימה של הקורא. אחרי `lst = [1, 2, 3]` השם `lst` מצביע על רשימה אחרת, וה-`append` פועל עליה בלבד. לכן `a` היא `[100, 9]`.",
      "recap": "שינוי פרמטר נראה בחוץ; השמה לפרמטר לא.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def f(lst):\n    lst[0] = 100\n    lst = [1, 2, 3]\n    lst.append(4)\n\na = [9, 9]\nf(a)\nprint(a)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">lst[0] = 100</code> משנה את הרשימה של הקורא. אחרי <code class=\"tok\" dir=\"ltr\">lst = [1, 2, 3]</code> השם <code class=\"tok\" dir=\"ltr\">lst</code> מצביע על רשימה אחרת, וה-<code class=\"tok\" dir=\"ltr\">append</code> פועל עליה בלבד. לכן <code class=\"tok\" dir=\"ltr\">a</code> היא <code class=\"tok\" dir=\"ltr\">[100, 9]</code>.",
      "recapHtml": "שינוי פרמטר נראה בחוץ; השמה לפרמטר לא."
     },
     {
      "id": "C03-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\nrows = [[0, 0], [1, 1]]\ncp = rows.copy()\ncp[1][0] = 5\ncp[0] = [9, 9]\nprint(rows)\n```",
      "options": [
       {
        "id": "a",
        "value": "`[[0, 0], [1, 1]]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[[0, 0], [1, 1]]</code>"
       },
       {
        "id": "b",
        "value": "`[[9, 9], [1, 1]]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[[9, 9], [1, 1]]</code>"
       },
       {
        "id": "c",
        "value": "`[[9, 9], [5, 1]]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[[9, 9], [5, 1]]</code>"
       },
       {
        "id": "d",
        "value": "`[[0, 0], [5, 1]]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[[0, 0], [5, 1]]</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`copy()` יוצרת רשימה חיצונית חדשה, אבל השורות הפנימיות משותפות. `cp[1][0] = 5` משנה את השורה המשותפת, ולכן גם את `rows`. `cp[0] = [9, 9]` מחליף תא רק ב-`cp`. התשובה `[[0, 0], [1, 1]]` מניחה עותק עמוק.",
      "recap": "עותק רדוד: השורות הפנימיות משותפות.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>rows = [[0, 0], [1, 1]]\ncp = rows.copy()\ncp[1][0] = 5\ncp[0] = [9, 9]\nprint(rows)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">copy()</code> יוצרת רשימה חיצונית חדשה, אבל השורות הפנימיות משותפות. <code class=\"tok\" dir=\"ltr\">cp[1][0] = 5</code> משנה את השורה המשותפת, ולכן גם את <code class=\"tok\" dir=\"ltr\">rows</code>. <code class=\"tok\" dir=\"ltr\">cp[0] = [9, 9]</code> מחליף תא רק ב-<code class=\"tok\" dir=\"ltr\">cp</code>. התשובה <code class=\"tok\" dir=\"ltr\">[[0, 0], [1, 1]]</code> מניחה עותק עמוק.",
      "recapHtml": "עותק רדוד: השורות הפנימיות משותפות."
     },
     {
      "id": "C03-Q6",
      "step": {
       "type": "fillblank",
       "prompt": "השלימו את השורה החסרה כך ש-`doubled` תחזיר רשימה חדשה עם כל איבר כפול 2, **בלי לשנות** את הרשימה שקיבלה.",
       "lines": [
        "def doubled(lst):",
        "    ___",
        "    for i in range(len(new)):",
        "        new[i] = new[i] * 2",
        "    return new"
       ],
       "blankIndex": 1,
       "options": [
        {
         "id": "a",
         "value": "    new = lst[0]",
         "type": "text",
         "html": "    new = lst[0]"
        },
        {
         "id": "b",
         "value": "    new = lst[:]",
         "type": "text",
         "html": "    new = lst[:]"
        },
        {
         "id": "c",
         "value": "    new = []",
         "type": "text",
         "html": "    new = []"
        },
        {
         "id": "d",
         "value": "    new = lst",
         "type": "text",
         "html": "    new = lst"
        }
       ],
       "correctId": "b",
       "code": true,
       "explain": "`lst[:]` יוצר עותק, ולכן הלולאה משנה רק אותו. עם `new = lst` הלולאה משנה את הרשימה של הקורא. עם `new = []` הלולאה לא רצה ומוחזרת רשימה ריקה, ו-`lst[0]` הוא מספר ולא רשימה.",
       "promptHtml": "השלימו את השורה החסרה כך ש-<code class=\"tok\" dir=\"ltr\">doubled</code> תחזיר רשימה חדשה עם כל איבר כפול 2, <strong>בלי לשנות</strong> את הרשימה שקיבלה.",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">lst[:]</code> יוצר עותק, ולכן הלולאה משנה רק אותו. עם <code class=\"tok\" dir=\"ltr\">new = lst</code> הלולאה משנה את הרשימה של הקורא. עם <code class=\"tok\" dir=\"ltr\">new = []</code> הלולאה לא רצה ומוחזרת רשימה ריקה, ו-<code class=\"tok\" dir=\"ltr\">lst[0]</code> הוא מספר ולא רשימה.",
       "linesHtml": [
        "def doubled(lst):",
        "    ___",
        "    for i in range(len(new)):",
        "        new[i] = new[i] * 2",
        "    return new"
       ]
      },
      "recap": "רשימה חדשה: lst[:], list(lst) או lst.copy().",
      "recapHtml": "רשימה חדשה: lst[:], list(lst) או lst.copy()."
     }
    ]
   },
   {
    "id": "C04",
    "order": 4,
    "icon": "⏱️",
    "title": "ספירת צעדים ו-O גדול",
    "goal": "אחרי השלב הזה אפשר לספור צעדים של לולאות ולזהות את סיבוכיות הזמן שלהן.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>סיבוכיות זמן מתארת <b>איך מספר הצעדים גדל</b> כשגודל הקלט <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> גדל. שומרים רק את האיבר הדומיננטי ומוותרים על קבועים: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>3</mn><mi>n</mi><mo>+</mo><mn>7</mn></mrow><annotation encoding=\"application/x-tex\">3n+7</annotation></semantics></math></span> הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>, ו-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mfrac><mrow><mi>n</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo>−</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><mn>2</mn></mfrac></mrow><annotation encoding=\"application/x-tex\">\\frac{n(n-1)}{2}</annotation></semantics></math></span> הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>. מהמהיר לאיטי: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(\\log n)</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n\\log n)</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mn>2</mn><mi>n</mi></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(2^n)</annotation></semantics></math></span>.</p>\n    <ul><li>לולאה אחת על <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> עם עבודה קבועה: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>.</li>\n    <li>לולאה בתוך לולאה, שתיהן עד <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>: <b>כופלים</b>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>. גם לולאה פנימית עד <code>i</code> נותנת <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn><mo>+</mo><mn>1</mn><mo>+</mo><mo>⋯</mo><mo>+</mo><mo stretchy=\"false\">(</mo><mi>n</mi><mo>−</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">0+1+\\dots+(n-1)</annotation></semantics></math></span>, כלומר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>.</li>\n    <li>שתי לולאות <b>בזו אחר זו</b>: מחברים, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>+</mo><mi>n</mi><mo>=</mo><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">n+n=O(n)</annotation></semantics></math></span>.</li>\n    <li>לולאה שחוצה (<code>n = n // 2</code>) או מכפילה (<code>i = i * 2</code>): בערך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msub><mrow><mi>log</mi><mo>⁡</mo></mrow><mn>2</mn></msub><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">\\log_2 n</annotation></semantics></math></span> סיבובים.</li>\n    <li>לולאה פנימית שרצה מספר <b>קבוע</b> של פעמים (למשל <code>range(10)</code>) מוסיפה רק קבוע: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>10</mn><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">10n</annotation></semantics></math></span> הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>.</li></ul>\n    <pre><code>def count_steps(n):\n    c = 0\n    for i in range(n):\n        for j in range(i):\n            c += 1\n    return c\n\nprint(count_steps(10), count_steps(20))</code></pre>\n    <p>הפלט:</p><pre><code>45 190</code></pre>\n    <div class=\"lesson-ex\">כש-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> גדל פי 2 מספר הצעדים גדל בערך פי 4 (45 ל-190): זה הסימן של <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>.</div>\n    <div class=\"lesson-rule\">🔑 מתכון: לכל לולאה כתבו כמה פעמים היא רצה; לולאות מקוננות כופלים, לולאות רצופות מחברים, ובסוף משאירים את האיבר הגדול.</div>\n    <div class=\"lesson-trap\">⚠️ <code>x in lst</code>, <code>sum(lst)</code>, <code>max(lst)</code> וחיתוך הם <b>לולאות סמויות</b> של <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>. לולאה שבתוכה <code>in</code> על רשימה באורך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> היא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>, אף שרואים רק <code>for</code> אחד.</div>"
    },
    "questions": [
     {
      "id": "C04-Q1",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\nc = 0\nfor i in range(4):\n    for j in range(3):\n        c += 1\nprint(c)\n```",
       "answer": 12,
       "tol": 0,
       "explain": "הלולאה הפנימית רצה 3 פעמים בכל אחד מ-4 הסיבובים של החיצונית: $4\\cdot 3=12$.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>c = 0\nfor i in range(4):\n    for j in range(3):\n        c += 1\nprint(c)</code></pre>",
       "explainHtml": "הלולאה הפנימית רצה 3 פעמים בכל אחד מ-4 הסיבובים של החיצונית: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>4</mn><mo>⋅</mo><mn>3</mn><mo>=</mo><mn>12</mn></mrow><annotation encoding=\"application/x-tex\">4\\cdot 3=12</annotation></semantics></math></span>."
      },
      "recap": "לולאות מקוננות: כופלים.",
      "recapHtml": "לולאות מקוננות: כופלים."
     },
     {
      "id": "C04-Q2",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\nc = 0\nfor i in range(6):\n    for j in range(i):\n        c += 1\nprint(c)\n```",
       "answer": 15,
       "tol": 0,
       "explain": "הלולאה הפנימית רצה `i` פעמים: $0+1+2+3+4+5=15$.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>c = 0\nfor i in range(6):\n    for j in range(i):\n        c += 1\nprint(c)</code></pre>",
       "explainHtml": "הלולאה הפנימית רצה <code class=\"tok\" dir=\"ltr\">i</code> פעמים: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn><mo>+</mo><mn>1</mn><mo>+</mo><mn>2</mn><mo>+</mo><mn>3</mn><mo>+</mo><mn>4</mn><mo>+</mo><mn>5</mn><mo>=</mo><mn>15</mn></mrow><annotation encoding=\"application/x-tex\">0+1+2+3+4+5=15</annotation></semantics></math></span>."
      },
      "recap": "פנימית עד i: סוכמים 0+1+...+(n-1).",
      "recapHtml": "פנימית עד i: סוכמים 0+1+...+(n-1)."
     },
     {
      "id": "C04-Q3",
      "question": "מהי סיבוכיות זמן הריצה של הפונקציה, כאשר $n$ הוא אורך `nums`?\n```python\ndef f(nums):\n    n = len(nums)\n    total = 0\n    for x in nums:\n        total += x\n    for i in range(n):\n        for j in range(10):\n            total += i * j\n    return total\n```",
      "options": [
       {
        "id": "a",
        "value": "$O(n^2)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>"
       },
       {
        "id": "b",
        "value": "$O(n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>"
       },
       {
        "id": "c",
        "value": "$O(n\\log n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n\\log n)</annotation></semantics></math></span>"
       },
       {
        "id": "d",
        "value": "$O(1)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span>"
       }
      ],
      "correctId": "b",
      "explanation": "הלולאה הראשונה רצה $n$ פעמים. בלולאה הכפולה הפנימית רצה 10 פעמים בלבד, ולכן היא $10n$. יחד $11n$, כלומר $O(n)$. התשובה $O(n^2)$ נכונה רק כשהלולאה הפנימית תלויה ב-$n$.",
      "recap": "לולאה פנימית קבועה לא מוסיפה חזקה.",
      "questionHtml": "מהי סיבוכיות זמן הריצה של הפונקציה, כאשר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> הוא אורך <code class=\"tok\" dir=\"ltr\">nums</code>?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def f(nums):\n    n = len(nums)\n    total = 0\n    for x in nums:\n        total += x\n    for i in range(n):\n        for j in range(10):\n            total += i * j\n    return total</code></pre>",
      "explanationHtml": "הלולאה הראשונה רצה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> פעמים. בלולאה הכפולה הפנימית רצה 10 פעמים בלבד, ולכן היא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>10</mn><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">10n</annotation></semantics></math></span>. יחד <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>11</mn><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">11n</annotation></semantics></math></span>, כלומר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>. התשובה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span> נכונה רק כשהלולאה הפנימית תלויה ב-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>.",
      "recapHtml": "לולאה פנימית קבועה לא מוסיפה חזקה."
     },
     {
      "id": "C04-Q4",
      "question": "מהי סיבוכיות זמן הריצה של הקוד הבא, כפונקציה של $n$?\n```python\ndef g(n):\n    c = 0\n    i = 1\n    while i < n:\n        i = i * 2\n        c += 1\n    return c\n```",
      "options": [
       {
        "id": "a",
        "value": "$O(n^2)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>"
       },
       {
        "id": "b",
        "value": "$O(n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>"
       },
       {
        "id": "c",
        "value": "$O(1)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span>"
       },
       {
        "id": "d",
        "value": "$O(\\log n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(\\log n)</annotation></semantics></math></span>"
       }
      ],
      "correctId": "d",
      "explanation": "`i` מוכפל בכל סיבוב: 1, 2, 4, 8, ... עד שהוא מגיע ל-$n$. זה קורה אחרי בערך $\\log_2 n$ סיבובים. הלולאה לא עוברת על כל המספרים עד $n$, ולכן היא לא $O(n)$.",
      "recap": "הכפלה או חציה בכל סיבוב: log n.",
      "questionHtml": "מהי סיבוכיות זמן הריצה של הקוד הבא, כפונקציה של <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def g(n):\n    c = 0\n    i = 1\n    while i &lt; n:\n        i = i * 2\n        c += 1\n    return c</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">i</code> מוכפל בכל סיבוב: 1, 2, 4, 8, ... עד שהוא מגיע ל-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>. זה קורה אחרי בערך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msub><mrow><mi>log</mi><mo>⁡</mo></mrow><mn>2</mn></msub><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">\\log_2 n</annotation></semantics></math></span> סיבובים. הלולאה לא עוברת על כל המספרים עד <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>, ולכן היא לא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>.",
      "recapHtml": "הכפלה או חציה בכל סיבוב: log n."
     },
     {
      "id": "C04-Q5",
      "question": "מהי סיבוכיות זמן הריצה של הפונקציה במקרה הגרוע, כאשר `a` ו-`b` הן רשימות באורך $n$?\n```python\ndef count_common(a, b):\n    c = 0\n    for x in a:\n        if x in b:\n            c += 1\n    return c\n```",
      "options": [
       {
        "id": "a",
        "value": "$O(n\\log n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n\\log n)</annotation></semantics></math></span>"
       },
       {
        "id": "b",
        "value": "$O(n^2)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>"
       },
       {
        "id": "c",
        "value": "$O(1)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span>"
       },
       {
        "id": "d",
        "value": "$O(n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>"
       }
      ],
      "correctId": "b",
      "explanation": "`x in b` עוברת על `b` איבר איבר, ובמקרה הגרוע (הערך לא נמצא) בודקת את כל $n$ האיברים. היא רצה בתוך לולאה של $n$ סיבובים, ולכן $n\\cdot n=O(n^2)$. התשובה $O(n)$ מתעלמת מהלולאה הסמויה.",
      "recap": "x in list היא לולאה סמויה.",
      "questionHtml": "מהי סיבוכיות זמן הריצה של הפונקציה במקרה הגרוע, כאשר <code class=\"tok\" dir=\"ltr\">a</code> ו-<code class=\"tok\" dir=\"ltr\">b</code> הן רשימות באורך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def count_common(a, b):\n    c = 0\n    for x in a:\n        if x in b:\n            c += 1\n    return c</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">x in b</code> עוברת על <code class=\"tok\" dir=\"ltr\">b</code> איבר איבר, ובמקרה הגרוע (הערך לא נמצא) בודקת את כל <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> האיברים. היא רצה בתוך לולאה של <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> סיבובים, ולכן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>⋅</mo><mi>n</mi><mo>=</mo><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">n\\cdot n=O(n^2)</annotation></semantics></math></span>. התשובה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span> מתעלמת מהלולאה הסמויה.",
      "recapHtml": "x in list היא לולאה סמויה."
     }
    ]
   },
   {
    "id": "C05",
    "order": 5,
    "icon": "🔍",
    "title": "חיפוש לינארי ובינארי",
    "goal": "אחרי השלב הזה אפשר לספור השוואות בחיפוש לינארי ולעקוב אחרי lo, hi ו-mid בחיפוש בינארי.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p><b>חיפוש לינארי</b> בודק איבר אחרי איבר: במקרה הגרוע <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> השוואות, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>. הוא עובד גם על רשימה לא ממוינת.</p>\n    <p><b>חיפוש בינארי</b> עובד רק על רשימה <b>ממוינת</b>. מחזיקים טווח <code>lo</code> עד <code>hi</code>, בודקים את האמצע <code>mid = (lo + hi) // 2</code>, וזורקים חצי בכל סיבוב. מספר הסיבובים במקרה הגרוע הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">⌊</mo><msub><mrow><mi>log</mi><mo>⁡</mo></mrow><mn>2</mn></msub><mi>n</mi><mo stretchy=\"false\">⌋</mo><mo>+</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">\\lfloor\\log_2 n\\rfloor+1</annotation></semantics></math></span>, כלומר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(\\log n)</annotation></semantics></math></span>.</p>\n    <pre><code>def bsearch(lst, target):\n    lo, hi = 0, len(lst) - 1\n    while lo &lt;= hi:\n        mid = (lo + hi) // 2\n        print(mid)\n        if lst[mid] == target:\n            return mid\n        if lst[mid] &lt; target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\n\nprint(bsearch([2, 5, 8, 12, 16, 23, 38], 23))</code></pre>\n    <p>הפלט:</p><pre><code>3\n5\n5</code></pre>\n    <div class=\"lesson-ex\">מעקב: <code>lo=0, hi=6</code>, <code>mid=3</code>, הערך 12 קטן מ-23 ולכן <code>lo=4</code>. אחר כך <code>mid=5</code>, הערך 23 נמצא. הודפסו 3 ו-5, ואז התוצאה 5.</div>\n    <div class=\"lesson-rule\">🔑 מתכון: כתבו טבלה עם העמודות lo, hi, mid ו-lst[mid], שורה לכל סיבוב. הלולאה נגמרת כש-<code>lo &gt; hi</code>.</div>\n    <div class=\"lesson-trap\">⚠️ על רשימה לא ממוינת חיפוש בינארי יכול \"לא למצוא\" ערך שנמצא בה: הוא זורק את החצי הלא נכון.</div>"
    },
    "questions": [
     {
      "id": "C05-Q1",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ndef comparisons(lst, target):\n    count = 0\n    for x in lst:\n        count += 1\n        if x == target:\n            break\n    return count\n\nprint(comparisons([7, 3, 9, 4, 1], 4) + comparisons([7, 3, 9], 5))\n```",
       "answer": 7,
       "tol": 0,
       "explain": "4 נמצא במקום הרביעי: 4 השוואות. 5 לא נמצא, ולכן בודקים את כל 3 האיברים: 3 השוואות. יחד 7.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def comparisons(lst, target):\n    count = 0\n    for x in lst:\n        count += 1\n        if x == target:\n            break\n    return count\n\nprint(comparisons([7, 3, 9, 4, 1], 4) + comparisons([7, 3, 9], 5))</code></pre>",
       "explainHtml": "4 נמצא במקום הרביעי: 4 השוואות. 5 לא נמצא, ולכן בודקים את כל 3 האיברים: 3 השוואות. יחד 7."
      },
      "recap": "חיפוש לינארי: ערך שלא נמצא עולה n השוואות.",
      "recapHtml": "חיפוש לינארי: ערך שלא נמצא עולה n השוואות."
     },
     {
      "id": "C05-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef bsearch(lst, target):\n    lo, hi = 0, len(lst) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        print(mid)\n        if lst[mid] == target:\n            return mid\n        if lst[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\n\nprint(bsearch([1, 3, 5, 7, 9, 11, 13, 15, 17], 4))\n```",
      "options": [
       {
        "id": "a",
        "value": "`4`\n`2`\n`1`\n`-1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4</code><br><code class=\"tok\" dir=\"ltr\">2</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">-1</code>"
       },
       {
        "id": "b",
        "value": "`4`\n`1`\n`-1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">-1</code>"
       },
       {
        "id": "c",
        "value": "`4`\n`1`\n`2`\n`3`\n`-1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">2</code><br><code class=\"tok\" dir=\"ltr\">3</code><br><code class=\"tok\" dir=\"ltr\">-1</code>"
       },
       {
        "id": "d",
        "value": "`4`\n`1`\n`2`\n`-1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">2</code><br><code class=\"tok\" dir=\"ltr\">-1</code>"
       }
      ],
      "correctId": "d",
      "explanation": "סיבוב 1: `lo=0, hi=8`, `mid=4`, הערך 9 גדול מ-4, ולכן `hi=3`. סיבוב 2: `mid=1`, הערך 3 קטן מ-4, ולכן `lo=2`. סיבוב 3: `mid=2`, הערך 5 גדול מ-4, ולכן `hi=1`. עכשיו `lo > hi`, הלולאה נגמרת ומוחזר `-1`.",
      "recap": "בכל סיבוב: mid, השוואה, ועדכון lo או hi.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def bsearch(lst, target):\n    lo, hi = 0, len(lst) - 1\n    while lo &lt;= hi:\n        mid = (lo + hi) // 2\n        print(mid)\n        if lst[mid] == target:\n            return mid\n        if lst[mid] &lt; target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\n\nprint(bsearch([1, 3, 5, 7, 9, 11, 13, 15, 17], 4))</code></pre>",
      "explanationHtml": "סיבוב 1: <code class=\"tok\" dir=\"ltr\">lo=0, hi=8</code>, <code class=\"tok\" dir=\"ltr\">mid=4</code>, הערך 9 גדול מ-4, ולכן <code class=\"tok\" dir=\"ltr\">hi=3</code>. סיבוב 2: <code class=\"tok\" dir=\"ltr\">mid=1</code>, הערך 3 קטן מ-4, ולכן <code class=\"tok\" dir=\"ltr\">lo=2</code>. סיבוב 3: <code class=\"tok\" dir=\"ltr\">mid=2</code>, הערך 5 גדול מ-4, ולכן <code class=\"tok\" dir=\"ltr\">hi=1</code>. עכשיו <code class=\"tok\" dir=\"ltr\">lo &gt; hi</code>, הלולאה נגמרת ומוחזר <code class=\"tok\" dir=\"ltr\">-1</code>.",
      "recapHtml": "בכל סיבוב: mid, השוואה, ועדכון lo או hi."
     },
     {
      "id": "C05-Q3",
      "step": {
       "type": "numeric",
       "prompt": "רשימה ממוינת מכילה 60 מספרים שונים. מהו מספר הסיבובים **המקסימלי** של חיפוש בינארי (כמו בשיעור) על הרשימה, כולל חיפוש של ערך שלא נמצא בה?",
       "answer": 6,
       "tol": 0,
       "explain": "כל סיבוב חוצה את הטווח: 60, 30, 15, 7, 3, 1. אחרי 6 סיבובים לא נשאר טווח. הנוסחה: $\\lfloor\\log_2 60\\rfloor+1=5+1=6$.",
       "promptHtml": "רשימה ממוינת מכילה 60 מספרים שונים. מהו מספר הסיבובים <strong>המקסימלי</strong> של חיפוש בינארי (כמו בשיעור) על הרשימה, כולל חיפוש של ערך שלא נמצא בה?",
       "explainHtml": "כל סיבוב חוצה את הטווח: 60, 30, 15, 7, 3, 1. אחרי 6 סיבובים לא נשאר טווח. הנוסחה: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">⌊</mo><msub><mrow><mi>log</mi><mo>⁡</mo></mrow><mn>2</mn></msub><mn>60</mn><mo stretchy=\"false\">⌋</mo><mo>+</mo><mn>1</mn><mo>=</mo><mn>5</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>6</mn></mrow><annotation encoding=\"application/x-tex\">\\lfloor\\log_2 60\\rfloor+1=5+1=6</annotation></semantics></math></span>."
      },
      "recap": "המקרה הגרוע של חיפוש בינארי: בערך log2(n) + 1 סיבובים.",
      "recapHtml": "המקרה הגרוע של חיפוש בינארי: בערך log2(n) + 1 סיבובים."
     },
     {
      "id": "C05-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef bsearch(lst, target):\n    lo, hi = 0, len(lst) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if lst[mid] == target:\n            return mid\n        if lst[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\n\nprint(bsearch([9, 2, 7, 4, 1], 9))\n```",
      "options": [
       {
        "id": "a",
        "value": "שגיאה: `IndexError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">IndexError</code>"
       },
       {
        "id": "b",
        "value": "`-1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">-1</code>"
       },
       {
        "id": "c",
        "value": "`2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2</code>"
       },
       {
        "id": "d",
        "value": "`0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0</code>"
       }
      ],
      "correctId": "b",
      "explanation": "הרשימה לא ממוינת. `mid=2`, הערך 7 קטן מ-9, ולכן החיפוש עובר ימינה (`lo=3`). אחר כך 4 ו-1, שניהם קטנים מ-9, ו-`lo` עובר את `hi`. מוחזר `-1`, אף ש-9 נמצא באינדקס 0. אין שגיאה: האינדקסים תמיד בטווח.",
      "recap": "חיפוש בינארי דורש רשימה ממוינת.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def bsearch(lst, target):\n    lo, hi = 0, len(lst) - 1\n    while lo &lt;= hi:\n        mid = (lo + hi) // 2\n        if lst[mid] == target:\n            return mid\n        if lst[mid] &lt; target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\n\nprint(bsearch([9, 2, 7, 4, 1], 9))</code></pre>",
      "explanationHtml": "הרשימה לא ממוינת. <code class=\"tok\" dir=\"ltr\">mid=2</code>, הערך 7 קטן מ-9, ולכן החיפוש עובר ימינה (<code class=\"tok\" dir=\"ltr\">lo=3</code>). אחר כך 4 ו-1, שניהם קטנים מ-9, ו-<code class=\"tok\" dir=\"ltr\">lo</code> עובר את <code class=\"tok\" dir=\"ltr\">hi</code>. מוחזר <code class=\"tok\" dir=\"ltr\">-1</code>, אף ש-9 נמצא באינדקס 0. אין שגיאה: האינדקסים תמיד בטווח.",
      "recapHtml": "חיפוש בינארי דורש רשימה ממוינת."
     },
     {
      "id": "C05-Q5",
      "step": {
       "type": "findbug",
       "prompt": "כלי AI כתב חיפוש בינארי. `bsearch([5], 5)` מחזירה `-1` במקום `0`. באיזו שורה הבאג?",
       "lines": [
        "def bsearch(lst, target):",
        "    lo, hi = 0, len(lst) - 1",
        "    while lo < hi:",
        "        mid = (lo + hi) // 2",
        "        if lst[mid] == target:",
        "            return mid",
        "        if lst[mid] < target:",
        "            lo = mid + 1",
        "        else:",
        "            hi = mid - 1",
        "    return -1"
       ],
       "bugIndex": 2,
       "code": true,
       "explain": "התנאי `lo < hi` עוצר כשנשאר בטווח איבר אחד (`lo == hi`), בלי לבדוק אותו. ברשימה `[5]` הלולאה לא רצה בכלל. התיקון: `while lo <= hi:`.",
       "promptHtml": "כלי AI כתב חיפוש בינארי. <code class=\"tok\" dir=\"ltr\">bsearch([5], 5)</code> מחזירה <code class=\"tok\" dir=\"ltr\">-1</code> במקום <code class=\"tok\" dir=\"ltr\">0</code>. באיזו שורה הבאג?",
       "explainHtml": "התנאי <code class=\"tok\" dir=\"ltr\">lo &lt; hi</code> עוצר כשנשאר בטווח איבר אחד (<code class=\"tok\" dir=\"ltr\">lo == hi</code>), בלי לבדוק אותו. ברשימה <code class=\"tok\" dir=\"ltr\">[5]</code> הלולאה לא רצה בכלל. התיקון: <code class=\"tok\" dir=\"ltr\">while lo &lt;= hi:</code>.",
       "linesHtml": [
        "def bsearch(lst, target):",
        "    lo, hi = 0, len(lst) - 1",
        "    while lo &lt; hi:",
        "        mid = (lo + hi) // 2",
        "        if lst[mid] == target:",
        "            return mid",
        "        if lst[mid] &lt; target:",
        "            lo = mid + 1",
        "        else:",
        "            hi = mid - 1",
        "    return -1"
       ]
      },
      "recap": "חיפוש בינארי: while lo <= hi.",
      "recapHtml": "חיפוש בינארי: while lo &lt;= hi."
     }
    ]
   },
   {
    "id": "C06",
    "order": 6,
    "icon": "🫧",
    "title": "מיון: המצב אחרי k מעברים",
    "goal": "אחרי השלב הזה אפשר לכתוב את הרשימה אחרי מעבר אחד או שניים של מיון בועות ומיון בחירה, ולהבדיל בין sorted ל-sort.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p><b>מיון בועות:</b> במעבר אחד משווים כל זוג שכנים משמאל לימין ומחליפים אם הם בסדר הפוך. בסוף המעבר הגדול ביותר \"מבעבע\" לסוף. מיון מלא: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>−</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">n-1</annotation></semantics></math></span> מעברים, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>.</p>\n    <pre><code>lst = [4, 2, 5, 1]\nfor j in range(len(lst) - 1):\n    if lst[j] &gt; lst[j + 1]:\n        lst[j], lst[j + 1] = lst[j + 1], lst[j]\nprint(lst)</code></pre>\n    <p>הפלט:</p><pre><code>[2, 4, 1, 5]</code></pre>\n    <p><b>מיון בחירה:</b> במעבר <code>i</code> מוצאים את הקטן ביותר מאינדקס <code>i</code> והלאה, ומחליפים אותו עם האיבר במקום <code>i</code>. אחרי <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>k</mi></mrow><annotation encoding=\"application/x-tex\">k</annotation></semantics></math></span> מעברים <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>k</mi></mrow><annotation encoding=\"application/x-tex\">k</annotation></semantics></math></span> האיברים הראשונים במקומם הסופי. גם הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>.</p>\n    <pre><code>lst = [3, 8, 1, 6]\nfor i in range(1):\n    m = i\n    for j in range(i + 1, len(lst)):\n        if lst[j] &lt; lst[m]:\n            m = j\n    lst[i], lst[m] = lst[m], lst[i]\nprint(lst)</code></pre>\n    <p>הפלט:</p><pre><code>[1, 8, 3, 6]</code></pre>\n    <p><code>sorted(a)</code> מחזירה <b>רשימה חדשה</b> ממוינת ולא משנה את <code>a</code>. <code>a.sort()</code> ממיינת <b>במקום</b> ומחזירה <code>None</code>. שתיהן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n\\log n)</annotation></semantics></math></span>.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: כתבו את הרשימה מחדש אחרי <b>כל</b> החלפה, ולא רק בסוף המעבר.</div>\n    <div class=\"lesson-trap\">⚠️ <code>a = a.sort()</code> הורסת את הרשימה: <code>a</code> מקבל <code>None</code>.</div>"
    },
    "questions": [
     {
      "id": "C06-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\nlst = [6, 3, 8, 2, 7]\nfor j in range(len(lst) - 1):\n    if lst[j] > lst[j + 1]:\n        lst[j], lst[j + 1] = lst[j + 1], lst[j]\nprint(lst)\n```",
      "options": [
       {
        "id": "a",
        "value": "`[2, 3, 6, 7, 8]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[2, 3, 6, 7, 8]</code>"
       },
       {
        "id": "b",
        "value": "`[3, 2, 6, 7, 8]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[3, 2, 6, 7, 8]</code>"
       },
       {
        "id": "c",
        "value": "`[3, 6, 2, 7, 8]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[3, 6, 2, 7, 8]</code>"
       },
       {
        "id": "d",
        "value": "`[3, 6, 2, 8, 7]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[3, 6, 2, 8, 7]</code>"
       }
      ],
      "correctId": "c",
      "explanation": "6 ו-3 מתחלפים: `[3, 6, 8, 2, 7]`. 6 ו-8 בסדר. 8 ו-2 מתחלפים: `[3, 6, 2, 8, 7]`. 8 ו-7 מתחלפים: `[3, 6, 2, 7, 8]`. מעבר אחד שם רק את הגדול בסוף; הרשימה עדיין לא ממוינת.",
      "recap": "מעבר בועות אחד: הגדול מגיע לסוף.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>lst = [6, 3, 8, 2, 7]\nfor j in range(len(lst) - 1):\n    if lst[j] &gt; lst[j + 1]:\n        lst[j], lst[j + 1] = lst[j + 1], lst[j]\nprint(lst)</code></pre>",
      "explanationHtml": "6 ו-3 מתחלפים: <code class=\"tok\" dir=\"ltr\">[3, 6, 8, 2, 7]</code>. 6 ו-8 בסדר. 8 ו-2 מתחלפים: <code class=\"tok\" dir=\"ltr\">[3, 6, 2, 8, 7]</code>. 8 ו-7 מתחלפים: <code class=\"tok\" dir=\"ltr\">[3, 6, 2, 7, 8]</code>. מעבר אחד שם רק את הגדול בסוף; הרשימה עדיין לא ממוינת.",
      "recapHtml": "מעבר בועות אחד: הגדול מגיע לסוף."
     },
     {
      "id": "C06-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\nlst = [7, 5, 9, 1, 4]\nfor i in range(2):\n    m = i\n    for j in range(i + 1, len(lst)):\n        if lst[j] < lst[m]:\n            m = j\n    lst[i], lst[m] = lst[m], lst[i]\nprint(lst)\n```",
      "options": [
       {
        "id": "a",
        "value": "`[1, 4, 9, 5, 7]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 4, 9, 5, 7]</code>"
       },
       {
        "id": "b",
        "value": "`[1, 4, 5, 7, 9]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 4, 5, 7, 9]</code>"
       },
       {
        "id": "c",
        "value": "`[1, 5, 9, 7, 4]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 5, 9, 7, 4]</code>"
       },
       {
        "id": "d",
        "value": "`[1, 4, 9, 7, 5]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 4, 9, 7, 5]</code>"
       }
      ],
      "correctId": "d",
      "explanation": "מעבר 1: הקטן ביותר הוא 1 (אינדקס 3), והוא מתחלף עם 7: `[1, 5, 9, 7, 4]`. מעבר 2: הקטן ביותר מאינדקס 1 הוא 4 (אינדקס 4), והוא מתחלף עם 5: `[1, 4, 9, 7, 5]`. שאר האיברים נשארים כפי שההחלפות השאירו אותם.",
      "recap": "מיון בחירה: k מעברים מקבעים k איברים ראשונים.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>lst = [7, 5, 9, 1, 4]\nfor i in range(2):\n    m = i\n    for j in range(i + 1, len(lst)):\n        if lst[j] &lt; lst[m]:\n            m = j\n    lst[i], lst[m] = lst[m], lst[i]\nprint(lst)</code></pre>",
      "explanationHtml": "מעבר 1: הקטן ביותר הוא 1 (אינדקס 3), והוא מתחלף עם 7: <code class=\"tok\" dir=\"ltr\">[1, 5, 9, 7, 4]</code>. מעבר 2: הקטן ביותר מאינדקס 1 הוא 4 (אינדקס 4), והוא מתחלף עם 5: <code class=\"tok\" dir=\"ltr\">[1, 4, 9, 7, 5]</code>. שאר האיברים נשארים כפי שההחלפות השאירו אותם.",
      "recapHtml": "מיון בחירה: k מעברים מקבעים k איברים ראשונים."
     },
     {
      "id": "C06-Q3",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\nlst = [4, 3, 1, 2]\nswaps = 0\nfor i in range(len(lst) - 1):\n    for j in range(len(lst) - 1 - i):\n        if lst[j] > lst[j + 1]:\n            lst[j], lst[j + 1] = lst[j + 1], lst[j]\n            swaps += 1\nprint(swaps)\n```",
       "answer": 5,
       "tol": 0,
       "explain": "מעבר 1: `[3, 4, 1, 2]`, `[3, 1, 4, 2]`, `[3, 1, 2, 4]` (3 החלפות). מעבר 2: `[1, 3, 2, 4]`, `[1, 2, 3, 4]` (2 החלפות). מעבר 3: אין החלפות. סך הכול 5.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>lst = [4, 3, 1, 2]\nswaps = 0\nfor i in range(len(lst) - 1):\n    for j in range(len(lst) - 1 - i):\n        if lst[j] &gt; lst[j + 1]:\n            lst[j], lst[j + 1] = lst[j + 1], lst[j]\n            swaps += 1\nprint(swaps)</code></pre>",
       "explainHtml": "מעבר 1: <code class=\"tok\" dir=\"ltr\">[3, 4, 1, 2]</code>, <code class=\"tok\" dir=\"ltr\">[3, 1, 4, 2]</code>, <code class=\"tok\" dir=\"ltr\">[3, 1, 2, 4]</code> (3 החלפות). מעבר 2: <code class=\"tok\" dir=\"ltr\">[1, 3, 2, 4]</code>, <code class=\"tok\" dir=\"ltr\">[1, 2, 3, 4]</code> (2 החלפות). מעבר 3: אין החלפות. סך הכול 5."
      },
      "recap": "סופרים החלפות מעבר אחרי מעבר.",
      "recapHtml": "סופרים החלפות מעבר אחרי מעבר."
     },
     {
      "id": "C06-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\na = [3, 1, 2]\nb = sorted(a)\na.append(0)\nc = a.sort()\nprint(a, b, c)\n```",
      "options": [
       {
        "id": "a",
        "value": "`[0, 1, 2, 3] [1, 2, 3] [0, 1, 2, 3]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[0, 1, 2, 3] [1, 2, 3] [0, 1, 2, 3]</code>"
       },
       {
        "id": "b",
        "value": "`[0, 1, 2, 3] [0, 1, 2, 3] None`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[0, 1, 2, 3] [0, 1, 2, 3] None</code>"
       },
       {
        "id": "c",
        "value": "`[3, 1, 2, 0] [1, 2, 3] None`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[3, 1, 2, 0] [1, 2, 3] None</code>"
       },
       {
        "id": "d",
        "value": "`[0, 1, 2, 3] [1, 2, 3] None`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[0, 1, 2, 3] [1, 2, 3] None</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`sorted(a)` יצרה רשימה חדשה `[1, 2, 3]` לפני ה-`append`, ולכן `b` לא כוללת את 0. `a.sort()` ממיינת את `a` במקום ומחזירה `None`, ולכן `c` הוא `None`.",
      "recap": "sorted מחזירה חדשה; sort ממיינת במקום ומחזירה None.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = [3, 1, 2]\nb = sorted(a)\na.append(0)\nc = a.sort()\nprint(a, b, c)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">sorted(a)</code> יצרה רשימה חדשה <code class=\"tok\" dir=\"ltr\">[1, 2, 3]</code> לפני ה-<code class=\"tok\" dir=\"ltr\">append</code>, ולכן <code class=\"tok\" dir=\"ltr\">b</code> לא כוללת את 0. <code class=\"tok\" dir=\"ltr\">a.sort()</code> ממיינת את <code class=\"tok\" dir=\"ltr\">a</code> במקום ומחזירה <code class=\"tok\" dir=\"ltr\">None</code>, ולכן <code class=\"tok\" dir=\"ltr\">c</code> הוא <code class=\"tok\" dir=\"ltr\">None</code>.",
      "recapHtml": "sorted מחזירה חדשה; sort ממיינת במקום ומחזירה None."
     },
     {
      "id": "C06-Q5",
      "question": "מהי סיבוכיות זמן הריצה של מיון בועות, כאשר $n$ הוא אורך `lst`?\n```python\ndef bubble_sort(lst):\n    n = len(lst)\n    for i in range(n - 1):\n        for j in range(n - 1 - i):\n            if lst[j] > lst[j + 1]:\n                lst[j], lst[j + 1] = lst[j + 1], lst[j]\n```",
      "options": [
       {
        "id": "a",
        "value": "$O(n\\log n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n\\log n)</annotation></semantics></math></span>"
       },
       {
        "id": "b",
        "value": "$O(n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>"
       },
       {
        "id": "c",
        "value": "$O(2^n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mn>2</mn><mi>n</mi></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(2^n)</annotation></semantics></math></span>"
       },
       {
        "id": "d",
        "value": "$O(n^2)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>"
       }
      ],
      "correctId": "d",
      "explanation": "הלולאה הפנימית רצה $n-1$, $n-2$, ... , 1 פעמים: סך הכול $\\frac{n(n-1)}{2}$ השוואות, כלומר $O(n^2)$. $O(n\\log n)$ היא הסיבוכיות של `sorted`, לא של מיון בועות.",
      "recap": "מיון בועות ומיון בחירה: $O(n^2)$.",
      "questionHtml": "מהי סיבוכיות זמן הריצה של מיון בועות, כאשר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> הוא אורך <code class=\"tok\" dir=\"ltr\">lst</code>?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def bubble_sort(lst):\n    n = len(lst)\n    for i in range(n - 1):\n        for j in range(n - 1 - i):\n            if lst[j] &gt; lst[j + 1]:\n                lst[j], lst[j + 1] = lst[j + 1], lst[j]</code></pre>",
      "explanationHtml": "הלולאה הפנימית רצה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>−</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">n-1</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>−</mo><mn>2</mn></mrow><annotation encoding=\"application/x-tex\">n-2</annotation></semantics></math></span>, ... , 1 פעמים: סך הכול <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mfrac><mrow><mi>n</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo>−</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><mn>2</mn></mfrac></mrow><annotation encoding=\"application/x-tex\">\\frac{n(n-1)}{2}</annotation></semantics></math></span> השוואות, כלומר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>. <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n\\log n)</annotation></semantics></math></span> היא הסיבוכיות של <code class=\"tok\" dir=\"ltr\">sorted</code>, לא של מיון בועות.",
      "recapHtml": "מיון בועות ומיון בחירה: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>."
     }
    ]
   },
   {
    "id": "C07",
    "order": 7,
    "icon": "⚖️",
    "title": "השוואת פתרונות: זמן מול זיכרון",
    "goal": "אחרי השלב הזה אפשר להשוות שני פתרונות לפי זמן ריצה וזיכרון נוסף, ולמצוא מאיזה n פתרון אחד עדיף.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>לאותה בעיה יש לרוב כמה פתרונות. משווים שני דברים:</p>\n    <ul><li><b>זמן</b>: מספר הצעדים כפונקציה של <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>.</li>\n    <li><b>זיכרון נוסף</b>: כמה מקום הפתרון צריך מעבר לקלט. פתרון שעובד <b>במקום</b> צריך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span>; פתרון שבונה רשימה חדשה באורך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> צריך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>.</li></ul>\n    <table><thead><tr><th>בדיקת כפילויות ברשימה</th><th>זמן</th><th>זיכרון נוסף</th></tr></thead>\n    <tbody><tr><td>לולאה כפולה על כל הזוגות</td><td><span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span></td><td><span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span></td></tr>\n    <tr><td><code>sorted</code> ואז השוואת שכנים</td><td><span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n\\log n)</annotation></semantics></math></span></td><td><span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span></td></tr></tbody></table>\n    <p>פתרון עם סיבוכיות טובה יותר יכול להיות איטי יותר בקלטים <b>קטנים</b>, בגלל קבועים. מוצאים את נקודת החיתוך בהשוואת מספרי הצעדים:</p>\n    <pre><code>n = 1\nwhile 50 * n &gt;= n * n:\n    n += 1\nprint(n)</code></pre>\n    <p>הפלט:</p><pre><code>51</code></pre>\n    <div class=\"lesson-ex\">פתרון של <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>50</mn><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">50n</annotation></semantics></math></span> צעדים ופתרון של <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mi>n</mi><mn>2</mn></msup></mrow><annotation encoding=\"application/x-tex\">n^2</annotation></semantics></math></span> צעדים: עד <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>=</mo><mn>50</mn></mrow><annotation encoding=\"application/x-tex\">n=50</annotation></semantics></math></span> פתרון ה-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mi>n</mi><mn>2</mn></msup></mrow><annotation encoding=\"application/x-tex\">n^2</annotation></semantics></math></span> לא איטי יותר, ומ-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>=</mo><mn>51</mn></mrow><annotation encoding=\"application/x-tex\">n=51</annotation></semantics></math></span> הוא איטי יותר, ומשם הפער רק גדל.</div>\n    <div class=\"lesson-rule\">🔑 מתכון: לכל פתרון כתבו זמן וזיכרון נוסף; בקלט גדול מנצחת הסיבוכיות הנמוכה, בקלט קטן משווים את המספרים עצמם.</div>\n    <div class=\"lesson-trap\">⚠️ <code>sorted(nums)</code> יוצרת עותק, ולכן היא עולה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span> זיכרון נוסף, אבל לא משנה את <code>nums</code>.</div>"
    },
    "questions": [
     {
      "id": "C07-Q1",
      "step": {
       "type": "numeric",
       "prompt": "פתרון A מבצע $20n+100$ צעדים ופתרון B מבצע $n^2$ צעדים. מהו ה-$n$ השלם החיובי **הקטן ביותר** שעבורו B מבצע **יותר** צעדים מ-A?",
       "answer": 25,
       "tol": 0,
       "explain": "עבור $n=24$: $576$ מול $580$, B עדיין לא איטי יותר. עבור $n=25$: $625$ מול $600$, B מבצע יותר צעדים. ובקטנים מ-24 הפער לטובת B עוד גדול יותר.",
       "promptHtml": "פתרון A מבצע <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>20</mn><mi>n</mi><mo>+</mo><mn>100</mn></mrow><annotation encoding=\"application/x-tex\">20n+100</annotation></semantics></math></span> צעדים ופתרון B מבצע <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mi>n</mi><mn>2</mn></msup></mrow><annotation encoding=\"application/x-tex\">n^2</annotation></semantics></math></span> צעדים. מהו ה-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> השלם החיובי <strong>הקטן ביותר</strong> שעבורו B מבצע <strong>יותר</strong> צעדים מ-A?",
       "explainHtml": "עבור <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>=</mo><mn>24</mn></mrow><annotation encoding=\"application/x-tex\">n=24</annotation></semantics></math></span>: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>576</mn></mrow><annotation encoding=\"application/x-tex\">576</annotation></semantics></math></span> מול <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>580</mn></mrow><annotation encoding=\"application/x-tex\">580</annotation></semantics></math></span>, B עדיין לא איטי יותר. עבור <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>=</mo><mn>25</mn></mrow><annotation encoding=\"application/x-tex\">n=25</annotation></semantics></math></span>: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>625</mn></mrow><annotation encoding=\"application/x-tex\">625</annotation></semantics></math></span> מול <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>600</mn></mrow><annotation encoding=\"application/x-tex\">600</annotation></semantics></math></span>, B מבצע יותר צעדים. ובקטנים מ-24 הפער לטובת B עוד גדול יותר."
      },
      "recap": "נקודת חיתוך: משווים את מספרי הצעדים עצמם.",
      "recapHtml": "נקודת חיתוך: משווים את מספרי הצעדים עצמם."
     },
     {
      "id": "C07-Q2",
      "question": "מהי סיבוכיות זמן הריצה של הפונקציה, כאשר $n$ הוא אורך `nums`?\n```python\ndef prefix(nums):\n    out = []\n    s = 0\n    for x in nums:\n        s += x\n        out.append(s)\n    return out\n```",
      "options": [
       {
        "id": "a",
        "value": "$O(n\\log n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n\\log n)</annotation></semantics></math></span>"
       },
       {
        "id": "b",
        "value": "$O(1)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span>"
       },
       {
        "id": "c",
        "value": "$O(n^2)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>"
       },
       {
        "id": "d",
        "value": "$O(n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>"
       }
      ],
      "correctId": "d",
      "explanation": "יש לולאה אחת, ובכל סיבוב עבודה קבועה: חיבור אחד ו-`append` אחד. לכן $O(n)$. מי שעונה $O(n^2)$ חושב על הגרסה שמחשבת כל סכום מחדש עם `sum`.",
      "recap": "סכום מצטבר: לולאה אחת, $O(n)$.",
      "questionHtml": "מהי סיבוכיות זמן הריצה של הפונקציה, כאשר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> הוא אורך <code class=\"tok\" dir=\"ltr\">nums</code>?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def prefix(nums):\n    out = []\n    s = 0\n    for x in nums:\n        s += x\n        out.append(s)\n    return out</code></pre>",
      "explanationHtml": "יש לולאה אחת, ובכל סיבוב עבודה קבועה: חיבור אחד ו-<code class=\"tok\" dir=\"ltr\">append</code> אחד. לכן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>. מי שעונה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span> חושב על הגרסה שמחשבת כל סכום מחדש עם <code class=\"tok\" dir=\"ltr\">sum</code>.",
      "recapHtml": "סכום מצטבר: לולאה אחת, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>."
     },
     {
      "id": "C07-Q3",
      "question": "שתי פונקציות הופכות רשימה באורך $n$:\n```python\ndef rev_new(lst):\n    out = []\n    for i in range(len(lst) - 1, -1, -1):\n        out.append(lst[i])\n    return out\n\ndef rev_in_place(lst):\n    i, j = 0, len(lst) - 1\n    while i < j:\n        lst[i], lst[j] = lst[j], lst[i]\n        i += 1\n        j -= 1\n```\nמה נכון לגבי הזמן והזיכרון הנוסף שלהן?",
      "options": [
       {
        "id": "a",
        "value": "`rev_in_place` היא $O(\\log n)$ בזמן כי היא עוצרת באמצע; הזיכרון של שתיהן $O(1)$",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">rev_in_place</code> היא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(\\log n)</annotation></semantics></math></span> בזמן כי היא עוצרת באמצע; הזיכרון של שתיהן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span>"
       },
       {
        "id": "b",
        "value": "`rev_new` היא $O(n^2)$ בזמן בגלל ה-`append` בתוך הלולאה",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">rev_new</code> היא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span> בזמן בגלל ה-<code class=\"tok\" dir=\"ltr\">append</code> בתוך הלולאה"
       },
       {
        "id": "c",
        "value": "שתיהן צריכות $O(n)$ זיכרון נוסף, כי שתיהן עוברות על כל הרשימה",
        "type": "text",
        "html": "שתיהן צריכות <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span> זיכרון נוסף, כי שתיהן עוברות על כל הרשימה"
       },
       {
        "id": "d",
        "value": "שתיהן $O(n)$ בזמן; `rev_new` צריכה $O(n)$ זיכרון נוסף ו-`rev_in_place` רק $O(1)$",
        "type": "text",
        "html": "שתיהן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span> בזמן; <code class=\"tok\" dir=\"ltr\">rev_new</code> צריכה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span> זיכרון נוסף ו-<code class=\"tok\" dir=\"ltr\">rev_in_place</code> רק <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span>"
       }
      ],
      "correctId": "d",
      "explanation": "`rev_in_place` מבצעת $n/2$ החלפות, וזה עדיין $O(n)$, לא $O(\\log n)$: חצי מ-$n$ אינו חציה חוזרת. היא משתמשת רק בשני אינדקסים, $O(1)$ זיכרון. `rev_new` בונה רשימה חדשה באורך $n$, ולכן $O(n)$ זיכרון; כל `append` הוא צעד אחד, ולכן הזמן $O(n)$ ולא $O(n^2)$.",
      "recap": "במקום: $O(1)$ זיכרון; רשימה חדשה: $O(n)$ זיכרון.",
      "questionHtml": "שתי פונקציות הופכות רשימה באורך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>:<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def rev_new(lst):\n    out = []\n    for i in range(len(lst) - 1, -1, -1):\n        out.append(lst[i])\n    return out\n\ndef rev_in_place(lst):\n    i, j = 0, len(lst) - 1\n    while i &lt; j:\n        lst[i], lst[j] = lst[j], lst[i]\n        i += 1\n        j -= 1</code></pre>מה נכון לגבי הזמן והזיכרון הנוסף שלהן?",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">rev_in_place</code> מבצעת <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mi mathvariant=\"normal\">/</mi><mn>2</mn></mrow><annotation encoding=\"application/x-tex\">n/2</annotation></semantics></math></span> החלפות, וזה עדיין <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>, לא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(\\log n)</annotation></semantics></math></span>: חצי מ-<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> אינו חציה חוזרת. היא משתמשת רק בשני אינדקסים, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span> זיכרון. <code class=\"tok\" dir=\"ltr\">rev_new</code> בונה רשימה חדשה באורך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>, ולכן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span> זיכרון; כל <code class=\"tok\" dir=\"ltr\">append</code> הוא צעד אחד, ולכן הזמן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span> ולא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>.",
      "recapHtml": "במקום: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span> זיכרון; רשימה חדשה: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span> זיכרון."
     },
     {
      "id": "C07-Q4",
      "step": {
       "type": "numeric",
       "prompt": "פתרון \"כל הזוגות\" משווה כל זוג אינדקסים פעם אחת. מה ידפיס הקוד?\n```python\ndef pair_checks(n):\n    c = 0\n    for i in range(n):\n        for j in range(i + 1, n):\n            c += 1\n    return c\n\nprint(pair_checks(50))\n```",
       "answer": 1225,
       "tol": 0,
       "explain": "הלולאה הפנימית רצה $49+48+\\dots+0$ פעמים, כלומר $\\frac{50\\cdot 49}{2}=1225$. זה הסדר של $n^2/2$, ולכן $O(n^2)$.",
       "promptHtml": "פתרון \"כל הזוגות\" משווה כל זוג אינדקסים פעם אחת. מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def pair_checks(n):\n    c = 0\n    for i in range(n):\n        for j in range(i + 1, n):\n            c += 1\n    return c\n\nprint(pair_checks(50))</code></pre>",
       "explainHtml": "הלולאה הפנימית רצה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>49</mn><mo>+</mo><mn>48</mn><mo>+</mo><mo>⋯</mo><mo>+</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">49+48+\\dots+0</annotation></semantics></math></span> פעמים, כלומר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mfrac><mrow><mn>50</mn><mo>⋅</mo><mn>49</mn></mrow><mn>2</mn></mfrac><mo>=</mo><mn>1225</mn></mrow><annotation encoding=\"application/x-tex\">\\frac{50\\cdot 49}{2}=1225</annotation></semantics></math></span>. זה הסדר של <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mi>n</mi><mn>2</mn></msup><mi mathvariant=\"normal\">/</mi><mn>2</mn></mrow><annotation encoding=\"application/x-tex\">n^2/2</annotation></semantics></math></span>, ולכן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>."
      },
      "recap": "כל הזוגות: n(n-1)/2 השוואות.",
      "recapHtml": "כל הזוגות: n(n-1)/2 השוואות."
     },
     {
      "id": "C07-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\nnums = [5, 3, 8, 3]\ns = sorted(nums)\ndup = False\nfor i in range(len(s) - 1):\n    if s[i] == s[i + 1]:\n        dup = True\nprint(dup, nums)\n```",
      "options": [
       {
        "id": "a",
        "value": "`True [3, 3, 5, 8]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True [3, 3, 5, 8]</code>"
       },
       {
        "id": "b",
        "value": "`False [5, 3, 8, 3]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False [5, 3, 8, 3]</code>"
       },
       {
        "id": "c",
        "value": "`True [5, 3, 8, 3]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True [5, 3, 8, 3]</code>"
       },
       {
        "id": "d",
        "value": "`False [3, 3, 5, 8]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False [3, 3, 5, 8]</code>"
       }
      ],
      "correctId": "c",
      "explanation": "אחרי מיון הכפילויות יושבות זו ליד זו: `s` היא `[3, 3, 5, 8]`, ושני ה-3 שכנים, ולכן `dup` הוא `True`. `sorted` יצרה עותק, ו-`nums` לא השתנתה. זה המחיר בזיכרון: עותק באורך $n$.",
      "recap": "אחרי מיון, כפילויות הן שכנות.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>nums = [5, 3, 8, 3]\ns = sorted(nums)\ndup = False\nfor i in range(len(s) - 1):\n    if s[i] == s[i + 1]:\n        dup = True\nprint(dup, nums)</code></pre>",
      "explanationHtml": "אחרי מיון הכפילויות יושבות זו ליד זו: <code class=\"tok\" dir=\"ltr\">s</code> היא <code class=\"tok\" dir=\"ltr\">[3, 3, 5, 8]</code>, ושני ה-3 שכנים, ולכן <code class=\"tok\" dir=\"ltr\">dup</code> הוא <code class=\"tok\" dir=\"ltr\">True</code>. <code class=\"tok\" dir=\"ltr\">sorted</code> יצרה עותק, ו-<code class=\"tok\" dir=\"ltr\">nums</code> לא השתנתה. זה המחיר בזיכרון: עותק באורך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>.",
      "recapHtml": "אחרי מיון, כפילויות הן שכנות."
     },
     {
      "id": "C07-Q6",
      "question": "מהי סיבוכיות זמן הריצה של הפונקציה במקרה הגרוע (אין כפילויות), כאשר $n$ הוא אורך `nums`?\n```python\ndef has_dup_sorted(nums):\n    s = sorted(nums)\n    for i in range(len(s) - 1):\n        if s[i] == s[i + 1]:\n            return True\n    return False\n```",
      "options": [
       {
        "id": "a",
        "value": "$O(n^2)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>"
       },
       {
        "id": "b",
        "value": "$O(\\log n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(\\log n)</annotation></semantics></math></span>"
       },
       {
        "id": "c",
        "value": "$O(n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>"
       },
       {
        "id": "d",
        "value": "$O(n\\log n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n\\log n)</annotation></semantics></math></span>"
       }
      ],
      "correctId": "d",
      "explanation": "`sorted` עולה $O(n\\log n)$, והלולאה אחריה $O(n)$. מחברים, ונשאר האיבר הגדול: $O(n\\log n)$. התשובה $O(n)$ שוכחת שהמיון עצמו אינו לינארי.",
      "recap": "מיון ואז מעבר: $O(n \\log n)$.",
      "questionHtml": "מהי סיבוכיות זמן הריצה של הפונקציה במקרה הגרוע (אין כפילויות), כאשר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> הוא אורך <code class=\"tok\" dir=\"ltr\">nums</code>?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def has_dup_sorted(nums):\n    s = sorted(nums)\n    for i in range(len(s) - 1):\n        if s[i] == s[i + 1]:\n            return True\n    return False</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">sorted</code> עולה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n\\log n)</annotation></semantics></math></span>, והלולאה אחריה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>. מחברים, ונשאר האיבר הגדול: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n\\log n)</annotation></semantics></math></span>. התשובה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span> שוכחת שהמיון עצמו אינו לינארי.",
      "recapHtml": "מיון ואז מעבר: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n \\log n)</annotation></semantics></math></span>."
     }
    ]
   },
   {
    "id": "C08",
    "order": 8,
    "icon": "🏆",
    "title": "אתגר הרשימות והסיבוכיות",
    "goal": "אחרי השלב הזה אפשר לפתור שאלות בגודל מבחן על כינוי והעתקה, מחיקה בלולאה, סיבוכיות, חיפוש בינארי ומיון.",
    "source": "ai-verified",
    "boss": true,
    "lesson": {
     "html": "\n    <p>אתגר סיום: שאלות בגודל מבחן ממאגר השאלות. לפני שפותרים, הזכירו לעצמכם את הכללים:</p>\n    <ul><li>עותק רדוד משתף את הרשימות הפנימיות; <code>b = a</code> הוא כינוי.</li>\n    <li>מחיקה מרשימה בזמן מעבר עליה מדלגת על איברים.</li>\n    <li>לולאות מקוננות כופלים; לולאה פנימית עד <code>i</code> היא עדיין <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>.</li>\n    <li>חיפוש בינארי: טבלת lo, hi, mid לכל סיבוב.</li>\n    <li>מיון בחירה: אחרי <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>k</mi></mrow><annotation encoding=\"application/x-tex\">k</annotation></semantics></math></span> מעברים <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>k</mi></mrow><annotation encoding=\"application/x-tex\">k</annotation></semantics></math></span> האיברים הראשונים במקומם.</li>\n    <li>בקלט קטן משווים את מספרי הצעדים עצמם, לא רק את הסיבוכיות.</li></ul>\n    <div class=\"lesson-rule\">🔑 בכל שאלה כתבו את הכלל שעליו הסתמכתם לפני שאתם בוחרים תשובה.</div>"
    },
    "questions": [
     {
      "bankId": "SAMP-09-Q13",
      "recap": "עותק רדוד: שינוי בתוך שורה פנימית משותף.",
      "recapHtml": "עותק רדוד: שינוי בתוך שורה פנימית משותף."
     },
     {
      "bankId": "SAMP-09-Q7",
      "recap": "מחיקה בזמן מעבר מדלגת על האיבר הבא.",
      "recapHtml": "מחיקה בזמן מעבר מדלגת על האיבר הבא."
     },
     {
      "bankId": "SAMP-10-Q2",
      "recap": "לולאה בתוך לולאה, שתיהן עד $n$: $O(n^2)$.",
      "recapHtml": "לולאה בתוך לולאה, שתיהן עד <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>."
     },
     {
      "bankId": "SAMP-10-Q10",
      "recap": "חיפוש בינארי על רשימה לא ממוינת יכול לפספס ערך שקיים.",
      "recapHtml": "חיפוש בינארי על רשימה לא ממוינת יכול לפספס ערך שקיים."
     },
     {
      "bankId": "SAMP-10-Q12",
      "recap": "מיון בחירה: k מעברים מקבעים k איברים.",
      "recapHtml": "מיון בחירה: k מעברים מקבעים k איברים."
     },
     {
      "bankId": "SAMP-10-Q15",
      "recap": "נקודת חיתוך: משווים את מספרי הצעדים עצמם.",
      "recapHtml": "נקודת חיתוך: משווים את מספרי הצעדים עצמם."
     }
    ]
   }
  ]
 },
 "loops": {
  "levels": [
   {
    "id": "C01",
    "order": 1,
    "icon": "🔣",
    "title": "ביטויים בוליאניים",
    "goal": "אחרי השלב הזה אפשר לחשב ביטוי עם and, or ו-not, לדעת מתי פייתון מדלגת על הצד הימני, ולזהות אילו ערכים נחשבים שקר.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p>ביטוי בוליאני הוא ביטוי שערכו <code>True</code> או <code>False</code>. משווים עם <code>==</code>, <code>!=</code>, <code>&lt;</code>, <code>&lt;=</code>, <code>&gt;</code>, <code>&gt;=</code>, ומחברים תנאים בשלוש מילים:</p>\n    <table><thead><tr><th>מילה</th><th>מתי אמת</th></tr></thead>\n    <tbody><tr><td><code>A and B</code></td><td>רק כששני הצדדים אמת</td></tr><tr><td><code>A or B</code></td><td>כשלפחות צד אחד אמת</td></tr><tr><td><code>not A</code></td><td>כש-<code>A</code> שקר (הופך)</td></tr></tbody></table>\n    <p><b>סדר קדימות:</b> קודם השוואות, אחר כך <code>not</code>, אחר כך <code>and</code>, ובסוף <code>or</code>. לכן <code>True or False and False</code> הוא <code>True</code>: קודם מחושב <code>False and False</code>. אפשר גם לשרשר השוואות: <code>1 &lt; x &lt; 5</code> פירושו <code>1 &lt; x and x &lt; 5</code>.</p>\n    <h3>קיצור דרך (short-circuit)</h3>\n    <p><code>and</code> מפסיק לחשב ברגע שהצד השמאלי שקר, ו-<code>or</code> מפסיק ברגע שהצד השמאלי אמת. הצד הימני פשוט לא מחושב, ולכן מותר לשים בו ביטוי שהיה זורק שגיאה:</p>\n    <pre><code>d = 0\nprint(d != 0 and 10 // d &gt; 1)   # False: 10 // d is never computed</code></pre>\n    <h3>אמת ושקר של ערכים</h3>\n    <p>בתנאי כל ערך נחשב אמת או שקר, ו-<code>bool(v)</code> מראה איך. <b>שקר:</b> <code>0</code>, <code>0.0</code>, המחרוזת הריקה <code>\"\"</code> ו-<code>None</code>. כל השאר אמת, גם <code>\"0\"</code>, <code>\" \"</code> ו-<code>-1</code>.</p>\n    <p><code>and</code> ו-<code>or</code> מחזירים את <b>אחד הצדדים</b>, לא בהכרח <code>True</code> או <code>False</code>: <code>or</code> מחזיר את הצד השמאלי אם הוא אמת, ואחרת את הימני; <code>and</code> מחזיר את הצד השמאלי אם הוא שקר, ואחרת את הימני. למשל <code>0 or 7</code> הוא <code>7</code> ו-<code>0 and 7</code> הוא <code>0</code>.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: מחשבים את ההשוואות, אחר כך <code>not</code>, אחר כך <code>and</code>, ובסוף <code>or</code>. בכל <code>and</code> או <code>or</code> בודקים קודם את הצד השמאלי ועוצרים אם התוצאה כבר ידועה.</div>\n    <div class=\"lesson-ex\">דוגמה: עבור <code>x = 6</code>, הביטוי <code>x &gt; 2 and x &lt; 5 or x == 6</code> הוא <code>(True and False) or True</code>, כלומר <code>False or True</code>, כלומר <code>True</code>.</div>\n    <div class=\"lesson-rule\">🔑 שני אופרטורים שנשתמש בהם הרבה: <code>//</code> הוא חילוק שלם ו-<code>%</code> הוא השארית. <code>17 // 5</code> הוא <code>3</code> ו-<code>17 % 5</code> הוא <code>2</code>. לכן <code>n % 2 == 0</code> פירושו \"<code>n</code> זוגי\", ו-<code>n % 3 == 0</code> פירושו \"<code>n</code> מתחלק ב-3\". הקיצור <code>n //= 10</code> זהה ל-<code>n = n // 10</code> (וכך גם <code>+=</code>, <code>-=</code>).</div>\n    <div class=\"lesson-trap\">⚠️ המחרוזת <code>\"0\"</code> היא אמת (היא לא ריקה), והמספר <code>0</code> הוא שקר.</div>"
    },
    "questions": [
     {
      "id": "C01-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\nx = 4\nprint(x > 2 and x < 4, x == 4 or x > 100, not x > 3)\n```",
      "options": [
       {
        "id": "a",
        "value": "`False True False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False True False</code>"
       },
       {
        "id": "b",
        "value": "`False True True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False True True</code>"
       },
       {
        "id": "c",
        "value": "`False False False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False False False</code>"
       },
       {
        "id": "d",
        "value": "`True True False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True True False</code>"
       }
      ],
      "correctId": "a",
      "explanation": "`x < 4` שקר כש-`x` הוא 4, ולכן ה-`and` הראשון הוא `False`. ב-`or` מספיק ש-`x == 4` אמת, ולכן `True`. `x > 3` אמת ו-`not` הופך אותו ל-`False`. מי שבחר `True` ראשון שכח ש-`<` אינו כולל שוויון.",
      "recap": "and דורש ששני הצדדים יהיו אמת; < אינו כולל שוויון.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = 4\nprint(x &gt; 2 and x &lt; 4, x == 4 or x &gt; 100, not x &gt; 3)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">x &lt; 4</code> שקר כש-<code class=\"tok\" dir=\"ltr\">x</code> הוא 4, ולכן ה-<code class=\"tok\" dir=\"ltr\">and</code> הראשון הוא <code class=\"tok\" dir=\"ltr\">False</code>. ב-<code class=\"tok\" dir=\"ltr\">or</code> מספיק ש-<code class=\"tok\" dir=\"ltr\">x == 4</code> אמת, ולכן <code class=\"tok\" dir=\"ltr\">True</code>. <code class=\"tok\" dir=\"ltr\">x &gt; 3</code> אמת ו-<code class=\"tok\" dir=\"ltr\">not</code> הופך אותו ל-<code class=\"tok\" dir=\"ltr\">False</code>. מי שבחר <code class=\"tok\" dir=\"ltr\">True</code> ראשון שכח ש-<code class=\"tok\" dir=\"ltr\">&lt;</code> אינו כולל שוויון.",
      "recapHtml": "and דורש ששני הצדדים יהיו אמת; &lt; אינו כולל שוויון."
     },
     {
      "id": "C01-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\nprint(True or False and False, not (True or False))\n```",
      "options": [
       {
        "id": "a",
        "value": "`False False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False False</code>"
       },
       {
        "id": "b",
        "value": "`True True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True True</code>"
       },
       {
        "id": "c",
        "value": "`True False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True False</code>"
       },
       {
        "id": "d",
        "value": "`False True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False True</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`and` קודם ל-`or`: `False and False` הוא `False`, ו-`True or False` הוא `True`. בביטוי השני הסוגריים נותנים `True` ו-`not` הופך ל-`False`. מי שחישב משמאל לימין (`(True or False) and False`) קיבל `False` ראשון.",
      "recap": "and חזק מ-or: מחשבים אותו קודם.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(True or False and False, not (True or False))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">and</code> קודם ל-<code class=\"tok\" dir=\"ltr\">or</code>: <code class=\"tok\" dir=\"ltr\">False and False</code> הוא <code class=\"tok\" dir=\"ltr\">False</code>, ו-<code class=\"tok\" dir=\"ltr\">True or False</code> הוא <code class=\"tok\" dir=\"ltr\">True</code>. בביטוי השני הסוגריים נותנים <code class=\"tok\" dir=\"ltr\">True</code> ו-<code class=\"tok\" dir=\"ltr\">not</code> הופך ל-<code class=\"tok\" dir=\"ltr\">False</code>. מי שחישב משמאל לימין (<code class=\"tok\" dir=\"ltr\">(True or False) and False</code>) קיבל <code class=\"tok\" dir=\"ltr\">False</code> ראשון.",
      "recapHtml": "and חזק מ-or: מחשבים אותו קודם."
     },
     {
      "id": "C01-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\nx = 0\nif x == 0 or 10 / x > 1:\n    print(\"A\")\nelse:\n    print(\"B\")\n```",
      "options": [
       {
        "id": "a",
        "value": "`A`\n`B`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">A</code><br><code class=\"tok\" dir=\"ltr\">B</code>"
       },
       {
        "id": "b",
        "value": "`A`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">A</code>"
       },
       {
        "id": "c",
        "value": "שגיאה: `ZeroDivisionError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">ZeroDivisionError</code>"
       },
       {
        "id": "d",
        "value": "`B`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">B</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`x == 0` אמת, ולכן ה-`or` כבר יודע שהתוצאה אמת ולא מחשב את `10 / x`. אין חילוק באפס, ורק הענף של `if` רץ ומדפיס `A`. ענף `else` לא רץ כשהתנאי אמת.",
      "recap": "or עוצר כשהצד השמאלי אמת, ולכן הצד הימני לא מחושב.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = 0\nif x == 0 or 10 / x &gt; 1:\n    print(\"A\")\nelse:\n    print(\"B\")</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">x == 0</code> אמת, ולכן ה-<code class=\"tok\" dir=\"ltr\">or</code> כבר יודע שהתוצאה אמת ולא מחשב את <code class=\"tok\" dir=\"ltr\">10 / x</code>. אין חילוק באפס, ורק הענף של <code class=\"tok\" dir=\"ltr\">if</code> רץ ומדפיס <code class=\"tok\" dir=\"ltr\">A</code>. ענף <code class=\"tok\" dir=\"ltr\">else</code> לא רץ כשהתנאי אמת.",
      "recapHtml": "or עוצר כשהצד השמאלי אמת, ולכן הצד הימני לא מחושב."
     },
     {
      "id": "C01-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\nprint(bool(\"\"), bool(\"0\"), bool(0.0), bool(\" \"))\n```",
      "options": [
       {
        "id": "a",
        "value": "`False False False False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False False False False</code>"
       },
       {
        "id": "b",
        "value": "`False True False True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False True False True</code>"
       },
       {
        "id": "c",
        "value": "`False True False False`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">False True False False</code>"
       },
       {
        "id": "d",
        "value": "`True True False True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True True False True</code>"
       }
      ],
      "correctId": "b",
      "explanation": "שקר הם רק `0`, `0.0`, המחרוזת הריקה ו-`None`. `\"0\"` ו-`\" \"` הן מחרוזות לא ריקות (תו אחד בכל אחת), ולכן אמת. מי שבחר `False` עבור `\" \"` חשב שרווח הוא מחרוזת ריקה.",
      "recap": "רק מחרוזת ריקה היא שקר; \"0\" ו-\" \" הן אמת.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(bool(\"\"), bool(\"0\"), bool(0.0), bool(\" \"))</code></pre>",
      "explanationHtml": "שקר הם רק <code class=\"tok\" dir=\"ltr\">0</code>, <code class=\"tok\" dir=\"ltr\">0.0</code>, המחרוזת הריקה ו-<code class=\"tok\" dir=\"ltr\">None</code>. <code class=\"tok\" dir=\"ltr\">\"0\"</code> ו-<code class=\"tok\" dir=\"ltr\">\" \"</code> הן מחרוזות לא ריקות (תו אחד בכל אחת), ולכן אמת. מי שבחר <code class=\"tok\" dir=\"ltr\">False</code> עבור <code class=\"tok\" dir=\"ltr\">\" \"</code> חשב שרווח הוא מחרוזת ריקה.",
      "recapHtml": "רק מחרוזת ריקה היא שקר; \"0\" ו-\" \" הן אמת."
     },
     {
      "id": "C01-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\nprint(5 or 0, 0 and 7, \"\" or \"x\")\n```",
      "options": [
       {
        "id": "a",
        "value": "`5 7 x`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 7 x</code>"
       },
       {
        "id": "b",
        "value": "`0 0 x`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0 0 x</code>"
       },
       {
        "id": "c",
        "value": "`True False True`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True False True</code>"
       },
       {
        "id": "d",
        "value": "`5 0 x`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 0 x</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`or` מחזיר את הצד השמאלי אם הוא אמת: `5`. `and` מחזיר את הצד השמאלי אם הוא שקר: `0`. ב-`\"\" or \"x\"` הצד השמאלי שקר, ולכן מוחזר הימני: `x`. הם מחזירים ערך של אחד הצדדים, לא `True` או `False`.",
      "recap": "or ו-and מחזירים את אחד הצדדים, לא True/False.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(5 or 0, 0 and 7, \"\" or \"x\")</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">or</code> מחזיר את הצד השמאלי אם הוא אמת: <code class=\"tok\" dir=\"ltr\">5</code>. <code class=\"tok\" dir=\"ltr\">and</code> מחזיר את הצד השמאלי אם הוא שקר: <code class=\"tok\" dir=\"ltr\">0</code>. ב-<code class=\"tok\" dir=\"ltr\">\"\" or \"x\"</code> הצד השמאלי שקר, ולכן מוחזר הימני: <code class=\"tok\" dir=\"ltr\">x</code>. הם מחזירים ערך של אחד הצדדים, לא <code class=\"tok\" dir=\"ltr\">True</code> או <code class=\"tok\" dir=\"ltr\">False</code>.",
      "recapHtml": "or ו-and מחזירים את אחד הצדדים, לא True/False."
     },
     {
      "id": "C01-Q6",
      "step": {
       "type": "numeric",
       "prompt": "מה יודפס?\n```python\nx = 7\ncount = 0\nif 1 < x < 5:\n    count += 1\nif 5 < x <= 7:\n    count += 10\nif not x > 7:\n    count += 100\nprint(count)\n```",
       "answer": 110,
       "tol": 0,
       "explain": "`1 < x < 5` שקר (7 אינו קטן מ-5). `5 < x <= 7` אמת כי `<=` כולל את 7, ומוסיפים 10. `x > 7` שקר, ו-`not` הופך לאמת, ומוסיפים 100. סך הכול 110. כאן שלושה `if` נפרדים, וכל אחד נבדק.",
       "promptHtml": "מה יודפס?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = 7\ncount = 0\nif 1 &lt; x &lt; 5:\n    count += 1\nif 5 &lt; x &lt;= 7:\n    count += 10\nif not x &gt; 7:\n    count += 100\nprint(count)</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">1 &lt; x &lt; 5</code> שקר (7 אינו קטן מ-5). <code class=\"tok\" dir=\"ltr\">5 &lt; x &lt;= 7</code> אמת כי <code class=\"tok\" dir=\"ltr\">&lt;=</code> כולל את 7, ומוסיפים 10. <code class=\"tok\" dir=\"ltr\">x &gt; 7</code> שקר, ו-<code class=\"tok\" dir=\"ltr\">not</code> הופך לאמת, ומוסיפים 100. סך הכול 110. כאן שלושה <code class=\"tok\" dir=\"ltr\">if</code> נפרדים, וכל אחד נבדק."
      },
      "recap": "שרשור 1 < x < 5 פירושו שני תנאים עם and.",
      "recapHtml": "שרשור 1 &lt; x &lt; 5 פירושו שני תנאים עם and."
     }
    ]
   },
   {
    "id": "C02",
    "order": 2,
    "icon": "🔀",
    "title": "if, elif ו-else",
    "goal": "אחרי השלב הזה אפשר לקבוע איזה ענף ירוץ בשרשרת if/elif/else, להבדיל בינה לבין כמה if נפרדים, ולבדוק שהתנאים מכסים את כל המקרים.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p>שרשרת <code>if</code> / <code>elif</code> / <code>else</code> נבדקת <b>מלמעלה למטה</b>. הענף הראשון שהתנאי שלו אמת רץ, וכל השאר מדלגים. <code>else</code> רץ רק אם אף תנאי לא התקיים.</p>\n    <pre><code>t = 25\nif t &gt; 30:\n    print(\"hot\")\nelif t &gt; 20:\n    print(\"warm\")\nelse:\n    print(\"cold\")</code></pre>\n    <p>כאן מודפס רק <code>warm</code>. גם <code>t &gt; 10</code> היה אמת, אבל אחרי שענף אחד רץ השרשרת נגמרת.</p>\n    <p>לעומת זאת, שני <code>if</code> נפרדים הם שתי שאלות נפרדות: כל אחד נבדק, ושניהם יכולים לרוץ. <code>if</code> בתוך <code>if</code> (קינון) נבדק רק אם התנאי החיצוני אמת.</p>\n    <h3>כיסוי כל המקרים</h3>\n    <p>מציירים את ציר הערכים ובודקים שכל ערך נופל בדיוק לענף אחד, ובמיוחד <b>ערכי הגבול</b>: אם המעבר הוא ב-10, בודקים 9, 10 ו-11.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: עוברים על התנאים לפי הסדר עם הערכים הנוכחיים, מבצעים את הענף הראשון שמתקיים, ומדלגים לסוף השרשרת. בשרשרת עם <code>else</code> רץ בדיוק ענף אחד.</div>\n    <div class=\"lesson-ex\">דוגמה: עבור \"קטן מ-10, 10 עד 99, 100 ומעלה\" כותבים <code>if n &lt; 10</code>, אחר כך <code>elif n &lt; 100</code>, ואחר כך <code>else</code>. ה-<code>elif</code> לא צריך לבדוק <code>n &gt;= 10</code>, כי אם הגענו אליו התנאי הראשון כבר נכשל.</div>\n    <div class=\"lesson-trap\">⚠️ סדר התנאים חשוב: אם <code>score &gt;= 60</code> בא לפני <code>score &gt;= 90</code>, הענף של 90 לא ירוץ אף פעם. וגבול שנכתב עם <code>&gt;</code> במקום <code>&gt;=</code> משאיר ערך אחד בלי ענף.</div>"
    },
    "questions": [
     {
      "id": "C02-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\nt = 25\nif t > 30:\n    print(\"hot\")\nelif t > 20:\n    print(\"warm\")\nelif t > 10:\n    print(\"mild\")\nelse:\n    print(\"cold\")\n```",
      "options": [
       {
        "id": "a",
        "value": "`mild`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">mild</code>"
       },
       {
        "id": "b",
        "value": "`hot`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">hot</code>"
       },
       {
        "id": "c",
        "value": "`warm`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">warm</code>"
       },
       {
        "id": "d",
        "value": "`warm`\n`mild`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">warm</code><br><code class=\"tok\" dir=\"ltr\">mild</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`t > 30` שקר, `t > 20` אמת, ולכן מודפס `warm` והשרשרת נגמרת. `t > 10` היה אמת גם הוא, אבל `elif` נבדק רק אם כל התנאים שלפניו נכשלו.",
      "recap": "בשרשרת elif רץ רק הענף הראשון שמתקיים.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>t = 25\nif t &gt; 30:\n    print(\"hot\")\nelif t &gt; 20:\n    print(\"warm\")\nelif t &gt; 10:\n    print(\"mild\")\nelse:\n    print(\"cold\")</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">t &gt; 30</code> שקר, <code class=\"tok\" dir=\"ltr\">t &gt; 20</code> אמת, ולכן מודפס <code class=\"tok\" dir=\"ltr\">warm</code> והשרשרת נגמרת. <code class=\"tok\" dir=\"ltr\">t &gt; 10</code> היה אמת גם הוא, אבל <code class=\"tok\" dir=\"ltr\">elif</code> נבדק רק אם כל התנאים שלפניו נכשלו.",
      "recapHtml": "בשרשרת elif רץ רק הענף הראשון שמתקיים."
     },
     {
      "id": "C02-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\nn = 12\nif n % 2 == 0:\n    print(\"even\")\nif n % 3 == 0:\n    print(\"three\")\nelif n % 4 == 0:\n    print(\"four\")\n```",
      "options": [
       {
        "id": "a",
        "value": "`even`\n`three`\n`four`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">even</code><br><code class=\"tok\" dir=\"ltr\">three</code><br><code class=\"tok\" dir=\"ltr\">four</code>"
       },
       {
        "id": "b",
        "value": "`even`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">even</code>"
       },
       {
        "id": "c",
        "value": "`even`\n`three`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">even</code><br><code class=\"tok\" dir=\"ltr\">three</code>"
       },
       {
        "id": "d",
        "value": "`three`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">three</code>"
       }
      ],
      "correctId": "c",
      "explanation": "ה-`if` הראשון עומד לבד ומדפיס `even`. ה-`if` השני פותח שרשרת חדשה: 12 מתחלק ב-3, ולכן מודפס `three` וה-`elif` מדלג, למרות ש-12 מתחלק גם ב-4.",
      "recap": "if נפרד נבדק תמיד; elif רק אם מה שלפניו נכשל.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>n = 12\nif n % 2 == 0:\n    print(\"even\")\nif n % 3 == 0:\n    print(\"three\")\nelif n % 4 == 0:\n    print(\"four\")</code></pre>",
      "explanationHtml": "ה-<code class=\"tok\" dir=\"ltr\">if</code> הראשון עומד לבד ומדפיס <code class=\"tok\" dir=\"ltr\">even</code>. ה-<code class=\"tok\" dir=\"ltr\">if</code> השני פותח שרשרת חדשה: 12 מתחלק ב-3, ולכן מודפס <code class=\"tok\" dir=\"ltr\">three</code> וה-<code class=\"tok\" dir=\"ltr\">elif</code> מדלג, למרות ש-12 מתחלק גם ב-4.",
      "recapHtml": "if נפרד נבדק תמיד; elif רק אם מה שלפניו נכשל."
     },
     {
      "id": "C02-Q3",
      "step": {
       "type": "numeric",
       "prompt": "מה יודפס?\n```python\nx = 7\ny = 0\nif x > 5:\n    y += 1\n    if x > 8:\n        y += 10\n    else:\n        y += 100\nelse:\n    y += 1000\nprint(y)\n```",
       "answer": 101,
       "tol": 0,
       "explain": "`x > 5` אמת, ולכן נכנסים: `y` נהיה 1. בפנים `x > 8` שקר, ולכן ה-`else` הפנימי מוסיף 100. ה-`else` החיצוני לא רץ. התוצאה 101.",
       "promptHtml": "מה יודפס?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = 7\ny = 0\nif x &gt; 5:\n    y += 1\n    if x &gt; 8:\n        y += 10\n    else:\n        y += 100\nelse:\n    y += 1000\nprint(y)</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">x &gt; 5</code> אמת, ולכן נכנסים: <code class=\"tok\" dir=\"ltr\">y</code> נהיה 1. בפנים <code class=\"tok\" dir=\"ltr\">x &gt; 8</code> שקר, ולכן ה-<code class=\"tok\" dir=\"ltr\">else</code> הפנימי מוסיף 100. ה-<code class=\"tok\" dir=\"ltr\">else</code> החיצוני לא רץ. התוצאה 101."
      },
      "recap": "if מקונן נבדק רק כשהתנאי החיצוני אמת.",
      "recapHtml": "if מקונן נבדק רק כשהתנאי החיצוני אמת."
     },
     {
      "id": "C02-Q4",
      "step": {
       "type": "choice",
       "prompt": "הקוד אמור להדפיס מילה אחת לכל מספר שלם `n` מ-0 ומעלה:\n```python\nif n < 10:\n    print(\"small\")\nelif n > 10 and n < 100:\n    print(\"medium\")\nelif n >= 100:\n    print(\"big\")\n```\nעבור איזה ערך של `n` הקוד **לא מדפיס כלום**?",
       "options": [
        {
         "id": "a",
         "value": "`100`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">100</code>"
        },
        {
         "id": "b",
         "value": "`99`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">99</code>"
        },
        {
         "id": "c",
         "value": "`9`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">9</code>"
        },
        {
         "id": "d",
         "value": "`10`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">10</code>"
        }
       ],
       "correctId": "d",
       "explain": "עבור 10: `n < 10` שקר, `n > 10` שקר, ו-`n >= 100` שקר. אף ענף לא רץ. 9 נופל ל-`small`, 99 ל-`medium` ו-100 ל-`big`. התיקון: `elif n < 100` (או `n >= 10`).",
       "promptHtml": "הקוד אמור להדפיס מילה אחת לכל מספר שלם <code class=\"tok\" dir=\"ltr\">n</code> מ-0 ומעלה:<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>if n &lt; 10:\n    print(\"small\")\nelif n &gt; 10 and n &lt; 100:\n    print(\"medium\")\nelif n &gt;= 100:\n    print(\"big\")</code></pre>עבור איזה ערך של <code class=\"tok\" dir=\"ltr\">n</code> הקוד <strong>לא מדפיס כלום</strong>?",
       "explainHtml": "עבור 10: <code class=\"tok\" dir=\"ltr\">n &lt; 10</code> שקר, <code class=\"tok\" dir=\"ltr\">n &gt; 10</code> שקר, ו-<code class=\"tok\" dir=\"ltr\">n &gt;= 100</code> שקר. אף ענף לא רץ. 9 נופל ל-<code class=\"tok\" dir=\"ltr\">small</code>, 99 ל-<code class=\"tok\" dir=\"ltr\">medium</code> ו-100 ל-<code class=\"tok\" dir=\"ltr\">big</code>. התיקון: <code class=\"tok\" dir=\"ltr\">elif n &lt; 100</code> (או <code class=\"tok\" dir=\"ltr\">n &gt;= 10</code>)."
      },
      "recap": "בודקים בדיוק את ערך הגבול: > מול >= משאיר חור.",
      "recapHtml": "בודקים בדיוק את ערך הגבול: &gt; מול &gt;= משאיר חור."
     },
     {
      "id": "C02-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\nx = -3\nif x:\n    print(\"A\")\nelif x < 0:\n    print(\"B\")\nelse:\n    print(\"C\")\n```",
      "options": [
       {
        "id": "a",
        "value": "`A`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">A</code>"
       },
       {
        "id": "b",
        "value": "`B`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">B</code>"
       },
       {
        "id": "c",
        "value": "`C`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">C</code>"
       },
       {
        "id": "d",
        "value": "`A`\n`B`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">A</code><br><code class=\"tok\" dir=\"ltr\">B</code>"
       }
      ],
      "correctId": "a",
      "explanation": "`-3` אינו אפס, ולכן הוא אמת והענף הראשון מדפיס `A`. השרשרת נגמרת שם, אז `elif x < 0` לא נבדק למרות שהוא נכון. רק `0` היה מגיע ל-`else`.",
      "recap": "כל מספר שאינו 0 הוא אמת, גם מספר שלילי.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = -3\nif x:\n    print(\"A\")\nelif x &lt; 0:\n    print(\"B\")\nelse:\n    print(\"C\")</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">-3</code> אינו אפס, ולכן הוא אמת והענף הראשון מדפיס <code class=\"tok\" dir=\"ltr\">A</code>. השרשרת נגמרת שם, אז <code class=\"tok\" dir=\"ltr\">elif x &lt; 0</code> לא נבדק למרות שהוא נכון. רק <code class=\"tok\" dir=\"ltr\">0</code> היה מגיע ל-<code class=\"tok\" dir=\"ltr\">else</code>.",
      "recapHtml": "כל מספר שאינו 0 הוא אמת, גם מספר שלילי."
     }
    ]
   },
   {
    "id": "C03",
    "order": 3,
    "icon": "🔁",
    "title": "while: טבלת מעקב",
    "goal": "אחרי השלב הזה אפשר לעקוב אחרי לולאת while בטבלה, לספור כמה פעמים הגוף רץ, ולחשב את ערכי המשתנים בסוף.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p><code>while תנאי:</code> מריץ את הגוף שוב ושוב כל עוד התנאי אמת. התנאי נבדק <b>בתחילת כל סיבוב</b>. כשהוא שקר, ממשיכים לשורה שאחרי הלולאה.</p>\n    <pre><code>i = 1\ns = 0\nwhile i &lt;= 3:\n    s += i\n    i += 1\nprint(s, i)</code></pre>\n    <p><b>טבלת מעקב:</b> עמודה לכל משתנה ועמודה לתנאי, ושורה לכל סיבוב.</p>\n    <table><thead><tr><th>i (לפני)</th><th>i &lt;= 3</th><th>s (אחרי)</th><th>i (אחרי)</th></tr></thead>\n    <tbody><tr><td>1</td><td>True</td><td>1</td><td>2</td></tr><tr><td>2</td><td>True</td><td>3</td><td>3</td></tr><tr><td>3</td><td>True</td><td>6</td><td>4</td></tr><tr><td>4</td><td>False</td><td colspan=\"2\">יוצאים</td></tr></tbody></table>\n    <p>הגוף רץ 3 פעמים והפלט הוא <code>6 4</code>. שימו לב ש-<code>i</code> בסוף הוא 4, הערך הראשון שבו התנאי נכשל.</p>\n    <p>כדי לספור סיבובים מוסיפים מונה: <code>count += 1</code> בתוך הגוף. <code>break</code> יוצא מהלולאה מיד, גם באמצע הגוף, ולכן <code>while True:</code> עם <code>if ...: break</code> היא לולאה שנעצרת בתוך הגוף.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: בודקים את התנאי עם הערכים הנוכחיים. אם הוא אמת, מבצעים את כל הגוף לפי הסדר ורושמים שורה חדשה. כשהוא שקר, יוצאים ומבצעים את מה שאחרי הלולאה.</div>\n    <div class=\"lesson-trap\">⚠️ התנאי לא נבדק באמצע הגוף. ערך שעובר את הגבול באמצע סיבוב עדיין מסיים את הסיבוב, וגם מודפס אם ההדפסה באה אחרי העדכון.</div>"
    },
    "questions": [
     {
      "id": "C03-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\ni = 1\ns = 0\nwhile i <= 4:\n    s += i\n    i += 1\nprint(s, i)\n```",
      "options": [
       {
        "id": "a",
        "value": "`6 4`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">6 4</code>"
       },
       {
        "id": "b",
        "value": "`15 5`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">15 5</code>"
       },
       {
        "id": "c",
        "value": "`10 5`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10 5</code>"
       },
       {
        "id": "d",
        "value": "`10 4`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10 4</code>"
       }
      ],
      "correctId": "c",
      "explanation": "הגוף רץ עבור `i` = 1, 2, 3, 4 ולכן `s` = 10. אחרי הסיבוב האחרון `i` נהיה 5, ורק אז התנאי נכשל. מי שבחר `10 4` שכח שהלולאה יוצאת רק אחרי שהמשתנה כבר עבר את הגבול.",
      "recap": "בסוף while המשתנה הוא הערך הראשון שבו התנאי נכשל.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>i = 1\ns = 0\nwhile i &lt;= 4:\n    s += i\n    i += 1\nprint(s, i)</code></pre>",
      "explanationHtml": "הגוף רץ עבור <code class=\"tok\" dir=\"ltr\">i</code> = 1, 2, 3, 4 ולכן <code class=\"tok\" dir=\"ltr\">s</code> = 10. אחרי הסיבוב האחרון <code class=\"tok\" dir=\"ltr\">i</code> נהיה 5, ורק אז התנאי נכשל. מי שבחר <code class=\"tok\" dir=\"ltr\">10 4</code> שכח שהלולאה יוצאת רק אחרי שהמשתנה כבר עבר את הגבול.",
      "recapHtml": "בסוף while המשתנה הוא הערך הראשון שבו התנאי נכשל."
     },
     {
      "id": "C03-Q2",
      "step": {
       "type": "numeric",
       "prompt": "כמה פעמים רץ גוף הלולאה? (זה מה שהקוד מדפיס)\n```python\nn = 50\ncount = 0\nwhile n > 1:\n    n = n // 2\n    count += 1\nprint(count)\n```",
       "answer": 5,
       "tol": 0,
       "explain": "`n` עובר 50, 25, 12, 6, 3, 1. כל חץ הוא סיבוב אחד: 5 סיבובים. כש-`n` הוא 1 התנאי `n > 1` שקר והלולאה נעצרת.",
       "promptHtml": "כמה פעמים רץ גוף הלולאה? (זה מה שהקוד מדפיס)<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>n = 50\ncount = 0\nwhile n &gt; 1:\n    n = n // 2\n    count += 1\nprint(count)</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">n</code> עובר 50, 25, 12, 6, 3, 1. כל חץ הוא סיבוב אחד: 5 סיבובים. כש-<code class=\"tok\" dir=\"ltr\">n</code> הוא 1 התנאי <code class=\"tok\" dir=\"ltr\">n &gt; 1</code> שקר והלולאה נעצרת."
      },
      "recap": "סופרים סיבובים לפי המעברים, לא לפי מספר הערכים.",
      "recapHtml": "סופרים סיבובים לפי המעברים, לא לפי מספר הערכים."
     },
     {
      "id": "C03-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\nx = 3\nwhile x < 20:\n    x = x * 2 + 1\n    print(x)\n```",
      "options": [
       {
        "id": "a",
        "value": "`7`\n`15`\n`31`\n`63`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7</code><br><code class=\"tok\" dir=\"ltr\">15</code><br><code class=\"tok\" dir=\"ltr\">31</code><br><code class=\"tok\" dir=\"ltr\">63</code>"
       },
       {
        "id": "b",
        "value": "`7`\n`15`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7</code><br><code class=\"tok\" dir=\"ltr\">15</code>"
       },
       {
        "id": "c",
        "value": "`7`\n`15`\n`31`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7</code><br><code class=\"tok\" dir=\"ltr\">15</code><br><code class=\"tok\" dir=\"ltr\">31</code>"
       },
       {
        "id": "d",
        "value": "`3`\n`7`\n`15`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3</code><br><code class=\"tok\" dir=\"ltr\">7</code><br><code class=\"tok\" dir=\"ltr\">15</code>"
       }
      ],
      "correctId": "c",
      "explanation": "בסיבוב השלישי `x` הוא 15, התנאי `15 < 20` אמת, ולכן `x` נהיה 31 **ומודפס**: ההדפסה באה אחרי העדכון. רק אז התנאי נכשל. 3 לא מודפס כי ההדפסה באה אחרי החישוב.",
      "recap": "ההדפסה אחרי העדכון מדפיסה גם את הערך שעבר את הגבול.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = 3\nwhile x &lt; 20:\n    x = x * 2 + 1\n    print(x)</code></pre>",
      "explanationHtml": "בסיבוב השלישי <code class=\"tok\" dir=\"ltr\">x</code> הוא 15, התנאי <code class=\"tok\" dir=\"ltr\">15 &lt; 20</code> אמת, ולכן <code class=\"tok\" dir=\"ltr\">x</code> נהיה 31 <strong>ומודפס</strong>: ההדפסה באה אחרי העדכון. רק אז התנאי נכשל. 3 לא מודפס כי ההדפסה באה אחרי החישוב.",
      "recapHtml": "ההדפסה אחרי העדכון מדפיסה גם את הערך שעבר את הגבול."
     },
     {
      "id": "C03-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\na = 1\nb = 10\nwhile a < b:\n    a = a * 2\n    b = b - 1\nprint(a, b)\n```",
      "options": [
       {
        "id": "a",
        "value": "`8 8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8 8</code>"
       },
       {
        "id": "b",
        "value": "`4 8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 8</code>"
       },
       {
        "id": "c",
        "value": "`16 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">16 6</code>"
       },
       {
        "id": "d",
        "value": "`8 7`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8 7</code>"
       }
      ],
      "correctId": "d",
      "explanation": "טבלת מעקב: (1, 10) ← (2, 9) ← (4, 8) ← (8, 7). עכשיו `8 < 7` שקר ויוצאים. אחרי שלושה סיבובים `a` הוא 8 ו-`b` הוא 7.",
      "recap": "מעדכנים את שני המשתנים בכל שורה של הטבלה ובודקים את התנאי מחדש.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = 1\nb = 10\nwhile a &lt; b:\n    a = a * 2\n    b = b - 1\nprint(a, b)</code></pre>",
      "explanationHtml": "טבלת מעקב: (1, 10) ← (2, 9) ← (4, 8) ← (8, 7). עכשיו <code class=\"tok\" dir=\"ltr\">8 &lt; 7</code> שקר ויוצאים. אחרי שלושה סיבובים <code class=\"tok\" dir=\"ltr\">a</code> הוא 8 ו-<code class=\"tok\" dir=\"ltr\">b</code> הוא 7.",
      "recapHtml": "מעדכנים את שני המשתנים בכל שורה של הטבלה ובודקים את התנאי מחדש."
     },
     {
      "id": "C03-Q5",
      "step": {
       "type": "numeric",
       "prompt": "מה יודפס?\n```python\nn = 1\nk = 0\nwhile True:\n    n = n * 3\n    k += 1\n    if n > 100:\n        break\nprint(k)\n```",
       "answer": 5,
       "tol": 0,
       "explain": "`n` עובר 3, 9, 27, 81, 243. רק אחרי הסיבוב החמישי `n > 100`, ו-`break` יוצא מיד. `k` נספר באותו סיבוב לפני הבדיקה, ולכן הוא 5.",
       "promptHtml": "מה יודפס?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>n = 1\nk = 0\nwhile True:\n    n = n * 3\n    k += 1\n    if n &gt; 100:\n        break\nprint(k)</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">n</code> עובר 3, 9, 27, 81, 243. רק אחרי הסיבוב החמישי <code class=\"tok\" dir=\"ltr\">n &gt; 100</code>, ו-<code class=\"tok\" dir=\"ltr\">break</code> יוצא מיד. <code class=\"tok\" dir=\"ltr\">k</code> נספר באותו סיבוב לפני הבדיקה, ולכן הוא 5."
      },
      "recap": "break יוצא מיד; מה שכבר בוצע בסיבוב נשאר.",
      "recapHtml": "break יוצא מיד; מה שכבר בוצע בסיבוב נשאר."
     }
    ]
   },
   {
    "id": "C04",
    "order": 4,
    "icon": "🛑",
    "title": "תנאי עצירה ולולאות אינסופיות",
    "goal": "אחרי השלב הזה אפשר לזהות לולאה שלא נעצרת, להסביר למה, ולבחור תנאי עצירה בטוח.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p>לולאת <code>while</code> נעצרת רק אם התנאי נהיה שקר בשלב כלשהו. לכן משהו בגוף חייב לקדם את המשתנה של התנאי <b>לכיוון</b> העצירה.</p>\n    <p>שלוש סיבות נפוצות ללולאה אינסופית:</p>\n    <ul>\n      <li><b>שוכחים לעדכן</b>: אין <code>i += 1</code>, או שכתוב <code>i + 1</code> בלי השמה.</li>\n      <li><b>עדכון מחוץ ללולאה</b>: שורת העדכון לא מוזחה, ולכן היא אחרי הלולאה ולא בתוכה.</li>\n      <li><b>קפיצה מעל המטרה</b>: התנאי <code>!=</code> מחכה לערך מדויק, והצעד מדלג עליו.</li>\n    </ul>\n    <pre><code>n = 7\nwhile n != 0:\n    n = n - 2      # 5, 3, 1, -1, -3, ... never 0</code></pre>\n    <p>עם <code>while n &gt; 0:</code> אותה לולאה נעצרת תמיד, ב-<code>0</code> או מיד מתחתיו (<code>-1</code>), לכל ערך התחלתי.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: שואלים שתי שאלות. (1) האם המשתנה משתנה בכל סיבוב? (2) האם הוא יכול לדלג מעל ערך העצירה? אם כן, מחליפים <code>!=</code> ב-<code>&lt;</code> או <code>&gt;</code>.</div>\n    <div class=\"lesson-ex\">דוגמה: <code>i = 0</code>, <code>while i &lt; 10: i += 3</code>. <code>i</code> עובר 3, 6, 9, 12: ארבעה סיבובים, ובסוף <code>i</code> הוא 12, לא 10.</div>\n    <div class=\"lesson-trap\">⚠️ הזחה היא חלק מהקוד: שורה שלא מוזחה מתחת ל-<code>while</code> אינה חלק מהגוף.</div>"
    },
    "questions": [
     {
      "id": "C04-Q1",
      "question": "הקוד הבא מקבל ערך התחלתי ל-`n`:\n```python\nwhile n != 0:\n    n = n - 2\nprint(\"done\")\n```\nעבור איזה ערך התחלתי הלולאה **לא נעצרת**?",
      "options": [
       {
        "id": "a",
        "value": "`7`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7</code>"
       },
       {
        "id": "b",
        "value": "`0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0</code>"
       },
       {
        "id": "c",
        "value": "`2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2</code>"
       },
       {
        "id": "d",
        "value": "`8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8</code>"
       }
      ],
      "correctId": "a",
      "explanation": "מ-7 הצעדים הם 5, 3, 1, -1, ... ו-`n` מדלג מעל 0, ולכן `n != 0` תמיד אמת. מ-8 ומ-2 מגיעים בדיוק ל-0, ועם 0 הלולאה לא רצה בכלל.",
      "recap": "!= עם צעד שמדלג מעל המטרה נותן לולאה אינסופית.",
      "questionHtml": "הקוד הבא מקבל ערך התחלתי ל-<code class=\"tok\" dir=\"ltr\">n</code>:<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>while n != 0:\n    n = n - 2\nprint(\"done\")</code></pre>עבור איזה ערך התחלתי הלולאה <strong>לא נעצרת</strong>?",
      "explanationHtml": "מ-7 הצעדים הם 5, 3, 1, -1, ... ו-<code class=\"tok\" dir=\"ltr\">n</code> מדלג מעל 0, ולכן <code class=\"tok\" dir=\"ltr\">n != 0</code> תמיד אמת. מ-8 ומ-2 מגיעים בדיוק ל-0, ועם 0 הלולאה לא רצה בכלל.",
      "recapHtml": "!= עם צעד שמדלג מעל המטרה נותן לולאה אינסופית."
     },
     {
      "id": "C04-Q2",
      "step": {
       "type": "findbug",
       "prompt": "הקוד אמור להדפיס את הסכום 1 + 2 + 3 + 4 + 5, אבל הוא לא נעצר. באיזו שורה הבאג?",
       "lines": [
        "i = 1",
        "total = 0",
        "while i <= 5:",
        "    total += i",
        "i += 1",
        "print(total)"
       ],
       "bugIndex": 4,
       "code": true,
       "explain": "השורה `i += 1` לא מוזחת, ולכן היא אחרי הלולאה ולא בתוכה. בתוך הלולאה `i` נשאר 1 לתמיד והתנאי תמיד אמת. מזיחים אותה פנימה.",
       "promptHtml": "הקוד אמור להדפיס את הסכום 1 + 2 + 3 + 4 + 5, אבל הוא לא נעצר. באיזו שורה הבאג?",
       "explainHtml": "השורה <code class=\"tok\" dir=\"ltr\">i += 1</code> לא מוזחת, ולכן היא אחרי הלולאה ולא בתוכה. בתוך הלולאה <code class=\"tok\" dir=\"ltr\">i</code> נשאר 1 לתמיד והתנאי תמיד אמת. מזיחים אותה פנימה.",
       "linesHtml": [
        "i = 1",
        "total = 0",
        "while i &lt;= 5:",
        "    total += i",
        "i += 1",
        "print(total)"
       ]
      },
      "recap": "שורת עדכון שלא מוזחת אינה חלק מגוף הלולאה.",
      "recapHtml": "שורת עדכון שלא מוזחת אינה חלק מגוף הלולאה."
     },
     {
      "id": "C04-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\ncount = 0\ni = 0\nwhile i < 10:\n    i += 3\n    count += 1\nprint(count, i)\n```",
      "options": [
       {
        "id": "a",
        "value": "`3 9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 9</code>"
       },
       {
        "id": "b",
        "value": "`4 12`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 12</code>"
       },
       {
        "id": "c",
        "value": "`3 12`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 12</code>"
       },
       {
        "id": "d",
        "value": "`4 9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 9</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`i` עובר 3, 6, 9, 12. כש-`i` הוא 9 התנאי `9 < 10` עדיין אמת, ולכן יש סיבוב רביעי ש-`i` נהיה בו 12. ארבעה סיבובים, ו-`i` עובר את 10.",
      "recap": "סופרים את הסיבוב שבו המשתנה עובר את הגבול.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>count = 0\ni = 0\nwhile i &lt; 10:\n    i += 3\n    count += 1\nprint(count, i)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">i</code> עובר 3, 6, 9, 12. כש-<code class=\"tok\" dir=\"ltr\">i</code> הוא 9 התנאי <code class=\"tok\" dir=\"ltr\">9 &lt; 10</code> עדיין אמת, ולכן יש סיבוב רביעי ש-<code class=\"tok\" dir=\"ltr\">i</code> נהיה בו 12. ארבעה סיבובים, ו-<code class=\"tok\" dir=\"ltr\">i</code> עובר את 10.",
      "recapHtml": "סופרים את הסיבוב שבו המשתנה עובר את הגבול."
     },
     {
      "id": "C04-Q4",
      "step": {
       "type": "choice",
       "prompt": "הלולאה צריכה להיעצר לכל ערך התחלתי שלם $n\\ge 1$:\n```python\nwhile n != 0:\n    n = n - 2\n```\nבאיזה תנאי מחליפים את `n != 0` כדי שהיא תיעצר **תמיד**?",
       "options": [
        {
         "id": "a",
         "value": "`n < 100`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">n &lt; 100</code>"
        },
        {
         "id": "b",
         "value": "`n != 1`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">n != 1</code>"
        },
        {
         "id": "c",
         "value": "`n != -1`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">n != -1</code>"
        },
        {
         "id": "d",
         "value": "`n > 0`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">n &gt; 0</code>"
        }
       ],
       "correctId": "d",
       "explain": "`n > 0` נכשל ברגע ש-`n` מגיע ל-0 או מדלג מתחתיו, לכל ערך התחלתי. `n != 1` נתקע על ערכים זוגיים (8, 6, 4, 2, 0, -2, ...), `n != -1` נתקע על ערכים זוגיים, ו-`n < 100` אמת מהרגע ש-`n` קטן מ-100 (ו-`n` רק יורד), ולכן הלולאה ממשיכה לרדת לנצח; עבור ערך התחלתי 100 ומעלה היא בכלל לא רצה, אבל זה לא מציל את שאר הערכים.",
       "promptHtml": "הלולאה צריכה להיעצר לכל ערך התחלתי שלם <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>≥</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">n\\ge 1</annotation></semantics></math></span>:<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>while n != 0:\n    n = n - 2</code></pre>באיזה תנאי מחליפים את <code class=\"tok\" dir=\"ltr\">n != 0</code> כדי שהיא תיעצר <strong>תמיד</strong>?",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">n &gt; 0</code> נכשל ברגע ש-<code class=\"tok\" dir=\"ltr\">n</code> מגיע ל-0 או מדלג מתחתיו, לכל ערך התחלתי. <code class=\"tok\" dir=\"ltr\">n != 1</code> נתקע על ערכים זוגיים (8, 6, 4, 2, 0, -2, ...), <code class=\"tok\" dir=\"ltr\">n != -1</code> נתקע על ערכים זוגיים, ו-<code class=\"tok\" dir=\"ltr\">n &lt; 100</code> אמת מהרגע ש-<code class=\"tok\" dir=\"ltr\">n</code> קטן מ-100 (ו-<code class=\"tok\" dir=\"ltr\">n</code> רק יורד), ולכן הלולאה ממשיכה לרדת לנצח; עבור ערך התחלתי 100 ומעלה היא בכלל לא רצה, אבל זה לא מציל את שאר הערכים."
      },
      "recap": "תנאי עצירה בטוח משתמש ב-< או >, לא ב-!=.",
      "recapHtml": "תנאי עצירה בטוח משתמש ב-&lt; או &gt;, לא ב-!=."
     },
     {
      "id": "C04-Q5",
      "step": {
       "type": "numeric",
       "prompt": "כמה סיבובים רצה הלולאה? (זה מה שהקוד מדפיס)\n```python\ni = 1\ncount = 0\nwhile i < 100:\n    i = i * 2\n    count += 1\nprint(count)\n```",
       "answer": 7,
       "tol": 0,
       "explain": "`i` עובר 2, 4, 8, 16, 32, 64, 128. שבעה סיבובים. כש-`i` הוא 64 התנאי עדיין אמת, ורק 128 עוצר את הלולאה.",
       "promptHtml": "כמה סיבובים רצה הלולאה? (זה מה שהקוד מדפיס)<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>i = 1\ncount = 0\nwhile i &lt; 100:\n    i = i * 2\n    count += 1\nprint(count)</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">i</code> עובר 2, 4, 8, 16, 32, 64, 128. שבעה סיבובים. כש-<code class=\"tok\" dir=\"ltr\">i</code> הוא 64 התנאי עדיין אמת, ורק 128 עוצר את הלולאה."
      },
      "recap": "הכפלה ב-2 עד 100 לוקחת 7 סיבובים (2 בחזקת 7 הוא 128).",
      "recapHtml": "הכפלה ב-2 עד 100 לוקחת 7 סיבובים (2 בחזקת 7 הוא 128)."
     }
    ]
   },
   {
    "id": "C05",
    "order": 5,
    "icon": "🔢",
    "title": "לולאות על ספרות",
    "goal": "אחרי השלב הזה אפשר לפרק מספר לספרות בלולאה, לסכם ולספור ספרות, ולהפוך מספר.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p>שתי פעולות מפרקות מספר שלם לספרות:</p>\n    <ul>\n      <li><code>n % 10</code> היא <b>הספרה האחרונה</b>: <code>472 % 10</code> הוא 2.</li>\n      <li><code>n // 10</code> <b>מוחקת</b> את הספרה האחרונה: <code>472 // 10</code> הוא 47.</li>\n    </ul>\n    <p>הלולאה הרגילה רצה <code>while n &gt; 0</code>: בכל סיבוב לוקחים את <code>n % 10</code> ואז <code>n //= 10</code>. כשלא נשארו ספרות <code>n</code> הוא 0 והלולאה נעצרת. הספרות יוצאות <b>מהסוף להתחלה</b>.</p>\n    <p>שלוש תבניות: סכום (<code>s += n % 10</code>), ספירה (<code>count += 1</code>), והיפוך (<code>r = r * 10 + n % 10</code>: מזיזים את מה שנבנה מקום אחד שמאלה ומוסיפים את הספרה).</p>\n    <pre><code>n = 472\nr = 0\nwhile n &gt; 0:\n    r = r * 10 + n % 10\n    n //= 10\nprint(r)    # 274</code></pre>\n    <div class=\"lesson-rule\">🔑 מתכון: בטבלת מעקב רושמים בכל סיבוב את <code>n % 10</code>, את המשתנה שנבנה, ואת <code>n</code> החדש, עד ש-<code>n</code> הוא 0.</div>\n    <div class=\"lesson-ex\">דוגמה (היפוך 472): r = 2, n = 47 ← r = 27, n = 4 ← r = 274, n = 0. שלושה סיבובים, אחד לכל ספרה.</div>\n    <div class=\"lesson-trap\">⚠️ עבור <code>n = 0</code> הלולאה לא רצה בכלל, למרות שלמספר 0 יש ספרה אחת. ואחרי הלולאה <code>n</code> הוא 0: אם צריך את המספר המקורי, שומרים עותק לפני.</div>"
    },
    "questions": [
     {
      "id": "C05-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\nprint(4827 % 10, 4827 // 10, 4827 // 100 % 10)\n```",
      "options": [
       {
        "id": "a",
        "value": "`4 482 8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 482 8</code>"
       },
       {
        "id": "b",
        "value": "`7 48.27 8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7 48.27 8</code>"
       },
       {
        "id": "c",
        "value": "`7 482 2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7 482 2</code>"
       },
       {
        "id": "d",
        "value": "`7 482 8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7 482 8</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`% 10` נותן את הספרה האחרונה (7), `// 10` מוחק אותה (482), ו-`// 100 % 10` מוחק שתי ספרות ולוקח את האחרונה שנשארה: 48, ואז 8, ספרת המאות. `//` הוא חילוק שלם ולכן אין נקודה עשרונית.",
      "recap": "n // 100 % 10 היא ספרת המאות.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(4827 % 10, 4827 // 10, 4827 // 100 % 10)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">% 10</code> נותן את הספרה האחרונה (7), <code class=\"tok\" dir=\"ltr\">// 10</code> מוחק אותה (482), ו-<code class=\"tok\" dir=\"ltr\">// 100 % 10</code> מוחק שתי ספרות ולוקח את האחרונה שנשארה: 48, ואז 8, ספרת המאות. <code class=\"tok\" dir=\"ltr\">//</code> הוא חילוק שלם ולכן אין נקודה עשרונית.",
      "recapHtml": "n // 100 % 10 היא ספרת המאות."
     },
     {
      "id": "C05-Q2",
      "step": {
       "type": "numeric",
       "prompt": "מה יודפס?\n```python\nn = 90817\ns = 0\nwhile n > 0:\n    s += n % 10\n    n //= 10\nprint(s)\n```",
       "answer": 25,
       "tol": 0,
       "explain": "הספרות יוצאות 7, 1, 8, 0, 9 והסכום 25. הספרה 0 באמצע לא עוצרת את הלולאה, כי התנאי בודק את `n` (908), לא את הספרה.",
       "promptHtml": "מה יודפס?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>n = 90817\ns = 0\nwhile n &gt; 0:\n    s += n % 10\n    n //= 10\nprint(s)</code></pre>",
       "explainHtml": "הספרות יוצאות 7, 1, 8, 0, 9 והסכום 25. הספרה 0 באמצע לא עוצרת את הלולאה, כי התנאי בודק את <code class=\"tok\" dir=\"ltr\">n</code> (908), לא את הספרה."
      },
      "recap": "התנאי n > 0 בודק את המספר שנשאר, לא את הספרה.",
      "recapHtml": "התנאי n &gt; 0 בודק את המספר שנשאר, לא את הספרה."
     },
     {
      "id": "C05-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\nn = 0\ncount = 0\nwhile n > 0:\n    count += 1\n    n //= 10\nprint(count)\n```",
      "options": [
       {
        "id": "a",
        "value": "`1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1</code>"
       },
       {
        "id": "b",
        "value": "הלולאה לא נעצרת",
        "type": "text",
        "html": "הלולאה לא נעצרת"
       },
       {
        "id": "c",
        "value": "`0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0</code>"
       },
       {
        "id": "d",
        "value": "שגיאה: `ZeroDivisionError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">ZeroDivisionError</code>"
       }
      ],
      "correctId": "c",
      "explanation": "התנאי `0 > 0` שקר כבר בהתחלה, ולכן הגוף לא רץ ו-`count` נשאר 0, למרות שלמספר 0 יש ספרה אחת. זה מקרה הקצה שפונקציית ספירת ספרות צריכה לטפל בו בנפרד. אין חילוק באפס: `// 10` מחלק ב-10.",
      "recap": "עבור n = 0 לולאת ספרות לא רצה בכלל.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>n = 0\ncount = 0\nwhile n &gt; 0:\n    count += 1\n    n //= 10\nprint(count)</code></pre>",
      "explanationHtml": "התנאי <code class=\"tok\" dir=\"ltr\">0 &gt; 0</code> שקר כבר בהתחלה, ולכן הגוף לא רץ ו-<code class=\"tok\" dir=\"ltr\">count</code> נשאר 0, למרות שלמספר 0 יש ספרה אחת. זה מקרה הקצה שפונקציית ספירת ספרות צריכה לטפל בו בנפרד. אין חילוק באפס: <code class=\"tok\" dir=\"ltr\">// 10</code> מחלק ב-10.",
      "recapHtml": "עבור n = 0 לולאת ספרות לא רצה בכלל."
     },
     {
      "id": "C05-Q4",
      "step": {
       "type": "fillblank",
       "prompt": "השלימו את השורה כך שבסוף `r` יהיה 4321 (המספר ההפוך).",
       "lines": [
        "n = 1234",
        "r = 0",
        "while n > 0:",
        "___",
        "    n //= 10"
       ],
       "blankIndex": 3,
       "options": [
        {
         "id": "a",
         "value": "    r = n % 10",
         "type": "text",
         "html": "    r = n % 10"
        },
        {
         "id": "b",
         "value": "    r = r * 10 + n % 10",
         "type": "text",
         "html": "    r = r * 10 + n % 10"
        },
        {
         "id": "c",
         "value": "    r = r * 10 + n // 10",
         "type": "text",
         "html": "    r = r * 10 + n // 10"
        },
        {
         "id": "d",
         "value": "    r = r + n % 10 * 10",
         "type": "text",
         "html": "    r = r + n % 10 * 10"
        }
       ],
       "correctId": "b",
       "code": true,
       "explain": "כפל ב-10 מזיז את מה שנבנה מקום אחד שמאלה, ו-`n % 10` מוסיף את הספרה הבאה. `r = n % 10` דורס ומשאיר רק ספרה אחת, `n // 10` הוא המספר בלי הספרה ולא הספרה, ו-`r + n % 10 * 10` לא מזיז את `r`.",
       "promptHtml": "השלימו את השורה כך שבסוף <code class=\"tok\" dir=\"ltr\">r</code> יהיה 4321 (המספר ההפוך).",
       "explainHtml": "כפל ב-10 מזיז את מה שנבנה מקום אחד שמאלה, ו-<code class=\"tok\" dir=\"ltr\">n % 10</code> מוסיף את הספרה הבאה. <code class=\"tok\" dir=\"ltr\">r = n % 10</code> דורס ומשאיר רק ספרה אחת, <code class=\"tok\" dir=\"ltr\">n // 10</code> הוא המספר בלי הספרה ולא הספרה, ו-<code class=\"tok\" dir=\"ltr\">r + n % 10 * 10</code> לא מזיז את <code class=\"tok\" dir=\"ltr\">r</code>.",
       "linesHtml": [
        "n = 1234",
        "r = 0",
        "while n &gt; 0:",
        "___",
        "    n //= 10"
       ]
      },
      "recap": "היפוך: r = r * 10 + n % 10.",
      "recapHtml": "היפוך: r = r * 10 + n % 10."
     },
     {
      "id": "C05-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\nn = 3917\nbest = 0\nwhile n > 0:\n    d = n % 10\n    if d > best:\n        best = d\n    n //= 10\nprint(best, n)\n```",
      "options": [
       {
        "id": "a",
        "value": "`9 3917`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">9 3917</code>"
       },
       {
        "id": "b",
        "value": "`3 0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 0</code>"
       },
       {
        "id": "c",
        "value": "`9 0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">9 0</code>"
       },
       {
        "id": "d",
        "value": "`7 0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7 0</code>"
       }
      ],
      "correctId": "c",
      "explanation": "הספרות נבדקות 7, 1, 9, 3, ו-`best` נהיה 9. בסוף `n` הוא 0 כי הלולאה מחקה את כל הספרות; המספר המקורי לא נשמר. 7 הוא רק הספרה הראשונה שנבדקה, ו-3 האחרונה.",
      "recap": "אחרי לולאת ספרות n הוא 0.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>n = 3917\nbest = 0\nwhile n &gt; 0:\n    d = n % 10\n    if d &gt; best:\n        best = d\n    n //= 10\nprint(best, n)</code></pre>",
      "explanationHtml": "הספרות נבדקות 7, 1, 9, 3, ו-<code class=\"tok\" dir=\"ltr\">best</code> נהיה 9. בסוף <code class=\"tok\" dir=\"ltr\">n</code> הוא 0 כי הלולאה מחקה את כל הספרות; המספר המקורי לא נשמר. 7 הוא רק הספרה הראשונה שנבדקה, ו-3 האחרונה.",
      "recapHtml": "אחרי לולאת ספרות n הוא 0."
     }
    ]
   },
   {
    "id": "C06",
    "order": 6,
    "icon": "🔤",
    "title": "for, range ומחרוזות",
    "goal": "אחרי השלב הזה אפשר לפרוש range (גם עם צעד שלילי), לספור את אורכו, לעבור על מחרוזת בלולאה ולחשב חיתוכים.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p><code>for x in ...:</code> מריץ את הגוף פעם אחת לכל איבר. <code>range</code> מייצר מספרים:</p>\n    <ul>\n      <li><code>range(5)</code>: 0, 1, 2, 3, 4. <code>range(2, 6)</code>: 2, 3, 4, 5. <b>הסוף לא כלול</b>.</li>\n      <li><code>range(a, b, k)</code>: מתחילים ב-<code>a</code> וקופצים ב-<code>k</code> כל עוד לא הגענו ל-<code>b</code>. <code>range(2, 11, 3)</code>: 2, 5, 8.</li>\n      <li>צעד שלילי סופר אחורה, וצריך <code>a &gt; b</code>: <code>range(5, 0, -2)</code>: 5, 3, 1. אם הכיוון לא מתאים, ה-range <b>ריק</b>: <code>range(4, 1)</code>.</li>\n      <li><code>len(range(...))</code> הוא מספר האיברים. לסדרה עד 0 כולל כותבים <code>range(n - 1, -1, -1)</code>.</li>\n    </ul>\n    <h3>מחרוזות</h3>\n    <p><code>for ch in s</code> עובר על התווים. <code>s[i]</code> הוא התו באינדקס <code>i</code> (מתחילים מ-0), ו-<code>s[-1]</code> הוא האחרון. חיתוך <code>s[a:b]</code> נותן את התווים מ-<code>a</code> עד לפני <code>b</code>; <code>s[a:b:k]</code> עם צעד; <code>s[::-1]</code> הפוכה. חיתוך שחורג מהגבולות לא זורק שגיאה, ורק <code>s[i]</code> מחוץ לטווח זורק <code>IndexError</code>.</p>\n    <pre><code>s = \"abc\"\nr = \"\"\nfor ch in s:\n    r = ch + r\nprint(r)    # cba</code></pre>\n    <div class=\"lesson-rule\">🔑 מתכון ל-range: כותבים את האיבר הראשון, מוסיפים את הצעד שוב ושוב, ועוצרים <b>לפני</b> שמגיעים לסוף או עוברים אותו.</div>\n    <div class=\"lesson-ex\">דוגמה: <code>s = \"python\"</code>. <code>s[1:4]</code> הוא <code>yth</code>, <code>s[-2:]</code> הוא <code>on</code>, <code>s[::2]</code> הוא <code>pto</code>.</div>\n    <div class=\"lesson-trap\">⚠️ <code>ch + r</code> מוסיף את התו <b>לפני</b> מה שנבנה (הופך), ו-<code>r + ch</code> מוסיף אחריו (מעתיק).</div>"
    },
    "questions": [
     {
      "id": "C06-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\nfor i in range(1, 12, 4):\n    print(i, end=\" \")\n```",
      "options": [
       {
        "id": "a",
        "value": "`1 5 9 13`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1 5 9 13</code>"
       },
       {
        "id": "b",
        "value": "`4 8 12`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 8 12</code>"
       },
       {
        "id": "c",
        "value": "`1 5 9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1 5 9</code>"
       },
       {
        "id": "d",
        "value": "`1 4 8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1 4 8</code>"
       }
      ],
      "correctId": "c",
      "explanation": "מתחילים ב-1 וקופצים ב-4: 1, 5, 9. האיבר הבא, 13, כבר עובר את 12 ולכן לא נכלל. ההתחלה כלולה תמיד, ולא מתחילים מהצעד.",
      "recap": "range(a, b, k) מתחיל ב-a ועוצר לפני b.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>for i in range(1, 12, 4):\n    print(i, end=\" \")</code></pre>",
      "explanationHtml": "מתחילים ב-1 וקופצים ב-4: 1, 5, 9. האיבר הבא, 13, כבר עובר את 12 ולכן לא נכלל. ההתחלה כלולה תמיד, ולא מתחילים מהצעד.",
      "recapHtml": "range(a, b, k) מתחיל ב-a ועוצר לפני b."
     },
     {
      "id": "C06-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\nfor i in range(8, 0, -3):\n    print(i, end=\" \")\n```",
      "options": [
       {
        "id": "a",
        "value": "(אין פלט)",
        "type": "text",
        "html": "(אין פלט)"
       },
       {
        "id": "b",
        "value": "`8 5 2 -1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8 5 2 -1</code>"
       },
       {
        "id": "c",
        "value": "`8 5 2 0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8 5 2 0</code>"
       },
       {
        "id": "d",
        "value": "`8 5 2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8 5 2</code>"
       }
      ],
      "correctId": "d",
      "explanation": "צעד שלילי סופר אחורה: 8, 5, 2. האיבר הבא הוא -1, והוא כבר מעבר ל-0, אז עוצרים. 0 לא נכלל כי הוא הסוף. ה-range אינו ריק כי ההתחלה גדולה מהסוף, כנדרש בצעד שלילי.",
      "recap": "בצעד שלילי סופרים אחורה ועוצרים לפני הסוף.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>for i in range(8, 0, -3):\n    print(i, end=\" \")</code></pre>",
      "explanationHtml": "צעד שלילי סופר אחורה: 8, 5, 2. האיבר הבא הוא -1, והוא כבר מעבר ל-0, אז עוצרים. 0 לא נכלל כי הוא הסוף. ה-range אינו ריק כי ההתחלה גדולה מהסוף, כנדרש בצעד שלילי.",
      "recapHtml": "בצעד שלילי סופרים אחורה ועוצרים לפני הסוף."
     },
     {
      "id": "C06-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\nprint(len(range(5)), len(range(2, 9, 2)), len(range(4, 1)))\n```",
      "options": [
       {
        "id": "a",
        "value": "`4 4 0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 4 0</code>"
       },
       {
        "id": "b",
        "value": "`5 4 0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 4 0</code>"
       },
       {
        "id": "c",
        "value": "`5 4 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 4 3</code>"
       },
       {
        "id": "d",
        "value": "`5 3 0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 3 0</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`range(5)` הוא 0 עד 4: חמישה איברים. `range(2, 9, 2)` הוא 2, 4, 6, 8: ארבעה. `range(4, 1)` ריק, כי הצעד הוא +1 וההתחלה כבר אחרי הסוף.",
      "recap": "range שהכיוון שלו לא מתאים לצעד הוא ריק.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(len(range(5)), len(range(2, 9, 2)), len(range(4, 1)))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">range(5)</code> הוא 0 עד 4: חמישה איברים. <code class=\"tok\" dir=\"ltr\">range(2, 9, 2)</code> הוא 2, 4, 6, 8: ארבעה. <code class=\"tok\" dir=\"ltr\">range(4, 1)</code> ריק, כי הצעד הוא +1 וההתחלה כבר אחרי הסוף.",
      "recapHtml": "range שהכיוון שלו לא מתאים לצעד הוא ריק."
     },
     {
      "id": "C06-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\ns = \"loops\"\nprint(s[1:3], s[-2:], s[::-1])\n```",
      "options": [
       {
        "id": "a",
        "value": "`loo ps spool`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">loo ps spool</code>"
       },
       {
        "id": "b",
        "value": "`oop ps spool`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">oop ps spool</code>"
       },
       {
        "id": "c",
        "value": "`oo ps sool`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">oo ps sool</code>"
       },
       {
        "id": "d",
        "value": "`oo ps spool`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">oo ps spool</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`s[1:3]` הוא האינדקסים 1 ו-2: `oo` (3 לא כלול). `s[-2:]` הוא שני התווים האחרונים: `ps`. `s[::-1]` הופך את כל המחרוזת: `spool`.",
      "recap": "s[a:b] כולל את a ולא את b.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>s = \"loops\"\nprint(s[1:3], s[-2:], s[::-1])</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">s[1:3]</code> הוא האינדקסים 1 ו-2: <code class=\"tok\" dir=\"ltr\">oo</code> (3 לא כלול). <code class=\"tok\" dir=\"ltr\">s[-2:]</code> הוא שני התווים האחרונים: <code class=\"tok\" dir=\"ltr\">ps</code>. <code class=\"tok\" dir=\"ltr\">s[::-1]</code> הופך את כל המחרוזת: <code class=\"tok\" dir=\"ltr\">spool</code>.",
      "recapHtml": "s[a:b] כולל את a ולא את b."
     },
     {
      "id": "C06-Q5",
      "step": {
       "type": "numeric",
       "prompt": "מה יודפס?\n```python\ns = \"mississippi\"\ncount = 0\nfor ch in s:\n    if ch == \"s\" or ch == \"p\":\n        count += 1\nprint(count)\n```",
       "answer": 6,
       "tol": 0,
       "explain": "במילה ארבעה `s` ושני `p`, ולכן 6. הלולאה עוברת על כל אחד מ-11 התווים ובודקת כל אחד בנפרד.",
       "promptHtml": "מה יודפס?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>s = \"mississippi\"\ncount = 0\nfor ch in s:\n    if ch == \"s\" or ch == \"p\":\n        count += 1\nprint(count)</code></pre>",
       "explainHtml": "במילה ארבעה <code class=\"tok\" dir=\"ltr\">s</code> ושני <code class=\"tok\" dir=\"ltr\">p</code>, ולכן 6. הלולאה עוברת על כל אחד מ-11 התווים ובודקת כל אחד בנפרד."
      },
      "recap": "for ch in s עובר על כל תו, גם על חזרות.",
      "recapHtml": "for ch in s עובר על כל תו, גם על חזרות."
     },
     {
      "id": "C06-Q6",
      "question": "מה ידפיס הקוד הבא?\n```python\ns = \"abcd\"\nr = \"\"\nfor i in range(len(s) - 1, -1, -2):\n    r = r + s[i]\nprint(r)\n```",
      "options": [
       {
        "id": "a",
        "value": "`bd`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">bd</code>"
       },
       {
        "id": "b",
        "value": "`ca`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">ca</code>"
       },
       {
        "id": "c",
        "value": "`db`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">db</code>"
       },
       {
        "id": "d",
        "value": "`dcba`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">dcba</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`range(3, -1, -2)` נותן 3, 1. `s[3]` הוא `d` ו-`s[1]` הוא `b`, ו-`r + s[i]` מוסיף בסוף: `db`. `ca` הוא האינדקסים 2, 0, ו-`bd` היה יוצא עם `s[i] + r`.",
      "recap": "מפרשים את ה-range קודם, ואז את סדר ההוספה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>s = \"abcd\"\nr = \"\"\nfor i in range(len(s) - 1, -1, -2):\n    r = r + s[i]\nprint(r)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">range(3, -1, -2)</code> נותן 3, 1. <code class=\"tok\" dir=\"ltr\">s[3]</code> הוא <code class=\"tok\" dir=\"ltr\">d</code> ו-<code class=\"tok\" dir=\"ltr\">s[1]</code> הוא <code class=\"tok\" dir=\"ltr\">b</code>, ו-<code class=\"tok\" dir=\"ltr\">r + s[i]</code> מוסיף בסוף: <code class=\"tok\" dir=\"ltr\">db</code>. <code class=\"tok\" dir=\"ltr\">ca</code> הוא האינדקסים 2, 0, ו-<code class=\"tok\" dir=\"ltr\">bd</code> היה יוצא עם <code class=\"tok\" dir=\"ltr\">s[i] + r</code>.",
      "recapHtml": "מפרשים את ה-range קודם, ואז את סדר ההוספה."
     }
    ]
   },
   {
    "id": "C07",
    "order": 7,
    "icon": "🧭",
    "title": "שמורות, מקרי קצה וחלון מחליק",
    "goal": "אחרי השלב הזה אפשר לנסח מה לולאה מבטיחה בכל סיבוב, לבדוק מקרי קצה, ולכתוב ולתקן לולאת חלון מחליק.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "    <p><b>שמורה</b> היא טענה שנכונה <b>בתחילת כל סיבוב</b>. היא מסבירה מה הלולאה מחשבת: אם היא נכונה בהתחלה, וכל סיבוב שומר עליה, היא נכונה גם בסוף.</p>\n    <pre><code>s = \"31415\"\ntotal = 0\nfor i in range(len(s)):\n    total += int(s[i])\nprint(total)    # 14</code></pre>\n    <p>השמורה: בתחילת הסיבוב עם <code>i</code>, <code>total</code> הוא סכום הספרות של <code>s[:i]</code>. בהתחלה <code>s[:0]</code> ריק והסכום 0, וכל סיבוב מוסיף בדיוק את <code>s[i]</code>.</p>\n    <p><b>מקרי קצה</b> לבדיקה: מחרוזת ריקה, תו אחד, הכול זהה, התשובה בהתחלה, התשובה בסוף. לולאה על <code>range(1, len(s))</code> לא רצה בכלל כשיש תו אחד.</p>\n    <p><b>לולאות מקוננות:</b> הלולאה הפנימית רצה מההתחלה בכל סיבוב של החיצונית. סופרים כמה פעמים רצה הפנימית בכל סיבוב, ומחברים.</p>\n    <h3>חלון מחליק</h3>\n    <p>מחפשים למשל את הסכום הגדול ביותר של <code>k</code> ספרות סמוכות. יש <code>len(s) - k + 1</code> חלונות, והחלון ה-<code>i</code> הוא <code>s[i:i + k]</code>. במקום לחשב כל חלון מחדש <b>מזיזים</b> אותו: ספרה <code>s[i]</code> נכנסת וספרה <code>s[i - k]</code> יוצאת.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: מספר החלונות הוא <code>len(s) - k + 1</code>, ולכן הלולאה היא <code>for i in range(len(s) - k + 1)</code>. בודקים את החלון הראשון ואת האחרון.</div>\n    <div class=\"lesson-ex\">דוגמה: <code>\"3172\"</code> עם <code>k = 2</code>: שלושה חלונות, <code>31</code>, <code>17</code>, <code>72</code>, עם סכומים 4, 8, 9.</div>\n    <div class=\"lesson-trap\">⚠️ <code>range(len(s) - k)</code> בלי <code>+ 1</code> מפספס את החלון האחרון, ונותן תשובה שגויה רק כשהתשובה נמצאת בסוף.</div>"
    },
    "questions": [
     {
      "id": "C07-Q1",
      "step": {
       "type": "choice",
       "prompt": "בקוד הבא, איזו טענה נכונה **בתחילת כל סיבוב** (לפני ההוספה)?\n```python\ns = \"2718\"\ntotal = 0\nfor i in range(len(s)):\n    total += int(s[i])\n```",
       "options": [
        {
         "id": "a",
         "value": "`total` שווה ל-`int(s[i])`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">total</code> שווה ל-<code class=\"tok\" dir=\"ltr\">int(s[i])</code>"
        },
        {
         "id": "b",
         "value": "`total` הוא סכום כל הספרות של `s`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">total</code> הוא סכום כל הספרות של <code class=\"tok\" dir=\"ltr\">s</code>"
        },
        {
         "id": "c",
         "value": "`total` הוא סכום הספרות של `s[:i + 1]`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">total</code> הוא סכום הספרות של <code class=\"tok\" dir=\"ltr\">s[:i + 1]</code>"
        },
        {
         "id": "d",
         "value": "`total` הוא סכום הספרות של `s[:i]`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">total</code> הוא סכום הספרות של <code class=\"tok\" dir=\"ltr\">s[:i]</code>"
        }
       ],
       "correctId": "d",
       "explain": "בתחילת הסיבוב עם `i` נוספו כבר בדיוק הספרות באינדקסים 0 עד `i - 1`, כלומר `s[:i]`. `s[:i + 1]` נכון רק **אחרי** ההוספה, וסכום כל הספרות מתקבל רק בסוף.",
       "promptHtml": "בקוד הבא, איזו טענה נכונה <strong>בתחילת כל סיבוב</strong> (לפני ההוספה)?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>s = \"2718\"\ntotal = 0\nfor i in range(len(s)):\n    total += int(s[i])</code></pre>",
       "explainHtml": "בתחילת הסיבוב עם <code class=\"tok\" dir=\"ltr\">i</code> נוספו כבר בדיוק הספרות באינדקסים 0 עד <code class=\"tok\" dir=\"ltr\">i - 1</code>, כלומר <code class=\"tok\" dir=\"ltr\">s[:i]</code>. <code class=\"tok\" dir=\"ltr\">s[:i + 1]</code> נכון רק <strong>אחרי</strong> ההוספה, וסכום כל הספרות מתקבל רק בסוף."
      },
      "recap": "שמורה מתארת את המצב בתחילת הסיבוב, לפני העדכון.",
      "recapHtml": "שמורה מתארת את המצב בתחילת הסיבוב, לפני העדכון."
     },
     {
      "id": "C07-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\ncount = 0\nfor i in range(5):\n    for j in range(i + 1, 5):\n        count += 1\nprint(count)\n```",
      "options": [
       {
        "id": "a",
        "value": "`15`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">15</code>"
       },
       {
        "id": "b",
        "value": "`20`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">20</code>"
       },
       {
        "id": "c",
        "value": "`25`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">25</code>"
       },
       {
        "id": "d",
        "value": "`10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10</code>"
       }
      ],
      "correctId": "d",
      "explanation": "עבור `i` = 0, 1, 2, 3, 4 הלולאה הפנימית רצה 4, 3, 2, 1, 0 פעמים, וביחד 10. 25 היה נכון אילו הפנימית רצה תמיד 5 פעמים, ו-15 אילו התחילה ב-`i` ולא ב-`i + 1`.",
      "recap": "בלולאה מקוננת סופרים את הפנימית בכל סיבוב ומחברים.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>count = 0\nfor i in range(5):\n    for j in range(i + 1, 5):\n        count += 1\nprint(count)</code></pre>",
      "explanationHtml": "עבור <code class=\"tok\" dir=\"ltr\">i</code> = 0, 1, 2, 3, 4 הלולאה הפנימית רצה 4, 3, 2, 1, 0 פעמים, וביחד 10. 25 היה נכון אילו הפנימית רצה תמיד 5 פעמים, ו-15 אילו התחילה ב-<code class=\"tok\" dir=\"ltr\">i</code> ולא ב-<code class=\"tok\" dir=\"ltr\">i + 1</code>.",
      "recapHtml": "בלולאה מקוננת סופרים את הפנימית בכל סיבוב ומחברים."
     },
     {
      "id": "C07-Q3",
      "step": {
       "type": "fillblank",
       "prompt": "הקוד סופר כמה פעמים מופיע `\"ab\"` במחרוזת. השלימו את שורת הלולאה כך שכל החלונות ייבדקו.",
       "lines": [
        "s = \"abcab\"",
        "k = 2",
        "count = 0",
        "___",
        "    if s[i:i + k] == \"ab\":",
        "        count += 1"
       ],
       "blankIndex": 3,
       "options": [
        {
         "id": "a",
         "value": "for i in range(len(s) - k):",
         "type": "text",
         "html": "for i in range(len(s) - k):"
        },
        {
         "id": "b",
         "value": "for i in range(k, len(s)):",
         "type": "text",
         "html": "for i in range(k, len(s)):"
        },
        {
         "id": "c",
         "value": "for i in range(1, len(s) - k + 1):",
         "type": "text",
         "html": "for i in range(1, len(s) - k + 1):"
        },
        {
         "id": "d",
         "value": "for i in range(len(s) - k + 1):",
         "type": "text",
         "html": "for i in range(len(s) - k + 1):"
        }
       ],
       "correctId": "d",
       "code": true,
       "explain": "יש `5 - 2 + 1 = 4` חלונות, באינדקסים 0 עד 3, וה-`ab` השני מתחיל באינדקס 3. בלי `+ 1` החלון האחרון נופל, מ-1 מפספסים את הראשון, ו-`range(k, len(s))` מתחיל מאוחר מדי.",
       "promptHtml": "הקוד סופר כמה פעמים מופיע <code class=\"tok\" dir=\"ltr\">\"ab\"</code> במחרוזת. השלימו את שורת הלולאה כך שכל החלונות ייבדקו.",
       "explainHtml": "יש <code class=\"tok\" dir=\"ltr\">5 - 2 + 1 = 4</code> חלונות, באינדקסים 0 עד 3, וה-<code class=\"tok\" dir=\"ltr\">ab</code> השני מתחיל באינדקס 3. בלי <code class=\"tok\" dir=\"ltr\">+ 1</code> החלון האחרון נופל, מ-1 מפספסים את הראשון, ו-<code class=\"tok\" dir=\"ltr\">range(k, len(s))</code> מתחיל מאוחר מדי.",
       "linesHtml": [
        "s = \"abcab\"",
        "k = 2",
        "count = 0",
        "___",
        "    if s[i:i + k] == \"ab\":",
        "        count += 1"
       ]
      },
      "recap": "מספר החלונות הוא len(s) - k + 1.",
      "recapHtml": "מספר החלונות הוא len(s) - k + 1."
     },
     {
      "id": "C07-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\ns = \"x\"\ncount = 0\nfor i in range(1, len(s)):\n    if s[i] == s[i - 1]:\n        count += 1\nprint(count, len(s[1:]), s[-1])\n```",
      "options": [
       {
        "id": "a",
        "value": "`0 0 x`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0 0 x</code>"
       },
       {
        "id": "b",
        "value": "`1 0 x`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1 0 x</code>"
       },
       {
        "id": "c",
        "value": "שגיאה: `IndexError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">IndexError</code>"
       },
       {
        "id": "d",
        "value": "`0 1 x`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0 1 x</code>"
       }
      ],
      "correctId": "a",
      "explanation": "`range(1, 1)` ריק, ולכן הלולאה לא רצה ו-`count` נשאר 0. החיתוך `s[1:]` חורג מהמחרוזת אבל לא זורק שגיאה: הוא ריק ואורכו 0. `s[-1]` הוא התו היחיד, `x`.",
      "recap": "על מחרוזת של תו אחד range(1, len(s)) ריק, וחיתוך לא זורק שגיאה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>s = \"x\"\ncount = 0\nfor i in range(1, len(s)):\n    if s[i] == s[i - 1]:\n        count += 1\nprint(count, len(s[1:]), s[-1])</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">range(1, 1)</code> ריק, ולכן הלולאה לא רצה ו-<code class=\"tok\" dir=\"ltr\">count</code> נשאר 0. החיתוך <code class=\"tok\" dir=\"ltr\">s[1:]</code> חורג מהמחרוזת אבל לא זורק שגיאה: הוא ריק ואורכו 0. <code class=\"tok\" dir=\"ltr\">s[-1]</code> הוא התו היחיד, <code class=\"tok\" dir=\"ltr\">x</code>.",
      "recapHtml": "על מחרוזת של תו אחד range(1, len(s)) ריק, וחיתוך לא זורק שגיאה."
     },
     {
      "id": "C07-Q5",
      "step": {
       "type": "numeric",
       "prompt": "מה יודפס?\n```python\ndigits = \"5208391\"\nk = 3\ntotal = 0\nfor i in range(k):\n    total += int(digits[i])\nbest = total\nfor i in range(k, len(digits)):\n    total = total + int(digits[i]) - int(digits[i - k])\n    if total > best:\n        best = total\nprint(best)\n```",
       "answer": 20,
       "tol": 0,
       "explain": "החלונות הם `520`, `208`, `083`, `839`, `391` עם סכומים 7, 10, 11, 20, 13. בכל הזזה נכנסת `digits[i]` ויוצאת `digits[i - k]`. הגדול הוא 20.",
       "promptHtml": "מה יודפס?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>digits = \"5208391\"\nk = 3\ntotal = 0\nfor i in range(k):\n    total += int(digits[i])\nbest = total\nfor i in range(k, len(digits)):\n    total = total + int(digits[i]) - int(digits[i - k])\n    if total &gt; best:\n        best = total\nprint(best)</code></pre>",
       "explainHtml": "החלונות הם <code class=\"tok\" dir=\"ltr\">520</code>, <code class=\"tok\" dir=\"ltr\">208</code>, <code class=\"tok\" dir=\"ltr\">083</code>, <code class=\"tok\" dir=\"ltr\">839</code>, <code class=\"tok\" dir=\"ltr\">391</code> עם סכומים 7, 10, 11, 20, 13. בכל הזזה נכנסת <code class=\"tok\" dir=\"ltr\">digits[i]</code> ויוצאת <code class=\"tok\" dir=\"ltr\">digits[i - k]</code>. הגדול הוא 20."
      },
      "recap": "בחלון מחליק: נכנסת digits[i], יוצאת digits[i - k].",
      "recapHtml": "בחלון מחליק: נכנסת digits[i], יוצאת digits[i - k]."
     },
     {
      "id": "C07-Q6",
      "step": {
       "type": "findbug",
       "prompt": "הקוד אמור למצוא את הסכום הגדול ביותר של שתי ספרות סמוכות (כאן 12, מהחלון `93`), אבל מדפיס 10. באיזו שורה הבאג?",
       "lines": [
        "digits = \"4193\"",
        "k = 2",
        "best = 0",
        "for i in range(len(digits) - k):",
        "    w = int(digits[i]) + int(digits[i + 1])",
        "    if w > best:",
        "        best = w",
        "print(best)"
       ],
       "bugIndex": 3,
       "code": true,
       "explain": "`range(4 - 2)` הוא 0, 1 בלבד, ולכן החלון האחרון (`93`, אינדקס 2) לא נבדק. צריך `len(digits) - k + 1` חלונות.",
       "promptHtml": "הקוד אמור למצוא את הסכום הגדול ביותר של שתי ספרות סמוכות (כאן 12, מהחלון <code class=\"tok\" dir=\"ltr\">93</code>), אבל מדפיס 10. באיזו שורה הבאג?",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">range(4 - 2)</code> הוא 0, 1 בלבד, ולכן החלון האחרון (<code class=\"tok\" dir=\"ltr\">93</code>, אינדקס 2) לא נבדק. צריך <code class=\"tok\" dir=\"ltr\">len(digits) - k + 1</code> חלונות.",
       "linesHtml": [
        "digits = \"4193\"",
        "k = 2",
        "best = 0",
        "for i in range(len(digits) - k):",
        "    w = int(digits[i]) + int(digits[i + 1])",
        "    if w &gt; best:",
        "        best = w",
        "print(best)"
       ]
      },
      "recap": "בלי + 1 הלולאה מפספסת את החלון האחרון.",
      "recapHtml": "בלי + 1 הלולאה מפספסת את החלון האחרון."
     }
    ]
   },
   {
    "id": "C08",
    "order": 8,
    "icon": "🏆",
    "title": "אתגר התנאים והלולאות",
    "goal": "אחרי השלב הזה אפשר לפתור שאלות בסגנון המבחן על קיצור דרך, תנאי עצירה, לולאות ספרות, range, חיתוך וחלון מחליק.",
    "source": "ai-verified",
    "boss": true,
    "lesson": {
     "html": "    <p>אתגר סיום: שש שאלות מבנק השאלות של הקורס. לפני שעונים, מפעילים את הכללים מהשלבים הקודמים:</p>\n    <ul>\n      <li><code>and</code> עוצר כשהצד השמאלי שקר, ולכן הצד הימני לא מחושב.</li>\n      <li><code>!=</code> עם צעד שמדלג מעל המטרה נותן לולאה אינסופית; <code>&gt;</code> או <code>&lt;</code> בטוחים.</li>\n      <li>היפוך מספר: <code>r = r * 10 + n % 10</code> ואז <code>n //= 10</code>.</li>\n      <li><code>range</code> עוצר לפני הסוף, וצעד שלילי צריך התחלה גדולה מהסוף.</li>\n      <li>חיתוך <code>s[a:b:k]</code> כולל את <code>a</code> ולא את <code>b</code>.</li>\n      <li>יש <code>len(s) - k + 1</code> חלונות באורך <code>k</code>.</li>\n    </ul>\n    <div class=\"lesson-rule\">🔑 בכל שאלה עם לולאה בונים טבלת מעקב קצרה לפני שבוחרים תשובה.</div>"
    },
    "questions": [
     {
      "bankId": "SAMP-05-Q3",
      "recap": "and עוצר כשהצד השמאלי שקר: אין חילוק באפס.",
      "recapHtml": "and עוצר כשהצד השמאלי שקר: אין חילוק באפס."
     },
     {
      "bankId": "SAMP-05-Q11",
      "recap": "n > 0 עוצר גם כשהצעד מדלג מעל 0.",
      "recapHtml": "n &gt; 0 עוצר גם כשהצעד מדלג מעל 0."
     },
     {
      "bankId": "SAMP-05-Q12",
      "recap": "היפוך: r = r * 10 + n % 10, ואפס באמצע נשמר.",
      "recapHtml": "היפוך: r = r * 10 + n % 10, ואפס באמצע נשמר."
     },
     {
      "bankId": "SAMP-06-Q3",
      "recap": "len של range: מונים את האיברים עד לפני הסוף.",
      "recapHtml": "len של range: מונים את האיברים עד לפני הסוף."
     },
     {
      "bankId": "SAMP-06-Q8",
      "recap": "s[4:1:-1] הולך אחורה מ-4 ועוצר לפני 1.",
      "recapHtml": "s[4:1:-1] הולך אחורה מ-4 ועוצר לפני 1."
     },
     {
      "bankId": "SAMP-06-Q16",
      "recap": "יש len - k + 1 חלונות; בודקים את כולם.",
      "recapHtml": "יש len - k + 1 חלונות; בודקים את כולם."
     }
    ]
   }
  ]
 },
 "python_primm": {
  "levels": [
   {
    "id": "C01",
    "order": 1,
    "icon": "📦",
    "title": "משתנים, השמה והחלפה",
    "goal": "אחרי השלב הזה אפשר לעקוב אחרי ערכי משתנים שורה אחר שורה ולהחליף בין שני משתנים בלי לאבד ערך.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>השמה <code>x = ביטוי</code> מחשבת קודם את הצד הימני, ורק אז שמה את התוצאה במשתנה. הערך הקודם של <code>x</code> נמחק.</p>\n    <p><code>y = x</code> מעתיקה את <b>הערך הנוכחי</b> של <code>x</code>. שינוי מאוחר של <code>x</code> לא משנה את <code>y</code>.</p>\n    <h3>PRIMM: קראו וחזו לפני שמריצים</h3>\n    <p>בונים טבלת מעקב: שורה לכל פקודה, עמודה לכל משתנה.</p>\n    <pre><code>x = 5        # x=5\ny = x        # x=5, y=5\nx = x + 3    # x=8, y=5\nprint(x, y)  # 8 5</code></pre>\n    <h3>החלפה בין שני משתנים</h3>\n    <p><code>a = b</code> ואחריה <code>b = a</code> <b>לא</b> מחליפות: אחרי השורה הראשונה הערך המקורי של <code>a</code> אבד. שתי דרכים נכונות:</p>\n    <pre><code>t = a        # שומרים עותק\na = b\nb = t\n\na, b = b, a  # השמה מרובה: כל הצד הימני מחושב קודם</code></pre>\n    <div class=\"lesson-rule\">🔑 בהשמה מרובה <code>a, b = ..., ...</code> כל הצד הימני מחושב עם הערכים הישנים, ורק אז מתבצעות ההשמות.</div>\n    <div class=\"lesson-trap\">⚠️ <code>a = b</code> ואז <code>b = a</code> משאירות בשני המשתנים את הערך של <code>b</code>.</div>"
    },
    "questions": [
     {
      "id": "C01-Q1",
      "question": "מה ידפיס הקוד?\n```python\nx = 4\ny = x\nx = x * 2\nprint(x, y)\n```",
      "options": [
       {
        "id": "a",
        "value": "`8 4`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8 4</code>"
       },
       {
        "id": "b",
        "value": "`4 4`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 4</code>"
       },
       {
        "id": "c",
        "value": "`4 8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 8</code>"
       },
       {
        "id": "d",
        "value": "`8 8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8 8</code>"
       }
      ],
      "correctId": "a",
      "explanation": "`y = x` מעתיקה את הערך 4. אחר כך `x` הופך ל-8, ו-`y` נשאר 4. התשובה `8 8` מניחה ש-`y` \"עוקב\" אחרי `x`, וזה לא קורה.",
      "recap": "השמה מעתיקה ערך, לא קשר.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = 4\ny = x\nx = x * 2\nprint(x, y)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">y = x</code> מעתיקה את הערך 4. אחר כך <code class=\"tok\" dir=\"ltr\">x</code> הופך ל-8, ו-<code class=\"tok\" dir=\"ltr\">y</code> נשאר 4. התשובה <code class=\"tok\" dir=\"ltr\">8 8</code> מניחה ש-<code class=\"tok\" dir=\"ltr\">y</code> \"עוקב\" אחרי <code class=\"tok\" dir=\"ltr\">x</code>, וזה לא קורה.",
      "recapHtml": "השמה מעתיקה ערך, לא קשר."
     },
     {
      "id": "C01-Q2",
      "question": "מה ידפיס הקוד?\n```python\na = 1\nb = 2\nc = 3\na = b\nb = c\nc = a\nprint(a, b, c)\n```",
      "options": [
       {
        "id": "a",
        "value": "`2 3 1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2 3 1</code>"
       },
       {
        "id": "b",
        "value": "`3 1 2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 1 2</code>"
       },
       {
        "id": "c",
        "value": "`2 3 2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2 3 2</code>"
       },
       {
        "id": "d",
        "value": "`2 3 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2 3 3</code>"
       }
      ],
      "correctId": "c",
      "explanation": "מעקב: `a = b` נותן `a=2`; `b = c` נותן `b=3`; `c = a` מעתיק את הערך **הנוכחי** של `a`, כלומר 2. לכן `2 3 2`. התשובה `2 3 1` משתמשת בערך הישן של `a`, שכבר נמחק.",
      "recap": "כל שורה משתמשת בערכים הנוכחיים.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = 1\nb = 2\nc = 3\na = b\nb = c\nc = a\nprint(a, b, c)</code></pre>",
      "explanationHtml": "מעקב: <code class=\"tok\" dir=\"ltr\">a = b</code> נותן <code class=\"tok\" dir=\"ltr\">a=2</code>; <code class=\"tok\" dir=\"ltr\">b = c</code> נותן <code class=\"tok\" dir=\"ltr\">b=3</code>; <code class=\"tok\" dir=\"ltr\">c = a</code> מעתיק את הערך <strong>הנוכחי</strong> של <code class=\"tok\" dir=\"ltr\">a</code>, כלומר 2. לכן <code class=\"tok\" dir=\"ltr\">2 3 2</code>. התשובה <code class=\"tok\" dir=\"ltr\">2 3 1</code> משתמשת בערך הישן של <code class=\"tok\" dir=\"ltr\">a</code>, שכבר נמחק.",
      "recapHtml": "כל שורה משתמשת בערכים הנוכחיים."
     },
     {
      "id": "C01-Q3",
      "step": {
       "type": "fillblank",
       "prompt": "התוכנית צריכה להחליף בין `a` ל-`b` (ולהדפיס `8 3`). השלימו את השורה החסרה.",
       "code": true,
       "lines": [
        "a = 3",
        "b = 8",
        "t = a",
        "a = b",
        "___",
        "print(a, b)"
       ],
       "blankIndex": 4,
       "options": [
        {
         "id": "a",
         "value": "a = t",
         "type": "text",
         "html": "a = t"
        },
        {
         "id": "b",
         "value": "b = t",
         "type": "text",
         "html": "b = t"
        },
        {
         "id": "c",
         "value": "t = b",
         "type": "text",
         "html": "t = b"
        },
        {
         "id": "d",
         "value": "b = a",
         "type": "text",
         "html": "b = a"
        }
       ],
       "correctId": "b",
       "explain": "`t` שומר את הערך המקורי של `a` (3), ולכן `b = t` משלים את ההחלפה. `b = a` מעתיק את 8 שכבר נמצא ב-`a`, `t = b` לא משנה את `b`, ו-`a = t` מחזיר את `a` ל-3.",
       "promptHtml": "התוכנית צריכה להחליף בין <code class=\"tok\" dir=\"ltr\">a</code> ל-<code class=\"tok\" dir=\"ltr\">b</code> (ולהדפיס <code class=\"tok\" dir=\"ltr\">8 3</code>). השלימו את השורה החסרה.",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">t</code> שומר את הערך המקורי של <code class=\"tok\" dir=\"ltr\">a</code> (3), ולכן <code class=\"tok\" dir=\"ltr\">b = t</code> משלים את ההחלפה. <code class=\"tok\" dir=\"ltr\">b = a</code> מעתיק את 8 שכבר נמצא ב-<code class=\"tok\" dir=\"ltr\">a</code>, <code class=\"tok\" dir=\"ltr\">t = b</code> לא משנה את <code class=\"tok\" dir=\"ltr\">b</code>, ו-<code class=\"tok\" dir=\"ltr\">a = t</code> מחזיר את <code class=\"tok\" dir=\"ltr\">a</code> ל-3.",
       "linesHtml": [
        "a = 3",
        "b = 8",
        "t = a",
        "a = b",
        "___",
        "print(a, b)"
       ]
      },
      "recap": "החלפה: t = a; a = b; b = t.",
      "recapHtml": "החלפה: t = a; a = b; b = t."
     },
     {
      "id": "C01-Q4",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\nn = 3\nn = n + 1\nn = n * n\nprint(n)\n```",
       "answer": 16,
       "tol": 0,
       "explain": "`n` הופך ל-4, ואז $4 \\cdot 4 = 16$. כל שורה משתמשת בערך שקבעה השורה הקודמת, לא בערך 3 המקורי.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>n = 3\nn = n + 1\nn = n * n\nprint(n)</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">n</code> הופך ל-4, ואז <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>4</mn><mo>⋅</mo><mn>4</mn><mo>=</mo><mn>16</mn></mrow><annotation encoding=\"application/x-tex\">4 \\cdot 4 = 16</annotation></semantics></math></span>. כל שורה משתמשת בערך שקבעה השורה הקודמת, לא בערך 3 המקורי."
      },
      "recap": "צד ימין מחושב עם הערך הנוכחי.",
      "recapHtml": "צד ימין מחושב עם הערך הנוכחי."
     },
     {
      "id": "C01-Q5",
      "step": {
       "type": "findbug",
       "prompt": "התוכנית אמורה להחליף בין `a` ל-`b` ולהדפיס `20 10`. באיזו שורה הבאג?",
       "code": true,
       "lines": [
        "a = 10",
        "b = 20",
        "a, b = a, b",
        "print(a, b)"
       ],
       "bugIndex": 2,
       "explain": "בשורה 3 הצד הימני הוא `a, b` באותו סדר, ולכן כל משתנה מקבל את הערך של עצמו ושום דבר לא מתחלף. צריך `a, b = b, a`.",
       "promptHtml": "התוכנית אמורה להחליף בין <code class=\"tok\" dir=\"ltr\">a</code> ל-<code class=\"tok\" dir=\"ltr\">b</code> ולהדפיס <code class=\"tok\" dir=\"ltr\">20 10</code>. באיזו שורה הבאג?",
       "explainHtml": "בשורה 3 הצד הימני הוא <code class=\"tok\" dir=\"ltr\">a, b</code> באותו סדר, ולכן כל משתנה מקבל את הערך של עצמו ושום דבר לא מתחלף. צריך <code class=\"tok\" dir=\"ltr\">a, b = b, a</code>.",
       "linesHtml": [
        "a = 10",
        "b = 20",
        "a, b = a, b",
        "print(a, b)"
       ]
      },
      "recap": "החלפה בהשמה מרובה: a, b = b, a.",
      "recapHtml": "החלפה בהשמה מרובה: a, b = b, a."
     },
     {
      "id": "C01-Q6",
      "question": "מה ידפיס הקוד?\n```python\nx = 1\ny = 2\nx, y = x + y, x\nprint(x, y)\n```",
      "options": [
       {
        "id": "a",
        "value": "`1 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1 3</code>"
       },
       {
        "id": "b",
        "value": "`3 1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 1</code>"
       },
       {
        "id": "c",
        "value": "`3 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 3</code>"
       },
       {
        "id": "d",
        "value": "`3 2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 2</code>"
       }
      ],
      "correctId": "b",
      "explanation": "בהשמה מרובה הצד הימני מחושב קודם עם הערכים הישנים: `x + y` הוא 3 ו-`x` הוא 1. רק אז `x=3` ו-`y=1`. התשובה `3 3` מניחה ש-`y` קיבל את `x` החדש.",
      "recap": "השמה מרובה: כל הצד הימני מחושב קודם.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = 1\ny = 2\nx, y = x + y, x\nprint(x, y)</code></pre>",
      "explanationHtml": "בהשמה מרובה הצד הימני מחושב קודם עם הערכים הישנים: <code class=\"tok\" dir=\"ltr\">x + y</code> הוא 3 ו-<code class=\"tok\" dir=\"ltr\">x</code> הוא 1. רק אז <code class=\"tok\" dir=\"ltr\">x=3</code> ו-<code class=\"tok\" dir=\"ltr\">y=1</code>. התשובה <code class=\"tok\" dir=\"ltr\">3 3</code> מניחה ש-<code class=\"tok\" dir=\"ltr\">y</code> קיבל את <code class=\"tok\" dir=\"ltr\">x</code> החדש.",
      "recapHtml": "השמה מרובה: כל הצד הימני מחושב קודם."
     }
    ]
   },
   {
    "id": "C02",
    "order": 2,
    "icon": "🏷️",
    "title": "טיפוסים ו-type()",
    "goal": "אחרי השלב הזה אפשר לקבוע את הטיפוס של כל ערך וביטוי פשוט, ולחזות מה מדפיסה type().",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>לכל ערך בפייתון יש <b>טיפוס</b>. ארבעת הבסיסיים:</p>\n    <table><thead><tr><th>טיפוס</th><th>דוגמאות</th></tr></thead>\n    <tbody><tr><td><code>int</code> (שלם)</td><td><code>7</code>, <code>-3</code>, <code>0</code></td></tr>\n    <tr><td><code>float</code> (עשרוני)</td><td><code>3.0</code>, <code>2.5</code></td></tr>\n    <tr><td><code>str</code> (מחרוזת)</td><td><code>\"7\"</code>, <code>'abc'</code></td></tr>\n    <tr><td><code>bool</code> (אמת)</td><td><code>True</code>, <code>False</code></td></tr></tbody></table>\n    <p><code>type(x)</code> מחזירה את הטיפוס, ו-<code>print</code> מציגה אותו כך: <code>&lt;class 'int'&gt;</code>.</p>\n    <pre><code>print(type(7), type(\"7\"))   # &lt;class 'int'&gt; &lt;class 'str'&gt;\nprint(type(4 / 2), 4 / 2)    # &lt;class 'float'&gt; 2.0\nprint(type(3 &gt; 2))          # &lt;class 'bool'&gt;</code></pre>\n    <div class=\"lesson-rule\">🔑 <code>/</code> נותן תמיד <code>float</code>, גם כשהחלוקה שלמה. פעולה בין <code>int</code> ל-<code>float</code> נותנת <code>float</code>. השוואה נותנת <code>bool</code>.</div>\n    <div class=\"lesson-rule\">🔑 <code>//</code> הוא חילוק שלם (מעגל כלפי מטה): <code>7 // 2</code> הוא <code>3</code>. גם הוא נותן <code>float</code> אם אחד הצדדים <code>float</code>: <code>7 // 2.0</code> הוא <code>3.0</code>. נרחיב עליו ברמה הבאה.</div>\n    <div class=\"lesson-trap\">⚠️ <code>\"7\"</code> עם מרכאות היא מחרוזת, לא מספר. הטיפוס נקבע לפי הערך, לא לפי מה שהוא \"נראה\".</div>"
    },
    "questions": [
     {
      "id": "C02-Q1",
      "question": "מה ידפיס הקוד?\n```python\nprint(type(3.0))\n```",
      "options": [
       {
        "id": "a",
        "value": "`3.0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3.0</code>"
       },
       {
        "id": "b",
        "value": "`float`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">float</code>"
       },
       {
        "id": "c",
        "value": "`<class 'float'>`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">&lt;class 'float'&gt;</code>"
       },
       {
        "id": "d",
        "value": "`<class 'int'>`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">&lt;class 'int'&gt;</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`3.0` נכתב עם נקודה עשרונית, ולכן הוא `float` גם אם ערכו שלם. `print` מציגה טיפוס בצורה `<class 'float'>`, לא רק את השם.",
      "recap": "נקודה עשרונית = float.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(type(3.0))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">3.0</code> נכתב עם נקודה עשרונית, ולכן הוא <code class=\"tok\" dir=\"ltr\">float</code> גם אם ערכו שלם. <code class=\"tok\" dir=\"ltr\">print</code> מציגה טיפוס בצורה <code class=\"tok\" dir=\"ltr\">&lt;class 'float'&gt;</code>, לא רק את השם.",
      "recapHtml": "נקודה עשרונית = float."
     },
     {
      "id": "C02-Q2",
      "question": "מה ידפיס הקוד?\n```python\nprint(type(\"7\"), type(7))\n```",
      "options": [
       {
        "id": "a",
        "value": "`<class 'str'> <class 'str'>`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">&lt;class 'str'&gt; &lt;class 'str'&gt;</code>"
       },
       {
        "id": "b",
        "value": "`<class 'int'> <class 'int'>`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">&lt;class 'int'&gt; &lt;class 'int'&gt;</code>"
       },
       {
        "id": "c",
        "value": "`<class 'str'> <class 'int'>`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">&lt;class 'str'&gt; &lt;class 'int'&gt;</code>"
       },
       {
        "id": "d",
        "value": "`<class 'int'> <class 'str'>`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">&lt;class 'int'&gt; &lt;class 'str'&gt;</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`\"7\"` במרכאות היא מחרוזת (`str`), ו-`7` בלי מרכאות הוא שלם (`int`). המרכאות קובעות את הטיפוס, לא התוכן.",
      "recap": "מרכאות = str.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(type(\"7\"), type(7))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">\"7\"</code> במרכאות היא מחרוזת (<code class=\"tok\" dir=\"ltr\">str</code>), ו-<code class=\"tok\" dir=\"ltr\">7</code> בלי מרכאות הוא שלם (<code class=\"tok\" dir=\"ltr\">int</code>). המרכאות קובעות את הטיפוס, לא התוכן.",
      "recapHtml": "מרכאות = str."
     },
     {
      "id": "C02-Q3",
      "question": "מה ידפיס הקוד?\n```python\nprint(type(4 / 2), 4 / 2)\n```",
      "options": [
       {
        "id": "a",
        "value": "`<class 'int'> 2.0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">&lt;class 'int'&gt; 2.0</code>"
       },
       {
        "id": "b",
        "value": "`<class 'float'> 2.0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">&lt;class 'float'&gt; 2.0</code>"
       },
       {
        "id": "c",
        "value": "`<class 'float'> 2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">&lt;class 'float'&gt; 2</code>"
       },
       {
        "id": "d",
        "value": "`<class 'int'> 2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">&lt;class 'int'&gt; 2</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`/` נותן תמיד `float`, גם כשהחלוקה יוצאת שלמה, ולכן הערך הוא `2.0` והטיפוס `float`. `2` שלם היה יוצא מ-`//`.",
      "recap": "/ תמיד float.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(type(4 / 2), 4 / 2)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">/</code> נותן תמיד <code class=\"tok\" dir=\"ltr\">float</code>, גם כשהחלוקה יוצאת שלמה, ולכן הערך הוא <code class=\"tok\" dir=\"ltr\">2.0</code> והטיפוס <code class=\"tok\" dir=\"ltr\">float</code>. <code class=\"tok\" dir=\"ltr\">2</code> שלם היה יוצא מ-<code class=\"tok\" dir=\"ltr\">//</code>.",
      "recapHtml": "/ תמיד float."
     },
     {
      "id": "C02-Q4",
      "question": "מה ידפיס הקוד?\n```python\nx = 5 > 3\nprint(x, type(x))\n```",
      "options": [
       {
        "id": "a",
        "value": "`1 <class 'bool'>`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1 &lt;class 'bool'&gt;</code>"
       },
       {
        "id": "b",
        "value": "`True <class 'str'>`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True &lt;class 'str'&gt;</code>"
       },
       {
        "id": "c",
        "value": "`5 <class 'int'>`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 &lt;class 'int'&gt;</code>"
       },
       {
        "id": "d",
        "value": "`True <class 'bool'>`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">True &lt;class 'bool'&gt;</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`5 > 3` היא השוואה, והתוצאה ערך אמת `True` מטיפוס `bool`. `print` מציגה `True`, לא 1, ו-`x` לא מקבל את 5.",
      "recap": "השוואה = bool.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = 5 &gt; 3\nprint(x, type(x))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">5 &gt; 3</code> היא השוואה, והתוצאה ערך אמת <code class=\"tok\" dir=\"ltr\">True</code> מטיפוס <code class=\"tok\" dir=\"ltr\">bool</code>. <code class=\"tok\" dir=\"ltr\">print</code> מציגה <code class=\"tok\" dir=\"ltr\">True</code>, לא 1, ו-<code class=\"tok\" dir=\"ltr\">x</code> לא מקבל את 5.",
      "recapHtml": "השוואה = bool."
     },
     {
      "id": "C02-Q5",
      "step": {
       "type": "choice",
       "prompt": "מה הטיפוס של `x` בסוף?\n```python\nx = 7\nx = x / 7\n```",
       "options": [
        {
         "id": "a",
         "value": "`float`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">float</code>"
        },
        {
         "id": "b",
         "value": "`int`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">int</code>"
        },
        {
         "id": "c",
         "value": "`bool`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">bool</code>"
        },
        {
         "id": "d",
         "value": "`str`",
         "type": "text",
         "html": "<code class=\"tok\" dir=\"ltr\">str</code>"
        }
       ],
       "correctId": "a",
       "explain": "`7 / 7` הוא `1.0`: חילוק `/` נותן `float` תמיד. ההשמה מחליפה את הערך הקודם, ולכן גם הטיפוס של `x` מתחלף מ-`int` ל-`float`.",
       "promptHtml": "מה הטיפוס של <code class=\"tok\" dir=\"ltr\">x</code> בסוף?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = 7\nx = x / 7</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">7 / 7</code> הוא <code class=\"tok\" dir=\"ltr\">1.0</code>: חילוק <code class=\"tok\" dir=\"ltr\">/</code> נותן <code class=\"tok\" dir=\"ltr\">float</code> תמיד. ההשמה מחליפה את הערך הקודם, ולכן גם הטיפוס של <code class=\"tok\" dir=\"ltr\">x</code> מתחלף מ-<code class=\"tok\" dir=\"ltr\">int</code> ל-<code class=\"tok\" dir=\"ltr\">float</code>."
      },
      "recap": "משתנה מקבל את הטיפוס של הערך האחרון.",
      "recapHtml": "משתנה מקבל את הטיפוס של הערך האחרון."
     },
     {
      "id": "C02-Q6",
      "question": "מה ידפיס הקוד?\n```python\nprint(3 + 2.0, 7 // 2.0)\n```",
      "options": [
       {
        "id": "a",
        "value": "`5.0 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5.0 3</code>"
       },
       {
        "id": "b",
        "value": "`5.0 3.0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5.0 3.0</code>"
       },
       {
        "id": "c",
        "value": "`5 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 3</code>"
       },
       {
        "id": "d",
        "value": "`5.0 3.5`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5.0 3.5</code>"
       }
      ],
      "correctId": "b",
      "explanation": "פעולה בין `int` ל-`float` נותנת `float`: `3 + 2.0` הוא `5.0`. גם `//` עם `float` מחזיר `float`: `7 // 2.0` הוא `3.0` (חילוק שלם, אבל בטיפוס `float`). `3.5` היה יוצא מ-`/`.",
      "recap": "int עם float = float, גם ב-//.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(3 + 2.0, 7 // 2.0)</code></pre>",
      "explanationHtml": "פעולה בין <code class=\"tok\" dir=\"ltr\">int</code> ל-<code class=\"tok\" dir=\"ltr\">float</code> נותנת <code class=\"tok\" dir=\"ltr\">float</code>: <code class=\"tok\" dir=\"ltr\">3 + 2.0</code> הוא <code class=\"tok\" dir=\"ltr\">5.0</code>. גם <code class=\"tok\" dir=\"ltr\">//</code> עם <code class=\"tok\" dir=\"ltr\">float</code> מחזיר <code class=\"tok\" dir=\"ltr\">float</code>: <code class=\"tok\" dir=\"ltr\">7 // 2.0</code> הוא <code class=\"tok\" dir=\"ltr\">3.0</code> (חילוק שלם, אבל בטיפוס <code class=\"tok\" dir=\"ltr\">float</code>). <code class=\"tok\" dir=\"ltr\">3.5</code> היה יוצא מ-<code class=\"tok\" dir=\"ltr\">/</code>.",
      "recapHtml": "int עם float = float, גם ב-//."
     }
    ]
   },
   {
    "id": "C03",
    "order": 3,
    "icon": "➗",
    "title": "חשבון: / // % ** ושליליים",
    "goal": "אחרי השלב הזה אפשר לחשב את / // % ** בפייתון, כולל מספרים שליליים וסדר פעולות.",
    "source": "ai-verified",
    "boss": false,
    "goalHtml": "אחרי השלב הזה אפשר לחשב את / // % ** בפייתון, כולל מספרים שליליים וסדר פעולות.",
    "lesson": {
     "html": "\n    <table><thead><tr><th>אופרטור</th><th>משמעות</th><th>דוגמה</th></tr></thead>\n    <tbody><tr><td><code>/</code></td><td>חילוק, תמיד <code>float</code></td><td><code>7 / 2</code> = <code>3.5</code></td></tr>\n    <tr><td><code>//</code></td><td>חילוק שלם: מעגל <b>כלפי מטה</b></td><td><code>7 // 2</code> = <code>3</code></td></tr>\n    <tr><td><code>%</code></td><td>שארית</td><td><code>7 % 2</code> = <code>1</code></td></tr>\n    <tr><td><code>**</code></td><td>חזקה</td><td><code>2 ** 3</code> = <code>8</code></td></tr></tbody></table>\n    <h3>שליליים</h3>\n    <p><code>//</code> מעגל כלפי מטה (לכיוון מינוס אינסוף), ולכן <code>-7 // 2</code> הוא <code>-4</code> ולא <code>-3</code>. השארית מקיימת תמיד <code>a == (a // b) * b + a % b</code>, ולכן <code>-7 % 2</code> הוא <code>1</code>.</p>\n    <h3>סדר פעולות</h3>\n    <p><code>**</code> קודם (ומימין לשמאל: <code>2 ** 3 ** 2</code> הוא <code>2 ** 9</code>), אחריו מינוס אונרי, אחריו <code>* / // %</code> משמאל לימין, ובסוף <code>+ -</code>.</p>\n    <pre><code>print(-2 ** 2)       # -4: קודם 2 ** 2, אחר כך המינוס\nprint(10 - 4 / 2)    # 8.0</code></pre>\n    <div class=\"lesson-ex\">ספרות של מספר: <code>n % 10</code> היא ספרת האחדות, ו-<code>n // 10</code> מוחק אותה. לכן <code>n // 10 % 10</code> היא ספרת העשרות.</div>\n    <div class=\"lesson-trap\">⚠️ <code>-3 ** 2</code> הוא <code>-9</code>. כדי לקבל 9 כותבים <code>(-3) ** 2</code>.</div>"
    },
    "questions": [
     {
      "id": "C03-Q1",
      "question": "מה ידפיס הקוד?\n```python\nprint(7 / 2, 7 // 2, 7 % 2)\n```",
      "options": [
       {
        "id": "a",
        "value": "`3.5 3.5 1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3.5 3.5 1</code>"
       },
       {
        "id": "b",
        "value": "`3.5 3 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3.5 3 3</code>"
       },
       {
        "id": "c",
        "value": "`3.5 3 1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3.5 3 1</code>"
       },
       {
        "id": "d",
        "value": "`3 3 1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 3 1</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`/` הוא חילוק רגיל ונותן `3.5`; `//` הוא חילוק שלם, 3; `%` היא השארית, 1 (כי $7 = 3 \\cdot 2 + 1$).",
      "recap": "/ עשרוני, // שלם, % שארית.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(7 / 2, 7 // 2, 7 % 2)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">/</code> הוא חילוק רגיל ונותן <code class=\"tok\" dir=\"ltr\">3.5</code>; <code class=\"tok\" dir=\"ltr\">//</code> הוא חילוק שלם, 3; <code class=\"tok\" dir=\"ltr\">%</code> היא השארית, 1 (כי <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>7</mn><mo>=</mo><mn>3</mn><mo>⋅</mo><mn>2</mn><mo>+</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">7 = 3 \\cdot 2 + 1</annotation></semantics></math></span>).",
      "recapHtml": "/ עשרוני, // שלם, % שארית."
     },
     {
      "id": "C03-Q2",
      "question": "מה ידפיס הקוד?\n```python\nprint(-9 // 4, -9 % 4)\n```",
      "options": [
       {
        "id": "a",
        "value": "`-2 1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">-2 1</code>"
       },
       {
        "id": "b",
        "value": "`-3 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">-3 3</code>"
       },
       {
        "id": "c",
        "value": "`-3 -3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">-3 -3</code>"
       },
       {
        "id": "d",
        "value": "`-2 -1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">-2 -1</code>"
       }
      ],
      "correctId": "b",
      "explanation": "$-9 / 4 = -2.25$, ו-`//` מעגל **כלפי מטה** ל-`-3` (לא ל-`-2`). השארית מקיימת $(-3) \\cdot 4 + r = -9$, ולכן $r = 3$. התשובה `-2 -1` מעגלת כלפי אפס, כמו בשפות אחרות.",
      "recap": "// מעגל כלפי מטה; השארית עם סימן המחלק.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(-9 // 4, -9 % 4)</code></pre>",
      "explanationHtml": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo>−</mo><mn>9</mn><mi mathvariant=\"normal\">/</mi><mn>4</mn><mo>=</mo><mo>−</mo><mn>2.25</mn></mrow><annotation encoding=\"application/x-tex\">-9 / 4 = -2.25</annotation></semantics></math></span>, ו-<code class=\"tok\" dir=\"ltr\">//</code> מעגל <strong>כלפי מטה</strong> ל-<code class=\"tok\" dir=\"ltr\">-3</code> (לא ל-<code class=\"tok\" dir=\"ltr\">-2</code>). השארית מקיימת <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo stretchy=\"false\">(</mo><mo>−</mo><mn>3</mn><mo stretchy=\"false\">)</mo><mo>⋅</mo><mn>4</mn><mo>+</mo><mi>r</mi><mo>=</mo><mo>−</mo><mn>9</mn></mrow><annotation encoding=\"application/x-tex\">(-3) \\cdot 4 + r = -9</annotation></semantics></math></span>, ולכן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>r</mi><mo>=</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">r = 3</annotation></semantics></math></span>. התשובה <code class=\"tok\" dir=\"ltr\">-2 -1</code> מעגלת כלפי אפס, כמו בשפות אחרות.",
      "recapHtml": "// מעגל כלפי מטה; השארית עם סימן המחלק."
     },
     {
      "id": "C03-Q3",
      "question": "מה ידפיס הקוד?\n```python\nprint(-3 ** 2, (-3) ** 2)\n```",
      "options": [
       {
        "id": "a",
        "value": "`9 -9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">9 -9</code>"
       },
       {
        "id": "b",
        "value": "`9 9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">9 9</code>"
       },
       {
        "id": "c",
        "value": "`-9 9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">-9 9</code>"
       },
       {
        "id": "d",
        "value": "`-9 -9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">-9 -9</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`**` חזק מהמינוס האונרי, ולכן `-3 ** 2` הוא $-(3^2) = -9$. בסוגריים `(-3) ** 2` הוא 9.",
      "recap": "** חזק ממינוס אונרי.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(-3 ** 2, (-3) ** 2)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\"><strong></code> חזק מהמינוס האונרי, ולכן <code class=\"tok\" dir=\"ltr\">-3 </strong> 2</code> הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mo>−</mo><mo stretchy=\"false\">(</mo><msup><mn>3</mn><mn>2</mn></msup><mo stretchy=\"false\">)</mo><mo>=</mo><mo>−</mo><mn>9</mn></mrow><annotation encoding=\"application/x-tex\">-(3^2) = -9</annotation></semantics></math></span>. בסוגריים <code class=\"tok\" dir=\"ltr\">(-3) ** 2</code> הוא 9.",
      "recapHtml": "** חזק ממינוס אונרי."
     },
     {
      "id": "C03-Q4",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\nn = 4827\nprint(n // 10 % 10)\n```",
       "answer": 2,
       "tol": 0,
       "explain": "`n // 10` הוא 482 (מוחק את ספרת האחדות), ו-`482 % 10` הוא 2: ספרת העשרות של 4827. `//` ו-`%` באותה רמה ומחושבים משמאל לימין.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>n = 4827\nprint(n // 10 % 10)</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">n // 10</code> הוא 482 (מוחק את ספרת האחדות), ו-<code class=\"tok\" dir=\"ltr\">482 % 10</code> הוא 2: ספרת העשרות של 4827. <code class=\"tok\" dir=\"ltr\">//</code> ו-<code class=\"tok\" dir=\"ltr\">%</code> באותה רמה ומחושבים משמאל לימין."
      },
      "recap": "n // 10 % 10 = ספרת העשרות.",
      "recapHtml": "n // 10 % 10 = ספרת העשרות."
     },
     {
      "id": "C03-Q5",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\nprint(1 + 2 * 3 ** 2 // 4)\n```",
       "answer": 5,
       "tol": 0,
       "explain": "קודם `3 ** 2` = 9. אחר כך משמאל לימין: `2 * 9` = 18, ו-`18 // 4` = 4. בסוף `1 + 4` = 5.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(1 + 2 * 3 ** 2 // 4)</code></pre>",
       "explainHtml": "קודם <code class=\"tok\" dir=\"ltr\">3 ** 2</code> = 9. אחר כך משמאל לימין: <code class=\"tok\" dir=\"ltr\">2 * 9</code> = 18, ו-<code class=\"tok\" dir=\"ltr\">18 // 4</code> = 4. בסוף <code class=\"tok\" dir=\"ltr\">1 + 4</code> = 5."
      },
      "recap": "** ואז * // משמאל לימין ואז +.",
      "recapHtml": "** ואז * // משמאל לימין ואז +."
     },
     {
      "id": "C03-Q6",
      "question": "מה ידפיס הקוד?\n```python\nprint(8 / 4, 8 // 4.0, 2 ** 3)\n```",
      "options": [
       {
        "id": "a",
        "value": "`2.0 2.0 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2.0 2.0 6</code>"
       },
       {
        "id": "b",
        "value": "`2.0 2.0 8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2.0 2.0 8</code>"
       },
       {
        "id": "c",
        "value": "`2.0 2 8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2.0 2 8</code>"
       },
       {
        "id": "d",
        "value": "`2 2 8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2 2 8</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`8 / 4` הוא `2.0` כי `/` תמיד `float`. `8 // 4.0` הוא `2.0` כי אחד האופרנדים `float`. `2 ** 3` הוא 8 (חזקה, לא כפל: `6` הוא $2 \\cdot 3$).",
      "recap": "/ תמיד float; // עם float נותן float.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(8 / 4, 8 // 4.0, 2 ** 3)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">8 / 4</code> הוא <code class=\"tok\" dir=\"ltr\">2.0</code> כי <code class=\"tok\" dir=\"ltr\">/</code> תמיד <code class=\"tok\" dir=\"ltr\">float</code>. <code class=\"tok\" dir=\"ltr\">8 // 4.0</code> הוא <code class=\"tok\" dir=\"ltr\">2.0</code> כי אחד האופרנדים <code class=\"tok\" dir=\"ltr\">float</code>. <code class=\"tok\" dir=\"ltr\">2 ** 3</code> הוא 8 (חזקה, לא כפל: <code class=\"tok\" dir=\"ltr\">6</code> הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>2</mn><mo>⋅</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">2 \\cdot 3</annotation></semantics></math></span>).",
      "recapHtml": "/ תמיד float; // עם float נותן float."
     }
    ]
   },
   {
    "id": "C04",
    "order": 4,
    "icon": "🔤",
    "title": "מחרוזות: + * len ואינדקסים",
    "goal": "אחרי השלב הזה אפשר לחזות שרשור, הכפלה, len ואינדקסים של מחרוזות, כולל אינדקס שלילי ואינדקס מחוץ לטווח.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <ul>\n      <li><code>+</code> בין שתי מחרוזות משרשר: <code>\"3\" + \"4\"</code> הוא <code>\"34\"</code>.</li>\n      <li><code>*</code> בין מחרוזת למספר שלם חוזר: <code>\"ab\" * 3</code> הוא <code>\"ababab\"</code>.</li>\n      <li><code>len(s)</code> הוא מספר התווים, כולל רווחים.</li>\n      <li><code>s[0]</code> הוא התו הראשון, <code>s[len(s) - 1]</code> האחרון, ו-<code>s[-1]</code> גם הוא האחרון.</li>\n    </ul>\n    <pre><code>s = \"Python\"\nprint(len(s), s[0], s[-1], s[2])   # 6 P n t</code></pre>\n    <div class=\"lesson-rule\">🔑 האינדקסים של מחרוזת באורך <code>n</code> הם <code>0</code> עד <code>n - 1</code>. <code>s[n]</code> זורק <code>IndexError</code>.</div>\n    <div class=\"lesson-trap\">⚠️ <code>*</code> חזק מ-<code>+</code>: <code>\"a\" + \"b\" * 2</code> הוא <code>\"abb\"</code>, לא <code>\"abab\"</code>.</div>"
    },
    "questions": [
     {
      "id": "C04-Q1",
      "question": "מה ידפיס הקוד?\n```python\ns = \"ab\"\nprint(s + \"c\" * 3)\n```",
      "options": [
       {
        "id": "a",
        "value": "`abccc`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">abccc</code>"
       },
       {
        "id": "b",
        "value": "`ababab`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">ababab</code>"
       },
       {
        "id": "c",
        "value": "שגיאה: `TypeError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">TypeError</code>"
       },
       {
        "id": "d",
        "value": "`abcabcabc`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">abcabcabc</code>"
       }
      ],
      "correctId": "a",
      "explanation": "`*` חזק מ-`+`, ולכן קודם `\"c\" * 3` = `ccc`, ואז השרשור נותן `abccc`. `abcabcabc` היה יוצא מ-`(s + \"c\") * 3`.",
      "recap": "* לפני +, גם במחרוזות.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>s = \"ab\"\nprint(s + \"c\" * 3)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">*</code> חזק מ-<code class=\"tok\" dir=\"ltr\">+</code>, ולכן קודם <code class=\"tok\" dir=\"ltr\">\"c\" * 3</code> = <code class=\"tok\" dir=\"ltr\">ccc</code>, ואז השרשור נותן <code class=\"tok\" dir=\"ltr\">abccc</code>. <code class=\"tok\" dir=\"ltr\">abcabcabc</code> היה יוצא מ-<code class=\"tok\" dir=\"ltr\">(s + \"c\") * 3</code>.",
      "recapHtml": "* לפני +, גם במחרוזות."
     },
     {
      "id": "C04-Q2",
      "question": "מה ידפיס הקוד?\n```python\ns = \"hello\"\nprint(len(s), s[1], s[-2])\n```",
      "options": [
       {
        "id": "a",
        "value": "`4 e l`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 e l</code>"
       },
       {
        "id": "b",
        "value": "`5 h l`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 h l</code>"
       },
       {
        "id": "c",
        "value": "`5 e o`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 e o</code>"
       },
       {
        "id": "d",
        "value": "`5 e l`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 e l</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`len` הוא 5. האינדקס מתחיל מ-0, ולכן `s[1]` הוא `e` (לא `h`). `s[-2]` הוא התו השני מהסוף, `l`; `o` הוא `s[-1]`.",
      "recap": "אינדקס מתחיל ב-0; ‎-1 הוא האחרון.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>s = \"hello\"\nprint(len(s), s[1], s[-2])</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">len</code> הוא 5. האינדקס מתחיל מ-0, ולכן <code class=\"tok\" dir=\"ltr\">s[1]</code> הוא <code class=\"tok\" dir=\"ltr\">e</code> (לא <code class=\"tok\" dir=\"ltr\">h</code>). <code class=\"tok\" dir=\"ltr\">s[-2]</code> הוא התו השני מהסוף, <code class=\"tok\" dir=\"ltr\">l</code>; <code class=\"tok\" dir=\"ltr\">o</code> הוא <code class=\"tok\" dir=\"ltr\">s[-1]</code>.",
      "recapHtml": "אינדקס מתחיל ב-0; ‎-1 הוא האחרון."
     },
     {
      "id": "C04-Q3",
      "question": "מה ידפיס הקוד?\n```python\ns = \"abc\"\nprint(s[3])\n```",
      "options": [
       {
        "id": "a",
        "value": "`c`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">c</code>"
       },
       {
        "id": "b",
        "value": "שגיאה: `IndexError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">IndexError</code>"
       },
       {
        "id": "c",
        "value": "שגיאה: `TypeError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">TypeError</code>"
       },
       {
        "id": "d",
        "value": "(אין פלט)",
        "type": "text",
        "html": "(אין פלט)"
       }
      ],
      "correctId": "b",
      "explanation": "האינדקסים של `\"abc\"` הם 0, 1, 2. `s[3]` מחוץ לטווח, ולכן נזרקת `IndexError`. התו האחרון `c` הוא `s[2]`.",
      "recap": "s[len(s)] מחוץ לטווח.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>s = \"abc\"\nprint(s[3])</code></pre>",
      "explanationHtml": "האינדקסים של <code class=\"tok\" dir=\"ltr\">\"abc\"</code> הם 0, 1, 2. <code class=\"tok\" dir=\"ltr\">s[3]</code> מחוץ לטווח, ולכן נזרקת <code class=\"tok\" dir=\"ltr\">IndexError</code>. התו האחרון <code class=\"tok\" dir=\"ltr\">c</code> הוא <code class=\"tok\" dir=\"ltr\">s[2]</code>.",
      "recapHtml": "s[len(s)] מחוץ לטווח."
     },
     {
      "id": "C04-Q4",
      "question": "מה ידפיס הקוד?\n```python\nprint(\"3\" + \"4\", \"3\" * 4)\n```",
      "options": [
       {
        "id": "a",
        "value": "`7 3333`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7 3333</code>"
       },
       {
        "id": "b",
        "value": "`7 12`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7 12</code>"
       },
       {
        "id": "c",
        "value": "`34 12`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">34 12</code>"
       },
       {
        "id": "d",
        "value": "`34 3333`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">34 3333</code>"
       }
      ],
      "correctId": "d",
      "explanation": "שתי מחרוזות עם `+` משורשרות: `34`, לא 7. מחרוזת כפול מספר חוזרת: `3333`, לא 12. פייתון לא ממירה מחרוזת למספר לבד.",
      "recap": "מחרוזות: + משרשר, * חוזר.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(\"3\" + \"4\", \"3\" * 4)</code></pre>",
      "explanationHtml": "שתי מחרוזות עם <code class=\"tok\" dir=\"ltr\">+</code> משורשרות: <code class=\"tok\" dir=\"ltr\">34</code>, לא 7. מחרוזת כפול מספר חוזרת: <code class=\"tok\" dir=\"ltr\">3333</code>, לא 12. פייתון לא ממירה מחרוזת למספר לבד.",
      "recapHtml": "מחרוזות: + משרשר, * חוזר."
     },
     {
      "id": "C04-Q5",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\nprint(len(\"a b c\"))\n```",
       "answer": 5,
       "tol": 0,
       "explain": "`len` סופרת כל תו, כולל שני הרווחים: `a`, רווח, `b`, רווח, `c`. סך הכול 5, לא 3.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(len(\"a b c\"))</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">len</code> סופרת כל תו, כולל שני הרווחים: <code class=\"tok\" dir=\"ltr\">a</code>, רווח, <code class=\"tok\" dir=\"ltr\">b</code>, רווח, <code class=\"tok\" dir=\"ltr\">c</code>. סך הכול 5, לא 3."
      },
      "recap": "len סופרת גם רווחים.",
      "recapHtml": "len סופרת גם רווחים."
     },
     {
      "id": "C04-Q6",
      "step": {
       "type": "findbug",
       "prompt": "התוכנית אמורה להדפיס את התו האחרון של המילה (`n`). באיזו שורה הבאג?",
       "code": true,
       "lines": [
        "word = \"python\"",
        "last = word[len(word)]",
        "print(last)"
       ],
       "bugIndex": 1,
       "explain": "האינדקס האחרון הוא `len(word) - 1`, כלומר 5. `word[len(word)]` הוא `word[6]`, מחוץ לטווח, וזורק `IndexError`. אפשר גם `word[-1]`.",
       "promptHtml": "התוכנית אמורה להדפיס את התו האחרון של המילה (<code class=\"tok\" dir=\"ltr\">n</code>). באיזו שורה הבאג?",
       "explainHtml": "האינדקס האחרון הוא <code class=\"tok\" dir=\"ltr\">len(word) - 1</code>, כלומר 5. <code class=\"tok\" dir=\"ltr\">word[len(word)]</code> הוא <code class=\"tok\" dir=\"ltr\">word[6]</code>, מחוץ לטווח, וזורק <code class=\"tok\" dir=\"ltr\">IndexError</code>. אפשר גם <code class=\"tok\" dir=\"ltr\">word[-1]</code>.",
       "linesHtml": [
        "word = \"python\"",
        "last = word[len(word)]",
        "print(last)"
       ]
      },
      "recap": "התו האחרון: s[len(s) - 1] או s[-1].",
      "recapHtml": "התו האחרון: s[len(s) - 1] או s[-1]."
     }
    ]
   },
   {
    "id": "C05",
    "order": 5,
    "icon": "⌨️",
    "title": "input() מחזירה מחרוזת, והמרות",
    "goal": "אחרי השלב הזה אפשר לחזות מה קורה לקלט מ-input(), להמיר אותו נכון ולזהות המרה שנכשלת.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p><code>input()</code> קוראת שורה אחת מהמשתמש ומחזירה <b>תמיד מחרוזת</b>, גם אם הוקלד מספר.</p>\n    <pre><code>x = input()        # המשתמש הקליד 7\nprint(x * 2)       # 77   (מחרוזת כפול 2)\nn = int(input())   # המשתמש הקליד 7\nprint(n * 2)       # 14</code></pre>\n    <h3>המרות</h3>\n    <table><thead><tr><th>ביטוי</th><th>תוצאה</th></tr></thead>\n    <tbody><tr><td><code>int(\"12\")</code></td><td><code>12</code></td></tr>\n    <tr><td><code>int(3.9)</code></td><td><code>3</code> (חותך, לא מעגל)</td></tr>\n    <tr><td><code>float(\"2.5\")</code></td><td><code>2.5</code></td></tr>\n    <tr><td><code>str(4) + \"1\"</code></td><td><code>\"41\"</code></td></tr>\n    <tr><td><code>int(\"3.5\")</code></td><td><code>ValueError</code></td></tr>\n    <tr><td><code>\"5\" + 5</code></td><td><code>TypeError</code></td></tr></tbody></table>\n    <div class=\"lesson-rule\">🔑 <code>ValueError</code>: הטיפוס נכון אבל הערך לא ניתן להמרה (<code>int(\"abc\")</code>, <code>int(\"3.5\")</code>). <code>TypeError</code>: פעולה בין טיפוסים שלא מתאימים (<code>\"5\" + 5</code>).</div>\n    <div class=\"lesson-trap\">⚠️ <code>int</code> של מחרוזת עם נקודה עשרונית נכשל. ממירים קודם ל-<code>float</code>: <code>int(float(\"3.5\"))</code> הוא 3.</div>"
    },
    "questions": [
     {
      "id": "C05-Q1",
      "question": "הקלט מהמשתמש (שורה אחרי שורה): `4`\nמה ידפיס הקוד?\n```python\nx = input()\nprint(x * 2)\n```",
      "options": [
       {
        "id": "a",
        "value": "`4 4`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 4</code>"
       },
       {
        "id": "b",
        "value": "שגיאה: `TypeError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">TypeError</code>"
       },
       {
        "id": "c",
        "value": "`8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8</code>"
       },
       {
        "id": "d",
        "value": "`44`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">44</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`input()` מחזירה את המחרוזת `\"4\"`, ומחרוזת כפול 2 חוזרת פעמיים: `44`. כדי לקבל 8 צריך `int(input())`. אין שגיאה: מחרוזת כפול מספר שלם היא פעולה חוקית.",
      "recap": "input() מחזירה מחרוזת.",
      "questionHtml": "הקלט מהמשתמש (שורה אחרי שורה): <code class=\"tok\" dir=\"ltr\">4</code><br>מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = input()\nprint(x * 2)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">input()</code> מחזירה את המחרוזת <code class=\"tok\" dir=\"ltr\">\"4\"</code>, ומחרוזת כפול 2 חוזרת פעמיים: <code class=\"tok\" dir=\"ltr\">44</code>. כדי לקבל 8 צריך <code class=\"tok\" dir=\"ltr\">int(input())</code>. אין שגיאה: מחרוזת כפול מספר שלם היא פעולה חוקית.",
      "recapHtml": "input() מחזירה מחרוזת."
     },
     {
      "id": "C05-Q2",
      "question": "הקלט מהמשתמש (שורה אחרי שורה): `4`\nמה ידפיס הקוד?\n```python\nx = int(input())\nprint(x * 2)\n```",
      "options": [
       {
        "id": "a",
        "value": "`4`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4</code>"
       },
       {
        "id": "b",
        "value": "שגיאה: `ValueError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">ValueError</code>"
       },
       {
        "id": "c",
        "value": "`44`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">44</code>"
       },
       {
        "id": "d",
        "value": "`8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`int` ממירה את `\"4\"` למספר 4, ולכן `x * 2` הוא 8. `44` היה יוצא בלי ההמרה.",
      "recap": "int(input()) נותן מספר.",
      "questionHtml": "הקלט מהמשתמש (שורה אחרי שורה): <code class=\"tok\" dir=\"ltr\">4</code><br>מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = int(input())\nprint(x * 2)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">int</code> ממירה את <code class=\"tok\" dir=\"ltr\">\"4\"</code> למספר 4, ולכן <code class=\"tok\" dir=\"ltr\">x * 2</code> הוא 8. <code class=\"tok\" dir=\"ltr\">44</code> היה יוצא בלי ההמרה.",
      "recapHtml": "int(input()) נותן מספר."
     },
     {
      "id": "C05-Q3",
      "question": "מה ידפיס הקוד?\n```python\nprint(float(\"2.5\") + 1, int(2.9))\n```",
      "options": [
       {
        "id": "a",
        "value": "`3.5 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3.5 3</code>"
       },
       {
        "id": "b",
        "value": "שגיאה: `ValueError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">ValueError</code>"
       },
       {
        "id": "c",
        "value": "`3.5 2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3.5 2</code>"
       },
       {
        "id": "d",
        "value": "`2.51 2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2.51 2</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`float(\"2.5\")` הוא 2.5, ועוד 1 זה 3.5. `int(2.9)` **חותך** את החלק העשרוני ונותן 2, לא מעגל ל-3. ההמרה של מחרוזת ל-`float` חוקית, ולכן אין שגיאה.",
      "recap": "int של float חותך.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(float(\"2.5\") + 1, int(2.9))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">float(\"2.5\")</code> הוא 2.5, ועוד 1 זה 3.5. <code class=\"tok\" dir=\"ltr\">int(2.9)</code> <strong>חותך</strong> את החלק העשרוני ונותן 2, לא מעגל ל-3. ההמרה של מחרוזת ל-<code class=\"tok\" dir=\"ltr\">float</code> חוקית, ולכן אין שגיאה.",
      "recapHtml": "int של float חותך."
     },
     {
      "id": "C05-Q4",
      "question": "מה ידפיס הקוד?\n```python\nprint(int(\"2.5\"))\n```",
      "options": [
       {
        "id": "a",
        "value": "`3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3</code>"
       },
       {
        "id": "b",
        "value": "שגיאה: `ValueError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">ValueError</code>"
       },
       {
        "id": "c",
        "value": "שגיאה: `TypeError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">TypeError</code>"
       },
       {
        "id": "d",
        "value": "`2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`int` של מחרוזת מקבל רק ספרות של מספר שלם, ו-`\"2.5\"` מכיל נקודה, ולכן נזרקת `ValueError`. הטיפוס (`str`) מותר ל-`int`, ולכן זו לא `TypeError`. כדי לקבל 2: `int(float(\"2.5\"))`.",
      "recap": "int(\"2.5\") הוא ValueError.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(int(\"2.5\"))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">int</code> של מחרוזת מקבל רק ספרות של מספר שלם, ו-<code class=\"tok\" dir=\"ltr\">\"2.5\"</code> מכיל נקודה, ולכן נזרקת <code class=\"tok\" dir=\"ltr\">ValueError</code>. הטיפוס (<code class=\"tok\" dir=\"ltr\">str</code>) מותר ל-<code class=\"tok\" dir=\"ltr\">int</code>, ולכן זו לא <code class=\"tok\" dir=\"ltr\">TypeError</code>. כדי לקבל 2: <code class=\"tok\" dir=\"ltr\">int(float(\"2.5\"))</code>.",
      "recapHtml": "int(\"2.5\") הוא ValueError."
     },
     {
      "id": "C05-Q5",
      "step": {
       "type": "fillblank",
       "prompt": "המשתנה `text` מכיל מחרוזת שהגיעה מ-`input()`. השלימו את השורה כך שיודפס `13`.",
       "code": true,
       "lines": [
        "text = \"12\"",
        "n = ___",
        "print(n + 1)"
       ],
       "blankIndex": 1,
       "options": [
        {
         "id": "a",
         "value": "n = text",
         "type": "text",
         "html": "n = text"
        },
        {
         "id": "b",
         "value": "n = float(text)",
         "type": "text",
         "html": "n = float(text)"
        },
        {
         "id": "c",
         "value": "n = int(text)",
         "type": "text",
         "html": "n = int(text)"
        },
        {
         "id": "d",
         "value": "n = str(text)",
         "type": "text",
         "html": "n = str(text)"
        }
       ],
       "correctId": "c",
       "explain": "רק `int(text)` הופך את `\"12\"` למספר שלם, ו-`n + 1` מדפיס 13. `text` ו-`str(text)` נשארים מחרוזת, ו-`n + 1` זורק `TypeError`. `float(text)` מדפיס `13.0`.",
       "promptHtml": "המשתנה <code class=\"tok\" dir=\"ltr\">text</code> מכיל מחרוזת שהגיעה מ-<code class=\"tok\" dir=\"ltr\">input()</code>. השלימו את השורה כך שיודפס <code class=\"tok\" dir=\"ltr\">13</code>.",
       "explainHtml": "רק <code class=\"tok\" dir=\"ltr\">int(text)</code> הופך את <code class=\"tok\" dir=\"ltr\">\"12\"</code> למספר שלם, ו-<code class=\"tok\" dir=\"ltr\">n + 1</code> מדפיס 13. <code class=\"tok\" dir=\"ltr\">text</code> ו-<code class=\"tok\" dir=\"ltr\">str(text)</code> נשארים מחרוזת, ו-<code class=\"tok\" dir=\"ltr\">n + 1</code> זורק <code class=\"tok\" dir=\"ltr\">TypeError</code>. <code class=\"tok\" dir=\"ltr\">float(text)</code> מדפיס <code class=\"tok\" dir=\"ltr\">13.0</code>.",
       "linesHtml": [
        "text = \"12\"",
        "n = ___",
        "print(n + 1)"
       ]
      },
      "recap": "מחרוזת ממירים ב-int לפני חשבון.",
      "recapHtml": "מחרוזת ממירים ב-int לפני חשבון."
     },
     {
      "id": "C05-Q6",
      "question": "הקלט מהמשתמש (שורה אחרי שורה): `3`, `4`\nמה ידפיס הקוד?\n```python\na = input()\nb = input()\nprint(a + b, int(a) + int(b))\n```",
      "options": [
       {
        "id": "a",
        "value": "`7 7`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7 7</code>"
       },
       {
        "id": "b",
        "value": "`34 7`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">34 7</code>"
       },
       {
        "id": "c",
        "value": "`34 34`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">34 34</code>"
       },
       {
        "id": "d",
        "value": "`7 34`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">7 34</code>"
       }
      ],
      "correctId": "b",
      "explanation": "`a` ו-`b` הן המחרוזות `\"3\"` ו-`\"4\"`, ולכן `a + b` משרשר ל-`34`. אחרי `int` הן מספרים, והחיבור נותן 7.",
      "recap": "שתי מחרוזות מ-input() משורשרות.",
      "questionHtml": "הקלט מהמשתמש (שורה אחרי שורה): <code class=\"tok\" dir=\"ltr\">3</code>, <code class=\"tok\" dir=\"ltr\">4</code><br>מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = input()\nb = input()\nprint(a + b, int(a) + int(b))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">a</code> ו-<code class=\"tok\" dir=\"ltr\">b</code> הן המחרוזות <code class=\"tok\" dir=\"ltr\">\"3\"</code> ו-<code class=\"tok\" dir=\"ltr\">\"4\"</code>, ולכן <code class=\"tok\" dir=\"ltr\">a + b</code> משרשר ל-<code class=\"tok\" dir=\"ltr\">34</code>. אחרי <code class=\"tok\" dir=\"ltr\">int</code> הן מספרים, והחיבור נותן 7.",
      "recapHtml": "שתי מחרוזות מ-input() משורשרות."
     }
    ]
   },
   {
    "id": "C06",
    "order": 6,
    "icon": "🖨️",
    "title": "print: sep, end ו-f-strings",
    "goal": "אחרי השלב הזה אפשר לחזות בדיוק מה print מדפיסה עם כמה ערכים, עם sep ו-end, ועם f-string.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p><code>print(a, b, c)</code> מדפיסה את הערכים עם <b>רווח</b> ביניהם ו<b>ירידת שורה</b> בסוף. אפשר לשנות את שניהם:</p>\n    <ul>\n      <li><code>sep</code>: מה שמודפס <b>בין</b> הערכים (ברירת מחדל: רווח).</li>\n      <li><code>end</code>: מה שמודפס <b>בסוף</b> (ברירת מחדל: ירידת שורה).</li>\n    </ul>\n    <pre><code>print(1, 2, 3, sep=\"-\")   # 1-2-3\nprint(\"a\", end=\"\")\nprint(\"b\")                # ab  (באותה שורה)</code></pre>\n    <h3>f-string</h3>\n    <p>מחרוזת עם <code>f</code> לפני המרכאות: כל ביטוי בתוך <code>{ }</code> מחושב ומוכנס לטקסט.</p>\n    <pre><code>n = 4\nprint(f\"{n} * 2 = {n * 2}\")   # 4 * 2 = 8</code></pre>\n    <div class=\"lesson-rule\">🔑 בתוך <code>{ }</code> הביטוי מחושב לפי הטיפוס שלו: אם <code>x</code> מחרוזת, <code>{x * 2}</code> חוזר על המחרוזת.</div>\n    <div class=\"lesson-trap\">⚠️ <code>end</code> משפיע רק על ה-<code>print</code> שבה הוא נכתב. ה-<code>print</code> הבאה ממשיכה באותה שורה.</div>"
    },
    "questions": [
     {
      "id": "C06-Q1",
      "question": "מה ידפיס הקוד?\n```python\nprint(\"a\", \"b\", \"c\", sep=\"\")\n```",
      "options": [
       {
        "id": "a",
        "value": "`a b c`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">a b c</code>"
       },
       {
        "id": "b",
        "value": "`a`\n`b`\n`c`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">a</code><br><code class=\"tok\" dir=\"ltr\">b</code><br><code class=\"tok\" dir=\"ltr\">c</code>"
       },
       {
        "id": "c",
        "value": "`abc`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">abc</code>"
       },
       {
        "id": "d",
        "value": "`a,b,c`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">a,b,c</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`sep=\"\"` אומר שבין הערכים לא מודפס כלום, ולכן `abc`. בלי `sep` היה מודפס `a b c`.",
      "recap": "sep קובע מה בין הערכים.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(\"a\", \"b\", \"c\", sep=\"\")</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">sep=\"\"</code> אומר שבין הערכים לא מודפס כלום, ולכן <code class=\"tok\" dir=\"ltr\">abc</code>. בלי <code class=\"tok\" dir=\"ltr\">sep</code> היה מודפס <code class=\"tok\" dir=\"ltr\">a b c</code>.",
      "recapHtml": "sep קובע מה בין הערכים."
     },
     {
      "id": "C06-Q2",
      "question": "מה ידפיס הקוד?\n```python\nprint(1, 2, 3, sep=\", \")\n```",
      "options": [
       {
        "id": "a",
        "value": "`(1, 2, 3)`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">(1, 2, 3)</code>"
       },
       {
        "id": "b",
        "value": "`1,2,3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1,2,3</code>"
       },
       {
        "id": "c",
        "value": "`1 2 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1 2 3</code>"
       },
       {
        "id": "d",
        "value": "`1, 2, 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1, 2, 3</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`sep` הוא פסיק ורווח, ולכן הוא מודפס בין כל שני ערכים: `1, 2, 3`. אין סוגריים, כי מודפסים שלושה ערכים ולא tuple.",
      "recap": "sep מודפס בין כל שני ערכים.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(1, 2, 3, sep=\", \")</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">sep</code> הוא פסיק ורווח, ולכן הוא מודפס בין כל שני ערכים: <code class=\"tok\" dir=\"ltr\">1, 2, 3</code>. אין סוגריים, כי מודפסים שלושה ערכים ולא tuple.",
      "recapHtml": "sep מודפס בין כל שני ערכים."
     },
     {
      "id": "C06-Q3",
      "question": "מה ידפיס הקוד?\n```python\nprint(\"x\", end=\"-\")\nprint(\"y\")\n```",
      "options": [
       {
        "id": "a",
        "value": "`x-`\n`y`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">x-</code><br><code class=\"tok\" dir=\"ltr\">y</code>"
       },
       {
        "id": "b",
        "value": "`x-y`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">x-y</code>"
       },
       {
        "id": "c",
        "value": "`x -y`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">x -y</code>"
       },
       {
        "id": "d",
        "value": "`x`\n`y`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">x</code><br><code class=\"tok\" dir=\"ltr\">y</code>"
       }
      ],
      "correctId": "b",
      "explanation": "ה-`print` הראשונה מסיימת ב-`-` במקום ירידת שורה, ולכן ה-`print` השנייה ממשיכה באותה שורה: `x-y`.",
      "recap": "end מחליף את ירידת השורה.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(\"x\", end=\"-\")\nprint(\"y\")</code></pre>",
      "explanationHtml": "ה-<code class=\"tok\" dir=\"ltr\">print</code> הראשונה מסיימת ב-<code class=\"tok\" dir=\"ltr\">-</code> במקום ירידת שורה, ולכן ה-<code class=\"tok\" dir=\"ltr\">print</code> השנייה ממשיכה באותה שורה: <code class=\"tok\" dir=\"ltr\">x-y</code>.",
      "recapHtml": "end מחליף את ירידת השורה."
     },
     {
      "id": "C06-Q4",
      "question": "מה ידפיס הקוד?\n```python\nn = 3\nprint(f\"{n} + {n} = {n + n}\")\n```",
      "options": [
       {
        "id": "a",
        "value": "`{n} + {n} = {n + n}`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">{n} + {n} = {n + n}</code>"
       },
       {
        "id": "b",
        "value": "`n + n = 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">n + n = 6</code>"
       },
       {
        "id": "c",
        "value": "`3 + 3 = 33`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 + 3 = 33</code>"
       },
       {
        "id": "d",
        "value": "`3 + 3 = 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3 + 3 = 6</code>"
       }
      ],
      "correctId": "d",
      "explanation": "ב-f-string כל `{ }` מחושב: `n` הוא 3, ו-`n + n` הוא 6 (מספרים, לכן חיבור). בלי ה-`f` היו מודפסים הסוגריים המסולסלים כמו שהם.",
      "recap": "f-string מחשב את מה שבתוך { }.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>n = 3\nprint(f\"{n} + {n} = {n + n}\")</code></pre>",
      "explanationHtml": "ב-f-string כל <code class=\"tok\" dir=\"ltr\">{ }</code> מחושב: <code class=\"tok\" dir=\"ltr\">n</code> הוא 3, ו-<code class=\"tok\" dir=\"ltr\">n + n</code> הוא 6 (מספרים, לכן חיבור). בלי ה-<code class=\"tok\" dir=\"ltr\">f</code> היו מודפסים הסוגריים המסולסלים כמו שהם.",
      "recapHtml": "f-string מחשב את מה שבתוך { }."
     },
     {
      "id": "C06-Q5",
      "question": "הקלט מהמשתמש (שורה אחרי שורה): `5`\nמה ידפיס הקוד?\n```python\nx = input()\nprint(f\"{x}{x}\", f\"{int(x) * 2}\")\n```",
      "options": [
       {
        "id": "a",
        "value": "`55 55`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">55 55</code>"
       },
       {
        "id": "b",
        "value": "`10 10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10 10</code>"
       },
       {
        "id": "c",
        "value": "`5 5 10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5 5 10</code>"
       },
       {
        "id": "d",
        "value": "`55 10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">55 10</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`x` הוא המחרוזת `\"5\"`. `{x}{x}` מצמיד אותה פעמיים: `55`. `{int(x) * 2}` מחשב מספר: 10. בין שני הערכים `print` שמה רווח.",
      "recap": "בתוך { } הטיפוס קובע את הפעולה.",
      "questionHtml": "הקלט מהמשתמש (שורה אחרי שורה): <code class=\"tok\" dir=\"ltr\">5</code><br>מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = input()\nprint(f\"{x}{x}\", f\"{int(x) * 2}\")</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">x</code> הוא המחרוזת <code class=\"tok\" dir=\"ltr\">\"5\"</code>. <code class=\"tok\" dir=\"ltr\">{x}{x}</code> מצמיד אותה פעמיים: <code class=\"tok\" dir=\"ltr\">55</code>. <code class=\"tok\" dir=\"ltr\">{int(x) * 2}</code> מחשב מספר: 10. בין שני הערכים <code class=\"tok\" dir=\"ltr\">print</code> שמה רווח.",
      "recapHtml": "בתוך { } הטיפוס קובע את הפעולה."
     },
     {
      "id": "C06-Q6",
      "question": "מה ידפיס הקוד?\n```python\nprint(\"a\", \"b\", sep=\"*\", end=\"!\")\nprint(\"c\", end=\"?\")\nprint()\n```",
      "options": [
       {
        "id": "a",
        "value": "`a*b*!c?`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">a*b*!c?</code>"
       },
       {
        "id": "b",
        "value": "`a*b!`\n`c?`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">a*b!</code><br><code class=\"tok\" dir=\"ltr\">c?</code>"
       },
       {
        "id": "c",
        "value": "`a*b!c?`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">a*b!c?</code>"
       },
       {
        "id": "d",
        "value": "`a b!c?`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">a b!c?</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`sep=\"*\"` שם כוכבית רק **בין** `a` ל-`b`, ו-`end=\"!\"` מחליף את ירידת השורה. ה-`print` השנייה ממשיכה באותה שורה ומסיימת ב-`?`, וה-`print()` האחרונה רק יורדת שורה. כל הפלט בשורה אחת: `a*b!c?`.",
      "recap": "sep בין ערכים, end בסוף, באותה שורה.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>print(\"a\", \"b\", sep=\"*\", end=\"!\")\nprint(\"c\", end=\"?\")\nprint()</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">sep=\"*\"</code> שם כוכבית רק <strong>בין</strong> <code class=\"tok\" dir=\"ltr\">a</code> ל-<code class=\"tok\" dir=\"ltr\">b</code>, ו-<code class=\"tok\" dir=\"ltr\">end=\"!\"</code> מחליף את ירידת השורה. ה-<code class=\"tok\" dir=\"ltr\">print</code> השנייה ממשיכה באותה שורה ומסיימת ב-<code class=\"tok\" dir=\"ltr\">?</code>, וה-<code class=\"tok\" dir=\"ltr\">print()</code> האחרונה רק יורדת שורה. כל הפלט בשורה אחת: <code class=\"tok\" dir=\"ltr\">a*b!c?</code>.",
      "recapHtml": "sep בין ערכים, end בסוף, באותה שורה."
     }
    ]
   },
   {
    "id": "C07",
    "order": 7,
    "icon": "🔍",
    "title": "PRIMM: מעקב מלא אחר תוכנית",
    "goal": "אחרי השלב הזה אפשר לבנות טבלת מעקב לתוכנית קצרה עם קלט, חשבון והדפסה, ולמצוא בה באג.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p><b>PRIMM</b>: <b>P</b>redict (חזו), <b>R</b>un (הריצו), <b>I</b>nvestigate (חקרו), <b>M</b>odify (שנו), <b>M</b>ake (צרו). במבחן עושים את החיזוי ביד, עם <b>טבלת מעקב</b>.</p>\n    <h3>מתכון</h3>\n    <ul>\n      <li>עמודה לכל משתנה, שורה לכל פקודה.</li>\n      <li>בכל השמה מחשבים את הצד הימני עם הערכים <b>הנוכחיים</b>, ורושמים את הערך החדש.</li>\n      <li>רושמים גם את <b>הטיפוס</b> כשיש <code>input()</code> או המרה: <code>\"7\"</code> ו-<code>7</code> מתנהגים אחרת.</li>\n      <li>ב-<code>print</code> מפעילים <code>sep</code> ו-<code>end</code>.</li>\n    </ul>\n    <table><thead><tr><th>שורה</th><th>קוד</th><th>t</th><th>h</th><th>m</th></tr></thead>\n    <tbody><tr><td>1</td><td><code>t = 3725</code></td><td>3725</td><td></td><td></td></tr>\n    <tr><td>2</td><td><code>h = t // 3600</code></td><td>3725</td><td>1</td><td></td></tr>\n    <tr><td>3</td><td><code>t = t % 3600</code></td><td>125</td><td>1</td><td></td></tr>\n    <tr><td>4</td><td><code>m = t // 60</code></td><td>125</td><td>1</td><td>2</td></tr></tbody></table>\n    <div class=\"lesson-ex\">דוגמה: אחרי ארבע השורות <code>print(h, m, t % 60)</code> מדפיסה <code>1 2 5</code>.</div>\n    <div class=\"lesson-rule\">🔑 משתנה שמשנה ערך באמצע: כל שורה אחרי השינוי רואה את הערך החדש.</div>"
    },
    "questions": [
     {
      "id": "C07-Q1",
      "question": "מה ידפיס הקוד?\n```python\nx = 7\ny = x // 2\nx = x - y\ny = y * x\nprint(x, y)\n```",
      "options": [
       {
        "id": "a",
        "value": "`3.5 12`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3.5 12</code>"
       },
       {
        "id": "b",
        "value": "`4 21`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 21</code>"
       },
       {
        "id": "c",
        "value": "`4 3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 3</code>"
       },
       {
        "id": "d",
        "value": "`4 12`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">4 12</code>"
       }
      ],
      "correctId": "d",
      "explanation": "מעקב: `y = 7 // 2` = 3; `x = 7 - 3` = 4; `y = 3 * 4` = 12 (עם `x` החדש). התשובה `4 21` משתמשת ב-`x` הישן (7), ו-`3.5` היה יוצא מ-`/`.",
      "recap": "כל שורה משתמשת בערכים הנוכחיים.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>x = 7\ny = x // 2\nx = x - y\ny = y * x\nprint(x, y)</code></pre>",
      "explanationHtml": "מעקב: <code class=\"tok\" dir=\"ltr\">y = 7 // 2</code> = 3; <code class=\"tok\" dir=\"ltr\">x = 7 - 3</code> = 4; <code class=\"tok\" dir=\"ltr\">y = 3 * 4</code> = 12 (עם <code class=\"tok\" dir=\"ltr\">x</code> החדש). התשובה <code class=\"tok\" dir=\"ltr\">4 21</code> משתמשת ב-<code class=\"tok\" dir=\"ltr\">x</code> הישן (7), ו-<code class=\"tok\" dir=\"ltr\">3.5</code> היה יוצא מ-<code class=\"tok\" dir=\"ltr\">/</code>.",
      "recapHtml": "כל שורה משתמשת בערכים הנוכחיים."
     },
     {
      "id": "C07-Q2",
      "step": {
       "type": "numeric",
       "prompt": "מה ערכו של `b` בסוף התוכנית?\n```python\na = 5\nb = a * 2\na = b - a\nb = b + a\n```",
       "answer": 15,
       "tol": 0,
       "explain": "מעקב: `b = 10`; `a = 10 - 5 = 5`; `b = 10 + 5 = 15`.",
       "promptHtml": "מה ערכו של <code class=\"tok\" dir=\"ltr\">b</code> בסוף התוכנית?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = 5\nb = a * 2\na = b - a\nb = b + a</code></pre>",
       "explainHtml": "מעקב: <code class=\"tok\" dir=\"ltr\">b = 10</code>; <code class=\"tok\" dir=\"ltr\">a = 10 - 5 = 5</code>; <code class=\"tok\" dir=\"ltr\">b = 10 + 5 = 15</code>."
      },
      "recap": "טבלת מעקב: שורה לכל פקודה.",
      "recapHtml": "טבלת מעקב: שורה לכל פקודה."
     },
     {
      "id": "C07-Q3",
      "question": "הקלט מהמשתמש (שורה אחרי שורה): `125`\nמה ידפיס הקוד?\n```python\ns = int(input())\nm = s // 60\ns = s % 60\nprint(f\"{m}:{s}\")\n```",
      "options": [
       {
        "id": "a",
        "value": "`2:05`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2:05</code>"
       },
       {
        "id": "b",
        "value": "`2.08:5`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2.08:5</code>"
       },
       {
        "id": "c",
        "value": "`2:125`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2:125</code>"
       },
       {
        "id": "d",
        "value": "`2:5`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2:5</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`s` הוא 125. `m = 125 // 60` = 2, ואחר כך `s = 125 % 60` = 5. ה-f-string מדפיסה את המספר כמו שהוא, בלי אפס מוביל: `2:5`. `2:125` שוכח ש-`s` השתנה בשורה 3.",
      "recap": "אחרי s = s % 60 הערך הישן אבד.",
      "questionHtml": "הקלט מהמשתמש (שורה אחרי שורה): <code class=\"tok\" dir=\"ltr\">125</code><br>מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>s = int(input())\nm = s // 60\ns = s % 60\nprint(f\"{m}:{s}\")</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">s</code> הוא 125. <code class=\"tok\" dir=\"ltr\">m = 125 // 60</code> = 2, ואחר כך <code class=\"tok\" dir=\"ltr\">s = 125 % 60</code> = 5. ה-f-string מדפיסה את המספר כמו שהוא, בלי אפס מוביל: <code class=\"tok\" dir=\"ltr\">2:5</code>. <code class=\"tok\" dir=\"ltr\">2:125</code> שוכח ש-<code class=\"tok\" dir=\"ltr\">s</code> השתנה בשורה 3.",
      "recapHtml": "אחרי s = s % 60 הערך הישן אבד."
     },
     {
      "id": "C07-Q4",
      "step": {
       "type": "findbug",
       "prompt": "התוכנית אמורה להדפיס את הממוצע של שני המספרים (`7.5`). באיזו שורה הבאג?",
       "code": true,
       "lines": [
        "a = int(\"6\")",
        "b = int(\"9\")",
        "avg = a + b / 2",
        "print(avg)"
       ],
       "bugIndex": 2,
       "explain": "`/` חזק מ-`+`, ולכן בשורה 3 מחושב $6 + 4.5 = 10.5$. צריך סוגריים: `(a + b) / 2`. ההמרות בשורות 1-2 תקינות.",
       "promptHtml": "התוכנית אמורה להדפיס את הממוצע של שני המספרים (<code class=\"tok\" dir=\"ltr\">7.5</code>). באיזו שורה הבאג?",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">/</code> חזק מ-<code class=\"tok\" dir=\"ltr\">+</code>, ולכן בשורה 3 מחושב <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>6</mn><mo>+</mo><mn>4.5</mn><mo>=</mo><mn>10.5</mn></mrow><annotation encoding=\"application/x-tex\">6 + 4.5 = 10.5</annotation></semantics></math></span>. צריך סוגריים: <code class=\"tok\" dir=\"ltr\">(a + b) / 2</code>. ההמרות בשורות 1-2 תקינות.",
       "linesHtml": [
        "a = int(\"6\")",
        "b = int(\"9\")",
        "avg = a + b / 2",
        "print(avg)"
       ]
      },
      "recap": "ממוצע: (a + b) / 2, עם סוגריים.",
      "recapHtml": "ממוצע: (a + b) / 2, עם סוגריים."
     },
     {
      "id": "C07-Q5",
      "step": {
       "type": "order",
       "prompt": "סדרו את השורות כך שהתוכנית תדפיס את ספרת האחדות ואת ספרת העשרות של 4827 (`7 2`).",
       "lines": [
        "n = 4827",
        "last = n % 10",
        "n = n // 10",
        "second = n % 10",
        "print(last, second)"
       ],
       "explain": "`last` חייב להיקבע **לפני** ש-`n` מאבד את ספרת האחדות, ו-`second` רק **אחרי** `n = n // 10`. בסדר אחר אחת הספרות יוצאת שגויה.",
       "code": true,
       "promptHtml": "סדרו את השורות כך שהתוכנית תדפיס את ספרת האחדות ואת ספרת העשרות של 4827 (<code class=\"tok\" dir=\"ltr\">7 2</code>).",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">last</code> חייב להיקבע <strong>לפני</strong> ש-<code class=\"tok\" dir=\"ltr\">n</code> מאבד את ספרת האחדות, ו-<code class=\"tok\" dir=\"ltr\">second</code> רק <strong>אחרי</strong> <code class=\"tok\" dir=\"ltr\">n = n // 10</code>. בסדר אחר אחת הספרות יוצאת שגויה.",
       "linesHtml": [
        "n = 4827",
        "last = n % 10",
        "n = n // 10",
        "second = n % 10",
        "print(last, second)"
       ]
      },
      "recap": "מסדרים לפי מה שכל שורה צריכה.",
      "recapHtml": "מסדרים לפי מה שכל שורה צריכה."
     },
     {
      "id": "C07-Q6",
      "question": "מה ידפיס הקוד?\n```python\na = \"3\"\nb = int(a) * 2\na = a * b\nprint(a, len(a), b)\n```",
      "options": [
       {
        "id": "a",
        "value": "`33 2 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">33 2 6</code>"
       },
       {
        "id": "b",
        "value": "`333333 6 18`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">333333 6 18</code>"
       },
       {
        "id": "c",
        "value": "`18 2 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">18 2 6</code>"
       },
       {
        "id": "d",
        "value": "`333333 6 6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">333333 6 6</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`b = 3 * 2` = 6 (מספר). `a` נשאר מחרוזת, ולכן `a * b` חוזר על `\"3\"` שש פעמים: `333333`, באורך 6. התשובה `18` מניחה ש-`a` מספר.",
      "recap": "מחרוזת כפול מספר חוזרת; עוקבים גם אחרי טיפוס.",
      "questionHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>a = \"3\"\nb = int(a) * 2\na = a * b\nprint(a, len(a), b)</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">b = 3 * 2</code> = 6 (מספר). <code class=\"tok\" dir=\"ltr\">a</code> נשאר מחרוזת, ולכן <code class=\"tok\" dir=\"ltr\">a * b</code> חוזר על <code class=\"tok\" dir=\"ltr\">\"3\"</code> שש פעמים: <code class=\"tok\" dir=\"ltr\">333333</code>, באורך 6. התשובה <code class=\"tok\" dir=\"ltr\">18</code> מניחה ש-<code class=\"tok\" dir=\"ltr\">a</code> מספר.",
      "recapHtml": "מחרוזת כפול מספר חוזרת; עוקבים גם אחרי טיפוס."
     }
    ]
   },
   {
    "id": "C08",
    "order": 8,
    "icon": "🏆",
    "title": "אתגר הסיום: חזו את הפלט",
    "goal": "אחרי השלב הזה אפשר לפתור שאלות \"מה ידפיס הקוד\" בסגנון מבחן על חשבון, טיפוסים, קלט והדפסה.",
    "source": "ai-verified",
    "boss": true,
    "lesson": {
     "html": "\n    <p>אתגר סיום: שש שאלות בסגנון מבחן מהמאגר. לפני כל תשובה, חזו את הפלט ביד:</p>\n    <ul>\n      <li><code>//</code> מעגל כלפי מטה, גם בשליליים; <code>**</code> מימין לשמאל וחזק ממינוס אונרי.</li>\n      <li>מחרוזת ועוד מספר: <code>TypeError</code>.</li>\n      <li><code>input()</code> מחזירה מחרוזת; <code>int</code> רק כשממירים במפורש.</li>\n      <li><code>sep</code> בין ערכים, <code>end</code> בסוף.</li>\n      <li>בבאג: עוקבים אחרי הקוד שורה אחר שורה ומשווים לפלט הרצוי.</li>\n    </ul>\n    <div class=\"lesson-rule\">🔑 PRIMM: קודם חוזים, רק אחר כך בוחרים.</div>"
    },
    "questions": [
     {
      "bankId": "SAMP-04-Q7",
      "recap": "// מעגל כלפי מטה; השארית עם סימן המחלק.",
      "recapHtml": "// מעגל כלפי מטה; השארית עם סימן המחלק."
     },
     {
      "bankId": "SAMP-04-Q8",
      "recap": "** מימין לשמאל וחזק ממינוס אונרי.",
      "recapHtml": "** מימין לשמאל וחזק ממינוס אונרי."
     },
     {
      "bankId": "SAMP-04-Q12",
      "recap": "מחרוזת ועוד מספר: TypeError.",
      "recapHtml": "מחרוזת ועוד מספר: TypeError."
     },
     {
      "bankId": "SAMP-04-Q16",
      "recap": "input() מחזירה מחרוזת; int רק במפורש.",
      "recapHtml": "input() מחזירה מחרוזת; int רק במפורש."
     },
     {
      "bankId": "SAMP-04-Q17",
      "recap": "sep בין ערכים, end בסוף.",
      "recapHtml": "sep בין ערכים, end בסוף."
     },
     {
      "bankId": "SAMP-04-Q21",
      "recap": "עוקבים שורה אחר שורה עד שהפלט נשבר.",
      "recapHtml": "עוקבים שורה אחר שורה עד שהפלט נשבר."
     }
    ]
   }
  ]
 },
 "recursion": {
  "levels": [
   {
    "id": "C01",
    "order": 1,
    "icon": "🧱",
    "title": "מקרה בסיס וצעד רקורסיבי",
    "goal": "אחרי השלב הזה אפשר לזהות את מקרה הבסיס ואת הצעד בפונקציה רקורסיבית ולחשב את ערכה על קלט קטן.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>פונקציה <b>רקורסיבית</b> קוראת לעצמה. יש לה תמיד שני חלקים:</p>\n    <ul><li><b>מקרה בסיס</b>: קלט קטן שהתשובה עליו ידועה מיד, בלי קריאה נוספת.</li>\n    <li><b>צעד רקורסיבי</b>: פותרים את הבעיה בעזרת אותה פונקציה על קלט <b>קטן יותר</b>, שמתקרב למקרה הבסיס.</li></ul>\n    <pre><code>def sum_to(n):\n    if n == 0:\n        return 0\n    return n + sum_to(n - 1)\n\nprint(sum_to(4))</code></pre>\n    <p>הפלט:</p><pre><code>10</code></pre>\n    <div class=\"lesson-ex\">פריסה: <code>sum_to(4) = 4 + sum_to(3) = 4 + 3 + sum_to(2) = 4 + 3 + 2 + 1 + sum_to(0) = 4 + 3 + 2 + 1 + 0 = 10</code>.</div>\n    <div class=\"lesson-rule\">🔑 מתכון: מצאו את מקרה הבסיס, כתבו את שרשרת הקריאות עד אליו, ואז חברו את התוצאות בדרך חזרה.</div>\n    <div class=\"lesson-trap\">⚠️ <code>return</code> של הקריאה הפנימית חוזר רק לקורא שלה. כדי שהערך יגיע עד למעלה, גם הצעד צריך <code>return</code>.</div>"
    },
    "questions": [
     {
      "id": "C01-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef count(n):\n    if n == 0:\n        return 0\n    return 1 + count(n - 1)\n\nprint(count(5))\n```",
      "options": [
       {
        "id": "a",
        "value": "`5`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">5</code>"
       },
       {
        "id": "b",
        "value": "`6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">6</code>"
       },
       {
        "id": "c",
        "value": "`15`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">15</code>"
       },
       {
        "id": "d",
        "value": "`0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0</code>"
       }
      ],
      "correctId": "a",
      "explanation": "כל קריאה מוסיפה 1 ומקטינה את `n` ב-1. יש 5 קריאות עם צעד (5, 4, 3, 2, 1) ואחריהן מקרה הבסיס שמחזיר 0: סך הכול 5. `15` הוא $5+4+3+2+1$, אבל כאן מוסיפים 1 ולא `n`.",
      "recap": "count מוסיפה 1 לכל צעד עד הבסיס.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def count(n):\n    if n == 0:\n        return 0\n    return 1 + count(n - 1)\n\nprint(count(5))</code></pre>",
      "explanationHtml": "כל קריאה מוסיפה 1 ומקטינה את <code class=\"tok\" dir=\"ltr\">n</code> ב-1. יש 5 קריאות עם צעד (5, 4, 3, 2, 1) ואחריהן מקרה הבסיס שמחזיר 0: סך הכול 5. <code class=\"tok\" dir=\"ltr\">15</code> הוא <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>5</mn><mo>+</mo><mn>4</mn><mo>+</mo><mn>3</mn><mo>+</mo><mn>2</mn><mo>+</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">5+4+3+2+1</annotation></semantics></math></span>, אבל כאן מוסיפים 1 ולא <code class=\"tok\" dir=\"ltr\">n</code>.",
      "recapHtml": "count מוסיפה 1 לכל צעד עד הבסיס."
     },
     {
      "id": "C01-Q2",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ndef s(n):\n    if n <= 0:\n        return 0\n    return n + s(n - 2)\n\nprint(s(7))\n```",
       "answer": 16,
       "tol": 0,
       "explain": "הקריאות הן `s(7)`, `s(5)`, `s(3)`, `s(1)` ואז `s(-1)`, שהיא מקרה בסיס (`n <= 0`) ומחזירה 0. הסכום: $7+5+3+1+0=16$.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def s(n):\n    if n &lt;= 0:\n        return 0\n    return n + s(n - 2)\n\nprint(s(7))</code></pre>",
       "explainHtml": "הקריאות הן <code class=\"tok\" dir=\"ltr\">s(7)</code>, <code class=\"tok\" dir=\"ltr\">s(5)</code>, <code class=\"tok\" dir=\"ltr\">s(3)</code>, <code class=\"tok\" dir=\"ltr\">s(1)</code> ואז <code class=\"tok\" dir=\"ltr\">s(-1)</code>, שהיא מקרה בסיס (<code class=\"tok\" dir=\"ltr\">n &lt;= 0</code>) ומחזירה 0. הסכום: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>7</mn><mo>+</mo><mn>5</mn><mo>+</mo><mn>3</mn><mo>+</mo><mn>1</mn><mo>+</mo><mn>0</mn><mo>=</mo><mn>16</mn></mrow><annotation encoding=\"application/x-tex\">7+5+3+1+0=16</annotation></semantics></math></span>."
      },
      "recap": "קפיצה ב-2: מקרה הבסיס צריך לתפוס גם מספרים שליליים.",
      "recapHtml": "קפיצה ב-2: מקרה הבסיס צריך לתפוס גם מספרים שליליים."
     },
     {
      "id": "C01-Q3",
      "step": {
       "type": "fillblank",
       "prompt": "השלימו את מקרה הבסיס כך ש-`mult(a, b)` תחזיר $a\\cdot b$ עבור $b\\ge 0$ שלם, בעזרת חיבורים בלבד.",
       "lines": [
        "def mult(a, b):",
        "    if b == 0:",
        "        ___",
        "    return a + mult(a, b - 1)"
       ],
       "blankIndex": 2,
       "options": [
        {
         "id": "a",
         "value": "        return b - 1",
         "type": "text",
         "html": "        return b - 1"
        },
        {
         "id": "b",
         "value": "        return 0",
         "type": "text",
         "html": "        return 0"
        },
        {
         "id": "c",
         "value": "        return 1",
         "type": "text",
         "html": "        return 1"
        },
        {
         "id": "d",
         "value": "        return a",
         "type": "text",
         "html": "        return a"
        }
       ],
       "correctId": "b",
       "code": true,
       "explain": "$a\\cdot 0=0$, וכל צעד מוסיף `a` אחד, כך שאחרי `b` צעדים מקבלים $a\\cdot b$. `return a` מוסיף `a` מיותר, ו-`return 1` מוסיף 1 מיותר לכל תוצאה.",
       "promptHtml": "השלימו את מקרה הבסיס כך ש-<code class=\"tok\" dir=\"ltr\">mult(a, b)</code> תחזיר <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>a</mi><mo>⋅</mo><mi>b</mi></mrow><annotation encoding=\"application/x-tex\">a\\cdot b</annotation></semantics></math></span> עבור <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>b</mi><mo>≥</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">b\\ge 0</annotation></semantics></math></span> שלם, בעזרת חיבורים בלבד.",
       "explainHtml": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>a</mi><mo>⋅</mo><mn>0</mn><mo>=</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">a\\cdot 0=0</annotation></semantics></math></span>, וכל צעד מוסיף <code class=\"tok\" dir=\"ltr\">a</code> אחד, כך שאחרי <code class=\"tok\" dir=\"ltr\">b</code> צעדים מקבלים <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>a</mi><mo>⋅</mo><mi>b</mi></mrow><annotation encoding=\"application/x-tex\">a\\cdot b</annotation></semantics></math></span>. <code class=\"tok\" dir=\"ltr\">return a</code> מוסיף <code class=\"tok\" dir=\"ltr\">a</code> מיותר, ו-<code class=\"tok\" dir=\"ltr\">return 1</code> מוסיף 1 מיותר לכל תוצאה.",
       "linesHtml": [
        "def mult(a, b):",
        "    if b == 0:",
        "        ___",
        "    return a + mult(a, b - 1)"
       ]
      },
      "recap": "מקרה הבסיס הוא התשובה לקלט הקטן ביותר.",
      "recapHtml": "מקרה הבסיס הוא התשובה לקלט הקטן ביותר."
     },
     {
      "id": "C01-Q4",
      "step": {
       "type": "order",
       "prompt": "סדרו את השורות לפונקציה רקורסיבית `digits(n)` שמחזירה כמה ספרות יש למספר שלם $n\\ge 0$ (למשל `digits(345)` מחזירה 3).",
       "lines": [
        "def digits(n):",
        "    if n < 10:",
        "        return 1",
        "    return 1 + digits(n // 10)"
       ],
       "code": true,
       "explain": "מקרה הבסיס (מספר חד-ספרתי) נבדק **לפני** הקריאה הרקורסיבית; אחרת הקריאות לא נעצרות. הצעד מוריד ספרה אחת עם `n // 10` ומוסיף 1.",
       "promptHtml": "סדרו את השורות לפונקציה רקורסיבית <code class=\"tok\" dir=\"ltr\">digits(n)</code> שמחזירה כמה ספרות יש למספר שלם <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>≥</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">n\\ge 0</annotation></semantics></math></span> (למשל <code class=\"tok\" dir=\"ltr\">digits(345)</code> מחזירה 3).",
       "explainHtml": "מקרה הבסיס (מספר חד-ספרתי) נבדק <strong>לפני</strong> הקריאה הרקורסיבית; אחרת הקריאות לא נעצרות. הצעד מוריד ספרה אחת עם <code class=\"tok\" dir=\"ltr\">n // 10</code> ומוסיף 1.",
       "linesHtml": [
        "def digits(n):",
        "    if n &lt; 10:",
        "        return 1",
        "    return 1 + digits(n // 10)"
       ]
      },
      "recap": "קודם מקרה הבסיס, אחריו הצעד.",
      "recapHtml": "קודם מקרה הבסיס, אחריו הצעד."
     },
     {
      "id": "C01-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef f(n):\n    if n == 0:\n        return \"done\"\n    return f(n - 1)\n\nprint(f(3))\n```",
      "options": [
       {
        "id": "a",
        "value": "`None`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">None</code>"
       },
       {
        "id": "b",
        "value": "`0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0</code>"
       },
       {
        "id": "c",
        "value": "`3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3</code>"
       },
       {
        "id": "d",
        "value": "`done`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">done</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`f(3)` מחזירה את מה ש-`f(2)` מחזירה, וכך הלאה עד `f(0)`, שמחזירה `\"done\"`. בזכות ה-`return` בצעד, הערך עובר כמו שהוא עד הקריאה הראשונה. `None` היה מתקבל רק בלי `return` בצעד.",
      "recap": "return בצעד מעביר את הערך למעלה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def f(n):\n    if n == 0:\n        return \"done\"\n    return f(n - 1)\n\nprint(f(3))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">f(3)</code> מחזירה את מה ש-<code class=\"tok\" dir=\"ltr\">f(2)</code> מחזירה, וכך הלאה עד <code class=\"tok\" dir=\"ltr\">f(0)</code>, שמחזירה <code class=\"tok\" dir=\"ltr\">\"done\"</code>. בזכות ה-<code class=\"tok\" dir=\"ltr\">return</code> בצעד, הערך עובר כמו שהוא עד הקריאה הראשונה. <code class=\"tok\" dir=\"ltr\">None</code> היה מתקבל רק בלי <code class=\"tok\" dir=\"ltr\">return</code> בצעד.",
      "recapHtml": "return בצעד מעביר את הערך למעלה."
     }
    ]
   },
   {
    "id": "C02",
    "order": 2,
    "icon": "🔙",
    "title": "מעקב אחרי ערכים מוחזרים",
    "goal": "אחרי השלב הזה אפשר לחשב ערך מוחזר של עצרת, סכום ספרות וחזקה רקורסיביים בעזרת טבלת קריאות.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>הקריאות יורדות עד מקרה הבסיס, והערכים <b>מחושבים בדרך חזרה</b>: כל קריאה מחכה לתשובה של הקריאה שמתחתיה, ורק אז משלימה את החישוב שלה.</p>\n    <p>שלוש תבניות נפוצות:</p>\n    <ul><li>עצרת: <code>n * fact(n - 1)</code>, בסיס <code>fact(0) = 1</code>.</li>\n    <li>סכום ספרות: <code>n % 10 + ds(n // 10)</code> (הספרה האחרונה ועוד סכום השאר), בסיס: מספר חד-ספרתי.</li>\n    <li>חזקה: <code>b * power(b, e - 1)</code>, בסיס <code>power(b, 0) = 1</code>.</li></ul>\n    <pre><code>def ds(n):\n    if n &lt; 10:\n        return n\n    return n % 10 + ds(n // 10)\n\nprint(ds(482))</code></pre>\n    <p>הפלט:</p><pre><code>14</code></pre>\n    <table><thead><tr><th>קריאה</th><th>מחכה ל-</th><th>מחזירה</th></tr></thead>\n    <tbody><tr><td><code>ds(4)</code></td><td>(בסיס)</td><td>4</td></tr>\n    <tr><td><code>ds(48)</code></td><td><code>8 + ds(4)</code></td><td>12</td></tr>\n    <tr><td><code>ds(482)</code></td><td><code>2 + ds(48)</code></td><td>14</td></tr></tbody></table>\n    <div class=\"lesson-rule\">🔑 מתכון: טבלה. בעמודה אחת הקריאות מלמעלה למטה; מלאו את עמודת \"מחזירה\" מלמטה (הבסיס) למעלה.</div>\n    <div class=\"lesson-trap\">⚠️ <code>n % 10</code> היא הספרה האחרונה, ו-<code>n // 10</code> הוא המספר בלי הספרה האחרונה.</div>"
    },
    "questions": [
     {
      "id": "C02-Q1",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ndef fact(n):\n    if n == 0:\n        return 1\n    return n * fact(n - 1)\n\nprint(fact(5))\n```",
       "answer": 120,
       "tol": 0,
       "explain": "$5\\cdot 4\\cdot 3\\cdot 2\\cdot 1\\cdot 1=120$. מקרה הבסיס מחזיר 1 ולא 0, אחרת כל המכפלה הייתה 0.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def fact(n):\n    if n == 0:\n        return 1\n    return n * fact(n - 1)\n\nprint(fact(5))</code></pre>",
       "explainHtml": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>5</mn><mo>⋅</mo><mn>4</mn><mo>⋅</mo><mn>3</mn><mo>⋅</mo><mn>2</mn><mo>⋅</mo><mn>1</mn><mo>⋅</mo><mn>1</mn><mo>=</mo><mn>120</mn></mrow><annotation encoding=\"application/x-tex\">5\\cdot 4\\cdot 3\\cdot 2\\cdot 1\\cdot 1=120</annotation></semantics></math></span>. מקרה הבסיס מחזיר 1 ולא 0, אחרת כל המכפלה הייתה 0."
      },
      "recap": "עצרת: בסיס 1, צעד n * fact(n - 1).",
      "recapHtml": "עצרת: בסיס 1, צעד n * fact(n - 1)."
     },
     {
      "id": "C02-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef dp(n):\n    if n < 10:\n        return n\n    return (n % 10) * dp(n // 10)\n\nprint(dp(2341))\n```",
      "options": [
       {
        "id": "a",
        "value": "`1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1</code>"
       },
       {
        "id": "b",
        "value": "`10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10</code>"
       },
       {
        "id": "c",
        "value": "`24`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">24</code>"
       },
       {
        "id": "d",
        "value": "`2341`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2341</code>"
       }
      ],
      "correctId": "c",
      "explanation": "זו מכפלת הספרות: `dp(2)` מחזירה 2, `dp(23)` מחזירה $3\\cdot 2=6$, `dp(234)` מחזירה $4\\cdot 6=24$, ו-`dp(2341)` מחזירה $1\\cdot 24=24$. `10` הוא סכום הספרות, לא המכפלה.",
      "recap": "n % 10 היא הספרה האחרונה; n // 10 היא השאר.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def dp(n):\n    if n &lt; 10:\n        return n\n    return (n % 10) * dp(n // 10)\n\nprint(dp(2341))</code></pre>",
      "explanationHtml": "זו מכפלת הספרות: <code class=\"tok\" dir=\"ltr\">dp(2)</code> מחזירה 2, <code class=\"tok\" dir=\"ltr\">dp(23)</code> מחזירה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>3</mn><mo>⋅</mo><mn>2</mn><mo>=</mo><mn>6</mn></mrow><annotation encoding=\"application/x-tex\">3\\cdot 2=6</annotation></semantics></math></span>, <code class=\"tok\" dir=\"ltr\">dp(234)</code> מחזירה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>4</mn><mo>⋅</mo><mn>6</mn><mo>=</mo><mn>24</mn></mrow><annotation encoding=\"application/x-tex\">4\\cdot 6=24</annotation></semantics></math></span>, ו-<code class=\"tok\" dir=\"ltr\">dp(2341)</code> מחזירה <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>⋅</mo><mn>24</mn><mo>=</mo><mn>24</mn></mrow><annotation encoding=\"application/x-tex\">1\\cdot 24=24</annotation></semantics></math></span>. <code class=\"tok\" dir=\"ltr\">10</code> הוא סכום הספרות, לא המכפלה.",
      "recapHtml": "n % 10 היא הספרה האחרונה; n // 10 היא השאר."
     },
     {
      "id": "C02-Q3",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ndef power(b, e):\n    if e == 0:\n        return 1\n    return b * power(b, e - 1)\n\nprint(power(3, 4))\n```",
       "answer": 81,
       "tol": 0,
       "explain": "`power(3, 0)` מחזירה 1, ובדרך חזרה כופלים ב-3 ארבע פעמים: $3^4=81$.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def power(b, e):\n    if e == 0:\n        return 1\n    return b * power(b, e - 1)\n\nprint(power(3, 4))</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">power(3, 0)</code> מחזירה 1, ובדרך חזרה כופלים ב-3 ארבע פעמים: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>3</mn><mn>4</mn></msup><mo>=</mo><mn>81</mn></mrow><annotation encoding=\"application/x-tex\">3^4=81</annotation></semantics></math></span>."
      },
      "recap": "חזקה: e קריאות עם צעד, ובסיס 1.",
      "recapHtml": "חזקה: e קריאות עם צעד, ובסיס 1."
     },
     {
      "id": "C02-Q4",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef g(n):\n    if n == 1:\n        return 1\n    return g(n - 1) * 2 + 1\n\nprint(g(4))\n```",
      "options": [
       {
        "id": "a",
        "value": "`9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">9</code>"
       },
       {
        "id": "b",
        "value": "`16`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">16</code>"
       },
       {
        "id": "c",
        "value": "`8`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">8</code>"
       },
       {
        "id": "d",
        "value": "`15`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">15</code>"
       }
      ],
      "correctId": "d",
      "explanation": "מהבסיס למעלה: `g(1)=1`, `g(2)=1*2+1=3`, `g(3)=3*2+1=7`, `g(4)=7*2+1=15`. `8` ו-`16` הם חזקות של 2 שמתעלמות מה-`+1` בכל שלב.",
      "recap": "ממלאים את הטבלה מהבסיס למעלה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def g(n):\n    if n == 1:\n        return 1\n    return g(n - 1) * 2 + 1\n\nprint(g(4))</code></pre>",
      "explanationHtml": "מהבסיס למעלה: <code class=\"tok\" dir=\"ltr\">g(1)=1</code>, <code class=\"tok\" dir=\"ltr\">g(2)=1*2+1=3</code>, <code class=\"tok\" dir=\"ltr\">g(3)=3*2+1=7</code>, <code class=\"tok\" dir=\"ltr\">g(4)=7*2+1=15</code>. <code class=\"tok\" dir=\"ltr\">8</code> ו-<code class=\"tok\" dir=\"ltr\">16</code> הם חזקות של 2 שמתעלמות מה-<code class=\"tok\" dir=\"ltr\">+1</code> בכל שלב.",
      "recapHtml": "ממלאים את הטבלה מהבסיס למעלה."
     },
     {
      "id": "C02-Q5",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ndef count7(n):\n    if n == 0:\n        return 0\n    if n % 10 == 7:\n        return 1 + count7(n // 10)\n    return count7(n // 10)\n\nprint(count7(77170))\n```",
       "answer": 3,
       "tol": 0,
       "explain": "בודקים את הספרות מהסוף: 0 (לא), 7 (כן), 1 (לא), 7 (כן), 7 (כן). שלוש ספרות 7.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def count7(n):\n    if n == 0:\n        return 0\n    if n % 10 == 7:\n        return 1 + count7(n // 10)\n    return count7(n // 10)\n\nprint(count7(77170))</code></pre>",
       "explainHtml": "בודקים את הספרות מהסוף: 0 (לא), 7 (כן), 1 (לא), 7 (כן), 7 (כן). שלוש ספרות 7."
      },
      "recap": "ספירה ברקורסיה: 1 + ... רק כשהתנאי מתקיים.",
      "recapHtml": "ספירה ברקורסיה: 1 + ... רק כשהתנאי מתקיים."
     }
    ]
   },
   {
    "id": "C03",
    "order": 3,
    "icon": "🖨️",
    "title": "הדפסה לפני ואחרי הקריאה",
    "goal": "אחרי השלב הזה אפשר לחזות את סדר ההדפסות כשה-print נמצא לפני הקריאה הרקורסיבית, אחריה או משני צדיה.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>כל קריאה מבצעת את השורות שלה <b>לפי הסדר</b>. מה שלפני הקריאה הרקורסיבית קורה <b>בדרך למטה</b>; מה שאחריה קורה רק כשהקריאה הפנימית חוזרת, כלומר <b>בדרך חזרה</b>, בסדר הפוך.</p>\n    <ul><li><code>print</code> לפני הקריאה: הסדר של הקריאות (למשל 3, 2, 1).</li>\n    <li><code>print</code> אחרי הקריאה: הסדר ההפוך (1, 2, 3).</li></ul>\n    <pre><code>def down_up(n):\n    if n == 0:\n        return\n    print(n)\n    down_up(n - 1)\n    print(n)\n\ndown_up(2)</code></pre>\n    <p>הפלט:</p><pre><code>2\n1\n1\n2</code></pre>\n    <div class=\"lesson-ex\">מחסנית: <code>down_up(2)</code> מדפיסה 2 וקוראת ל-<code>down_up(1)</code>, שמדפיסה 1 וקוראת ל-<code>down_up(0)</code>, שחוזרת מיד. עכשיו <code>down_up(1)</code> ממשיכה ומדפיסה 1, חוזרת, ו-<code>down_up(2)</code> מדפיסה 2.</div>\n    <div class=\"lesson-rule\">🔑 מתכון: כתבו את הקריאות בעמודה, את ההדפסות \"לפני\" מלמעלה למטה, ואת ההדפסות \"אחרי\" מלמטה למעלה.</div>\n    <div class=\"lesson-trap\">⚠️ מקרה הבסיס מדפיס רק אם יש בו <code>print</code>. <code>return</code> ריק לא מדפיס כלום.</div>"
    },
    "questions": [
     {
      "id": "C03-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef a(n):\n    if n == 0:\n        return\n    print(n * 10)\n    a(n - 1)\n\na(3)\n```",
      "options": [
       {
        "id": "a",
        "value": "`30`\n`20`\n`10`\n`0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">30</code><br><code class=\"tok\" dir=\"ltr\">20</code><br><code class=\"tok\" dir=\"ltr\">10</code><br><code class=\"tok\" dir=\"ltr\">0</code>"
       },
       {
        "id": "b",
        "value": "`30`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">30</code>"
       },
       {
        "id": "c",
        "value": "`30`\n`20`\n`10`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">30</code><br><code class=\"tok\" dir=\"ltr\">20</code><br><code class=\"tok\" dir=\"ltr\">10</code>"
       },
       {
        "id": "d",
        "value": "`10`\n`20`\n`30`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">10</code><br><code class=\"tok\" dir=\"ltr\">20</code><br><code class=\"tok\" dir=\"ltr\">30</code>"
       }
      ],
      "correctId": "c",
      "explanation": "ההדפסה לפני הקריאה, ולכן בסדר הקריאות: 30, 20, 10. `a(0)` חוזרת בלי להדפיס, ולכן אין 0.",
      "recap": "print לפני הקריאה: בסדר הקריאות.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def a(n):\n    if n == 0:\n        return\n    print(n * 10)\n    a(n - 1)\n\na(3)</code></pre>",
      "explanationHtml": "ההדפסה לפני הקריאה, ולכן בסדר הקריאות: 30, 20, 10. <code class=\"tok\" dir=\"ltr\">a(0)</code> חוזרת בלי להדפיס, ולכן אין 0.",
      "recapHtml": "print לפני הקריאה: בסדר הקריאות."
     },
     {
      "id": "C03-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef b(n):\n    if n == 0:\n        return\n    b(n - 1)\n    print(n * n)\n\nb(3)\n```",
      "options": [
       {
        "id": "a",
        "value": "`1`\n`2`\n`3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">2</code><br><code class=\"tok\" dir=\"ltr\">3</code>"
       },
       {
        "id": "b",
        "value": "`1`\n`4`\n`9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">4</code><br><code class=\"tok\" dir=\"ltr\">9</code>"
       },
       {
        "id": "c",
        "value": "`9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">9</code>"
       },
       {
        "id": "d",
        "value": "`9`\n`4`\n`1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">9</code><br><code class=\"tok\" dir=\"ltr\">4</code><br><code class=\"tok\" dir=\"ltr\">1</code>"
       }
      ],
      "correctId": "b",
      "explanation": "ההדפסה אחרי הקריאה. `b(3)` מחכה ל-`b(2)`, שמחכה ל-`b(1)`. הראשונה שמסיימת ומדפיסה היא `b(1)` (1), אחריה `b(2)` (4), ובסוף `b(3)` (9).",
      "recap": "print אחרי הקריאה: בסדר הפוך.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def b(n):\n    if n == 0:\n        return\n    b(n - 1)\n    print(n * n)\n\nb(3)</code></pre>",
      "explanationHtml": "ההדפסה אחרי הקריאה. <code class=\"tok\" dir=\"ltr\">b(3)</code> מחכה ל-<code class=\"tok\" dir=\"ltr\">b(2)</code>, שמחכה ל-<code class=\"tok\" dir=\"ltr\">b(1)</code>. הראשונה שמסיימת ומדפיסה היא <code class=\"tok\" dir=\"ltr\">b(1)</code> (1), אחריה <code class=\"tok\" dir=\"ltr\">b(2)</code> (4), ובסוף <code class=\"tok\" dir=\"ltr\">b(3)</code> (9).",
      "recapHtml": "print אחרי הקריאה: בסדר הפוך."
     },
     {
      "id": "C03-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef t(n):\n    if n == 0:\n        print(\"*\")\n        return\n    print(n)\n    t(n - 1)\n    print(-n)\n\nt(2)\n```",
      "options": [
       {
        "id": "a",
        "value": "`-1`\n`-2`\n`*`\n`1`\n`2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">-1</code><br><code class=\"tok\" dir=\"ltr\">-2</code><br><code class=\"tok\" dir=\"ltr\">*</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">2</code>"
       },
       {
        "id": "b",
        "value": "`2`\n`1`\n`*`\n`-2`\n`-1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">*</code><br><code class=\"tok\" dir=\"ltr\">-2</code><br><code class=\"tok\" dir=\"ltr\">-1</code>"
       },
       {
        "id": "c",
        "value": "`2`\n`1`\n`*`\n`-1`\n`-2`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">*</code><br><code class=\"tok\" dir=\"ltr\">-1</code><br><code class=\"tok\" dir=\"ltr\">-2</code>"
       },
       {
        "id": "d",
        "value": "`2`\n`1`\n`*`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">2</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">*</code>"
       }
      ],
      "correctId": "c",
      "explanation": "בדרך למטה מודפסים 2 ו-1, במקרה הבסיס `*`, ובדרך חזרה `-1` (מ-`t(1)`) ואז `-2` (מ-`t(2)`). ההדפסות שאחרי הקריאה יוצאות בסדר הפוך לקריאות.",
      "recap": "לפני: בדרך למטה; אחרי: בדרך חזרה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def t(n):\n    if n == 0:\n        print(\"*\")\n        return\n    print(n)\n    t(n - 1)\n    print(-n)\n\nt(2)</code></pre>",
      "explanationHtml": "בדרך למטה מודפסים 2 ו-1, במקרה הבסיס <code class=\"tok\" dir=\"ltr\">*</code>, ובדרך חזרה <code class=\"tok\" dir=\"ltr\">-1</code> (מ-<code class=\"tok\" dir=\"ltr\">t(1)</code>) ואז <code class=\"tok\" dir=\"ltr\">-2</code> (מ-<code class=\"tok\" dir=\"ltr\">t(2)</code>). ההדפסות שאחרי הקריאה יוצאות בסדר הפוך לקריאות.",
      "recapHtml": "לפני: בדרך למטה; אחרי: בדרך חזרה."
     },
     {
      "id": "C03-Q4",
      "step": {
       "type": "numeric",
       "prompt": "כמה שורות ידפיס הקוד?\n```python\ndef p(n):\n    if n <= 0:\n        return\n    print(n)\n    p(n - 2)\n    print(n)\n\np(5)\n```",
       "answer": 6,
       "tol": 0,
       "explain": "הקריאות עם צעד הן `p(5)`, `p(3)`, `p(1)`, וכל אחת מדפיסה פעמיים (5, 3, 1, 1, 3, 5). `p(-1)` היא מקרה בסיס ואינה מדפיסה. סך הכול 6 שורות.",
       "promptHtml": "כמה שורות ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def p(n):\n    if n &lt;= 0:\n        return\n    print(n)\n    p(n - 2)\n    print(n)\n\np(5)</code></pre>",
       "explainHtml": "הקריאות עם צעד הן <code class=\"tok\" dir=\"ltr\">p(5)</code>, <code class=\"tok\" dir=\"ltr\">p(3)</code>, <code class=\"tok\" dir=\"ltr\">p(1)</code>, וכל אחת מדפיסה פעמיים (5, 3, 1, 1, 3, 5). <code class=\"tok\" dir=\"ltr\">p(-1)</code> היא מקרה בסיס ואינה מדפיסה. סך הכול 6 שורות."
      },
      "recap": "כל קריאה שאינה בסיס מדפיסה פעמיים.",
      "recapHtml": "כל קריאה שאינה בסיס מדפיסה פעמיים."
     },
     {
      "id": "C03-Q5",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef r(n):\n    if n == 0:\n        return 0\n    print(n)\n    x = r(n - 1) + n\n    print(x)\n    return x\n\nr(3)\n```",
      "options": [
       {
        "id": "a",
        "value": "`3`\n`2`\n`1`\n`1`\n`3`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3</code><br><code class=\"tok\" dir=\"ltr\">2</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">3</code>"
       },
       {
        "id": "b",
        "value": "`1`\n`3`\n`6`\n`3`\n`2`\n`1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">3</code><br><code class=\"tok\" dir=\"ltr\">6</code><br><code class=\"tok\" dir=\"ltr\">3</code><br><code class=\"tok\" dir=\"ltr\">2</code><br><code class=\"tok\" dir=\"ltr\">1</code>"
       },
       {
        "id": "c",
        "value": "`3`\n`2`\n`1`\n`6`\n`3`\n`1`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3</code><br><code class=\"tok\" dir=\"ltr\">2</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">6</code><br><code class=\"tok\" dir=\"ltr\">3</code><br><code class=\"tok\" dir=\"ltr\">1</code>"
       },
       {
        "id": "d",
        "value": "`3`\n`2`\n`1`\n`1`\n`3`\n`6`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">3</code><br><code class=\"tok\" dir=\"ltr\">2</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">1</code><br><code class=\"tok\" dir=\"ltr\">3</code><br><code class=\"tok\" dir=\"ltr\">6</code>"
       }
      ],
      "correctId": "d",
      "explanation": "בדרך למטה מודפסים 3, 2, 1. בדרך חזרה כל קריאה מחשבת את `x` ומדפיסה אותו: `r(1)` מחשבת $0+1=1$, `r(2)` מחשבת $1+2=3$, `r(3)` מחשבת $3+3=6$. מקרה הבסיס לא מדפיס.",
      "recap": "ערכים מוחזרים מודפסים בדרך חזרה, מהבסיס למעלה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def r(n):\n    if n == 0:\n        return 0\n    print(n)\n    x = r(n - 1) + n\n    print(x)\n    return x\n\nr(3)</code></pre>",
      "explanationHtml": "בדרך למטה מודפסים 3, 2, 1. בדרך חזרה כל קריאה מחשבת את <code class=\"tok\" dir=\"ltr\">x</code> ומדפיסה אותו: <code class=\"tok\" dir=\"ltr\">r(1)</code> מחשבת <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">0+1=1</annotation></semantics></math></span>, <code class=\"tok\" dir=\"ltr\">r(2)</code> מחשבת <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mn>2</mn><mo>=</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">1+2=3</annotation></semantics></math></span>, <code class=\"tok\" dir=\"ltr\">r(3)</code> מחשבת <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>3</mn><mo>+</mo><mn>3</mn><mo>=</mo><mn>6</mn></mrow><annotation encoding=\"application/x-tex\">3+3=6</annotation></semantics></math></span>. מקרה הבסיס לא מדפיס.",
      "recapHtml": "ערכים מוחזרים מודפסים בדרך חזרה, מהבסיס למעלה."
     }
    ]
   },
   {
    "id": "C04",
    "order": 4,
    "icon": "🌳",
    "title": "כמה קריאות? (פיבונאצ'י)",
    "goal": "אחרי השלב הזה אפשר לספור קריאות רקורסיביות בעזרת עץ קריאות ולהבחין בין קריאה אחת, שתי קריאות וחציה.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>מספר הקריאות תלוי במבנה הצעד:</p>\n    <ul><li><b>קריאה אחת שמקטינה ב-1</b> (עצרת, חזקה): בערך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span> קריאות.</li>\n    <li><b>שתי קריאות</b> בכל צעד (פיבונאצ'י): עץ שמתפצל, ומספר הקריאות גדל <b>מעריכית</b>. אותם ערכים מחושבים שוב ושוב.</li>\n    <li><b>חציה</b> של הקלט בכל קריאה: בערך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msub><mrow><mi>log</mi><mo>⁡</mo></mrow><mn>2</mn></msub><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">\\log_2 n</annotation></semantics></math></span> קריאות.</li></ul>\n    <p>כדי לספור, מוסיפים מונה בתוך רשימה, <code>calls[0] += 1</code>, בתחילת הפונקציה.</p>\n    <pre><code>calls = [0]\n\ndef fib(n):\n    calls[0] += 1\n    if n &lt;= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nprint(fib(4), calls[0])</code></pre>\n    <p>הפלט:</p><pre><code>3 9</code></pre>\n    <div class=\"lesson-ex\">עץ הקריאות של <code>fib(4)</code>: היא קוראת ל-<code>fib(3)</code> ול-<code>fib(2)</code>; <code>fib(3)</code> קוראת ל-<code>fib(2)</code> ול-<code>fib(1)</code>; כל <code>fib(2)</code> קוראת ל-<code>fib(1)</code> ול-<code>fib(0)</code>. סופרים צמתים: 1 + 2 + 4 + 2 = 9.</div>\n    <div class=\"lesson-rule\">🔑 מתכון: ציירו את עץ הקריאות וספרו צמתים. ספירה לפי ערך: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo><mo>=</mo><mn>1</mn><mo>+</mo><mi>C</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo>−</mo><mn>1</mn><mo stretchy=\"false\">)</mo><mo>+</mo><mi>C</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo>−</mo><mn>2</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">C(n)=1+C(n-1)+C(n-2)</annotation></semantics></math></span>, עם <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo stretchy=\"false\">(</mo><mn>0</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mi>C</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">C(0)=C(1)=1</annotation></semantics></math></span>.</div>\n    <div class=\"lesson-trap\">⚠️ הקריאה הראשונה נספרת גם היא.</div>"
    },
    "questions": [
     {
      "id": "C04-Q1",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ncalls = [0]\n\ndef f(n):\n    calls[0] += 1\n    if n == 0:\n        return 1\n    return n * f(n - 1)\n\nf(6)\nprint(calls[0])\n```",
       "answer": 7,
       "tol": 0,
       "explain": "הקריאות הן `f(6)`, `f(5)`, ..., `f(1)` ו-`f(0)`: שבע קריאות. מי ששוכח את קריאת הבסיס `f(0)` עונה 6.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>calls = [0]\n\ndef f(n):\n    calls[0] += 1\n    if n == 0:\n        return 1\n    return n * f(n - 1)\n\nf(6)\nprint(calls[0])</code></pre>",
       "explainHtml": "הקריאות הן <code class=\"tok\" dir=\"ltr\">f(6)</code>, <code class=\"tok\" dir=\"ltr\">f(5)</code>, ..., <code class=\"tok\" dir=\"ltr\">f(1)</code> ו-<code class=\"tok\" dir=\"ltr\">f(0)</code>: שבע קריאות. מי ששוכח את קריאת הבסיס <code class=\"tok\" dir=\"ltr\">f(0)</code> עונה 6."
      },
      "recap": "קריאה אחת שמקטינה ב-1: n + 1 קריאות.",
      "recapHtml": "קריאה אחת שמקטינה ב-1: n + 1 קריאות."
     },
     {
      "id": "C04-Q2",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ncalls = [0]\n\ndef fib(n):\n    calls[0] += 1\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nfib(6)\nprint(calls[0])\n```",
       "answer": 25,
       "tol": 0,
       "explain": "לפי $C(n)=1+C(n-1)+C(n-2)$: $C(0)=C(1)=1$, $C(2)=3$, $C(3)=5$, $C(4)=9$, $C(5)=15$, $C(6)=1+15+9=25$.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>calls = [0]\n\ndef fib(n):\n    calls[0] += 1\n    if n &lt;= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nfib(6)\nprint(calls[0])</code></pre>",
       "explainHtml": "לפי <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo><mo>=</mo><mn>1</mn><mo>+</mo><mi>C</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo>−</mo><mn>1</mn><mo stretchy=\"false\">)</mo><mo>+</mo><mi>C</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo>−</mo><mn>2</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">C(n)=1+C(n-1)+C(n-2)</annotation></semantics></math></span>: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo stretchy=\"false\">(</mo><mn>0</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mi>C</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">C(0)=C(1)=1</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo stretchy=\"false\">(</mo><mn>2</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">C(2)=3</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo stretchy=\"false\">(</mo><mn>3</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>5</mn></mrow><annotation encoding=\"application/x-tex\">C(3)=5</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo stretchy=\"false\">(</mo><mn>4</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>9</mn></mrow><annotation encoding=\"application/x-tex\">C(4)=9</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo stretchy=\"false\">(</mo><mn>5</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>15</mn></mrow><annotation encoding=\"application/x-tex\">C(5)=15</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>C</mi><mo stretchy=\"false\">(</mo><mn>6</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>1</mn><mo>+</mo><mn>15</mn><mo>+</mo><mn>9</mn><mo>=</mo><mn>25</mn></mrow><annotation encoding=\"application/x-tex\">C(6)=1+15+9=25</annotation></semantics></math></span>."
      },
      "recap": "פיבונאצ'י: C(n) = 1 + C(n-1) + C(n-2).",
      "recapHtml": "פיבונאצ'י: C(n) = 1 + C(n-1) + C(n-2)."
     },
     {
      "id": "C04-Q3",
      "step": {
       "type": "numeric",
       "prompt": "כמה פעמים מחושבת `fib(2)` בתוך החישוב של `fib(6)`? הקוד סופר זאת.\n```python\ntwos = [0]\n\ndef fib(n):\n    if n == 2:\n        twos[0] += 1\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nfib(6)\nprint(twos[0])\n```",
       "answer": 5,
       "tol": 0,
       "explain": "נסמן $T(n)$ = מספר הקריאות ל-`fib(2)`. $T(2)=1$, $T(3)=1$, $T(4)=T(3)+T(2)=2$, $T(5)=3$, $T(6)=5$. אותו חישוב חוזר 5 פעמים, וזו הסיבה לבזבוז.",
       "promptHtml": "כמה פעמים מחושבת <code class=\"tok\" dir=\"ltr\">fib(2)</code> בתוך החישוב של <code class=\"tok\" dir=\"ltr\">fib(6)</code>? הקוד סופר זאת.<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>twos = [0]\n\ndef fib(n):\n    if n == 2:\n        twos[0] += 1\n    if n &lt;= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nfib(6)\nprint(twos[0])</code></pre>",
       "explainHtml": "נסמן <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>T</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">T(n)</annotation></semantics></math></span> = מספר הקריאות ל-<code class=\"tok\" dir=\"ltr\">fib(2)</code>. <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>T</mi><mo stretchy=\"false\">(</mo><mn>2</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">T(2)=1</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>T</mi><mo stretchy=\"false\">(</mo><mn>3</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">T(3)=1</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>T</mi><mo stretchy=\"false\">(</mo><mn>4</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mi>T</mi><mo stretchy=\"false\">(</mo><mn>3</mn><mo stretchy=\"false\">)</mo><mo>+</mo><mi>T</mi><mo stretchy=\"false\">(</mo><mn>2</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>2</mn></mrow><annotation encoding=\"application/x-tex\">T(4)=T(3)+T(2)=2</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>T</mi><mo stretchy=\"false\">(</mo><mn>5</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>3</mn></mrow><annotation encoding=\"application/x-tex\">T(5)=3</annotation></semantics></math></span>, <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>T</mi><mo stretchy=\"false\">(</mo><mn>6</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>5</mn></mrow><annotation encoding=\"application/x-tex\">T(6)=5</annotation></semantics></math></span>. אותו חישוב חוזר 5 פעמים, וזו הסיבה לבזבוז."
      },
      "recap": "בעץ של fib אותם ערכים מחושבים שוב ושוב.",
      "recapHtml": "בעץ של fib אותם ערכים מחושבים שוב ושוב."
     },
     {
      "id": "C04-Q4",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ncalls = [0]\n\ndef h(n):\n    calls[0] += 1\n    if n <= 1:\n        return 0\n    return 1 + h(n // 2)\n\nh(100)\nprint(calls[0])\n```",
       "answer": 7,
       "tol": 0,
       "explain": "הערכים הם 100, 50, 25, 12, 6, 3, 1: שבע קריאות. הקלט נחצה בכל קריאה, ולכן מספר הקריאות הוא בערך $\\log_2 n$.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>calls = [0]\n\ndef h(n):\n    calls[0] += 1\n    if n &lt;= 1:\n        return 0\n    return 1 + h(n // 2)\n\nh(100)\nprint(calls[0])</code></pre>",
       "explainHtml": "הערכים הם 100, 50, 25, 12, 6, 3, 1: שבע קריאות. הקלט נחצה בכל קריאה, ולכן מספר הקריאות הוא בערך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msub><mrow><mi>log</mi><mo>⁡</mo></mrow><mn>2</mn></msub><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">\\log_2 n</annotation></semantics></math></span>."
      },
      "recap": "חציה בכל קריאה: בערך log2(n) קריאות.",
      "recapHtml": "חציה בכל קריאה: בערך log2(n) קריאות."
     },
     {
      "id": "C04-Q5",
      "question": "מהי סיבוכיות זמן הריצה של `fast_power(b, n)`, כפונקציה של המעריך $n$?\n```python\ndef fast_power(b, n):\n    if n == 0:\n        return 1\n    half = fast_power(b, n // 2)\n    if n % 2 == 0:\n        return half * half\n    return half * half * b\n```",
      "options": [
       {
        "id": "a",
        "value": "$O(n^2)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><msup><mi>n</mi><mn>2</mn></msup><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n^2)</annotation></semantics></math></span>"
       },
       {
        "id": "b",
        "value": "$O(\\log n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(\\log n)</annotation></semantics></math></span>"
       },
       {
        "id": "c",
        "value": "$O(1)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mn>1</mn><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(1)</annotation></semantics></math></span>"
       },
       {
        "id": "d",
        "value": "$O(n)$",
        "type": "text",
        "html": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span>"
       }
      ],
      "correctId": "b",
      "explanation": "כל קריאה קוראת **פעם אחת** בלבד, עם `n // 2`. המעריך נחצה עד 0, ולכן יש בערך $\\log_2 n$ קריאות. $O(n)$ הייתה התשובה לגרסה שמקטינה את `n` ב-1.",
      "recap": "קריאה אחת עם חציה: $O(\\log n)$.",
      "questionHtml": "מהי סיבוכיות זמן הריצה של <code class=\"tok\" dir=\"ltr\">fast_power(b, n)</code>, כפונקציה של המעריך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">n</annotation></semantics></math></span>?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def fast_power(b, n):\n    if n == 0:\n        return 1\n    half = fast_power(b, n // 2)\n    if n % 2 == 0:\n        return half * half\n    return half * half * b</code></pre>",
      "explanationHtml": "כל קריאה קוראת <strong>פעם אחת</strong> בלבד, עם <code class=\"tok\" dir=\"ltr\">n // 2</code>. המעריך נחצה עד 0, ולכן יש בערך <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msub><mrow><mi>log</mi><mo>⁡</mo></mrow><mn>2</mn></msub><mi>n</mi></mrow><annotation encoding=\"application/x-tex\">\\log_2 n</annotation></semantics></math></span> קריאות. <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(n)</annotation></semantics></math></span> הייתה התשובה לגרסה שמקטינה את <code class=\"tok\" dir=\"ltr\">n</code> ב-1.",
      "recapHtml": "קריאה אחת עם חציה: <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>O</mi><mo stretchy=\"false\">(</mo><mi>log</mi><mo>⁡</mo><mi>n</mi><mo stretchy=\"false\">)</mo></mrow><annotation encoding=\"application/x-tex\">O(\\log n)</annotation></semantics></math></span>."
     }
    ]
   },
   {
    "id": "C05",
    "order": 5,
    "icon": "🔤",
    "title": "רקורסיה על מחרוזות ורשימות",
    "goal": "אחרי השלב הזה אפשר לכתוב ולעקוב אחרי רקורסיה שמפרקת מחרוזת או רשימה לאיבר הראשון ולשאר.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>על מחרוזת או רשימה מפרקים ל<b>איבר הראשון</b> <code>s[0]</code> ול<b>שאר</b> <code>s[1:]</code>, שקצר ב-1. מקרה הבסיס: מחרוזת ריקה <code>\"\"</code> או רשימה ריקה <code>[]</code>. אפשר גם להוריד משני הקצוות: <code>s[1:-1]</code>.</p>\n    <pre><code>def count_a(s):\n    if s == \"\":\n        return 0\n    if s[0] == \"a\":\n        return 1 + count_a(s[1:])\n    return count_a(s[1:])\n\nprint(count_a(\"banana\"))</code></pre>\n    <p>הפלט:</p><pre><code>3</code></pre>\n    <p>כשהתוצאה היא רשימה, מחברים רשימות: <code>[lst[0]] + f(lst[1:])</code> שם את האיבר הראשון לפני התוצאה של השאר.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: \"מה עושים עם הראשון?\" ו\"מה מחזירה הרקורסיה על השאר?\". התשובה היא שילוב של השניים.</div>\n    <div class=\"lesson-trap\">⚠️ <code>s[0]</code> על מחרוזת ריקה זורק <code>IndexError</code>, ולכן מקרה הבסיס נבדק לפני שניגשים ל-<code>s[0]</code>.</div>"
    },
    "questions": [
     {
      "id": "C05-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef mirror(s):\n    if s == \"\":\n        return \"\"\n    return s[0] + mirror(s[1:]) + s[0]\n\nprint(mirror(\"ab\"))\n```",
      "options": [
       {
        "id": "a",
        "value": "`ab`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">ab</code>"
       },
       {
        "id": "b",
        "value": "`baab`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">baab</code>"
       },
       {
        "id": "c",
        "value": "`abab`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">abab</code>"
       },
       {
        "id": "d",
        "value": "`abba`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">abba</code>"
       }
      ],
      "correctId": "d",
      "explanation": "`mirror(\"b\")` מחזירה `\"b\" + \"\" + \"b\"`, כלומר `bb`. `mirror(\"ab\")` עוטפת אותה ב-`a` משני הצדדים: `abba`.",
      "recap": "מפרקים לראשון ולשאר, ומשלבים בדרך חזרה.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def mirror(s):\n    if s == \"\":\n        return \"\"\n    return s[0] + mirror(s[1:]) + s[0]\n\nprint(mirror(\"ab\"))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">mirror(\"b\")</code> מחזירה <code class=\"tok\" dir=\"ltr\">\"b\" + \"\" + \"b\"</code>, כלומר <code class=\"tok\" dir=\"ltr\">bb</code>. <code class=\"tok\" dir=\"ltr\">mirror(\"ab\")</code> עוטפת אותה ב-<code class=\"tok\" dir=\"ltr\">a</code> משני הצדדים: <code class=\"tok\" dir=\"ltr\">abba</code>.",
      "recapHtml": "מפרקים לראשון ולשאר, ומשלבים בדרך חזרה."
     },
     {
      "id": "C05-Q2",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ndef total(lst):\n    if lst == []:\n        return 0\n    return lst[0] + total(lst[1:])\n\nprint(total([4, -1, 6, 2]))\n```",
       "answer": 11,
       "tol": 0,
       "explain": "$4+(-1)+6+2+0=11$. מקרה הבסיס הוא הרשימה הריקה, שסכומה 0.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def total(lst):\n    if lst == []:\n        return 0\n    return lst[0] + total(lst[1:])\n\nprint(total([4, -1, 6, 2]))</code></pre>",
       "explainHtml": "<span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>4</mn><mo>+</mo><mo stretchy=\"false\">(</mo><mo>−</mo><mn>1</mn><mo stretchy=\"false\">)</mo><mo>+</mo><mn>6</mn><mo>+</mo><mn>2</mn><mo>+</mo><mn>0</mn><mo>=</mo><mn>11</mn></mrow><annotation encoding=\"application/x-tex\">4+(-1)+6+2+0=11</annotation></semantics></math></span>. מקרה הבסיס הוא הרשימה הריקה, שסכומה 0."
      },
      "recap": "סכום רשימה: הראשון ועוד סכום השאר.",
      "recapHtml": "סכום רשימה: הראשון ועוד סכום השאר."
     },
     {
      "id": "C05-Q3",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef evens(lst):\n    if len(lst) == 0:\n        return []\n    if lst[0] % 2 == 0:\n        return [lst[0]] + evens(lst[1:])\n    return evens(lst[1:])\n\nprint(evens([3, 8, 5, 2, 6]))\n```",
      "options": [
       {
        "id": "a",
        "value": "`[3, 5]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[3, 5]</code>"
       },
       {
        "id": "b",
        "value": "`[8]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[8]</code>"
       },
       {
        "id": "c",
        "value": "`[8, 2, 6]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[8, 2, 6]</code>"
       },
       {
        "id": "d",
        "value": "`[6, 2, 8]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[6, 2, 8]</code>"
       }
      ],
      "correctId": "c",
      "explanation": "הזוגיים נשמרים והאי-זוגיים מדולגים. כל זוגי נכנס **לפני** התוצאה של השאר, ולכן הסדר המקורי נשמר: `[8, 2, 6]`.",
      "recap": "[lst[0]] + f(lst[1:]) שומר על הסדר.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def evens(lst):\n    if len(lst) == 0:\n        return []\n    if lst[0] % 2 == 0:\n        return [lst[0]] + evens(lst[1:])\n    return evens(lst[1:])\n\nprint(evens([3, 8, 5, 2, 6]))</code></pre>",
      "explanationHtml": "הזוגיים נשמרים והאי-זוגיים מדולגים. כל זוגי נכנס <strong>לפני</strong> התוצאה של השאר, ולכן הסדר המקורי נשמר: <code class=\"tok\" dir=\"ltr\">[8, 2, 6]</code>.",
      "recapHtml": "[lst[0]] + f(lst[1:]) שומר על הסדר."
     },
     {
      "id": "C05-Q4",
      "step": {
       "type": "fillblank",
       "prompt": "השלימו את השורה החסרה כך ש-`is_pal(s)` תחזיר `True` בדיוק כשהמחרוזת `s` היא פלינדרום.",
       "lines": [
        "def is_pal(s):",
        "    if len(s) <= 1:",
        "        return True",
        "    if s[0] != s[-1]:",
        "        return False",
        "    ___"
       ],
       "blankIndex": 5,
       "options": [
        {
         "id": "a",
         "value": "    return True",
         "type": "text",
         "html": "    return True"
        },
        {
         "id": "b",
         "value": "    return is_pal(s[1:-1])",
         "type": "text",
         "html": "    return is_pal(s[1:-1])"
        },
        {
         "id": "c",
         "value": "    is_pal(s[1:-1])",
         "type": "text",
         "html": "    is_pal(s[1:-1])"
        },
        {
         "id": "d",
         "value": "    return is_pal(s[1:])",
         "type": "text",
         "html": "    return is_pal(s[1:])"
        }
       ],
       "correctId": "b",
       "code": true,
       "explain": "אחרי שהקצוות שווים בודקים את האמצע, `s[1:-1]`. `return True` לא בודק את האמצע (`abca` יוצא פלינדרום), `s[1:]` מוריד רק את הקצה השמאלי, ובלי `return` הפונקציה מחזירה `None`.",
       "promptHtml": "השלימו את השורה החסרה כך ש-<code class=\"tok\" dir=\"ltr\">is_pal(s)</code> תחזיר <code class=\"tok\" dir=\"ltr\">True</code> בדיוק כשהמחרוזת <code class=\"tok\" dir=\"ltr\">s</code> היא פלינדרום.",
       "explainHtml": "אחרי שהקצוות שווים בודקים את האמצע, <code class=\"tok\" dir=\"ltr\">s[1:-1]</code>. <code class=\"tok\" dir=\"ltr\">return True</code> לא בודק את האמצע (<code class=\"tok\" dir=\"ltr\">abca</code> יוצא פלינדרום), <code class=\"tok\" dir=\"ltr\">s[1:]</code> מוריד רק את הקצה השמאלי, ובלי <code class=\"tok\" dir=\"ltr\">return</code> הפונקציה מחזירה <code class=\"tok\" dir=\"ltr\">None</code>.",
       "linesHtml": [
        "def is_pal(s):",
        "    if len(s) &lt;= 1:",
        "        return True",
        "    if s[0] != s[-1]:",
        "        return False",
        "    ___"
       ]
      },
      "recap": "פלינדרום: קצוות שווים ואמצע פלינדרום.",
      "recapHtml": "פלינדרום: קצוות שווים ואמצע פלינדרום."
     },
     {
      "id": "C05-Q5",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ndef find(lst, x):\n    if lst == []:\n        return -1\n    if lst[0] == x:\n        return 0\n    r = find(lst[1:], x)\n    if r == -1:\n        return -1\n    return r + 1\n\nprint(find([5, 9, 7, 9], 9) + find([1, 2], 3))\n```",
       "answer": 0,
       "tol": 0,
       "explain": "`find([5, 9, 7, 9], 9)`: הראשון 5 לא מתאים, `find([9, 7, 9], 9)` מחזירה 0, ולכן מתקבל $0+1=1$ (המופע הראשון). `find([1, 2], 3)` מגיעה לרשימה ריקה ומחזירה `-1`, וה-`-1` מועבר למעלה בלי שינוי. $1+(-1)=0$.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def find(lst, x):\n    if lst == []:\n        return -1\n    if lst[0] == x:\n        return 0\n    r = find(lst[1:], x)\n    if r == -1:\n        return -1\n    return r + 1\n\nprint(find([5, 9, 7, 9], 9) + find([1, 2], 3))</code></pre>",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">find([5, 9, 7, 9], 9)</code>: הראשון 5 לא מתאים, <code class=\"tok\" dir=\"ltr\">find([9, 7, 9], 9)</code> מחזירה 0, ולכן מתקבל <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>0</mn><mo>+</mo><mn>1</mn><mo>=</mo><mn>1</mn></mrow><annotation encoding=\"application/x-tex\">0+1=1</annotation></semantics></math></span> (המופע הראשון). <code class=\"tok\" dir=\"ltr\">find([1, 2], 3)</code> מגיעה לרשימה ריקה ומחזירה <code class=\"tok\" dir=\"ltr\">-1</code>, וה-<code class=\"tok\" dir=\"ltr\">-1</code> מועבר למעלה בלי שינוי. <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mn>1</mn><mo>+</mo><mo stretchy=\"false\">(</mo><mo>−</mo><mn>1</mn><mo stretchy=\"false\">)</mo><mo>=</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">1+(-1)=0</annotation></semantics></math></span>."
      },
      "recap": "אינדקס ברקורסיה: +1 על כל איבר שדולג.",
      "recapHtml": "אינדקס ברקורסיה: +1 על כל איבר שדולג."
     }
    ]
   },
   {
    "id": "C06",
    "order": 6,
    "icon": "🐞",
    "title": "באגים ברקורסיה ובקוד של AI",
    "goal": "אחרי השלב הזה אפשר לזהות מקרה בסיס חסר או שלא נתפס, return חסר וצעד שגוי, גם בקוד שכלי AI כתב.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>ארבעה באגים נפוצים:</p>\n    <ul><li><b>אין מקרה בסיס</b>, או שהצעד לא מגיע אליו (למשל <code>n - 2</code> ממספר אי-זוגי מדלג על 0): הקריאות לא נעצרות, ופייתון זורקת <code>RecursionError</code> אחרי כאלף קריאות.</li>\n    <li><b>מקרה בסיס שגוי</b>: הערך שהוא מחזיר נכנס לכל תוצאה.</li>\n    <li><b>חסר <code>return</code></b> בצעד: הקריאה מחזירה <code>None</code>.</li>\n    <li><b>מקרה קצה</b> שהבסיס לא מכסה, כמו רשימה ריקה כשהבסיס הוא <code>len(lst) == 1</code>.</li></ul>\n    <pre><code>def countdown(n):\n    print(n)\n    countdown(n - 1)</code></pre>\n    <div class=\"lesson-ex\">ל-<code>countdown</code> אין מקרה בסיס: היא מדפיסה 3, 2, 1, 0, -1, ... עד שנזרקת <code>RecursionError</code>.</div>\n    <p>קוד של כלי AI נראה לרוב נכון. בודקים אותו כך: האם יש מקרה בסיס, האם כל צעד <b>באמת</b> מתקרב אליו, האם יש <code>return</code>, ומה קורה במקרי קצה (0, קלט ריק, איבר אחד).</p>\n    <div class=\"lesson-rule\">🔑 מתכון: הריצו בראש את הפונקציה על הקלט הקטן ביותר, ואז על הקלט שאחריו. רוב הבאגים מתגלים כבר שם.</div>\n    <div class=\"lesson-trap\">⚠️ \"הכלי אמר שהקוד נכון\" אינו בדיקה. רק הרצה על מקרי קצה היא בדיקה.</div>"
    },
    "questions": [
     {
      "id": "C06-Q1",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef f(n):\n    if n == 0:\n        return \"done\"\n    f(n - 1)\n\nprint(f(3))\n```",
      "options": [
       {
        "id": "a",
        "value": "`done`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">done</code>"
       },
       {
        "id": "b",
        "value": "(אין פלט)",
        "type": "text",
        "html": "(אין פלט)"
       },
       {
        "id": "c",
        "value": "`None`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">None</code>"
       },
       {
        "id": "d",
        "value": "שגיאה: `RecursionError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">RecursionError</code>"
       }
      ],
      "correctId": "c",
      "explanation": "`f(0)` מחזירה `\"done\"`, אבל `f(1)` קוראת ל-`f(0)` ולא מחזירה את התוצאה, ולכן מחזירה `None`; כך גם `f(2)` ו-`f(3)`. הקריאות נעצרות כרגיל, ולכן אין שגיאה, ו-`print` מדפיסה `None`.",
      "recap": "בלי return בצעד הפונקציה מחזירה None.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def f(n):\n    if n == 0:\n        return \"done\"\n    f(n - 1)\n\nprint(f(3))</code></pre>",
      "explanationHtml": "<code class=\"tok\" dir=\"ltr\">f(0)</code> מחזירה <code class=\"tok\" dir=\"ltr\">\"done\"</code>, אבל <code class=\"tok\" dir=\"ltr\">f(1)</code> קוראת ל-<code class=\"tok\" dir=\"ltr\">f(0)</code> ולא מחזירה את התוצאה, ולכן מחזירה <code class=\"tok\" dir=\"ltr\">None</code>; כך גם <code class=\"tok\" dir=\"ltr\">f(2)</code> ו-<code class=\"tok\" dir=\"ltr\">f(3)</code>. הקריאות נעצרות כרגיל, ולכן אין שגיאה, ו-<code class=\"tok\" dir=\"ltr\">print</code> מדפיסה <code class=\"tok\" dir=\"ltr\">None</code>.",
      "recapHtml": "בלי return בצעד הפונקציה מחזירה None."
     },
     {
      "id": "C06-Q2",
      "question": "מה ידפיס הקוד הבא?\n```python\ndef g(n):\n    if n == 0:\n        return 0\n    return n + g(n - 2)\n\nprint(g(5))\n```",
      "options": [
       {
        "id": "a",
        "value": "`0`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">0</code>"
       },
       {
        "id": "b",
        "value": "שגיאה: `TypeError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">TypeError</code>"
       },
       {
        "id": "c",
        "value": "`9`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">9</code>"
       },
       {
        "id": "d",
        "value": "שגיאה: `RecursionError`",
        "type": "text",
        "html": "שגיאה: <code class=\"tok\" dir=\"ltr\">RecursionError</code>"
       }
      ],
      "correctId": "d",
      "explanation": "הקריאות הן 5, 3, 1, -1, -3, ... : המספר האי-זוגי מדלג על 0, ומקרה הבסיס `n == 0` לא נתפס לעולם. אחרי כאלף קריאות נזרקת `RecursionError`. `9` היה נכון אילו הבסיס היה `n <= 0`.",
      "recap": "הצעד חייב להגיע בדיוק למקרה הבסיס.",
      "questionHtml": "מה ידפיס הקוד הבא?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def g(n):\n    if n == 0:\n        return 0\n    return n + g(n - 2)\n\nprint(g(5))</code></pre>",
      "explanationHtml": "הקריאות הן 5, 3, 1, -1, -3, ... : המספר האי-זוגי מדלג על 0, ומקרה הבסיס <code class=\"tok\" dir=\"ltr\">n == 0</code> לא נתפס לעולם. אחרי כאלף קריאות נזרקת <code class=\"tok\" dir=\"ltr\">RecursionError</code>. <code class=\"tok\" dir=\"ltr\">9</code> היה נכון אילו הבסיס היה <code class=\"tok\" dir=\"ltr\">n &lt;= 0</code>.",
      "recapHtml": "הצעד חייב להגיע בדיוק למקרה הבסיס."
     },
     {
      "id": "C06-Q3",
      "step": {
       "type": "findbug",
       "prompt": "כלי AI כתב פונקציה שסופרת את הספרות של מספר שלם $n\\ge 0$. אבל `count_digits(5)` מחזירה 2. באיזו שורה הבאג?",
       "lines": [
        "def count_digits(n):",
        "    if n == 0:",
        "        return 1",
        "    return 1 + count_digits(n // 10)"
       ],
       "bugIndex": 1,
       "code": true,
       "explain": "`count_digits(5)` מחשבת `1 + count_digits(0)`, ו-`count_digits(0)` מחזירה 1, כלומר ספרה נוספת שלא קיימת. מקרה הבסיס צריך להיות מספר חד-ספרתי: `if n < 10:`.",
       "promptHtml": "כלי AI כתב פונקציה שסופרת את הספרות של מספר שלם <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>≥</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">n\\ge 0</annotation></semantics></math></span>. אבל <code class=\"tok\" dir=\"ltr\">count_digits(5)</code> מחזירה 2. באיזו שורה הבאג?",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">count_digits(5)</code> מחשבת <code class=\"tok\" dir=\"ltr\">1 + count_digits(0)</code>, ו-<code class=\"tok\" dir=\"ltr\">count_digits(0)</code> מחזירה 1, כלומר ספרה נוספת שלא קיימת. מקרה הבסיס צריך להיות מספר חד-ספרתי: <code class=\"tok\" dir=\"ltr\">if n &lt; 10:</code>.",
       "linesHtml": [
        "def count_digits(n):",
        "    if n == 0:",
        "        return 1",
        "    return 1 + count_digits(n // 10)"
       ]
      },
      "recap": "מקרה בסיס שגוי מוסיף ערך לכל תוצאה.",
      "recapHtml": "מקרה בסיס שגוי מוסיף ערך לכל תוצאה."
     },
     {
      "id": "C06-Q4",
      "step": {
       "type": "findbug",
       "prompt": "הפונקציה אמורה להחזיר את האיבר **הקטן** ביותר ברשימה לא ריקה, אבל `rec_min([4, 2, 9])` מחזירה 9. באיזו שורה הבאג?",
       "lines": [
        "def rec_min(lst):",
        "    if len(lst) == 1:",
        "        return lst[0]",
        "    rest = rec_min(lst[1:])",
        "    if lst[0] > rest:",
        "        return lst[0]",
        "    return rest"
       ],
       "bugIndex": 4,
       "code": true,
       "explain": "`rest` הוא המינימום של השאר. הפונקציה צריכה להחזיר את `lst[0]` רק כשהוא **קטן** מ-`rest`. התנאי `>` הופך אותה לפונקציית מקסימום. מקרה הבסיס והקריאה עצמה תקינים.",
       "promptHtml": "הפונקציה אמורה להחזיר את האיבר <strong>הקטן</strong> ביותר ברשימה לא ריקה, אבל <code class=\"tok\" dir=\"ltr\">rec_min([4, 2, 9])</code> מחזירה 9. באיזו שורה הבאג?",
       "explainHtml": "<code class=\"tok\" dir=\"ltr\">rest</code> הוא המינימום של השאר. הפונקציה צריכה להחזיר את <code class=\"tok\" dir=\"ltr\">lst[0]</code> רק כשהוא <strong>קטן</strong> מ-<code class=\"tok\" dir=\"ltr\">rest</code>. התנאי <code class=\"tok\" dir=\"ltr\">&gt;</code> הופך אותה לפונקציית מקסימום. מקרה הבסיס והקריאה עצמה תקינים.",
       "linesHtml": [
        "def rec_min(lst):",
        "    if len(lst) == 1:",
        "        return lst[0]",
        "    rest = rec_min(lst[1:])",
        "    if lst[0] &gt; rest:",
        "        return lst[0]",
        "    return rest"
       ]
      },
      "recap": "בדקו כל השוואה על דוגמה קטנה.",
      "recapHtml": "בדקו כל השוואה על דוגמה קטנה."
     },
     {
      "id": "C06-Q5",
      "question": "כלי AI כתב פונקציה שמחזירה את האינדקס של המופע **האחרון** של התו `c` במחרוזת `s`:\n```python\ndef last_index(s, c):\n    if s[-1] == c:\n        return len(s) - 1\n    return last_index(s[:-1], c)\n```\nהיא עברה את הבדיקה `last_index(\"banana\", \"n\") == 4`. איזו מהקריאות הבאות **נכשלת בשגיאה**?",
      "options": [
       {
        "id": "a",
        "value": "`last_index(\"abc\", \"a\")`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">last_index(\"abc\", \"a\")</code>"
       },
       {
        "id": "b",
        "value": "`last_index(\"a\", \"a\")`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">last_index(\"a\", \"a\")</code>"
       },
       {
        "id": "c",
        "value": "`last_index(\"nn\", \"n\")`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">last_index(\"nn\", \"n\")</code>"
       },
       {
        "id": "d",
        "value": "`last_index(\"banana\", \"x\")`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">last_index(\"banana\", \"x\")</code>"
       }
      ],
      "correctId": "d",
      "explanation": "כשהתו לא נמצא, המחרוזת מתקצרת עד `\"\"`, ואז `s[-1]` זורק `IndexError`: חסר מקרה בסיס למחרוזת ריקה. בשאר הקריאות התו נמצא, והפונקציה עוצרת לפני שהמחרוזת מתרוקנת. התיקון: `if s == \"\": return -1` בתחילת הפונקציה.",
      "recap": "בדקו גם קלט שבו הערך לא נמצא.",
      "questionHtml": "כלי AI כתב פונקציה שמחזירה את האינדקס של המופע <strong>האחרון</strong> של התו <code class=\"tok\" dir=\"ltr\">c</code> במחרוזת <code class=\"tok\" dir=\"ltr\">s</code>:<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def last_index(s, c):\n    if s[-1] == c:\n        return len(s) - 1\n    return last_index(s[:-1], c)</code></pre>היא עברה את הבדיקה <code class=\"tok\" dir=\"ltr\">last_index(\"banana\", \"n\") == 4</code>. איזו מהקריאות הבאות <strong>נכשלת בשגיאה</strong>?",
      "explanationHtml": "כשהתו לא נמצא, המחרוזת מתקצרת עד <code class=\"tok\" dir=\"ltr\">\"\"</code>, ואז <code class=\"tok\" dir=\"ltr\">s[-1]</code> זורק <code class=\"tok\" dir=\"ltr\">IndexError</code>: חסר מקרה בסיס למחרוזת ריקה. בשאר הקריאות התו נמצא, והפונקציה עוצרת לפני שהמחרוזת מתרוקנת. התיקון: <code class=\"tok\" dir=\"ltr\">if s == \"\": return -1</code> בתחילת הפונקציה.",
      "recapHtml": "בדקו גם קלט שבו הערך לא נמצא."
     }
    ]
   },
   {
    "id": "C07",
    "order": 7,
    "icon": "🔁",
    "title": "איטרטיבי ↔ רקורסיבי, חיפוש בינארי ובדיקות",
    "goal": "אחרי השלב הזה אפשר להמיר רקורסיה פשוטה ללולאה ולהפך, לעקוב אחרי חיפוש בינארי רקורסיבי ולבחור בדיקות שחושפות באג.",
    "source": "ai-verified",
    "boss": false,
    "lesson": {
     "html": "\n    <p>רקורסיה עם קריאה אחת שמקטינה ב-1 הופכת ללולאה: <b>מקרה הבסיס</b> הוא הערך ההתחלתי, ו<b>הצעד</b> הוא גוף הלולאה. הלולאה חוסכת את מחסנית הקריאות ואת המגבלה של כאלף קריאות.</p>\n    <pre><code>def fact_r(n):\n    if n == 0:\n        return 1\n    return n * fact_r(n - 1)\n\ndef fact_i(n):\n    x = 1\n    for i in range(1, n + 1):\n        x = x * i\n    return x\n\nprint(fact_r(5), fact_i(5))</code></pre>\n    <p>הפלט:</p><pre><code>120 120</code></pre>\n    <p><b>חיפוש בינארי רקורסיבי</b>: במקום לולאה, כל קריאה מקבלת את הטווח <code>lo</code>, <code>hi</code> וקוראת לעצמה על החצי הנכון. מקרה הבסיס: טווח ריק (<code>lo &gt; hi</code>) מחזיר <code>-1</code>.</p>\n    <pre><code>def bs(lst, t, lo, hi):\n    if lo &gt; hi:\n        return -1\n    mid = (lo + hi) // 2\n    if lst[mid] == t:\n        return mid\n    if lst[mid] &lt; t:\n        return bs(lst, t, mid + 1, hi)\n    return bs(lst, t, lo, mid - 1)\n\nnums = [3, 6, 9, 12, 15]\nprint(bs(nums, 12, 0, len(nums) - 1))</code></pre>\n    <p>הפלט:</p><pre><code>3</code></pre>\n    <p><b>כתיבת בדיקות</b> (למשל עם <code>assert</code>) לפני שסומכים על קוד, במיוחד של כלי AI: קלט ריק, איבר אחד, ערך בהתחלה ובסוף, ערך שלא קיים, ומקרים שבהם הסדר \"כמעט\" נכון.</p>\n    <div class=\"lesson-rule\">🔑 מתכון: לכל בדיקה כתבו מראש את התשובה הנכונה, ורק אז הריצו את הפונקציה ובדקו.</div>\n    <div class=\"lesson-trap\">⚠️ בדיקות \"קלות\" (רשימה ממוינת, ערך שנמצא באמצע) עוברות גם בקוד שגוי. בדיקה טובה מכוונת למקום שבו הקוד עלול להישבר.</div>"
    },
    "questions": [
     {
      "id": "C07-Q1",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ndef r(n):\n    if n == 0:\n        return 1\n    return 3 * r(n - 1)\n\ndef it(n):\n    x = 1\n    for i in range(n):\n        x = x * 3\n    return x\n\nprint(r(4) + it(2))\n```",
       "answer": 90,
       "tol": 0,
       "explain": "שתי הפונקציות מחשבות $3^n$: הבסיס 1 הוא הערך ההתחלתי, והכפל ב-3 הוא גוף הלולאה. $3^4+3^2=81+9=90$.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def r(n):\n    if n == 0:\n        return 1\n    return 3 * r(n - 1)\n\ndef it(n):\n    x = 1\n    for i in range(n):\n        x = x * 3\n    return x\n\nprint(r(4) + it(2))</code></pre>",
       "explainHtml": "שתי הפונקציות מחשבות <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>3</mn><mi>n</mi></msup></mrow><annotation encoding=\"application/x-tex\">3^n</annotation></semantics></math></span>: הבסיס 1 הוא הערך ההתחלתי, והכפל ב-3 הוא גוף הלולאה. <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><msup><mn>3</mn><mn>4</mn></msup><mo>+</mo><msup><mn>3</mn><mn>2</mn></msup><mo>=</mo><mn>81</mn><mo>+</mo><mn>9</mn><mo>=</mo><mn>90</mn></mrow><annotation encoding=\"application/x-tex\">3^4+3^2=81+9=90</annotation></semantics></math></span>."
      },
      "recap": "בסיס = ערך התחלתי, צעד = גוף הלולאה.",
      "recapHtml": "בסיס = ערך התחלתי, צעד = גוף הלולאה."
     },
     {
      "id": "C07-Q2",
      "step": {
       "type": "fillblank",
       "prompt": "הפונקציה הרקורסיבית `ds(n)` מחזירה `n % 10 + ds(n // 10)` (ו-`n` עבור $n<10$). השלימו את השורה החסרה בגרסה האיטרטיבית כך שתחזיר את סכום הספרות של $n\\ge 0$.",
       "lines": [
        "def ds_iter(n):",
        "    s = 0",
        "    while n > 0:",
        "        ___",
        "        n = n // 10",
        "    return s"
       ],
       "blankIndex": 3,
       "options": [
        {
         "id": "a",
         "value": "        s = n % 10",
         "type": "text",
         "html": "        s = n % 10"
        },
        {
         "id": "b",
         "value": "        s = s + n",
         "type": "text",
         "html": "        s = s + n"
        },
        {
         "id": "c",
         "value": "        s = s + n // 10",
         "type": "text",
         "html": "        s = s + n // 10"
        },
        {
         "id": "d",
         "value": "        s = s + n % 10",
         "type": "text",
         "html": "        s = s + n % 10"
        }
       ],
       "correctId": "d",
       "code": true,
       "explain": "בכל סיבוב מוסיפים את הספרה האחרונה, `n % 10`, ואז מורידים אותה. `s = n % 10` דורס את הסכום במקום לצבור, ו-`n // 10` הוא המספר בלי הספרה, לא הספרה.",
       "promptHtml": "הפונקציה הרקורסיבית <code class=\"tok\" dir=\"ltr\">ds(n)</code> מחזירה <code class=\"tok\" dir=\"ltr\">n % 10 + ds(n // 10)</code> (ו-<code class=\"tok\" dir=\"ltr\">n</code> עבור <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>&lt;</mo><mn>10</mn></mrow><annotation encoding=\"application/x-tex\">n&lt;10</annotation></semantics></math></span>). השלימו את השורה החסרה בגרסה האיטרטיבית כך שתחזיר את סכום הספרות של <span class=\"math-inline\"><math dir=\"ltr\" xmlns=\"http://www.w3.org/1998/Math/MathML\"><semantics><mrow><mi>n</mi><mo>≥</mo><mn>0</mn></mrow><annotation encoding=\"application/x-tex\">n\\ge 0</annotation></semantics></math></span>.",
       "explainHtml": "בכל סיבוב מוסיפים את הספרה האחרונה, <code class=\"tok\" dir=\"ltr\">n % 10</code>, ואז מורידים אותה. <code class=\"tok\" dir=\"ltr\">s = n % 10</code> דורס את הסכום במקום לצבור, ו-<code class=\"tok\" dir=\"ltr\">n // 10</code> הוא המספר בלי הספרה, לא הספרה.",
       "linesHtml": [
        "def ds_iter(n):",
        "    s = 0",
        "    while n &gt; 0:",
        "        ___",
        "        n = n // 10",
        "    return s"
       ]
      },
      "recap": "צבירה בלולאה: s = s + ספרה.",
      "recapHtml": "צבירה בלולאה: s = s + ספרה."
     },
     {
      "id": "C07-Q3",
      "step": {
       "type": "numeric",
       "prompt": "מה ידפיס הקוד?\n```python\ncalls = [0]\n\ndef bs(lst, t, lo, hi):\n    calls[0] += 1\n    if lo > hi:\n        return -1\n    mid = (lo + hi) // 2\n    if lst[mid] == t:\n        return mid\n    if lst[mid] < t:\n        return bs(lst, t, mid + 1, hi)\n    return bs(lst, t, lo, mid - 1)\n\nnums = [2, 4, 6, 8, 10, 12, 14]\nbs(nums, 5, 0, len(nums) - 1)\nprint(calls[0])\n```",
       "answer": 4,
       "tol": 0,
       "explain": "קריאה 1: טווח 0..6, `mid=3`, 8 גדול מ-5. קריאה 2: טווח 0..2, `mid=1`, 4 קטן מ-5. קריאה 3: טווח 2..2, `mid=2`, 6 גדול מ-5. קריאה 4: טווח 2..1 ריק, מחזירה `-1`. סך הכול 4 קריאות.",
       "promptHtml": "מה ידפיס הקוד?<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>calls = [0]\n\ndef bs(lst, t, lo, hi):\n    calls[0] += 1\n    if lo &gt; hi:\n        return -1\n    mid = (lo + hi) // 2\n    if lst[mid] == t:\n        return mid\n    if lst[mid] &lt; t:\n        return bs(lst, t, mid + 1, hi)\n    return bs(lst, t, lo, mid - 1)\n\nnums = [2, 4, 6, 8, 10, 12, 14]\nbs(nums, 5, 0, len(nums) - 1)\nprint(calls[0])</code></pre>",
       "explainHtml": "קריאה 1: טווח 0..6, <code class=\"tok\" dir=\"ltr\">mid=3</code>, 8 גדול מ-5. קריאה 2: טווח 0..2, <code class=\"tok\" dir=\"ltr\">mid=1</code>, 4 קטן מ-5. קריאה 3: טווח 2..2, <code class=\"tok\" dir=\"ltr\">mid=2</code>, 6 גדול מ-5. קריאה 4: טווח 2..1 ריק, מחזירה <code class=\"tok\" dir=\"ltr\">-1</code>. סך הכול 4 קריאות."
      },
      "recap": "ערך שלא נמצא: הקריאה האחרונה היא על טווח ריק.",
      "recapHtml": "ערך שלא נמצא: הקריאה האחרונה היא על טווח ריק."
     },
     {
      "id": "C07-Q4",
      "step": {
       "type": "findbug",
       "prompt": "חיפוש בינארי רקורסיבי, אבל `bs([5], 5, 0, 0)` מחזירה `-1`. באיזו שורה הבאג?",
       "lines": [
        "def bs(lst, t, lo, hi):",
        "    if lo >= hi:",
        "        return -1",
        "    mid = (lo + hi) // 2",
        "    if lst[mid] == t:",
        "        return mid",
        "    if lst[mid] < t:",
        "        return bs(lst, t, mid + 1, hi)",
        "    return bs(lst, t, lo, mid - 1)"
       ],
       "bugIndex": 1,
       "code": true,
       "explain": "טווח עם איבר אחד (`lo == hi`) אינו ריק, אבל `lo >= hi` מחזיר `-1` בלי לבדוק אותו. הטווח ריק רק כש-`lo > hi`.",
       "promptHtml": "חיפוש בינארי רקורסיבי, אבל <code class=\"tok\" dir=\"ltr\">bs([5], 5, 0, 0)</code> מחזירה <code class=\"tok\" dir=\"ltr\">-1</code>. באיזו שורה הבאג?",
       "explainHtml": "טווח עם איבר אחד (<code class=\"tok\" dir=\"ltr\">lo == hi</code>) אינו ריק, אבל <code class=\"tok\" dir=\"ltr\">lo &gt;= hi</code> מחזיר <code class=\"tok\" dir=\"ltr\">-1</code> בלי לבדוק אותו. הטווח ריק רק כש-<code class=\"tok\" dir=\"ltr\">lo &gt; hi</code>.",
       "linesHtml": [
        "def bs(lst, t, lo, hi):",
        "    if lo &gt;= hi:",
        "        return -1",
        "    mid = (lo + hi) // 2",
        "    if lst[mid] == t:",
        "        return mid",
        "    if lst[mid] &lt; t:",
        "        return bs(lst, t, mid + 1, hi)",
        "    return bs(lst, t, lo, mid - 1)"
       ]
      },
      "recap": "בסיס החיפוש הבינארי: lo > hi.",
      "recapHtml": "בסיס החיפוש הבינארי: lo &gt; hi."
     },
     {
      "id": "C07-Q5",
      "question": "כלי AI כתב פונקציה רקורסיבית שבודקת אם רשימה ממוינת בסדר עולה:\n```python\ndef is_sorted(lst):\n    if len(lst) <= 1:\n        return True\n    if lst[0] > lst[1]:\n        return False\n    return is_sorted(lst[2:])\n```\nעל איזה מהקלטים הבאים היא מחזירה תשובה **שגויה**?",
      "options": [
       {
        "id": "a",
        "value": "`[]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[]</code>"
       },
       {
        "id": "b",
        "value": "`[2, 1]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[2, 1]</code>"
       },
       {
        "id": "c",
        "value": "`[1, 3, 2, 4]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 3, 2, 4]</code>"
       },
       {
        "id": "d",
        "value": "`[1, 2, 3, 4]`",
        "type": "text",
        "html": "<code class=\"tok\" dir=\"ltr\">[1, 2, 3, 4]</code>"
       }
      ],
      "correctId": "c",
      "explanation": "הצעד מקדם ב-2 (`lst[2:]`) ולכן משווה רק את הזוגות (1, 3) ו-(2, 4), ולא את הזוג (3, 2) שביניהם. על `[1, 3, 2, 4]` היא מחזירה `True`. ברשימה ריקה, ב-`[2, 1]` וברשימה ממוינת התשובה נכונה; התיקון הוא `lst[1:]`.",
      "recap": "בדיקה טובה מכוונת לזוג שהקוד מדלג עליו.",
      "questionHtml": "כלי AI כתב פונקציה רקורסיבית שבודקת אם רשימה ממוינת בסדר עולה:<pre class=\"code-block\" dir=\"ltr\" data-lang=\"python\"><code>def is_sorted(lst):\n    if len(lst) &lt;= 1:\n        return True\n    if lst[0] &gt; lst[1]:\n        return False\n    return is_sorted(lst[2:])</code></pre>על איזה מהקלטים הבאים היא מחזירה תשובה <strong>שגויה</strong>?",
      "explanationHtml": "הצעד מקדם ב-2 (<code class=\"tok\" dir=\"ltr\">lst[2:]</code>) ולכן משווה רק את הזוגות (1, 3) ו-(2, 4), ולא את הזוג (3, 2) שביניהם. על <code class=\"tok\" dir=\"ltr\">[1, 3, 2, 4]</code> היא מחזירה <code class=\"tok\" dir=\"ltr\">True</code>. ברשימה ריקה, ב-<code class=\"tok\" dir=\"ltr\">[2, 1]</code> וברשימה ממוינת התשובה נכונה; התיקון הוא <code class=\"tok\" dir=\"ltr\">lst[1:]</code>.",
      "recapHtml": "בדיקה טובה מכוונת לזוג שהקוד מדלג עליו."
     }
    ]
   },
   {
    "id": "C08",
    "order": 8,
    "icon": "🏆",
    "title": "אתגר הרקורסיה",
    "goal": "אחרי השלב הזה אפשר לפתור שאלות בגודל מבחן על ערכים מוחזרים, ספירת קריאות, מקרה בסיס שלא נתפס, חיפוש בינארי רקורסיבי וקוד של AI.",
    "source": "ai-verified",
    "boss": true,
    "lesson": {
     "html": "\n    <p>אתגר סיום: שאלות בגודל מבחן ממאגר השאלות. לפני שפותרים, הזכירו לעצמכם את הכללים:</p>\n    <ul><li>ערכים מוחזרים מחשבים בטבלה, מהבסיס למעלה.</li>\n    <li>שתי קריאות בכל צעד: ספרו צמתים בעץ הקריאות.</li>\n    <li>הצעד חייב להגיע בדיוק למקרה הבסיס, אחרת <code>RecursionError</code>.</li>\n    <li>רקורסיה פשוטה אפשר לכתוב כלולאה: בסיס = ערך התחלתי.</li>\n    <li>חיפוש בינארי רקורסיבי: lo, hi ו-mid בכל קריאה.</li>\n    <li>קוד של AI בודקים על מקרי קצה, למשל קלט ריק.</li></ul>\n    <div class=\"lesson-rule\">🔑 בכל שאלה כתבו את הכלל שעליו הסתמכתם לפני שאתם בוחרים תשובה.</div>"
    },
    "questions": [
     {
      "bankId": "SAMP-11-Q6",
      "recap": "ערכי פיבונאצ'י: טבלה מהבסיס למעלה.",
      "recapHtml": "ערכי פיבונאצ'י: טבלה מהבסיס למעלה."
     },
     {
      "bankId": "SAMP-11-Q7",
      "recap": "קריאות ב-fib: C(n) = 1 + C(n-1) + C(n-2).",
      "recapHtml": "קריאות ב-fib: C(n) = 1 + C(n-1) + C(n-2)."
     },
     {
      "bankId": "SAMP-11-Q9",
      "recap": "קפיצה ב-2 ממספר אי-זוגי מדלגת על בסיס n == 0.",
      "recapHtml": "קפיצה ב-2 ממספר אי-זוגי מדלגת על בסיס n == 0."
     },
     {
      "bankId": "SAMP-11-Q12",
      "recap": "רקורסיה פשוטה שקולה ללולאה.",
      "recapHtml": "רקורסיה פשוטה שקולה ללולאה."
     },
     {
      "bankId": "SAMP-11-Q13",
      "recap": "חיפוש בינארי רקורסיבי: mid בכל קריאה.",
      "recapHtml": "חיפוש בינארי רקורסיבי: mid בכל קריאה."
     },
     {
      "bankId": "SAMP-11-Q15",
      "recap": "רשימה ריקה לא מגיעה לבסיס len(lst) == 1.",
      "recapHtml": "רשימה ריקה לא מגיעה לבסיס len(lst) == 1."
     }
    ]
   }
  ]
 }
};
