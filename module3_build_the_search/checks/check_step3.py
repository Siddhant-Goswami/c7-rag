"""Check step 3: score_rare adds log(N / seen_in(w)) for every shared word.

No API calls.
Run from module3_build_the_search/:  python checks/check_step3.py
"""
import math

from _util import done, fail, ok

from given import BY_ID, N, get_question, seen_in, words
from step3_rare_words import score_rare

q = get_question("A")
for pid in ("L1.s05.1", "L12.s03.2"):
    p = BY_ID[pid]
    want = sum(math.log(N / seen_in(w)) for w in set(words(q["q"])) & set(words(p["text"])))
    got = score_rare(q["q"], p)
    if not isinstance(got, (int, float)) or abs(got - want) > 1e-6:
        fail(f"question A against {pid} scored {got!r}, want {want:.2f}",
             "on the marked line, replace the 1 with math.log(N / seen_in(w))")
    ok(f"question A against {pid} scores {want:.2f}")
if score_rare("zzzz qqqq", BY_ID["L1.s05.1"]) != 0:
    fail("no shared word should score 0")
ok("no shared word scores 0")
done("Step 3")
