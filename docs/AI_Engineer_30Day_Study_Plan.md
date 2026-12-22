# 30-day AI engineer study plan

A learn-and-do plan for a senior full-stack engineer (Python, JavaScript, PostgreSQL, React, Node) moving into AI engineering. It runs alongside the 30-day Forward Deployed Engineer (FDE) roadmap, so it keeps agents and evals light and spends most of its time on the parts of the ecosystem the FDE plan does not cover: how models work, context engineering, local and open models, RAG, MCP, guardrails and security, LLMOps, fine-tuning, and AI system design.

It is organised around the ten skill areas in the [skills map](AI_Engineer_Skills_Map.md): **Foundation** (Python and software basics, LLM fundamentals, context engineering), **Build** (RAG, agents and tools, evals and observability) and **Production** (deployment and LLMOps, guardrails and security, fine-tuning, system design and product sense).

## How each day works

Every day has four parts. Plan on 1.5 to 2 focused hours.

| Part | What it means |
| --- | --- |
| **Goal** | The one thing you should understand or have built by the end of the day |
| **Learn** | Read or watch these first, about 30 to 45 minutes |
| **Do** | The hands-on task. Lab work goes in `labs/NN-name/`, capstone work in `capstone/` |
| **Done when** | A check you can verify. If it isn't true, the day isn't finished |

After each day, copy [notes/TEMPLATE.md](../notes/TEMPLATE.md) to `notes/day-NN.md`, fill it in, and tick the day in [PROGRESS.md](../PROGRESS.md).

Days 7, 14, 21 and 30 are checkpoints: catch up, write the weekly summary, and tag the capstone (`week-1`, `week-2`, ...).

## Model setup

