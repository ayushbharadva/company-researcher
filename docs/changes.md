# What changed and why

Newest first.

## 29 Dec 2026: docs checked against the code
- New: [the code tour](12-code-tour.md), one click through all the files. **Why:** each note explained one idea, but none showed how the files work together.
- New: two questions at the end of notes 2 to 11, with [answers](answers.md), and a table that compares our two projects in [note 2](2-langchain-and-langgraph.md).
- **Fixed:** old test results in note 8, and the middleware picture in note 10.

## 29 Dec 2026: a general company researcher
- Removed the role and the interview questions. You type only a company, or click one of six names. **Why:** Ayush wants to research a company also without an interview.
- The flow is now: agent → brief → link check. `app/kit.py` is now `app/report.py`, and the API address `/kit` is `/report`.
- Lesson 3 joins the brief with a one-sentence summary. The summary is only in the lesson.
- **Fixed:** "Nothing found about Razorpay", although the agent had found a lot. It had written its sources without links. See problem 4 in [note 7](7-agent.md).
- **Fixed:** findings without links were saved for 7 days, so the wrong result came back each time.
- **Fixed:** a research with long pages was too big for Groq's free plan. See [note 10](10-safety.md).
- **Fixed:** "Recent news" was from 2023 and 2024. Now it is from the last 12 months.
- **Fixed:** one wrong letter in a long link removed 7 facts about Stripe. Now an almost right link is replaced by the real one. See [note 8](8-joining-them.md).
- The agent prefers the company's own website, and avoids posts on social media.
- Checked with the real AI in the page: Stripe, 19 facts from 2 sites, in 111 seconds.
- **Learned:** we had tested the full flow with only one real company, Zerodha. The next two showed five problems. Test with more than one example.

## 29 Dec 2026: new design
- The page now looks like a brief marked up with highlighters. Choose a site to mark every fact from it. See [note 11](11-ui-and-streaming.md). **Why:** the source of each fact is the best part of this project, and the old page hid it in small links.
- When the saved research is used, the page says "Done, with the research from last time". Before, it said "0 searches".
- New screenshot in `README.md`.
- **Fixed while testing:** the page crashed after a chat question.

## 28 Dec 2026: shorter README
- Removed the section "Why not LangGraph?" from `README.md`, because Ayush asked for it. The comparison is still in [note 2](2-langchain-and-langgraph.md).

## 28 Dec 2026: README and a complete real run
- Added `README.md` with a screenshot. **Why:** the repository is public, and visitors saw files without an explanation.
- The full flow and one chat question worked in the page with `gpt-oss-120b`. See [note 11](11-ui-and-streaming.md).
- **Still open:** the trick pages with `gpt-oss-120b`.

## 27 Dec 2026: step 9, the page with live steps
- Added `app/api.py` (FastAPI), `web/` (Next.js) and a free pretend server, `lessons/step9_pretend_server.py`. See [note 11](11-ui-and-streaming.md).
- New packages: `fastapi` and `uvicorn`, and for the page `next`, `react`, `react-markdown` and `remark-gfm`.
- Every step is shown live with `astream_events`. The answer itself comes in one piece. **Why:** we can check its links only when it is complete.
- **Learned:** we can see inside the agent without changing it, also when it is one step of a chain.
- **Learned:** Next.js stops a request after 30 quiet seconds. We allow 5 minutes.
- **Still open:** a complete real run in the page. The free requests of the day were used up.

## 27 Dec 2026: step 8, safety
- Added `app/safety.py` and `lessons/step8_safety.py`, which is free to run. See [note 10](10-safety.md).
- Old search results are left out of long chats. Invented links are replaced. Errors are now one clear sentence.
- **Fixed:** a trick page could make the model say anything. The rule in the prompt was not enough. Web text now has a fence around it.
- **Fixed:** when Tavily was broken, the tool said "Nothing found", which is a wrong answer.
- **Fixed:** a page that failed to open still counted as a real source.
- The model can be chosen for one run with `MODEL=...`.
- **Learned:** don't only ask the model to behave. Check it with code.
- **Learned:** a safety change can break the normal case. Test both.
- **Still open:** the full research flow with the fence, and everything with `gpt-oss-120b`.

