import csv
import time

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

with open("tickets.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
texts = [row["text"] for row in rows]
labels = [row["label"] for row in rows]

# 200 tickets to learn from, 100 hidden for the test, 25 per class
X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=100, random_state=42, stratify=labels
)

model = make_pipeline(
    TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True),
    LogisticRegression(max_iter=1000),
)

# TODO 1: train the model
# Hint: model.fit(texts, labels). Which texts must it never see?
model.fit(X_train, y_train)

start = time.perf_counter()
# TODO 2: predict a label for every test ticket
# Hint: model.predict(texts)
predictions = model.predict(X_test)
seconds = time.perf_counter() - start

print(classification_report(y_test, predictions, digits=3))
print(f"Prediction: {seconds / len(X_test) * 1000:.3f} ms per ticket")

# TODO 3: print each wrong prediction as "actual -> predicted: text"
# Hint: loop over zip(X_test, y_test, predictions)
for text, actual, prediected in zip(X_test, y_test, predictions):
    if actual != prediected:
        print(f"{actual} -> {prediected} : {text}")
