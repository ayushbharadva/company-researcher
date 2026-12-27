"""The shapes we want the AI's answers in."""

from pydantic import BaseModel, Field


class Brief(BaseModel):
    """Facts about a company, taken only from the given text."""

    # The model reads these descriptions, so they work like small instructions
    name: str = Field(description="Company name")
    what_they_do: str = Field(description="What the company does, in one simple sentence")
    products: list[str] = Field(description="Product names. Empty list if the text names none")
    tech_stack: list[str] = Field(
        description="Languages, frameworks and databases the text says they use. Empty list if none"
    )
    recent_news: list[str] = Field(description="Recent events in the text. Empty list if none")


class Questions(BaseModel):
    """Interview questions based on a company brief."""

    they_may_ask: list[str] = Field(
        description="3 questions the interviewer may ask for this role at this company"
    )
    you_can_ask: list[str] = Field(
        description="3 good questions the candidate can ask the interviewer"
    )


class Fact(BaseModel):
    """One fact and where it came from."""

    text: str = Field(description="The fact, in simple words")
    source: str = Field(description="The link given for this fact. Copy it exactly. Empty if there is none")


class SourcedBrief(BaseModel):
    """Facts about a company, each with its source. Leave out everything that is 'not found'."""

    name: str = Field(description="Company name")
    what_they_do: list[Fact] = Field(description="1 or 2 facts. Empty list if not found")
    products: list[Fact] = Field(description="The main products, at most 6. Empty list if not found")
    tech_stack: list[Fact] = Field(description="The main technologies, at most 8. Empty list if not found")
    recent_news: list[Fact] = Field(description="At most 4. Empty list if not found")
