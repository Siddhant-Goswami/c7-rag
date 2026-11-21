"""Step 2: an embedding is a list of numbers.

Run:    python step2_embed.py
Check:  python checks/check_step2.py      (no API calls; the model runs on your laptop)
"""
from sentence_transformers import SentenceTransformer

# gte-small: the model the Retrieval Bench loads in your browser. 384 numbers per text, about 70 MB, runs on a CPU.
# The first run downloads it once. After that it works offline.
model = SentenceTransformer("thenlper/gte-small")


def numbers_for(text):
    """384 numbers for a text. normalize_embeddings=True makes every list the same length: 1."""
    # TODO(1): model.encode the text with normalize_embeddings=True, and return it as a plain list (.tolist()).
    raise NotImplementedError


def length(v):
    """How long the arrow is: the square root of the sum of the squares."""
    # TODO(2): one line. Pythagoras, in 384 directions.
    raise NotImplementedError


if __name__ == "__main__":
    for text in ["Why is the model making things up?", "A table needs a primary key so every row is unique."]:
        v = numbers_for(text)
        print(f"{text!r}\n   {len(v)} numbers. The first eight: {[round(x, 3) for x in v[:8]]}  length: {length(v):.3f}\n")
