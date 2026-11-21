"""Step 1: search by its words.

Ctrl+F across every passage. No model in the search, only in the answer.

Run:    python step1_by_words.py
        python step1_by_words.py "any words"
Check:  python checks/check_step1.py      (one live API call)
"""
import sys

from given import PASSAGES, Q2, ask_model, norm


def search_words(words, k=3):
    """The passages that contain these exact words, most mentions first.
    Returns (the top k as (mentions, passage) pairs, how many passages matched in all)."""
    w = norm(words)
    # TODO(1): for every passage, count how many times w appears in norm(passage["text"]).
    # Keep only the passages with at least one mention, sort them most mentions first,
    # and return (the first k as (mentions, passage) pairs, how many there were in all).
    raise NotImplementedError


def build_prompt(question, passages, honest_line=""):
    """Augmentation: the instruction, then each passage with where it sits, then the question."""
    text = ("Answer the question using these passages from our course notes. Name the lecture your answer comes from."
            + honest_line + "\n\n")
    # TODO(2): for each passage, numbered from 1, add:
    #   [1] Lecture 10, "Why models hallucinate"
    #   <the passage's text>
    #   <a blank line>
    # Then return the text with "Question: <the question>" at the end.
    raise NotImplementedError


def answer_with(question, passages, honest_line=""):
    """Generation: one call with the prompt above."""
    return ask_model([{"role": "user", "content": build_prompt(question, passages, honest_line)}])["content"]


def show(words):
    hits, total = search_words(words, k=10)
    lectures = sorted({p["lecture"] for _, p in search_words(words, k=len(PASSAGES))[0]})
    print(f'"{words}": {total} passages, in {len(lectures)} lecture{"s" if len(lectures) != 1 else ""} {lectures}')
    for n, p in hits[:3]:
        print(f"   {n} mention{'s' if n > 1 else ' '}  {p['id']:<10} Lecture {p['lecture']}, {p['section']}")
    return hits


if __name__ == "__main__":
    if sys.argv[1:]:
        show(" ".join(sys.argv[1:]))
        raise SystemExit
    show("verifier")
    hits = show("Verifier's Law")
    print(f"\n{Q2}  (with the top 3 for \"Verifier's Law\")")
    print("  " + answer_with(Q2, [p for _, p in hits[:3]]).strip().replace("\n", "\n  ")[:400])
    print()
    show("making things up")
