"""rag.py: the whole thing, from your step files. Given: you do not edit it.

  python rag.py                               every search you built, on the ten questions
  python rag.py "your question"               search, pick, prompt, and the LLM's answer (a code-track learner)
  python rag.py "your question" --no-code     the same, for a no-code learner: Lectures 3, 5 and 12 are hidden

It uses score_rare (step 3), by_meaning (step 4), fuse (step 5), pick (step 6), build_prompt (step 7)
and can_see (step 8). Each step must pass its check first.
"""
import sys

from given import BY_ID, by_score, numbers_for, passages, scoreboard, tokens_of, ask_llm
from step2_shared_words import score_shared
from step3_rare_words import score_rare
from step4_meaning import by_meaning
from step5_merge import fuse
from step6_your_call import pick, sent_for
from step7_not_there import build_prompt
from step8_filter import can_see


def answer(question, track="code"):
    """The whole of RAG: search what this track may see, pick passages, build the prompt, ask the LLM."""
    pool = [p for p in passages if can_see(p, track)]
    sent = list(dict.fromkeys(pick(by_score(score_rare, question, pool), by_meaning(numbers_for(question), pool))))
    prompt = build_prompt(question, [BY_ID[i] for i in sent])
    print(f"Sent {len(sent)} passages ({tokens_of(sent):,} tokens): {', '.join(sent)}\n")
    print(ask_llm(prompt))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--no-code"]
    if args:
        answer(" ".join(args), "no-code" if "--no-code" in sys.argv else "code")
    else:
        scoreboard({
            "Shared words": lambda q: by_score(score_shared, q["q"])[:3],
            "Rare words": lambda q: by_score(score_rare, q["q"])[:3],
            "Meaning": lambda q: by_meaning(q["numbers"])[:3],
            "Merged": lambda q: fuse(by_score(score_rare, q["q"]), by_meaning(q["numbers"]))[:3],
            "Your pick": sent_for,
        })
