"""Check step 1: you predicted, you wrote the other ways to ask, and you watched it guess.

Makes live API calls (needs GROQ_API_KEY in .env).
Run from module1_find_the_chunks/:  python checks/check_step1.py
"""
import re

from _util import done, fail, ok

from given import Q2
from step1_break_it import PREDICTION, TWO_HUNDRED_WAYS, without_the_tool

if PREDICTION not in ("an error", "the right lecture", "a wrong lecture"):
    fail(f"PREDICTION is {PREDICTION!r}", 'one of "an error", "the right lecture", "a wrong lecture"')
ok(f"you predicted: {PREDICTION}")

ways = [w.strip() for w in TWO_HUNDRED_WAYS if isinstance(w, str) and w.strip()]
if len(set(w.lower() for w in ways)) < 4:
    fail(f"TWO_HUNDRED_WAYS has {len(set(ways))} different questions. Write at least three more.")
for w in ways:
    if "verifier" in w.lower():
        fail(f"{w!r} uses the word 'verifier'", "your users will not all know the name. Ask it the way they would.")
    if re.search(r"\d", w):
        fail(f"{w!r} has a number in it", "the point is a question with no number")
ok(f"{len(ways)} ways to ask Q2, none with the name, none with a number")

print("Asking Q2 with no tool (live)...")
text = without_the_tool(Q2)
if not isinstance(text, str) or len(text.strip()) < 10:
    fail(f"without_the_tool returned {text!r}", 'return ask_model([...])["content"]')
ok("the model answered with nothing to go on:")
print("\n     " + " ".join(text.split())[:300] + "\n")
print("  Is that Lecture 1 of this course? If not, retrieval failed, so generation guessed.")
print("  Now try one of your TWO_HUNDRED_WAYS with the tool: python step0_three_steps.py \"...\"")
done("Step 1")
