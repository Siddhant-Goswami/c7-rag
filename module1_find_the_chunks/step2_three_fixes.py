"""Step 2: three fixes from the chat.

One rule: use only what you have already learned.

Run:    python step2_three_fixes.py
Check:  python checks/check_step2.py      (live API calls)
"""
import re

from given import Q2, ask_model, count_tokens, get_sheet
from step0_three_steps import answer


# ---------- Fix 1: check the question for a number ----------
def fix1_number(question):
    """If the question has a number, use the lookup. If not, say "Not found"."""
    # TODO(1): if re.search finds no digits in the question, return "Not found".
    # Otherwise return the answer from step 0: answer(question)[0]
    raise NotImplementedError


# ---------- Fix 2: let the model pick the keyword, with a rubric ----------
# TODO(2): write the rubric. Tell the model its job (pick search words for a course sheet),
# and that it must reply with one word or short phrase from the question, and nothing else.
RUBRIC = ""


def fix2_keyword(question):
    """The model picks one keyword. Plain code finds the sheet rows that contain it. Returns (keyword, rows)."""
    keyword = ask_model([{"role": "system", "content": RUBRIC},
                         {"role": "user", "content": question}])["content"].strip().strip('"\'.')
    # TODO(3): the lines of get_sheet() that contain the keyword, ignoring case. (Ctrl+F, by hand.)
    rows = ...
    return keyword, rows


# ---------- Fix 3: paste the whole sheet ----------
def fix3_paste_sheet(question):
    """Send the whole sheet with the question. Returns (the answer, how many tokens the sheet is)."""
    sheet = get_sheet()
    # TODO(4): one user message: "Answer from this course sheet.", then the sheet, then the question.
    # Return the reply's content and count_tokens(sheet).
    raise NotImplementedError


if __name__ == "__main__":
    print(f"Q2: {Q2}\n")

    print("Fix 1: check for a number")
    print("  " + fix1_number(Q2))

    print("\nFix 2: the model picks the keyword")
    keyword, rows = fix2_keyword(Q2)
    print(f"  keyword: {keyword!r}   rows in the sheet that contain it: {len(rows)}")
    for line in rows[:3]:
        print("   ", line[:110], "...")

    print("\nFix 3: paste the whole sheet")
    text, n = fix3_paste_sheet(Q2)
    print(f"  the sheet is {n:,} tokens")
    print("  " + text.strip().replace("\n", "\n  ")[:600])
