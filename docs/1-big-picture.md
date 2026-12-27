# 1. The big picture

## The full flow

```
You: "Zerodha, AI Engineer"
        ↓
AGENT   picks searches → opens useful pages → stops when it knows enough
        ↓  findings + links
CHAIN   findings → brief card → interview questions
        ↓
You: "Who are their competitors?"
        ↓
AGENT   answers, and remembers which company you mean
```

## What works today

```
company + role → AGENT finds facts → CHAIN makes the brief → links are checked → CHAIN writes questions
follow-up question → AGENT with memory → answer
```

You use it in the browser. Each step is shown while it happens.

## Why an agent and a chain?

Ask one question: **do we know the steps before we start?**

| Part | Do we know the steps? | So we use |
|---|---|---|
| Research | No. For one company the best page is a tech blog, for another a news story | Agent |
| Writing the brief | Yes. Always findings → brief → questions | Chain |

An agent could also write the brief. But a chain is cheaper and easier to test, because it always does the same steps.

## The folders

| Path | What is in it |
|---|---|
| `app/` | The real Python code |
| `app/llm.py` | The one place where we choose the model |
| `app/schemas.py` | The shapes we want answers in. `SourcedBrief` has a link for each fact. `Brief` is the simple one from step 2 |
| `app/chains.py` | The prompts, and the first chain from step 3: text → brief → questions |
| `app/tools.py` | The tools: `search_web` and `read_page` |
| `app/kit.py` | The full flow: joins the agent and the chain |
| `app/agent.py` | The agent, its rules and its limits |
| `app/chat.py` | The follow-up chat, with memory |
| `app/safety.py` | Link checks, short chats, the fence around web text, clear messages |
| `app/api.py` | The API for the page. Sends the live steps |
| `web/` | The page (Next.js) |
| `app/cache.py` | Saves web results, so repeats cost no credits |
| `.cache/` | The saved results. Safe to delete |
| `lessons/` | One small script per step, to run and play with. `texts.py` has the sample texts |
| `docs/` | These notes |
| `PLAN.md` | The steps, and which are done |

**Why lessons are separate:** a lesson shows one idea and prints a lot. The real code should stay clean.

## Why these tools?

| Choice | Why |
|---|---|
| LangChain | It is what we want to learn. It gives us the chain and the agent |
| Groq | Free to start, fast, and already used in rag-pipeline-local |
| `gpt-oss-120b` | We started with the smaller `gpt-oss-20b`, but it often gave incomplete answers in step 3. The test is in [note 5](5-chains.md) |
| Tavily | Web search made for AI, 1,000 free credits a month, official LangChain package |
| FastAPI and Next.js | Same as agent-pwork |
| Python 3.13 | Same as agent-pwork |

## Good to read

- [LangChain overview](https://docs.langchain.com/oss/python/langchain/overview)
