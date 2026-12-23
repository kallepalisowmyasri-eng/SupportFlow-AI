import nodes
from graph import app
from types import SimpleNamespace

class FakeLLM:
    def invoke(self, prompt):
        return SimpleNamespace(content="Payment processed.")

nodes.llm = FakeLLM()

state = {
    "ticket_id": "TKT103",
    "message": "Urgent! Fraud reported in my account.",
    "category": "other",
    "priority": "low",
    "retrieved_docs": [],
    "draft_reply": "",
    "critique": "",
    "attempts": 0,
    "status": "pending"
}

result = app.invoke(state)

print("\n===== ESCALATION TEST =====")
print("Attempts:", result["attempts"])
print("Status:", result["status"])