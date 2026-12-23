# Mini projects

Small, complete projects in areas the capstone doesn't reach. Each lives in `projects/NN-name/` and ships with a README that has a one-line pitch, a screenshot or recording, how to run it, and one measured result.

| # | Day | Folder | Project | Area | Done when |
| --- | --- | --- | --- | --- | --- |
| 1 | 9 | `01-semantic-search` | Semantic search engine on Qdrant, later deployed to the cloud on Day 48 | Embeddings, vector databases | Search page returns sensible results; README compares it with keyword search |
| 2 | 23 | `02-mcp-public-api` | MCP server wrapping a public API you actually use | Tools, MCP | Claude completes a 3-step task with your tools; one-command install |
| 3 | 30 | `03-content-team` | Multi-agent team that researches, drafts, fact-checks and waits for your approval | Multi-agent, human in the loop | 3 approved drafts with sources and cost per run |
| 4 | 36 to 37 | `04-text-to-sql` | Analyst agent over a sample Postgres database, read-only and guarded | Agents over data, evals, guardrails | Golden-set accuracy in the README; every guardrail tested |
| 5 | 43 | `05-dspy-extraction` | Extraction rebuilt in DSPy and optimised against your golden set | Declarative prompting | Before and after table against your hand-written prompt |
| 6 | 44 | `06-voice-assistant` | Push-to-talk assistant over the capstone with local speech models | Speech, latency | Spoken question gets a spoken, cited answer; latency per stage reported |
| 7 | 46 | `07-ts-chat` | Streaming chat app with tools and structured output in TypeScript | AI in the JS stack | Streams, calls tools, renders a structured card; provider switchable |
