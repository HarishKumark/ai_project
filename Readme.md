# AI Engineering Projects

A collection of 10 hands-on Python projects progressing from Large Language Model (LLM) fundamentals to Retrieval-Augmented Generation (RAG), stateful agent workflows and multi-agent systems.

The goal is to build practical AI engineering skills through implementation, experimentation, evaluation and software engineering best practices.

## Project Roadmap

| # | Project | Key concepts | Status |
|---|---|---|---|
| 01 | [Chatbot](chat_bot/) | Streaming, tokens, context management | In progress |
| 02 | [Classifier](sentiment_analysis/) | Sentiment analysis, zero-shot classification, NLI | In progress |
| 03 | Embeddings | Vector representations, cosine similarity, semantic search | Planned |
| 04 | RAG | PDF processing, chunking, ChromaDB, source citations | Planned |
| 05 | Agent | LangChain, tool calling, Tavily | Planned |
| 06 | Structured Output | Pydantic, JSON Schema, data extraction | Planned |
| 07 | Memory | Checkpointers, PostgreSQL, conversation threads | Planned |
| 08 | Middleware | Agent behaviour, conversation summarisation | Planned |
| 09 | LangGraph | Stateful graphs, iterative refinement | Planned |
| 10 | Multi-Agent | Supervisor pattern, specialist agents | Planned |

## 01 — Chatbot

Build a streaming chatbot from scratch using the Groq API and the OpenAI-compatible Python SDK.

- LLM integration, message roles and streaming responses
- Tokens, tokenisers and context windows
- Conversation history and summarisation
- Token budgets and cost estimation

**Technologies:** Python, Groq, OpenAI SDK, tiktoken.

## 02 — Classifier

Build an LLM-powered sentiment classifier, with a bonus local zero-shot classification experiment using Natural Language Inference (NLI) models.

- Sentiment analysis, zero-shot and few-shot prompting
- Positive, negative, neutral and mixed sentiment experiments
- Local inference using Hugging Face Transformers
- Classification accuracy and model comparison

**Technologies:** Groq, OpenAI SDK, GPT-OSS-20B, Hugging Face Transformers, PyTorch.

## 03 — Embeddings

Convert text into vectors, measure semantic similarity and build semantic search.

- Sentence embeddings and vector dimensions
- Cosine similarity and top-k retrieval
- Semantic search and embedding model comparison

**Planned technologies:** Sentence Transformers, NumPy.

## 04 — RAG

Build an assistant that answers questions about PDF documents using retrieved evidence.

- PDF loading, chunking and overlap
- Embeddings and persistent Chroma vector storage
- Similarity search and metadata
- Grounded prompting, source citations and retrieval evaluation

**Planned technologies:** LangChain, ChromaDB, Sentence Transformers, PDF loaders.

## 05 — Agent

Build AI agents that use external tools to retrieve information and perform tasks.

- Agent reasoning and tool selection
- Tool calling and execution
- Tavily web search and custom Python tools
- Agent loops and error handling

**Planned technologies:** LangChain, Tavily, LLM APIs.

## 06 — Structured Output

Extract machine-readable information from unstructured text into validated data models.

- Pydantic models and JSON Schema
- Nested structured responses
- Information extraction and output validation
- Handling malformed responses and parsing errors

**Planned technologies:** Pydantic, LangChain, LLM structured output APIs.

## 07 — Memory

Build agents with persistent conversation state and explore long-term memory.

- Short-term conversation state and long-term memory
- PostgreSQL-backed checkpointers and persistent state
- Thread identifiers and conversation isolation
- State recovery across sessions

**Planned technologies:** LangChain, LangGraph, PostgreSQL.

## 08 — Middleware

Control agent behaviour through middleware and manage growing conversation contexts.

- Agent lifecycle and middleware hooks
- Automatic conversation summarisation
- Context management and token optimisation
- Custom middleware and observability

**Planned technologies:** LangChain, Python.

## 09 — LangGraph

Design stateful workflows as graphs, including a write → review → revise loop that iteratively improves an answer.

