"""Step 1: break it with a question that has no number.

Run:    python step1_break_it.py
Check:  python checks/check_step1.py      (live API calls)
"""
from given import Q2, ask_model
from step0_three_steps import answer

# TODO(1): before you run, predict. What will the model answer?
# One of: "an error", "the right lecture", "a wrong lecture".
PREDICTION = ""

# TODO(2): you cannot write your users' questions for them. Write at least three more ways a learner
# might ask Q2. Rule: none may contain the words "Verifier's Law", and none may contain a number.
TWO_HUNDRED_WAYS = [
    "Which lecture teaches the law that checks the output?",
]


def with_the_tool(question):
    """The Lecture 12 server: the model gets the lookup card."""
    return answer(question)


def without_the_tool(question):
    """No card, no data. Just the model."""
    # TODO(3): send the question on its own (one user message, no tools) and return the reply's content.
    raise NotImplementedError


if __name__ == "__main__":
    print(f"Q2: {Q2}\nYou predicted: {PREDICTION}\n")

    print("1. With the lookup card")
    text, calls = with_the_tool(Q2)
    print(f"  tool calls: {len(calls)}")
    print("  " + text.strip().replace("\n", "\n  ")[:600])

    print("\n2. With no tool at all")
    print("  " + without_the_tool(Q2).strip().replace("\n", "\n  ")[:600])
