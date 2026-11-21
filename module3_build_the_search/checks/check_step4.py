"""Check step 4: closeness multiplies two lists pair by pair and adds the products.

No API calls.
Run from module3_build_the_search/:  python checks/check_step4.py
"""
from _util import done, fail, ok

from given import BY_ID, get_question
from step4_meaning import closeness

for a, b, want, what in (([1, 0], [1, 0], 1, "the same direction"), ([1, 0], [0, 1], 0, "nothing in common"),
                         ([0.6, 0.8], [0.8, 0.6], 0.96, "0.6 x 0.8 + 0.8 x 0.6")):
    got = closeness(a, b)
    if not isinstance(got, (int, float)) or abs(got - want) > 1e-6:
        fail(f"closeness({a}, {b}) is {got!r}, want {want}", "for x, y in zip(a, b): total += x * y")
    ok(f"{what}: closeness({a}, {b}) is {want}")
q, p = get_question("B"), BY_ID["L10.s03.1"]
want = sum(x * y for x, y in zip(q["numbers"], p["numbers"]))
if abs(closeness(q["numbers"], p["numbers"]) - want) > 1e-6:
    fail("real numbers: question B against L10.s03.1 is wrong")
ok(f"real numbers: question B against L10.s03.1 is {want:.3f}")
done("Step 4")
