
from support_ticket_agent.support_ticket_agent.knowledge_base import retrieve_context

category = "billing"

message = "My payment was deducted twice. Please help."

results = retrieve_context(category, message)

print("\n===== RETRIEVED DOCUMENTS =====")

for i, doc in enumerate(results, 1):
    print(f"\nDocument {i}: {doc}")
