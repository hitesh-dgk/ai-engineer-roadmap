# Day 03 Q&A: Transformers and embeddings

The day's summary and results are in [day-03.md](../day-03.md).

**How to revise:** Read each question, explain the answer aloud in your own words, then read the model answer to compare.

## 1. What is an embedding, and how do you compare two of them?

An embedding is a numerical vector (a list of numbers) that captures the meaning of a text, so texts with similar meanings get similar vectors. We compare two embeddings using cosine similarity, which measures how close their directions are: 1 is the same direction and 0 is unrelated.

In my lab, `nomic-embed-text` turned each sentence into 768 numbers. "I forgot my login details" scored 0.638 against "How do I reset my password?", with almost no shared words, while an unrelated sentence scored 0.323.

## 2. A search result has a similarity of 0.7. Is it a good match?

Not necessarily. 0.7 indicates some similarity, but whether it is a good match depends on the embedding model and on what the user needs. Each model has its own usual range, so the same score can mean different things on different models.

In my lab, even an unrelated sentence scored 0.323, not 0. Similarity scores are useful for ranking results, but they don't guarantee that a result is relevant. Before using a fixed threshold, I'd test it on my own data.

## 3. Why did the router question beat the login sentence, and why does it matter?

"How do I reset my router?" scored 0.735 because it has nearly the same wording and is also a "how do I reset" question. "I forgot my login details" scored 0.638, although it is more useful to someone who forgot a password. So the most similar text isn't always the most useful one. In RAG, hybrid search and reranking help with this.

## 4. Why did some sentences get neighbours from the wrong topic?

Embedding models don't always capture the exact context or intent of a sentence, so sentences from different topics can end up with similar vectors. I saw two likely reasons in my lab:

- **Same word, different meaning:** "Python is easier to read than most languages" matched a python in the jungle.
- **My label was too strict:** "The kitchen smells of fresh coriander" matched street food at a night market, because both are about food.

Overall, 134 of 150 neighbours (89%) were in the right topic, against about 18% for random guessing.

## 5. Can embeddings match two texts that share no important word?

Yes, and that is their main advantage over keyword search. "I withdrew cash from the machine near the station" matched "The train leaves platform four at six in the morning". A SQL search for "station" would never find the second sentence.

## 6. What happens if you leave out the task prefix?

`nomic-embed-text` expects each text to start with its task, such as `clustering:`, `search_query:` or `search_document:`. Without it, my wrong neighbours went from 16 to 34 of 150, with no error or warning. So I read the model card before using an embedding model.

## 7. How does attention help a model tell a river bank from a money bank?

Attention helps the model understand a word from the words around it, rather than in isolation. `bank` starts with the same vector in both sentences. Attention then lets it collect information from the other words, mostly from the relevant ones, so it ends up with a different vector in each sentence.

In my lab with made-up `[money, nature]` vectors, `bank` started at [1, 1]. It became [1.89, 0.25] next to `loan` and [0.22, 1.58] next to `river`.

## 8. What are query, key and value?

Three vectors made from each token. The query says what the token is looking for, the key says what it offers, and the value is the information it passes on. The query is compared with every key using a dot product, softmax turns the scores into weights that add up to 1, and the values are added up using those weights.

## 9. Does attention know the order of the words?

Not on its own. Attention scores each word and adds up the results, and the order of a sum doesn't matter. When I reversed my sentence, `bank` got exactly the same vector, [0.22, 1.58].

Without a fix, "dog bites man" and "man bites dog" would look the same. Transformers solve this by adding position information to each token.

## 10. What is a transformer, and how do a chat model and an embedding model differ?

A transformer is a stack of blocks. In each block, attention mixes information between tokens, then a small neural network processes each token on its own. In a chat model such as Llama, each token looks only at itself and earlier tokens, and the last vector predicts the next token. In `nomic-embed-text`, tokens look both ways, and their vectors are averaged into one vector for the whole text.
