# Project 04 — Production Incident RAG Assistant

A Retrieval-Augmented Generation (RAG) application designed to help software engineers investigate production incidents by retrieving relevant evidence from historical incident reports and operational runbooks.

The project explores how an LLM can answer technical questions using a searchable knowledge base instead of relying solely on its pretrained knowledge.

**Status:** In progress — implementation will be developed incrementally.

## Problem Statement

During a production incident, engineers often need to search previous incident reports, logs and troubleshooting guides to identify potential causes and appropriate recovery steps. Manually searching multiple documents can be time-consuming.

The goal is to build an assistant that retrieves relevant passages, generates grounded answers and provides traceable source citations. Historical findings should be distinguished from investigation hypotheses and recommendations.

## Learning Objectives

- Load PDFs and extract text with page-level metadata.
- Split documents into chunks with configurable size and overlap.
- Generate text embeddings using Sentence Transformers.
- Store and retrieve embeddings using persistent ChromaDB.
- Implement semantic search and top-k retrieval.
- Construct grounded prompts and generate answers using an LLM.
- Cite incident IDs, source filenames and PDF page numbers.
- Handle questions with insufficient supporting evidence.
- Prevent duplicate ingestion and evaluate retrieval quality.

## Knowledge Base

The project uses [Production_Incident_Knowledge_Base.pdf](data/Production_Incident_Knowledge_Base.pdf), an eight-page synthetic training corpus describing a fictional online retailer, Northbridge Commerce.

| PDF page | ID | Topic |
|---|---|---|
| 1 | KB-001 | Microservices architecture and corpus guide |
| 2 | RB-101 | HTTP 5xx and ingress triage |
| 3 | INC-201 | Intermittent ingress 503 |
| 4 | INC-202 | Payment provider timeout |
| 5 | INC-203 | PostgreSQL connection pool saturation |
| 6 | INC-204 | Kafka lag and poison message |
| 7 | INC-205 | Deployment-related memory exhaustion |
| 8 | RB-102 | Incident response and recovery |

The corpus covers REST APIs, ingress routing, Kubernetes, PostgreSQL, Kafka, monitoring, logs, root-cause analysis and incident communication.

All incidents, measurements and logs are fictional. No confidential workplace data is used.

## Proposed Architecture

### Document ingestion

```mermaid
flowchart TD
    A[Incident reports and runbooks - PDF] --> B[PDF loader]
    B --> C[Text splitting and metadata]
    C --> D[Sentence Transformers]
    D --> E[(Persistent ChromaDB)]
```

### Question answering

```mermaid
flowchart TD
    Q[User question] --> E[Query embedding]
    E --> S[Semantic similarity search]
    DB[(ChromaDB)] --> S
    S --> R[Top-k relevant chunks]
    R --> P[Grounded prompt]
    Q --> P
    P --> L[Groq LLM]
    L --> A[Answer with source citations]
```

Document embeddings are generated during ingestion and reused during retrieval. The same embedding model is used to encode documents and queries.

## Planned Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Dependency management | uv |
| PDF processing | PyPDF, LangChain document loaders |
| Text splitting | RecursiveCharacterTextSplitter |
| Embeddings | Sentence Transformers — `all-MiniLM-L6-v2` (384 dimensions) |
| Vector database | ChromaDB |
| LLM provider | Groq |
| LLM | `openai/gpt-oss-20b` |
| LLM integration | OpenAI-compatible Python SDK |
| RAG orchestration | LangChain / LCEL |
| Testing and evaluation | pytest, labelled evaluation questions |

## Planned Project Structure

```text
rag/
├── data/
│   └── Production_Incident_Knowledge_Base.pdf
├── ingestion.py
├── retrieval.py
└── README.md
```

The shared `.env`, `pyproject.toml` and `uv.lock` files are maintained at the repository root. Additional modules and tests will be introduced as the project evolves.

## Getting Started

These instructions describe the intended local setup. The ingestion and retrieval commands will become available as their scripts are implemented.

### 1. Clone and install dependencies

