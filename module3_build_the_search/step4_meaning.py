"""Step 4: measure how close two meanings are.

Run:    python step4_meaning.py
        python step4_meaning.py "any question"     (makes its numbers on your laptop with gte-small)
Check:  python checks/check_step4.py      (no API calls)
"""
import sys

from given import BY_ID, by_score, get_question, numbers_for, passages, place_of, scoreboard, show
from step3_rare_words import score_rare


def closeness(a, b):
    total = 0
    # TODO: your code here: for each pair x, y in zip(a, b), add x * y
    return total


# ---------- Given: uses your closeness ----------
def by_meaning(numbers, pool=None):
    """Passage ids, best first, ranked by your closeness(numbers, the passage's numbers)."""
    pool = passages if pool is None else pool
    return [p["id"] for p in sorted(pool, key=lambda p: closeness(numbers, p["numbers"]), reverse=True)]


if __name__ == "__main__":
    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
        print(text)
        show(by_meaning(numbers_for(text)))
        sys.exit()
    q = get_question("B")
    print(q["q"])
    print("Its first six numbers:", [round(x, 3) for x in q["numbers"][:6]], f"... {len(q['numbers'])} in all")
    print("Closeness to L10.s03.1:", round(closeness(q["numbers"], BY_ID["L10.s03.1"]["numbers"]), 3), "\n")
    show(by_meaning(q["numbers"]), q)
    f = get_question("F")
    print(f"\n{f['q']}\n  By its words: place {place_of(by_score(score_rare, f['q']), f)}. "
          f"By its meaning: place {place_of(by_meaning(f['numbers']), f)}.\n")
    scoreboard({"Rare words": lambda q: by_score(score_rare, q["q"])[:3],
                "Meaning": lambda q: by_meaning(q["numbers"])[:3]})
