# STATUS - computational-thinking (course 660030, new in 2026-27, Python)

No past exams exist. The bank is ORIGINAL exam-style questions (SAMP-NN sets, one per syllabus block),
AI-authored and labeled in the UI ("שאלה מקורית · נבנה בעזרת AI ונבדק"). Every answer a program can decide is
computed by running the code (tools/gen/pyq.py) and re-checked by `PYTHONUTF8=1 py tools/verify/check.py`.

Legacy predecessor: intro-cs-quiz (C), left untouched.

Not public: local repo only. Going public (GitHub repo, Pages, deck tile) needs Adir's OK.

## State (2026-11-30)
- Bank: 201 original questions in SAMP-01..11 (one set per syllabus week 1-11), 11 learn chapters.
- Guided courses: algo_repr, python_primm, loops, functions_debug, lists_complexity, recursion (8 levels each, C08 boss from bankIds).
- Checks: `py tools/verify/check.py` (571 claims, 0 failures), course_lint --strict 0 errors, verify_dom/verify_learn/test_* green,
  factory render_audit 0 findings, escape_scan clean.
- Weeks 5-6 open questions are plain scripts (no def before week 8), checked with stdin/expected-output cases.
- Accent #14b8a6 (teal-500). Blind refuter: 228 course items, no wrong keys; its small findings fixed.
