# Day 02: Tokens, context windows and sampling

| Date | Phase | Time spent | Lab |
| --- | --- | --- | --- |
| 2026-12-24 | 1. Foundations | _fill in_ | [`labs/02-tokens-sampling`](../labs/02-tokens-sampling) |

Questions and model answers: [qa/day-02.md](qa/day-02.md)

## Goal

Explain what a token is, why context windows matter, and what temperature, top-p and top-k change.

## In one line

An LLM reads and writes tokens, picks each next one by probability, and can only use what fits in its context window. Fitting in the window still doesn't guarantee a correct answer.

## Key ideas

_One or two sentences each, in my own words._

- **Token:** a small unit of text that an LLM reads and generates, often a word or part of a word. Cost, speed and limits are all measured in tokens.
- **Tokenizer:** converts text into tokens and maps each one to a numerical ID, and turns the model's output IDs back into text. Each model family has its own, so counts differ.
- **Temperature:** controls how probability is spread among the candidate next tokens. Low makes the likely tokens even more likely, and high gives unlikely ones a better chance. It controls randomness, not accuracy.
- **Top-k and top-p:** both limit the candidate tokens before one is picked. Top-k keeps the k most likely tokens. Top-p keeps the smallest group whose cumulative probability reaches p, so it adapts to how sure the model is.
- **Context window:** the maximum number of tokens the model can handle at once, shared by the prompt, history and reply. If a prompt is too long, part of it can be dropped without any warning.

## What I built

| File | What it shows |
| --- | --- |
| `count_tokens.py` | Token counts for the same text on Llama and GPT tokenizers |
| `sampling.py` | How temperature, top-k and top-p change the output |
| `context.py` | What happens when a prompt is longer than `num_ctx` |

**Setup:** `llama3.2:3b` on Ollama 0.40.25, same laptop as Day 1.

## Results

**Token counts**

| Text | Characters | Llama tokens | GPT tokens (`o200k_base`) | Characters per Llama token |
| --- | --- | --- | --- | --- |
| English | 64 | 17 | 16 | 3.76 |
| Hindi (same meaning) | 52 | 27 | 16 | 1.93 |
| Code | 63 | 23 | 23 | 2.74 |

**Variation by setting:** "Invent a name for a coffee shop", 5 runs each

| Setting | Different names | Example |
| --- | --- | --- |
| Temperature 0 | 1 | Brewhaven |
| Temperature 0.7 | 4 | Brewhaven Studios |
| Temperature 1.2 | 5 | Mind Boutempt |
| Temperature 1.2 + `top_k` 3 | 3 | Café Ember & Co. |
| Temperature 1.2 + `top_p` 0.5 | 3 | Brewhaven Collective |

Temperature rows had top-k and top-p switched off. Five runs is a small sample.

**Finding a secret code in a list of notes:** temperature 0, one run each

| Notes | Code position | `num_ctx` | Prompt tokens | Tokens read | Reply |
| --- | --- | --- | --- | --- | --- |
| 50 | Start | 2,048 | 753 | 753 | `BLUE` (incomplete) |
| 65 | End | 2,048 | 963 | 963 | `NOT FOUND` (wrong) |
| 300 | Start | 2,048 | 4,253 | 1,026 | `300` (made up) |
| 300 | End | 2,048 | 4,253 | 1,026 | `NOT FOUND` (wrong) |
| 300 | Start | 8,192 | 4,253 | 4,253 | `BLUE-TIGER-42` (correct) |
| 300 | End | 8,192 | 4,253 | 4,253 | `NOT FOUND` (wrong) |

## Gotchas

- `ollama.chat` counted 25 more tokens than the text alone, because it adds the chat template. `client.generate(..., raw=True)` skips it.
- Ollama cut a prompt that was too long and the response had no warning. Comparing `prompt_eval_count` with the expected count catches it.
- Fitting in the context window doesn't mean the model will find the answer. With the code at the end, it failed even when nothing was cut.

## From the video

_Karpathy, [Let's build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE), first 45 minutes. My 3 takeaways:_

1. Tokens are fundamental unit, an atom of large language model
    Tokenization is the process of translating the string or text into sequence of tokens and vice-versa
2. Tokenization is at the heart of much wiredness of large languade models
    There are some complexities which comes from tokenization
    - Why can't LLM spell words?
    - Why can't LLM do simple string processing like reversing the string?
    and many others
3. The tokenizer is completely seperate, independent module from the LLM, it has its own training dataset of text, on which you train the vocabulary using the Bytes Pair Encoding algorithm

## Done check

- [x] A table in my notes shows token counts and variation per temperature.

## Explain it back

_Answer from memory in 2 or 3 sentences: the answer, how it works, then an example from my own results._

**Q1: What is a token, and why can the same sentence cost more in Hindi than in English?**

A token is a small unit of text, often a word or part of a word. Hindi can cost more because it was rarer in the text the tokenizer learned from, so its words split into more pieces. In my test, the same sentence took 17 tokens in English and 27 in Hindi on Llama, but 16 for both on GPT's tokenizer.

**Q2: What is the difference between temperature, top-k and top-p?**

Temperature controls how probability is spread among the candidate next tokens, while top-k and top-p limit which candidates are allowed. Top-k keeps the k most likely tokens, and top-p keeps the smallest group whose cumulative probability reaches p. At temperature 1.2 I got 5 different names out of 5, and adding either filter brought that down to 3.

**Q3: Does temperature 0 make the output correct?**

No. It picks the most likely token at each step, which makes the output repeatable, but the most likely token isn't necessarily the correct one. In my test at temperature 0, the model made up the answer `300`.

**Q4: What happens when a prompt is longer than the context window, and how would you catch it?**

The model can't process the whole prompt, so depending on the inference engine, part of it is cut or the request fails. Ollama read only 1,026 of my 4,253 tokens, with no warning in the response. I would count tokens before the call and compare `prompt_eval_count` with the expected count after it.


## Open questions

- Why did the model miss the code at the end of the prompt, even when nothing was cut? (Day 6 tests position properly.)

## Next

Day 3: transformers and embeddings, the intuition.
