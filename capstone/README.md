# Capstone: document intelligence platform

Working name: **DocIntel**. Rename it whenever you like.

Upload PDFs, then:

1. **Ask** questions and get grounded answers with page citations.
2. **Extract** structured data into Postgres using schemas you define, with a person approving low-confidence fields.
3. **Compare** documents side by side with an agent workflow.
4. **Measure** quality with evals, and see every request in traces.

## Why this project

- It covers the core AI engineering skills in one system: parsing, RAG, structured output, tools, MCP, agents, evals and LLMOps.
- It builds on your strengths: FastAPI, Postgres and React.
- It's close to real work (for example, extracting data from survey PDFs), so it's easy to explain in an interview.
- It doesn't repeat the FDE roadmap's single-workflow agent.
- Mini projects cover what it doesn't: other vector databases, public MCP servers, multi-agent teams, text-to-SQL, DSPy, voice and TypeScript.

## Architecture

```
React (Vite + TS)
   │  upload, ask (SSE stream), extract, compare, eval dashboard
   ▼
FastAPI (Python 3.12)
   ├── ingestion: parse PDF (Docling) → pages, tables, images → chunks → embeddings
   ├── retrieval: hybrid search (pgvector + tsvector, RRF) → rerank
   ├── generation: grounded answers with citations
   ├── extraction: JSON Schema → validated rows
   ├── workflows (LangGraph): compare documents, review extraction (human in the loop)
   ├── memory: threads and long-term preferences in Postgres
   ├── cost: semantic cache, model cascading, rate limits
   ├── feedback: thumbs up/down → review queue → golden set
   └── tracing → LangSmith, Langfuse or Phoenix
   │
   ├── PostgreSQL 16 + pgvector  (documents, pages, chunks, extractions, eval_runs)
   ├── Ollama                    (chat, embeddings, vision)
   └── Claude via Agent SDK      (agent workflows, strong-model baseline)

MCP server ── exposes search_documents, get_page, list_documents to Claude Code or Claude Desktop
```

## Milestones

| Tag | Day | What works |
| --- | --- | --- |
| `phase-1` | 10 | Upload a PDF in the browser and see it listed after a restart |
| `phase-2` | 20 | Docling parsing, hybrid search + rerank, advanced retrieval behind flags, grounded Q&A with citations, multimodal RAG, retrieval metrics |
| `phase-3` | 31 | MCP server, extraction with human review, LangGraph workflows with memory |
| `phase-4` | 38 | RAG and agent evals, tracing, guardrails with a red-team suite |
| `phase-5` | 45 | Semantic cache, model cascading, rate limits, fine-tuned extraction model compared |
| `phase-6` | 52 | Versioned prompts, eval-gated CI, hosted-model option |
| `v1.0` | 57 | Live in the cloud, feedback loop and alerts, data deletion, system design, responsible AI and case study docs, demo |

## Data model (first cut)

| Table | Key columns |
| --- | --- |
| `documents` | id, filename, sha256, uploaded_at, page_count, status |
| `pages` | id, document_id, page_number, text, image_path |
| `chunks` | id, document_id, page_number, heading, content, embedding `vector(N)`, tsv `tsvector` |
| `extraction_schemas` | id, name, json_schema |
| `extractions` | id, document_id, schema_id, data `jsonb`, source_pages, confidence, created_at |
| `eval_runs` | id, git_sha, config `jsonb`, metrics `jsonb`, created_at |

## Layout

```
capstone/
├── backend/        FastAPI app
├── frontend/       React app
├── mcp_server/     MCP server over the backend
├── evals/          golden.jsonl, redteam.jsonl, agent cases and eval scripts
├── prompts/        Versioned prompts (from Day 51)
├── deploy/         Cloud and Kubernetes manifests
├── docker-compose.yml
└── README.md
```

## Out of scope for v1.0

Multi-user auth and multi-tenant storage: list them in the case study as next steps. Multi-agent orchestration is practised in mini project 3 rather than in the capstone.
