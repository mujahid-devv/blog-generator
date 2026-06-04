from tavily import TavilyClient

from settings import settings

tavily_client = TavilyClient(api_key=settings.TAVILY_API_KEY)


def search_tavily(query: str, max_results: int = 5) -> dict:
    return tavily_client.search(query=query, max_results=max_results)
