# Day 05 Q&A: Prompt engineering that holds up

The day's summary and results are in [day-05.md](../day-05.md).

**How to revise:** Read each question, explain the answer aloud in your own words, then read the model answer to compare.

## 1. What goes into a good prompt?

A clear task, rules for the hard cases, tags that separate instructions from data, a few examples if they help, and the exact output format. A short role can set the focus. I start simple and add a part only when a measured mistake needs it.

## 2. Your prompt keeps choosing the wrong label for some inputs. How do you improve it?

I read the mistakes on a practice set, look for a pattern, and fix the rule behind it instead of patching single inputs. Then I measure again, and confirm the final version on unseen data.

In my lab, Llama used `feature` for polite requests. I told it to decide in a fixed order (broken, money, account, then new) and to assume the product can already do what a customer asks how to do. On 100 test tickets, accuracy rose from 71% to 82%.

## 3. What are zero-shot and few-shot prompting, and when do you use each?

Zero-shot gives only instructions. Few-shot adds a few solved examples. I start with zero-shot, and add examples when the format or the borderline cases are easier to show than to describe.

In my lab, the examples added very little once the rules were clear: 83% against 82% on the test tickets.

## 4. How do you choose good few-shot examples?

They should be close to real inputs, cover different cases, include hard ones, and be balanced across the labels in a mixed order. They must agree with the rules, and must never come from the test set.

One of my first examples broke this: a payment page that rejected a postcode was labelled `billing`, but my own rule said page failures are `bug`.

## 5. Why put user text inside tags such as `<ticket>`?

Tags show the model where the instructions end and the data starts. They also make a reply easy to read in code, for example by taking the text inside `<answer>`. They don't stop prompt injection by themselves, so an application still needs other protections.

In my lab every run had 0 invalid replies, even without tags, so I didn't measure a benefit from them.

## 6. Does asking a model to think step by step always help?

No. It helps when a task needs several linked steps, such as maths or planning. For a simple choice it adds time and tokens, and can lead a small model to the wrong answer.

In my lab, Llama scored 74% with step-by-step and 82% without it, and took more than twice as long.

## 7. Your prompt scores 90% on the examples you tuned it on. Is it ready to ship?

Not yet. I changed the prompt to fix those examples, so the score is too optimistic. I need a score on unseen data, and I'd also check the errors, the cost and the speed.

My Llama prompts scored 90% on the practice tickets, but 82% and 83% on the test tickets.

## 8. Does a prompt that works for one model work for another?

Not always, so I test each prompt on the model I'll use. A smaller model often needs more explicit rules, while a stronger one may not.

My rules added 11 points for Llama on 100 tickets. Claude Haiku scored 95% on 20 tickets both with and without them, but wrote 119 output tokens instead of 4.

## 9. How many test examples do you need to compare two prompts?

Enough that the gap is bigger than the noise. With 20 examples, one answer is worth 5 points, so 20 can catch a broken prompt but can't rank two good ones.

On 20 tickets, my rules seemed to make Llama slightly worse (80% to 75%). On 100 tickets, they added 11 points.

## 10. You set the temperature to 0. Will you always get the same answer?

Mostly, but it isn't guaranteed. Small numerical differences in how the model runs can change a close decision.

In my lab, the same Day 4 prompt scored 65% and then 68% on the same 40 practice tickets, because one ticket changed its label.
