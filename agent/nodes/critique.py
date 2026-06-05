from typing import cast

from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel

from agent.llm import llm
from agent.prompts.critique import CRITIQUE_PROMPT
from agent.state import AgentState


class CritiqueOutput(BaseModel):
    approved: bool
    feedback: str


structured_llm = llm.with_structured_output(CritiqueOutput)


def critique_node(state: AgentState) -> dict:
    revision_count = state.get("revision_count", 0)
    max_revisions = state.get("max_revisions", 2)

    if revision_count >= max_revisions:
        return {"critique": "", "approved": True}

    response = cast(
        CritiqueOutput,
        structured_llm.invoke(
            [
                SystemMessage(content=CRITIQUE_PROMPT),
                HumanMessage(
                    content=(
                        f"Original query: {state['query']}\n\n"
                        f"Revision count: {revision_count}\n"
                        f"Maximum revisions: {max_revisions}\n\n"
                        f"Final report:\n{state.get('final_report', '')}\n"
                    )
                ),
            ]
        ),
    )

    next_revision_count = revision_count
    if not response.approved:
        next_revision_count += 1

    return {
        "approved": response.approved,
        "critique": response.feedback,
        "revision_count": next_revision_count,
    }
