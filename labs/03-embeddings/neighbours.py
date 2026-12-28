import numpy as np
import ollama

from sentences import SENTENCES

MODEL = "nomic-embed-text"
PREFIX = "clustering: "
client = ollama.Client(host="http://127.0.0.1:11434")

topics = [topic for topic, _ in SENTENCES]
texts = [text for _, text in SENTENCES]

response = client.embed(model=MODEL, input=[PREFIX + text for text in texts])
vectors = np.array(response.embeddings)
# # Make every vector length 1, so the dot product is the cosine similarity
vectors = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)
print("Shape:", vectors.shape)

# # TODO 1: compute all 50 x 50 similarities in one line
# # Hint: A @ B multiplies matrices, and vectors.T swaps rows and columns
sims = vectors @ vectors.T


def nearest(i, k=3):
    # TODO 2: return the positions of the k most similar sentences to sentence i
    # Hint: np.argsort(-sims[i]) gives positions from highest to lowest score
    # Careful: which sentence is always the most similar to sentence i?
    positions = np.argsort(-sims[i])
    return [j for j in positions if j != i][:k]


matches = 0
for i, text in enumerate(texts):
    print(f"\n[{topics[i]}] {text}")
    for j in nearest(i):
        same = topics[j] == topics[i]
        # TODO 3: add 1 to matches when the topic is the same
        if same:
            matches += 1
        mark = "  " if same else "X "
        print(f"  {mark}{sims[i][j]:.3f} [{topics[j]}] {texts[j]}")

print(f"total matches: {matches}")
total = len(texts) * 3
print(f"\nSame topic: {matches} of {total} ({matches / total:.0%})")
