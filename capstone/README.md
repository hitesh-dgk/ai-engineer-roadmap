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
   ├── cost: semantic cache, model cascading, rate limits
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
| `week-1` | 7 | Upload a PDF in the browser and see it listed after a restart |
| `week-2` | 14 | PDF parsing, hybrid search + rerank, grounded Q&A with citations, retrieval metrics on a golden set |
| `week-3` | 21 | Schema-based extraction with human review, MCP server, LangGraph workflow, multimodal RAG over tables and images |
| `v1.0` | 30 | Evals, tracing, guardrails with a red-team suite, semantic cache and model cascading, CI, cloud deployment, system design doc, case study and demo |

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
├── evals/          golden.jsonl, redteam.jsonl and eval scripts
├── docker-compose.yml
└── README.md
```

## Out of scope for v1.0

Multi-user auth, multi-tenant storage, horizontal scaling, and multi-agent orchestration. List them in the case study as next steps.
