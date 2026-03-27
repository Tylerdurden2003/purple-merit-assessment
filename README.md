# ShopMart AI Support Resolution Agent

> Multi-agent RAG system that resolves e-commerce support tickets using
> policy documents — with zero hallucination controls and full citation
> grounding. Built for the Purple Merit AI/ML Engineer Intern Assessment.

## Architecture

```
Ticket + Order JSON
      │
      ▼
Triage Agent → Policy Retriever Agent → Resolution Writer → Compliance Agent
                      ↑
               ChromaDB (96 chunks)
               all-MiniLM-L6-v2 embeddings
```

**4 agents, sequential CrewAI pipeline. Compliance agent blocks any
response with unsupported claims or missing citations.**

## Tech Stack

- **Agent framework** — CrewAI
- **LLM** — Groq API (llama-3.1-8b-instant, temperature=0)
- **Vector store** — ChromaDB (PersistentClient)
- **Embeddings** — sentence-transformers/all-MiniLM-L6-v2
- **UI** — Streamlit
- **Language** — Python 3.11

## Setup

```bash
git clone https://github.com/Tylerdurden2003/purple-merit-assessment
cd purple-merit-assessment
pip install -r requirements.txt
```

Create `.env`:

```
GROQ_API_KEY=your_key_here
```

Build the vector index:

```bash
python ingest.py
```

Run the Streamlit UI:

```bash
streamlit run app.py
```

Run the evaluation:

```bash
python evaluate.py
```

## Project Structure

```
purple-merit-assessment/
├── policies.py          # 12 synthetic policy documents
├── ingest.py            # ChromaDB ingestion pipeline
├── agents.py            # 4-agent CrewAI system
├── evaluate.py          # 20-ticket evaluation runner
├── app.py               # Streamlit UI
├── eval_results.json    # Raw evaluation results
├── eval_report.json     # Evaluation summary
├── writeup.md           # Full write-up
└── requirements.txt
```

## Evaluation Results

| Metric                   | Score |
| ------------------------ | ----- |
| Total tickets run        | 20    |
| Errors                   | 0     |
| Citation coverage        | 70%   |
| Abstention accuracy      | 66.7% |
| Compliance approval rate | 20%   |
| Conflict escalation rate | 66.7% |

## Key Design Decisions

**Chunk size 80 words / 15 overlap** — started with 300, reduced after
finding citations were pulling the wrong policy section. Smaller chunks
map cleanly to individual policy clauses.

**k=5 retrieval** — needed for multi-hop queries where EU regional
policy AND hygiene policy both need to be surfaced simultaneously.

**Compliance agent as hard gate** — 20% approval rate is intentional.
The agent blocks incomplete responses rather than letting potentially
wrong policy reach customers. Blocked responses are flagged for human
review.

**temperature=0** — policy answers must be deterministic. Same ticket
should always produce the same response.
