"""Step 7: to label it, know the domain. Then let the model write the query.

Lecture 6's method: name the things, what each one has, and how they connect. Turn that into
tables, and a question can become a query. The model writes it. The server runs it.

Run:    python step7_sql.py
        python step7_sql.py "your own question about the course"
Check:  python checks/check_step7.py      (live API calls)
"""
import re
import sqlite3
import sys
from datetime import datetime

from given import LECTURES, PASSAGES, Q2, ask_model, sheet_rows

# The domain model, as tables. The model reads this, so every table says what it holds.
# (Supabase runs Postgres. This is SQLite, on your laptop. The SQL is the same.)
SCHEMA = """
-- every lecture of the course, from the course sheet
CREATE TABLE lectures (number INTEGER PRIMARY KEY, day TEXT, title TEXT, type TEXT, tools TEXT, arc TEXT);
-- day is YYYY-MM-DD. tools is a comma-separated list. arc is like 'Arc 2: LLM primitives'.

-- the section headings of each lecture's notes (Lectures 1 to 12)
CREATE TABLE sections (lecture INTEGER REFERENCES lectures(number), title TEXT);

-- the key terms each lecture teaches: the "Words from this lecture" box of its notes (Lectures 1 to 12)
CREATE TABLE words (lecture INTEGER REFERENCES lectures(number), word TEXT);
"""


def iso(date):
    """'Fri 20 Nov 2026' -> '2026-11-20', so days sort in order."""
    return datetime.strptime(date, "%a %d %b %Y").strftime("%Y-%m-%d")


def build_db():
    """Make the tables and fill them: lectures from the sheet, sections and words from the notes."""
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    for r in sheet_rows():
        db.execute("INSERT INTO lectures VALUES (?, ?, ?, ?, ?, ?)",
                   (r["number"], iso(r["date"]), r["title"], r["type"], r["tools"], r["arc"]))
    for section in dict.fromkeys((p["lecture"], p["section"]) for p in PASSAGES):
        db.execute("INSERT INTO sections VALUES (?, ?)", section)
    for l in LECTURES:
        for w in l["words"]:
            db.execute("INSERT INTO words VALUES (?, ?)", (l["number"], w))
    return db


WRITE = ("You write one SQLite query for this schema. Reply with the query only: no explanation, no code fences.\n"
         "Text in the tables has mixed case and extra words around it, so match text with LIKE '%...%'.\n\n"
         "{schema}\n\nQuestion: {question}")


def write_sql(question):
    """Call 1: the model sees the schema, never the rows, and writes the query."""
    sql = ask_model([{"role": "user", "content": WRITE.format(schema=SCHEMA, question=question)}])["content"]
    return re.sub(r"^```\w*|```$", "", sql.strip()).strip()


def run_sql(db, sql):
    """The server runs it, by its own rules: one query, and only a SELECT. It never runs anything that writes."""
    if not sql.lower().startswith(("select", "with")) or ";" in sql.rstrip().rstrip(";"):
        raise ValueError(f"The server runs a single SELECT only. It refused: {sql}")
    return db.execute(sql).fetchall()


def answer_with_sql(question):
    """Retrieve with SQL, augment with the rows, generate. Returns (answer, sql, rows)."""
    db = build_db()
    sql = write_sql(question)
    rows = run_sql(db, sql)
    reply = ask_model([{"role": "user", "content": "Answer the question from these database rows.\n\n"
                                                   f"Query: {sql}\nRows: {rows}\n\nQuestion: {question}"}])
    return reply["content"], sql, rows


if __name__ == "__main__":
    questions = [" ".join(sys.argv[1:])] if sys.argv[1:] else [
        "Which lectures use Supabase?",
        "When does Arc 3 start, and with which lecture?",
        Q2,
        "Why is the model making things up?",
    ]
    for q in questions:
        text, sql, rows = answer_with_sql(q)
        print(f"\n{q}\n  SQL:  {' '.join(sql.split())}\n  rows: {rows[:8]}{' ...' if len(rows) > 8 else ''}")
        print("  " + text.strip().replace("\n", "\n  ")[:300])
