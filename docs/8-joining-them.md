# 8. Joining the agent and the chain (step 6)

Code: `app/report.py`, `app/schemas.py` and `lessons/step6_join.py`

## The flow

```
{company}
     ↓  find_facts           AGENT: searches and reads, gives findings + links it saw
     ↓  make_sourced_brief   CHAIN: findings → clean facts, each with its link
     ↓  check_sources        PYTHON: removes facts whose link is not real
{company, text, links, brief, removed}
```

```python
company_report = (
    RunnableLambda(find_facts)
    | RunnablePassthrough.assign(brief=make_sourced_brief)
    | check_sources
)
```

## The new idea: any function can be a step

`|` does not only join prompts and models. A normal Python function works too. It gets the output of the step before, and gives its result to the next.

- The first step needs `RunnableLambda(...)` around it, so that `|` means "chain" from the start. After that, LangChain does it for us.
- `job | {"brief": ...}` inside our functions is different. There `|` is normal Python: it copies a dict and adds a key.

So the agent is just one step in the chain. The chain does not know or care that this step thinks for itself.

`make_report(company)` runs all of it. The lesson uses this function. The page runs the same `company_report`, but with live steps (see [note 11](11-ui-and-streaming.md)).

## Who does what

| Step | Done by | Why |
|---|---|---|
| Find facts | Agent | We don't know the searches in advance |
| Make the brief | Chain | Always the same |
| Check the links | Python | A yes or no question. Code is never fooled, and it is free |

**This is the main lesson of the project:** use an agent only where the steps are unknown. Use a chain where they are known. Use normal code where no AI is needed.

## Why this way?

**Why a new shape, `SourcedBrief`?** The first `Brief` had no place for links. Now each fact is a `Fact` with `text` and `source`.

**Why check links in Python?** The model copies the links, and it could make a mistake or invent one. We know which links the tools really returned, so we compare. A fact without a real link is removed.

**What if the link is almost right?** For Stripe the model copied a long link with one wrong letter, `kushkaha` for `kushwaha`. All 7 facts from that page were removed, so "What they do" was empty. Now `real_link` looks for a page we saw with almost the same address, and uses that one. An invented link is still removed, and so is `...-2025` when we only saw `...-2026`.

**Why save the findings?** This is the weak side of a chain: **if a late step fails, everything starts again.** The agent is the slow and expensive step, so `find_facts` saves its result for 7 days. If the brief fails, the next run skips the agent. Findings without any link are not saved, because they would give an empty brief for 7 days.

LangGraph has this built in, for every step. Here we need it for only one, so a small file is enough.

## What we saw

Full runs in the page with `gpt-oss-120b`, our model:

| Company | Result | Time |
|---|---|---|
| Zerodha (before the changes of 29 Dec) | 15 facts. Details in [note 11](11-ui-and-streaming.md) | About a minute |
| Razorpay | 15 facts from 5 sites | Not measured |
| Stripe | 19 facts from 2 sites, 11 of them from stripe.com | 111 seconds |

In the terminal with `gpt-oss-20b`, the made-up name "Zqvorblatt Kemwix" gave "not found" everywhere. So the app does not invent a company.

With a pretend agent we also tested a brief with one invented link and one missing link. Both facts were removed.

## Be careful

**Two companies with the same name get mixed.** On 29 Dec 2026 we searched again for "Brindlewick", a name we had made up. Now two real businesses use it, and the brief had one fact from each. The links show it: they go to two different sites. Add the city or the website to the name to help the agent.

**A real link is not proof.** We check that the agent saw the page. We do not check that the page says the same thing as the fact. Open the link before you use a fact.

## Check yourself

1. The brief step fails, and you try again. Which steps really run?
2. The agent saw `zerodha.com/about`, but a fact names `zerodha.com/about-us`. What happens to the fact?

The answers are in [answers.md](answers.md).

## Good to read

- [RunnableLambda](https://reference.langchain.com/python/langchain-core/runnables/base/RunnableLambda)
- [RunnablePassthrough](https://reference.langchain.com/python/langchain-core/runnables/passthrough/RunnablePassthrough)
