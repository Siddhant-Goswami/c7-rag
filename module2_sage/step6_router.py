"""Step 6 — The router: a receptionist in eleven lines.

The receptionist redirects; it never solves. It is a prompt, not a framework.

Run:    python step6_router.py
Check:  python checks/check_step6.py     (live API calls)
"""
import json

from groq import Groq

client = Groq()

# TODO(1): write the receptionist's job description YOURSELF. Requirements:
#   - classify into exactly one of two routes:
#       "logistics" — answerable by filtering the cohort schedule
#                     (weeks, dates, tracks, session titles)
#       "content"   — about ideas taught in the course, advice, meaning,
#                     anything with no clean filter
#   - it must reply with JSON ONLY, e.g. {"route": "logistics"}
#     (that constraint is what stops it wandering off and trying to answer)
# Keep it under ~8 lines. You classified 100 query pairs for homework —
# this prompt is that judgment, codified.
ROUTER_PROMPT = ...


def route(query):
    # TODO(2): one chat.completions.create call:
    #   model "llama-3.1-8b-instant"  (smallest model that stays accurate —
    #                                  this call runs on EVERY query)
    #   messages: system = ROUTER_PROMPT, user = query
    #   response_format = {"type": "json_object"}
    # Parse the reply and return just the route string.
    raise NotImplementedError


if __name__ == "__main__":
    for q in [
        "What week is the RAG practical?",           # clean filter -> logistics
        "When will I learn how to automate my job?", # no filter    -> content
        "Is there a no-code session in week 3?",     # logistics
        "Why does my model make things up?",         # content
    ]:
        print(f"{route(q):>10}  <-  {q}")
