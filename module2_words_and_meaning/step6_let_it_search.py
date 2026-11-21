"""Step 6: let it search.

The model gets one tool, search_notes. It writes the words. Your server runs the search and
hands back what it found. The model may search again. Your server decides when the loop ends.

Run:    python step6_let_it_search.py
        python step6_let_it_search.py "any question about the course"
Check:  python checks/check_step6.py      (live API calls)
"""
import json
import sys

from given import METER, Q5, ask_model, reset_meter
from step1_by_words import search_words

# TODO(1): the card. The model reads only this, so the description must say: what it searches,
# that it matches the EXACT words, what comes back (up to 3 passages with their lecture), how many
# words to send, and what to do when nothing comes back.
SEARCH_CARD = {"type": "function", "function": {
    "name": "search_notes",
    "description": "",
    "parameters": {"type": "object",
                   "properties": {"words": {"type": "string", "description": "The exact words to look for, 1 to 3 words."}},
                   "required": ["words"]},
}}
MAX_ROUNDS = 6


def run_search(words):
    """The server's side of the tool: plain code, the same search as step 1."""
    # TODO(2): search_words(words, k=3). If nothing matched, return
    #   {"found": 0, "message": "No passage contains those exact words."}
    # Otherwise return a list of {"lecture", "section", "text"} dicts, one per passage.
    raise NotImplementedError


def ask_with_search(question):
    """The loop. Returns (the answer, the list of words the model searched for)."""
    messages = [{"role": "user", "content": question}]
    searches = []
    for _ in range(MAX_ROUNDS):
        reply = ask_model(messages, [SEARCH_CARD])
        # TODO(3): the loop body. You wrote it in Lecture 12, with get_lecture.
        #   no tool_calls in the reply -> return (reply["content"], searches)
        #   otherwise: add the reply to messages; for each call, read its "words" argument, add it to
        #   searches, print it, and add the tool message with json.dumps(run_search(words)).
        raise NotImplementedError
    return f"(stopped after {MAX_ROUNDS} rounds: the server ends the loop)", searches


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or Q5
    print(question)
    reset_meter()
    text, searches = ask_with_search(question)
    print("\n" + text.strip())
    print(f"\nSearches: {len(searches)}. Calls: {METER['calls']}. Tokens in: {METER['tokens_in']:,}.")
