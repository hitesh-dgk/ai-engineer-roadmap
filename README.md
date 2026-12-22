# ai-engineer-roadmap

A 60-day, learn-and-build journey from senior full-stack engineer to AI engineer, aiming for both depth and breadth. Every day I learn one part of the AI ecosystem and prove it in code. The depth comes from one capstone, a document intelligence platform that gets measured, secured, optimised and deployed. The breadth comes from seven mini projects, a cloud phase and a career track. It runs alongside my 30-day FDE roadmap, which builds one agent in depth, so this plan covers the rest of the field.

## The plan

- [60-day study plan](docs/AI_Engineer_Study_Plan.md)
- [AI engineer skills map](docs/AI_Engineer_Skills_Map.md): ten core skill areas across Foundation, Build and Production, plus cloud and career (score yourself on Day 1 and Day 60)
- [Capstone spec](capstone/README.md)
- [Mini projects](projects/README.md)
- [Progress checklist](PROGRESS.md)

Every day has a goal, resources to read first, a hands-on task and a done check. Plan on 1.5 to 2 focused hours a day. Days 10, 20, 31, 38, 45 and 52 are checkpoints for catching up, each with a small career task.

## The eight phases

| Phase | Days | Goal | Capstone milestone |
| --- | --- | --- | --- |
| 1. Foundations | 1 to 10 | How LLMs work, where they beat classical ML, prompts, context, structured output, model choice | Running skeleton: upload and list PDFs |
| 2. RAG | 11 to 20 | Parsing, retrieval from basic to advanced, grounded answers, multimodal, measured | Grounded Q&A with citations over text, tables and images |
| 3. Agents and tools | 21 to 31 | Tool loops, MCP, Agent SDK, LangGraph, memory, human in the loop, multi-agent | Extraction with human review, LangGraph workflows with memory |
| 4. Quality and safety | 32 to 38 | Evals for RAG and agents, tracing, guardrails and red-teaming | Eval and red-team suites, tracing |
| 5. Optimisation and models | 39 to 45 | Cost and latency, serving, fine-tuning, synthetic data, DSPy, voice | Semantic cache, model cascading, rate limits |
| 6. Full-stack AI and cloud | 46 to 52 | TypeScript AI, Azure (or AWS), deployment, hosted models, Kubernetes, LLMOps pipelines | Eval-gated CI with versioned prompts |
| 7. Production capstone | 53 to 57 | System design, cloud deployment, feedback loop, responsible AI, case study | v1.0 live in the cloud |
| 8. Career | 58 to 60 | Portfolio, resume, interview practice, retrospective | Portfolio README |

## Mini projects

| # | Project | Area |
| --- | --- | --- |
| 1 | Semantic search engine on Qdrant | Embeddings, vector databases |
| 2 | MCP server for a public API | Tools, MCP |
| 3 | Multi-agent content team | Multi-agent systems, human in the loop |
| 4 | Text-to-SQL analyst | Agents over data, evals, guardrails |
| 5 | DSPy-optimised extraction | Declarative prompting |
| 6 | Voice assistant | Speech-to-text, text-to-speech |
| 7 | TypeScript AI chat app | AI in the JavaScript stack |

## Stack

- **Models:** local models through Ollama for chat, embeddings and vision; Claude through the Claude Agent SDK on my Claude plan for agents, synthetic data and as a strong-model baseline; a free Colab GPU for vLLM and fine-tuning
- **Backend:** Python 3.12, FastAPI, Pydantic
- **Data:** PostgreSQL 16 with pgvector and full-text search; Qdrant for mini project 1
- **Frontend:** React (Vite + TypeScript); the AI SDK for mini project 7
- **Agent frameworks:** hand-written tool loops first, then the Claude Agent SDK, LangGraph and DSPy
- **Ops:** Docker Compose, GitHub Actions, LangSmith and Langfuse for tracing, Azure (or AWS) with Kubernetes for deployment

## Repository layout

```
.
├── docs/            Study plan, skills map, system design, responsible AI, case study
├── labs/            One folder per daily experiment (labs/NN-name/)
├── projects/        Seven mini projects (projects/NN-name/)
├── capstone/        The document intelligence platform
├── notes/           Daily progress log (copy TEMPLATE.md each day)
├── PROGRESS.md      Day-by-day checklist
├── LICENSE
└── README.md
```

## Progress

Daily notes live in [notes/](notes/). Start each day by copying [notes/TEMPLATE.md](notes/TEMPLATE.md) to `notes/day-NN.md`, then tick the day in [PROGRESS.md](PROGRESS.md).

## Portfolio outcomes

By Day 60 this repo should back: the capstone tagged `v1.0` and live in the cloud, with eval and red-team suites in CI, tracing, a system design doc, a responsible AI doc and a case study; seven mini projects, each with a measured result; a 3-minute demo video; four public posts, including a long-form blog post; an open-source pull request; and 60 daily notes.

## License

[MIT](LICENSE)