## 27 Dec 2026: step 7, follow-up chat
- Added `app/chat.py` with `start_chat` and `ask`, and `lessons/step7_chat.py`. See [note 9](9-chat-and-memory.md).
- The research goes into the memory first. **Why:** many answers are already there, so no search is needed.
- Limits for each question: 2 searches and 1 page.
- **Learned:** a model remembers nothing. Memory means sending the old messages again, so a long chat costs more tokens.
- **Still open:** the chat with `gpt-oss-120b`. We tested with `gpt-oss-20b`.

## 27 Dec 2026: step 6, joining the agent and the chain
- Added `app/kit.py` with `company_kit`, the shapes `Fact` and `SourcedBrief`, and `lessons/step6_join.py`. See [note 8](8-joining-them.md).
- Every fact now has a link, and Python removes facts whose link the agent never saw. **Why:** a model can invent a link.
- No facts means no questions. **Why:** otherwise the model asks about a company it knows nothing about.
- The agent's findings are saved for 7 days. **Why:** if a later step fails, the slow agent does not run again.
- **Learned:** any Python function can be a step in a chain, also one that runs an agent.
- **Learned:** each Groq model has its own daily limit. When `gpt-oss-120b` was used up, `gpt-oss-20b` still worked.
- **Still open:** the full flow in one go with `gpt-oss-120b`. The daily limit stopped it.

## 27 Dec 2026: step 5, agent
- Added `app/agent.py` with `research()`, and `lessons/step5_agent.py`. See [note 7](7-agent.md).
- Added `app/cache.py`. **Why:** Tavily gives 1,000 credits a month, so the same search should not cost twice.
- Added real limits: 4 searches and 2 pages for each company. **Why:** the agent ignored the limit in the prompt.
- **Fixed:** the agent searched for old news, because it did not know today's date.
- **Fixed:** `recursion_limit` was too low (20). It is 50 now.
- **Learned:** a prompt is a request, not a rule. Important limits belong in code.
- **Learned:** Groq allows 100 requests a day for this model. That is tighter than Tavily's limit.

## 27 Dec 2026: step 4, tools
- Added `app/tools.py` with `search_web` and `read_page`, and `lessons/step4_tools.py`. See [note 6](6-tools.md).
- **Why our own functions around Tavily:** the model gets only the title, link and text, and a clear message when a page fails.
- **Fixed:** pages were cut at 4,000 characters, which removed all the database names on Zerodha's blog. Now 8,000.
- **Learned:** the model never runs a tool. It asks, and our code runs it.
- **Learned:** many questions need more than one round. That is why we need an agent.

## 27 Dec 2026: step 3, chain
- Added `app/chains.py` with `interview_kit`, the `Questions` shape, and `lessons/step3_chain.py`. See [note 5](5-chains.md).
- **Changed the model** from `gpt-oss-20b` to `gpt-oss-120b`, and the method to strict JSON. **Why:** the old setup often left out half of the answer.
- Added `get_structured_model` in `app/llm.py`. **Why:** the choice is now in one place. Step 2 uses it too.
- Added `max_retries=5`. **Why:** Groq allows only 10 requests a minute here.
- Moved the sample texts to `lessons/texts.py`, because two lessons use them.
- **Learned:** in a simple chain, earlier results get lost. `RunnablePassthrough.assign` keeps them.
- **Learned:** a bigger model alone did not help. Model, method and prompt had to fit together.

## 27 Dec 2026: docs folder and CLAUDE.md
- Added `docs/`, and a rule in `CLAUDE.md` to update it with every change. **Why:** so the notes always match the code.

## 27 Dec 2026: step 2, clean data
- Added `app/schemas.py` with `Brief`, and `lessons/step2_clean_data.py`. See [note 4](4-structured-output.md).
- **Why a schema:** the UI needs real lists, not a paragraph.
- **Learned:** structured output is a tool call inside. The model fills in a form.
- **Learned:** the right shape does not mean the right facts.

## 26 Dec 2026: step 1, one model call
- Added `app/llm.py`, the one place to choose the model, and `lessons/step1_model_call.py`. See [note 3](3-models-and-prompts.md).
- **Learned:** models invent facts about a company that does not exist. We need web search and sources.

## 26 Dec 2026: step 0, setup
- Created the project with LangChain, Groq and Tavily packages. Tested the agent loop with a pretend model.
- **Why Tavily:** free plan, and an official LangChain package.
