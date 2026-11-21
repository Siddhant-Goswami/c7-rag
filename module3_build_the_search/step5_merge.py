"""Step 5: merge the two lists into one.

Run:    python step5_merge.py
Check:  python checks/check_step5.py      (no API calls)
"""
from given import by_score, get_question, place_of, scoreboard, show
from step3_rare_words import score_rare
from step4_meaning import by_meaning


def fuse(by_words, by_meaning):
    points = {}
    for ranked in (by_words, by_meaning):
        for place, pid in enumerate(ranked, start=1):
            points[pid] = points.get(pid, 0) + 0   # TODO: change the last 0
    return sorted(points, key=points.get, reverse=True)


if __name__ == "__main__":
    print('fuse(["a", "b", "c"], ["c", "a", "d"]) =', fuse(["a", "b", "c"], ["c", "a", "d"]), "\n")
    q = get_question("B")
    w, m = by_score(score_rare, q["q"]), by_meaning(q["numbers"])
    merged = fuse(w, m)
    print(q["q"])
    show(merged, q)
    print(f"By words: place {place_of(w, q)}. By meaning: place {place_of(m, q)}. Merged: place {place_of(merged, q)}.\n")
    scoreboard({"Rare words": lambda q: by_score(score_rare, q["q"])[:3],
                "Meaning": lambda q: by_meaning(q["numbers"])[:3],
                "Merged": lambda q: fuse(by_score(score_rare, q["q"]), by_meaning(q["numbers"]))[:3]})
