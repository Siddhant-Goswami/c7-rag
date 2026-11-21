# Module 3: Build the search behind RAG, one function at a time

This module is the **Lecture 14 RAG Lab**, on your laptop. Module 2 used a search someone else wrote. Here
you write each part of it yourself, one small function per step. A scoreboard tells you, after every
change, how much better (or worse) the search got.

- **The pile:** the same 183 passages of Lectures 1 to 12. `data/lab-data.json` is the lab's own file,
  unchanged, with each passage's 384 numbers already made, so steps 1 to 9 need no model on your laptop.
- **The names match the lab's `rag.py`:** `passages`, `questions`, `N`, `BY_ID`, `CODE_ONLY`, `words`,
  `seen_in`, `show`. A function you wrote in the lab drops into the matching step file unchanged.
- **Every step has the same four parts:** a guess before you code, one marked line (or a few) to change, one
  finding, and one interview question to answer out loud.

**The ten scoring questions.** For each one we know which passage holds the answer. "Found" means that
passage lands in what you send (the top 3, until step 6). A and B are the Retrieval Bench's Q2 and Q3.

| | Question | The answer is in |
|---|---|---|
| A | Which lecture teaches Verifier's Law? | Lecture 1 |
| B | Why is the model making things up? | Lecture 10 |
| C | What does the reply code 405 mean? | Lecture 4 |
| D | My app forgets what the user told it yesterday. Why? | Lecture 6 |
| E | What is the difference between policy and enforcement? | Lecture 7 |
| F | What goes wrong when two people save at the same moment? | Lecture 8 |
| G | How many requests per minute does Groq's free tier allow? | Lecture 5 |
| H | Where should the secret for the LLM live so that a user cannot steal it? | Lecture 7 |
| I | Who are the host, the client and the server? | Lecture 11 |
| J | What does CRUD stand for? | Lecture 4 |

Two more questions are not scored: **X** ("Which lecture shows how to put our app on the App Store?", not in
the notes) and **N** ("How do I write an MCP server?").

```bash
cd module3_build_the_search
```

---

## Step 1: Count

**File:** `step1_count.py` · **Check:** `python checks/check_step1.py` *(no API calls)*

**Guess first.** You paste all 183 passages of our notes with one question. What comes back: the right
answer, a wrong answer, or a refusal?

**Your task.** `total_tokens`: add up `p["tokens"]` for every passage.

**You should see**

```
183 passages, 28,801 tokens in all.
A free Groq key takes 8,000 tokens a minute: 28% of the notes.
```

**The finding.** It is a refusal, before the model reads a word (you met this 413 in Module 1, step 3). So a
question can carry a few passages, never all 183. The most one question may send is its **token budget**.

**Interview question.** *"Context windows hold a million tokens now. Why build RAG?"* (asked at Cursor and
Moonshot AI)
> The window is not the limit I hit first. My notes are 28,801 tokens and fit in any window, but every
> question would pay for all of them, and my key allows 8,000 a minute. So I send the few passages that matter.

---

## Step 2: Shared words

**File:** `step2_shared_words.py` · **Check:** `python checks/check_step2.py` *(no API calls)*

**Concept.** Score each passage by how many words it shares with the question. The three best go to the LLM.

**Your task.** One line: `q & p` is the set of words in both. Return how many there are.

**You should see**

```
                A B C D E F G H I J
Shared words    A . . . E F G . I .   found 5 of 10
```

**The finding.** Every word counts the same, so "the" weighs as much as "forgets". Ten questions with known
answers make up a **golden set**. "Found in the top 3" is called **recall@3**.

**Interview question.** *"How do you know your retrieval works?"* (asked at Google and Meta)
> I keep a small set of questions where I know which passage holds the answer. After every change I count
> how often that passage lands in the top 3. Counting shared words found 5 of 10. That number is where I started.

---

## Step 3: Rare words

**File:** `step3_rare_words.py` · **Check:** `python checks/check_step3.py` *(no API calls)*

**Guess first.** Counting shared words found 5 of 10. If rare words count more, how many will it find:
6, 8 or 10?

**Concept.** "lecture" is in 47 passages. "law" is in 2. A shared "law" should count for more than a shared
"lecture". `math.log(N / seen_in(w))` does that: a word found in every passage scores 0, and a word found in
one passage scores the most.

**Your task.** On the marked line, replace the `1` with `math.log(N / seen_in(w))`.

**You should see**

