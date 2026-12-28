# Answers

First answer the questions at the end of a note yourself, out loud. Then compare. Your words can be different.

## Note 2: LangChain and LangGraph
1. **A chain.** The steps are always the same: translate, then sort. The AI has no step to choose.
2. **LangGraph.** The run must stop for two days, and nothing may be lost in that time.

## Note 3: One model call
1. It makes the answers steadier. It does **not** make them true. A model can make up the same wrong fact each time.
2. In `app/llm.py`, the line with `MODEL`. For one run: `MODEL=...` in front of the command.

## Note 4: Structured output
1. It checks the shape, for example "`products` is a list of texts". It does not check if the products exist.
2. The model may think that it has to write something, and invent a product.

## Note 5: Chains
1. The brief. `|` gives only the output of the last step. `RunnablePassthrough.assign(...)` keeps the old values and adds the new one.
2. The order is always the same, so there is nothing to decide. A chain is cheaper and easier to test.

## Note 6: Tools
1. Our code. The model only writes "please run `search_web` with these words".
2. The model sees only the name, the arguments and that text. With a bad text it may use the tool at the wrong time, or not at all.

## Note 7: The agent
1. The prompt helps the model to plan its searches. The code stops it when it does not listen. A prompt is a request, not a rule.
2. No credit. The findings are saved for 7 days, so the agent does not run at all.

## Note 8: Joining them
1. Only the chain step and the link check. The findings of the agent were saved.
2. The fact is removed. The two links are not almost the same, so they count as two different pages.

## Note 9: Memory
1. "I'm not sure which company you mean", or something like it. A new `thread_id` starts with an empty memory.
2. In the memory of the Python program (`InMemorySaver`). After a restart it is gone. The research is still in `.cache/`.

## Note 10: Safety
1. The fence with its reminder, the link check, and tools that can only search and read. The last one protects best, because it does not depend on the AI.
2. The brief needs the facts from **all** results. Leaving out an old one would lose facts. So we cut the longest texts, and no result is left out completely.

## Note 11: The page
1. `invoke` gives only the end result. For a minute or two you would see nothing new.
2. Links can be checked only when the answer is complete. Word by word, you would see invented links first.
