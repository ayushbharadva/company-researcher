# 8. Joining the agent and the chain (step 6)

Code: `app/kit.py`, `app/schemas.py` and `lessons/step6_join.py`

## The flow

```
{company, role}
     ↓  find_facts           AGENT: searches and reads, gives findings + links it saw
     ↓  make_sourced_brief   CHAIN: findings → clean facts, each with its link
     ↓  check_sources        PYTHON: removes facts whose link is not real
     ↓  add_questions        CHAIN: brief → interview questions
{company, role, text, links, brief, removed, questions}
```

```python
company_kit = (
    RunnableLambda(find_facts)
    | RunnablePassthrough.assign(brief=make_sourced_brief)
    | check_sources
    | add_questions
)
```

## The new idea: any function can be a step

`|` does not only join prompts and models. A normal Python function works too. It gets the output of the step before, and gives its result to the next.

- The first step needs `RunnableLambda(...)` around it, so that `|` means "chain" from the start. After that, LangChain does it for us.
- `job | {"brief": ...}` inside our functions is different. There `|` is normal Python: it copies a dict and adds a key.

So the agent is just one step in the chain. The chain does not know or care that this step thinks for itself.

`make_kit(company, role)` runs all of it. The lesson uses this function. The page runs the same `company_kit`, but with live steps (see [note 11](11-ui-and-streaming.md)).

## Who does what

| Step | Done by | Why |
|---|---|---|
| Find facts | Agent | We don't know the searches in advance |
| Make the brief | Chain | Always the same |
| Check the links | Python | A yes or no question. Code is never fooled, and it is free |
| Write questions | Chain | Always the same |

**This is the main lesson of the project:** use an agent only where the steps are unknown. Use a chain where they are known. Use normal code where no AI is needed.

## Why this way?

**Why a new shape, `SourcedBrief`?** The first `Brief` had no place for links. Now each fact is a `Fact` with `text` and `source`.

**Why check links in Python?** The model copies the links, and it could make a mistake or invent one. We know which links the tools really returned, so we compare. A fact without a real link is removed.

**Why no questions when there are no facts?** Otherwise the model would write questions about a company it knows nothing about. It also saves a request.

**Why save the findings?** This is the weak side of a chain: **if a late step fails, everything starts again.** The agent is the slow and expensive step, so `find_facts` saves its result for 7 days. If the questions fail, the next run skips the agent.

LangGraph has this built in, for every step. Here we need it for only one, so a small file is enough.

## What we saw

| Company | Result |
|---|---|
| Zerodha | A full brief, each fact with a link, and 6 questions |
| Brindlewick (made up) | "Not found" everywhere, and no questions |

One question for the role "AI Engineer" was: "How have you worked with streaming platforms like Kafka or NATS in a trading or finance project?"

**What was tested with which model:**

- `gpt-oss-120b` (our model): the chain, on findings the agent had made in step 5. Both rows above.
- `gpt-oss-20b`: the full flow in one go, for Zerodha. It took 32 seconds, and every fact had a real link.
- `gpt-oss-120b`: the full flow in one go, in the page, for Zerodha. It took about a minute, with 6 searches and pages. See [note 11](11-ui-and-streaming.md).

With a pretend agent we also tested a brief with one invented link and one missing link. Both facts were removed.

## Be careful

**A real link is not proof.** We check that the agent saw the page. We do not check that the page says the same thing as the fact. Before an interview, open the links for the facts you want to use.

## Good to read

- [RunnableLambda](https://reference.langchain.com/python/langchain-core/runnables/base/RunnableLambda)
- [RunnablePassthrough](https://reference.langchain.com/python/langchain-core/runnables/passthrough/RunnablePassthrough)
