# 3. One model call (step 1)

Code: `lessons/step1_model_call.py` and `app/llm.py`

## The flow

```
"What does {company} do?"  →  "What does Zerodha do?"  →  model  →  answer
   prompt with a blank            blank filled in
```

## The code

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain companies in simple words. Answer in 2 short lines."),
    ("human", "What does {company} do?"),
])
messages = prompt.invoke({"company": "Zerodha"})
answer = get_model().invoke(messages)
```

| Part | What it does |
|---|---|
| Prompt template | A message with blanks that we can use again |
| `system` | How the model should behave |
| `human` | What the user asks |
| `.invoke(...)` | "Run this once." Prompts, models, chains and agents all have it |
| `answer.text` | The reply |
| `answer.usage_metadata` | How many tokens it used |

## Why this way?

**Why LangChain and not the Groq package?** Switching model is one line. We tried it:

```python
get_model("groq:openai/gpt-oss-20b")
get_model("groq:openai/gpt-oss-120b")   # nothing else changed
```

**Why is the model chosen in one file?** So we change it in one place, not in every step.

For one run you can also choose the model in the command: `MODEL=groq:openai/gpt-oss-20b uv run ...`

**Why `temperature=0`?** It makes answers steadier. We want facts, not creative writing.

## What we learned: the model makes things up

We asked about "Brindlewick Analytics Surat", a name we invented. Both models described it and sounded sure:

> They offer data analysis, reporting, and strategy consulting to help companies grow.

They guessed from the name. So this project must search the web (step 4) and show a source for every fact.

## Check yourself

1. What does `temperature=0` do? Does it make the answers true?
2. Where do you change the model for the whole project?

The answers are in [answers.md](answers.md).

## Good to read

- [Models](https://docs.langchain.com/oss/python/langchain/models)
- [Messages](https://docs.langchain.com/oss/python/langchain/messages)
