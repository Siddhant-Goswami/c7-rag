"""Check step 5: fuse gives each passage 1 / (60 + place) from each list.

No API calls.
Run from module3_build_the_search/:  python checks/check_step5.py
"""
from _util import done, fail, ok

from given import by_score, get_question
from step3_rare_words import score_rare
from step4_meaning import by_meaning
from step5_merge import fuse

got = list(fuse(["a", "b", "c"], ["c", "a", "d"]))
if got != ["a", "c", "b", "d"]:
    fail(f"fuse(['a','b','c'], ['c','a','d']) gave {got}, want ['a', 'c', 'b', 'd']",
         "points[pid] = points.get(pid, 0) + 1 / (60 + place)")
ok("fuse(['a','b','c'], ['c','a','d']) gives ['a', 'c', 'b', 'd']")
q = get_question("B")
w, m = by_score(score_rare, q["q"]), by_meaning(q["numbers"])
pts = {}
for ranked in (w, m):
    for place, pid in enumerate(ranked, start=1):
        pts[pid] = pts.get(pid, 0) + 1 / (60 + place)
want = sorted(pts, key=pts.get, reverse=True)[:5]
if list(fuse(list(w), list(m)))[:5] != want:
    fail(f"real lists: the first five for question B should be {want}")
ok("real lists: the first five for question B match")
done("Step 5")
