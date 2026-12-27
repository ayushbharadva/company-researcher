# Setup

Run every command from the `company-researcher` folder.

## First time

1. Install the packages:

   ```bash
   uv sync
   ```

2. Make your keys file, then open `.env` and fill it in:

   ```bash
   cp -n env.example .env
   ```

| Key | Needed from | Where to get it |
|---|---|---|
| `GROQ_API_KEY` | Step 1 | console.groq.com |
| `TAVILY_API_KEY` | Step 4 | tavily.com, free plan: 1,000 credits a month |

`.env` is in `.gitignore`. Never share it or commit it.

3. Install the packages of the page:

   ```bash
   npm --prefix web install
   ```

## Run the app

It needs two terminals. First the API:

```bash
uv run --env-file .env uvicorn app.api:api --port 8001
```

Then the page. Open http://127.0.0.1:3001 when it is ready:

```bash
npm --prefix web run dev
```

To try the page for free, run this in place of the API:

```bash
uv run python -m lessons.step9_pretend_server
```

**Why ports 3001 and 8001?** agent-pwork uses 3000 and 8000, so both can run together.

## Run the lessons

```bash
uv run --env-file .env python -m lessons.step1_model_call "Razorpay"
```

```bash
uv run --env-file .env python -m lessons.step2_clean_data
```

```bash
uv run --env-file .env python -m lessons.step3_chain
```

```bash
uv run --env-file .env python -m lessons.step4_tools "What does Razorpay do?"
```

```bash
uv run --env-file .env python -m lessons.step5_agent "Zerodha"
```

```bash
uv run --env-file .env python -m lessons.step6_join "Zerodha" "AI Engineer"
```

```bash
uv run --env-file .env python -m lessons.step7_chat "Zerodha"
```

```bash
uv run python -m lessons.step8_safety
```

## When the free requests of the day are used up

Each Groq model has its own 100 requests a day. So you can run with the smaller model:

```bash
MODEL=groq:openai/gpt-oss-20b uv run --env-file .env python -m lessons.step7_chat "Zerodha"
```

It makes more mistakes than `gpt-oss-120b`. See the tests in [note 5](5-chains.md).

Careful: the findings are saved for 7 days, also when the smaller model made them. Delete `.cache/findings-*` to make them again.


`--env-file .env` gives the keys to the program. `-m lessons.…` runs it from the project folder, so it can find `app`.

## When something fails

| You see | Likely reason | Fix |
|---|---|---|
| "Web search is not working" | Wrong Tavily key, or no credits left | Check `.env`, or wait for the next month |
| "The server did not answer" in the page | The Python API is not running | Start it, see above |
| A message about a missing `api_key` or `GROQ_API_KEY` | `--env-file .env` was left out, or the key is empty | Add it, and check `.env` |
| `No module named 'app'` | You are in another folder, or ran the file directly | Go to the project folder and use `-m` |
| It is slow, or error 429 | Too many requests. For this model, our Groq account allows 10 requests and 8,000 tokens a minute, and 100 requests a day. The app waits and tries again up to 5 times | Wait a minute. The day's 100 requests come back slowly, about one every 15 minutes. If all are used, wait some hours |

## Good to read

- [Groq with LangChain](https://docs.langchain.com/oss/python/integrations/chat/groq)
- [Groq rate limits](https://console.groq.com/docs/rate-limits)
- [Groq models](https://console.groq.com/docs/models)
- [Tavily credits](https://docs.tavily.com/documentation/api-credits)
