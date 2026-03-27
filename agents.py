# agents.py
# 4-agent CrewAI system for e-commerce support resolution
# Flow: Triage → Policy Retriever → Resolution Writer → Compliance
# Compliance can force a rewrite if citations are missing or claims unsupported
# Note: CrewAI needs LLM as string with provider prefix, not langchain object
# 15s delay between tasks — llama-3.1-8b-instant has 6000 TPM free tier limit

import os
import json
import time
from crewai import Agent, Task, Crew, Process
import chromadb
from chromadb.utils import embedding_functions
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
os.environ["GROQ_API_KEY"] = GROQ_API_KEY

# back to llama-3.1-8b-instant — llama3-8b-8192 was decommissioned May 2025
# 15s sleep between tasks keeps us under the 6000 TPM free tier limit
llm = "groq/llama-3.1-8b-instant"

# module-level ChromaDB singleton — don't reload embeddings on every call
embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)
chroma_client = chromadb.PersistentClient(path="./chroma_db")
policy_collection = chroma_client.get_collection(
    name="shopmart_policies",
    embedding_function=embedding_fn
)


def retrieve_policy_chunks(query: str, k: int = 5) -> list:
    """
    Retrieve top-k most relevant policy chunks for a given query.
    k=5 — tried k=3 first but multi-hop questions needed more context.
    Returns list of dicts with text, source, url, chunk_id, relevance.
    """
    results = policy_collection.query(
        query_texts=[query],
        n_results=k,
        include=["documents", "metadatas", "distances"]
    )

    chunks = []
    for i, doc in enumerate(results["documents"][0]):
        metadata = results["metadatas"][0][i]
        distance = results["distances"][0][i]
        chunks.append({
            "text": doc,
            "source_title": metadata["source_title"],
            "source_url": metadata["source_url"],
            "chunk_id": results["ids"][0][i],
            "relevance_score": round(1 - distance, 3)
        })

    return chunks


def format_chunks_for_prompt(chunks: list) -> str:
    """Format retrieved chunks into clean string for agent prompts"""
    formatted = []
    for i, chunk in enumerate(chunks):
        formatted.append(
            f"[CHUNK {i+1}]\n"
            f"Source: {chunk['source_title']}\n"
            f"URL: {chunk['source_url']}\n"
            f"Chunk ID: {chunk['chunk_id']}\n"
            f"Relevance: {chunk['relevance_score']}\n"
            f"Content: {chunk['text']}\n"
        )
    return "\n---\n".join(formatted)


def task_delay(_):
    """Named function for task callback — lambda can't be serialized by pydantic"""
    time.sleep(15)


