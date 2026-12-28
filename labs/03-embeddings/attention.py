import numpy as np

# Made-up vectors with two numbers: [money, nature]
VECTORS = {
    "bank": [1.0, 1.0],
    "loan": [3.0, 0.0],
    "approved": [1.0, 0.0],
    "river": [0.0, 3.0],
    "sat": [0.0, 0.5],
}


def softmax(scores):
    # Turns any scores into positive weights that add up to 1
    e = np.exp(scores - scores.max())
    return e / e.sum()


def attend(sentence, word):
    words = sentence.lower().split()
    # Words that aren't in the table, such as "the", get [0, 0]
    vectors = np.array([VECTORS.get(w, [0.0, 0.0]) for w in words])
    query = np.array(VECTORS[word])

    # TODO 1: score every word against the query, then divide by the
    # square root of len(query), which keeps the scores from growing too large
    # Hint: the same @ as in neighbours.py, but matrix @ vector
    scores = vectors @ query / np.sqrt(len(query))

    # TODO 2: turn the scores into weights
    weights = softmax(scores)

    # TODO 3: mix all the vectors, using the weights
    # Hint: weights @ something
    new_vector = weights @ vectors

    print(f"\n{sentence}")
    for w, weight in zip(words, weights):
        print(f"  {weight:.2f}  {w}")
    print(f"  {word}: {query} -> {new_vector.round(2)}")


attend("the bank approved my loan", "bank")
attend("we sat on the bank of the river", "bank")
attend("river the of bank the on sat we", "bank")
