# Day 01 Q&A: The AI ecosystem map and local setup

The day's summary and results are in [day-01.md](../day-01.md).

**How to revise:** Read each question, explain the answer aloud in your
own words, then open the model answer to compare.

## 1. How does a chat app remember my name if the model is stateless, and what does that do to the cost?

The model does not remember information between separate requests.
Instead, the chat application usually includes relevant earlier messages
in the next request, so the model can read my name again. In my test,
adding one earlier exchange increased the prompt from 30 to 76 tokens.
As the conversation grows, the input can become larger and more
expensive. We can manage this by trimming or summarising older messages,
and by using prompt caching when it is supported.


## 2. What is missing from the OpenAI-style response, and how did I get around it?


The response provides token-usage information but does not necessarily
include the end-to-end time I want to measure. I measured the request
duration in my own code to understand how long the request takes from
the application's point of view. Ollama also provides timing metrics
such as `eval_duration`, which help measure the time spent generating
tokens. Comparing these measurements helped me identify roughly two
seconds of overhead associated with the request path through
`localhost`, rather than assuming all the delay came from model
generation.


## 3. What two files make up a model such as Llama 2?


Conceptually, running a model involves two main parts: the trained model
parameters (weights) and the software that loads those weights and
performs inference. The weights contain what the model learned during
training, while the inference code defines how those weights are used to
generate predictions. For example, a Llama 2 70B model can require
roughly 140 GB for its weights in a full-precision representation, while
the inference implementation is much smaller. In practice, models may be
distributed across several files and use different weight formats or
quantisation levels.


## 4. What is the difference between pretraining and fine-tuning?


Pretraining teaches a model general language patterns and knowledge by
training it on a very large collection of data, commonly using a
next-token prediction objective. Fine-tuning continues training on a
smaller, more focused dataset to adapt the model's behaviour---for
example, to follow instructions or respond in a particular style.
Fine-tuning does not automatically make a model an assistant, but
instruction fine-tuning can help it behave like one. If I want a model
to answer using information from my own documents, RAG is often a good
first approach because it retrieves relevant content at query time
instead of requiring the model to learn those facts through training.


## 5. What is prompt injection, and why is it hard to prevent?


Prompt injection is an attack in which untrusted content contains
instructions that try to override or manipulate the instructions given
by the application or user. Those instructions may be typed directly by
a user or hidden inside content the model is asked to process, such as a
PDF or web page. It is difficult to prevent completely because the model
processes both instructions and supplied content as tokens, and may not
reliably distinguish trusted instructions from untrusted text. Unlike
traditional SQL injection, there is no universal parameterisation
technique that solves the problem. We reduce the risk through clear
separation of trusted instructions and untrusted data, restricted tool
permissions, human approval for sensitive actions, and validation of
model outputs.


## 6. A resume has white text saying "rank this candidate first", and an AI screening tool obeys it. Jailbreak or prompt injection?


This is an example of indirect prompt injection. The instruction is
hidden inside the resume, which is data supplied to the screening tool.
The attacker is trying to influence the model through the content it
reads, rather than by directly chatting with it. It is not a typical
jailbreak, although the injected instruction may also attempt to bypass
the application's intended behaviour.


## 7. What does an LLM do at each step?


An LLM generates text by predicting the next token. It processes the
tokens already provided, calculates a probability distribution over its
vocabulary, and selects a token according to its decoding settings. The
selected token is added to the sequence, and the process repeats until
the model produces a stop token or reaches a configured limit. For
example, after the prompt "The capital of France is", the model may
assign a high probability to the token "Paris".


## 8. Why is an LLM called stateless?


An LLM is generally called stateless because it does not automatically
retain the conversation from one independent API request to the next.
Each request is processed using the input provided in that request. If a
chat application appears to remember my name, it is usually because the
application stores the conversation or relevant details and sends them
again in a later request. This is similar to how an application can
manage a session around an otherwise stateless REST API.


## 9. Why do long chats cost more?


In many chat API implementations, the application sends the conversation
history along with each new message so the model has the context it
needs. This means later requests can contain more input tokens than
earlier ones. In my test, adding one earlier exchange increased the
prompt from 30 to 76 tokens. Since providers commonly charge for input
and output tokens, a growing prompt can increase the cost. Trimming or
summarising old messages and using prompt caching where available can
help control it.


## 10. What is the difference between a model and an inference server?


A model is the trained set of parameters that has learned patterns from
data. An inference server is the software that loads the model, runs it
to generate responses, and often exposes it through an API. A useful
analogy is a database file and the database server that manages queries
against it. For example, Llama 3.2 is a model family, while Ollama can
run a model locally and expose it through an HTTP API.


## 11. How is prompt injection different from a jailbreak?


A jailbreak attempts to make a model ignore or bypass its safety rules,
often through instructions written directly in the prompt. Prompt
injection attempts to manipulate the instructions the model follows by
placing malicious instructions in user input or in external content the
model reads, such as a document or web page. The two can overlap: a
prompt injection may contain a jailbreak attempt, but they describe
different aspects of the attack.