```
Why is the model making things up?
1. [L9.s08.1] Lecture 9: Can a machine learn judgment?
...
The passage that answers it is at place 27.

Shared words    A . . . E F G . I .   found 5 of 10
Rare words      A . . . E F G . I J   found 6 of 10
```

**The finding.** B is still at place 27. The question says "making things up". The notes say
"hallucinate". Counting words cannot know those mean the same. What you wrote is the core of **BM25**, the
keyword search inside most search boxes.

**Interview question.** *"When is keyword search the right choice?"* (asked at Microsoft, Perplexity and Glean)
> When the question carries the exact word: a name, a code, an error message. It needs no model, and I can
> explain every score. It fails when people use other words: "making things up" was at place 27.

---

## Step 4: Meaning

**File:** `step4_meaning.py` · **Check:** `python checks/check_step4.py` *(no API calls)*

**Guess first.** Question F ("What goes wrong when two people save at the same moment?") is at place 1 by
its words. Search by meaning: will it stay at place 1, land in the top 3, or fall outside the top 3?

**Concept.** Each text is a list of 384 numbers (Module 2, step 2). Multiply two lists pair by pair, then add up
all 384 products: the bigger the total, the closer the meanings.

**Your task.** `closeness`. `by_meaning` below it is given, and uses yours.

**You should see**

```
Closeness to L10.s03.1: 0.869
1. [L10.s03.1] Lecture 10: Why models hallucinate   <- holds the answer

What goes wrong when two people save at the same moment?
  By its words: place 1. By its meaning: place 10.

Rare words      A . . . E F G . I J   found 6 of 10
Meaning         A B C D E . G H I .   found 8 of 10
```

Try your own: `python step4_meaning.py "my app keeps forgetting things"` makes the numbers on your laptop
(the first run downloads gte-small, about 70 MB).

**The finding.** B and D are found now. F and J, which keyword search found, are lost. Neither search
wins every question. What you wrote is **cosine similarity**: the closeness of two embeddings. A **vector
database** does this same sort over millions of passages, made fast.

**Interview question.** *"Do you need a vector database?"* (asked at Cohere)
> Not yet. 183 passages times 384 numbers times 4 bytes is 281 KB, and a plain sort is instant. At 100
> million passages that is about 154 GB, and then I need an index that skips most of them.

---

## Step 5: Merge

**File:** `step5_merge.py` · **Check:** `python checks/check_step5.py` *(no API calls)*

**Guess first.** Rare words found 6. Meaning found 8. Merge both lists into one: will it find 10, 9 or 7?

**Concept.** A passage gets `1 / (60 + place)` points from each list. A passage near the top of both lists
wins. One that is near the top of only one list can still do well.

**Your task.** On the marked line, change the last `0`.

**You should see**

```
By words: place 27. By meaning: place 1. Merged: place 17.

Rare words      A . . . E F G . I J   found 6 of 10
Meaning         A B C D E . G H I .   found 8 of 10
Merged          A . C . E F G . I J   found 7 of 10
```

**The finding.** It found 7, which is worse than meaning alone. Place 1 by meaning and place 27 by words
merge to place 17. This is **reciprocal rank fusion** (RRF). Using both searches is called **hybrid search**.

**Interview question.** *"Is hybrid search always better?"* (asked at Glean and Google)
> It is the usual default, and I still measure. On my ten questions keyword found 6, meaning 8 and the merge
> 7 in the top 3. The merge helped the exact-word questions and hurt the ones asked in other words.

---

## Step 6: Your call

**File:** `step6_your_call.py` · **Check:** `python checks/check_step6.py` *(no API calls)*

**Concept.** You get both lists, best first. More passages find more answers, and cost more tokens.

**Your task.** Change `pick` so it finds at least 9 of 10, and no question sends more than 2,000 tokens.
Two lists join with `+`. A start: `by_words[:1] + by_meaning[:3]`. Then change the two numbers.

**You should see** (with `by_words[:1] + by_meaning[:3]`)

```
Meaning         A B C D E . G H I .   found 8 of 10
Yours           A B C D E F G H I .   found 9 of 10

Meaning, top 3: about 481 tokens a question.
Yours:          about 613 tokens a question, at most 804.
```

**The finding.** You paid more tokens to find more. How many passages you keep is called **top-k**. Real
systems fetch 50 to 100, then a slower model reorders them and keeps 5 to 10: a **reranker**. Try
`by_words[:3] + by_meaning[:3]`: it finds 10 of 10, at about 858 tokens.

**Interview question.** *"How do you choose top-k?"* (asked at Cohere and Amazon)
> I measure found against tokens. Three passages by meaning found 8 of 10 at about 481 tokens. My choice
> found 9 of 10 at about 613. I stop adding passages when found stops rising.

