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
    found = [(norm(p["text"]).count(w), p) for p in PASSAGES]
    found = [(n, p) for n, p in found if n > 0]
    found.sort(key=lambda f: f[0], reverse=True)    # a tie keeps the notes' own order
    return found[:k], len(found)


def build_prompt(question, passages, honest_line=""):
    """Augmentation: the instruction, then each passage with where it sits, then the question."""
    text = ("Answer the question using these passages from our course notes. Name the lecture your answer comes from."
            + honest_line + "\n\n")
    for i, p in enumerate(passages, start=1):
        text += f"[{i}] Lecture {p['lecture']}, \"{p['section']}\"\n{p['text']}\n\n"
    return text + "Question: " + question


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
