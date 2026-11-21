"""Step 3: make rare words count more.

Run:    python step3_rare_words.py
Check:  python checks/check_step3.py      (no API calls)
"""
import math

from given import N, by_score, get_question, place_of, scoreboard, seen_in, show, words
from step2_shared_words import score_shared


def score_rare(question, passage):
    q = set(words(question))
    p = set(words(passage["text"]))
    total = 0
    for w in q & p:
        total += 1          # TODO: change this line
    return total


if __name__ == "__main__":
    print(f'"lecture" is in {seen_in("lecture")} passages. "law" is in {seen_in("law")}.\n')
    q = get_question("B")
    print(q["q"])
    ranked = by_score(score_rare, q["q"])
    show(ranked, q)
    print(f"The passage that answers it is at place {place_of(ranked, q)}.\n")
    scoreboard({"Shared words": lambda q: by_score(score_shared, q["q"])[:3],
                "Rare words": lambda q: by_score(score_rare, q["q"])[:3]})
