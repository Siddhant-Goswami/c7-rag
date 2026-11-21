"""Check step 7: your tables hold the domain, your server only runs SELECTs, and SQL answers what it can.

Makes live API calls (needs GROQ_API_KEY in .env).
Run from module1_find_the_chunks/:  python checks/check_step7.py
"""
from _util import done, fail, ok

from given import LECTURES
from step7_sql import SCHEMA, answer_with_sql, build_db, run_sql

for table in ("lectures", "sections", "words"):
    if f"CREATE TABLE {table}" not in SCHEMA:
        fail(f"SCHEMA has no {table} table", "TODO(1)")
if SCHEMA.count("--") < 3:
    fail("each table needs a comment line saying what it holds", "the model reads the schema, never the rows")
ok("three tables, each saying what it holds")

db = build_db()
counts = {t: db.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in ("lectures", "sections", "words")}
want = {"lectures": 19, "sections": 154, "words": sum(len(l["words"]) for l in LECTURES)}
for t in want:
    if t == "lectures" and counts[t] >= 13:
        continue   # the sheet grows; at least 13 numbered lectures
    if counts[t] != want[t]:
        fail(f"the {t} table has {counts[t]} rows, want {want[t]}", "one row per distinct (lecture, section); one per word")
ok(f"rows: {counts}")

for bad in ["DELETE FROM lectures", "SELECT 1; DROP TABLE lectures", "drop table words"]:
    try:
        run_sql(db, bad)
        fail(f"run_sql ran {bad!r}", "the server runs a single SELECT only")
    except ValueError:
        pass
if run_sql(db, "select count(*) from lectures;")[0][0] < 13:
    fail("run_sql refused a plain SELECT ending in ';'")
ok("the server runs one SELECT, and refuses anything that writes")

print("Asking 'Which lectures use Supabase?' (live)...")
text, sql, rows = answer_with_sql("Which lectures use Supabase?")
nums = {r[0] for r in rows if r and isinstance(r[0], int)}
if not {7, 8} <= nums and "7" not in text:
    fail(f"expected Lectures 7 and 8. SQL: {sql}  rows: {rows}")
ok(f"{' '.join(sql.split())}  ->  {rows}")

print("\nNow run the file and watch Q3. Answer out loud: why does SQL have nothing to match?")
done("Step 7")
