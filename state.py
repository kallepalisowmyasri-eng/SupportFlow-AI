
from typing import TypedDict, Literal, List


class TicketState(TypedDict):

    ticket_id: str
    message: str

    category: Literal[
        "billing",
        "bug",
        "access",
        "other"
    ]

    priority: Literal[
        "low",
        "medium",
        "high"
    ]

    retrieved_docs: List[str]

    draft_reply: str

    critique: str

    attempts: int

    status: str
