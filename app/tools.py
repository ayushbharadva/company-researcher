"""The tools: Python functions that the model may ask us to run."""

from langchain.tools import tool
from langchain_tavily import TavilyExtract, TavilySearch

from app.cache import saved_or_fetch
from app.safety import NotAvailable, as_web_text

MAX_PAGE_CHARS = 8000  # full pages can be 16,000+, which uses many tokens. 4000 cut off useful facts


def _check(found) -> None:
    """A broken search is not the same as "nothing found". So we stop, and don't let the AI guess."""
    if isinstance(found, dict) and found.get("error"):
        raise NotAvailable(f"Web search is not working: {str(found['error'])[:200]}")


def _search(query: str) -> str | None:
    # "basic" costs 1 credit, "advanced" costs 2
    found = TavilySearch(max_results=3, search_depth="basic").invoke({"query": query})
    _check(found)
    if not isinstance(found, dict) or not found.get("results"):
        return None
    return "\n\n".join(
        f"{page['title']}\n{page['url']}\n{page['content']}" for page in found["results"]
    )


def _read(url: str) -> str | None:
    # "basic" costs 1 credit for 5 pages
    found = TavilyExtract(extract_depth="basic").invoke({"urls": [url]})
    _check(found)
    if not isinstance(found, dict) or not found.get("results"):
        return None
    return found["results"][0]["raw_content"]


# The model never sees this code. It sees only the name, the arguments and the text in """..."""
@tool
def search_web(query: str) -> str:
    """Search the web. Returns the title, link and a short piece of text for 3 pages."""
    result = saved_or_fetch("search", query, lambda: _search(query))
    return as_web_text(result) if result else "Nothing found. Try other words."


@tool
def read_page(url: str) -> str:
    """Read one web page. Use a link from search_web when its short text is not enough."""
    result = saved_or_fetch("page", url, lambda: _read(url))
    if not result:
        return "Could not read this page. Try another link."
    # the link is included only if the page really opened
    return as_web_text(f"{url}\n{result[:MAX_PAGE_CHARS]}")


TOOLS = [search_web, read_page]
