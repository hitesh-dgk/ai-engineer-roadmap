# Day 04 Q&A: Classical ML vs LLMs

The day's summary and results are in [day-04.md](../day-04.md).

**How to revise:** Read each question, explain the answer aloud in your own words, then read the model answer to compare.

## 1. How do ML, deep learning, generative AI and agentic AI relate?

Machine learning means learning patterns from data instead of writing rules by hand. Deep learning is the part of ML that uses neural networks with many layers. Generative AI creates new content, and today it is mostly built with deep learning. Agentic AI uses a generative model to take steps and use tools towards a goal.

In my lab, logistic regression was classical ML, and Llama was a generative model used as a classifier.

## 2. How does TF-IDF turn text into numbers, and what is its main limit?

It gives each word a score. The score is high when the word is frequent in this text but rare in the others, so `refund` counts for more than `the`. Its main limit is that it doesn't understand meaning, and it ignores any word it didn't see in training.

In my lab, "I need all receipts from the past year for my tax return" went to `account`. `receipts` and `tax` were never in the training tickets, so the model had only words such as `my` and `need` to go on.

## 3. What is the difference between precision and recall?

Precision asks: of the items the model labelled as X, how many really were X? Recall asks: of all the real X items, how many did the model find? Precision drops with false positives, and recall drops with false negatives.

In my lab, Llama found all 25 feature requests, so recall was 1.000. But it used that label 47 times, so precision was only 0.532. Always saying `feature` would also give perfect recall, which is why recall alone isn't enough.

## 4. When would you care more about precision, and when more about recall?

It depends on which mistake costs more. If a wrong alarm is expensive, such as blocking a customer's payment by mistake, I care about precision. If a missed case is expensive, such as fraud or a security ticket, I care about recall. F1 combines the two, and is high only when both are high.

## 5. Your classifier scores 75%, but one class has an F1 of 0. What do you do?

I don't trust the 75%, and I check my code and inputs before I blame the model. I look at what goes into the model, then the confusion matrix, then the number and quality of training examples for that class.

This happened in my lab. I passed `y_test` (the labels) to `predict` instead of `X_test` (the texts). Two classes were perfect, `feature` scored 0, and there was no error. The real accuracy was 66%.

## 6. Why do we keep a separate test set, and what is data leakage?

A test set shows how the model does on examples it has never seen. A model can remember its training examples, so testing on them gives a score that is too high. Data leakage is when information that the model won't have in real use, such as the answers, gets into training or testing.

Adjusting a prompt again and again against the same test set causes a similar problem, because the prompt starts to fit those examples.

## 7. When would you pick a classical model, and when an LLM?

I pick a classical model when the task is fixed, I have labelled data, and speed, cost or volume matter. I pick an LLM when I have few or no labels, when the categories change often, or when the text needs real understanding. I'd test both on the same data before deciding.

In my lab, the classical model took 0.011 ms per ticket but needed 200 labelled tickets. Llama took 65 ms, about 6,000 times longer, but needed none. Accuracy was close: 66% and 70%.

A common path is to start with an LLM, use it to help label data, then train a small model when the volume grows.

## 8. Model A scores 66% and model B scores 70% on 100 examples. Is B better?

Not necessarily. The gap is only 4 examples, and it could come from which examples were in the test. I'd use a bigger test set or several splits, and compare the F1 of each class.

The classical model in my lab, trained and tested on 50 random splits, ranged from 51% to 74%. A 4-point gap is well inside that range.

## 9. What is zero-shot classification?

Asking a model to sort text into categories without giving it any labelled examples. The prompt only names and describes the categories. Adding a few examples to the prompt makes it few-shot.

In my lab, Llama scored 70% zero-shot. Its weak point was `feature`: polite requests such as "Downgrade us to the basic plan from next month, please" were labelled as feature requests.

## 10. How do you get more accuracy from the classical model?

First, add more labelled data. My classifier averaged 49% with 50 training tickets, 56% with 100 and 63% with 200. After that, I'd look at the wrong predictions, fix unclear labels, and try better features, such as embeddings instead of TF-IDF.
