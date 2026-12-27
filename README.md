# Company Researcher

Type a company and a role, and get a short interview brief with sources. Then ask follow-up questions.

I built it step by step to learn **LangChain**: one agent and one chain, each where it fits. The steps are in [PLAN.md](PLAN.md), and simple notes about every part are in [docs/](docs/README.md).

![A brief about Zerodha, with a link behind each fact, and the chat](screenshot.jpg)

## How it works

```mermaid
flowchart TD
    you[Company and role] --> agent
    subgraph agent [Agent: the AI decides]
        search[Search the web] --> read[Read useful pages] --> search
    end
    agent -->|findings and links| brief
    subgraph chain [Chain: always the same steps]
        brief[Make the brief] --> check[Remove facts without a real source] --> questions[Write interview questions]
    end
    questions --> chat[Chat for follow-up questions]
```

- **Why an agent for the research?** Every company is different. For one the useful page is a tech blog, for another a news story. Nobody can list the searches in advance.
- **Why a chain for the brief?** The steps are always the same, so our code decides the order.

## What it does

- Shows every search and every page live, while the agent works.
- Puts a link behind each fact. Plain Python removes a fact when the agent never saw its link.
- Says "not found" instead of guessing.
- Treats the text of web pages as information, never as orders. This makes tricks on web pages harder, but not impossible.
- Limits the searches, and saves results for 7 days, so the free plans are enough.

A real link does not prove a fact. Open the source before you use it in an interview.

## Try it for free

You need [uv](https://docs.astral.sh/uv/) and [Node.js](https://nodejs.org). This version needs no keys. It has a pretend AI, so the brief is made up.

```bash
uv run python -m lessons.step9_pretend_server
```

In a second terminal:

```bash
npm --prefix web install && npm --prefix web run dev
```

Then open http://127.0.0.1:3001.

## Use it with the real AI

Get free keys from [Groq](https://console.groq.com) (the AI) and [Tavily](https://tavily.com) (the web search). Copy `env.example` to `.env` and fill in the keys. Stop the pretend server, and start the real one:

```bash
uv run --env-file .env uvicorn app.api:api --port 8001
```

One company takes about a minute and up to about 11 of the 100 free Groq requests a day.

## The code

| Path | What is in it |
|---|---|
| `app/agent.py` | The research agent and its limits |
| `app/tools.py` | Its two tools: search the web, read a page |
| `app/chains.py`, `app/schemas.py` | The prompts, and the shape of the brief |
| `app/kit.py` | Joins the agent and the chain |
| `app/chat.py` | The chat, with memory |
| `app/safety.py` | Source checks, protection against tricks, clear errors |
| `app/api.py`, `web/` | The API with live steps, and the page |
| `lessons/` | One small script per step, to run and play with |

## Why not LangGraph?

There are no loops of our own and no long waits here, and starting again is cheap. When the code must control loops, wait for a person or survive a restart, LangGraph is the better choice. That is my second project: [interview-coach](https://github.com/ayushbharadva/interview-coach).
