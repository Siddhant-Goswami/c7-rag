# Module 2: By its words, by its meaning, and letting it search

This module is the Retrieval Bench, in code. Module 1 ended on a question with no number, no keyword in
the sheet, and no column to match:

> *"Why is the model making things up?"*

The answer is in the notes: Lecture 10, "Why models hallucinate". But the words "making things up" appear
in none of the 183 passages. To find it, you need to search by **meaning**. Then you break that too, and
fix it.

The same five questions run through the whole module. Each one hands the retriever something different:

| | Question | It hands you | Passes when |
|---|---|---|---|
| Q1 | What is Lecture 6 about? | a lecture number | it says databases |
| Q2 | Which lecture teaches Verifier's Law? | exact words | it says Lecture 1 |
| Q3 | Why is the model making things up? | only a meaning | it points to Lecture 10 |
| Q4 | Which lecture shows how to put our app on the App Store? | nothing: it is not in the notes | it says the notes do not cover it |
| Q5 | Lecture 11 says the model "still named Zapier". In the lecture with the runs, the fix added three real UI builders to the data. Which three? | a path: one search leads to the next | it names Lovable and Antigravity |

The "passes when" column is a set of plain regular expressions in `given.py` (`RULES`). A model never marks
an answer.

```bash
cd module2_words_and_meaning
```

---

## Step 1: Search by its words

**File:** `step1_by_words.py` · **Check:** `python checks/check_step1.py` *(one live call)*

**Concept.** Ctrl+F across every passage: the passages that contain these exact words, most mentions
first. No model in the search. Then the model gets the top 3, each marked with where it sits.

**Your task.**
1. TODO 1: `search_words`: count, keep, sort.
2. TODO 2: `build_prompt`. This is augmentation, and every later step reuses it.

**You should see**

```
"verifier": 24 passages, in 6 lectures [1, 3, 5, 8, 9, 11]
"Verifier's Law": 2 passages, in 1 lecture [1]
   1 mention   L1.s05.1   Lecture 1, What was actually missing
   1 mention   L1.s14.1   Lecture 1, What to do next

Which lecture teaches Verifier's Law?  (with the top 3 for "Verifier's Law")
  The Verifier's Law is introduced in Lecture 1, "What was actually missing."

"making things up": 0 passages, in 0 lectures []
```

**Stop and think.** "Verifier" is in six lectures, so "which lecture?" by one word is ambiguous. The exact
name finds it. "Making things up" finds nothing at all. Words work when you know the words the notes use.
Your learners do not.

---

## Step 2: An embedding is a list of numbers

**File:** `step2_embed.py` · **Check:** `python checks/check_step2.py` *(no API calls)*

**Concept.** A small model turns any text into a list of numbers, so that texts with a similar meaning get
similar numbers. Ours is `gte-small`, the same model the Retrieval Bench loads in your browser: 384
numbers per text, about 70 MB, it runs on your laptop's CPU and costs nothing. The first run downloads it once.

**Your task.** `numbers_for` and `length`.

**You should see** 384 numbers for each text, and a length of 1.000 for both. Print one and look at it.
That wall of small numbers is the whole mystery of embeddings.

---

## Step 3: Closeness is multiply and add

**File:** `step3_closeness.py` · **Check:** `python checks/check_step3.py` *(no API calls)*

**Concept.** How close are two lists? Multiply them number by number and add it all up. The textbook
formula (cosine similarity) then divides by both lengths. Every list here has length 1, so the division
does nothing: closeness *is* the cosine. When a vector database shows you a "similarity score", this is
the arithmetic behind it.

**Your task.** `closeness` and `cosine`, one line each. Then, before you run, guess which of the bench's
eight cards is nearest the first one.

**You should see**

```
Nearest to: 'The model guesses when it has no facts to go on.'

  0.914  Ask the model to say "I don't know" instead of guessing.
  0.881  A language model invents an answer it cannot know.
  ...
  0.740  A table needs a primary key so every row is unique.
```

The first two share almost no words with it. That is what Ctrl+F cannot do.

---

## Step 4: Search by its meaning

**File:** `step4_by_meaning.py` · **Check:** `python checks/check_step4.py` *(one live call)*

**Concept.** Turn every passage into numbers once, and keep them. A question's nearest passages are then
one sort: score all 183, best first, take the top k. For a pile this size, that list in memory is your
vector database.

**Your task.**
1. TODO 1: `passage_numbers`: embed the pile once and save it to `.numbers.json`.
2. TODO 2: `nearest`.

**You should see**

```
By its words, "making things up": 0 passages.

Why is the model making things up?
   0.878  L10.s03.1  Lecture 10, Why models hallucinate
   0.851  L12.s03.2  Lecture 12, Step 1: the tool call
   0.848  L9.s02.1   Lecture 9, Why the second mountain is steeper

  Answer (Lecture 10, "Why models hallucinate"): the model is a prediction engine, not a logic engine ...

What is Lecture 6 about?
   0.863  L4.how.1   Lecture 4, How These Notes Are Organised
```

**Stop and think.** Q3 works: no shared words, right passage. Now look at Q1. Its nearest passage is
Lecture 4, with a score higher than Q3's runner-up. "Lecture 6" is a number, and a number is not a
meaning. Q1 belongs to the Lecture 12 move: look it up by number.

