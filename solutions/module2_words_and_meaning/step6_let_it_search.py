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

SEARCH_CARD = {"type": "function", "function": {
    "name": "search_notes",
    "description": "Searches the 100xEngineers Cohort 8 lecture notes (Lectures 1 to 12) for passages that contain "
                   "the exact words you give. Returns up to 3 passages, each with its lecture number. Use 1 to 3 "
                   "words exactly as they would appear in the notes. If nothing comes back, try other words.",
    "parameters": {"type": "object",
                   "properties": {"words": {"type": "string", "description": "The exact words to look for, 1 to 3 words."}},
                   "required": ["words"]},
}}
MAX_ROUNDS = 6


def run_search(words):
    """The server's side of the tool: plain code, the same search as step 1."""
    hits, total = search_words(words, k=3)
    if not hits:
        return {"found": 0, "message": "No passage contains those exact words."}
    return [{"lecture": p["lecture"], "section": p["section"], "text": p["text"]} for _, p in hits]


def ask_with_search(question):
    """The loop. Returns (the answer, the list of words the model searched for)."""
    messages = [{"role": "user", "content": question}]
    searches = []
    for _ in range(MAX_ROUNDS):
        reply = ask_model(messages, [SEARCH_CARD])
        if not reply.get("tool_calls"):
            return reply["content"], searches
        messages.append(reply)
        for call in reply["tool_calls"]:
            words = json.loads(call["function"]["arguments"]).get("words", "")
            searches.append(words)
            print(f"  search {len(searches)}: {words!r}")
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": json.dumps(run_search(words))})
    return f"(stopped after {MAX_ROUNDS} rounds: the server ends the loop)", searches


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or Q5
    print(question)
    reset_meter()
    text, searches = ask_with_search(question)
    print("\n" + text.strip())
    print(f"\nSearches: {len(searches)}. Calls: {METER['calls']}. Tokens in: {METER['tokens_in']:,}.")
