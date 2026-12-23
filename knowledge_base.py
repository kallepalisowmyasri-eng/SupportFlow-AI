
# Local Mock Knowledge Base

KNOWLEDGE_BASE = [
    {
        "category": "billing",
        "content": "If a customer reports a duplicate payment, verify both transactions before processing any refund."
    },
    {
        "category": "billing",
        "content": "Refund requests must be reviewed by the billing team. Never promise an immediate refund."
    },
    {
        "category": "billing",
        "content": "Payment status can be checked using the order ID and transaction details."
    },
    {
        "category": "bug",
        "content": "For application errors, ask the customer for the error message and steps to reproduce the issue."
    },
    {
        "category": "bug",
        "content": "Technical issues should be checked by the technical support team before providing a resolution."
    },
    {
        "category": "access",
        "content": "For login problems, ask the customer to verify their registered email and reset their password."
    },
    {
        "category": "access",
        "content": "Account access issues involving suspicious activity must be escalated to the security team."
    },
    {
        "category": "other",
        "content": "For general enquiries, understand the customer's concern and provide information based on company policies."
    }
]


def retrieve_context(category, message, k=3):

    relevant_docs = []

    for doc in KNOWLEDGE_BASE:
        if doc["category"] == category:
            relevant_docs.append(doc["content"])

    return relevant_docs[:k]
