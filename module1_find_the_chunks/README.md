# Module 1: Find the few chunks that matter

This module replays Lecture 13 in code, in the same order: name the three steps, break them with one
question, then fix them one step at a time. Every fix answers one of the lecture's two problems:

1. **Which word in the question finds the data?**
2. **How do you fit the data into a window that has a limit?**

The data is our own course: the course sheet (the one `get_lecture` read in Lecture 12) and the notes of
Lectures 1 to 12 (in `../data/`). The question that drives the module:

> *"Which lecture teaches Verifier's Law?"*

Work from this folder. For each step: read the section, fill in the TODOs in the step file, run it, run the
check, then move on.

```bash
cd module1_find_the_chunks
```

`given.py` holds what you built in earlier lectures: `get_lecture`, its card, `ask_model`, and
`count_tokens`. Read it once. You will not edit it.

> **A free Groq key allows 8,000 tokens a minute.** When a step goes over, `ask_model` prints
> `(waiting N s: ...)` and carries on by itself. That wait is not a bug. It is the bill, in seconds.

---

## Step 0: Name the three steps

**File:** `step0_three_steps.py` · **Check:** `python checks/check_step0.py` *(live API calls)*

**Concept.** Ask "What is Lecture 6 about?" The model asks for `get_lecture(6)`, your code reads the
sheet, and the model answers. You wrote this loop in Lecture 12. Three numbered comments sit inside it.
What happens at each one, in one word?

Careful with step 1. "An API call" is true, but step 3 is an API call too, so that name does not tell them
apart. "Checking the data", "a GET request", "fetching it": all the same thing, in more words.

**Your task.**
1. TODOs 1 to 3: the three lines under `# 1`, `# 2` and `# 3`. (Stuck? Practice set 3, step 5.)
2. Run it. Then run `python step0_three_steps.py "When is Lecture 12?"`.
3. TODO 4: name each step in one word, in `STEPS`.

**You should see**

```
What is Lecture 6 about?
  the model asked for: get_lecture {'number': 6}

Lecture 6, "Databases and domain modelling", Saturday 10 October 2026, a combined theory session ...
```

and for Lecture 12: Saturday 14 November, building with tool calling and MCP.

**Stop and think.** Put your three words together. You did not learn anything new in this step. You named
what you had already built. Swap the sheet for Supabase: which of the three steps changes?

---

## Step 1: Break it with a question that has no number

**File:** `step1_break_it.py` · **Check:** `python checks/check_step1.py` *(live API calls)*

**Concept.** "Which lecture teaches Verifier's Law?" A fair question. But the tool takes a lecture number,
1 to 19, and this question has none. What will the model answer: an error, the right lecture, or a wrong
one? Write your guess in `PREDICTION` before you run.

**Your task.**
1. TODO 1: your prediction.
2. TODO 2: at least three more ways a learner might ask the same thing, with no name and no number.
   Two hundred learners will ask it two hundred ways.
3. TODO 3: `without_the_tool`: the question on its own, no card.

**You should see** a guess, either way. With the card, the model may skip the tool, or it may call
`get_lecture` for every number from 1 to 19 (it did in testing: 19 calls) and *still* guess, because the
sheet holds only dates and titles. Without the card, it invents a course: a formal methods class, an MIT
lecture, whatever sounds right.

**Stop and think.** Which of the three steps failed? Retrieval found nothing, so generation guessed. The
model did not say "I don't know". It never does on its own.

---

## Step 2: Three fixes from the chat

**File:** `step2_three_fixes.py` · **Check:** `python checks/check_step2.py` *(live API calls)*

**Concept.** One rule for every fix: use only what you have already learned. These are the three the chat
came up with.

**Your task.**
1. **Fix 1. Check the question for a number.** No number, say "Not found".
2. **Fix 2. Let the model pick the keyword, with a rubric.** Write the rubric, then find the sheet lines
   that contain the keyword it picks.
3. **Fix 3. Paste the whole sheet.** Send it with the question.

**You should see**

| Fix | What happened |
|---|---|
| Check for a number | "Not found". But the answer is in the data. |
| The model picks the keyword | It picks "Verifier's Law": 0 lines. Or "verifier": 1 line, and it is Lecture 12's. Which word is the right one? No rubric catches every way to say it. |
| Paste the whole sheet | 2,847 tokens: it fits. And it says **Lecture 12**, or "the sheet does not name it". Never Lecture 1. |

