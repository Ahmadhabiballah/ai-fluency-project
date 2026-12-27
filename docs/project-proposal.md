# Project proposal

## 1. The problem and goal

(Explain the problem you want to solve and why it matters. Describe what you
want to improve, how you will measure improvement, and which limits or
requirements must be respected. A short example can help someone outside your
field understand the problem.)

**The problem and goal in my project:**
Managers often need answers from a company database, but most of them cannot
write SQL. Real databases are also messy: column names are unclear, data is
spread across several tables, some orders are cancelled, and the same value
can be written in different ways (for example "Haifa" and "haifa").

My goal is to build an agent that answers business questions about an online
store database, such as "Which 3 customers from Haifa spent the most money in
2025?", and gets the correct answer even when the data is messy.

I will measure success with one number: the percentage of questions answered correctly. I will give the same 50 questions to the agent twice, once with a single attempt and once with the repair loop. The project succeeds if the loop scores at least 20 percentage points higher, which means at least 10 more correct answers.

The limits are: the agent can only read the database, and it gets at most 5 repair rounds per question.

## 2. The simulator

(Describe a program or model that could simulate your system and calculate what
happens under different conditions. Explain what inputs it takes and what
results it produces. State whether it can run on your computer and accept inputs
in a text file, such as JSON or YAML. If you have not chosen a simulator yet,
name an option you want to explore and explain what you need to check.)

**The simulator in my project:**

My ground is an SQLite database of an online store (customers, orders, order
items and products), which I will create with fixed data. I will add realistic
problems on purpose, such as cancelled orders and inconsistent city names.

Next to it, I will write a list of  50 questions, each with a correct
answer that I check by hand. The database runs any read-only query and returns
either the result or an error message. It contains no AI and always gives the
same result for the same query.

I checked existing options first. The sample databases Chinook and Northwind are too clean for my test: they have no cancelled orders and no city names written in different ways. Public benchmarks such as BIRD and Spider come with ready answers, but a 2026 study (arXiv 2601.08778) found errors in more than half of the questions it checked. I build my own database so that I know every problem in it and can check every answer by hand.

## 3. The agent's role

(Explain what the language-model-based agent will decide or change, and how it
will use the simulator's results to choose its next action. If known, list the
variables it may change and their allowed ranges. Explain what you expect the
language model to contribute: could a simple program that tries different
options and picks the best result achieve the same goal? Include one question
you still need to answer.)

**The agent in my project:**

The agent receives a question in plain English. It first explores the tables,
then writes a query, runs it, and reads the result or the error. If something
looks wrong, for example an unknown column, zero results, or a suspicious total,
it works out why and fixes the query. It repeats this until the answer makes
sense. The agent can only read data; it cannot change or delete anything.

A simple program without a language model cannot write SQL, so the real
question is whether the loop helps. I will compare the agent with and without
the loop: one single attempt versus several rounds of fixing. My open question
is: on harder questions, does the loop answer more of them correctly?

## Explain your project to someone outside your field

(Now describe your whole project again, as if you were explaining it to someone
from another field who has no background in your topic. For example, if you
study chemical engineering, imagine explaining it to a physicist; if you study
aeronautical engineering, imagine explaining it to someone in medicine; if you
study data science, imagine explaining it to a materials engineer. In one or two
short paragraphs, connect all three parts: the problem you want to solve, how
the simulator helps you test ideas, and what the agent will decide or change.
Use everyday language, explain any technical terms you need, and avoid
unexplained abbreviations. Do not simply copy your answers above.)

**My project in simple words:**

Imagine a manager who wants to ask the company's records a simple question,
like "Who are our best customers this year?", but does not know the special
language needed to ask. My AI assistant translates the question into that
language, checks whether the answer makes sense, and if it finds a mistake, it
fixes it and tries again until the answer is right.

To test it, I build a small practice store with made-up customers and orders, and I hide some typical mistakes in the records. Then I write 50 questions and work out the right answer to each one myself, like a teacher preparing an exam. The assistant takes the exam twice: once when it must hand in its first answer, and once when it may check and fix its work. Comparing the two scores shows whether fixing really helps.