---

## Step 7: Not there

**File:** `step7_not_there.py` · **Check:** `python checks/check_step7.py` *(two live calls)*

**Guess first.** Nothing in our notes covers the App Store (question X). Its nearest passage still has
closeness 0.821. Can a closeness cut-off refuse this question, without refusing a real one?

**Concept.** The prompt is the passages, each with its `[id]`, then an instruction, then the question. The
instruction decides what the LLM does when the passages do not answer.

**Your task.** On the marked line, add your instruction and then the question. The check sends two prompts:
X (which must come back as "not in the notes") and B (which must name `[L10.s03.1]` or `[L10.s04.1]`).

**You should see**

```
Which lecture shows how to put our app on the App Store?
  Nothing in the notes answers it. Its nearest passage: closeness 0.821.
Question F, which has an answer: closeness 0.820.

X. ... PASS  |  It is not in the notes. ...
B. ... PASS  |  The model "makes things up" because it is a pure prediction engine ... [L10.s03.1]
```

**The finding.** A cut-off cannot do this: X scores 0.821, and F, which has an answer, scores 0.820. One
line in the instruction does it. In testing (21 Nov 2026, GPT-OSS 120B), with only "Answer the question
using these passages from our lecture notes.", it answered **"Lecture 8" in 3 of 3 runs**, reading the
"taken live end to end" passage as an App Store walkthrough. With "If they do not answer it, say it is not
in the notes." it refused every time. Answering only from the passages is called **grounding**. Naming
the passage is a **citation**. Saying it is not there is **abstaining**.

**Interview question.** *"How do you stop it answering when the documents do not cover the question?"*
(asked at Microsoft, Anthropic, OpenAI and Cursor)
> A closeness cut-off did not work: my question with no answer scored 0.821, above a real one at 0.820. So
> the instruction gives the LLM a way out, every answer names its passage id, and I keep questions with no
> answer in my test set.

---

## Step 8: Filter

**File:** `step8_filter.py` · **Check:** `python checks/check_step8.py` *(no API calls)*

**Guess first.** A no-code learner asks question G (Groq's free tier). They must not get code-track notes.
Search first, then remove the code-track passages from the top 3. How many are left: 3, 1 or 0?

**Your task.** `can_see`. Lectures 3, 5 and 12 (`CODE_ONLY`) are code-track notes.

**You should see**

```
Search, then filter: [5, 5, 5] -> 0 of 3 left
Filter, then search:
1. [L8.s03.1] Lecture 8: Read the logs on someone else's machine
...
```

**The finding.** Filter first. And telling the LLM "do not reveal Lecture 5" is not a filter: the text is
still in the request. A label on a passage is called **metadata**. Filtering on it before the search is
called **pre-filtering**.

**Interview question.** *"Why not retrieve everything and tell the model to obey the access rules?"* (asked
at OpenAI, Microsoft, Databricks, Glean and Palantir)
> The model is not a lock. Text in the prompt can be quoted back. Permission is checked in retrieval, before
> the search, so the prompt only ever holds what this user may see.

---

## Step 9: Which part failed?

**File:** `step9_which_part_failed.py` · **Check:** `python checks/check_step9.py` *(no API calls)*

**Your task.** Three failures. For each, name the part that failed: `"the search"`, `"the answer"`, or
`"not a search"`.

1. *Why is the model making things up?* Keyword search. The right passage was at place 27.
2. *Which lecture shows how to put our app on the App Store?* Nothing in the notes covers it. The LLM
   answered "Lecture 8".
3. *What is Lecture 6 about?* Search by meaning returned passages from Lectures 4, 8 and 9.

**Interview question.** *"Recall is 90% but the answers are bad. Where do you look?"* (asked at Cohere and
Databricks)
> Not at the search: the right passage is arriving. I look at what happens after it: how many passages I
> send, their order, and whether the prompt lets the LLM answer from outside them.

---

## Done? Run the whole thing

`rag.py` is given. It joins your steps into the lab's `rag.py`:

```bash
python rag.py                                              # every search you built, on the ten questions
python rag.py "Where should my Groq key live?"             # search, pick, prompt, answer
python rag.py "How many requests per minute does Groq's free tier allow?" --no-code
```

The last one runs as a no-code learner. Lecture 5 holds the answer, and it is hidden from them, so the
right reply is "It is not in the notes."

Then write your two-minute answer to *"Walk me through your RAG project"*, using your own numbers from the
scoreboard.
