"""Step 7: write a prompt that admits when the answer is not there.

Run:    python step7_not_there.py            (two live calls: question X, then question B)
Check:  python checks/check_step7.py      (live API calls)
"""
from given import BY_ID, GOLDEN, ask_llm, get_question, names_a_passage, says_not_in_notes
from step4_meaning import by_meaning, closeness


def build_prompt(question, passages):
    text = ""
    for p in passages:
        text += "[" + p["id"] + "] " + p["text"] + "\n\n"
    text += ("Answer only from these passages. If they do not answer it, say it is not in the notes. "
             "Name the [id] you used.\n\nQuestion: " + question)
    return text


# ---------- Given: the best closeness each question gets ----------
def top_closeness(q):
    return max(closeness(q["numbers"], p["numbers"]) for p in BY_ID.values())


if __name__ == "__main__":
    x = get_question("X")
    lowest = min(GOLDEN, key=top_closeness)
    print(f"{x['q']}\n  Nothing in the notes answers it. Its nearest passage: closeness {top_closeness(x):.3f}.")
    print(f"Question {lowest['id']}, which has an answer: closeness {top_closeness(lowest):.3f}.\n")

    for q, passed in ((x, says_not_in_notes), (get_question("B"), lambda a: names_a_passage(a, get_question("B")["gold"]))):
        top3 = [BY_ID[i] for i in by_meaning(q["numbers"])[:3]]
        reply = ask_llm(build_prompt(q["q"], top3))
        print(f"{q['id']}. {q['q']}\n  sent: {', '.join(p['id'] for p in top3)}")
        print(f"  {'PASS' if passed(reply) else 'FAIL'}  |  {' '.join(reply.split())[:160]}\n")
