import csv
import time

import ollama
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

MODEL = "llama3.2:3b"
LABELS = ["account", "billing", "bug", "feature"]

client = ollama.Client(host="http://127.0.0.1:11434")

# TODO 1: Define the classification prompt
PROMPT = """
You are a support ticket classifier.

Classify the ticket into exactly one of these categories:

- account: Login, registration, or profile-related issues.
- billing: Payment, invoice, or subscription-related issues.
- bug: Errors, crashes, or unexpected application behaviour.
- feature: Requests for new functionality or improvements.

Return only the category name. Do not explain your answer.

Ticket: {ticket}
"""

# Read the dataset
with open("tickets.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

texts = [row["text"] for row in rows]
labels = [row["label"] for row in rows]

# Same split as classic.py.
# We skip the training part because Llama is already pretrained.
_, X_test, _, y_test = train_test_split(
    texts, labels, test_size=100, random_state=42, stratify=labels
)


def classify(ticket):
    response = client.chat(
        model=MODEL,
        messages=[{"role": "user", "content": PROMPT.format(ticket=ticket)}],
        options={"temperature": 0, "num_predict": 10},
    )

    reply = response.message.content

    # Calculate input + output tokens
    tokens = response.prompt_eval_count + response.eval_count

    # TODO 2: Normalize and validate the predicted label
    label = reply.strip().lower().rstrip(".")

    if label not in LABELS:
        label = "invalid"

    return label, tokens


# Warm up the model so loading time isn't included in benchmarking
classify("warm up")

# Measure prediction time
start = time.perf_counter()

results = [classify(ticket) for ticket in X_test]

seconds = time.perf_counter() - start

# Extract predictions and token counts
predictions = [label for label, _ in results]
tokens = sum(count for _, count in results)

# Evaluation report
print(
    classification_report(y_test, predictions, labels=LABELS, digits=3, zero_division=0)
)

print(f"Accuracy: {accuracy_score(y_test, predictions):.3f}")
print(f"Invalid replies: {predictions.count('invalid')}")
print(f"Prediction: {seconds / len(X_test) * 1000:.0f} ms per ticket")
print(f"Tokens: {tokens / len(X_test):.0f} per ticket")

# TODO 3: Print incorrect predictions
print("\nIncorrect Predictions:")
print("-" * 60)

for ticket, actual, predicted in zip(X_test, y_test, predictions):
    if actual != predicted:
        print(f"Ticket: {ticket}")
        print(f"Actual: {actual}")
        print(f"Predicted: {predicted}")
        print("-" * 60)