**Stop and think.** Why Lecture 12? Open the sheet: the only row with the word "verifier" in it is
Lecture 12's milestone column. Verifier's Law is from Lecture 1, and the sheet holds only dates and
titles. **What you paste has to contain the answer.** So paste the notes too.

---

## Step 3: Paste it all, until it does not fit

**File:** `step3_paste_it_all.py` · **Check:** `python checks/check_step3.py` *(one request, refused for free)*

**Concept.** Count first. A tokenizer counts text the way the model reads it, in tokens. Is there a limit to
how much you can paste? Find it for GPT-OSS 120B on Groq's model page. One guess from the chat was a
million tokens.

**Your task.**
1. TODO 1: the context window, the exact number from console.groq.com/docs/models.
2. TODO 2: `copies_to_cross`: how many copies of the notes go over the window. Arithmetic, no model.
3. TODO 3: send it, and catch the refusal so you can read it.

**You should see**

```
All twelve lectures of notes: 30,114 tokens. The window: 131,072.
Copies to cross the window: 5

Paste it once:
  REFUSED, HTTP 413: Request too large ... on tokens per minute (TPM): Limit 8000, Requested 30284 ...

Paste it 5 times:
  REFUSED, HTTP 400: Please reduce the length of the messages or completion.
```

Two different lines, two different refusals:

- **413 is your key's line.** A free key may send 8,000 tokens a minute, so a 30,000-token request is
  refused before the model sees it. A paid key moves this line.
- **400 is the model's line.** Over 131,072 tokens, no key helps. That is the context window. It took five
  copies of the notes, as it took five or six pastes in the lecture.

**Stop and think.** Summarise it first? To summarise with the same model, the text has to fit first. A
bigger model moves the line (the largest read 1 to 2 million tokens), and more data crosses it again. So
one rule for the rest of the module: **you keep the same model, and you may call it as many times as you like.**

---

## Step 4: Cut it into chunks

**File:** `step4_chunk.py` · **Check:** `python checks/check_step4.py` *(no API calls: a stand-in model)*

**Concept.** Cut the data into pieces that fit. Send each one with the question, one call at a time, until
a chunk holds the answer. That is chunking. Where do you cut? Our course already has a seam: one
chunk per lecture.

**Your task.** Build `CHUNKS`, then the loop: ask, and stop at the first chunk that does not reply `NOT HERE`.

**You should see** Q2 answered in **one call**, because Verifier's Law is in Lecture 1 and Lecture 1 is the
first chunk. Lucky. Now predict the calls, then run a question whose answer sits late:

```bash
python step4_chunk.py "Which lecture writes mcp_server.py?"
```

In testing: **11 calls, about 29,500 tokens, and almost four minutes** of waiting on a free key.

**Stop and think.** Every chunk fits. But every question can pay for all of them. With 1,000 chunks, 1,000
calls. Slow, and you pay for every one. How do you send only the chunks that matter?

---

## Step 5: Label the chunks, then filter

**File:** `step5_label.py` · **Check:** `python checks/check_step5.py` *(no API calls)*

**Concept.** Mark every chunk with where it sits. That mark is its **label**. Our notes are already cut
into 183 passages, each one inside a section of a lecture, and each lecture inside an arc. The labels make
an **index**: like the contents page of a physics book (thermodynamics, page 22), you open page 22, not page 1.

A filter on labels is the Amazon left rail. Search for phones: 60,000. Delivered tomorrow: 2,000.
Samsung: 23. In your budget: 7. Each click is a comparison inside a loop.

**Your task.**
1. TODO 1: `INDEX`, one entry per passage: its labels, and no text.
2. TODO 2: `filter_index`: keep the entries whose labels match.
3. TODO 3: `contents_page`: one line per section, plus (optionally) each lecture's words.

**You should see**

```
No filter:              183 passages, 28,801 tokens
Arc 1: Interfaces:      128 passages, 19,675 tokens
Arc 2: LLM primitives:   55 passages,  9,126 tokens
Lecture 1:               16 passages,  2,445 tokens

The contents page: 154 lines, 1,624 tokens.
```

**Stop and think.** Each lecture's words come from the "Words from this lecture" box on its notes page.
Someone who taught the lecture wrote that list. Could you write it for a course you have never taken? Could
you write phone filters without knowing phones? **Labelling needs domain knowledge.**

---

## Step 6: Let the model read the contents page

**File:** `step6_index.py` · **Check:** `python checks/check_step6.py` *(live API calls)*

**Concept.** The model can read the labels the same way you do, and go straight to the right chunk. Two
calls: the first reads only the contents page (about 2,000 tokens) and names what to open. The second
reads only that. Some of the newest RAG research, page indexing, is this idea.

