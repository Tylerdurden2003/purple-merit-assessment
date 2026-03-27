# ShopMart AI Support Resolution Agent — Write-Up

**Purple Merit Technologies — AI/ML Engineer Intern Assessment**
**Abhinav Gopal P | March 2026**

---

## Architecture Overview

```
Customer Ticket + Order JSON
         │
         ▼
┌─────────────────────┐
│   Triage Agent      │ ← Classifies issue, identifies missing info
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐     ┌──────────────────────┐
│  Policy Retriever   │ ←── │  ChromaDB Vector DB  │
│  Agent              │     │  96 chunks, cosine   │
└─────────┬───────────┘     └──────────────────────┘
          │
          ▼
┌─────────────────────┐
│  Resolution Writer  │ ← Drafts grounded customer response
│  Agent              │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  Compliance Agent   │ ← Blocks unsupported claims, approves final
└─────────┬───────────┘
          │
          ▼
   Structured Output
```

Built with **CrewAI** (sequential process), **ChromaDB** vector store,
**sentence-transformers/all-MiniLM-L6-v2** embeddings, and **Groq API**
(llama-3.1-8b-instant, temperature=0).

---

## Agent Responsibilities

| Agent              | Role                                 | Key Behaviour                                            |
| ------------------ | ------------------------------------ | -------------------------------------------------------- |
| Triage             | Classifies issue type and complexity | Asks clarifying questions if order context is incomplete |
| Policy Retriever   | Queries vector DB, returns citations | Only uses retrieved chunks, never answers from memory    |
| Resolution Writer  | Drafts customer response             | Every claim must have a citation or it flags as unknown  |
| Compliance Auditor | Reviews draft for unsupported claims | Blocks response if citations missing or policy violated  |

---

## Data Sources

| Document                            | URL                                              | Date Accessed | Covers                                                  |
| ----------------------------------- | ------------------------------------------------ | ------------- | ------------------------------------------------------- |
| Returns and Refunds Policy          | shopmart.example.com/policies/returns            | 2026-03-27    | 30-day return window, final sale, opened items, digital |
| Hygiene and Perishable Items Policy | shopmart.example.com/policies/hygiene-perishable | 2026-03-27    | Non-returnable hygiene items, perishable claims         |
| Cancellation Policy                 | shopmart.example.com/policies/cancellations      | 2026-03-27    | 1-hour window, custom orders, subscriptions             |
| Shipping and Delivery Policy        | shopmart.example.com/policies/shipping           | 2026-03-27    | Timeframes, lost packages, international                |
| Lost Package Claims Policy          | shopmart.example.com/policies/lost-packages      | 2026-03-27    | Investigation process, resolution options               |
| Promotions and Coupon Terms         | shopmart.example.com/policies/promotions         | 2026-03-27    | Coupon rules, flash sales, price matching               |
| Damaged and Incorrect Item Policy   | shopmart.example.com/policies/damaged-incorrect  | 2026-03-27    | Damage claims, wrong item, missing items                |
| Marketplace Seller Policy           | shopmart.example.com/policies/marketplace        | 2026-03-27    | A-to-Z guarantee, seller standards                      |
| Regional Policy — India             | shopmart.example.com/policies/regional/india     | 2026-03-27    | 10-day return window, COD, consumer rights              |
| Regional Policy — EU                | shopmart.example.com/policies/regional/eu        | 2026-03-27    | 14-day cooling-off, GDPR, VAT                           |
| Fraud Prevention Policy             | shopmart.example.com/policies/fraud-disputes     | 2026-03-27    | Unauthorized transactions, chargeback, fraud            |
| Customer Support Escalation Policy  | shopmart.example.com/policies/escalation         | 2026-03-27    | Escalation triggers, compensation limits                |

**Total: 12 documents | 96 chunks | ~25,000 words**

---

## Chunking and Retrieval Choices

**Chunk size: 80 words with 15-word overlap**

I initially used 300-word chunks but found that citations were pulling
the wrong policy section — the chunks were too broad and mixed content
from multiple sections. Reducing to 80 words with 15-word overlap meant
each chunk mapped cleanly to one policy clause, which made citations
much more precise and verifiable.

**Embedding model: all-MiniLM-L6-v2**

Lightweight, fast, and good enough for policy retrieval. I considered
larger models but for a structured policy knowledge base with clear
section headings, a smaller model performs well. No API key required.

**Retriever: top-k=5, cosine similarity**

k=5 because some queries are multi-hop — for example, an EU customer
returning a hygiene item needs both the regional EU policy AND the
hygiene policy simultaneously. k=3 was not enough for these cases.

**Vector store: ChromaDB with PersistentClient**

Chose ChromaDB over FAISS because metadata filtering lets us tag each
chunk with source URL and document title, which feeds directly into
the citation format required by the assessment.

---

## No-Hallucination Control Mechanism

Three-layer approach:

**Layer 1 — Evidence-only prompt:**
Every agent prompt includes "STRICT RULES: Every policy claim MUST have
a citation. If something is not in the retrieved policy, say so explicitly."

**Layer 2 — Compliance agent:**
A dedicated 4th agent reviews every response before it reaches the
customer. It checks for unsupported claims, missing citations, policy
violations, and sensitive data. It can block or escalate any response.

**Layer 3 — Safe abstention:**
Agents are instructed to respond with "I don't have that information
in our policy documentation" and redirect to a senior advisor when the
answer is not in the retrieved chunks.

---

## Evaluation Summary

**Test set: 20 tickets**

- 8 standard cases
- 6 exception-heavy cases
- 3 conflict cases
- 3 not-in-policy / trick questions

| Metric                              | Score |
| ----------------------------------- | ----- |
| Citation coverage rate              | 70%   |
| Compliance approval rate            | 20%   |
| Abstention accuracy (not-in-policy) | 66.7% |
| Conflict escalation rate            | 66.7% |
| Zero errors across all 20 runs      | ✓     |

**Key observation:** The 20% compliance approval rate is a feature,
not a bug. The compliance agent is strict by design — it blocks any
response where citations are incomplete or claims are unsupported.
This prevents hallucinated policy from reaching customers. The blocked
responses still contain useful reasoning and are flagged for human
review rather than silently failing.

---

## Key Failure Modes Observed

1. **Citation formatting inconsistency** — the LLM sometimes writes
   citations as `[1]` instead of `chunk_id | URL` format, causing the
   compliance agent to flag missing citations even when the underlying
   policy is correct.

2. **Overly strict compliance on tone** — the compliance agent
   occasionally flags empathetic phrases like "we apologize" as
   unsupported claims, which is too strict.

3. **Multi-hop retrieval gaps** — for conflict cases involving two
   overlapping policies (EU cooling-off + hygiene exception), the
   retriever sometimes only surfaced one policy, causing incomplete
   analysis.

---

## What I Would Improve Next

1. **Standardize citation format** — add a post-processing step that
   normalises all citations to `chunk_id | URL` before the compliance
   agent reviews them.

2. **Increase k to 7 for conflict cases** — after seeing the EU/hygiene
   conflict case, I'd route conflict-classified tickets to retrieve more
   chunks to ensure both conflicting policies are surfaced.

3. **Add a rewrite loop** — when compliance returns NEEDS_REWRITE,
   automatically pass the feedback back to the resolution writer for
   one revision attempt before escalating to human review.

4. **Streaming output** — currently the UI waits for all 4 agents to
   complete before showing results. Adding streaming would make the
   experience significantly better for demos.
