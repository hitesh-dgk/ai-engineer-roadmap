# AI engineer (Gen AI) skills map

What an AI engineer is expected to know, in ten skill areas grouped into three layers: **Foundation**, **Build** and **Production**. An AI engineer builds products on top of models. They rarely train models from scratch, but they need enough of the theory to choose, adapt, debug and measure them.

Score yourself on Day 1 and again on Day 30: **0** never touched it, **1** read about it, **2** built something small, **3** shipped or could explain it in an interview.

The **Days** column shows where the 30-day plan covers each skill. **FDE** means the FDE roadmap goes deeper on it.

## Coverage at a glance

| Layer | # | Skill area | Main days |
| --- | --- | --- | --- |
| Foundation | 1 | Python and software basics | Every day (capstone), 7, 28 |
| Foundation | 2 | LLM fundamentals | 1 to 4, 6 |
| Foundation | 3 | Context engineering | 5, 13, 17 |
| Build | 4 | RAG | 8 to 14 |
| Build | 5 | AI agents and tools | 15 to 20, FDE |
| Build | 6 | Evals and observability | 14, 22, 23, FDE |
| Production | 7 | Deployment and LLMOps | 25, 28 |
| Production | 8 | Guardrails and security | 24 |
| Production | 9 | Fine-tuning | 26 |
| Production | 10 | System design and product sense | 27, 29 |

---

## Foundation

### 1. Python and software basics

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Python for AI work | Typed Python 3.12, `uv`, async I/O, Pydantic | 1, 6 | | |
| APIs and services | FastAPI, streaming (SSE), background jobs | 7, 13 | | |
| Data and SQL | Postgres schemas, JSONB, indexes, `EXPLAIN ANALYZE` | 7, 11 | | |
| Engineering practice | Tests, Docker, CI, clear READMEs | 28 | | |

Your 12+ years in Python, PostgreSQL, React and Node already cover most of this. The plan uses the capstone to keep these skills sharp rather than teaching them.

### 2. LLM fundamentals

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| How LLMs work | Explain tokens, embeddings, attention, pre-training and instruction tuning in plain words | 1 to 3 | | |
| Sampling and limits | Know what temperature, top-p, max tokens and context limits do to output | 2 | | |
| Embeddings and similarity | Pick an embedding model and a distance metric, and explain why | 3, 11 | | |
| Prompt engineering | Role, instructions, examples, delimiters, step-by-step reasoning, tested against a dataset | 4 | | |
| Structured outputs | Schema-validated JSON with retries | 6, 18 | | |
| Model landscape | Compare closed models (Claude, GPT, Gemini) and open models (Llama, Qwen, Mistral, Gemma) on quality, cost, latency and licence | 1, 26 | | |

### 3. Context engineering

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Context window as a budget | Decide what goes in, in what order, and what stays out | 5 | | |
| Long-context behaviour | Know where models lose facts ("lost in the middle") and how ordering helps | 5 | | |
| Conversation memory | Trim, summarise or compact history without losing what matters | 5, 17 | | |
| Retrieval as context | Feed only the most relevant, well-labelled chunks | 12, 13 | | |
| Context for agents | Keep tool results small, load data just in time, and give tools clear descriptions | 15 to 17 | | |

## Build

### 4. RAG

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Document parsing | Turn PDFs, including tables and scans, into clean text with structure | 8, 20 | | |
| RAG from scratch | Build every step without a framework | 9 | | |
| Chunking | Choose a strategy and measure it | 10 | | |
| Vector databases | pgvector with HNSW; know the alternatives (Qdrant, Pinecone, Weaviate) | 11 | | |
| Hybrid search and reranking | Keyword + vector with RRF, then a cross-encoder | 12 | | |
| Grounding and citations | Answers tied to sources; refuse when the sources don't say | 13 | | |

### 5. AI agents and tools

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Tool calling | Write the tool loop by hand | 15 | | |
| MCP | Build and connect an MCP server | 16 | | |
| Agent frameworks | Claude Agent SDK; know when LangGraph or similar helps and when it's overhead | 17, FDE | | |
| Structured extraction | Schema-driven extraction with source links | 18 | | |
| Workflow vs agent | Pick the simplest pattern that works | 19, FDE | | |
| Multimodal | Use vision models on scans, diagrams and photos | 20 | | |

### 6. Evals and observability

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Golden sets and retrieval metrics | Hit rate@k and MRR on a labelled set | 14 | | |
| Answer quality evals | Faithfulness and correctness with an LLM judge, plus reading failures by hand | 22, FDE | | |
| Tracing | See prompt, chunks, tool calls, tokens and latency per request | 23 | | |
| Eval gates in CI | A smoke eval that blocks a bad change | 28 | | |

## Production

### 7. Deployment and LLMOps

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Local inference | Run and size models with Ollama; understand GGUF and quantization | 1, 25 | | |
| Cost and latency | Caching, batching, model routing, quantization, with numbers | 25, FDE | | |
| Serving | Know what vLLM and similar servers give you over Ollama | 25 | | |
| Shipping | Containers, CI, config and secrets, one-command setup | 28 | | |

### 8. Guardrails and security

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Threat model | Know the OWASP Top 10 for LLM applications | 24 | | |
| Prompt injection | Defend against direct and indirect (in-document) injection | 24 | | |
| Input and output guardrails | Safety classifiers, schema checks, citation checks, PII masking | 24 | | |
| Tool permissions | Allow-lists, read-only access, call limits | 24 | | |
| Red-teaming | A repeatable attack suite that runs in CI | 24, 28 | | |

### 9. Fine-tuning

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Hugging Face | Find, load and run models with `transformers` | 26 | | |
| LoRA and QLoRA | Fine-tune a small model on your own data | 26 | | |
| When to fine-tune | Compare fine-tuning with prompting and RAG, with numbers | 26 | | |

### 10. System design and product sense

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Problem framing | Turn a vague ask into a measurable AI feature with success metrics | 27 | | |
| AI system design | Ingestion, retrieval, routing, caching, fallbacks and guardrails at scale | 27 | | |
| Cost estimation | Back-of-the-envelope cost per 1,000 requests | 27 | | |
| Self-host vs API | Weigh cost, latency, privacy, quality and operations | 27 | | |
| UX for AI | Show uncertainty and let users correct the AI | 13, 27 | | |
| Communication | Explain the system and its limits in a case study and a 3-minute demo | 29 | | |
