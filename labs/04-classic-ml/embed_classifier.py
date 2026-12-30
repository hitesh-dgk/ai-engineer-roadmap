"""Bonus: the classifier from classic.py, with Day 3's embeddings instead of TF-IDF."""

import csv
import time

import ollama
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

MODEL = "nomic-embed-text"
PREFIX = "classification: "
client = ollama.Client(host="http://127.0.0.1:11434")


def embed(texts):
    return client.embed(model=MODEL, input=[PREFIX + text for text in texts]).embeddings


with open("tickets.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
texts = [row["text"] for row in rows]
labels = [row["label"] for row in rows]

# Same split as classic.py and llm.py
X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=100, random_state=42, stratify=labels
)

# Embedding vectors have small numbers, so a small alpha lets the model use larger weights
model = LogisticRegression(max_iter=1000, alpha=0.1)
model.fit(embed(X_train), y_train)

start = time.perf_counter()
predictions = model.predict(embed(X_test))
seconds = time.perf_counter() - start

print(classification_report(y_test, predictions, digits=3))
print(f"Prediction: {seconds / len(X_test) * 1000:.3f} ms per ticket")

for text, actual, predicted in zip(X_test, y_test, predictions):
    if actual != predicted:
        print(f"{actual} -> {predicted}: {text}")