Is this the keyword fix again? No. There, the model had to guess one word to search the sheet for. Here,
it picks from a list you wrote down.

**Your task.**
1. TODO 1: `open_sections`: plain code, from the lines the model picked to the passages.
2. TODO 2: `answer_from_index`: pick, open, answer.

**You should see** the same question, two kinds of label:

```
Labels: section titles only
  the model opened: ["L9 · The Verifier's Rule, revisited"]
  ... taught in Lecture 9 ...                        <- wrong

Labels: section titles + each lecture's words
  the model opened: ["L1 words: Verifier, The Verifier's Law, ..."]
  ... introduced in Lecture 1 ...                    <- right, about 5,000 tokens in
```

**Stop and think.** Why did titles alone fail? Lecture 1 states the law in a section called "What was
actually missing". The title says where the section sits, not what it covers. A lecture number alone is no
better: Verifier's Law comes up in six lectures. **The label needs what each part covers.**

---

## Step 7: To label it, know the domain. Then let the model write the query.

**File:** `step7_sql.py` · **Check:** `python checks/check_step7.py` *(live API calls)*

**Concept.** You have the method from Lecture 6: name the things, what each one has, and how they
connect. That is a domain model. Turn it into tables, and a question can become a query. Models write SQL
very well when they can see the schema. They never need to see the rows. The server runs the query, by its
own rules. (Here the database is SQLite on your laptop. Supabase runs Postgres. The SQL is the same.)

**Your task.**
1. TODO 1: finish the schema: `sections` and `words`, each with a comment saying what it holds.
2. TODOs 2 and 3: fill those tables from the notes.
3. TODO 4: `run_sql`: the server runs one SELECT and refuses anything else.

**You should see**

```
Which lectures use Supabase?
  SQL:  SELECT number FROM lectures WHERE tools LIKE '%Supabase%';      rows: [(7,), (8,)]
When does Arc 3 start, and with which lecture?
  SQL:  SELECT day, number FROM lectures WHERE arc LIKE 'Arc 3%' ...    rows: [('2026-11-20', 13)]
Which lecture teaches Verifier's Law?
  SQL:  ... JOIN words ... WHERE w.word LIKE '%Verifier''s Law%';        rows: [(1, ...)]
Why is the model making things up?
  SQL:  ... LIKE '%model%' AND ... LIKE '%up%' ...                       rows: []
```

Two details in the given prompt were found by testing. Without a comment on each table, the model searched
`lectures.title` for Verifier's Law and found nothing. Without "match text with LIKE '%...%'", it wrote
`LIKE "Verifier's Law"` and missed "The Verifier's Law". The schema is the model's only card for your data.

**Stop and think.** That answers "which keyword?": the words in your schema. And it works on billions of
rows. The limit is in the name: SQL is Structured Query Language, so it needs structured data. "Why is
the model making things up?" has no column to match. That is where Module 2 starts.

This is also why the model will not choose how to fetch your data for you. It does not know what good
looks like in your data. You do.

---

## Step 8: Tool call or RAG? Read the bill

**File:** `step8_prove_it.py` · **Check:** `python checks/check_step8.py` *(no API calls)*

**Concept.** A plain tool call already retrieves, augments and generates, so in principle it is RAG. When
people say RAG, they usually mean that plus the tricks you add when a plain fetch is not enough: chunks,
labels, an index, SQL. Is the context window the only reason to add them? No. Most teams hit the budget first.

**Your task.** `cost` and `monthly`. The token counts come from the prompts your own steps build.

**You should see** (one question, 500 times a day):

```
approach                           tokens in  calls  per question   per month
paste all the notes                   30,122      1      $0.00470      $70.47
one call per chunk, worst case        30,570     12      $0.00675     $101.18
contents page, then one lecture        4,635      2      $0.00106      $15.83
the model writes SQL                     268      2      $0.00040       $6.00
```

**Stop and think.** Change `per_day` to 100,000. Two teams can answer the same questions for $100 or for
$10,000. The difference is how little they send. Each step can be cheaper: retrieve less, add less with a
clear instruction, generate less. That gap is what most RAG interview questions are about.

And the other way round: if it all fits and the questions are few, paste it. That is rule zero.

---

## Done?

You built the structured path: a tool call, named; a question that broke it; the window, measured;
chunks; labels and an index; a query written from your domain model; and the bill for each.

Now go to [`../module2_words_and_meaning/`](../module2_words_and_meaning/), and meet a question with
**no structure to filter on**: "Why is the model making things up?"
