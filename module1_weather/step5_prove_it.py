"""Step 5 — Prove it: measure the win.

"It feels smaller" is not engineering; a number is. Both payloads already
exist on your disk — measure them in the model's units.

Run:    python step5_prove_it.py
Check:  python checks/check_step5.py
"""
import glob
import json

import tiktoken

from step3_retrieve import get_weather_history

enc = tiktoken.get_encoding("cl100k_base")


def measure():
    """Return (naive_tokens, rag_tokens) for the wedding query."""
    # TODO(1): NAIVE PAYLOAD — what step 0 tried to send.
    # Read every chunks/*.json file, json.dumps the list of all ten, and
    # token-count the result. (No refetching: the corpus is already on disk.)
    naive_tokens = ...

    # TODO(2): RAG PAYLOAD — what step 3 actually sends for the wedding query:
    # get_weather_history("Bengaluru", "2016-01-01", "2025-12-31", month=8),
    # dumped to JSON and token-counted.
    rag_tokens = ...

    return naive_tokens, rag_tokens


if __name__ == "__main__":
    naive, rag = measure()
    print(f"naive payload : {naive:>9,} tokens   (step 0 — died at 128K)")
    print(f"rag payload   : {rag:>9,} tokens   (step 3 — fits with room to spare)")
    print(f"compression   : {naive / rag:,.0f}x, from a filter and a defaultdict")
    # The architecture IS the bill: you can now read a RAG stack's monthly
    # cost off its diagram before a single query runs.
