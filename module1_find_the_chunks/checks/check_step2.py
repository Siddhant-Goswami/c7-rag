"""Check step 2: the three fixes run, and each one fails in its own way.

Makes live API calls (needs GROQ_API_KEY in .env).
Run from module1_find_the_chunks/:  python checks/check_step2.py
"""
from _util import done, fail, ok

from given import Q2
from step2_three_fixes import RUBRIC, fix1_number, fix2_keyword, fix3_paste_sheet

if fix1_number(Q2) != "Not found":
    fail(f"fix1_number(Q2) returned {fix1_number(Q2)!r}", 'Q2 has no digits, so it should return "Not found"')
ok('fix 1: no number, so "Not found". (The answer is in the data, though.)')

if not isinstance(RUBRIC, str) or len(RUBRIC) < 30:
    fail("RUBRIC is not written yet")
print("Fix 2 (live)...")
keyword, rows = fix2_keyword(Q2)
if not isinstance(rows, list):
    fail(f"rows is {type(rows).__name__}, not a list", "TODO(3): a list comprehension over get_sheet().splitlines()")
if not keyword or len(keyword.split()) > 6:
    fail(f"the model picked {keyword!r}: that is not one keyword", "tighten the RUBRIC: one word or short phrase, no other text")
ok(f"fix 2: the model picked {keyword!r}, and {len(rows)} sheet line(s) contain it")

print("Fix 3 (live)...")
text, n = fix3_paste_sheet(Q2)
if not 1500 < n < 8000:
    fail(f"the sheet counted as {n} tokens", "count_tokens(sheet): the whole sheet, not the answer")
if not isinstance(text, str) or not text.strip():
    fail("fix3_paste_sheet returned no answer")
ok(f"fix 3: the sheet is {n:,} tokens, and it fits")
print("\n     " + " ".join(text.split())[:300] + "\n")
print("  Did it say Lecture 1? The sheet holds dates and titles. What you paste has to contain the answer.")
done("Step 2")
