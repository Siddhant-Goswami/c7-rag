"""Step 6: your call. Choose what to send. Find at least 9 of 10, in 2,000 tokens or fewer.

Run:    python step6_your_call.py
Check:  python checks/check_step6.py      (no API calls)
"""
from given import GOLDEN, by_score, get_question, scoreboard, show, tokens_of
from step3_rare_words import score_rare
from step4_meaning import by_meaning


def pick(by_words, by_meaning):
    return by_meaning[:3]       # TODO: change this. Two lists join with +


# ---------- Given: what pick sends, for every question ----------
def sent_for(q):
    """The passage ids your pick sends for this question, each once."""
    return list(dict.fromkeys(pick(by_score(score_rare, q["q"]), by_meaning(q["numbers"]))))


if __name__ == "__main__":
    q = get_question("D")
    sent = sent_for(q)
    print(q["q"])
    show(sent, q, k=len(sent))
    print(f"{tokens_of(sent):,} tokens.\n")
    found = scoreboard({"Meaning": lambda q: by_meaning(q["numbers"])[:3], "Yours": sent_for})
    avg = lambda send: round(sum(tokens_of(send(q)) for q in GOLDEN) / len(GOLDEN))
    print(f"\nMeaning, top 3: about {avg(lambda q: by_meaning(q['numbers'])[:3]):,} tokens a question.")
    print(f"Yours:          about {avg(sent_for):,} tokens a question, at most {max(tokens_of(sent_for(q)) for q in GOLDEN):,}.")
