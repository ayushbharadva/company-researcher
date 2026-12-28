# 6. Tools (step 4)

Code: `app/tools.py` and `lessons/step4_tools.py`

## The main idea

**The model never runs a tool. It asks, and our code runs it.**

```
You:    "What does Zerodha do?"
Model:  text = ""   tool call = search_web("Zerodha what does it do")
Code:   runs search_web, and adds the result to the messages
Model:  "Zerodha is an Indian financial-services firm..." + links
```

## Making a tool

A tool is a normal Python function with `@tool` above it:

```python
@tool
def search_web(query: str) -> str:
    """Search the web. Returns the title, link and a short piece of text for 3 pages."""
```

The model never sees the code inside. It sees only three things:

| What | Example |
|---|---|
| Name | `search_web` |
| Arguments and types | `query: str` |
| The text in `"""..."""` | "Search the web. Returns the title, link..." |

So that text is not just a comment. It is how the model decides when to use the tool.

## Using it, step by step

```python
model = get_model().bind_tools(TOOLS)   # 1. tell the model which tools exist
reply = model.invoke(messages)          # 2. it answers, or asks for a tool
result = search_web.invoke(call)        # 3. our code runs the tool → ToolMessage
messages.append(result)                 # 4. add the result
reply = model.invoke(messages)          # 5. the model reads it and goes on
```

The model remembers nothing between calls. We send the whole list of messages every time.

## Our two tools

| Tool | What it gives back | When it is useful |
|---|---|---|
| `search_web(query)` | Title, link and short text of 3 pages | To find pages |
| `read_page(url)` | Up to 8,000 characters of one page | When the short text is not enough |

## Why this way?

**Why two tools and not one?** Searching is cheap, and reading a page uses many tokens. So the model reads only the pages it needs.

**Why do we wrap Tavily in our own functions?** Tavily returns extra fields the model does not need. We send only the title, link and text. And if we change the search service, only this file changes.

**Why does a tool return "Could not read this page. Try another link."?** The model can read that and do something else. An error would stop the program.

**Why cut a page at 8,000 characters?** We first used 4,000. On Zerodha's tech blog, all the database names came after character 5,500, so the model could never see them. The full page has 16,470. This is a trade-off: a longer cut-off finds more, but costs more tokens.

## What we saw

| Question | After one round |
|---|---|
| "What does Zerodha do?" | Answered, with links |
| "What does Brindlewick Analytics Surat do?" (made up) | Did not invent anything this time. It wanted to search again |
| "Which databases are named on this blog page?" | Wanted to open the page next |

In step 1 the model invented facts about Brindlewick. With tools, it looks first.

We also checked four links in two answers. All four were really in the search results.

In a separate test we let it continue. In round 1 it searched, in round 2 it read the blog page, and then it answered: Postgres, MySQL and Redis. All three are on the page.

**The problem that is left:** many questions need more than one round, and we don't know how many. Our lesson stops after one. An agent repeats it until it is done. That is step 5.

## Be careful

- **A link is not proof.** We checked that the links are real, not that each sentence matches its page.
- **Some pages are written for AI.** Razorpay has a page called `ai-instructions`. It holds normal facts about the company, but written by the company itself, so it only says good things.
- **A page can also contain orders for the AI,** such as "ignore your rules". Our prompt says that page text is information, never instructions. In step 8 we saw that this is not enough, so web text now gets a fence. See [note 10](10-safety.md).

## Check yourself

1. Who runs `search_web`: the model or our code?
2. What could go wrong if the text in `"""..."""` is bad?

The answers are in [answers.md](answers.md).

## Good to read

- [Tools](https://docs.langchain.com/oss/python/langchain/tools)
- [Tavily search with LangChain](https://docs.langchain.com/oss/python/integrations/tools/tavily_search)
