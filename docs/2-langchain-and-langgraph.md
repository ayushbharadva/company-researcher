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

## Easy to get wrong

- **"LangChain has no memory."** A LangChain agent can remember a chat, because it runs on LangGraph.
- **"LangGraph always saves progress."** Only if you add a checkpointer (the part that saves state).
- **"LangGraph needs LangChain."** No. agent-pwork uses LangGraph with its own functions.
- **Old tutorials.** `LLMChain` and LangGraph's `create_react_agent` are outdated. Today we use `|` and `create_agent`.

## Good to read

- [LangChain, LangGraph and Deep Agents compared](https://docs.langchain.com/oss/python/concepts/products)
- [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview)
