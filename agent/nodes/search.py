from agent.state import AgentState
from agent.tools.tavily_search import search_tavily


def search_node(state: AgentState) -> dict:
    raw_results = []
    seen_urls = set()

    for query in state.get("search_queries", []):
        response = search_tavily(query)

        for result in response.get("results", []):
            url = result.get("url")
            if not url or url in seen_urls:
                continue

            seen_urls.add(url)
            raw_results.append(
                {
                    "title": result.get("title", ""),
                    "url": url,
                    "content": result.get("content", ""),
                    "score": result.get("score", 0),
                }
            )

    return {"raw_results": raw_results}
