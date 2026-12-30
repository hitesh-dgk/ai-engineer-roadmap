# AI engineer study plan (60 days)

A learn-and-build plan for a senior full-stack engineer (Python, JavaScript, PostgreSQL, React, Node) moving into AI engineering. It aims for both **depth** (one production-grade capstone, measured with evals and hardened for real use) and **breadth** (seven mini projects across other parts of the AI ecosystem, plus cloud and career skills).

It runs alongside the 30-day Forward Deployed Engineer (FDE) roadmap. That plan builds one agent in depth. This one covers the rest of the field, so where the two overlap (agents, evals, cost) this plan goes wider rather than repeating it.

It covers the ten skill areas in the [skills map](AI_Engineer_Skills_Map.md): **Foundation** (Python and software basics, LLM fundamentals, context engineering), **Build** (RAG, agents and tools, evals and observability) and **Production** (deployment and LLMOps, guardrails and security, fine-tuning, system design and product sense), plus cloud and career.

## How each day works

Every day has four parts. Plan on 1.5 to 2 focused hours. Mini-project days often run longer, and the checkpoint days are there to absorb that.

| Part | What it means |
| --- | --- |
| **Goal** | The one thing you should understand or have built by the end of the day |
| **Learn** | Read or watch these first, about 30 to 45 minutes |
| **Do** | The hands-on task. Labs go in `labs/NN-name/`, mini projects in `projects/NN-name/`, capstone work in `capstone/` |
| **Done when** | A check you can verify. If it isn't true, the day isn't finished |

After each day, copy [notes/TEMPLATE.md](../notes/TEMPLATE.md) to `notes/day-NN.md`, fill it in, and tick the day in [PROGRESS.md](../PROGRESS.md).

Days 10, 20, 31, 38, 45 and 52 are checkpoints: catch up, write the phase summary, tag the repo (`phase-1`, `phase-2`, ...) and do that phase's career task. If you fall behind, add days rather than skip labs.

## Model setup

