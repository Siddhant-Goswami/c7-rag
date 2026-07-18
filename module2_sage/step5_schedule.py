"""Step 5 — Sage's keyword path: the schedule tool.

"What week is the RAG practical?" needs no embeddings. It's Module 1's
metadata filter in a new domain — and rebuilding it should take you about
sixty seconds. That speed is the point.

Run:    python step5_schedule.py
Check:  python checks/check_step5.py
"""
import json

from groq import Groq

client = Groq()

SESSIONS = json.load(open("data/sessions.json"))


def get_sessions(week=None, track=None, topic=None):
    """Filter the cohort schedule.

    week  — int, keep only that week
    track — "code" or "no-code"; sessions marked "both" always match
    topic — keep sessions whose topics list contains it, e.g. "rag"
    """
    # TODO(1): THE METADATA FILTER, again. Start from all of SESSIONS and keep
    # an entry only if it survives every filter that was actually passed:
    #   week  given -> entry["week"] == week
    #   track given -> entry["track"] is that track OR "both"
    #   topic given -> topic in entry["topics"]
    # A list comprehension or a small loop — your choice.
    raise NotImplementedError


# --- the same three layers you wired in Module 1 ---------------------------

# TODO(2): the tool schema. You wrote one of these for the weather tool;
# write this one from memory. name "get_sessions"; all three parameters
# optional (week integer, track string, topic string); required: [].
# Make the description earn its keep — the model routes by reading it.
# Remember the lesson from the weather schema: optional parameters need
# nullable types (e.g. ["integer", "null"]) because models emit null for
# filters they don't use, and the API validates against your schema.
TOOLS = [
    {
        "type": "function",
        "function": {
            # your schema here
        },
    }
]


def logistics_answer(query):
    messages = [
        {
            "role": "system",
            "content": "You answer questions about the 100x Applied AI cohort "
            "schedule. Use the tool. Answer only from tool output.",
        },
        {"role": "user", "content": query},
    ]
    while True:
        # tool calling runs on the 70B model — same lesson as Module 1:
        # "smallest model that stays accurate" is decided per job, and 8B
        # doesn't stay accurate at tool-call syntax
        resp = client.chat.completions.create(
            model="llama-3.3-70b-versatile", messages=messages, tools=TOOLS
        )
        msg = resp.choices[0].message
        if not msg.tool_calls:
            return msg.content
        # TODO(3): the loop body — append msg, execute each tool call with
        # get_sessions(**args), append each result as a "tool" message.
        # You wrote this in Module 1; write it again without peeking.
        raise NotImplementedError


if __name__ == "__main__":
    # Filter by hand first — no LLM anywhere:
    print(json.dumps(get_sessions(week=4), indent=2))
    # Then through the three layers:
    print(logistics_answer("What week is the RAG practical, and what date for the code track?"))
