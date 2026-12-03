# -*- coding: utf-8 -*-
"""App configuration for the video engine (tools/video/vid.py and friends)."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]

APP_NAME = "חשיבה חישובית ותכנותית"
COURSE_CODE = ""
SITE = "https://adirbuskila.github.io/computational-thinking-quiz/"
BANK = "questions.json"
# The app's checks (tools/verify/check.py, 571 claims) re-run the shipped answers with Python; they are not simulators a
# video script imports, so there is nothing to put on sys.path. Scripts verify their code with videos/widgets/w_py.py.
SIM_PATHS = []

# No real exam bank: every question of this app is original and exam-STYLE (AI-built, each answer run and checked).
# The video's exam scene is an "exam-style question" and is never called a real exam question (see docs/VIDEO_PLAN.md).
DESC_PITCH = "הסבר, דוגמאות שרצות צעד אחר צעד, ושאלה בסגנון מבחן עם המלכודת שלה"

# same order, names and icons as course.config.json "needHelp" (the app's course order). The guided levels are C01..C08
# in every course, so a video id is the course letter + the level number: P03 = python_primm/C03.
COURSES = [
    ("algo_repr", "חשיבה אלגוריתמית וייצוג בינארי", "🧮"),
    ("python_primm", "יסודות פייתון: קרא-חזה-הרץ", "🐍"),
    ("loops", "תנאים ולולאות", "🔄"),
    ("functions_debug", "פונקציות וניפוי שגיאות (גם בקוד של AI)", "🐞"),
    ("lists_complexity", "רשימות וסיבוכיות", "📊"),
    ("recursion", "רקורסיה", "🔁"),
]
LETTER = {"A": "algo_repr", "P": "python_primm", "L": "loops", "F": "functions_debug", "T": "lists_complexity",
          "R": "recursion"}

BONUS_GOAL = {}

SRC = ROOT / "courses"
# the level files are JS object literals: COURSE_LEVEL("loops", {id: "C01", ..., goal: "…", boss: true, ...}); only the
# boss level (C08) has bankId references, but every regex accepts JSON-quoted keys too
REF = re.compile(r'"?bankId"?\s*:\s*"([^"]+)"')
BOSS = re.compile(r'"?boss"?\s*:\s*true')
GOAL = re.compile(r'"?goal"?\s*:\s*"((?:[^"\\]|\\.)*)"')


def level_file(video_id):
    return SRC / LETTER[video_id[0]] / f"C{video_id[1:3]}.js"


def quiz_ids():
    """bank ids used by any guided-course quiz (the boss levels); level questions are inline and never solved either"""
    return {m.group(1) for f in SRC.glob("*/*.js") for m in REF.finditer(f.read_text(encoding="utf-8"))}


def boss_ids():
    return quiz_ids()


def is_boss(video_id):
    f = level_file(video_id)
    return f.exists() and BOSS.search(f.read_text(encoding="utf-8")) is not None


def level_goal(course, level_id):
    """level_id is the video id (P03) or the level id (C03)"""
    f = SRC / course / f"C{level_id[1:3]}.js"
    m = GOAL.search(f.read_text(encoding="utf-8")) if f.exists() else None
    return json.loads(f'"{m.group(1)}"') if m else ""
