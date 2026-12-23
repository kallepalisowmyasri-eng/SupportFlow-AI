
from state import TicketState

ticket: TicketState = {
    "ticket_id": "TICKET101",
    "message": "My payment was deducted twice.",
    "category": "billing",
    "priority": "high",
    "retrieved_docs": [],
    "draft_reply": "",
    "critique": "",
    "attempts": 0,
    "status": "pending"
}

print("===== TICKET STATE =====")
print(ticket)
