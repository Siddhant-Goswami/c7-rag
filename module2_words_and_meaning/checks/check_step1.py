"""Check step 1: Ctrl+F across every passage, and a prompt that says where each passage sits.

One live API call (needs GROQ_API_KEY in .env).
Run from module2_words_and_meaning/:  python checks/check_step1.py
"""
from _util import done, fail, ok

from given import Q2, passes
from step1_by_words import answer_with, build_prompt, search_words

hits, total = search_words("verifier", k=3)
if total != 24:
    fail(f'"verifier" matched {total} passages, want 24', "count norm(words) in norm(text) for EVERY passage")
if [n for n, _ in hits] != sorted([n for n, _ in hits], reverse=True) or hits[0][0] != 4:
    fail(f"hits are not most mentions first: {[n for n, _ in hits]}", "sort by the count, biggest first")
ok('"verifier": 24 passages, most mentions first')

hits, total = search_words("Verifier’s Law", k=3)
if total != 2 or {p["lecture"] for _, p in hits} != {1}:
    fail(f'"Verifier’s Law" (curly apostrophe) matched {total}, want 2 passages, both Lecture 1', "use norm() on both sides")
if search_words("making things up")[1] != 0:
    fail('"making things up" should match nothing')
ok('"Verifier\'s Law": 2 passages, both Lecture 1. "making things up": 0.')

prompt = build_prompt("Q?", [p for _, p in hits], " HONEST.")
if not prompt.startswith("Answer the question") or " HONEST." not in prompt.split("\n")[0]:
    fail("the instruction (with the honest line) must come first, on the first line")
if '[1] Lecture 1, "What was actually missing"' not in prompt or '[2] Lecture 1, "What to do next"' not in prompt:
    fail("each passage starts with its number, lecture and section, like: [1] Lecture 1, \"What was actually missing\"")
if not prompt.endswith("Question: Q?"):
    fail("the prompt must end with 'Question: <the question>'")
ok("the prompt: instruction, numbered passages with where each sits, then the question")

print("Asking Q2 with the top 3 (live)...")
a = answer_with(Q2, [p for _, p in hits])
if not passes("Q2", a):
    fail(f"the answer does not say Lecture 1: {' '.join(a.split())[:200]!r}")
ok("Q2 passes: Lecture 1")
done("Step 1")
