# ai-engineer-roadmap

A 30-day, learn-and-build journey from senior full-stack engineer to AI engineer. Every day I learn one part of the AI ecosystem, prove it in a small lab, and add it to one capstone: a document intelligence platform with grounded Q&A, structured extraction, MCP, evals and tracing. It runs alongside my 30-day FDE roadmap, so it spends its time on what that plan doesn't cover: how models work, context engineering, local and open models, RAG, MCP, guardrails and security, LLMOps, fine-tuning, and AI system design.

## The plan

- [30-day study plan](docs/AI_Engineer_30Day_Study_Plan.md)
- [AI engineer skills map](docs/AI_Engineer_Skills_Map.md): ten skill areas across Foundation, Build and Production (score yourself on Day 1 and Day 30)
- [Capstone spec](capstone/README.md)
- [Progress checklist](PROGRESS.md)

Every day has a goal, resources to read first, a hands-on task and a done check. Plan on 1.5 to 2 focused hours a day. Days 7, 14, 21 and 30 are checkpoints for catching up.

## The four phases

| Phase | Days | Goal | Capstone milestone |
| --- | --- | --- | --- |
| Week 1 | 1 to 7 | How LLMs work, prompt and context engineering, reliable structured output | Running skeleton: upload and list PDFs |
| Week 2 | 8 to 14 | PDF parsing, retrieval that finds the right passage, answers that cite it | Grounded Q&A with page citations |
| Week 3 | 15 to 21 | Tools, MCP, the Agent SDK, LangGraph with a human in the loop, extraction, multimodal RAG | Extraction with human review, MCP server, LangGraph workflow |
| Final week | 22 to 30 | Evals, tracing, guardrails and security, cost (semantic cache, cascading), fine-tuning, system design, then ship to the cloud | v1.0 deployed, with red-team suite, CI, system design and case study |

## Stack

- **Models:** local models through Ollama for chat, embeddings and vision; Claude through the Claude Agent SDK on my Claude plan for agents and as a strong-model baseline
- **Backend:** Python 3.12, FastAPI, Pydantic
- **Data:** PostgreSQL 16 with pgvector and full-text search
- **Frontend:** React (Vite + TypeScript)
- **Agent frameworks:** hand-written tool loops first, then the Claude Agent SDK and LangGraph
- **Ops:** Docker Compose, GitHub Actions, LangSmith and Langfuse for tracing, Azure or AWS for deployment

## Repository layout

```
.
├── docs/            Study plan, skills map, decision guides, case study
├── labs/            One folder per daily experiment (labs/NN-name/)
├── capstone/        The document intelligence platform
├── notes/           Daily progress log (copy TEMPLATE.md each day)
├── PROGRESS.md      Day-by-day checklist
├── LICENSE
└── README.md
```

## Progress

Daily notes live in [notes/](notes/). Start each day by copying [notes/TEMPLATE.md](notes/TEMPLATE.md) to `notes/day-NN.md`, then tick the day in [PROGRESS.md](PROGRESS.md).

## Portfolio outcomes

By Day 30 this repo should back: the capstone tagged `v1.0` with CI and a cloud deployment, an eval report with numbers, a red-team suite, a system design doc, a case study, a 3-minute demo video, two public posts, and 30 daily notes.

## License

[MIT](LICENSE)
