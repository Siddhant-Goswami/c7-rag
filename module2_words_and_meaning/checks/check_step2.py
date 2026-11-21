"""Check step 2: 384 numbers, length 1.

No API calls. The first run downloads gte-small (about 70 MB) once.
Run from module2_words_and_meaning/:  python checks/check_step2.py
"""
from _util import done, fail, ok

from step2_embed import length, numbers_for

v = numbers_for("Why is the model making things up?")
if not isinstance(v, list) or len(v) != 384 or not all(isinstance(x, float) for x in v):
    fail(f"numbers_for returned {type(v).__name__} of length {len(v) if hasattr(v, '__len__') else '?'}",
         "a plain list of 384 floats: model.encode(text, normalize_embeddings=True).tolist()")
ok("384 numbers")

if abs(length([3.0, 4.0]) - 5.0) > 1e-9:
    fail(f"length([3, 4]) is {length([3.0, 4.0])}, want 5")
if abs(length(v) - 1.0) > 1e-3:
    fail(f"the question's list has length {length(v):.3f}, want 1", "normalize_embeddings=True")
ok("length 1, for every text")

if numbers_for("A table needs a primary key.") == v:
    fail("two different texts gave the same numbers")
ok("different text, different numbers")
done("Step 2")