```bash
git clone https://github.com/HarishKumark/ai_project.git
cd ai_project
uv sync --locked
```

Python, Git and uv are required. If starting the RAG implementation and its dependencies are not yet declared, add them from the repository root:

```bash
uv add langchain langchain-community langchain-text-splitters langchain-chroma langchain-huggingface pypdf sentence-transformers openai python-dotenv
```

The embedding model may need to download its files on first use.

### 2. Configure environment variables

Create or update the existing `.env` file at the repository root:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Obtain an API key from the [Groq Console](https://console.groq.com/keys). Never commit or log API keys.

### 3. Ingest documents (planned)

Place the synthetic PDF in `rag/data/`, then run the ingestion script once implemented:

```bash
uv run python rag/ingestion.py
```

Expected behaviour: load eight pages, split the content, generate embeddings and persist chunks with their source metadata in ChromaDB.

### 4. Ask questions (planned)

```bash
uv run python rag/retrieval.py
```

Expected behaviour: accept a question, retrieve relevant chunks, construct a grounded prompt and return an answer with citations.

## Example Interaction

**Question:** Why did order-api return intermittent HTTP 503 errors?

**Illustrative expected answer:**

A deployment changed the readiness endpoint to `/health/startup`, but the configured readiness probe still targeted `/health/ready`. Only one of four desired replicas was ready during the rollout. Gateway logs showed `UH` (no healthy upstream), and the sampled failed requests did not reach order-api. The team paused the rollout and restored the previous deployment.

**Source:** INC-201 — Production_Incident_Knowledge_Base.pdf, page 3.

This example is derived from the supplied PDF; it is not a measured output from the application.

## Evaluation Questions

| Question | Expected evidence |
|---|---|
| Why did order-api return intermittent 503 errors? | INC-201, page 3 |
| What was the configured payment provider timeout? | INC-202, page 4 (2 seconds) |
| Why was the PostgreSQL connection pool saturated? | INC-203, page 5 (inefficient query without a suitable composite index) |
| What caused the Kafka consumer lag? | INC-204, page 6 (incompatible event schema and repeated retries) |
| Why was catalog-api repeatedly restarted? | INC-205, page 7 (unbounded cache growth and OOMKilled) |
| How should HTTP 5xx errors be investigated? | RB-101, page 2 |
| How often should SEV-2 stakeholder updates be sent? | RB-102, page 8 (every 30 minutes while impact continues) |
| How did the two HTTP 503 incidents differ? | INC-201 and INC-202, pages 3–4 |
| What is the company's annual leave policy? | Insufficient evidence — the corpus does not cover HR policies |

Planned evaluation metrics include Recall@k for labelled relevant sources, citation accuracy, answer correctness, groundedness, out-of-scope handling and response latency. No evaluation results have been measured yet.

## Implementation Roadmap

- [ ] PDF loading and page metadata extraction
- [ ] Document chunking and overlap
- [ ] Local embedding generation
- [ ] Persistent ChromaDB storage
- [ ] Semantic similarity search and top-k retrieval
- [ ] Grounded prompt and Groq integration
- [ ] Source citations and insufficient-context handling
- [ ] Idempotent ingestion and metadata filtering
- [ ] Relevance thresholds and retrieval evaluation
- [ ] Hybrid search and reranking experiments
- [ ] Automated tests and error handling

## Security and Limitations

- The knowledge base is synthetic and intended only for learning.
- This assistant is not connected to live monitoring, logs or production infrastructure.
- It should not execute recovery actions or present historical incidents as proof of a current root cause.
- An LLM can generate unsupported claims even when given retrieved context; citations and answers require validation.
- When evidence is insufficient, the assistant should explicitly say so rather than invent an answer.
- Keep credentials, local virtual environments and generated vector databases out of Git.

## Related Projects

- [AI Engineering Projects](../README.md) — the parent repository and ten-project learning roadmap.
- [Java Interview RAG Assistant](https://github.com/HarishKumark/Java-Interview-RAG-Assistant) — a separate local RAG practice project.

