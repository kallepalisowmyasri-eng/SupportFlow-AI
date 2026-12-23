
from graph import app

def main():

    print("\n===== SUPPORTFLOW AI =====")

    ticket_id = input("Enter Ticket ID: ").strip()
    message = input("Enter Customer Message: ").strip()

    if not ticket_id or not message:
        print("Please enter both details.")
        return

    state = {
        "ticket_id": ticket_id,
        "message": message,
        "category": "other",
        "priority": "low",
        "retrieved_docs": [],
        "draft_reply": "",
        "critique": "",
        "attempts": 0,
        "status": "pending"
    }

    result = state.copy()
    audit = ["Ticket received"]

    for event in app.stream(state):
        for node, update in event.items():
            result.update(update)
            audit.append(node + " completed")

    print("\n===== FINAL RESULT =====")
    print("Ticket ID:", result["ticket_id"])
    print("Category:", result["category"])
    print("Priority:", result["priority"])
    print("Attempts:", result["attempts"])
    print("Status:", result["status"])

    if result["status"] == "approved":
        print("\n===== VALIDATED REPLY =====")
        print(result["draft_reply"])
    else:
        print("\nHuman support required.")

    print("\n===== AUDIT TRAIL =====")
    for i, event in enumerate(audit, 1):
        print(f"{i}. {event}")

if __name__ == "__main__":
    main()
