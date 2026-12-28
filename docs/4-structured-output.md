# 4. Text becomes data (step 2)

Code: `lessons/step2_clean_data.py` and `app/schemas.py`

## The problem

A normal answer is a paragraph. A screen cannot safely pick the tech stack out of a paragraph. It needs a list.

## The flow

```
"...Our engineers work with Python, FastAPI and PostgreSQL..."
        ↓  model + Brief
brief.tech_stack = ["Python", "FastAPI", "PostgreSQL", "React Native"]
```

## The code

First, describe the shape:

```python
class Brief(BaseModel):
    """Facts about a company, taken only from the given text."""
    name: str = Field(description="Company name")
    tech_stack: list[str] = Field(description="... Empty list if none")
```

Then, ask for that shape:

```python
model = get_structured_model(Brief)
```

Now `model.invoke(...)` returns a `Brief` object, not text. The function is in `app/llm.py`, and does this:

```python
get_model().with_structured_output(schema, method="json_schema", strict=True)
```

## What really happens inside

There are two ways to ask for a shape. We looked at the raw reply of both:

| Method | We send | The raw reply |
|---|---|---|
| `function_calling` (the default for Groq) | A pretend tool named `Brief`, and "you must use it" | Empty text, and a tool call with the values |
| `json_schema` with `strict` (**we use this**) | The shape itself, as a rule for the answer | JSON text: `{"name":"Kavro","products":[], ...}` |

In both cases LangChain turns the reply into a `Brief`, and Pydantic checks it.

**Why did we change to `json_schema`?** In step 3 the default often gave incomplete answers. The test is in [note 5](5-chains.md).

**Remember the tool call idea.** In step 4 the model will ask for real functions in the same way, such as `search_web`.

## Why this way?

**Why Pydantic?** In FastAPI it checks what the user sends. Here it checks what the model sends. If `products` comes back as text and not as a list, we get a clear error.

**Why a description on every field?** They are sent to the model. They work like small instructions.

**Why "empty list if none"?** The model needs a way to say "not there". Without it, it may invent something to fill the field.

**Why a made-up company in the test?** The model cannot already know the answers. So a right answer must come from our text.

## What we saw

| Text | Tech stack | Products |
|---|---|---|
| Full text | Python, FastAPI, PostgreSQL, React Native | KavroShelf, KavroOrder |
| Short text, which names none | empty | empty |

We ran it several times, with both models. The products and the tech stack were always the same. That is a good sign, not proof.

## Be careful

**The right shape does not mean the right facts.** Pydantic checks that `tech_stack` is a list of texts. It cannot check that they are true. That is why each fact will need a source.

## Check yourself

1. What does Pydantic check, and what can it not check?
2. What could happen without "Empty list if none"?

The answers are in [answers.md](answers.md).

## Good to read

- [Structured output](https://docs.langchain.com/oss/python/langchain/structured-output)
- [Pydantic models](https://pydantic.dev/docs/validation/latest/concepts/models/)
