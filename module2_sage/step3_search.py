"""Step 3 — Semantic search over the course notes. No vector database.

Run:    python step3_search.py
Check:  python checks/check_step3.py
"""
import glob

import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

# TODO(1): BUILD THE CORPUS. One dict per file in data/notes/*.txt (sorted),
# with two keys: "id" (the path) and "text" (the file contents).
corpus = ...

# TODO(2): BUILD THE MATRIX. Encode every chunk's text, normalized.
# One row per chunk: shape (6, 384). This array IS your vector database.
matrix = ...


def semantic_search(query, k=3):
    """Return the top-k chunks for the query, as (id, score, text) tuples,
    highest score first."""
    # TODO(3): three moves:
    #   1. embed the query (normalized) -> q, shape (384,)
    #   2. scores = matrix @ q      <- cosine similarity with the WHOLE corpus
    #      in one line. This is the line vector databases optimize.
    #   3. np.argsort gives ascending order; you want the top k descending.
    # Return [(corpus[i]["id"], float(scores[i]), corpus[i]["text"]) for those i].
    raise NotImplementedError


if __name__ == "__main__":
    # The query that broke Sage in production. Note what it does NOT contain:
    # no week number, no lecture title, no keyword that appears in the notes.
    for qid, score, text in semantic_search("When will I learn how to automate my job?"):
        print(f"{score:.3f}  {qid}")
        print(f"       {text.splitlines()[0]}\n")
    # Expected on top: the workflows-and-agents note. Grep could never.