- State, nodes, edges and conditional routing
- Cyclic workflows and reflection
- Iterative revision and termination conditions

**Planned technologies:** LangGraph, LangChain, Pydantic.

## 10 — Multi-Agent

Build a team of specialist agents coordinated by a supervisor.

- Supervisor pattern and task delegation
- Specialist agents and routing
- Agent communication and result aggregation
- Multi-agent evaluation

**Planned technologies:** LangGraph, LangChain, Python.

## Technology Stack

The following stack includes technologies already used in the initial projects and those planned for later stages.

| Category | Technologies |
|---|---|
| Programming | Python |
| Dependency management | uv |
| LLM inference and integration | Groq, OpenAI SDK |
| Tokenisation | tiktoken |
| Local NLP | Hugging Face Transformers, PyTorch |
| Embeddings | Sentence Transformers, NumPy |
| Vector database | ChromaDB |
| Agent frameworks | LangChain, LangGraph |
| Data validation | Pydantic, JSON Schema |
| Persistent state | PostgreSQL |
| Web search | Tavily |
| Testing | pytest (planned) |

## Getting Started

### Prerequisites

- Git
- Python compatible with the version declared in `pyproject.toml`
- [uv](https://docs.astral.sh/uv/)
- A [Groq API key](https://console.groq.com/keys) for the API-based projects

### 1. Clone the repository

```bash
git clone https://github.com/HarishKumark/ai_project.git
cd ai_project
```

### 2. Install uv (if needed)

```bash
python -m pip install uv
```

### 3. Install project dependencies

```bash
uv sync --locked
```

uv creates and manages the project's `.venv` environment automatically. No manual activation is required when using `uv run`.

### 4. Configure credentials

Create a `.env` file in the repository root:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Future projects may require additional credentials and service configuration. Never commit or print real API keys.

### 5. Run the applications

**Chatbot**

```bash
uv run python chat_bot/chat_bot.py
```

**Sentiment analysis**

```bash
uv run python sentiment_analysis/sentiment_analysis.py
```

Further instructions will be added as new projects are implemented. Local model projects may require additional dependencies and model downloads.

## Planned Repository Structure

```text
ai_project/
├── chat_bot/
├── sentiment_analysis/
├── embeddings/           # planned
├── rag/                  # planned
├── agent/                # planned
├── structured_output/    # planned
├── memory/               # planned
├── middleware/           # planned
├── langgraph/            # planned
├── multi_agent/          # planned
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Dependency Management

| Command | Purpose |
|---|---|
| `uv sync --locked` | Install locked dependencies |
| `uv add package_name` | Add a project dependency |
| `uv remove package_name` | Remove a project dependency |
| `uv pip list` | List installed packages |
| `uv tree` | Display the dependency tree |
| `uv run python script.py` | Run a Python application |

Commit `pyproject.toml` and `uv.lock` to Git. Keep `.venv/` and `.env` out of version control.

## Engineering and Evaluation Goals

As the projects evolve, the aim is to introduce modular code, type hints, secure credential management, error handling, automated testing and reproducible experiments. Where applicable, evaluation will cover classification accuracy, retrieval quality, groundedness, response latency and token usage.

## Related Project

[Java Interview RAG Assistant](https://github.com/HarishKumark/Java-Interview-RAG-Assistant) — a separate local RAG application for Java and backend engineering interview preparation using LangChain, Ollama, ChromaDB and LCEL.

## Resources

- [Python](https://docs.python.org/3/)
- [uv](https://docs.astral.sh/uv/)
- [Groq](https://console.groq.com/docs)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/)
- [Sentence Transformers](https://sbert.net/)
- [ChromaDB](https://docs.trychroma.com/)
- [LangChain and LangGraph](https://docs.langchain.com/)
- [Pydantic](https://docs.pydantic.dev/)
- [Tavily](https://docs.tavily.com/)

## Author

[HarishKumark](https://github.com/HarishKumark) — Software engineer developing practical expertise in Applied AI Engineering, Generative AI and intelligent backend systems.

---

This repository is under active development. Implementations, documentation and evaluation results will be added progressively.
