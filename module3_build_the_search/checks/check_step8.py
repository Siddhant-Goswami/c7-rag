"""Check step 8: can_see hides the code-track lectures from a no-code learner.

No API calls.
Run from module3_build_the_search/:  python checks/check_step8.py
"""
from _util import done, fail, ok

from step8_filter import can_see

P = lambda n: {"lecture": n, "id": "x", "text": ""}
for n, track, want in ((5, "no-code", False), (5, "code", True), (6, "no-code", True), (12, "no-code", False)):
    if can_see(P(n), track) is not want:
        fail(f"can_see(Lecture {n}, {track!r}) gave {can_see(P(n), track)!r}, want {want}",
             'return track == "code" or passage["lecture"] not in CODE_ONLY')
    ok(f"a {track} learner {'can' if want else 'cannot'} see Lecture {n}")
done("Step 8")
