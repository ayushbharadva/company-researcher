# 5. Joining steps into a chain (step 3)

Code: `app/chains.py` and `lessons/step3_chain.py`

## The flow

```
{text}
   ↓  make_brief
{text, brief}
   ↓  make_summary
{text, brief, summary}
```

You give a text about a company. You get the brief, and one sentence for a friend. The summary is only in the lesson, to show how two steps are joined. The app itself uses the brief.

## The `|` sign

`a | b` means: run `a`, then give its output to `b`.

```python
make_brief = brief_prompt | get_structured_model(Brief)
```

It is the same as this, but shorter:

```python
messages = brief_prompt.invoke({"text": text})
brief = get_structured_model(Brief).invoke(messages)
```

The result is also a chain part. So small chains can be joined into bigger ones, and all of them run with `.invoke(...)`.

## The problem: earlier results get lost

```python
make_summary = summary_prompt | get_model()
simple_chain = make_brief | make_summary
```

This gives back **only** the summary. The brief went in, was used, and is gone. But we want both.

## The fix: add, don't replace

```python
full_chain = RunnablePassthrough.assign(brief=make_brief) | RunnablePassthrough.assign(summary=make_summary)
```

`RunnablePassthrough.assign(brief=make_brief)` means: "keep everything you got, and add a key `brief`". Think of a tray that moves along a counter. Each step puts one more thing on it.

## Why this way?

**Why two small steps and not one big prompt?** Each step has one job, so we can test it alone. And the summary is made from clean facts, not from a messy page.

**Why a chain and not an agent?** The order never changes: first the brief, then the summary. The model has nothing to decide.

**Why not LangGraph?** If a step fails, we start again and lose a few seconds.

## What went wrong, and how we fixed it

At that time the second step wrote interview questions, in two lists. That step is gone since 29 Dec 2026, but what we learned about models is still true.

**1. The model filled in only half of the form.** With `gpt-oss-20b`, `you_can_ask` was often missing, so Groq refused the answer. We tried other setups. Rate limit errors are not counted:

| Model | Method | Prompt | Valid answers |
|---|---|---|---|
| 20b | tool call | "Write interview questions for this company" | 0 of 6 |
| 20b | tool call | clear | 4 of 6 |
| 20b | strict JSON | "Write interview questions for this company" | 6 of 6 |
| 20b | strict JSON | clear | 4 of 6, then 1 of 3 |
| 20b | tool call | clear, and asks for both lists | 3 of 5 |
| 120b | tool call | clear, and asks for both lists | 0 of 6 |
| **120b** | **strict JSON** | **clear, and asks for both lists** | **7 of 7** |

We use the last one. These are small tests, so they show a direction, not an exact score.

**2. Too many requests.** This Groq account allows 10 requests a minute for each model, and one run of the chain uses 2. So the model now waits and tries again (`max_retries=5` in `app/llm.py`). We sent 15 calls at once, and all 15 worked. It took 72 seconds.

**Learned:** when a model fails, test one change at a time. The bigger model alone did not help. Model, method and prompt had to fit together.

## Check yourself

1. In `make_brief | make_summary`, what gets lost? How do we keep it?
2. Why is this a chain and not an agent?

The answers are in [answers.md](answers.md).

## Good to read

- [RunnableSequence, the `|` sign](https://reference.langchain.com/python/langchain-core/runnables/base/RunnableSequence)
- [RunnablePassthrough](https://reference.langchain.com/python/langchain-core/runnables/passthrough/RunnablePassthrough)
- [Groq structured outputs](https://console.groq.com/docs/structured-outputs)
