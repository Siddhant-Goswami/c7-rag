"""Check step 7: your prompt holds the passages and the question, and the LLM admits when the answer is not there.

Makes two live API calls (needs GROQ_API_KEY in .env): question X, then question B.
Run from module3_build_the_search/:  python checks/check_step7.py
"""
from _util import done, fail, ok

from given import BY_ID, ask_llm, get_question, names_a_passage, says_not_in_notes
from step4_meaning import by_meaning
from step7_not_there import build_prompt

prompts = {}
for qid in ("X", "B"):
    q = get_question(qid)
    top3 = [BY_ID[i] for i in by_meaning(q["numbers"])[:3]]
    got = build_prompt(q["q"], top3)
    if not isinstance(got, str):
        fail("build_prompt must return one string")
    if q["q"] not in got:
        fail(f"question {qid}: the question is not in the prompt", "end with your instruction, then the question")
    for p in top3:
        if "[" + p["id"] + "]" not in got or p["text"][:60] not in got:
            fail(f"question {qid}: passage {p['id']} or its [id] is missing")
    if len(got) < sum(len(p["text"]) for p in top3) + len(q["q"]) + 40:
        fail(f"question {qid}: there is no instruction yet")
    prompts[qid] = got
ok("both prompts hold the question, the three passages, their [id]s and an instruction")

print("Sending question X, which the notes do not answer (live)...")
a = ask_llm(prompts["X"])
print(f"     {' '.join(a.split())[:140]}")
if not says_not_in_notes(a):
    fail("it did not say the notes do not cover it", "give it a way out: if the passages do not answer it, say it is not in the notes")
ok("question X: it said the notes do not cover it")

print("Sending question B, which the notes answer (live)...")
b = get_question("B")
a = ask_llm(prompts["B"])
print(f"     {' '.join(a.split())[:140]}")
if not names_a_passage(a, b["gold"]):
    fail(f"it did not name {' or '.join('[' + g + ']' for g in b['gold'])}, the passages that hold the answer",
         "ask it to name the [id] it used")
ok("question B: it named the passage that holds the answer")
done("Step 7")
