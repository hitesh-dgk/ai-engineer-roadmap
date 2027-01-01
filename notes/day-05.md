# Day 05: Prompt engineering that holds up

| Date | Phase | Time spent | Lab |
| --- | --- | --- | --- |
| 2026-12-31 | 1. Foundations | _fill in_ | [`labs/05-prompting`](../labs/05-prompting) |

Questions and model answers: [qa/day-05.md](qa/day-05.md)

## Goal

Write prompts with a role, clear instructions, examples and delimiters, and know which techniques help which tasks.

## In one line

Clear rules helped a small model a lot and a strong model very little, so I test every prompt change on unseen data.

## Key ideas

_One or two sentences each, in my own words: what it is, then what I saw in my lab._

- **Clear rules:**
    Instructions that define each category and say how to decide the hard cases. With Llama they raised my test score from 71% to 82%, but Claude scored 95% both with my simpler Day 4 prompt and with the new rules (20 tickets).
- **Few-shot examples:**
    Labelled examples in the prompt that show the model how to decide. On the practice tickets, few-shot and zero-shot both reached 90%, so my examples added nothing measurable beyond the rules. On test, few-shot beat zero-shot by only one ticket (83% vs 82%).
- **Delimiters (`<ticket>`, `<answer>`):**
    Tags that separate the input from the instructions and mark where the answer is, so code can extract it. All my runs had 0 invalid replies, including Day 4 without tags, so my lab didn't show how much the tags helped.
- **Step-by-step prompting:**
    Asking the model to reason briefly before giving its answer. It didn't help on this simple task: Llama scored 74%, below zero-shot at 82%, and Claude scored 95% with both (20 tickets), while both used more output tokens.
- **Practice set and test set:**
    I improve prompts on the practice (dev) set and use the unseen test set to check how well they generalise. My best Llama prompts scored 90% on dev but only 82–83% on test, so the dev score was optimistic.

## What I built

| File | What it shows |
| --- | --- |
| `data.py` | Splits the Day 4 tickets: 160 to pick examples from, 40 for practice, 100 for the test |
| `prompts.py` | The Day 4 prompt and three new versions: zero-shot, few-shot and step-by-step |
| `run.py` | Scores every prompt on Llama or Claude, next to the classical baseline |

**Setup:** `llama3.2:3b` on Ollama at temperature 0, and Claude Haiku through `claude -p`.

## Results

**Accuracy of each prompt**

| Prompt | Llama, 100 test tickets | Llama, 20 test tickets | Claude Haiku, same 20 tickets |
| --- | --- | --- | --- |
| Classical baseline (TF-IDF + logistic regression) | 66% | 50% | 50% |
| Day 4 prompt | 71% | 80% | 95% |
| Zero-shot, with rules | 82% | 75% | 95% |
| Few-shot | **83%** | 80% | 90% |
| Step-by-step | 74% | 70% | 95% |

The classical baseline is the same model in every column. Only the tickets change.

**Cost of each prompt**

| Prompt | Llama: said `feature` (25 is correct) | Llama: output tokens | Llama: time per ticket | Claude: output tokens |
| --- | --- | --- | --- | --- |
| Day 4 prompt | 46 | 2 | about 50 ms | 4 |
| Zero-shot, with rules | 33 | 8 | about 90 ms | 119 |
| Few-shot | 29 | 8 | about 100 ms | 104 |
| Step-by-step | 37 | 25 | about 220 ms | 182 |

Claude took about 1 second per ticket with four calls running at once. That includes starting the `claude` command each time.

**Tuning on the 40 practice tickets (Llama)**

| Prompt | First version | After rewriting the rules |
| --- | --- | --- |
| Day 4 prompt | 65% | 68% (same prompt) |
| Zero-shot, with rules | 75% | 90% |
| Few-shot | 78% | 90% |
| Step-by-step | 80% | 82% |

## Gotchas

- The practice score was 90%, but the test score was 82% and 83%. I tuned the prompts on the practice tickets, so only the test score is fair.
- 20 tickets were too few to rank the prompts. On them, my rules seemed not to help Llama, but on 100 tickets they added 11 points.
- The same Day 4 prompt scored 65% and then 68% at temperature 0. One ticket changed its label by itself.
- One of my first examples broke my own rule: a payment page that rejected a postcode was labelled `billing`, but the rule said page failures are `bug`.
- `FileNotFoundError` from `subprocess` meant that the `claude` command couldn't be found on my laptop.

## From the reading or video

1.
2.
3.

## Done check

- [x] I have accuracy for 3 prompt versions on 2 models, in a table next to yesterday's classical baseline.

## Explain it back

_Answer from memory in 2 or 3 sentences: the answer first, then how it works, then an example from my own results._

**Q1: Your prompt keeps choosing the wrong label for some inputs. How do you improve it?**
Read the mistakes on a practice set, find the pattern, change one thing and measure again. A pattern usually points to an unclear definition or a missing rule or example, which is better to fix than patching single tickets. Llama over-picked `feature`, and after I rewrote the category rules, its zero-shot dev score rose from 75% to 90% and `feature` predictions fell from 18 to 12 (10 were correct).


**Q2: When does few-shot help, and when is zero-shot enough?**
Few-shot helps when the boundaries or output format are easier to show than to describe, while zero-shot is enough when the model already handles the task from clear instructions. Examples work by demonstrating decisions, so which ones you choose matters and can bias the model. On test, few-shot and zero-shot were nearly equal for Llama (83% vs 82%), and Claude scored 95% on 20 tickets with my short Day 4 prompt and no examples.


**Q3: Does asking a model to think step by step always help?**
No. It can help with tasks that need several linked steps, but on simple classification the extra reasoning may add cost and lead the model astray. Step-by-step scored below zero-shot for Llama (74% vs 82%) and the same for Claude (95% on 20 tickets), while using more output tokens on both.


**Q4: Your prompt scores 90% on the examples you tuned it on. Is it ready to ship?**
Not yet, because a score on tuning data is optimistic: the changes were made to fix those particular inputs. Measure it on an unseen test set, then check the errors, cost and speed against what the product needs. My Llama zero-shot prompt scored 90% on dev but 82% on test.


## Open questions

-

## Next

Day 6: context engineering.
