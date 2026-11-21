"""Step 3: paste it all, until it does not fit.

Run:    python step3_paste_it_all.py
Check:  python checks/check_step3.py      (one live request, refused before the model reads it)
"""
from given import LECTURES, Q2, Refused, ask_model, count_tokens

# TODO(1): the most tokens GPT-OSS 120B reads at once on Groq: its context window.
# Look it up on console.groq.com/docs/models. Write the exact number.
WINDOW = 0

# Every lecture's notes, one after another: the sheet, plus everything the sheet leaves out.
ALL_NOTES = "\n\n".join(f"Lecture {l['number']}: {l['title']}\n{l['notes']}" for l in LECTURES)


def copies_to_cross(tokens, window):
    """The fewest copies of a text of this many tokens that, pasted together, go over the window."""
    # TODO(2): arithmetic, no model. 4 copies of 30,000 is 120,000: under 131,072. 5 copies is over.
    raise NotImplementedError


def paste(copies, question):
    """Send `copies` copies of ALL_NOTES with the question. Returns the answer, or the refusal as text."""
    content = (ALL_NOTES + "\n\n") * copies + "Question: " + question
    print(f"  sending {copies} cop{'y' if copies == 1 else 'ies'}: about {count_tokens(content):,} tokens")
    # TODO(3): send it as one user message and return the reply's content.
    # If Groq refuses, ask_model raises Refused: catch it and return f"REFUSED, HTTP {e.status}: {e.message}"
    raise NotImplementedError


if __name__ == "__main__":
    n = count_tokens(ALL_NOTES)
    print(f"All twelve lectures of notes: {n:,} tokens. The window: {WINDOW:,}.")
    print(f"Copies to cross the window: {copies_to_cross(n, WINDOW)}\n")

    print("Paste it once:")
    print("  " + paste(1, Q2)[:400])

    print(f"\nPaste it {copies_to_cross(n, WINDOW)} times:")
    print("  " + paste(copies_to_cross(n, WINDOW), Q2)[:400])
