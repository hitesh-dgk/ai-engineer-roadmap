# Day 03: Transformers and embeddings, the intuition

| Date | Phase | Time spent | Lab |
| --- | --- | --- | --- |
| 2026-12-25 to 2026-12-28 | 1. Foundations | _fill in_ | [`labs/03-embeddings`](../labs/03-embeddings) |

Questions and model answers: [qa/day-03.md](qa/day-03.md)

## Goal

Explain attention and embeddings to another engineer in two minutes.

## In one line

An embedding turns text into numbers that represent its meaning, and attention updates those numbers using the surrounding words.

## My summary

**Embedding: how AI understands words**

Think of an embedding as a way of converting text into numbers that represent its meaning. An LLM can't understand words directly like humans do. It processes numerical representations.

- An embedding model converts text, such as "king", "queen", "man" and "woman", into numerical vectors (arrays of numbers).
- Texts with similar meanings tend to have vectors that are closer together in the embedding space.

**Why does it matter?** It allows an AI system to find related meanings rather than just matching exact words. For example, "automobile" and "car" can have similar vectors even though they are different words.

**Attention: how AI understands context**

An embedding represents the meaning of a token, but it doesn't fully explain how words are related to each other within a sentence. That's where attention comes in. It determines which other tokens are important when processing a particular token.

Consider: "The developer put the laptop on the table because it was heavy." What does "it" refer to? Attention helps the model connect "it" to the right word based on context.

In a transformer, attention uses three concepts:

1. **Query:** what information am I looking for?
2. **Key:** what information does each token offer?
3. **Value:** what information does each token pass on?

The model calculates attention scores to determine how much each token should influence another token's representation.

**Together:** embeddings provide the starting numbers, and attention turns them into context-aware representations.

## Key ideas

_One or two sentences each, in my own words: what it is, then what I saw in my lab._

- **Embedding:**
    Converts text into numerical vectors that capture its meaning. In my lab, each sentence became 768 numbers, and sentences about similar things usually got similar vectors.
- **Cosine similarity:**
    Measures how similar two vectors are by comparing the angle between them. In my lab, related sentences scored higher than an unrelated one (0.323). But similar wording also counts: the router question (0.735) beat the login sentence (0.638).
- **Nearest neighbours:**
    Finds the vectors closest to a given vector based on a similarity metric. In my lab, 89% of the neighbours were in the same topic.
- **Attention:**
    Helps a model identify which tokens are more important when understanding a particular token in a sentence, and mixes their information into its vector. In my lab, `bank` moved towards money next to `loan`, and towards nature next to `river`.
- **Transformer:**
    A neural network architecture that uses attention mechanisms to process relationships between tokens. It stacks many blocks, and adds position information because attention alone ignores word order.

## What I built

| File | What it shows |
| --- | --- |
| `similarity.py` | Cosine similarity written by hand, for one sentence against three others |
| `sentences.py` | 50 sentences, 10 in each of 5 topics |
| `neighbours.py` | The 3 nearest neighbours of each sentence, and how many share its topic |
| `attention.py` | One attention step written with NumPy, on made-up two-number vectors |

**Setup:** `nomic-embed-text` on Ollama, 768 numbers per vector, same laptop as Day 1.

## Results

**Similarity to "How do I reset my password?"** (no prefix)

| Sentence | Cosine similarity |
| --- | --- |
| How do I reset my router? | 0.735 |
| I forgot my login details. | 0.638 |
| The mangoes are sweet this summer. | 0.323 |

**Nearest neighbours in the same topic:** 50 sentences, 3 neighbours each

| Prefix | Same topic | Wrong neighbours |
| --- | --- | --- |
| `clustering: ` | 134 of 150 (89%) | 16 |
| None | 116 of 150 (77%) | 34 |

Random guessing would score about 18%.

**Some wrong neighbours** (with the prefix)

