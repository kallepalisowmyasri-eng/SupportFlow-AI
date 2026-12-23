
import re

from state import TicketState
from knowledge_base import retrieve_context
from tools import lookup_order_status
from langchain_groq import ChatGroq
from dotenv import load_dotenv


# Load environment variables
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# NODE 1: CLASSIFY TICKET
def classify_ticket(state: TicketState) -> dict:

    message = state["message"].lower()

    if any(word in message for word in [
        "payment", "refund", "bill", "charge", "invoice"
    ]):
        category = "billing"

    elif any(word in message for word in [
        "error", "bug", "crash", "not working", "issue"
    ]):
        category = "bug"

    elif any(word in message for word in [
        "login", "password", "access", "account", "locked"
    ]):
        category = "access"

    else:
        category = "other"

    if any(word in message for word in [
        "urgent", "critical", "hacked", "fraud", "security"
    ]):
        priority = "high"

    elif any(word in message for word in [
        "please", "help", "problem"
    ]):
        priority = "medium"

    else:
        priority = "low"

    return {
        "category": category,
        "priority": priority,
        "status": "pending"
    }


# NODE 2: RETRIEVE CONTEXT
def retrieve_context_node(state: TicketState) -> dict:

    docs = retrieve_context(
        state["category"],
        state["message"],
        k=3
    )

    # Detect order ID
    match = re.search(
        r"\bORD\d+\b",
        state["message"].upper()
    )

    # Deterministic order lookup tool
    if match:
        order_id = match.group()
        order_status = lookup_order_status(order_id)

        docs.append(
            f"Order ID {order_id} status: {order_status}"
        )

    return {
        "retrieved_docs": docs
    }


# NODE 3: DRAFT REPLY
def draft_reply(state: TicketState) -> dict:

    ticket_id = state["ticket_id"]
    message = state["message"]
    docs = state["retrieved_docs"]
    critique = state["critique"]

    context = "\n".join(docs)

    prompt = f"""
You are a professional customer support agent.

Ticket ID: {ticket_id}
Customer Message: {message}

Knowledge Base:
{context}

Previous Critique:
{critique}

Instructions:
1. Write a polite and professional customer support reply.
2. Use only the provided knowledge base.
3. Do not invent facts or promise refunds.
4. Include the ticket ID in your reply.
5. Improve the reply using previous critique if available.
6. Keep the reply simple and clear.
7. If order status is available, use that information accurately.

Generate only the customer reply.
"""

    response = llm.invoke(prompt)
    reply = response.content

    return {
        "draft_reply": reply,
        "attempts": state["attempts"] + 1
    }


# NODE 4: VERIFY REPLY
def verify_reply(state: TicketState) -> dict:

    reply = state["draft_reply"].lower()
    ticket_id = state["ticket_id"]
    docs = state["retrieved_docs"]

    issues = []

    # Check ticket ID
    if ticket_id.lower() not in reply:
        issues.append("Ticket ID is missing.")

    # Check knowledge context
    if not docs:
        issues.append("No knowledge-base context found.")

    # Check unauthorized refund promises
    unsafe_phrases = [
        "guaranteed refund",
        "immediate refund",
        "refund approved",
        "your refund is confirmed"
    ]

    if any(phrase in reply for phrase in unsafe_phrases):
        issues.append("Unauthorized refund promise detected.")

    # Check polite tone
    polite_words = [
        "thank you",
        "please",
        "sorry",
        "hello",
        "appreciate"
    ]

    if not any(word in reply for word in polite_words):
        issues.append("Reply tone is not sufficiently polite.")

    # Set verification status
    if issues:
        status = "rejected"
        critique = " ".join(issues)

    else:
        status = "approved"
        critique = "Reply passed all verification checks."

    return {
        "status": status,
        "critique": critique
    }


# NODE 5: ESCALATE TO HUMAN
def escalate_human(state: TicketState) -> dict:

    return {
        "status": "escalated",
        "critique": "Reply failed verification after maximum attempts."
    }
