import math
import time
import ollama

MODEL = "nomic-embed-text"
client = ollama.Client(host="http://127.0.0.1:11434")

BASE = "How do I reset my password?"
OTHERS = [
    "I forgot my login details.",
    "How do I reset my router?",
    "The mangoes are sweet this summer.",
]


def embed(texts):
    # Takes a list of texts, returns one vector (a list of numbers) per text
    return client.embed(model=MODEL, input=texts).embeddings


def cosine(a, b):
    # TODO 1: return the cosine similarity of a and b
    # Hint: zip(a, b) gives the pairs, sum(...) adds them up, math.sqrt(...) is the root
    dot_product = sum(x * y for x, y in zip(a, b))
    magnitude_vector_a = math.sqrt(sum(x * x for x in a))
    magnitude_vector_b = math.sqrt(sum(y * y for y in b))

    return dot_product / (magnitude_vector_a * magnitude_vector_b)


start = time.perf_counter()
base, *others = embed([BASE] + OTHERS)
elapsed = time.perf_counter() - start
print(f"total time consumed for embeding: {elapsed}")

print("Numbers per vector:", len(base))
print("First five:", base[:5])

for text, vector in zip(OTHERS, others):
    # TODO 2: print the similarity between base and vector (3 decimals), then the text
    similarity = cosine(base, vector)
    print(f"{similarity:.3f} - {text}")
