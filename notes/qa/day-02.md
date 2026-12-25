# Day 02 Q&A: Tokens, context windows and sampling

The day's summary and results are in [day-02.md](../day-02.md).

**How to revise:** Read each question, explain the answer aloud in your
own words, then open the model answer to compare.

## 1. What is a token, and why can the same sentence cost more in Hindi than in English?

A token is a piece of text---sometimes a whole word, part of a word, or
even a punctuation mark---that the model processes as a numerical ID.
Tokenizers are trained to recognise common text patterns. If a language
is less represented in the tokenizer's training data, its words may be
split into more, smaller pieces.

Tokens are also the units used to measure how much text a model
processes. Many LLM providers use input and output token counts to
calculate API costs.

In my test, the same sentence used 17 tokens in English and 27 in Hindi
with Llama, while GPT's tokenizer used 16 tokens for both languages.


## 2. Is the gap between Hindi and English the same for Llama and GPT?


No. The difference depends on the tokenizer used by each model. In my
test, English required 17 tokens with Llama and 16 with GPT. 
Hindi required 27 tokens with Llama but only 16 with GPT.

This suggests that GPT's tokenizer represents this Hindi sentence more
efficiently in this particular test. GPT's `o200k_base` tokenizer has
around 200,000 vocabulary entries, while the Llama tokenizer I tested
has around 128,000. However, vocabulary size alone does not determine
how well a tokenizer handles a language.

Therefore, I should use the tokenizer that matches the model I plan to
call when estimating token usage and API costs.


## 3. Why might a model struggle with "how many r's are in strawberry"?


An LLM processes text as tokens, not as a sequence of individual
letters. A tokenizer may split the word "strawberry" into larger chunks,
such as `st`, `raw` and `berry`, with each chunk represented by a token
ID. The model therefore does not automatically treat the word as
separate letters when answering a spelling question. To answer reliably,
it may need to break the word into characters or use a tool that can
inspect the spelling directly.


## 4. If `tiktoken` is for GPT, which tokenizer does Ollama need?


Ollama generally does not need me to install a separate tokenizer. It
uses the tokenizer associated with the model it runs, which is included
in or packaged with the model's files and metadata. When I send a
prompt, Ollama tokenizes it before passing it to the model. It also
reports usage information, such as `prompt_eval_count`, which tells me
how many prompt tokens were processed. I used `tiktoken` to inspect GPT
tokenization and compare it with the counts from Ollama.


## 5. What is the difference between temperature, top-k and top-p?


Temperature controls how strongly the model favours high-probability
tokens. A lower temperature makes the most likely tokens more dominant,
while a higher temperature makes the probability distribution flatter
and allows less likely tokens to be selected more often.

Top-k and top-p filter the possible next tokens before selection. Top-k
keeps a fixed number of the highest-probability tokens. Top-p keeps the
smallest group of tokens whose combined probability reaches the chosen
threshold.

For example, if the top token probabilities are 42%, 14% and 11%,
`top_k 3` keeps all three. With `top_p 0.5`, the first two tokens are
enough because their combined probability is 56%.


## 6. At temperature 1.2, what changed when I added `top_k 3` or `top_p 0.5`, and why?


The outputs became less varied because top-k and top-p removed
lower-probability choices before the model selected the next token. In
my test, I initially got five different names from five attempts. After
applying the filters, I got three different names, with several outputs
resembling "Brewhaven". Less likely token choices that could lead to
unusual names were excluded, reducing variation. The exact result can
still depend on the model, prompt and sampling settings.


## 7. Which temperature would I use to extract invoice totals, and does it guarantee the right total?


I would start with a low temperature, often 0, because invoice
extraction should be consistent rather than creative. However,
temperature 0 does not guarantee that the extracted total is correct. If
the model misreads a number or misunderstands the invoice, it may
produce the same incorrect answer consistently. I should validate the
result---for example, check whether the line-item amounts, taxes and
other charges add up to the stated total---and use human review for
uncertain cases.


## 8. Does temperature 0 make the output correct?


No. Temperature 0 makes generation more deterministic by favouring the
highest-probability next token at each step. This can make the output
more repeatable, but it does not make the model's answer factually
correct. In my secret-code test, the model still returned `300`, even
though that answer was made up. The model can confidently repeat a
mistake when the information is missing or misunderstood.


## 9. What happens when a prompt is longer than the context window, and how would I catch it?


When a prompt exceeds the model or server's context limit, the request
may fail, or part of the prompt may be truncated, depending on the
implementation and settings. In my Ollama test, the response indicated
that 1,026 of the expected 4,253 prompt tokens were evaluated, and the
model then produced an answer without the full context.

I can reduce this risk by counting tokens with the correct tokenizer
before sending the request, checking the server's context settings, and
comparing the expected prompt size with usage information such as
`prompt_eval_count` after the call. I should also check for truncation
rather than assuming the request included everything.


## 10. What could go wrong when sending long PDFs to a model, and how would the code catch it?


A long PDF may exceed the model's context window, causing the input to
be rejected or truncated. Even if the entire document fits, the model
may overlook important details or misunderstand tables and figures.
Sending the full document can also increase token usage and API cost.

I would extract the PDF's text, count tokens using the tokenizer for the
target model, and check that the content fits within the available
context limit. After the request, I would inspect the token-usage
information for signs of truncation. For larger documents, I would split
the content into meaningful chunks and use retrieval-augmented
generation (RAG) to send only the sections relevant to the user's
question.


## 11. Why did the model miss the secret code at the end of the prompt?


At first, I thought Ollama had truncated the prompt and removed the
secret code. I then tested the prompt without truncation, but the model
still failed to find the code at the end. When all 4,253 tokens were
processed, the model found the code near the beginning but missed the
one near the end.

This showed me that fitting the full prompt inside the context window
does not guarantee that the model will pay equal attention to every part
of it. The exact reason for the failure still needs further
investigation. In Day 6, I will test how the position of information
affects the model's ability to retrieve it.