| Use | Model | Cost |
| --- | --- | --- |
| Chat, RAG answers, extraction | A local instruct model through [Ollama](https://ollama.com) (pick the size your machine can run: 3B to 8B on a laptop, larger with a GPU) | Free |
| Embeddings | `nomic-embed-text` or `bge-m3` through Ollama | Free |
| Reranking | A `bge-reranker` cross-encoder through [sentence-transformers](https://sbert.net) | Free |
| Agents, comparisons, the "strong model" baseline | Claude through the [Claude Agent SDK](https://docs.claude.com/en/docs/agent-sdk/overview) or `claude -p`, signed in with your Claude plan | Counts against your plan limits |

The plain Claude Messages API needs an API key, which is billed separately (Max, Ultra and Team plans include monthly API credits). The plan never requires it: wherever it says "Claude", the Agent SDK or `claude -p` works.

## The capstone: document intelligence platform

One project grows across all four weeks. Full spec in [capstone/README.md](../capstone/README.md).

Upload PDFs, then ask questions and get grounded answers with page citations, extract structured data into Postgres, run agent workflows across documents, and measure quality with evals.

**Stack:** Python 3.12 + FastAPI, PostgreSQL 16 + pgvector, React (Vite + TypeScript), Ollama, Docker Compose.

## The four phases

| Phase | Days | Goal | Capstone milestone |
| --- | --- | --- | --- |
| Week 1 | 1 to 7 | Understand how LLMs work, engineer prompts and context, and get reliable structured output | Running skeleton: upload and list PDFs |
| Week 2 | 8 to 14 | Parse PDFs, build retrieval that finds the right passage, and answers that cite it | Grounded Q&A with page citations |
| Week 3 | 15 to 21 | Give models tools: MCP, the Agent SDK, LangGraph with a human in the loop, structured extraction and multimodal RAG | Extraction with human review, MCP server, LangGraph workflow |
| Final week | 22 to 30 | Make it measurable, observable and secure, cut cost, fine-tune, design it for scale, then ship it to the cloud | v1.0 deployed, with evals, red-team suite, tracing, CI, system design and case study |

---

## Week 1: LLM foundations, local first

### Day 1: The AI ecosystem map and your local setup

- **Goal:** Know the main layers of the AI stack and have a local model answering you.
- **Learn:**
  - Andrej Karpathy, [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (1 hour)
  - Skim [docs/AI_Engineer_Skills_Map.md](AI_Engineer_Skills_Map.md)
- **Do:**
  - Install Ollama, [uv](https://docs.astral.sh/uv/) and Docker. Pull one chat model and one embedding model.
  - `labs/01-hello-llm`: call the model three ways: `curl` against the Ollama REST API, the `ollama` Python client, and the OpenAI-compatible endpoint with the `openai` SDK.
  - In `notes/day-01.md`, draw your own ecosystem map: model providers, open models, inference servers, frameworks, vector stores, eval and observability tools.
- **Done when:** One script prints a model reply plus tokens per second and total tokens.

### Day 2: Tokens, context windows and sampling

- **Goal:** Explain what a token is, why context windows matter, and what temperature, top-p and top-k change.
- **Learn:** Andrej Karpathy, [Let's build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE) (watch the first 45 minutes)
- **Do:** `labs/02-tokens-sampling`:
  - Count tokens for the same text in English, Hindi and code. Note the differences.
  - Run the same prompt 5 times at temperature 0, 0.7 and 1.2, then vary top-p and top-k at a fixed temperature. Record how outputs vary.
  - Push a long document past the model's context window (`num_ctx`) and record what breaks.
- **Done when:** A table in your notes shows token counts and variation per temperature.

### Day 3: Transformers and embeddings, the intuition

- **Goal:** Explain attention and embeddings to another engineer in two minutes.
- **Learn:**
  - 3Blue1Brown, [Neural networks series](https://www.3blue1brown.com/topics/neural-networks), the chapters on transformers and attention
  - Jay Alammar, [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- **Do:** `labs/03-embeddings`: embed 50 sentences from 5 topics with the local embedding model, compute cosine similarity, and print each sentence's 3 nearest neighbours. Bonus: a 2D plot with PCA or UMAP.
- **Done when:** Nearest neighbours mostly fall in the same topic, and you can say why some don't.

### Day 4: Prompt engineering that holds up

- **Goal:** Write prompts with a role, clear instructions, examples and delimiters, and know which techniques help which tasks.
- **Learn:** Claude docs, [Prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview) and the pages it links on examples, XML tags and chain of thought
- **Do:** `labs/04-prompting`: take one task (for example, classifying support tickets). Write a zero-shot, a few-shot and a step-by-step version. Run each on 20 inputs with the local model and with Claude (`claude -p`).
- **Done when:** You have accuracy for 3 prompt versions on 2 models, in a table.

### Day 5: Context engineering

- **Goal:** Decide what goes into the context window, in what order, and what stays out, so the model has exactly what it needs and nothing that distracts it.
- **Learn:**
  - Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  - Claude docs, [Long context prompting tips](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/long-context-tips)
- **Do:** `labs/05-context-engineering`:
  - **Position test:** hide one fact (a "needle") at the start, middle and end of a long document and ask for it 5 times at each position, on the local model and on Claude.
  - **Ordering:** put long documents first and the question last, then the reverse. Compare accuracy.
  - **Budget:** write `build_context(system, history, documents, question, max_tokens)` that trims or summarises older chat turns and drops the least relevant documents when over budget.
- **Done when:** A table shows accuracy by needle position and by ordering, and `build_context` never goes over its token budget.

### Day 6: Structured outputs

- **Goal:** Get JSON that always matches a schema, and recover cleanly when it doesn't.
- **Learn:**
  - Ollama, [Structured outputs](https://ollama.com/blog/structured-outputs)
  - [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/)
- **Do:** `labs/06-structured-output`: define a Pydantic model for an invoice or a tower record, extract it from 10 messy text samples, validate it, and retry with the validation error in the prompt when it fails.
- **Done when:** 10 out of 10 samples produce valid objects, with at most one retry each.

### Day 7: Checkpoint, capstone kickoff

- **Goal:** A running skeleton of the capstone, and the week caught up.
- **Learn:** Read [capstone/README.md](../capstone/README.md) end to end. Skim the [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) sections on file uploads.
- **Do:**
  - `docker compose` with Postgres 16 + pgvector.
  - FastAPI service: `POST /documents` (upload a PDF), `GET /documents` (list).
  - React page: upload a file and see the document list.
  - Tables: `documents`, `pages`.
  - Write the week summary. Tag `week-1`.
- **Done when:** You can upload a PDF in the browser and see it in the list after a restart.

---

## Week 2: Retrieval-augmented generation (RAG)

### Day 8: PDF parsing with Docling

- **Goal:** Turn PDFs into clean, structured text with page numbers, headings and tables.
- **Learn:** [Docling docs](https://docling-project.github.io/docling/) (layout analysis, table export, Markdown output); [PyMuPDF](https://pymupdf.readthedocs.io/) basics as the fast, simple baseline.
- **Do:** Parse uploaded PDFs into the `pages` table (page number, text, and tables as Markdown or JSON). Run Docling and PyMuPDF on one table-heavy PDF (a tower survey PDF is ideal) and compare text quality, table fidelity and speed. Keep the winner as the default.
- **Done when:** Every uploaded PDF has one row per page with readable text, tables come through as tables, and your notes have the comparison.

### Day 9: RAG from scratch

- **Goal:** Understand every step of RAG by building it without a framework.
- **Learn:** Anthropic, [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- **Do:** `labs/09-naive-rag`: in under 150 lines and in memory, chunk 3 documents, embed them, retrieve the top 5 chunks for a question, and answer from them.
  - **Bonus (30 minutes):** rebuild the same pipeline with LangChain (`ChatOllama`, `OllamaEmbeddings`, an in-memory vector store) and note what the framework hides from you.
- **Done when:** It answers 5 questions correctly, and you've written down one failure and its cause.

### Day 10: Chunking strategies

- **Goal:** Know how chunk size, overlap and structure change retrieval.
- **Learn:** Re-read the chunking section of the Contextual Retrieval post. Look at how Docling exposes headings and tables.
- **Do:** Capstone ingestion: parse, then chunk, then store in a `chunks` table with page number and section heading. In `labs/10-chunking`, compare fixed 500 tokens, recursive by heading, and one chunk per page on 10 questions.
- **Done when:** You've picked a default strategy and written down why.

### Day 11: Vector search in Postgres

- **Goal:** Store and search embeddings with pgvector the way you'd run it in production.
- **Learn:** [pgvector README](https://github.com/pgvector/pgvector): distance operators, HNSW vs IVFFlat, filtering
- **Do:** Add `embedding vector(N)` to `chunks`, embed on upload, create an HNSW index, and add `GET /search?q=` returning the top k chunks with scores. Run `EXPLAIN ANALYZE` to confirm the index is used.
- **Done when:** Search returns relevant chunks in under 100 ms on your machine.

### Day 12: Hybrid search and reranking

- **Goal:** Combine keyword and vector search so exact terms (IDs, part numbers) are found too, then rerank for precision.
- **Learn:**
  - PostgreSQL docs, [Full text search](https://www.postgresql.org/docs/current/textsearch-intro.html); read about reciprocal rank fusion (RRF)
  - sentence-transformers, [Cross-encoders](https://sbert.net/docs/cross_encoder/usage/usage.html)
- **Do:**
  - Add a `tsvector` column with a GIN index, run both searches, and merge them with RRF in SQL.
  - Take the top 30 merged candidates, rerank with a local `bge-reranker`, keep the top 5.
- **Done when:** A query for an exact identifier finds its chunk where vector-only search missed it, and on your 10 test questions the right chunk is in the top 3 more often than before. Record both numbers.

### Day 13: Grounded answers with citations

- **Goal:** Answers that cite the page they came from and say "I don't know" when the documents don't say.
- **Learn:** Claude docs, [Reduce hallucinations](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- **Do:** `POST /ask`: retrieve, build the prompt with numbered sources, generate with the local model, and stream the answer to React over Server-Sent Events. Show clickable citations that open the page.
- **Done when:** Every claim in an answer has a citation, and an off-topic question gets a refusal.

### Day 14: Checkpoint, measure retrieval

- **Goal:** Numbers, not vibes.
- **Do:** Write a golden set of 20 questions with the expected document and page (`capstone/evals/golden.jsonl`). Script hit rate@5 and MRR for vector, hybrid, and hybrid + rerank. Write the week summary. Tag `week-2`.
  - **Share it:** post a short write-up on LinkedIn or X about what moved your retrieval numbers. Two weeks in is a good time for the first post.
- **Done when:** A table in your notes compares the three setups, and the post is live.

---

## Week 3: Tools, MCP, agents and extraction

Agents get deeper treatment in the FDE roadmap, so this week is about connecting models to tools and data, not repeating that work.

### Day 15: Tool use

- **Goal:** Understand the tool-calling loop: the model asks, your code runs the tool, the result goes back.
- **Learn:** Claude docs, [Tool use overview](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview); Ollama's tool-calling support in its [API docs](https://github.com/ollama/ollama/blob/main/docs/api.md)
- **Do:** `labs/15-tool-use`: a local model with two tools, `search_documents` (calls your capstone API) and `get_page`. Write the loop yourself, with no framework.
- **Done when:** It answers a question that needs two tool calls in a row.

### Day 16: Model Context Protocol (MCP)

- **Goal:** Expose your capstone to any MCP client.
- **Learn:** [modelcontextprotocol.io](https://modelcontextprotocol.io) introduction and the Python SDK quickstarts for servers and clients
- **Do:** `capstone/mcp_server`: tools `search_documents`, `get_page`, `list_documents`. Connect it to Claude Code or Claude Desktop and ask questions about your PDFs. Then write a 30-line MCP client that lists the tools and calls one, so you've seen both sides of the protocol.
- **Done when:** Claude answers a question about your documents using your MCP server.

### Day 17: Claude Agent SDK

- **Goal:** Build an agent in code that uses your MCP server, running on your Claude plan.
- **Learn:** [Agent SDK overview](https://docs.claude.com/en/docs/agent-sdk/overview); Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- **Do:** `labs/17-agent-sdk`: a Python agent that takes a research question, uses the MCP tools to read several documents, and writes a short cited report.
- **Done when:** The agent produces a report from at least two documents, and you've logged every tool call it made.

### Day 18: Structured extraction at scale

- **Goal:** Turn documents into rows in Postgres you can trust.
- **Learn:** Re-read your Day 6 lab. Skim Claude docs, [Increase output consistency](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- **Do:** Capstone: user-defined extraction schemas (stored as JSON Schema), a `POST /documents/{id}/extract` endpoint, results with source page and a confidence flag, and a review table in React.
- **Done when:** Extraction runs on 5 documents, and every field links back to its page.

### Day 19: LangGraph workflow with a human in the loop

- **Goal:** Build a stateful workflow in LangGraph, the agent framework employers ask for most, with routing, a human approval step and tracing in LangSmith.
- **Learn:**
  - [LangGraph docs](https://docs.langchain.com/oss/python/langgraph/overview): state, nodes, edges, conditional routing and persistence
  - LangChain docs, [Human in the loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)
  - [LangSmith docs](https://docs.langchain.com/langsmith/home): traces, runs and cost tracking (free tier)
  - Re-read the workflow patterns in Building effective agents (prompt chaining, routing, orchestrator and workers)
- **Do:** `capstone/backend/workflows`: one LangGraph graph with two routes.
  - **Compare documents:** the user picks 2 or more documents and a question, and gets a side-by-side table with citations.
  - **Review extraction:** runs the Day 18 extraction, and when any field's confidence is low the graph pauses (`interrupt`) until a person approves or corrects it in the React review table. Only then is the row saved.
  - Turn on LangSmith tracing and look at one full run. In your notes, compare the LangGraph version with the hand-written tool loop from Day 15: what did the framework give you, and what did it cost?
- **Done when:** Comparison works on 3 document pairs, a low-confidence extraction waits for approval and resumes after it, and both show up as traces in LangSmith.

### Day 20: Multimodal RAG

- **Goal:** Answer questions about the parts of a PDF that plain text misses: tables, drawings, scans and photos.
- **Learn:** Claude docs, [Vision](https://docs.claude.com/en/docs/build-with-claude/vision); the vision models in the [Ollama library](https://ollama.com/search?c=vision)
- **Do:**
  - **Tables:** store each Docling table as its own chunk (Markdown plus a one-line summary), so questions about numbers find the table.
  - **Images and scans:** for figures and for pages with little extracted text, render the image and have a local vision model (or Claude) describe it. Store the description as a chunk that links to the image.
  - **Answers:** when a retrieved chunk is an image, show the image next to the answer in React.
- **Done when:** A question about a table value and a question about a diagram-only page both get correct, cited answers.

### Day 21: Checkpoint

- **Do:** Catch up (Day 19 is the longest day of the week, so use this time if it ran over), clean up, write the week summary, tag `week-3`. Update the capstone README with what works now.
- **Done when:** A fresh clone runs with `docker compose up` and the README steps.

---

## Final week: LLMOps, security, system design, ship it

### Day 22: Evaluating RAG

- **Goal:** Measure answer quality, not just retrieval.
- **Learn:** [Ragas docs](https://docs.ragas.io) on faithfulness, answer relevancy and context precision. Bring what you learned about evals in the FDE roadmap.
- **Do:** Extend your golden set with expected answers. Score faithfulness and correctness with an LLM judge (local model, with Claude as a spot check). Store results in an `eval_runs` table.
- **Done when:** One command prints scores for the current version, and you've read 5 failures by hand.

### Day 23: Observability and tracing

- **Goal:** See every step of every request: prompt, retrieved chunks, tokens, latency.
- **Learn:** [Langfuse docs](https://langfuse.com/docs) (it can be self-hosted with Docker), or [Arize Phoenix](https://arize.com/docs/phoenix). You already have LangSmith on the LangGraph workflow from Day 19, so note how the two compare.
- **Do:** Trace `/ask`, `/extract` and the agent workflow. Add a simple dashboard: p50 and p95 latency and tokens per request.
- **Done when:** You can open one slow request and see which step was slow.

### Day 24: Guardrails and security

- **Goal:** Know how LLM apps get attacked, and put guardrails on the way in, the way out and around tools.
- **Learn:**
  - [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/)
  - Claude docs, [Mitigate jailbreaks and prompt injections](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks)
  - Skim a safety classifier model such as [Llama Guard on Ollama](https://ollama.com/library/llama-guard3) and a red-teaming tool such as [promptfoo](https://www.promptfoo.dev/docs/red-team/)
- **Do:**
  - **Attack:** write `capstone/evals/redteam.jsonl` with 15 attacks: direct injection, injection hidden inside a PDF, requests to leak the system prompt, PII exfiltration, and requests that push the agent to misuse tools.
  - **Input guardrails:** a safety classifier on questions, and document text wrapped and labelled as data in every prompt.
  - **Output guardrails:** schema validation, a check that every claim has a citation, and PII masking before anything is logged.
  - **Tool guardrails:** an allow-list of tools per workflow, read-only database access, and a limit on calls per request.
- **Done when:** All 15 attacks fail against the capstone, the red-team set runs with one command, and you've written down which guardrail stopped each one.

### Day 25: Performance, cost and serving

- **Goal:** Make it fast and cheap with numbers, and know what a production inference server gives you.
- **Learn:**
  - Claude docs, [Prompt caching](https://docs.claude.com/en/docs/build-with-claude/prompt-caching); read about semantic caching (cache by meaning, not exact text) and about quantization levels (Q4, Q8) for GGUF models
  - Skim the [vLLM docs](https://docs.vllm.ai) on its OpenAI-compatible server and continuous batching
- **Do:**
  - **Semantic cache:** embed each question, and when a new one is close enough to a cached one (pick the threshold from your golden set), return the cached answer. Store it in Postgres with pgvector.
  - **Model cascading:** answer with the small local model first, and escalate to a larger model or Claude only when the answer has no citations or a low self-rated confidence. Log which tier answered.
  - **Rate limiting:** limit requests per user and per minute on `/ask` and `/extract`, and return a clear error when the limit is hit.
  - Benchmark two quantizations of the same local model on your golden set (quality vs speed), and batch embeddings during ingestion.
- **Done when:** A table shows latency, quality and the share of requests answered by each tier for each change, and you've kept only the changes that paid off.

### Day 26: Open models and fine-tuning

- **Goal:** Find and run models from Hugging Face, understand LoRA and QLoRA, and know when fine-tuning beats prompting or RAG.
- **Learn:**
  - [Hugging Face LLM course](https://huggingface.co/learn/llm-course), chapter 1 and the first half of chapter 2
  - [Unsloth docs](https://docs.unsloth.ai), the fine-tuning guide for beginners
- **Do:** `labs/26-finetune`: on a free Colab GPU, LoRA-tune a small model from Hugging Face on 200 examples of your Day 18 extraction format. Compare it with prompting the base model on 20 held-out examples.
- **Done when:** You have a before and after table, and a written view on whether it was worth it.

### Day 27: AI system design and product sense

- **Goal:** Design an AI system the way a senior engineer would in a design review or an interview: from the user's problem to the architecture, with numbers.
- **Learn:**
  - Chip Huyen, [Building a generative AI platform](https://huyenchip.com/2024/07/25/genai-platform.html)
  - Re-read the workflow vs agent section of [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- **Do:** Write `docs/system-design.md` for the capstone at 100 times the scale (say 50 users, 10,000 documents, 2,000 questions a day):
  - **Product:** who the user is, the job they need done, what success looks like (time saved, answer acceptance rate), and how the UI shows uncertainty and lets users correct the AI.
  - **Requirements:** latency and cost budgets per request, accuracy targets, data privacy.
  - **Architecture:** ingestion, retrieval, model routing (small local model first, Claude when needed), caching, fallbacks when a model is down, and the guardrails from Day 24.
  - **Self-host vs API:** cost, latency, privacy, quality and operations, with a recommendation.
  - **Numbers:** a back-of-the-envelope cost per 1,000 questions for an all-API design and a hybrid design.
- **Done when:** The doc fits on about two pages, has a diagram, and you could walk someone through it in 10 minutes.

### Day 28: Ship to the cloud

- **Goal:** Anyone can run it locally, it runs in the cloud, and CI keeps it working.
- **Learn:** The quickstart for one cloud: [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/quickstart-portal) or [AWS App Runner](https://docs.aws.amazon.com/apprunner/latest/dg/getting-started.html). Skim what [Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/what-is-azure-ai-foundry) and [Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) offer for hosting agents. Check which cloud the roles you want ask for.
- **Do:**
  - One `docker compose up` for the full stack locally.
  - A GitHub Actions workflow: lint, unit tests, an eval smoke test on 5 questions, and the red-team set from Day 24.
  - Deploy the backend and frontend to the cloud you picked, with managed Postgres (pgvector is available on Azure Database for PostgreSQL and on Amazon RDS). Without a GPU, run a small quantized model on CPU or point the model client at the cloud's hosted models. Keep secrets in the cloud's secret store.
  - Set a budget alert, and tear the deployment down after you record the demo.
- **Done when:** CI is green on `main` and the app answers a question at a public URL.

### Day 29: Case study, demo and post

- **Goal:** Explain what you built, why, and how well it works, to an engineer and to a non-technical stakeholder.
- **Do:**
  - Write `docs/case-study.md`: problem, architecture diagram, key decisions, eval results, failure analysis, cost per 1,000 questions, what's next. Update the README with the diagram and setup steps.
  - Record a 3-minute demo.
  - Publish a post on LinkedIn or X with the demo and the one lesson you'd share with another engineer.
- **Done when:** Someone who hasn't seen the project understands it from the case study alone, and the post is live.

### Day 30: Checkpoint and retrospective

- **Do:** Tag `v1.0`. Re-score yourself on the [skills map](AI_Engineer_Skills_Map.md) and compare with Day 1. Write a retro: what stuck, what didn't, and which of the topics under **After the 30 days** to take on next.
- **Done when:** `v1.0` is tagged and the retro is in `notes/day-30.md`.

---

## After the 30 days

Worth doing next, but left out so the 30 days stay focused on one deep, deployed system:

- **DSPy:** declarative prompting and prompt optimizers. Try rebuilding the extraction step and let an optimizer tune it against your golden set.
- **A first open-source contribution:** pick a "good first issue" in a library you used (Docling, LangGraph, Ragas, pgvector or an MCP SDK).
- **Deeper cloud:** Kubernetes (AKS or EKS), ML pipelines and model monitoring on the cloud you picked.
- **Multi-agent systems:** an orchestrator with worker agents in LangGraph, once a real problem needs more than one agent.

---

## Portfolio outcomes

By Day 30 this repo should back: the capstone tagged `v1.0` with CI and a cloud deployment, an eval report with numbers, a red-team suite, a system design doc with a self-host vs API recommendation, a case study, a 3-minute demo video, two public posts, and 30 daily notes that show the path.
