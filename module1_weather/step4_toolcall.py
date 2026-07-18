"""Step 4 — Wiring it into the three layers.

Character-for-character the pattern from the tool-calling practical. The only
novelty is psychological: you now know this tool is a RAG system, because its
output used to be too big and no longer is.

Run:    python step4_toolcall.py
Check:  python checks/check_step4.py     (makes live API calls)
"""
import json

from groq import Groq

from step3_retrieve import get_weather_history

client = Groq()

# TODO(1): THE TOOL SCHEMA. Describe get_weather_history to the model.
# Fill in the "function" dict:
#   name        — "get_weather_history"
#   description — say what it returns AND what the optional month does; the
#                 model reads this description to decide when to call you.
#   parameters  — JSON schema: city (string), start_date (string, "YYYY-MM-DD"),
#                 end_date (string, "YYYY-MM-DD"), month (optional — and because
#                 models often emit "month": null, give it type
#                 ["integer", "null"], not plain "integer"; the API validates
#                 the model's arguments against your schema).
#                 required: city, start_date, end_date.
TOOLS = [
    {
        "type": "function",
        "function": {
            # your schema here
        },
    }
]


def keyword_answer(query):
    messages = [
        {
            "role": "system",
            "content": "Use the tool for any historical weather question. "
            "Answer only from tool output.",
        },
        {"role": "user", "content": query},
    ]
    while True:
        # Note the model change: 8B stays accurate for routing and plain
        # generation, but it garbles tool-call syntax often enough to hurt.
        # "The smallest model that stays accurate" is a PER-JOB decision.
        resp = client.chat.completions.create(
            model="llama-3.3-70b-versatile", messages=messages, tools=TOOLS
        )
        msg = resp.choices[0].message
        if not msg.tool_calls:
            return msg.content  # generation

        # TODO(2): THE AGENT LOOP BODY. When the model asks for the tool, YOU
        # are the execution environment. In order:
        #   1. append msg itself to messages (the model's request stays in the
        #      transcript)
        #   2. for each call in msg.tool_calls:
        #        - parse call.function.arguments (it's a JSON string)
        #        - result = get_weather_history(**args)          # retrieval
        #        - append {"role": "tool",
        #                  "tool_call_id": call.id,
        #                  "content": json.dumps(result)}        # augmentation
        raise NotImplementedError


if __name__ == "__main__":
    print(
        keyword_answer(
            "My sister's wedding is in Bengaluru this August. From the last ten "
            "years of data, which weekend is least likely to rain?"
        )
    )
    # The query that produced a 600,000-token traceback in step 0 now comes
    # back with a weekend recommendation grounded in 310 real data points.
    # Find the three letters R, A, G in the loop above before moving on.
