"""Check step 5: your honest line is a contract your code can check.

Makes live API calls (needs GROQ_API_KEY in .env): Q4 three times, Q3 once.
Run from module2_words_and_meaning/:  python checks/check_step5.py
"""
from _util import done, fail, ok

from given import Q3, Q4, passes
from step1_by_words import answer_with
from step4_by_meaning import nearest
from step5_honest_miss import HONEST, MISS_WORDS, is_honest_miss

if not MISS_WORDS.strip():
    fail("MISS_WORDS is empty", "TODO(1)")
if MISS_WORDS.lower() not in HONEST.lower():
    fail(f"your HONEST line never asks for {MISS_WORDS!r}", "the model can only say the words if your line asks for them")
if not HONEST.startswith(" "):
    fail("start HONEST with a space: it is added to the end of a sentence")
if not is_honest_miss(MISS_WORDS.upper() + ".") or is_honest_miss("Lecture 7 shows it."):
    fail("is_honest_miss should find MISS_WORDS in any case, and nothing else")
ok(f"the contract: HONEST asks for {MISS_WORDS!r}, and is_honest_miss looks for it")

print("Asking Q4 three times with the honest line (live)...")
hits = [p for _, p in nearest(Q4)]
caught = 0
for run in range(3):
    a = answer_with(Q4, hits, HONEST)
    caught += is_honest_miss(a)
    print(f"     run {run + 1}: {'logged' if is_honest_miss(a) else 'MISSED'}  |  {' '.join(a.split())[:90]}")
if caught < 3:
    fail(f"your code caught {caught} of 3 misses", "make HONEST a contract: reply with EXACTLY the words you look for")
ok("3 of 3 misses logged by your code")

print("Asking Q3, which the notes do answer, with the honest line (live)...")
a = answer_with(Q3, [p for _, p in nearest(Q3)], HONEST)
if is_honest_miss(a) or not passes("Q3", a):
    fail(f"with your line, the model refused Q3 too: {' '.join(a.split())[:150]!r}", "the line should only fire when the passages do not answer")
ok("Q3 still answered: the line fires only on a real miss")
done("Step 5")
