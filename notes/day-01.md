# Day 01: The AI ecosystem map and local setup

| Date | Phase | Time spent | Lab |
| --- | --- | --- | --- |
| 2026-12-23 | 1. Foundations | 3 hours | [`labs/01-hello-llm`](../labs/01-hello-llm) |

Questions and model answers: [qa/day-01.md](qa/day-01.md)

## Goal

Know the main layers of the AI stack and have a local model answering me.

## In one line

An LLM is a stateless function that predicts the next token. Everything else, including memory, is built around it by the application.

## Key ideas

- **Next-token prediction:** the model gives every possible next token a probability, one is picked, and the loop repeats until the reply is finished.
- **Stateless:** the model keeps nothing between calls. A chat app resends the whole message history each time, so the model re-reads it.
- **Cost grows with the chat:** each turn pays for all the earlier turns again. Trimming, summarising and prompt caching reduce this.
- **Confident but wrong:** the model produces likely text and doesn't look facts up. RAG (Phase 2) addresses this.
- **VRAM decides which models run well:** a model is fastest when it fits fully on the GPU.

## Ecosystem map

| Layer | What it does | Closest thing I know | Examples |
| --- | --- | --- | --- |
| Model providers | Host models behind an API | A managed database service | Anthropic (Claude), OpenAI (GPT) |
| Open models | Weights I can download and run | A database file | Llama, Gemma |
| Inference servers | Load the weights and serve requests | The Postgres server | Ollama, vLLM |
| SDKs and frameworks | Call models, connect tools and steps | `pg` or an ORM | `openai`, LangGraph |
| Vector stores | Search by meaning | A special kind of index | pgvector, Qdrant |
| Evals and observability | Check quality and trace calls | Tests and monitoring | Langfuse, LangSmith |

## What I built

| File | What it shows |
| --- | --- |
| `body.json` | Request body for calling Ollama's REST API with `curl.exe` |
| `main.py` | The same prompt through the `ollama` and `openai` packages, with token counts and speed |
| `memory.py` | The same question with and without the chat history |

**Setup:** Windows laptop, NVIDIA RTX PRO 3000 Blackwell (12 GB VRAM), 64 GB RAM, Ollama 0.40.25, `llama3.2:3b`.

## Results

**Speed**

| Measurement | Tokens/sec | Note |
| --- | --- | --- |
| Very first run | 6.9 | Probably one-off warm-up; loading alone took 41.6 s |
| Later run, `ollama` package | 101.7 | Generation only |
| Later run, `openai` package | 16.2 | Whole request, using `localhost` |
| `openai` package with `127.0.0.1` | 101.6 | Whole request; about 6x faster, so `localhost` was the likely cause |

**Memory test:** "What is my name?"

| Request | Reply | Prompt tokens |
| --- | --- | --- |
| A: question only | Didn't know my name | 30 |
| B: history + question | "Your name is Hitesh." | 76 |

## Gotchas

- Ollama reports durations in nanoseconds, so divide by `1e9`.
- The OpenAI-style response has token counts but no timing. I measured it with `time.perf_counter()`, which covers the whole request and so gives a lower number.
- Ollama unloads an idle model after 5 minutes by default, so the next call is slower.
- On my Windows laptop, `localhost` added about 2 seconds per request. I use `127.0.0.1` in `base_url` instead.

## From the video

_Karpathy, [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g). My 3 takeaways:_

1. **How a model is made.** An LLM is a stateless function that predicts the next token. It is pretrained on a huge amount of text from the internet, then fine-tuned on example conversations so that it behaves like an assistant. A model has two files:
   - a **parameters file**, which holds the trained weights
   - a small **run file**, which uses those parameters to predict the next token
2. **Models don't store message history.** They keep nothing between calls. If I say "My name is Hitesh" in one call and ask "What is my name?" in the next, the model can't tell me. The application has to send the whole message history along with each new prompt. This increases the cost, because each turn pays for all the previous turns again.
3. **LLM security.** Two common attacks are:
   - **Jailbreak:** the user tricks the model into breaking its safety rules.
   - **Prompt injection:** instructions are hidden inside content the model reads, such as a PDF, and the model follows them instead of the user's request. It is hard to prevent because instructions and data reach the model as one stream of tokens.

## Done check

- [x] One script prints a model reply plus tokens per second and total tokens.

## Explain it back

**Q: If the model is stateless, how does a chat app remember my name?**
The app passes the earlier messages as context with every request, and the model reads my name there. That makes the context longer, uses more tokens and costs more.

## Open questions

-

## Next

Day 2: tokens, context windows and sampling.
