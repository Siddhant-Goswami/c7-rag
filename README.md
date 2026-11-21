# RAG From a Tool Call: Interactive Exercises

Hands-on companion to **Lecture 13: Retrieval-augmented generation** and **Lecture 14: Building RAG apps**
(100xEngineers · Cohort 8 · Module 2): the
[Retrieval Bench](https://100x-curriculum.vercel.app/c8/module-2/lecture-13-retrieval-augmented-generation/bench)
and the [RAG Lab](https://100x-curriculum.vercel.app/c8/module-2/lecture-14-building-rag-apps/lab).

On the bench you pressed buttons, and in the lab you wrote one line at a time in your browser. Here you write
the same code on your laptop, on the same data and the same questions, and run every line yourself.

## The one rule

> RAG is a tool call in three steps: retrieve, augment, generate. When the data is too big or too costly to
> paste, cut it into chunks and label them so you can filter. If the data has structure, let the model write
> the SQL. If it has only meaning, search by meaning, and make the model say when nothing answers.
>
> **Every piece here is plain code you can read.** A chunk is an item in a list. A label is a field in a
> dictionary. A filter is a comparison in a loop. An embedding is a list of 384 numbers. Closeness is
> multiply and add. If any part ever feels like magic, stop and re-derive it.

## The data: our own course

| | What | Where |
|---|---|---|
| The sheet | The course sheet, one row per lecture: date, title, type, tools, arc | read live from Google Sheets by `get_lecture`, the Lecture 12 tool |
| The notes | Lectures 1 to 12: 12 notes pages, 29,982 tokens, cut into 183 passages | `data/lectures.json`, `data/passages.json` (the Retrieval Bench's pile) |
| The lab's file | The same 183 passages with their 384 numbers, and the lab's ten scoring questions | `data/lab-data.json` (the RAG Lab's own file, used by Module 3) |

## The five questions

The same five as the Retrieval Bench. Each one hands the retriever something different, and each one
breaks a different fix.

| | Question | It hands you |
|---|---|---|
| Q1 | What is Lecture 6 about? | a lecture number |
| Q2 | Which lecture teaches Verifier's Law? | exact words |
| Q3 | Why is the model making things up? | only a meaning |
| Q4 | Which lecture shows how to put our app on the App Store? | nothing: it is not in the notes |
| Q5 | Lecture 11 says the model "still named Zapier". In the lecture with the runs, the fix added three real UI builders to the data. Which three? | a path: one search leads to the next |

## Three modules, in order

| Module | What you build | It answers |
|---|---|---|
| [`module1_find_the_chunks/`](module1_find_the_chunks/) | The lecture, in code: name the three steps, break them with Q2, three fixes, the context window, chunks, labels and an index, SQL from your domain model, and the bill | **Which word finds the data? How do you fit it in the window?** |
| [`module2_words_and_meaning/`](module2_words_and_meaning/) | The Retrieval Bench, in code: by its words, embeddings, closeness, by its meaning, the honest miss, a search loop, and a scoreboard | **What if the question has only a meaning, or no answer at all?** |
| [`module3_build_the_search/`](module3_build_the_search/) | The RAG Lab, in code: count, shared words, rare words (BM25), meaning, merge (RRF), your top-k, a prompt that abstains, an access filter, and which part failed | **How do you build the search yourself, and prove each change helped?** |

Module 2 starts where Module 1 runs out: a question with no structure to match. Module 3 opens the search
Module 2 was given, and builds it one function at a time against ten questions with known answers.

## How each step works

1. **Read** the step's section in the module README. The concept comes first, from what you already know.
2. **Open** the matching `stepN_*.py`. The plumbing is written; the ideas are `TODO`s. You write those lines.
3. **Run** it from the module folder: `python step0_three_steps.py`.
4. **Check** it: `python checks/check_step0.py`. Green means move on. Red tells you what to look at.
5. Only then read the next section.

Some steps are *meant* to fail (Q2 guesses; the paste is refused). The README says what you should see
before you run. Make a guess first; the guess is half the lesson.

Stuck for more than about 20 minutes on one TODO? Read the matching file in [`solutions/`](solutions/),
close it, and retype the idea from memory.

## Setup (once)

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Make a file called `.env` in this folder with one line: `GROQ_API_KEY=your key`. It is the key you used on
the Tool Bench and the Retrieval Bench (or make one at [console.groq.com/keys](https://console.groq.com/keys)).
`.env` never goes to GitHub. Then:

```bash
python check_setup.py                    # checks everything before you start
python check_setup.py --download-model   # optional: fetches the embedding model now (about 70 MB)
```

What each library is for, so nothing arrives as magic:

- `requests`: the request to Groq, exactly as you send it (the same `ask_model` as Lecture 12)
- `python-dotenv`: reads your key from `.env`
- `tiktoken`: counts tokens, so the window becomes a number you can predict instead of a surprise
- `sentence-transformers`: runs `gte-small`, the embedding model the Retrieval Bench uses, on your laptop

The model is `openai/gpt-oss-120b` on Groq throughout: one model, called as many times as you like.

## The free key

A free Groq key allows **8,000 tokens a minute** for this model, and a daily allowance on top. When a step
goes over the minute's allowance, `ask_model` prints `(waiting N s: ...)` and carries on by itself. Two steps
are slow on purpose: Module 1, step 4 (one call per chunk, about four minutes) and Module 2, step 7 (the
scoreboard, three runs). The wait is the bill, in seconds.

## Time

- Module 1: about 75 minutes
- Module 2: about 60 minutes
- Module 3: about 60 minutes (only step 7 calls the LLM)

## When you finish

Point it at your own use case: your documents in `data/`, your labels in the index, your schema in step 7,
your questions and rules on the scoreboard. Then ask the question this whole track is about: **what is the
fewest tokens that still answers?**
