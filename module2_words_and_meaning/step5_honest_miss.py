"""Step 5: nearest is not right.

Search by meaning always returns its k nearest passages, even when none of them holds the answer.

Run:    python step5_honest_miss.py
Check:  python checks/check_step5.py      (live API calls)
"""
from given import QUESTIONS, Q4, passes
from step1_by_words import answer_with
from step4_by_meaning import nearest

# The honest line: one sentence added to the instruction, for when the passages do not answer.
# TODO(3), after your first run: did "logged as a miss" say yes, every time? If not, rewrite this line
# so the model has to reply with the exact words your code looks for.
HONEST = " If the passages do not answer it, say it is not in the notes."

# TODO(1): the words your code looks for, to log a miss.
MISS_WORDS = ""


def is_honest_miss(answer):
    """True when the model said, in the words you asked for, that the notes do not have it."""
    # TODO(2): is MISS_WORDS in the answer? Ignore case, and treat a curly apostrophe (’) as a straight one.
    raise NotImplementedError


def top_scores():
    """The best score each of the five questions gets by meaning."""
    return {qid: nearest(q, 1)[0][0] for qid, q in QUESTIONS.items()}


if __name__ == "__main__":
    print("The best score by meaning, for each question:")
    for qid, s in top_scores().items():
        print(f"   {qid}  {s:.3f}")

    hits = nearest(Q4)
    print(f"\n{Q4}")
    for score, p in hits:
        print(f"   {score:.3f}  Lecture {p['lecture']}, {p['section']}")

    for line in ("", HONEST):
        print("\nWith the honest line:" if line else "\nWithout the honest line:")
        for run in range(1, 4):
            a = answer_with(Q4, [p for _, p in hits], line)
            print(f"  run {run}: rule {'PASS' if passes('Q4', a) else 'FAIL'}, "
                  f"logged as a miss: {'yes' if is_honest_miss(a) else 'no '}  |  {' '.join(a.split())[:110]}")
