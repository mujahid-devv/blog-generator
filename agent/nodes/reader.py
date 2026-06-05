from typing import Annotated, cast

from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field

from agent.llm import llm
from agent.prompts.reader import READER_PROMPT
from agent.state import AgentState


class ReaderOutput(BaseModel):
    title: str
    url: str
    summary: str
    key_points: Annotated[list[str], Field(default_factory=list)]


structured_llm = llm.with_structured_output(ReaderOutput)


def reader_node(state: AgentState) -> dict:
    summaries = []
    query = state["query"]

    for result in state.get("raw_results", []):
        response = cast(
            ReaderOutput,
            structured_llm.invoke(
                [
                    SystemMessage(content=READER_PROMPT),
                    HumanMessage(
                        content=(
                            f"Original query: {query}\n\n"
                            f"Source title: {result.get('title', '')}\n"
                            f"Source URL: {result.get('url', '')}\n\n"
                            f"Source content:\n{result.get('content', '')}\n\n"
                            "Extract a structured summary for this single source."
                        )
                    ),
                ]
            ),
        )

        summaries.append(
            {
                "title": response.title,
                "url": response.url,
                "summary": response.summary,
                "key_points": response.key_points,
            }
        )

    return {"summaries": summaries}
