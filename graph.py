
from langgraph.graph import StateGraph, END
from state import TicketState
from nodes import (
    classify_ticket,
    retrieve_context_node,
    draft_reply,
    verify_reply,
    escalate_human
)


# Decide next step after verification
def check_verification(state: TicketState):

    if state["status"] == "approved":
        return "approved"

    elif state["attempts"] < 2:
        return "retry"

    else:
        return "escalate"


# Build graph
workflow = StateGraph(TicketState)

workflow.add_node("classify_ticket", classify_ticket)
workflow.add_node("retrieve_context", retrieve_context_node)
workflow.add_node("draft_reply", draft_reply)
workflow.add_node("verify_reply", verify_reply)
workflow.add_node("escalate_human", escalate_human)

# Connect nodes
workflow.set_entry_point("classify_ticket")

workflow.add_edge("classify_ticket", "retrieve_context")
workflow.add_edge("retrieve_context", "draft_reply")
workflow.add_edge("draft_reply", "verify_reply")

workflow.add_conditional_edges(
    "verify_reply",
    check_verification,
    {
        "approved": END,
        "retry": "draft_reply",
        "escalate": "escalate_human"
    }
)

workflow.add_edge("escalate_human", END)

# Compile graph
app = workflow.compile()
