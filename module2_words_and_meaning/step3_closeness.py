"""Step 3: closeness is multiply and add.

Run:    python step3_closeness.py
Check:  python checks/check_step3.py      (no API calls)
"""
from step2_embed import length, numbers_for

# The eight cards from the Retrieval Bench. Before you run: which card is nearest the first one?
CARDS = [
    "The model guesses when it has no facts to go on.",
    "A language model invents an answer it cannot know.",
    "Ask the model to say \"I don't know\" instead of guessing.",
    "A table needs a primary key so every row is unique.",
    "Each order row points to one customer with a foreign key.",
    "The server fetches the row and hands it back to the model.",
    "The model writes a request; it never runs the tool itself.",
    "Store the data so it survives a restart.",
]


def closeness(a, b):
    """Multiply the two lists number by number, and add it all up."""
    # TODO(1): one line, with zip.
    raise NotImplementedError


def cosine(a, b):
    """The textbook formula: closeness, divided by both lengths. With lists of length 1, it is the same number."""
    # TODO(2): one line.
    raise NotImplementedError


if __name__ == "__main__":
    vs = [numbers_for(c) for c in CARDS]
    print(f"Nearest to: {CARDS[0]!r}\n")
    for score, card in sorted(((closeness(vs[0], v), c) for v, c in zip(vs[1:], CARDS[1:])), reverse=True):
        print(f"  {score:.3f}  {card}")
    print(f"\nCards 1 and 2: closeness {closeness(vs[0], vs[1]):.3f}, cosine {cosine(vs[0], vs[1]):.3f}")
