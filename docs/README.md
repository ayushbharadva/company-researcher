# How Company Researcher works

Notes in simple words. They explain what each part does, why we built it this way, and what we learned.

**What it does:** you type a company in the browser, or choose one of the suggested names. An agent researches it on the web, and a chain turns its findings into a brief with a link for each fact. You see each step live, and then you can ask follow-up questions in a chat.

## Read in this order

| File | What you learn |
|---|---|
| [1-big-picture.md](1-big-picture.md) | The full flow, the folders, and why each tool was chosen |
| [2-langchain-and-langgraph.md](2-langchain-and-langgraph.md) | The difference, and when to use which |
| [3-models-and-prompts.md](3-models-and-prompts.md) | One model call through LangChain (step 1) |
| [4-structured-output.md](4-structured-output.md) | How text becomes data (step 2) |
| [5-chains.md](5-chains.md) | Joining steps, and what we do when a model fails (step 3) |
| [6-tools.md](6-tools.md) | How the model searches the web and reads pages (step 4) |
| [7-agent.md](7-agent.md) | How the agent works by itself, its limits, and what it costs (step 5) |
| [8-joining-them.md](8-joining-them.md) | The full flow, and who does what (step 6) |
| [9-chat-and-memory.md](9-chat-and-memory.md) | How the chat remembers (step 7) |
| [10-safety.md](10-safety.md) | Middleware, fake links, trick pages and clear errors (step 8) |
| [11-ui-and-streaming.md](11-ui-and-streaming.md) | The page, and how the live steps work (step 9) |
| [12-code-tour.md](12-code-tour.md) | **How everything works together:** one click through all the files |
| [answers.md](answers.md) | Answers to the "Check yourself" questions |
| [setup.md](setup.md) | Keys, commands, and what to do when something fails |
| [changes.md](changes.md) | What changed, when and why. Newest first |

**Short on time?** Read [1](1-big-picture.md), [7](7-agent.md), [8](8-joining-them.md) and [12](12-code-tour.md).

**How to learn from it:** read a note, run its lesson (the commands are in [setup.md](setup.md)), open the code file named at the top, then answer the questions. The code in the notes is sometimes shorter than in the file, so you see the idea first.

## Where we are

- [x] Step 0: Setup
- [x] Step 1: One model call
- [x] Step 2: Clean data
- [x] Step 3: Chain
- [x] Step 4: Tools
- [x] Step 5: Agent
- [x] Step 6: Join them
- [x] Step 7: Follow-up chat
- [x] Step 8: Safety
- [x] Step 9: UI

All steps are built, and a complete real run in the page worked. Still open: the trick pages with `gpt-oss-120b` (see [note 10](10-safety.md)).

The full plan is in [PLAN.md](../PLAN.md).

## Words used in these notes

| Word | Simple meaning |
|---|---|
| Model | The AI that reads and writes text. Ours is `gpt-oss-120b`, run by Groq |
| Prompt | What we send to the model |
| Message | One part of a prompt. It has a role: `system`, `human`, `ai` or `tool` |
| Token | A small piece of text. Models count and charge by tokens |
| Schema | A description of the shape we want back |
| Structured output | An answer in that shape, not free text |
| Tool | A Python function the model may ask us to run |
| Chain | Steps in a fixed order. The output of one goes into the next |
| Rate limit | How many requests a service allows in a minute |
| Agent | A model that picks its own tools, again and again, until it is done |
| Middleware | Code that runs inside the agent's loop, for example to count tool calls |
| Cache | Saved results that we use again |
| Memory | Earlier messages that we save and send again |
| Checkpointer | The part that saves the memory of a chat |
| Fence | Our marks around web text, so the AI knows that strangers wrote it |
| Prompt injection | A text that gives orders to the AI, for example hidden in a web page |
| Streaming | Sending each piece as soon as it exists, not everything at the end |
| API | The address where one program asks another for something |
| Hallucination | When a model makes something up and sounds sure |
