"""Step 9: which part failed? Three failures, one question each.

Run:    python step9_which_part_failed.py
Check:  python checks/check_step9.py      (no API calls)
"""
from given import get_question

CHOICES = ("the search", "the answer", "not a search")

CASES = [
    (get_question("B")["q"],
     "Keyword search. The right passage was at place 27, so the LLM never saw it."),
    (get_question("X")["q"],
     'Nothing in the notes covers it. The LLM answered: "Lecture 8".'),
    ("What is Lecture 6 about?",
     "Search by meaning returned passages from Lectures 4, 8 and 9."),
]

# For each case, which part failed? One of CHOICES.
ANSWERS = ["", "", ""]     # TODO: one of CHOICES for each case


if __name__ == "__main__":
    for (q, facts), a in zip(CASES, ANSWERS):
        print(f"{q}\n  {facts}\n  You said: {a}\n")