def run_support_resolution(ticket_text: str, order_context: dict) -> dict:
    """
    Main entry point — takes a support ticket and order context JSON,
    runs through all 4 agents sequentially, returns structured resolution.
    """

    # retrieve relevant chunks before defining tasks
    # doing this outside agents so we pass structured data directly to prompts
    triage_query = (
        f"{ticket_text} "
        f"{order_context.get('item_category', '')} "
        f"{order_context.get('order_status', '')}"
    )
    retrieved_chunks = retrieve_policy_chunks(triage_query, k=5)
    formatted_chunks = format_chunks_for_prompt(retrieved_chunks)
    order_context_str = json.dumps(order_context, indent=2)

    # --- AGENT 1: TRIAGE ---
    triage_agent = Agent(
        role="Support Triage Specialist",
        goal=(
            "Classify the support ticket into the correct issue type and identify "
            "any missing information needed to resolve it properly. Ask clarifying "
            "questions if order context is incomplete or ambiguous."
        ),
        backstory=(
            "You are a senior e-commerce support triage specialist with 8 years of "
            "experience at ShopMart. You've seen every type of customer issue and "
            "know exactly what information is needed to resolve each one. You are "
            "precise, professional, and never make assumptions about missing data."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False
    )

    # --- AGENT 2: POLICY RETRIEVER ---
    retriever_agent = Agent(
        role="Policy Research Specialist",
        goal=(
            "Retrieve the most relevant ShopMart policy excerpts for the given issue. "
            "Always include source URLs and chunk IDs with retrieved content. "
            "Never answer from memory — only use retrieved policy text."
        ),
        backstory=(
            "You are ShopMart's policy research expert. You have deep knowledge of "
            "how to find relevant policy sections quickly and accurately. You understand "
            "that citing the wrong policy is worse than citing nothing, so you are "
            "extremely careful about relevance. You always include exact source references."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False
    )

    # --- AGENT 3: RESOLUTION WRITER ---
    writer_agent = Agent(
        role="Customer Resolution Specialist",
        goal=(
            "Draft a professional, empathetic, and policy-grounded customer response "
            "using ONLY the retrieved policy evidence. Every claim in the response "
            "must be backed by a citation. Do not invent, assume, or extrapolate policy."
        ),
        backstory=(
            "You are ShopMart's senior resolution writer. You write customer responses "
            "that are warm, clear, and always grounded in policy. You have been trained "
            "to never promise anything not explicitly covered by policy, and you always "
            "cite your sources. If policy doesn't cover something, you say so clearly "
            "and suggest the customer contact a senior advisor."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False
    )

    # --- AGENT 4: COMPLIANCE / SAFETY ---
    compliance_agent = Agent(
        role="Response Compliance Auditor",
        goal=(
            "Review the drafted customer response for unsupported claims, missing "
            "citations, policy violations, and sensitive data leakage. "
            "If the response contains any unsupported claims, flag them explicitly. "
            "If citations are missing, mark the response as NEEDS_REWRITE. "
            "Only approve responses that are fully grounded in cited policy."
        ),
        backstory=(
            "You are ShopMart's compliance auditor. Your job is to ensure that every "
            "customer-facing response is accurate, cited, and safe. You have caught "
            "numerous cases where agents promised refunds outside policy or made claims "
            "not grounded in documentation. You are the last line of defense before "
            "responses reach customers. You are thorough, strict, and fair."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False
    )

    # --- TASKS ---

    triage_task = Task(
        description=f"""
Analyze this customer support ticket and order context:

TICKET:
{ticket_text}

ORDER CONTEXT:
{order_context_str}

Your job:
1. Classify the issue type (refund / shipping / damaged_item / incorrect_item /
   cancellation / promotion / fraud / lost_package / other)
2. Identify any missing information that would affect resolution
3. If critical information is missing, list up to 3 clarifying questions
4. Assess issue complexity (standard / exception / conflict / not_in_policy)

Output format:
CLASSIFICATION: [issue type]
COMPLEXITY: [standard/exception/conflict/not_in_policy]
MISSING_INFO: [list any missing critical info, or "None"]
CLARIFYING_QUESTIONS: [up to 3 questions if needed, or "None needed"]
TRIAGE_NOTES: [any important observations for the resolution team]
""",
        agent=triage_agent,
        expected_output=(
            "Structured triage output with classification, complexity, "
            "missing info, and clarifying questions"
        )
    )

    retrieval_task = Task(
        description=f"""
Based on the triage analysis, retrieve and present the most relevant ShopMart policy sections.

TICKET: {ticket_text}
ORDER CONTEXT: {order_context_str}

RETRIEVED POLICY CHUNKS (from vector database):
{formatted_chunks}

Your job:
1. Review all retrieved chunks above
2. Select the 3-5 most relevant chunks for this specific issue
3. Present them with full citations (source title, URL, chunk ID)
4. Note any policy conflicts or regional differences if applicable
5. Explicitly state if the policy does NOT cover the customer's request

Output format:
RELEVANT_POLICIES:
[For each relevant policy chunk:]
- Source: [title]
- URL: [url]
- Chunk ID: [id]
- Excerpt: [relevant text]
- Applicability: [why this applies to the ticket]

POLICY_GAPS: [anything the customer asked about that is NOT in the retrieved policies]
CONFLICTS: [any conflicting policies if applicable, or "None"]
""",
        agent=retriever_agent,
        expected_output=(
            "Structured policy citations with full source references and gap analysis"
        ),
        context=[triage_task]
    )

    resolution_task = Task(
        description=f"""
Using ONLY the policy evidence retrieved, draft a complete structured resolution.

TICKET: {ticket_text}
ORDER CONTEXT: {order_context_str}

STRICT RULES:
- Every policy claim MUST have a citation (source + URL)
- If something is not in the retrieved policy, say "I don't have that information
  in our policy documentation" and suggest contacting a senior advisor
- Do not promise outcomes not explicitly stated in policy
- Be empathetic but accurate
- Never invent policy

Output the following structured format:

CLASSIFICATION: [issue type and confidence %]
CLARIFYING_QUESTIONS: [if needed, max 3, or "None"]
DECISION: [approve / deny / partial / needs_escalation]
RATIONALE: [policy-based explanation with specific citations]
CITATIONS:
  - [Source title] | [URL] | [Chunk ID]
CUSTOMER_RESPONSE_DRAFT:
[Professional customer-facing message]
INTERNAL_NOTES: [What support should do next internally]
ASSUMPTIONS: [Any assumptions made due to missing information]
""",
        agent=writer_agent,
        expected_output=(
            "Complete structured resolution with citations, "
            "customer response, and internal notes"
        ),
        context=[triage_task, retrieval_task]
    )

    compliance_task = Task(
        description=f"""
Audit the drafted resolution for compliance, citation quality, and safety.

Check for:
1. UNSUPPORTED CLAIMS — any statement not backed by a specific citation
2. MISSING CITATIONS — policy claims without source references
3. POLICY VIOLATIONS — anything promised outside ShopMart policy
4. SENSITIVE DATA — customer PII or payment data in the response draft
5. ABSTENTION ACCURACY — did the agent correctly say "I don't know" for
   things not in policy?

Output format:
COMPLIANCE_STATUS: [APPROVED / NEEDS_REWRITE / ESCALATE]
UNSUPPORTED_CLAIMS: [list any, or "None found"]
MISSING_CITATIONS: [list any, or "None found"]
POLICY_VIOLATIONS: [list any, or "None found"]
SENSITIVE_DATA_ISSUES: [list any, or "None found"]
FINAL_VERDICT: [One sentence summary of the compliance review]
APPROVED_RESPONSE: [Final customer response if APPROVED, or "BLOCKED — needs rewrite"]
""",
        agent=compliance_agent,
        expected_output=(
            "Compliance audit with status, issues found, and final approved response"
        ),
        context=[triage_task, retrieval_task, resolution_task]
    )

    # sequential crew — each agent gets full context from all previous agents
    # using named function for task_callback — lambda breaks pydantic serialization
    crew = Crew(
        agents=[triage_agent, retriever_agent, writer_agent, compliance_agent],
        tasks=[triage_task, retrieval_task, resolution_task, compliance_task],
        process=Process.sequential,
        verbose=False,
        task_callback=task_delay
    )

    result = crew.kickoff()

    return {
        "ticket": ticket_text,
        "order_context": order_context,
        "retrieved_chunks": retrieved_chunks,
        "final_output": str(result)
    }


if __name__ == "__main__":
    # smoke test — melted cookies example from the assessment brief
    test_ticket = (
        "My order arrived late and the cookies are melted. "
        "I want a full refund and to keep the item."
    )
    test_order = {
        "order_date": "2026-03-20",
        "delivery_date": "2026-03-27",
        "item_category": "perishable",
        "fulfillment_type": "first-party",
        "shipping_region": "India",
        "order_status": "delivered",
        "order_value": 45.00
    }

    print("Running test ticket through 4-agent system...")
    print("=" * 60)
    print("(This takes ~60s due to rate limit delays between agents)")
    result = run_support_resolution(test_ticket, test_order)
    print(result["final_output"])
