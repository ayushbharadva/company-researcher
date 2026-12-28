# 9. Follow-up chat and memory (step 7)

Code: `app/chat.py` and `lessons/step7_chat.py`

## The main idea

**A model remembers nothing.** Each call is new for it. "Memory" means that we save the messages and send them all again.

```
You type:        "Who are their competitors?"
The model gets:  research about Zerodha        ← from memory
                 "Do they use Python?"         ← from memory
                 "Yes – ..."                   ← from memory
                 "Who are their competitors?"  ← new
```

Now it can see that "their" means Zerodha.

## The code

Two things turn an agent into an agent with memory:

```python
chat_agent = create_agent(..., checkpointer=InMemorySaver())             # 1. a place to save messages
chat_agent.invoke({"messages": [...]}, {"configurable": {"thread_id": chat_id}})   # 2. which chat is this?
```

| Word | Simple meaning |
|---|---|
| Checkpointer | The part that saves the messages after each step |
| `thread_id` | The name of one chat. Same id = same memory. New id = empty memory |

We send only the new question. The checkpointer adds the earlier messages.

Our code has two functions. The page uses `start_chat` too, but asks with live steps (see [note 11](11-ui-and-streaming.md)):

- `start_chat(company, findings)` makes a new id and puts the research in the memory first.
- `ask(chat_id, question)` asks one question.

## A real chat

Made with `gpt-oss-20b`:

| Question | What it did | Answer |
|---|---|---|
| Do they use Python? | No search. It was in the research | Yes, with a link |
| Who are their competitors? | 1 search: "Zerodha competitors India..." | Upstox, Angel One, Groww and others |
| Which of those did you mention first? | No search. It was in the chat | Upstox |
| *(new chat)* Who are their competitors? | No search | "I'm not sure which company you're referring to" |

The last two rows show the memory. The same question works in one chat and not in the other.

## Why this way?

**Why put the research in the memory?** Many answers are already there. The first question cost no credit.

**Why other limits here?** One question needs less than a full report: at most 2 searches and 1 page. The limit starts again with each question. We tested this with a pretend model.

**Why `InMemorySaver`?** It is the simplest one, and needs no database. But the memory is gone when the program stops. The research itself is still in `.cache/`.

**Why does the import say `langgraph`?** `create_agent` runs on LangGraph, and the memory is LangGraph's part. We only use it here. In `../interview-coach` we learn how it works, and use a saver that survives a restart.

## Be careful: memory costs tokens

Everything is sent again with each question:

| Question | Tokens sent |
|---|---|
| 1st | 999 |
| 2nd | 1,622 |
| 3rd | 1,889 |

A page can add about 2,000 more. Groq allows 8,000 a minute, so a long chat gets slow, and at some point it fails. Since step 8, old search results are left out. See [note 10](10-safety.md).

With our main model, `gpt-oss-120b`, we asked one question in the page: "Who are their competitors?" It searched the web and gave a list with links.

## Check yourself

1. You ask "Who are their competitors?" in a new, empty chat. What do you get, and why?
2. Where is the memory, and what is left after a restart?

The answers are in [answers.md](answers.md).

## Good to read

- [Short-term memory](https://docs.langchain.com/oss/python/langchain/short-term-memory)