| Sentence | Neighbour | Score | Likely reason |
| --- | --- | --- | --- |
| Python is easier to read than most languages. | A python crossed the trail during our jungle safari. | 0.716 | Same word, different meaning |
| The kitchen smells of fresh coriander. | We tried the street food at the night market. | 0.710 | Both are about food, so the topic label is too strict |
| I withdrew cash from the machine near the station. | The train leaves platform four at six in the morning. | 0.717 | Station and train platform are related ideas |
| Please update the nominee on my account. | Please review my pull request before lunch. | 0.701 | Both are polite requests to do a task |

**How attention changes `bank`:** made-up vectors, `[money, nature]`

| Sentence | Biggest weight | `bank` before | `bank` after |
| --- | --- | --- | --- |
| the bank approved my loan | `loan` (0.51) | [1, 1] | [1.89, 0.25] |
| we sat on the bank of the river | `river` (0.44) | [1, 1] | [0.22, 1.58] |
| The same words as above, reversed | `river` (0.44) | [1, 1] | [0.22, 1.58] |

## Gotchas

- `nomic-embed-text` expects a task prefix such as `clustering: `. Without it, the wrong neighbours doubled, with no error or warning.
- An unrelated sentence still scored 0.323, not 0. Compare scores with each other, and test any fixed threshold on real data.
- The most similar text isn't always the most useful: the router question beat the login one.
- Attention alone ignores word order: reversing the sentence gave the same vector for `bank`. Transformers add position information to fix this.

## From the reading or video

_3Blue1Brown, [Transformers, the tech behind LLMs](https://www.3blue1brown.com/lessons/gpt) and [Attention in transformers](https://www.3blue1brown.com/lessons/attention). My 3 takeaways:_

1. Embeddings represent meaning: I learned that words are converted into numerical vectors, allowing the model to work with semantic relationships rather than just raw text.

2. Attention provides context: I understood how a Transformer uses Query, Key and Value to determine which tokens are relevant to one another, helping it understand the context of a sentence.

3. Transformers process relationships between tokens: I learned that Transformers use self-attention and multiple processing layers to build richer contextual representations, which helps LLMs understand and generate meaningful text.

## Done check

- [x] Nearest neighbours mostly fall in the same topic, and I can say why some don't.

## Explain it back

_Answer from memory in 2 or 3 sentences: the answer first, then how it works, then an example from my own results._

**Q1: What is an embedding, and how do you compare two of them?**

An embedding is a numerical vector representation of text that captures its semantic meaning. We compare two embeddings using cosine similarity, which measures how close their vector directions are. In my lab, "I forgot my login details" scored 0.638 against "How do I reset my password?", with almost no shared words, while an unrelated sentence scored 0.323.

**Q2: Your search returns a result with a similarity of 0.7. Is it a good match?**

Not necessarily; 0.7 indicates some similarity, but whether it is a good match depends on the context and the embedding model. In my lab, even an unrelated sentence scored 0.323, not 0. Similarity scores are useful for ranking results, but they don't guarantee that a result is relevant.

**Q3: How does attention help a model tell a river bank from a money bank?**

Attention helps the model understand a word based on the surrounding words rather than looking at it in isolation. For example, in "river bank" and "bank account", attention helps the model identify different contextual relationships and build different representations of the word "bank". In my lab with made-up `[money, nature]` vectors, `bank` started at [1, 1] and became [1.89, 0.25] next to `loan` and [0.22, 1.58] next to `river`.

**Q4: Why did some of your sentences get neighbours from the wrong topic?**

Because embedding models don't always capture the exact context or intent of a sentence, and different topics can sometimes have similar numerical representations. In my lab, "Python is easier to read" matched a python in the jungle, because the same word has two meanings. "The kitchen smells of fresh coriander" matched street food at a night market, because both are about food.

**Q5: Does attention know the order of the words?**

Not on its own. It scores each word and adds up the results, and the order of a sum doesn't matter. When I reversed my sentence, `bank` got exactly the same vector, [0.22, 1.58]. Transformers fix this by adding position information to each token.

## Open questions

-

## Next

Day 4: classical ML vs LLMs.
