# AI engineer skills map

What an AI engineer is expected to know, grouped into layers. An AI engineer builds products on top of models. They rarely train models from scratch, but they need enough of the theory to choose, adapt, debug and measure them.

Score yourself on Day 1 and again on Day 30: **0** never touched it, **1** read about it, **2** built something small, **3** shipped or could explain it in an interview.

The **Days** column shows where the 30-day plan covers each skill. **FDE** means the FDE roadmap goes deeper on it.

## 1. Foundations

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| How LLMs work | Explain tokens, embeddings, attention, pre-training and instruction tuning in plain words | 1 to 3 | | |
| Sampling and context | Know what temperature, top-p, max tokens and context limits do to output | 2 | | |
| Embeddings and similarity | Pick an embedding model and a distance metric, and explain why | 3, 10 | | |
| Model landscape | Compare closed models (Claude, GPT, Gemini) and open models (Llama, Qwen, Mistral, Gemma) on quality, cost, latency and licence | 1, 26 | | |

## 2. Building with models

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Prompt engineering | Role, instructions, examples, delimiters, step-by-step reasoning; test prompts against a dataset | 4 | | |
| Structured outputs | Schema-validated JSON with retries | 5, 18 | | |
| Streaming and UX | Stream tokens to a React UI; handle cancellation and errors | 13 | | |
| Multimodal | Use vision models on scans, diagrams and photos | 20 | | |

## 3. Retrieval and data

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Document parsing | Turn PDFs, including tables and scans, into clean text with structure | 7, 20 | | |
| Chunking | Choose a strategy and measure it | 9 | | |
| Vector databases | pgvector with HNSW; know the alternatives (Qdrant, Pinecone, Weaviate) | 10 | | |
| Hybrid search and reranking | Keyword + vector with RRF, then a cross-encoder | 11, 12 | | |
| Grounding and citations | Answers tied to sources; refuse when the sources don't say | 13 | | |

## 4. Tools and agents

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Tool calling | Write the tool loop by hand | 15 | | |
| MCP | Build and connect an MCP server | 16 | | |
| Agent frameworks | Claude Agent SDK; know when LangGraph or similar helps and when it's overhead | 17, FDE | | |
| Workflow vs agent | Pick the simplest pattern that works | 19, FDE | | |

## 5. Quality, safety and operations (LLMOps)

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Evals | Golden sets, retrieval metrics, LLM-as-judge, reading failures by hand | 14, 22, FDE | | |
| Observability | Trace prompts, tool calls, tokens and latency per request | 23 | | |
| Security | Prompt injection, data leakage, tool permissions (OWASP LLM Top 10) | 24 | | |
| Cost and latency | Caching, batching, model routing, quantization | 25, FDE | | |
| Deployment | Containers, CI with eval gates, config and secrets | 28 | | |

## 6. Models beyond the API

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Local inference | Run and size models with Ollama; understand GGUF and quantization | 1, 25 | | |
| Hugging Face | Find, load and run models with `transformers` | 26 | | |
| Serving | Know what vLLM and similar servers give you | 26 | | |
| Fine-tuning | LoRA and QLoRA basics; know when it beats prompting or RAG | 27 | | |

## 7. Product and communication

| Skill | What "good" looks like | Days | Day 1 | Day 30 |
| --- | --- | --- | --- | --- |
| Problem framing | Turn a vague ask into a measurable AI feature | 6, 29 | | |
| Decision writing | Explain trade-offs (self-host vs API, RAG vs fine-tune) in one page | 26, 29 | | |
| Demoing | Show the system and its limits in 3 minutes | 29 | | |

## Your existing strengths

Python, PostgreSQL, React, Node and 12+ years of shipping software already cover most of what separates a working AI product from a notebook demo: APIs, data modelling, UI, testing and deployment. This plan spends its time on the AI-specific layers above.
