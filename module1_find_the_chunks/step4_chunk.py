"""Step 4: cut it into chunks.

Run:    python step4_chunk.py
        python step4_chunk.py "Which lecture writes mcp_server.py?"
Check:  python checks/check_step4.py      (no API calls: a stand-in model)
"""
import sys

from given import LECTURES, METER, Q2, ask_model, count_tokens, reset_meter

NOT_HERE = "NOT HERE"

# TODO(1): one chunk per lecture: the course already gives you the seam.
# A list of {"lecture": its number, "text": its notes}, one for each lecture in LECTURES.
CHUNKS = ...


def ask_chunks(question):
    """Send the chunks one call at a time, until one holds the answer. Returns (answer, lecture) or (None, None)."""
    for chunk in CHUNKS:
        prompt = (f"Here are the notes of Lecture {chunk['lecture']} of our course.\n\n{chunk['text']}\n\n"
                  f"If these notes answer the question, answer it. If they do not, reply exactly {NOT_HERE}.\n\n"
                  f"Question: {question}")
        # TODO(2): send the prompt as one user message, and keep the reply's content in `reply`.
        reply = ...
        print(f"  call {METER['calls']}: Lecture {chunk['lecture']} -> {reply.strip()[:60]}")
        # TODO(3): if NOT_HERE is not in the reply, this chunk held the answer: return (reply, chunk["lecture"]).
    return None, None


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or Q2
    sizes = [count_tokens(c["text"]) for c in CHUNKS]
    print(f"{len(CHUNKS)} chunks, the biggest is {max(sizes):,} tokens. Every one fits.\n")
    print(question)
    reset_meter()
    text, lecture = ask_chunks(question)
    print(f"\n{text}\n")
    print(f"Calls: {METER['calls']}. Tokens in: {METER['tokens_in']:,}. Waiting: {METER['waited_s']:.0f} s.")
