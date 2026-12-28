# 12. Code tour: one click through all the files

The other notes explain one idea each. This one shows how the parts work together. Open the files next to it while you read.

**The example:** you click "Zerodha", and then ask "Who are their competitors?"

## The way of one click

```
web/app/page.tsx          1. you click "Zerodha"
web/lib/api.ts            2. the browser sends {"company": "Zerodha"}
web/next.config.ts           passes /api/report on to Python
app/api.py                3. starts the chain, and reports each step
app/report.py             4. THE CHAIN: find_facts | make_sourced_brief | check_sources
  ├ app/agent.py          5.   find_facts: the agent searches and reads
  │   └ app/tools.py      6.      search_web, read_page
  │       ├ app/cache.py           saved already? then no credit is used
  │       └ app/safety.py          puts the fence around web text
  ├ app/chains.py         7.   make_sourced_brief: findings → clean data
  └ app/safety.py         8.   check_sources: is every link real?
web/components/           9. shows the brief
app/chat.py              10. answers your question
```

## 1. The click

[web/app/page.tsx](../web/app/page.tsx): each name is a button that calls `research(name)`. That function clears the old result and waits for the new one. Each live step is added to a list, so you see it at once:

```tsx
setReport(await getReport(name.trim(), (step) => setSteps((before) => [...before, step])));
```

## 2. The request

[web/lib/api.ts](../web/lib/api.ts): sends the company, then reads the answer line by line. A step goes to the list, and the last line is the result.

The browser asks `/api/report` on port 3001. [web/next.config.ts](../web/next.config.ts) passes it on to Python on port 8001.

## 3. The API

[app/api.py](../app/api.py): `report` starts the chain with `run_live`. LangChain reports everything that happens inside, and we pick only what you want to see:

```python
if kind == "on_chain_start" and name in STAGES:
    yield {"type": "stage", "text": STAGES[name]}
elif kind == "on_tool_start" and name in TOOL_TEXTS:
```

These lines really go to the browser (from the pretend server, shortened):

```
{"type": "stage", "text": "Researching the company"}
{"type": "tool", "text": "Searching", "detail": "Kavro company"}
{"type": "tool", "text": "Reading", "detail": "https://kavro.example/blog/stack"}
{"type": "stage", "text": "Writing the brief"}
{"type": "report", "company": "Zerodha", "brief": {...}, "removed": 1, "chat_id": "..."}
```

More: [note 11](11-ui-and-streaming.md)

## 4. The chain, the heart of the project

[app/report.py](../app/report.py):

```python
company_report = (
    RunnableLambda(find_facts)
    | RunnablePassthrough.assign(brief=make_sourced_brief)
    | check_sources
)
```

One dict goes through it, and each step adds something:

| After | The dict has |
|---|---|
| Start | `company` |
| `find_facts` | `company`, `text` (the findings), `links` (the pages the agent saw) |
| `make_sourced_brief` | the same, and `brief` |
| `check_sources` | the same, but only facts with a real link stay in `brief`. And `removed`: how many were taken out |

More: [note 8](8-joining-them.md)

## 5. The agent

[app/agent.py](../app/agent.py): `create_agent` gets a model, tools, rules and limits:

```python
research_agent = create_agent(
    model=get_model(), tools=TOOLS, system_prompt=RESEARCH_PROMPT, middleware=MIDDLEWARE
)
```

From here the AI decides: search, read, or answer. `research(company)` adds today's date to the question. If the answer has no links, it asks once more.

`find_facts` in `report.py` calls it, and saves the findings for 7 days. So a second click on "Zerodha" skips steps 5 and 6.

More: [note 7](7-agent.md)

## 6. The tools

[app/tools.py](../app/tools.py): two normal functions with `@tool`. Each call goes through two other files:

```python
result = saved_or_fetch("search", query, lambda: _search(query))
return as_web_text(result) if result else "Nothing found. Try other words."
```

- `saved_or_fetch` ([app/cache.py](../app/cache.py)): did we search this before? Then use the saved result.
- `as_web_text` ([app/safety.py](../app/safety.py)): puts the fence around it, because strangers wrote this text.

More: [note 6](6-tools.md)

## 7. Findings become data

The agent gives back free text. The page needs lists. So the prompt from [app/chains.py](../app/chains.py) and the shape `SourcedBrief` from [app/schemas.py](../app/schemas.py) are joined:

```python
make_sourced_brief = (brief_prompt | get_structured_model(SourcedBrief)).with_config(
```

Now each fact is a `Fact` with `text` and `source`. The name set in `with_config` lets step 3 show "Writing the brief".

More: [note 4](4-structured-output.md) and [note 5](5-chains.md)

## 8. The link check

`check_sources` in [app/report.py](../app/report.py) is plain Python. It compares each `source` with `links`, the pages the agent really saw. No match means: the fact is removed.

In the output of step 3 you see `"removed": 1`. The pretend model invents one link on purpose.

More: [note 8](8-joining-them.md) and [note 10](10-safety.md)

## 9. The brief on the page

The API also calls `start_chat`, which puts the findings into a new chat, and sends its `chat_id`. Then [BriefView.tsx](../web/components/BriefView.tsx) shows the four lists.

## 10. Your question

[Chat.tsx](../web/components/Chat.tsx) sends `chat_id` and your question to `/chat`. [app/chat.py](../app/chat.py) has a second agent. It is made like the first one, with two differences:

| | Research agent | Chat agent |
|---|---|---|
| Memory | None | `checkpointer=InMemorySaver()` |
| Limits | 4 searches, 2 pages | 2 searches, 1 page for each question |
| Long texts | `FitTheLimit` cuts them | `keep_chat_short` leaves out old results |
| Link check | `check_sources`, a step of the chain | `check_links`, a middleware |

The agent finds the research in its memory, so it knows that "their" means Zerodha.

More: [note 9](9-chat-and-memory.md)

## Where do I change...?

| I want to change | File |
|---|---|
| The six names | `COMPANIES` in `web/app/page.tsx` |
| The AI model | `MODEL` in `app/llm.py` |
| What the agent looks for | `RESEARCH_PROMPT` in `app/agent.py` |
| How many searches it may do | `TOOL_LIMITS` in `app/agent.py`, and the number in the prompt. More searches cost more credits |
| A new part in the brief, for example "Founders" | `SourcedBrief` in `app/schemas.py`, `FACT_LISTS` in `app/report.py`, `RESEARCH_PROMPT`, `Brief` in `web/lib/api.ts`, `parts` in `BriefView.tsx` |
| The colours | `web/app/globals.css` |

## Try it yourself

Start the free pretend server and the page (see [setup.md](setup.md)). Before you click a name, say out loud which file works next. Then compare with the list at the top.
