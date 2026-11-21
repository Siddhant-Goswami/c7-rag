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
    # TODO(1): numbers_for each passage's text, in order. Save the list to CACHE as JSON, and return it.
    raise NotImplementedError


NUMBERS = passage_numbers()


def nearest(question, k=3):
    """The k passages whose numbers are closest to the question's. Returns (score, passage) pairs, best first."""
    # TODO(2): turn the question into numbers. Score every passage with closeness (NUMBERS and PASSAGES
    # are in the same order: zip them). Sort best first. Return the first k.
    raise NotImplementedError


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
