# 11. The page and live steps (step 9)

Code: `app/api.py` (Python) and `web/` (Next.js)

## The main idea

A run takes a minute or more. Without streaming you look at an empty page until the end. **Streaming** means: send each piece as soon as it exists.

```
Browser            Next.js             FastAPI             LangChain
"Kavro" ─────────→ passes it on ─────→ starts the chain ─→ runs
                                                             ↓
0.0s  Researching the company   ←────────────────────  step starts
0.8s  Searching Kavro company   ←────────────────────  tool starts
4.1s  Writing the brief         ←────────────────────  step starts
6.5s  the checked brief         ←────────────────────  finished
```

These times are from our pretend model. A real run is slower.

## How LangChain helps

Until now we used `invoke`: run everything, then give the result. `astream_events` runs the same chain, but also reports everything that happens inside:

```python
async for event in runnable.astream_events(data, settings, version="v2"):
```

| Event | What we do |
|---|---|
| `on_chain_start` with one of our step names | Show "Writing the brief" |
| `on_tool_start` | Show "Searching ..." or "Reading ..." |
| `on_chain_end` without a parent | The whole run is finished. This is the result |
| All others | Ignore |

**This is a real strength of LangChain.** The agent is one step inside our chain, and we still see its searches. We did not change the agent for this.

## What we send

One JSON object per line. This format is called NDJSON:

```
{"type": "stage", "text": "Researching the company"}
{"type": "tool", "text": "Searching", "detail": "Kavro company"}
{"type": "report", "brief": {...}, "removed": 0, "chat_id": "..."}
```

The API has two addresses: `/report` for the research and `/chat` for a question. A problem is also a line: `{"type": "error", "text": "..."}`.

In the browser, `web/lib/api.ts` reads the lines. A piece can stop in the middle of a line, so it keeps the unfinished part until the rest arrives.

## Why this way?

**Why not WebSockets?** They are for talking in both directions at any time. We ask once and then only listen, so a normal request is enough.

**Why not stream the answer word by word?** `check_links` can check a link only when the answer is complete. If we showed the words early, you would see invented links before we remove them.

**Why does the browser talk only to Next.js?** It passes `/api/...` on to Python. So there is one address, and no extra settings to let two sites talk. agent-pwork does the same.

**Why are pictures blocked in answers?** A trick page could make the AI show a picture from another site. Loading it can send that site information, without a click.

**Why two libraries for the text (`react-markdown`, `remark-gfm`)?** The real model answers with bold text, lists and tables. `react-markdown` does not run HTML from the answer.

## What we learned

- A step can *start* before the one before it is finished. While streaming, LangChain showed "Checking the links" before "Writing the brief". The check takes almost no time, so we don't show it.
- Next.js stops a request after 30 quiet seconds. Waiting for Groq's limit can take longer, so we allow 5 minutes. Tested with 35 quiet seconds.

## The pretend server

`lessons/step9_pretend_server.py` runs the real API, chain, agent and checks. Only the model and the web pages are pretend. It is free and needs no keys, so use it when you change the page.

| Type this | What you see |
|---|---|
| Any company | Always the same made-up company, "Kavro (pretend)". One fact is left out, because its link is invented |
| `limit` | The message for the daily limit |
| `unknown` | "Nothing found" |
| `table` in a question | An answer with a table |

## The design

The idea: a printed brief that somebody marked up with a highlighter.

- **Choose a site, and everything it says is marked in yellow.** Example: choose `stripe.com`, and 11 of 19 facts light up. So you see at once how much you know from the company itself, and how much from others.
- The page asks for one thing: "Tell me about ...". Six company names are ready to click, so nobody has to think of one. The list is `COMPANIES` in `web/app/page.tsx`.
- Your chat questions are added to the same document, under "You asked".
- Two fonts: Zilla Slab for the document, Schibsted Grotesk for buttons and labels.
- All colours and sizes are in `web/app/globals.css`. There is no design library.

**Learned:** `useEffect(() => element.scrollIntoView())` returns the result of `scrollIntoView`. React expects a cleanup function or nothing, so the page crashed in a browser where the result was a promise. With `{ }` around it, nothing is returned. The type check did not find this, only a real click did.

## Good to know

- Nothing is saved. When you reload the page, the result is gone. The research stays in `.cache/` for 7 days, so the next run is faster.
- When Python restarts, old chats are gone. The page tells you.
- It is made for one person on this computer. There is no login, so don't put it on the internet like this.

**Tested:** everything above with the pretend server, on a wide screen and on a phone size, in light and dark. The real API ran until the daily limit stopped it: 1 search, then the clear message.

### A complete real run

Zerodha, with `gpt-oss-120b`:

```
Searching  Zerodha company what they do
Searching  Zerodha technology stack
Searching  Zerodha recent news 2026
Reading    https://zerodha.com/about
...
Done in 9 steps, with 6 searches and pages
```

It took about a minute. The brief had 15 facts, each with a link. We looked up eleven details in the saved pages, for example "over 1.8 crore clients", "ScyllaDB" and "Fourth Cross". All eleven were there.

## Check yourself

1. What would you see with `invoke` in place of `astream_events`?
2. Why don't we show the answer word by word?

The answers are in [answers.md](answers.md).

## Good to read

- [LangChain: streaming](https://docs.langchain.com/oss/python/langchain/streaming)
- [FastAPI: StreamingResponse](https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse)
