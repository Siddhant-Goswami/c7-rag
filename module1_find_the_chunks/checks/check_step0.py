"""Check step 0: the loop runs the tool, hands the row back, and you named the three steps.

Makes live API calls (needs GROQ_API_KEY in .env).
Run from module1_find_the_chunks/:  python checks/check_step0.py
"""
import re

from _util import done, fail, ok

from step0_three_steps import STEPS, answer

print("Asking Q1 (live)...")
text, calls = answer("What is Lecture 6 about?")
if not any(c.get("number") == 6 for c in calls):
    fail(f"the model never asked for get_lecture(6). It asked for: {calls}",
         "the card is given; if this repeats, check that you send [LOOKUP_CARD] in TODO(3) too")
ok("the model asked for get_lecture(6), and your code ran it")
if not re.search(r"databas", text or "", re.I):
    fail(f"the answer does not mention databases: {text!r}",
         "TODO(2): the tool message must carry the result as JSON text, with the call's id")
ok("the answer says databases: it came from the row your code fetched")

print("Asking 'When is Lecture 12?' (live)...")
text, calls = answer("When is Lecture 12?")
if not re.search(r"14", text or "") or not re.search(r"nov", text or "", re.I):
    fail(f"the answer does not give Saturday 14 November: {text!r}")
ok("Lecture 12: 14 November, read off the sheet")

want = {1: "retriev", 2: "augment", 3: "generat"}
for n, stem in want.items():
    word = str(STEPS.get(n, "")).strip().lower()
    if not word:
        fail(f"STEPS[{n}] is empty", "TODO(4): one word for what happens at that step")
    if not word.startswith(stem):
        fail(f"STEPS[{n}] is {word!r}. Read what the line under # {n} does, and name that.",
             "step 1 fetches the data, step 2 adds it to the prompt, step 3 writes the answer")
ok("1 retrieval, 2 augmentation, 3 generation: retrieval-augmented generation")

print("\nAnswer out loud before you move on: swap the sheet for Supabase. Which of the three steps changes?")
done("Step 0")
