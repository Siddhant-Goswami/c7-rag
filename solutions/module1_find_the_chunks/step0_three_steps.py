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

# One word each. What happens at each numbered step?
STEPS = {
    1: "retrieval",      # the server runs the tool, and the tool reads the sheet
    2: "augmentation",   # the server adds the row to the prompt
    3: "generation",     # the model writes the answer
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
            result = get_lecture(**args)
            # 2
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": json.dumps(result)})
        # 3
        reply = ask_model(messages, [LOOKUP_CARD])
    return reply["content"], calls


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or Q1
    print(question)
    text, calls = answer(question)
    print("\n" + text)
