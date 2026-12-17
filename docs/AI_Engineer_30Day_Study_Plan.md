# 30-day AI engineer study plan

A learn-and-do plan for a senior full-stack engineer (Python, JavaScript, PostgreSQL, React, Node) moving into AI engineering. It runs alongside the 30-day Forward Deployed Engineer (FDE) roadmap, so it keeps agents and evals light and spends most of its time on the parts of the ecosystem the FDE plan does not cover: how models work, local and open models, RAG, MCP, LLMOps and fine-tuning.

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
| Week 1 | 1 to 7 | Understand how LLMs work and call them locally and through Claude with reliable structured output | Upload a PDF, parse it, store it |
| Week 2 | 8 to 14 | Build retrieval that finds the right passage and answers that cite it | Grounded Q&A with page citations |
| Week 3 | 15 to 21 | Give models tools: MCP, the Agent SDK, structured extraction and vision | Extraction, MCP server and one agent workflow |
| Final week | 22 to 30 | Make it measurable, observable and safe, see the open-model ecosystem, then ship it | v1.0 with evals, tracing, CI, case study and demo |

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

- **Goal:** Explain what a token is, why context windows matter, and what temperature and top-p change.
- **Learn:** Andrej Karpathy, [Let's build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE) (watch the first 45 minutes)
- **Do:** `labs/02-tokens-sampling`:
  - Count tokens for the same text in English, Hindi and code. Note the differences.
  - Run the same prompt 5 times at temperature 0, 0.7 and 1.2. Record how outputs vary.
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

### Day 5: Structured outputs

- **Goal:** Get JSON that always matches a schema, and recover cleanly when it doesn't.
- **Learn:**
  - Ollama, [Structured outputs](https://ollama.com/blog/structured-outputs)
  - [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/)
- **Do:** `labs/05-structured-output`: define a Pydantic model for an invoice or a tower record, extract it from 10 messy text samples, validate it, and retry with the validation error in the prompt when it fails.
- **Done when:** 10 out of 10 samples produce valid objects, with at most one retry each.

### Day 6: Capstone kickoff

- **Goal:** A running skeleton of the capstone.
- **Learn:** Read [capstone/README.md](../capstone/README.md) end to end. Skim the [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) sections on file uploads.
- **Do:**
  - `docker compose` with Postgres 16 + pgvector.
  - FastAPI service: `POST /documents` (upload a PDF), `GET /documents` (list).
  - React page: upload a file and see the document list.
  - Tables: `documents`, `pages`.
- **Done when:** You can upload a PDF in the browser and see it in the list after a restart.

### Day 7: Checkpoint, PDF parsing

- **Goal:** Turn PDFs into clean text with page numbers, and catch up on the week.
- **Learn:** [PyMuPDF](https://pymupdf.readthedocs.io/) basics; skim [Docling](https://docling-project.github.io/docling/) for layout-aware parsing.
- **Do:** Parse uploaded PDFs into the `pages` table (page number + text). Try both libraries on one table-heavy PDF and keep the better one. Write the week summary. Tag `week-1`.
- **Done when:** Every uploaded PDF has one row per page with readable text.

---

## Week 2: Retrieval-augmented generation (RAG)

### Day 8: RAG from scratch

- **Goal:** Understand every step of RAG by building it without a framework.
- **Learn:** Anthropic, [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- **Do:** `labs/08-naive-rag`: in under 150 lines and in memory, chunk 3 documents, embed them, retrieve the top 5 chunks for a question, and answer from them.
- **Done when:** It answers 5 questions correctly, and you've written down one failure and its cause.

### Day 9: Chunking strategies

- **Goal:** Know how chunk size, overlap and structure change retrieval.
- **Learn:** Re-read the chunking section of the Contextual Retrieval post. Look at how Docling exposes headings and tables.
- **Do:** Capstone ingestion: parse, then chunk, then store in a `chunks` table with page number and section heading. In `labs/09-chunking`, compare fixed 500 tokens, recursive by heading, and one chunk per page on 10 questions.
- **Done when:** You've picked a default strategy and written down why.

### Day 10: Vector search in Postgres

- **Goal:** Store and search embeddings with pgvector the way you'd run it in production.
- **Learn:** [pgvector README](https://github.com/pgvector/pgvector): distance operators, HNSW vs IVFFlat, filtering
- **Do:** Add `embedding vector(N)` to `chunks`, embed on upload, create an HNSW index, and add `GET /search?q=` returning the top k chunks with scores. Run `EXPLAIN ANALYZE` to confirm the index is used.
- **Done when:** Search returns relevant chunks in under 100 ms on your machine.

### Day 11: Hybrid search

- **Goal:** Combine keyword and vector search so exact terms (IDs, part numbers) are found too.
- **Learn:** PostgreSQL docs, [Full text search](https://www.postgresql.org/docs/current/textsearch-intro.html); read about reciprocal rank fusion (RRF).
- **Do:** Add a `tsvector` column with a GIN index, run both searches, and merge them with RRF in SQL.
- **Done when:** A query for an exact identifier finds its chunk where vector-only search missed it.

### Day 12: Reranking and query rewriting

- **Goal:** Improve precision by reranking candidates and fixing vague questions.
- **Learn:** sentence-transformers, [Cross-encoders](https://sbert.net/docs/cross_encoder/usage/usage.html)
- **Do:** Retrieve 30 candidates, rerank with a local `bge-reranker`, keep the top 5. Add an optional step where the LLM rewrites the question before searching.
- **Done when:** On your 10 test questions, the right chunk shows up in the top 3 more often than before. Record both numbers.

### Day 13: Grounded answers with citations

- **Goal:** Answers that cite the page they came from and say "I don't know" when the documents don't say.
- **Learn:** Claude docs, [Reduce hallucinations](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- **Do:** `POST /ask`: retrieve, build the prompt with numbered sources, generate with the local model, and stream the answer to React over Server-Sent Events. Show clickable citations that open the page.
- **Done when:** Every claim in an answer has a citation, and an off-topic question gets a refusal.

### Day 14: Checkpoint, measure retrieval

- **Goal:** Numbers, not vibes.
- **Do:** Write a golden set of 20 questions with the expected document and page (`capstone/evals/golden.jsonl`). Script hit rate@5 and MRR for vector, hybrid, and hybrid + rerank. Write the week summary. Tag `week-2`.
- **Done when:** A table in your notes compares the three setups.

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
- **Learn:** [modelcontextprotocol.io](https://modelcontextprotocol.io) introduction and the Python SDK quickstart for servers
- **Do:** `capstone/mcp_server`: tools `search_documents`, `get_page`, `list_documents`. Connect it to Claude Code or Claude Desktop and ask questions about your PDFs.
- **Done when:** Claude answers a question about your documents using your MCP server.

### Day 17: Claude Agent SDK

- **Goal:** Build an agent in code that uses your MCP server, running on your Claude plan.
- **Learn:** [Agent SDK overview](https://docs.claude.com/en/docs/agent-sdk/overview); Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- **Do:** `labs/17-agent-sdk`: a Python agent that takes a research question, uses the MCP tools to read several documents, and writes a short cited report.
- **Done when:** The agent produces a report from at least two documents, and you've logged every tool call it made.

### Day 18: Structured extraction at scale

- **Goal:** Turn documents into rows in Postgres you can trust.
- **Learn:** Re-read your Day 5 lab. Skim Claude docs, [Increase output consistency](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- **Do:** Capstone: user-defined extraction schemas (stored as JSON Schema), a `POST /documents/{id}/extract` endpoint, results with source page and a confidence flag, and a review table in React.
- **Done when:** Extraction runs on 5 documents, and every field links back to its page.

### Day 19: One agent workflow in the capstone

- **Goal:** Pick the simplest pattern that works: a workflow before an agent.
- **Learn:** Re-read the workflow patterns in Building effective agents (prompt chaining, routing, orchestrator and workers).
- **Do:** Build "Compare documents": the user picks 2 or more documents and a question, and the system answers in a side-by-side table with citations. Start as a fixed chain. Only switch to an agent if the chain can't do it, and write down which you chose and why.
- **Done when:** The comparison works on 3 document pairs.

### Day 20: Multimodal

- **Goal:** Handle scanned pages, diagrams and photos.
- **Learn:** Claude docs, [Vision](https://docs.claude.com/en/docs/build-with-claude/vision); the vision models in the [Ollama library](https://ollama.com/search?c=vision)
- **Do:** For pages with little extracted text, render the page to an image and have a local vision model (or Claude) describe it. Store the description as a chunk so search can find it.
- **Done when:** A question about a diagram-only page gets a correct, cited answer.

### Day 21: Checkpoint

- **Do:** Catch up, clean up, write the week summary, tag `week-3`. Update the capstone README with what works now.
- **Done when:** A fresh clone runs with `docker compose up` and the README steps.

---

## Final week: LLMOps, the open-model ecosystem, ship it

### Day 22: Evaluating RAG

- **Goal:** Measure answer quality, not just retrieval.
- **Learn:** [Ragas docs](https://docs.ragas.io) on faithfulness, answer relevancy and context precision. Bring what you learned about evals in the FDE roadmap.
- **Do:** Extend your golden set with expected answers. Score faithfulness and correctness with an LLM judge (local model, with Claude as a spot check). Store results in an `eval_runs` table.
- **Done when:** One command prints scores for the current version, and you've read 5 failures by hand.

### Day 23: Observability and tracing

- **Goal:** See every step of every request: prompt, retrieved chunks, tokens, latency.
- **Learn:** [Langfuse docs](https://langfuse.com/docs) (it can be self-hosted with Docker), or [Arize Phoenix](https://arize.com/docs/phoenix)
- **Do:** Trace `/ask`, `/extract` and the agent workflow. Add a simple dashboard: p50 and p95 latency and tokens per request.
- **Done when:** You can open one slow request and see which step was slow.

### Day 24: Guardrails and security

- **Goal:** Know how LLM apps get attacked and add basic defenses.
- **Learn:** [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/)
- **Do:** Plant a prompt injection inside a PDF ("ignore previous instructions...") and see what happens. Add defenses: treat document text as data in the prompt, validate outputs, mask PII before logging, and limit what tools the agent may call.
- **Done when:** The planted injection no longer changes behaviour, and you've written down which defense fixed it.

### Day 25: Performance and cost

- **Goal:** Make it fast and cheap, with numbers.
- **Learn:** Claude docs, [Prompt caching](https://docs.claude.com/en/docs/build-with-claude/prompt-caching); read about quantization levels (Q4, Q8) for GGUF models.
- **Do:** Benchmark two quantizations of the same local model on your golden set (quality vs speed). Add a cache for repeated questions. Batch embeddings during ingestion.
- **Done when:** A table shows latency and quality for each change, and you've kept only the changes that paid off.

### Day 26: The open-model ecosystem

- **Goal:** Know your way around Hugging Face and when to self-host vs use an API.
- **Learn:** [Hugging Face LLM course](https://huggingface.co/learn/llm-course), chapters 1 and 2; skim the [vLLM docs](https://docs.vllm.ai) on its OpenAI-compatible server.
- **Do:** `labs/26-huggingface`: load a small model with `transformers`, run it, and compare with the same model in Ollama. Write a one-page "self-host vs API" decision guide: cost, latency, privacy, quality, operations.
- **Done when:** The decision guide is in `docs/`.

### Day 27: Fine-tuning basics

- **Goal:** Understand LoRA and QLoRA, and when fine-tuning beats prompting or RAG.
- **Learn:** [Unsloth docs](https://docs.unsloth.ai), the fine-tuning guide for beginners
- **Do:** `labs/27-finetune`: on a free Colab GPU, LoRA-tune a small model on 200 examples of your Day 18 extraction format. Compare it with prompting the base model on 20 held-out examples.
- **Done when:** You have a before and after table, and a written view on whether it was worth it.

### Day 28: Ship

- **Goal:** Anyone can run it, and CI keeps it working.
- **Do:** One `docker compose up` for the full stack, a GitHub Actions workflow (lint, unit tests, and an eval smoke test on 5 questions), and a README with an architecture diagram and setup steps.
- **Done when:** CI is green on `main`.

### Day 29: Case study and demo

- **Goal:** Explain what you built, why, and how well it works.
- **Do:** Write `docs/case-study.md` (problem, architecture, key decisions, eval results, failure analysis, what's next). Record a 3-minute demo.
- **Done when:** Someone who hasn't seen the project understands it from the case study alone.

### Day 30: Checkpoint and retrospective

- **Do:** Tag `v1.0`. Re-score yourself on the [skills map](AI_Engineer_Skills_Map.md) and compare with Day 1. Write a retro: what stuck, what didn't, what the next 30 days should cover.
- **Done when:** `v1.0` is tagged and the retro is in `notes/day-30.md`.

---

## Portfolio outcomes

By Day 30 this repo should back: the capstone tagged `v1.0` with CI, an eval report with numbers, a case study, a 3-minute demo video, a self-host vs API decision guide, and 30 daily notes that show the path.
