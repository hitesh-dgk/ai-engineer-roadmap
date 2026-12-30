# Day 04: Classical ML vs LLMs

| Date | Phase | Time spent | Lab |
| --- | --- | --- | --- |
| 2026-12-29 | 1. Foundations | _fill in_ | [`labs/04-classic-ml`](../labs/04-classic-ml) |

Questions and model answers: [qa/day-04.md](qa/day-04.md)

## Goal

Know where generative AI sits in the wider AI landscape, and when a classical model beats an LLM.

## In one line

A classical model is fast and cheap but needs labelled data, while an LLM works from a prompt alone but is much slower, so I choose by labels, volume and measured accuracy.

## Key ideas

_One or two sentences each, in my own words: what it is, then what I saw in my lab._

- **ML, deep learning, generative AI, agentic AI:**
ML allows computers to learn patterns from data and make predictions. Deep learning uses neural networks to learn complex patterns, generative AI creates new content based on learned patterns, and agentic AI uses AI models and tools to carry out tasks step by step. In my lab, logistic regression was classical ML and Llama was generative AI.
- **TF-IDF:**
TF-IDF converts text into numerical values based on how important a word is within a document compared to other documents. It ignores words it didn't see in training. In my lab, `receipts` and `tax` were both new to it, so a tax receipt ticket went to `account`.
- **Logistic regression:**
Logistic regression is a machine learning classification algorithm that predicts the probability of a given input belonging to a particular category. In my lab, I trained it on 200 support tickets in 4 categories, and it classified 66 of 100 new tickets correctly.
- **Precision, recall and F1:**
Precision measures how many predicted positives were actually correct, recall measures how many actual positives the model successfully identified, and F1 balances both. In my lab, Llama found every `feature` ticket (recall 1.000), but only 53% of its `feature` labels were right (precision 0.532), so its F1 was 0.694.
- **Zero-shot classification:**
Zero-shot classification allows an AI model to classify text into predefined categories without explicitly training it on labelled examples for that task. In my lab, Llama 3.2 scored 70% using only a prompt that described the four categories.

## What I built

| File | What it shows |
| --- | --- |
| `tickets.csv` | 300 synthetic support tickets written by Claude, 75 in each of 4 classes |
| `classic.py` | TF-IDF + logistic regression, trained on 200 tickets and tested on 100 |
| `llm.py` | `llama3.2:3b` with a zero-shot prompt, on the same 100 test tickets |

**Setup:** scikit-learn 1.10, `llama3.2:3b` on Ollama at temperature 0, same laptop as Day 1.

## Results

**Same 100 test tickets, 25 per class**

| Measurement | TF-IDF + logistic regression | Llama 3.2 3B, zero-shot |
| --- | --- | --- |
| Accuracy | 66% | 70% |
| F1 `account` | 0.655 | 0.585 |
| F1 `billing` | 0.588 | 0.649 |
| F1 `bug` | 0.739 | 0.840 |
| F1 `feature` | 0.667 | 0.694 |
| Macro F1 | 0.662 | 0.692 |
| Time per ticket | 0.011 ms (in one batch) | 65 ms (one at a time) |
| Time per 1,000 tickets | about 0.01 s | about 65 s |
| Tokens per ticket | none | 115 |
| Labelled tickets needed | 200 | 0 |
| Cost per 1,000 tickets | no API cost | no API cost (runs on my laptop) |

The same 115,000 tokens on a hosted model would cost about $0.01 to $0.02 on Claude Haiku 5.5, or about $0.50 to $0.65 on Claude Opus 5.6. This is an estimate from [list prices](https://platform.claude.com/docs/en/about-claude/pricing) on 2026-12-29, because each model counts tokens differently.

**More training data helps the classical model:** average over 50 random splits, run by Claude

| Training tickets | Average accuracy | Lowest to highest |
| --- | --- | --- |
| 50 | 49% | 39% to 59% |
| 100 | 56% | 43% to 65% |
| 200 | 63% | 51% to 74% |

## When I'd pick each

I'd pick a classical model when the task is well-defined and I have labelled training data, because in my lab, TF-IDF combined with Logistic Regression reached 66% accuracy with only 200 labelled tickets, at 0.011 ms per ticket. I'd pick an LLM when I need to understand more complex text or perform classification without labelled training data, because it can use instructions and context to perform zero-shot classification. In my lab, Llama reached 70% with no labelled tickets, but took 65 ms per ticket. For 5 million tickets a day, I'd choose a classical model because at my lab speeds it would need about a minute, while Llama would need almost 4 days, one ticket at a time. For a new product with no labelled data, I'd choose an LLM because I can start classifying tickets using prompts without first building a training dataset.

## Gotchas

- I passed `y_test` (the labels) to `model.predict` instead of `X_test` (the texts). There was no error, only a strange report: two classes were perfect and `feature` scored 0.
- TF-IDF ignores any word it didn't see in training. `receipts` and `tax` were both new to it, so a tax receipt ticket went to `account`.
- Llama called 47 of 100 tickets `feature`, but only 25 were. It treated many polite requests as feature requests.
- 66% against 70% is a gap of 4 tickets in 100, too small to name a winner from one test.

## Done check

- [x] A table compares both approaches.
- [x] I've written one paragraph on when I'd pick each.

## Explain it back

_Answer from memory in 2 or 3 sentences: the answer first, then how it works, then an example from my own results._

**Q1: What is the difference between precision and recall?**
Precision tells us how many of the items predicted as positive were actually positive, whereas recall tells us how many of the actual positive items the model successfully identified. Precision focuses on avoiding false positives, while recall focuses on avoiding false negatives. In my lab, Llama found all 25 `feature` tickets, so recall was 1.000. But it used that label 47 times, so precision was only 0.532.

**Q2: Your classifier scores 75%, but one class has an F1 of 0. What do you do?**
I would not consider the model reliable just because its overall accuracy is 75%. An F1 score of 0 indicates that the model is failing to correctly identify that particular class. First, I would check my code and what the model receives. In my lab, an F1 of 0 came from passing the labels to `predict` instead of the ticket texts, and the real accuracy was 66%. If the code is correct, I would inspect the confusion matrix, then the training examples and class distribution.

**Q3: When would you pick a classical model over an LLM?**
I would choose a classical ML model when the task is well-defined, the dataset is labelled, and the classification requirements are relatively simple. Classical models are generally faster, cheaper to run and easier to explain. In my lab, TF-IDF combined with Logistic Regression took 0.011 ms per ticket against 65 ms for Llama, and the accuracy was close: 66% and 70%.

**Q4: Model A scores 66% and model B scores 70% on 100 examples. Is B better?**
Not necessarily. Model B has four more correct predictions than model A, but that alone does not prove it is consistently better. I would compare their precision, recall, F1 scores, confusion matrices and test them on more examples before deciding which model performs better. In my lab, the classical model ranged from 51% to 74% over 50 random splits, so a 4-point gap is small.

## Open questions

-

## Next

Day 5: prompt engineering that holds up.
