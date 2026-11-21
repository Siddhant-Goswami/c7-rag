"""Step 2: score a passage by the words it shares with the question.

Run:    python step2_shared_words.py
Check:  python checks/check_step2.py      (no API calls)
"""
from given import BY_ID, by_score, get_question, scoreboard, show, words


def score_shared(question, passage):
    q = set(words(question))           # the words in the question
    p = set(words(passage["text"]))    # the words in the passage
    return 0       # TODO: change this: how many words are in both?


if __name__ == "__main__":
    q = get_question("E")
    print(q["q"])
    print("Shares", score_shared(q["q"], BY_ID["L7.s07.2"]), "words with L7.s07.2\n")
    show(by_score(score_shared, q["q"]), q)
    print()
    scoreboard({"Shared words": lambda q: by_score(score_shared, q["q"])[:3]})