---

## Step 5: Nearest is not right

**File:** `step5_honest_miss.py` · **Check:** `python checks/check_step5.py` *(live API calls)*

**Concept.** Search by meaning always returns its k nearest passages, even when none of them holds the
answer. Q4 asks about the App Store, which appears nowhere in the notes. The nearest three are about
deploying to a URL (Lecture 7), a later deploy (Lecture 8) and how the notes are organised (Lecture 4).

**Your task.**
1. TODOs 1 and 2: `MISS_WORDS` and `is_honest_miss`: the words your code looks for, to log a miss.
2. Run it with the honest line as given.
3. TODO 3: did your code log the misses? Rewrite `HONEST` until it does, three times out of three.

**You should see** the scores first:

```
   Q1  0.863      <- a wrong passage
   Q2  0.850
   Q3  0.878
   Q4  0.825      <- nothing in the notes answers it
   Q5  0.877
```

A wrong passage (Q1) can score higher than a right one (Q2). **A score cannot tell you whether the
passage is right.** So the guard has to come after retrieval.

Then the answers. In testing, GPT-OSS 120B usually notices that the passages miss the question, even
without the honest line. But it says so in its own words, different every run, and your code logs nothing:

```
Without the honest line:
  run 1: rule PASS, logged as a miss: no   |  None of the passages provided describe how to put the app on the App Store ...
With the honest line:
  run 1: rule PASS, logged as a miss: no   |  The passages provided do not contain any information about ...
```

"Say it is not in the notes" is a wish. "Reply with exactly: Not in the notes." is a contract your code can
check:

```
  run 1: rule PASS, logged as a miss: yes  |  Not in the notes.
```

**Stop and think.** "Usually notices" is not something to build on. The bench warned the model may answer
"Lecture 7", read off the deploy passage. With this prompt, GPT-OSS 120B and 20B did not, but nothing in your code
made sure of it. Change the prompt a little and it does: in Module 3, step 7, the same three passages go out
with only their ids (no lecture names) and a plain instruction, and the model answered "Lecture 8" in 3 of 3
runs. The honest line makes the miss visible every time, and your log of misses is the exact list of what your
notes are missing.

---

## Step 6: Let it search

**File:** `step6_let_it_search.py` · **Check:** `python checks/check_step6.py` *(live API calls)*

**Concept.** Q5 is a path. Lecture 11 says the model "still named Zapier". To answer, you first find the
lecture with the runs, then what its fix added. One search cannot do that, but a loop can. Give the model
the search as a tool: it writes the words, your server runs `search_words`, hands back what it found, and
the model may search again. This is the loop from Lecture 12, with a different tool. Your server decides
when it ends (`MAX_ROUNDS`).

**Your task.**
1. TODO 1: the card's description. The model reads only this.
2. TODO 2: `run_search`, the server's side.
3. TODO 3: the loop body.

**You should see**

```
  search 1: 'still named Zapier'
  search 2: 'UI builders'

The three real UI builders added to the data are: Lovable, Google AI Studio, Antigravity.

Searches: 2. Calls: 3. Tokens in: 2,285.
```

In testing it took 2 to 4 searches ("still named Zapier", then "UI builders", sometimes "Lovable" to check),
and 2,000 to 3,600 tokens.

**Stop and think.** Nobody told it to search twice. The first result named Lecture 10 and the phrase "UI
builders", and the model searched for that. The words came from the notes, not from your question.

---

## Step 7: The scoreboard

**File:** `step7_scoreboard.py` · **Check:** `python checks/check_step7.py` *(live API calls)*

**Concept.** A demo answers one question once. A scoreboard asks every question several times and
marks each answer by a rule you can read. Three ways to retrieve are given: `number` (the Lecture 12 move),
`words` (step 6) and `meaning` (steps 4 and 5, with your honest line). Which one does each question need?

**Your task.**
1. TODO 1: `LADDER`: your design, one rung per question.
2. TODO 2: `score`.
3. Run it (3 runs per question), then `python step7_scoreboard.py --one-rung meaning`.

**You should see** something like

```
  Q1  number   3/3 pass    2,708 tokens
  Q2  words    3/3 pass      882 tokens
  Q3  meaning  3/3 pass      760 tokens
  Q4  meaning  3/3 pass      520 tokens
  Q5  words    3/3 pass    2,285 tokens

15 of 15 passed.
```

and with one rung for everything, 4 of 5: only Q1 fails, because a number is not a meaning.

**Stop and think.** Now use the scoreboard, not the story. In testing, Q5 also passed by meaning, for 660
tokens instead of about 2,300: the passage with the runs sits near enough to the question. Move Q5 to
`meaning` and run it three times. Does it hold? Q1 by number sends a whole lecture (2,708 tokens). Could it
send the sheet's row instead? Every change is now a number that moves, not a feeling.

---

## Done?

You built the semantic path: Ctrl+F, an embedding, closeness, top k, an honest miss your code can log, a
search loop, and a scoreboard.

Point it at your own use case: your documents in `data/`, your labels in the index, your questions and rules
in the scoreboard. Then ask the question from Module 1, step 8, of your own design: what is the fewest
tokens that still answers?
