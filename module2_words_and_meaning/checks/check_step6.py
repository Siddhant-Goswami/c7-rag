"""Check step 6: the server runs the search, the model follows the path.

Makes live API calls (needs GROQ_API_KEY in .env).
Run from module2_words_and_meaning/:  python checks/check_step6.py
"""
from _util import done, fail, ok

from given import Q5, passes
from step6_let_it_search import SEARCH_CARD, ask_with_search, run_search

desc = SEARCH_CARD["function"]["description"].lower()
if len(desc) < 80 or "exact" not in desc:
    fail("the card's description is too thin", "say what it searches, that it matches the EXACT words, what comes back, and what to do on nothing")
ok("the card says what it searches and that the words must be exact")

r = run_search("UI builders")
if not isinstance(r, list) or r[0].get("lecture") != 10 or set(r[0]) != {"lecture", "section", "text"}:
    fail(f'run_search("UI builders") should return a list of {{lecture, section, text}}, the first from Lecture 10. Got {str(r)[:120]}')
if run_search("zebra crossing") != {"found": 0, "message": "No passage contains those exact words."}:
    fail("when nothing matches, run_search returns the 'found: 0' message, so the model knows to try other words")
ok("run_search: passages with where they sit, or a clear 'nothing'")

print("Asking Q5 with the search card (live, a few rounds)...")
a, searches = ask_with_search(Q5)
if not searches:
    fail("the model never searched", "check the loop: tool_calls -> run_search -> tool message -> ask again")
if not passes("Q5", a):
    fail(f"the answer does not name Lovable and Antigravity: {' '.join(a.split())[:200]!r}  searches: {searches}")
ok(f"{len(searches)} searches: {searches}")
ok("Q5 passes: Lovable, Google AI Studio, Antigravity")
done("Step 6")
