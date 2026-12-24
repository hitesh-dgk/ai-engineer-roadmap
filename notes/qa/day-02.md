# Day 02 Q&A: Tokens, context windows and sampling

The day's summary and results are in [day-02.md](../day-02.md).

**How to revise:** read a question, say the answer aloud, then open the model answer to compare.

## 1. What is a token, and why can the same sentence cost more in Hindi than in English?

<details>
<summary>Model answer</summary>

A token is a chunk of text, often a word or part of one, that the model sees as an ID. If a language was rarer in the text the tokenizer learned from, fewer of its chunks were merged, so its words split into more pieces. In my test, the same sentence took 17 tokens in English and 27 in Hindi on Llama, but 16 for both on GPT's newer tokenizer.

</details>

## 2. Is the gap between Hindi and English the same for Llama and GPT?

<details>
<summary>Model answer</summary>

No. English was 17 against 16 and code was 23 against 23, but Hindi was 27 against 16. Each model has its own vocabulary. GPT's `o200k_base` has about 200,000 entries against Llama's 128,000, and seems to cover Hindi better. So I always count with the tokenizer of the model I'm calling.

</details>

## 3. Why might a model struggle with "how many r's are in strawberry"?

<details>
<summary>Model answer</summary>

Because the model sees chunks, not letters. GPT's tokenizer splits "strawberry" into `st`, `raw` and `berry`, and the model gets one ID for each. The letters inside a chunk aren't directly visible to it.

</details>

## 4. If `tiktoken` is for GPT, which tokenizer does Ollama need?

<details>
<summary>Model answer</summary>

None. The tokenizer belongs to the model, not to Ollama, and it comes inside the model file. Ollama applies it to every prompt and reports the count as `prompt_eval_count`. We only used `tiktoken` to see the pieces and to compare two tokenizers.

</details>

## 5. What is the difference between temperature, top-k and top-p?

<details>
<summary>Model answer</summary>

Temperature reshapes the odds: low makes the likely tokens even more likely, and high gives unlikely ones a better chance. Top-k and top-p remove unlikely tokens before one is picked. Top-k keeps a fixed number, while top-p adapts to how sure the model is. With my numbers of 42%, 14% and 11%, `top_k 3` keeps three tokens and `top_p 0.5` keeps only two.

</details>

## 6. At temperature 1.2, what changed when I added `top_k 3` or `top_p 0.5`, and why?

<details>
<summary>Model answer</summary>

The output became less varied and more sensible. I went from 5 different names out of 5 to 3, mostly versions of "Brewhaven", because the unlikely tokens behind odd names like "Mind Boutempt" were removed.

</details>

## 7. Which temperature would I use to extract invoice totals, and does it guarantee the right total?

<details>
<summary>Model answer</summary>

Temperature 0, because extraction has one right answer and I don't want randomness. It doesn't guarantee the right total, because if the model misreads the invoice it repeats the same mistake. Correctness comes from checks, such as whether the line items add up to the total, plus human review.

</details>

## 8. Does temperature 0 make the output correct?

<details>
<summary>Model answer</summary>

No. Temperature 0 always picks the most likely token, which makes the output repeatable, not correct. In my secret code test at temperature 0, the model still replied `300`, which was made up.

</details>

## 9. What happens when a prompt is longer than the context window, and how would I catch it?

<details>
<summary>Model answer</summary>

Part of the prompt gets dropped, or the request fails, depending on the server. Ollama cut mine without any warning in the response: it read 1,026 of 4,253 tokens, and the model made up an answer. I catch it by counting tokens before the call, and by comparing `prompt_eval_count` with the expected count after it.

</details>

## 10. What could go wrong when sending long PDFs to a model, and how would the code catch it?

<details>
<summary>Model answer</summary>

The PDF may not fit and get cut silently, the model may miss facts even when it fits, and the cost rises with every page. I'd count tokens before the call, compare the count after it, and send only the relevant chunks with RAG.

</details>

## 11. Why did the model miss the secret code at the end of the prompt?

<details>
<summary>Model answer</summary>

I first suspected that Ollama's cut had removed it. I tested the same position with nothing cut, and it still failed, so the cut wasn't the cause. With the full 4,253 tokens read, the model found the code at the start but not at the end. The lesson is that fitting in the context window doesn't mean the model will find the answer. Why it failed is still open, and Day 6 tests position properly.

</details>
