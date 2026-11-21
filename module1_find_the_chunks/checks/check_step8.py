"""Check step 8: the arithmetic of the bill.

No API calls.
Run from module1_find_the_chunks/:  python checks/check_step8.py
"""
from _util import done, fail, ok

from step8_prove_it import cost, measure, monthly

if abs(cost(1_000_000, 0) - 0.15) > 1e-9:
    fail(f"cost(1_000_000, 0) is {cost(1_000_000, 0)}, want 0.15", "a million tokens in, at $0.15 per million")
if abs(cost(0, 10) - 10 * 300 * 0.60 / 1_000_000) > 1e-12:
    fail("cost(0, 10) should be 10 answers of 300 tokens at $0.60 per million")
ok("cost: tokens in, plus what each call sends back")

if abs(monthly(0.001, 500) - 15.0) > 1e-9 or abs(monthly(0.001, 500, days=1) - 0.5) > 1e-9:
    fail("monthly(0.001, 500) should be $15.00 (500 a day for 30 days)")
ok("monthly: per question x per day x days")

m = measure()
order = sorted(m, key=lambda k: m[k][0])
if order[0] != "the model writes SQL" or order[-1] != "one call per chunk, worst case":
    fail(f"unexpected order of approaches by tokens: {order}")
ok("fewest tokens: SQL. Most: one call per chunk.")

print("\nAnswer out loud: at 100,000 questions a day, what is the gap between the first and last rows?")
done("Step 8")
