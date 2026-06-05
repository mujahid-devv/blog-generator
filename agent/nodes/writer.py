from langchain_core.messages import HumanMessage, SystemMessage

from agent.llm import llm
from agent.prompts.writer import WRITER_PROMPT
from agent.state import AgentState


def writer_node(state: AgentState) -> dict:
    revision_count = state.get("revision_count", 0)
    critique = state.get("critique", "")

    human_message = (
        f"Original query: {state['query']}\n"
        f"Output format: {state.get('output_format', 'markdown')}\n\n"
        f"Report outline:\n{state.get('report_outline', '')}\n\n"
        f"Source summaries:\n{state.get('summaries', [])}\n"
    )

    if revision_count > 0 and critique:
        human_message += (
            f"\nRevision count: {revision_count}\n"
            f"Critique feedback to address:\n{critique}\n"
        )

    response = llm.invoke(
        [
            SystemMessage(content=WRITER_PROMPT),
            HumanMessage(content=human_message),
        ]
    )

    return {"final_report": response.content}
