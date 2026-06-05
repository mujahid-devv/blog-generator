from pydantic import BaseModel


class BlogRequest(BaseModel):
    query: str
    output_format: str = "markdown"
    max_revisions: int = 2


class BlogResponse(BaseModel):
    final_report: str
    sources: list[str] = []
    revision_count: int
    approved: bool