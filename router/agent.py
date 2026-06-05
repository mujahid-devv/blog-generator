from fastapi import APIRouter

from agent.graph import build_graph
from schema.schemas import BlogRequest, BlogResponse


blog_graph = build_graph()
app = APIRouter()


@app.post("/generate", response_model=BlogResponse)
async def generate_blog(request: BlogRequest):
    result = await blog_graph.ainvoke(
        {
            "query": request.query,
            "output_format": request.output_format,
            "search_queries": [],
            "report_outline": "",
            "raw_results": [],
            "summaries": [],
            "final_report": "",
            "critique": "",
            "approved": False,
            "revision_count": 0,
            "max_revisions": request.max_revisions,
        }
    )

    return BlogResponse(
        final_report=result["final_report"],
        sources=[item["url"] for item in result.get("summaries", [])],
        revision_count=result["revision_count"],
        approved=result["approved"],
    )