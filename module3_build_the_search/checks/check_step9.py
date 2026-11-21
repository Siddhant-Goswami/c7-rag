"""Check step 9: you named the part that failed, for all three cases.

No API calls.
Run from module3_build_the_search/:  python checks/check_step9.py
"""
from _util import done, fail, ok

from step9_which_part_failed import ANSWERS, CASES, CHOICES

RIGHT = ["the search", "the answer", "not a search"]
WHY = ["The right passage never reached the LLM. Fix the search, not the prompt.",
       "There was nothing to find. The prompt let it answer anyway.",
       "The question carries a number. That is get_lecture(6), the tool from Lecture 12 (Practice set 3)."]

if len(ANSWERS) != len(CASES) or any(a not in CHOICES for a in ANSWERS):
    fail(f"ANSWERS needs one of {CHOICES} for each of the {len(CASES)} cases")
for n, ((q, facts), a, right, why) in enumerate(zip(CASES, ANSWERS, RIGHT, WHY), start=1):
    if a != right:
        fail(f"case {n} ({q!r}): not {a!r}", "read the facts again: did the right passage reach the LLM?")
    ok(f"case {n}: {right}. {why}")
done("Step 9")
