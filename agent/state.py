from typing import TypedDict


class AgentState(TypedDict):
    query: str
    output_format: str
    search_queries: list[str]
    report_outline: str
    raw_results: list[dict]
    summaries: list[dict]
    final_report: str
    critique: str
    approved: bool
    revision_count: int
    max_revisions: int
