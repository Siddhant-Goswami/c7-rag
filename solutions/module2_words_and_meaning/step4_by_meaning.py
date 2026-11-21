"""Step 4: search by its meaning.

Turn every passage into numbers once. Then a question's nearest passages are a sort.

Run:    python step4_by_meaning.py
        python step4_by_meaning.py "any question"
Check:  python checks/check_step4.py      (one live API call)
"""
import json
import sys
from pathlib import Path

from given import PASSAGES, Q1, Q3
from step1_by_words import answer_with, search_words
from step2_embed import numbers_for
from step3_closeness import closeness

CACHE = Path(__file__).parent / ".numbers.json"


def passage_numbers():
    """Every passage's 384 numbers, made once and kept in .numbers.json. Retrieval later never re-embeds the pile."""
    if CACHE.exists():
        saved = json.loads(CACHE.read_text())
        if len(saved) == len(PASSAGES):
            return saved
    print(f"Turning {len(PASSAGES)} passages into numbers (once, about 20 s)...")
    saved = [numbers_for(p["text"]) for p in PASSAGES]
    CACHE.write_text(json.dumps(saved))
    return saved


NUMBERS = passage_numbers()


def nearest(question, k=3):
    """The k passages whose numbers are closest to the question's. Returns (score, passage) pairs, best first."""
    q = numbers_for(question)
    scored = [(closeness(q, v), p) for v, p in zip(NUMBERS, PASSAGES)]
    scored.sort(key=lambda s: s[0], reverse=True)
    return scored[:k]


def show(question, k=3):
    print(question)
    hits = nearest(question, k)
    for score, p in hits:
        print(f"   {score:.3f}  {p['id']:<10} Lecture {p['lecture']}, {p['section']}")
    return hits


if __name__ == "__main__":
    if sys.argv[1:]:
        show(" ".join(sys.argv[1:]))
        raise SystemExit
    print(f'By its words, "making things up": {search_words("making things up")[1]} passages.\n')
    hits = show(Q3)
    print("\n  " + answer_with(Q3, [p for _, p in hits]).strip().replace("\n", "\n  ")[:400])
    print()
    show(Q1)
