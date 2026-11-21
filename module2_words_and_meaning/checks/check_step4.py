"""Check step 4: the pile becomes numbers once, and the nearest passage to Q3 is Lecture 10's.

One live API call (needs GROQ_API_KEY in .env).
Run from module2_words_and_meaning/:  python checks/check_step4.py
"""
from _util import done, fail, ok

from given import PASSAGES, Q1, Q3, passes
from step1_by_words import answer_with
from step4_by_meaning import CACHE, NUMBERS, nearest

if len(NUMBERS) != len(PASSAGES) or len(NUMBERS[0]) != 384:
    fail(f"NUMBERS should hold {len(PASSAGES)} lists of 384 numbers")
if not CACHE.exists():
    fail("the numbers were not saved to .numbers.json", "json.dumps the list and CACHE.write_text it")
ok(f"{len(NUMBERS)} passages turned into numbers, saved once")

hits = nearest(Q3, k=5)
scores = [s for s, _ in hits]
if len(hits) != 5 or scores != sorted(scores, reverse=True):
    fail("nearest(question, k) should return k (score, passage) pairs, best first")
if hits[0][1]["id"] != "L10.s03.1":
    fail(f"Q3's nearest passage is {hits[0][1]['id']}, want L10.s03.1 'Why models hallucinate'")
ok(f"Q3's nearest: {scores[0]:.3f}  Lecture 10, Why models hallucinate. It shares no words with the question.")

if nearest(Q1, 1)[0][1]["lecture"] == 6:
    print("  (Q1's nearest is Lecture 6 this time. Usually it is not: look at what comes back.)")
else:
    ok(f"Q1's nearest is Lecture {nearest(Q1, 1)[0][1]['lecture']}, not 6: a number is not a meaning")

print("Asking Q3 with the nearest 3 (live)...")
a = answer_with(Q3, [p for _, p in hits[:3]])
if not passes("Q3", a):
    fail(f"the answer does not point to Lecture 10: {' '.join(a.split())[:200]!r}", "run it again; if it repeats, read the prompt")
ok("Q3 passes: Lecture 10")
done("Step 4")
