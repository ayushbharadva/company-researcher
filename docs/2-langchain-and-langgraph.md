# 2. LangChain and LangGraph

**In one line:** LangChain helps you build the steps. LangGraph helps you control how the steps run.

## Four ways to use a model

The example is customer support for a shop.

| Way | Example | Who decides the next step? |
|---|---|---|
| Direct call | "Summarise this complaint" | There is only one step |
| LangChain chain | Translate → find order number → write ticket | Nobody. The order is fixed |
| LangChain agent | "Where is my order?" | The model |
| LangGraph | Refund: over ₹5,000 waits for the manager | Your code, with branches and waits |

## How to choose

Stop at the first "yes":

1. Is one model call enough? → **Direct call**
2. Do you need your own branches, loops, parallel steps or long waits? Or would losing progress hurt? → **LangGraph**. If one step is open-ended, put a LangChain agent inside it
3. Are the steps always the same? → **Chain**
4. Otherwise → **Agent**

## Why this project uses LangChain only

- There are no long waits.
- Starting again is cheap.
- The only loop is "model asks for a tool, gets the result". `create_agent` already gives us that.

The other project, `../interview-coach`, needs LangGraph: it waits for answers, loops back, and must not lose a half-finished interview.

## Our two projects, side by side

| Question | Company Researcher (LangChain) | Interview Coach (LangGraph) |
|---|---|---|
| Who decides the next step? | The AI, inside the agent | Our function `decide` |
| How are steps joined? | `a \| b` | Edges, also back up (a loop) |
| How does data move? | Each step gives a dict to the next | All steps share one state |
| What stops the loop? | A middleware that counts tool calls | A counter in the state |
| What survives a restart? | The saved findings. The chat is lost | The whole interview |
| A step fails | Start again. Only the findings are saved | Continue at the failed step |
| How do we show live steps? | `astream_events` | `stream` |

They also work together. In Interview Coach the graders are small LangChain chains, and the search for study material is a LangChain agent inside the graph.

## Easy to get wrong

- **"LangChain has no memory."** A LangChain agent can remember a chat, because it runs on LangGraph.
- **"LangGraph always saves progress."** Only if you add a checkpointer (the part that saves state).
- **"LangGraph needs LangChain."** No. agent-pwork uses LangGraph with its own functions.
- **Old tutorials.** `LLMChain` and LangGraph's `create_react_agent` are outdated. Today we use `|` and `create_agent`.

## Check yourself

1. Each review of a shop is translated, then sorted into good or bad. Chain or agent?
2. A loan over ₹1 lakh waits two days for a manager. Which way fits, and why?

The answers are in [answers.md](answers.md).

## Good to read

- [LangChain, LangGraph and Deep Agents compared](https://docs.langchain.com/oss/python/concepts/products)
- [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview)
