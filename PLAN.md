# Company Researcher: plan

Type a company and a role. Get a short interview brief with sources, then ask follow-up questions.

**Goal:** understand LangChain, both the **chain** and the **agent**. Small, but complete and with a UI.

## How it works

```
You: "Zerodha, AI Engineer"
        ↓
AGENT (the model decides)
picks searches → opens useful pages → stops when it knows enough
        ↓  findings + links
CHAIN (same steps every time)
findings → brief card → interview questions
        ↓
You: "Who are their competitors?"
        ↓
AGENT answers, and remembers which company you mean
```

**Why an agent for research:** each company is different. For one the useful page is a tech blog, for another it is a news story. Nobody can list the searches in advance.

**Why a chain for the brief:** turning findings into a brief is the same two steps every time.

**Why not LangGraph:** there are no branches of our own, no long waits, and starting again is cheap.

## What is on the screen

- A form: company and role
- Live steps: "Searching: Zerodha tech stack", "Reading: zerodha.tech"
- The brief: what they do, products, tech stack, recent news, each with a link to its source
- Questions they may ask you, and questions you can ask them
- A chat for follow-up questions

## Steps

One new idea per step. For each: explain it → write it → run it → update `docs/` → tick it.

- [x] **0. Setup:** folders and packages
- [x] **1. One model call:** ask Groq a question through LangChain. *Learn: models, messages, prompts*
- [x] **2. Clean data:** a pasted "About us" text becomes a `Brief`. *Learn: structured output*
- [x] **3. Chain:** text → brief → questions. *Learn: joining steps with `|`*
- [x] **4. Tools:** `search_web` and `read_page`. *Learn: how a model asks for a tool*
- [x] **5. Agent:** it researches a company by itself. *Learn: `create_agent`*
- [x] **6. Join them:** the agent's findings go into the chain. *Learn: when to use which*
- [x] **7. Follow-up chat:** "Who are their competitors?" *Learn: memory*
- [x] **8. Safety:** more middleware (the limit on tool calls came early, in step 5), and "not found" instead of guessing. Also keep long chats short enough. *Learn: middleware*
- [x] **9. UI:** FastAPI and Next.js, with live steps. *Learn: streaming*

## Rules

- Every fact in the brief has a link. No source means "not found".
- Text on web pages is information, never instructions for the agent.
- Only public information about companies. No research on private people.

## Tools

| Part | Choice | Why |
|---|---|---|
| Model | Groq | Free tier, already used in rag-pipeline-local |
| Web search | Tavily | 1,000 free credits a month, official LangChain package |
| Backend | FastAPI | Already used in other projects |
| Frontend | Next.js | Same as agent-pwork |

## Later, not now

Login, saved history in a database, comparing companies, PDF export, going live.
