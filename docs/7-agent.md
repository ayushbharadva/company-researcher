# 7. The agent (step 5)

Code: `app/agent.py`, `app/cache.py` and `lessons/step5_agent.py`

## The main idea

**An agent is a model in a loop.** It asks for a tool, reads the result, and repeats until it is done.

```
"Research Zerodha"
     ↓
┌→ model: do I know enough? ── yes → final answer
│       │ no
└── our tools run ←┘
```

In step 4 we wrote one round by hand. `create_agent` gives us the whole loop:

```python
research_agent = create_agent(
    model=get_model(), tools=TOOLS, system_prompt=RESEARCH_PROMPT, middleware=MIDDLEWARE
)
result = research_agent.invoke({"messages": [{"role": "user", "content": "Research Zerodha"}]})
```

`result["messages"]` holds everything that happened. The last message is the answer.

## A real run

Nobody told it these steps. It chose them:

```
search_web: Zerodha
search_web: Zerodha technology stack
read_page:  https://zerodha.com/about
search_web: Zerodha products Kite
search_web: Zerodha news 2024
read_page:  http://zerodha.com/products
→ what they do, products, tech stack and news, each with a link
```

We checked this answer against the saved pages. Every link was real, and all 37 names we looked for were on the pages.

## Five problems we found

**1. It did not know today's date.** It searched for news from 2024, but it is 2026. A model only knows the time it was trained. So `research()` puts today's date in the question. The next run searched "Zerodha news December 2026" and found current news.

**2. It did not follow its own limit.** The prompt said "at most 4 searches". For the made-up company it did 6. **A prompt is a request, not a rule.** So the limit is now in code:

```python
ToolCallLimitMiddleware(tool_name="search_web", run_limit=4)
```

Middleware is code that runs inside the agent's loop. This one counts the calls and blocks the extra ones. The model gets the message "Tool call limit exceeded", and answers with what it has. Step 8 explains middleware more.

We tested it with a pretend model that asked for 7 searches and 3 pages. Only 4 and 2 really ran.

Then we ran the real agent on the made-up company again. It asked for 6 searches, 4 ran, and it wrote "not found" for all four headings. In step 1 the model invented facts about this company.

The lesson prints every search the agent **asked** for, also the blocked ones.

**3. The emergency brake was too tight.** `recursion_limit` stops an agent that never ends. We set 20. But each round takes about 3 inner steps, so 6 rounds already crashed. It is 50 now.

**4. It forgot the links.** For Razorpay it found a lot, but wrote its sources as `【6†L1-L8】` and not as links. Our check then removed every fact, and the page said "Nothing found about Razorpay". Now:

- The prompt asks for full links, and never marks.
- `research()` looks at the answer. If a link is missing, it asks the agent once to write the answer again. This costs 1 request, and only when it is needed.

After the change, the same click gave 15 facts from 5 sites.

**5. It still used old news and the wrong tech stack.** Knowing the date was not enough: it searched "Razorpay 2024 news". And it took the tech stack from a guide for shops that connect to Razorpay. So the question now gives the exact search words, "Razorpay news 2026", and the prompt says that tech stack means what the company itself builds with. The next run found news from October and November 2026.

**Learned:** an exact instruction ("search these words") works better than a fact the model has to use by itself ("today is ...").

## Spending little

Two services have limits:

| Service | Limit on our free plan | One company uses |
|---|---|---|
| Tavily (web) | 1,000 credits a **month** | At most 4 searches + 2 pages, so about 4 to 5 credits |
| Groq (model) | 100 requests a **day** and 8,000 tokens a **minute** for this model | One request for each round, plus the answer, plus 1 if links are missing. The made-up company took 9 |

So Groq is the tighter limit. It is also why a run can take a minute or more: the app waits when the minute is full.

How we save:

- **Saved results:** `app/cache.py` keeps each search and page in `.cache/` for 7 days. Since step 6 it also keeps the agent's findings for each company. The same search again costs nothing. To get fresh results, delete that folder.
- **Real limits** on searches and pages.
- **Basic search:** 1 credit. The "advanced" kind costs 2.
- **Tests with a pretend model** when we test our own code and not the AI.

The saved result only helps when the search words are the same. The agent may use other words next time.

## Why this way?

**Why an agent and not a chain?** For each company, other searches are useful. We cannot write the list in advance.

**Why does the prompt also mention the limit?** So the model can plan its searches. The code is there for when it does not listen.

**Why 7 days?** A company's products and tech stack change slowly. For the newest news, delete `.cache/`.

## Check yourself

1. The limit of 4 searches is in the prompt and in the code. Why both?
2. You research Zerodha twice today. How many Tavily credits does the second time cost?

The answers are in [answers.md](answers.md).

## Good to read

- [Agents](https://docs.langchain.com/oss/python/langchain/agents)
- [Ready-made middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in)
- [What Tavily calls cost](https://docs.tavily.com/documentation/api-credits)