| Use | Model | Cost |
| --- | --- | --- |
| Chat, RAG answers, extraction | A local instruct model through [Ollama](https://ollama.com) (pick the size your machine can run: 3B to 8B on a laptop, larger with a GPU) | Free |
| Embeddings | `nomic-embed-text` or `bge-m3` through Ollama | Free |
| Reranking | A `bge-reranker` cross-encoder through [sentence-transformers](https://sbert.net) | Free |
| Agents, comparisons, the "strong model" baseline, synthetic data | Claude through the [Claude Agent SDK](https://docs.claude.com/en/docs/agent-sdk/overview) or `claude -p`, signed in with your Claude plan | Counts against your plan limits |
| GPU work (vLLM, fine-tuning) | Free Google Colab GPU | Free |
| Cloud (Phase 6 and Day 54) | Azure free account credit, or AWS free tier | Free if you tear things down; set a budget alert on day one |

The plain Claude Messages API needs an API key, which is billed separately (Max, Ultra and Team plans include monthly API credits). The plan never requires it: wherever it says "Claude", the Agent SDK or `claude -p` works. Use Claude Code as your tutor throughout: ask it to explain errors and review your code, but write the code yourself.

## The capstone: document intelligence platform

One project grows across the whole plan. Full spec in [capstone/README.md](../capstone/README.md).

Upload PDFs, then ask questions and get grounded answers with page citations, extract structured data into Postgres with human review, run agent workflows across documents, and measure, secure, optimise and deploy all of it.

**Stack:** Python 3.12 + FastAPI, PostgreSQL 16 + pgvector, React (Vite + TypeScript), Ollama, LangGraph, Docker Compose, Azure or AWS.

## Mini projects

Small, complete projects in areas the capstone doesn't reach. Each one ships with a README, a screenshot and one measured result. Index in [projects/README.md](../projects/README.md).

| # | Day | Project | Area |
| --- | --- | --- | --- |
| 1 | 9 | Semantic search engine on Qdrant | Embeddings, vector databases |
| 2 | 23 | MCP server for a public API | Tools, MCP |
| 3 | 30 | Multi-agent content team | Multi-agent systems, human in the loop |
| 4 | 36 to 37 | Text-to-SQL analyst | Agents over data, evals, guardrails |
| 5 | 43 | DSPy-optimised extraction | Declarative prompting, optimisers |
| 6 | 44 | Voice assistant | Speech-to-text, text-to-speech, latency |
| 7 | 46 | TypeScript AI chat app | AI in the JavaScript stack |

## Career track

AI engineer roles ask for visible work and clear communication, so a small career task sits on each checkpoint, and the last three days are for the job hunt.

| Day | Task |
| --- | --- |
| 10 | Refresh your LinkedIn and X profiles; follow 15 AI engineers and teams |
| 20 | First post: what moved your retrieval numbers |
| 31 | Post drafted by your own multi-agent content team |
| 38 | A longer blog post explaining one topic for non-experts |
| 45 | Comment on a "good first issue" in a library you used |
| 52 | Open your first open-source pull request |
| 57 | Demo post for the capstone |
| 58 to 60 | Portfolio, resume, interview practice |

## The eight phases

| Phase | Days | Goal | Capstone milestone |
| --- | --- | --- | --- |
| 1. Foundations | 1 to 10 | How LLMs work, where they beat classical ML, prompts, context, structured output, model choice | Running skeleton: upload and list PDFs |
| 2. RAG | 11 to 20 | Parsing, retrieval from basic to advanced, grounded answers, multimodal, measured | Grounded Q&A with citations over text, tables and images |
| 3. Agents and tools | 21 to 31 | Tool loops, MCP, Agent SDK, LangGraph, memory, human in the loop, multi-agent | Extraction with human review, LangGraph workflows with memory |
| 4. Quality and safety | 32 to 38 | Evals for RAG and agents, tracing, guardrails and red-teaming | Eval and red-team suites, tracing |
| 5. Optimisation and models | 39 to 45 | Cost and latency, serving, fine-tuning, synthetic data, DSPy, voice | Semantic cache, model cascading, rate limits |
| 6. Full-stack AI and cloud | 46 to 52 | TypeScript AI, Azure (or AWS) fundamentals, deployment, hosted models, Kubernetes, LLMOps pipelines | Eval-gated CI with versioned prompts |
| 7. Production capstone | 53 to 57 | System design, cloud deployment, feedback loop, responsible AI, case study | v1.0 live in the cloud |
| 8. Career | 58 to 60 | Portfolio, resume, interview practice, retrospective | Portfolio README |

## Phase 1: Foundations (Days 1 to 10)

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

### Day 4: Classical ML vs LLMs

- **Goal:** Know where generative AI sits in the wider AI landscape (ML, deep learning, NLP, generative and agentic AI), and when a classical model beats an LLM.
- **Learn:** scikit-learn, [Text feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction); read about precision, recall and F1 in the scikit-learn [model evaluation guide](https://scikit-learn.org/stable/modules/model_evaluation.html).
- **Do:** `labs/04-classic-ml`: label 300 short texts into 4 classes (support tickets work well; generate them with Claude if you have none). Train a TF-IDF + logistic regression classifier, then classify the same test set with a local LLM zero-shot. Compare accuracy, F1 per class, latency and cost per 1,000 items.
- **Done when:** A table compares both approaches, and you've written one paragraph on when you'd pick each. Keep this dataset: the next day's prompting lab reuses it.

### Day 5: Prompt engineering that holds up

- **Goal:** Write prompts with a role, clear instructions, examples and delimiters, and know which techniques help which tasks.
- **Learn:** Claude docs, [Prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview) and the pages it links on examples, XML tags and chain of thought
- **Do:** `labs/05-prompting`: take the ticket dataset from Day 4. Write a zero-shot, a few-shot and a step-by-step version. Run each on 20 inputs with the local model and with Claude (`claude -p`).
- **Done when:** You have accuracy for 3 prompt versions on 2 models, in a table next to yesterday's classical baseline.

### Day 6: Context engineering

- **Goal:** Decide what goes into the context window, in what order, and what stays out, so the model has exactly what it needs and nothing that distracts it.
- **Learn:**
  - Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  - Claude docs, [Long context prompting tips](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/long-context-tips)
- **Do:** `labs/06-context-engineering`:
  - **Position test:** hide one fact (a "needle") at the start, middle and end of a long document and ask for it 5 times at each position, on the local model and on Claude.
  - **Ordering:** put long documents first and the question last, then the reverse. Compare accuracy.
  - **Budget:** write `build_context(system, history, documents, question, max_tokens)` that trims or summarises older chat turns and drops the least relevant documents when over budget.
- **Done when:** A table shows accuracy by needle position and by ordering, and `build_context` never goes over its token budget.

### Day 7: Structured outputs

- **Goal:** Get JSON that always matches a schema, and recover cleanly when it doesn't.
- **Learn:**
  - Ollama, [Structured outputs](https://ollama.com/blog/structured-outputs)
  - [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/)
- **Do:** `labs/07-structured-output`: define a Pydantic model for an invoice or a tower record, extract it from 10 messy text samples, validate it, and retry with the validation error in the prompt when it fails.
- **Done when:** 10 out of 10 samples produce valid objects, with at most one retry each.

### Day 8: Reasoning models and model selection

- **Goal:** Choose the right model for a job: small or large, local or hosted, with or without extended reasoning.
- **Learn:**
  - Claude docs, [Choosing a model](https://docs.claude.com/en/docs/about-claude/models/choosing-a-model) and [Extended thinking](https://docs.claude.com/en/docs/build-with-claude/extended-thinking)
  - Browse a public leaderboard such as [LMArena](https://lmarena.ai) and note how its rankings differ from your own results
- **Do:** `labs/08-model-selection`: run 10 tasks of mixed difficulty (extraction, multi-step maths, a tricky reasoning question, summarisation) on a small local model, a larger local model, and Claude with and without extended thinking. Record quality, latency and tokens.
- **Done when:** A model-selection matrix in your notes says which model you'd use for which kind of task, and why.

### Day 9: Mini project 1, semantic search engine

- **Goal:** Ship a small, complete search product on a dedicated vector database, so you've used one besides pgvector.
- **Learn:** [Qdrant quickstart](https://qdrant.tech/documentation/quickstart/); skim how [Chroma](https://docs.trychroma.com) differs.
- **Do:** `projects/01-semantic-search`: index your own notes, or 1,000 articles from a public dataset, into Qdrant running in Docker. Add a FastAPI `GET /search` with metadata filters (date, tag) and a tiny React or HTML search page. Compare 5 queries against plain keyword search.
- **Done when:** The search page returns sensible results, and the project README has a screenshot and a short "what I learned".

### Day 10: Checkpoint, capstone kickoff

- **Goal:** A running skeleton of the capstone, and the phase caught up.
- **Learn:** Read [capstone/README.md](../capstone/README.md) end to end. Skim the [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) sections on file uploads.
- **Do:**
  - `docker compose` with Postgres 16 + pgvector.
  - FastAPI service: `POST /documents` (upload a PDF), `GET /documents` (list).
  - React page: upload a file and see the document list.
  - Tables: `documents`, `pages`.
  - Write the phase summary. Tag `phase-1`.
  - **Career:** refresh your LinkedIn and X profiles (clear photo, headline that says what you're building), and follow 15 AI engineers and teams whose work you want to learn from.
- **Done when:** You can upload a PDF in the browser and see it in the list after a restart, and `phase-1` is tagged.

---

## Phase 2: Retrieval-augmented generation (Days 11 to 20)

### Day 11: PDF parsing with Docling

- **Goal:** Turn PDFs into clean, structured text with page numbers, headings and tables.
- **Learn:** [Docling docs](https://docling-project.github.io/docling/) (layout analysis, table export, Markdown output); [PyMuPDF](https://pymupdf.readthedocs.io/) basics as the fast, simple baseline.
- **Do:** Parse uploaded PDFs into the `pages` table (page number, text, and tables as Markdown or JSON). Run Docling and PyMuPDF on one table-heavy PDF (a tower survey PDF is ideal) and compare text quality, table fidelity and speed. Keep the winner as the default.
- **Done when:** Every uploaded PDF has one row per page with readable text, tables come through as tables, and your notes have the comparison.

### Day 12: RAG from scratch

- **Goal:** Understand every step of RAG by building it without a framework.
- **Learn:** Anthropic, [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- **Do:** `labs/12-naive-rag`: in under 150 lines and in memory, chunk 3 documents, embed them, retrieve the top 5 chunks for a question, and answer from them.
  - **Bonus (30 minutes):** rebuild the same pipeline with LangChain (`ChatOllama`, `OllamaEmbeddings`, an in-memory vector store) and note what the framework hides from you.
- **Done when:** It answers 5 questions correctly, and you've written down one failure and its cause.

### Day 13: Chunking strategies

- **Goal:** Know how chunk size, overlap and structure change retrieval.
- **Learn:** Re-read the chunking section of the Contextual Retrieval post. Look at how Docling exposes headings and tables.
- **Do:** Capstone ingestion: parse, then chunk, then store in a `chunks` table with page number and section heading. In `labs/13-chunking`, compare fixed 500 tokens, recursive by heading, and one chunk per page on 10 questions.
- **Done when:** You've picked a default strategy and written down why.

### Day 14: Vector search in Postgres

- **Goal:** Store and search embeddings with pgvector the way you'd run it in production.
- **Learn:** [pgvector README](https://github.com/pgvector/pgvector): distance operators, HNSW vs IVFFlat, filtering
- **Do:** Add `embedding vector(N)` to `chunks`, embed on upload, create an HNSW index, and add `GET /search?q=` returning the top k chunks with scores. Run `EXPLAIN ANALYZE` to confirm the index is used.
- **Done when:** Search returns relevant chunks in under 100 ms on your machine.

### Day 15: Hybrid search and reranking

- **Goal:** Combine keyword and vector search so exact terms (IDs, part numbers) are found too, then rerank for precision.
- **Learn:**
  - PostgreSQL docs, [Full text search](https://www.postgresql.org/docs/current/textsearch-intro.html); read about reciprocal rank fusion (RRF)
  - sentence-transformers, [Cross-encoders](https://sbert.net/docs/cross_encoder/usage/usage.html)
- **Do:**
  - Add a `tsvector` column with a GIN index, run both searches, and merge them with RRF in SQL.
  - Take the top 30 merged candidates, rerank with a local `bge-reranker`, keep the top 5.
- **Done when:** A query for an exact identifier finds its chunk where vector-only search missed it, and on your 10 test questions the right chunk is in the top 3 more often than before. Record both numbers.

### Day 16: Advanced retrieval techniques

- **Goal:** Know the retrieval tricks beyond hybrid search, and measure which ones help your documents.
- **Learn:** Re-read Anthropic's [Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval); read about HyDE (hypothetical document embeddings), multi-query retrieval and parent-child (small-to-big) chunks.
- **Do:** Behind flags in the capstone, implement: **contextual chunks** (prepend a one-line summary of the document to each chunk before embedding), **query rewriting** (the LLM turns a vague question into a precise search query), **HyDE**, **metadata filters** (document, date, type) and **parent-child retrieval** (search small chunks, send their parent section to the model).
- **Done when:** Each technique can be switched on and off, ready to be measured on Day 18.

### Day 17: Grounded answers with citations

- **Goal:** Answers that cite the page they came from and say "I don't know" when the documents don't say.
- **Learn:** Claude docs, [Reduce hallucinations](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- **Do:** `POST /ask`: retrieve, build the prompt with numbered sources, generate with the local model, and stream the answer to React over Server-Sent Events. Show clickable citations that open the page.
- **Done when:** Every claim in an answer has a citation, and an off-topic question gets a refusal.

### Day 18: Measure retrieval

- **Goal:** Numbers, not vibes.
- **Do:** Write a golden set of 20 questions with the expected document and page (`capstone/evals/golden.jsonl`). Script hit rate@5 and MRR for vector, hybrid, hybrid + rerank, and each Day 16 technique switched on.
- **Done when:** A table in your notes compares every setup, and the capstone defaults to the best one.

### Day 19: Multimodal RAG

- **Goal:** Answer questions about the parts of a PDF that plain text misses: tables, drawings, scans and photos.
- **Learn:** Claude docs, [Vision](https://docs.claude.com/en/docs/build-with-claude/vision); the vision models in the [Ollama library](https://ollama.com/search?c=vision)
- **Do:**
  - **Tables:** store each Docling table as its own chunk (Markdown plus a one-line summary), so questions about numbers find the table.
  - **Images and scans:** for figures and for pages with little extracted text, render the image and have a local vision model (or Claude) describe it. Store the description as a chunk that links to the image.
  - **Answers:** when a retrieved chunk is an image, show the image next to the answer in React.
- **Done when:** A question about a table value and a question about a diagram-only page both get correct, cited answers.

### Day 20: Checkpoint, RAG complete

- **Goal:** A RAG system you'd be happy to demo, and your first public post.
- **Do:** Catch up. Clean up the capstone and update its README. Write the phase summary. Tag `phase-2`.
  - **Career:** post a short write-up on LinkedIn or X about what moved your retrieval numbers, with the table from Day 18.
- **Done when:** `phase-2` is tagged and the post is live.

---

## Phase 3: Agents and tools (Days 21 to 31)

The FDE roadmap builds one production agent in depth. This phase covers the breadth around it: protocols, frameworks, memory and multi-agent systems.

### Day 21: Tool use

- **Goal:** Understand the tool-calling loop: the model asks, your code runs the tool, the result goes back.
- **Learn:** Claude docs, [Tool use overview](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview); Ollama's tool-calling support in its [API docs](https://github.com/ollama/ollama/blob/main/docs/api.md)
- **Do:** `labs/21-tool-use`: a local model with two tools, `search_documents` (calls your capstone API) and `get_page`. Write the loop yourself, with no framework.
- **Done when:** It answers a question that needs two tool calls in a row.

### Day 22: Model Context Protocol (MCP)

- **Goal:** Expose your capstone to any MCP client.
- **Learn:** [modelcontextprotocol.io](https://modelcontextprotocol.io) introduction and the Python SDK quickstarts for servers and clients
- **Do:** `capstone/mcp_server`: tools `search_documents`, `get_page`, `list_documents`. Connect it to Claude Code or Claude Desktop and ask questions about your PDFs. Then write a 30-line MCP client that lists the tools and calls one, so you've seen both sides of the protocol.
- **Done when:** Claude answers a question about your documents using your MCP server.

### Day 23: Mini project 2, MCP server for a public API

- **Goal:** Build a useful MCP server from scratch, outside the capstone, and publish it.
- **Learn:** Look at a few servers in the official [MCP servers repository](https://github.com/modelcontextprotocol/servers) to see how good tools are named and described.
- **Do:** `projects/02-mcp-public-api`: wrap a free public API you'd actually use (for example GitHub issues, exchange rates, weather, or India's open government data) as an MCP server with 3 to 5 tools, clear tool descriptions, input validation and friendly errors. Use it from Claude Code or Claude Desktop.
- **Done when:** Claude completes a 3-step task with your tools, and the README shows how to install it in one command.

### Day 24: Claude Agent SDK

- **Goal:** Build an agent in code that uses your MCP server, running on your Claude plan.
- **Learn:** [Agent SDK overview](https://docs.claude.com/en/docs/agent-sdk/overview); Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- **Do:** `labs/24-agent-sdk`: a Python agent that takes a research question, uses the MCP tools to read several documents, and writes a short cited report.
- **Done when:** The agent produces a report from at least two documents, and you've logged every tool call it made.

### Day 25: Structured extraction at scale

- **Goal:** Turn documents into rows in Postgres you can trust.
- **Learn:** Re-read your Day 7 lab. Skim Claude docs, [Increase output consistency](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- **Do:** Capstone: user-defined extraction schemas (stored as JSON Schema), a `POST /documents/{id}/extract` endpoint, results with source page and a confidence flag, and a review table in React.
- **Done when:** Extraction runs on 5 documents, and every field links back to its page.

### Day 26: LangChain and LangGraph fundamentals

- **Goal:** Learn the most widely used agent framework on a small example before using it in the capstone.
- **Learn:**
  - [LangChain docs](https://docs.langchain.com/oss/python/langchain/overview): chat models, tools, and agents
  - [LangGraph docs](https://docs.langchain.com/oss/python/langgraph/overview): state, nodes, edges, conditional routing and checkpointers
- **Do:** `labs/26-langgraph`: rebuild your Day 21 tool loop as a LangGraph graph: an agent node, a tool node, and a conditional edge that loops until the model stops calling tools. Add a router node that sends greetings to a cheap path and document questions to the agent. Turn on LangSmith tracing.
- **Done when:** The graph gives the same answers as your hand-written loop, and you can explain each node from its LangSmith trace.

### Day 27: LangGraph workflow with a human in the loop

- **Goal:** Build a stateful workflow in LangGraph, the agent framework employers ask for most, with routing, a human approval step and tracing in LangSmith.
- **Learn:**
  - [LangGraph docs](https://docs.langchain.com/oss/python/langgraph/overview): state, nodes, edges, conditional routing and persistence
  - LangChain docs, [Human in the loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)
  - [LangSmith docs](https://docs.langchain.com/langsmith/home): traces, runs and cost tracking (free tier)
  - Re-read the workflow patterns in Building effective agents (prompt chaining, routing, orchestrator and workers)
- **Do:** `capstone/backend/workflows`: one LangGraph graph with two routes.
  - **Compare documents:** the user picks 2 or more documents and a question, and gets a side-by-side table with citations.
  - **Review extraction:** runs the Day 25 extraction, and when any field's confidence is low the graph pauses (`interrupt`) until a person approves or corrects it in the React review table. Only then is the row saved.
  - Turn on LangSmith tracing and look at one full run. In your notes, compare the LangGraph version with the hand-written tool loop from Day 21: what did the framework give you, and what did it cost?
- **Done when:** Comparison works on 3 document pairs, a low-confidence extraction waits for approval and resumes after it, and both show up as traces in LangSmith.

### Day 28: Agent memory

- **Goal:** Give agents short-term memory (within a conversation) and long-term memory (across conversations) without blowing up the context window.
- **Learn:** The memory pages of the [LangGraph docs](https://docs.langchain.com/oss/python/langgraph/overview) (checkpointers for threads, stores for long-term memory); re-read the memory section of Anthropic's [Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).
- **Do:** In the capstone's LangGraph workflow, persist conversation threads in Postgres so a user can come back to a thread. Add a long-term store of user preferences (for example "always answer in a table"). Summarise threads longer than your token budget, using your Day 6 `build_context` ideas.
- **Done when:** A preference set in one conversation is applied in a new one, and a 40-turn conversation stays under budget.

### Day 29: Multi-agent systems

- **Goal:** Know the multi-agent patterns, what they cost, and when one agent is enough.
- **Learn:** Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system); the multi-agent pages of the [LangGraph docs](https://docs.langchain.com/oss/python/langgraph/overview) (supervisor and handoffs).
- **Do:** `labs/29-multi-agent`: build a supervisor with two workers (a researcher that uses web or document search, and a writer) in LangGraph. Run the same 5 tasks with a single agent and with the team. Compare quality, tokens and time.
- **Done when:** A table shows when the team beat the single agent and what it cost.

### Day 30: Mini project 3, multi-agent content team

- **Goal:** Turn the multi-agent lab into a small product that automates a real workflow end to end.
- **Do:** `projects/03-content-team`: given a topic and a target audience, a team of agents researches it (web search plus your documents), drafts a LinkedIn post and a short blog outline, has a reviewer agent check facts against sources, and stops for your approval before marking anything final. Track cost per run.
- **Done when:** It produces 3 approved drafts with sources, and you use one of them for the next post.

### Day 31: Checkpoint, agents complete

- **Goal:** Agents and tools wrapped up, and the phase caught up.
- **Do:** Catch up (Days 27 and 30 are the heaviest in this phase). Update the capstone README. Write the phase summary. Tag `phase-3`.
  - **Career:** publish a post from your content team (Day 30), saying it was drafted by your own multi-agent system.
- **Done when:** `phase-3` is tagged and the post is live.

---

## Phase 4: Quality and safety (Days 32 to 38)

### Day 32: Evaluating RAG

- **Goal:** Measure answer quality, not just retrieval.
- **Learn:** [Ragas docs](https://docs.ragas.io) on faithfulness, answer relevancy and context precision. Bring what you learned about evals in the FDE roadmap.
- **Do:** Extend your golden set with expected answers. Score faithfulness and correctness with an LLM judge (local model, with Claude as a spot check). Store results in an `eval_runs` table.
- **Done when:** One command prints scores for the current version, and you've read 5 failures by hand.

### Day 33: Evaluating agents

- **Goal:** Measure agents, not just answers: did it pick the right tools, in a sensible order, and finish the task?
- **Learn:** Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents); the agent evaluation pages of the [Ragas docs](https://docs.ragas.io).
- **Do:** Write 15 agent test cases for the capstone workflows (compare documents, review extraction) with the expected tools and outcome. Score task success, tool-call accuracy, number of steps and cost. Run each case 3 times to see how consistent the agent is.
- **Done when:** One command prints agent scores, and you've fixed at least one failure you found.

### Day 34: Observability and tracing

- **Goal:** See every step of every request: prompt, retrieved chunks, tokens, latency.
- **Learn:** [Langfuse docs](https://langfuse.com/docs) (it can be self-hosted with Docker), or [Arize Phoenix](https://arize.com/docs/phoenix). You already have LangSmith on the LangGraph workflow from Day 27, so note how the two compare.
- **Do:** Trace `/ask`, `/extract` and the agent workflow. Add a simple dashboard: p50 and p95 latency and tokens per request.
- **Done when:** You can open one slow request and see which step was slow.

### Day 35: Guardrails and security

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

### Day 36: Mini project 4, text-to-SQL analyst (build)

- **Goal:** Build an agent that answers business questions over Postgres safely. This plays straight to your SQL strength and is a common enterprise ask.
- **Do:** `projects/04-text-to-sql`: load a public sample database (for example the Pagila or Chinook dataset) into Postgres. Build an agent with tools to list tables, describe a table, run a query and draw a chart. Give it a read-only database role and a statement timeout. Show the SQL next to every answer in a small React page.
- **Done when:** It correctly answers 10 of 15 questions you wrote, including 3 that need joins.

### Day 37: Mini project 4, text-to-SQL analyst (evals and guardrails)

- **Goal:** Make the analyst trustworthy with the skills from this phase.
- **Do:** Build a golden set of 30 questions with expected results (compare result sets, not SQL text). Add guardrails: block anything but `SELECT`, limit rows, refuse questions about columns marked sensitive, and catch prompt injection hidden in data. Trace it, and add a self-correction step that retries when a query errors.
- **Done when:** Accuracy on the golden set is in the README, every guardrail has a test, and the 15 attacks from your red-team set (adapted) fail.

### Day 38: Checkpoint, quality and safety

- **Goal:** Catch up and turn what you've learned into something others can use.
- **Do:** Catch up. Write the phase summary. Tag `phase-4`.
  - **Career:** write a longer blog post (on LinkedIn, Medium or your own site) explaining one topic you now know well, such as "How I evaluate a RAG system" or "Guardrails for a text-to-SQL agent". Writing for non-experts builds the stakeholder-communication skill that AI engineer job posts ask for.
- **Done when:** `phase-4` is tagged and the blog post is live.

---

## Phase 5: Optimisation and models beyond the API (Days 39 to 45)

### Day 39: Performance and cost

- **Goal:** Make the capstone fast and cheap, with numbers.
- **Learn:** Claude docs, [Prompt caching](https://docs.claude.com/en/docs/build-with-claude/prompt-caching); read about semantic caching (cache by meaning, not exact text).
- **Do:**
  - **Semantic cache:** embed each question, and when a new one is close enough to a cached one (pick the threshold from your golden set), return the cached answer. Store it in Postgres with pgvector.
  - **Model cascading:** answer with the small local model first, and escalate to a larger model or Claude only when the answer has no citations or a low self-rated confidence. Log which tier answered.
  - **Rate limiting:** limit requests per user and per minute on `/ask` and `/extract`, and return a clear error when the limit is hit.
  - Batch embeddings during ingestion.
- **Done when:** A table shows latency, quality and the share of requests answered by each tier, and you've kept only the changes that paid off.

### Day 40: Serving open models

- **Goal:** Understand what happens between a model file and an API, and what a production inference server gives you.
- **Learn:** Read about quantization levels (Q4, Q8, FP16) and GGUF; skim the [vLLM docs](https://docs.vllm.ai) on its OpenAI-compatible server, continuous batching and paged attention.
- **Do:** `labs/40-serving`: benchmark two quantizations of the same model in Ollama on your golden set (quality vs speed vs memory). On a free Colab GPU, serve a small model with vLLM and load-test it and Ollama with 20 concurrent requests. Record throughput and latency.
- **Done when:** A table shows the trade-offs, and you can explain why vLLM handles concurrency better.

### Day 41: Open models and fine-tuning

- **Goal:** Find and run models from Hugging Face, understand LoRA and QLoRA, and know when fine-tuning beats prompting or RAG.
- **Learn:**
  - [Hugging Face LLM course](https://huggingface.co/learn/llm-course), chapter 1 and the first half of chapter 2
  - [Unsloth docs](https://docs.unsloth.ai), the fine-tuning guide for beginners
- **Do:** `labs/41-finetune`: on a free Colab GPU, LoRA-tune a small model from Hugging Face on 200 examples of your Day 25 extraction format. Compare it with prompting the base model on 20 held-out examples.
- **Done when:** You have a before and after table, and a written view on whether it was worth it.

### Day 42: Synthetic data, distillation and preference tuning

- **Goal:** Know how teams create training and eval data with LLMs, and what comes after supervised fine-tuning.
- **Learn:** Hugging Face [TRL docs](https://huggingface.co/docs/trl) overview of SFT and DPO; read about distillation (a large model teaching a small one).
- **Do:** `labs/42-synthetic-data`: use Claude to generate 300 varied, labelled examples for your extraction task, filter them with validation rules and an LLM judge, and check for duplicates. Use them to grow your fine-tuning set from Day 41 and your eval set. Write a half-page note on when DPO would help your project.
- **Done when:** The filtered dataset and its quality checks are in the repo, and your eval set has at least 50 more cases.

### Day 43: Mini project 5, DSPy

- **Goal:** Try declarative prompting: describe what you want and let an optimizer find the prompt.
- **Learn:** [DSPy docs](https://dspy.ai): signatures, modules, and optimizers.
- **Do:** `projects/05-dspy-extraction`: rebuild your extraction step as a DSPy module running on a local model. Use your golden set as the metric and run an optimizer. Compare it with your hand-written prompt on held-out examples.
- **Done when:** A before and after table is in the README, with a view on whether you'd use DSPy in production.

### Day 44: Mini project 6, voice assistant

- **Goal:** Add speech to your toolkit: speech-to-text, an LLM in the middle, and text-to-speech, with latency you can live with.
- **Learn:** [faster-whisper](https://github.com/SYSTRAN/faster-whisper) for local speech-to-text and [Piper](https://github.com/rhasspy/piper) for local text-to-speech; read about voice activity detection and streaming.
- **Do:** `projects/06-voice-assistant`: a push-to-talk web page that sends audio to FastAPI, transcribes it, asks the capstone's `/ask` endpoint, and speaks the answer back. Measure time to first audio.
- **Done when:** You can ask your documents a question out loud and hear a cited answer, and the README reports latency per stage.

### Day 45: Checkpoint, open-source start

- **Goal:** Catch up, and take a first step into open source.
- **Do:** Catch up. Write the phase summary. Tag `phase-5`.
  - **Career:** pick a library you've used (Docling, LangGraph, Ragas, pgvector, DSPy, an MCP SDK) and find a "good first issue". Reproduce it locally and comment on the issue with what you found.
- **Done when:** `phase-5` is tagged and you've commented on an issue.

---

## Phase 6: Full-stack AI and cloud (Days 46 to 52)

### Day 46: Mini project 7, TypeScript AI app

- **Goal:** Build AI features in the JavaScript stack you already know. Many AI product teams ship in TypeScript.
- **Learn:** [AI SDK docs](https://ai-sdk.dev/docs/introduction): text generation, streaming UI, tool calling and structured output.
- **Do:** `projects/07-ts-chat`: a Next.js or Vite + Node chat app with streaming responses, two tools (one calls your capstone API), structured output rendered as a card, and the provider switchable between Ollama and Claude.
- **Done when:** The app streams answers, calls tools and renders a structured card, and the README compares the developer experience with Python.

### Day 47: Cloud fundamentals (Azure)

- **Goal:** Know the cloud basics that AI engineer roles expect. Azure is used here because it leads in many AI job posts; check the roles you want, and use the AWS equivalents in brackets if they ask for AWS.
- **Learn:** Microsoft Learn, the [Azure Fundamentals (AZ-900)](https://learn.microsoft.com/en-us/training/courses/az-900t00) learning paths: subscriptions, resource groups, regions, storage, identity and access (IAM, managed identities) [AWS: accounts, regions, S3, IAM roles].
- **Do:** Create a free account, set a budget alert first, then use the Azure CLI to create a resource group, a storage account and a Key Vault, and give a managed identity access to both. Write it as a script so you can recreate and delete everything.
- **Done when:** One script creates the resources and one deletes them, and your notes map each Azure service to its AWS equivalent.

### Day 48: Deploying to the cloud

- **Goal:** Deploy a containerised AI service the way most teams do.
- **Learn:** Azure Container Apps, Azure Functions and App Service, and when to use each [AWS: App Runner or ECS, Lambda, Elastic Beanstalk]. Read the [Container Apps overview](https://learn.microsoft.com/en-us/azure/container-apps/overview).
- **Do:** Deploy `projects/01-semantic-search` to Azure Container Apps, pulling secrets from Key Vault. Add a timer-triggered Azure Function that re-indexes new content nightly. Push images from GitHub Actions.
- **Done when:** The search page works at a public URL, re-indexing runs on its schedule, and nothing secret is in the repo.

### Day 49: Hosted models and agent platforms

- **Goal:** Use the cloud's own model and agent services, and know when they're worth it over self-hosting or calling a provider directly.
- **Learn:** [Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/what-is-azure-ai-foundry) (model catalogue, Azure OpenAI, agent service) [AWS: [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html) and [Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)]. Claude is available on Microsoft Foundry and on Amazon Bedrock.
- **Do:** Point the capstone's model client at a hosted model through the cloud service, and run your golden set against it. Deploy one small agent on the cloud's agent service.
- **Done when:** A table compares the hosted model with your local and direct-API results on quality, latency and cost.

### Day 50: Kubernetes for AI services

- **Goal:** Understand how AI services scale on Kubernetes, enough to work with a platform team.
- **Learn:** Kubernetes basics (pods, deployments, services, autoscaling); the [AKS quickstart](https://learn.microsoft.com/en-us/azure/aks/learn/quick-kubernetes-deploy-cli) [AWS: EKS].
- **Do:** Deploy the capstone backend to a small AKS cluster (or to `kind` locally to save credits) with a deployment, a service, health checks, a horizontal pod autoscaler, and secrets from Key Vault. Load-test it and watch it scale. Delete the cluster afterwards.
- **Done when:** You've watched the autoscaler add pods under load, and your notes explain when you'd choose Kubernetes over Container Apps.

### Day 51: LLMOps pipelines

- **Goal:** Treat prompts, models and evals like code: versioned, tested and released through a pipeline.
- **Learn:** Read about prompt versioning, eval gates and canary releases for LLM apps; skim [Azure Machine Learning pipelines](https://learn.microsoft.com/en-us/azure/machine-learning/concept-ml-pipelines) and its monitoring [AWS: SageMaker Pipelines].
- **Do:** Move the capstone's prompts into versioned files. Extend CI so a prompt or model change runs the eval and red-team suites and fails if scores drop beyond a threshold. Add a release step that tags the prompt version in every trace.
- **Done when:** A deliberately worse prompt fails CI, and traces show which prompt version answered.

### Day 52: Checkpoint, cloud done, open-source PR

- **Goal:** Catch up and finish your first contribution.
- **Do:** Catch up. Tear down any cloud resources you don't need. Write the phase summary. Tag `phase-6`.
  - **Career:** open a pull request for the issue you picked on Day 45, or for a docs fix you found while learning.
- **Done when:** `phase-6` is tagged and your PR is open.

---

## Phase 7: Production capstone (Days 53 to 57)

### Day 53: AI system design and product sense

- **Goal:** Design an AI system the way a senior engineer would in a design review or an interview: from the user's problem to the architecture, with numbers.
- **Learn:**
  - Chip Huyen, [Building a generative AI platform](https://huyenchip.com/2024/07/25/genai-platform.html)
  - Re-read the workflow vs agent section of [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- **Do:** Write `docs/system-design.md` for the capstone at 100 times the scale (say 50 users, 10,000 documents, 2,000 questions a day):
  - **Product:** who the user is, the job they need done, what success looks like (time saved, answer acceptance rate), and how the UI shows uncertainty and lets users correct the AI.
  - **Requirements:** latency and cost budgets per request, accuracy targets, data privacy.
  - **Architecture:** ingestion, retrieval, model routing (small local model first, Claude when needed), caching, fallbacks when a model is down, and the guardrails from Day 35.
  - **Self-host vs API:** cost, latency, privacy, quality and operations, with a recommendation.
  - **Numbers:** a back-of-the-envelope cost per 1,000 questions for an all-API design and a hybrid design.
- **Done when:** The doc fits on about two pages, has a diagram, and you could walk someone through it in 10 minutes.

### Day 54: Ship to the cloud

- **Goal:** Anyone can run it locally, it runs in the cloud, and CI keeps it working.
- **Learn:** Review your Phase 6 notes and scripts; this day reuses them on the full capstone.
- **Do:**
  - One `docker compose up` for the full stack locally.
  - CI from Day 51 (lint, unit tests, eval and red-team gates) green on `main`.
  - Deploy the backend and frontend to the cloud you picked, with managed Postgres (pgvector is available on Azure Database for PostgreSQL and on Amazon RDS). Without a GPU, run a small quantized model on CPU or point the model client at the cloud's hosted models. Keep secrets in Key Vault (or AWS Secrets Manager), and wire up the feedback and alerting you'll add tomorrow.
  - Set a budget alert, and tear the deployment down after you record the demo.
- **Done when:** CI is green on `main` and the app answers a question at a public URL.

### Day 55: Production feedback loop

- **Goal:** Learn from real use after launch: collect feedback, find failures and feed them back into evals.
- **Learn:** Read about online evaluation, user feedback signals and A/B testing for LLM features.
- **Do:** Add thumbs up or down with an optional comment to every answer. Store feedback with its trace. Add a weekly job that samples poor answers into a review queue, and a one-click "add to golden set". Set alerts on error rate, latency and cost per day. Run a small A/B test between two prompt versions.
- **Done when:** A bad answer can go from a thumbs down to a new golden-set case in under a minute, and alerts fire in a test.

### Day 56: Responsible AI, privacy and compliance

- **Goal:** Know the legal and ethical questions enterprise clients will ask, and answer them for your capstone.
- **Learn:** Read summaries of the [EU AI Act](https://artificialintelligenceact.eu/high-level-summary/), India's Digital Personal Data Protection Act 2023, and the [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework); check the licences of the open models you used.
- **Do:** Write `docs/responsible-ai.md` for the capstone: what data it stores and for how long, how users delete their data, where data is sent (local vs hosted models), PII handling, model licences, known failure modes and how users are told about them. Add a data-deletion endpoint.
- **Done when:** The document answers the questions a client's security review would ask, and deletion removes a document from every table, cache and index.

### Day 57: Case study, demo and post

- **Goal:** Explain what you built, why, and how well it works, to an engineer and to a non-technical stakeholder.
- **Do:**
  - Write `docs/case-study.md`: problem, architecture diagram, key decisions, eval results, failure analysis, cost per 1,000 questions, what's next. Update the README with the diagram and setup steps.
  - Record a 3-minute demo.
  - Publish a post on LinkedIn or X with the demo and the one lesson you'd share with another engineer.
- **Done when:** Someone who hasn't seen the project understands it from the case study alone, and the post is live.

---

## Phase 8: Career (Days 58 to 60)

### Day 58: Portfolio and resume

- **Goal:** Make everything you've built easy for a hiring manager to see in 2 minutes.
- **Do:** Write a top-level portfolio section in this repo's README: one line, one screenshot and one number for the capstone and each mini project. Pin the repos on GitHub. Update your resume and LinkedIn with AI engineering bullets that lead with results ("cut cost per answer 60% with semantic caching and model cascading"). Ask Claude to review both against 3 real AI engineer job posts.
- **Done when:** The portfolio section is live, and your resume has at least 5 bullets backed by numbers from your notes.

### Day 59: Interview practice

- **Goal:** Be ready for the three common AI engineer interview formats: AI system design, a take-home build, and a deep dive on your own project.
- **Learn:** Chip Huyen's book *AI Engineering* (O'Reilly, 2025) is the best single reference; skim the chapters on evaluation and architecture.
- **Do:**
  - **System design:** do two 45-minute mock designs out loud, using Claude as the interviewer: "a support assistant over 1 million help articles" and "an agent that processes invoices for 500 companies". Use your Day 53 template.
  - **Take-home:** set a 90-minute timer and build a small RAG or agent app from a fresh prompt, with a README and one eval.
  - **Deep dive:** prepare 3 stories from your capstone: a hard bug, a trade-off you made, and a result you measured.
- **Done when:** Notes from both mocks, the take-home repo and the 3 stories are in `notes/`.

### Day 60: Checkpoint and retrospective

- **Do:** Tag `v1.0`. Re-score yourself on the [skills map](AI_Engineer_Skills_Map.md) and compare with Day 1. Write a retro: what stuck, what didn't, and which of the topics under **After the roadmap** to take on next.
- **Done when:** `v1.0` is tagged and the retro is in `notes/day-60.md`.

---

## After the roadmap

Worth doing next, once the capstone is live:

- **Go deeper on one area** that the job posts you want ask for most: agents, RAG and search, LLMOps, or fine-tuning.
- **Keep contributing** to the open-source project from Day 52.
- **Cloud certification:** Azure AI Engineer Associate (AI-102) or AWS Certified Machine Learning Engineer, if the roles you want list them.
- **ML depth:** Andrej Karpathy's [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) course, to build a small GPT from scratch.

---

## Portfolio outcomes

By Day 60 this repo should back: the capstone tagged `v1.0` and live in the cloud, with eval and red-team suites in CI, tracing, a system design doc, a responsible AI doc and a case study; seven mini projects, each with a measured result; a 3-minute demo video; four public posts, including a long-form blog post; an open-source pull request; and 60 daily notes that show the path.
