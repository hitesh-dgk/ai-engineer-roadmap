# AI engineer (Gen AI) skills map

What an AI engineer is expected to know, in ten core skill areas grouped into three layers (**Foundation**, **Build** and **Production**), plus two areas that job posts ask for alongside them: **cloud** and **career**. An AI engineer builds products on top of models. They rarely train models from scratch, but they need enough of the theory to choose, adapt, debug and measure them.

Score yourself on Day 1 and again on Day 60: **0** never touched it, **1** read about it, **2** built something small, **3** shipped or could explain it in an interview.

The **Days** column shows where the [study plan](AI_Engineer_Study_Plan.md) covers each skill. **MP** marks a mini project. **FDE** means the FDE roadmap goes deeper on it.

## Coverage at a glance

| Layer | # | Skill area | Main days |
| --- | --- | --- | --- |
| Foundation | 1 | Python and software basics | Every day (capstone), 10, 46 (MP7), 54 |
| Foundation | 2 | LLM fundamentals | 1 to 5, 7, 8 |
| Foundation | 3 | Context engineering | 6, 16, 17, 28 |
| Build | 4 | RAG | 9 (MP1), 11 to 19 |
| Build | 5 | AI agents and tools | 21 to 31, 36 to 37 (MP4) |
| Build | 6 | Evals and observability | 18, 32 to 34, 55, FDE |
| Production | 7 | Deployment and LLMOps | 39, 40, 51, 54, 55 |
| Production | 8 | Guardrails and security | 35, 37, 56 |
| Production | 9 | Fine-tuning | 41 to 43 |
| Production | 10 | System design and product sense | 8, 53, 57, 59 |
| Beyond | 11 | Cloud | 47 to 50, 54 |
| Beyond | 12 | Career and communication | 10, 20, 31, 38, 45, 52, 57 to 60 |

---

## Foundation

### 1. Python and software basics

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| Python for AI work | Typed Python 3.12, `uv`, async I/O, Pydantic | 1, 7 | | |
| APIs and services | FastAPI, streaming (SSE), background jobs | 10, 17 | | |
| Data and SQL | Postgres schemas, JSONB, indexes, `EXPLAIN ANALYZE` | 10, 14, 36 | | |
| TypeScript for AI | Streaming UI, tool calls and structured output in the JS stack | 46 | | |
| Engineering practice | Tests, Docker, CI, clear READMEs | 51, 54 | | |

Your 12+ years in Python, PostgreSQL, React and Node already cover most of this. The plan uses the capstone and mini projects to keep these skills sharp rather than teaching them.

### 2. LLM fundamentals

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| The AI landscape | Place ML, deep learning, NLP, generative and agentic AI; know when classical ML beats an LLM | 1, 4 | | |
| How LLMs work | Explain tokens, embeddings, attention, pre-training and instruction tuning in plain words | 1 to 3 | | |
| Sampling and limits | Know what temperature, top-p, top-k, max tokens and context limits do to output | 2 | | |
| Embeddings and similarity | Pick an embedding model and a distance metric, and explain why | 3, 9, 14 | | |
| Prompt engineering | Role, instructions, examples, delimiters, step-by-step reasoning, tested against a dataset | 5 | | |
| Structured outputs | Schema-validated JSON with retries | 7, 25 | | |
| Model selection | Choose small or large, local or hosted, with or without extended reasoning, from your own measurements | 8, 49 | | |

### 3. Context engineering

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| Context window as a budget | Decide what goes in, in what order, and what stays out | 6 | | |
| Long-context behaviour | Know where models lose facts ("lost in the middle") and how ordering helps | 6 | | |
| Retrieval as context | Feed only the most relevant, well-labelled chunks | 15 to 17 | | |
| Agent memory | Short-term threads and long-term stores, with summarisation under a budget | 28 | | |
| Context for agents | Keep tool results small, load data just in time, and give tools clear descriptions | 21 to 24 | | |

## Build

### 4. RAG

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| Document parsing | Turn PDFs, including tables and scans, into clean text with structure (Docling, PyMuPDF) | 11 | | |
| RAG from scratch | Build every step without a framework, then see what LangChain hides | 12 | | |
| Chunking | Choose a strategy and measure it | 13 | | |
| Vector databases | pgvector with HNSW, and Qdrant; know the others (Chroma, Pinecone, Weaviate) | 9, 14 | | |
| Hybrid search and reranking | Keyword + vector with RRF, then a cross-encoder | 15 | | |
| Advanced retrieval | Contextual chunks, query rewriting, HyDE, metadata filters, parent-child retrieval | 16 | | |
| Grounding and citations | Answers tied to sources; refuse when the sources don't say | 17 | | |
| Multimodal RAG | Retrieve and answer from tables, figures and scanned pages | 19 | | |

