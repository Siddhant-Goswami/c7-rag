"""Step 8: let a learner see only what their track may see.

Run:    python step8_filter.py
Check:  python checks/check_step8.py      (no API calls)
"""
from given import BY_ID, CODE_ONLY, get_question, passages, show
from step4_meaning import by_meaning


def can_see(passage, track):
    # track is "code" or "no-code".  CODE_ONLY is [3, 5, 12].
    return track == "code" or passage["lecture"] not in CODE_ONLY


if __name__ == "__main__":
    q = get_question("G")
    print(f"{q['q']}  (asked by a no-code learner)\n")
    ranked = by_meaning(q["numbers"])
    top3 = ranked[:3]
    print("Search, then filter:", [BY_ID[i]["lecture"] for i in top3], "->",
          f"{len([i for i in top3 if can_see(BY_ID[i], 'no-code')])} of 3 left")
    mine = [p for p in passages if can_see(p, "no-code")]
    print("Filter, then search:")
    show(by_meaning(q["numbers"], mine), q)
