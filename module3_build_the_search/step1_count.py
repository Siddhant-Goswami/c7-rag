"""Step 1: count. How big are our notes, in the units the model reads?

Run:    python step1_count.py
Check:  python checks/check_step1.py      (no API calls)
"""
from given import N, passages

FREE_TPM = 8_000     # the tokens a minute a free Groq key accepts


def total_tokens(passages):
    total = 0
    # TODO: your code here. The size of one passage p is p["tokens"]
    return total


if __name__ == "__main__":
    total = total_tokens(passages)
    print(f"{N} passages, {total:,} tokens in all.")
    print(f"A free Groq key takes {FREE_TPM:,} tokens a minute: {FREE_TPM / total:.0%} of the notes.")
