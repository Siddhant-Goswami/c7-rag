"""Step 0: name the three steps.

The Lecture 12 tool call, unchanged. Your job is to find, in your own loop, the three steps
it already does, and name each one in one word.

Run:    python step0_three_steps.py                       (asks Q1)
        python step0_three_steps.py "When is Lecture 12?"
Check:  python checks/check_step0.py                      (live API calls)
"""
import json
import sys

from given import LOOKUP_CARD, Q1, ask_model, get_lecture

# TODO(4), after the loop runs: one word each. What happens at each numbered step?
# Careful: "an API call" is true of step 1, but step 3 is an API call too. Find words that tell them apart.
STEPS = {
    1: "",
    2: "",
    3: "",
}


def answer(question):
    """Ask one question with the lookup card. Returns (the answer, the tool calls the model asked for)."""
    messages = [{"role": "user", "content": question}]
    reply = ask_model(messages, [LOOKUP_CARD])
    calls = []
    while reply.get("tool_calls"):
        messages.append(reply)
        for call in reply["tool_calls"]:
            args = json.loads(call["function"]["arguments"])
            calls.append(args)
            print("  the model asked for: get_lecture", args)
            # 1
            # TODO(1): run the tool the model asked for, with its arguments. Keep what it returns in `result`.
            result = None
            # 2
            # TODO(2): add the result to the conversation, as the message you saw on the Tool Bench's wire:
            #   {"role": "tool", "tool_call_id": the id of the call, "content": the result, as JSON text}
        # 3
        # TODO(3): ask the model again, with the card, and keep its reply in `reply`.
        raise NotImplementedError("fill in TODOs 1 to 3")
    return reply["content"], calls


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or Q1
    print(question)
    text, calls = answer(question)
    print("\n" + text)
