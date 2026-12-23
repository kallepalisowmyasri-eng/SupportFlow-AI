# SupportFlow AI – Support Ticket Triage & Draft-with-Retry Agent

## 1. Project Overview

SupportFlow AI is an AI-powered customer support ticket agent built using Python and LangGraph.

It takes a customer support message, identifies the ticket category, retrieves relevant information from a local knowledge base, generates a reply, and verifies the reply before returning it.

If the reply fails verification, the agent retries. If verification fails after two attempts, the ticket is escalated to human support.

## 2. Technologies Used

- Python
- LangGraph
- Groq LLM
- LangChain Groq
- TypedDict
- Python-dotenv

## 3. Project Structure

- `state.py` – Defines the ticket state using TypedDict.
- `knowledge_base.py` – Contains the local mock knowledge base and retrieval function.
- `tools.py` – Contains the deterministic order status lookup tool.
- `nodes.py` – Implements classification, retrieval, drafting, verification, and escalation nodes.
- `graph.py` – Defines the LangGraph workflow and conditional routing.
- `main.py` – Runs the support ticket agent through the CLI.
- `test_agent.py` – Tests retry and escalation scenarios.

## 4. Agent Workflow

1. **Classify Ticket:** Identifies the category and priority.
2. **Retrieve Context:** Retrieves relevant information from the local knowledge base.
3. **Draft Reply:** Generates a customer reply using retrieved documents and previous critique.
4. **Verify Reply:** Checks ticket ID, polite tone, context availability, and refund policy rules.
5. **Retry:** If verification fails and attempts are below two, the agent generates another reply.
6. **Escalate Human:** If verification still fails after two attempts, the ticket is escalated.

## 5. Deterministic Tool

The project uses `lookup_order_status(order_id)`.

It checks the order ID against predefined order records and returns the order status.

Example:
- ORD101 – Shipped
- ORD102 – Delivered
- ORD103 – Processing
- ORD104 – Cancelled

## 6. Workflow Diagram

```mermaid
flowchart TD
    A[Customer Ticket] --> B[Classify Ticket]
    B --> C[Retrieve Context]
    C --> D[Draft Reply]
    D --> E[Verify Reply]
    E -->|Approved| F[END]
    E -->|Rejected and Attempts less than 2| D
    E -->|Attempts reach 2| G[Escalate to Human]
    G --> F
```

## 7. Testing Results

| Test Case | Attempts | Result |
|---|---:|---|
| Happy Path | 1 | Approved |
| Retry Then Pass | 2 | Approved |
| Escalation | 2 | Escalated |

All three test scenarios were executed successfully.

## 8. How to Run

Install the required packages:

```bash
pip install langgraph langchain-groq python-dotenv
```

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key
```

Run the application:

```bash
python main.py
```

Run the test scenarios:

```bash
python test_agent.py
```

## 9. Conclusion

SupportFlow AI automates customer support ticket classification, context retrieval, reply generation, and reply verification.

It also supports retry handling, human escalation, and audit trail tracking using LangGraph.