"""Step 7: the scoreboard. Five questions, three ways to retrieve, marked by rules.

Run:    python step7_scoreboard.py                     your ladder, 3 runs
        python step7_scoreboard.py --one-rung meaning  every question by meaning, 1 run
Check:  python checks/check_step7.py                   (live API calls)
"""
import re
import sys

from given import LECTURES, METER, QUESTIONS, RULES, passes, reset_meter
from step1_by_words import answer_with
from step4_by_meaning import nearest
from step5_honest_miss import HONEST
from step6_let_it_search import ask_with_search


# ---------- three ways to retrieve ----------
def by_number(question):
    """The Lecture 12 move: find the lecture number in the question, hand over that lecture's notes."""
    m = re.search(r"\blecture\s*(\d+)", question, re.I)
    found = [l for l in LECTURES if m and l["number"] == int(m.group(1))]
    if not found:
        return "No lecture number in the question."
    l = found[0]
    return answer_with(question, [{"lecture": l["number"], "section": l["title"], "text": l["notes"]}])


def by_words(question):
    """The model writes the exact words, as many searches as it needs (step 6)."""
    return ask_with_search(question)[0]


def by_meaning(question):
    """The 3 nearest passages, with the honest line (steps 4 and 5)."""
    return answer_with(question, [p for _, p in nearest(question)], HONEST)


RUNGS = {"number": by_number, "words": by_words, "meaning": by_meaning}

# TODO(1): your design. Which rung does each question need? Look at what each question hands you.
# Each value is "number", "words" or "meaning".
LADDER = {
    "Q1": "",
    "Q2": "",
    "Q3": "",
    "Q4": "",
    "Q5": "",
}


def score(ladder, runs):
    """Ask every question `runs` times through its rung. Returns {qid: (passes, tokens in per ask)}."""
    out = {}
    for qid, question in QUESTIONS.items():
        reset_meter()
        # TODO(2): ask the question `runs` times through RUNGS[ladder[qid]], and count how many
        # answers pass (passes(qid, answer)). Store (that count, METER["tokens_in"] // runs) in out[qid].
        raise NotImplementedError
    return out


if __name__ == "__main__":
    if "--one-rung" in sys.argv:
        rung = sys.argv[sys.argv.index("--one-rung") + 1]
        ladder, runs = {qid: rung for qid in QUESTIONS}, 1
    else:
        ladder, runs = LADDER, 3
    print(f"{runs} run{'s' if runs > 1 else ''} per question.\n")
    results = score(ladder, runs)
    for qid, (ok, tokens) in results.items():
        print(f"  {qid}  {ladder[qid]:<8} {ok}/{runs} pass   {tokens:>6,} tokens   passes when {RULES[qid][0]}")
    total = sum(ok for ok, _ in results.values())
    print(f"\n{total} of {runs * len(results)} passed.")