### 5. AI agents and tools

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| Tool calling | Write the ReAct-style tool loop by hand | 21 | | |
| MCP | Build MCP servers and a minimal client; publish one | 22, 23 | | |
| Claude Agent SDK | Build an agent in code over your own tools | 24 | | |
| LangChain and LangGraph | State, nodes, conditional routing, checkpointers; know when a framework helps and when it's overhead | 26, 27, FDE | | |
| Structured extraction | Schema-driven extraction with source links | 25 | | |
| Human in the loop | Pause a workflow for a person to approve or correct low-confidence output | 27, 30 | | |
| Memory | Persist threads and long-term preferences | 28 | | |
| Multi-agent systems | Supervisor and handoff patterns, and their cost against a single agent | 29, 30 | | |
| Agents over data | Text-to-SQL with read-only access and self-correction | 36, 37 | | |

### 6. Evals and observability

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| Golden sets and retrieval metrics | Hit rate@k and MRR on a labelled set | 18 | | |
| Answer quality evals | Faithfulness and correctness with an LLM judge, plus reading failures by hand | 32, FDE | | |
| Agent evals | Task success, tool-call accuracy, steps, cost and consistency | 33 | | |
| Tracing | Prompt, chunks, tool calls, tokens and latency per request (LangSmith, Langfuse or Phoenix) | 26, 34 | | |
| Online evaluation | User feedback, review queues, A/B tests | 55 | | |

## Production

### 7. Deployment and LLMOps

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| Cost and latency | Semantic caching, model cascading, batching, with numbers | 39, FDE | | |
| Rate limiting | Per-user limits with clear errors | 39 | | |
| Local inference and serving | Ollama, GGUF quantization, vLLM and why it handles concurrency better | 1, 40 | | |
| LLMOps pipelines | Versioned prompts, eval-gated CI, prompt version in every trace | 51 | | |
| Monitoring and alerts | Error rate, latency and cost alerts; feedback loops | 55 | | |

### 8. Guardrails and security

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| Threat model | Know the OWASP Top 10 for LLM applications | 35 | | |
| Prompt injection | Defend against direct and indirect (in-document, in-data) injection | 35, 37 | | |
| Input and output guardrails | Safety classifiers, schema checks, citation checks, PII masking | 35 | | |
| Tool permissions | Allow-lists, read-only access, call limits | 35, 37 | | |
| Red-teaming | A repeatable attack suite that runs in CI | 35, 51 | | |
| Privacy and compliance | Data retention and deletion, EU AI Act, India's DPDP Act, model licences | 56 | | |

### 9. Fine-tuning

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| Hugging Face | Find, load and run models with `transformers` | 41 | | |
| LoRA and QLoRA | Fine-tune a small model on your own data | 41 | | |
| Synthetic data and distillation | Generate, filter and de-duplicate training and eval data | 42 | | |
| Preference tuning | Know what DPO is and when it helps | 42 | | |
| Prompt optimisation | Let DSPy tune prompts against a metric | 43 | | |
| When to fine-tune | Compare fine-tuning with prompting and RAG, with numbers | 41 | | |

### 10. System design and product sense

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| Problem framing | Turn a vague ask into a measurable AI feature with success metrics | 53 | | |
| AI system design | Ingestion, retrieval, routing, caching, fallbacks and guardrails at scale | 53, 59 | | |
| Cost estimation | Back-of-the-envelope cost per 1,000 requests | 53 | | |
| Self-host vs API | Weigh cost, latency, privacy, quality and operations | 40, 49, 53 | | |
| UX for AI | Show uncertainty, stream responses, let users correct the AI, voice interfaces | 17, 44, 53 | | |

## Beyond the ten

### 11. Cloud

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| Cloud fundamentals | Subscriptions, resource groups, regions, storage, IAM and managed identities, scripted | 47 | | |
| Deployment services | Container Apps, Functions, App Service (or App Runner, Lambda) and when to use each | 48, 54 | | |
| Hosted models and agents | Azure AI Foundry or Amazon Bedrock and AgentCore | 49 | | |
| Kubernetes | Deploy, health-check and autoscale an AI service on AKS or EKS | 50 | | |
| ML pipelines | Know what Azure ML or SageMaker pipelines do | 51 | | |

### 12. Career and communication

| Skill | What "good" looks like | Days | Day 1 | Day 60 |
| --- | --- | --- | --- | --- |
| Public presence | An up-to-date profile and four public posts | 10, 20, 31, 38, 57 | | |
| Teaching | Explain a technical topic to non-experts in writing | 38 | | |
| Open source | An issue comment and a pull request in a library you used | 45, 52 | | |
| Portfolio and resume | Results-first bullets backed by measured numbers | 58 | | |
| Interviews | AI system design mocks, a timed take-home, and three project stories | 59 | | |
| Demoing | Show the system and its limits in 3 minutes | 57 | | |
