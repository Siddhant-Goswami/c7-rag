"""Step 8: tool call or RAG? Read the bill.

No model in this step. Every number is counted from the prompts your own steps build.

Run:    python step8_prove_it.py
Check:  python checks/check_step8.py
"""
from given import PASSAGES, Q2, count_tokens
from step3_paste_it_all import ALL_NOTES
from step4_chunk import CHUNKS, NOT_HERE
from step5_label import INDEX, WORDS, contents_page
from step6_index import PICK
from step7_sql import SCHEMA, WRITE

# GPT-OSS 120B on Groq, dollars per million tokens. Check console.groq.com/pricing for today's price.
PRICE_IN, PRICE_OUT = 0.15, 0.60
OUT_PER_CALL = 300          # about how many tokens one answer (or one tool request) comes back as


def cost(tokens_in, calls):
    """Dollars for one question: what you send, plus what comes back from each call."""
    # TODO(1): tokens_in at PRICE_IN, plus calls * OUT_PER_CALL at PRICE_OUT. Prices are per million tokens.
    raise NotImplementedError


def monthly(per_question, per_day, days=30):
    """The same question, asked per_day times a day, for a month."""
    # TODO(2)
    raise NotImplementedError


def measure(question=Q2):
    """Tokens sent for one question, and how many calls, for each way you answered it."""
    lecture_1 = "\n\n".join(p["text"] for p in PASSAGES if p["lecture"] == 1)
    return {
        "paste all the notes": (count_tokens(ALL_NOTES + question), 1),
        "one call per chunk, worst case": (sum(count_tokens(c["text"] + NOT_HERE + question) + 40 for c in CHUNKS), len(CHUNKS)),
        "contents page, then one lecture": (count_tokens(PICK.format(page=contents_page(INDEX, WORDS), question=question))
                                            + count_tokens(lecture_1 + question) + 20, 2),
        "the model writes SQL": (count_tokens(WRITE.format(schema=SCHEMA, question=question)) + 80, 2),
    }


if __name__ == "__main__":
    per_day = 500
    print(f"One question: {Q2!r}. Asked {per_day} times a day.\n")
    print(f"{'approach':<34}{'tokens in':>10}{'calls':>7}{'per question':>14}{'per month':>12}")
    for name, (tokens, calls) in measure().items():
        c = cost(tokens, calls)
        print(f"{name:<34}{tokens:>10,}{calls:>7}{'$' + format(c, '.5f'):>14}{'$' + format(monthly(c, per_day), ',.2f'):>12}")
