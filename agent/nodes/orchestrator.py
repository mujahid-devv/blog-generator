from typing import cast, Annotated

from pydantic import BaseModel, Field

from langchain_core.messages import HumanMessage, SystemMessage

from agent.llm import llm
from agent.prompts.orchestrator import ORCHESTRATOR_PROMPT
from agent.state import AgentState


class OrchestratorOutput(BaseModel):
    search_queries: Annotated[list[str], Field(min_length=3, max_length=4)]
    report_outline: str


structured_llm = llm.with_structured_output(OrchestratorOutput)


def orchestrator_node(state: AgentState) -> dict:
    query = state["query"]
    output_format = state.get("output_format", "markdown")

    response = cast(
        OrchestratorOutput,
        structured_llm.invoke(
            [
                SystemMessage(content=ORCHESTRATOR_PROMPT),
                HumanMessage(
                    content=(
                        f"Query: {query}\n"
                        f"Output format: {output_format}\n\n"
                        "Create the search queries and report outline."
                    )
                ),
            ]
        ),
    )

    return {
        "search_queries": response.search_queries,
        "report_outline": response.report_outline,
    }
