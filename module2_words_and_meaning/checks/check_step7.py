"""Check step 7: your ladder, scored.

Makes live API calls (needs GROQ_API_KEY in .env): each question once through its rung.
Run from module2_words_and_meaning/:  python checks/check_step7.py
"""
from _util import done, fail, ok

from step7_scoreboard import LADDER, RUNGS, score

for qid in ("Q1", "Q2", "Q3", "Q4", "Q5"):
    if LADDER.get(qid) not in RUNGS:
        fail(f"LADDER[{qid!r}] is {LADDER.get(qid)!r}", f"one of {sorted(RUNGS)}")
ok(f"your ladder: {LADDER}")

print("Scoring each question once (live)...")
results = score(LADDER, 1)
if set(results) != {"Q1", "Q2", "Q3", "Q4", "Q5"} or not all(len(v) == 2 for v in results.values()):
    fail("score() should return {qid: (passes, tokens)} for all five")
for qid, (n, tokens) in results.items():
    print(f"     {qid}  {LADDER[qid]:<8} {'pass' if n else 'FAIL'}  {tokens:,} tokens")
total = sum(n for n, _ in results.values())
if total < 4:
    fail(f"{total} of 5 passed", "look at what each question hands you. Which rung fails, and why?")
ok(f"{total} of 5 passed")
print("\nOne run is one sample. Run the file for 3 runs, then try --one-rung meaning.")
done("Step 7")
