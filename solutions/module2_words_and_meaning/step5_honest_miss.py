"""Step 5: nearest is not right.

Search by meaning always returns its k nearest passages, even when none of them holds the answer.

Run:    python step5_honest_miss.py
Check:  python checks/check_step5.py      (live API calls)
"""
from given import QUESTIONS, Q4, passes
from step1_by_words import answer_with
from step4_by_meaning import nearest

# One sentence, added to the instruction, that tells the model what to do when the passages do not answer.
# "Say it is not in the notes" is a wish: the model says it in its own words, different every run.
# "Reply with exactly ..." is a contract: your code can check for it.
HONEST = " If the passages do not answer the question, reply with exactly: Not in the notes."
# The words your code looks for, to log a miss. The same words your HONEST line asks for.
MISS_WORDS = "not in the notes"


def is_honest_miss(answer):
    """True when the model said, in the words you asked for, that the notes do not have it."""
    return MISS_WORDS.lower() in answer.lower().replace("’", "'")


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
