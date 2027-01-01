"""Scores each prompt version. Usage: uv run run.py <llama|claude> <dev|test|test20>"""

import json
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import ollama
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

from data import LABELS, SETS, train
from prompts import PROMPTS

LLAMA = "llama3.2:3b"
CLAUDE = "haiku"
client = ollama.Client(host="http://127.0.0.1:11434")


def ask_llama(prompt):
    # print("---- llama")
    response = client.chat(
        model=LLAMA,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0, "num_predict": 300},
    )
    return response.message.content, response.eval_count


def ask_claude(prompt):
    # print("---- claude")
    # No tools and no personal settings, so Claude sees only this prompt
    command = [
        shutil.which("claude") or "claude",
        "-p",
        "--model",
        CLAUDE,
        "--system-prompt",
        "Follow the instructions in the message.",
        "--tools",
        "",
        "--safe-mode",
        "--no-session-persistence",
        "--output-format",
        "json",
    ]
    done = subprocess.run(command, input=prompt, capture_output=True, encoding="utf-8")
    try:
        data = json.loads(done.stdout)
    except json.JSONDecodeError:
        sys.exit(f"claude failed: {done.stderr or done.stdout}")
    if data.get("is_error"):
        sys.exit(f"claude failed: {data.get('result')}")
    return data["result"], data["usage"]["output_tokens"]


def parse_label(reply):
    """Uses the last <answer> tag, or the whole reply if there is none."""
    tags = re.findall(r"<answer>(.*?)</answer>", reply, re.DOTALL | re.IGNORECASE)
    label = (tags[-1] if tags else reply).strip().lower().rstrip(".")
    return label if label in LABELS else "invalid"


def accuracy(tickets, predictions):
    correct = sum(row["label"] == label for row, label in zip(tickets, predictions))
    return f"{correct}/{len(tickets)} = {correct / len(tickets):.0%}"


def main():
    asks = {"llama": (ask_llama, 1), "claude": (ask_claude, 4)}
    if len(sys.argv) != 3 or sys.argv[1] not in asks or sys.argv[2] not in SETS:
        sys.exit(__doc__)
    # print(f"Passed arguments: ", sys.argv[1], sys.argv)
    ask, workers = asks[sys.argv[1]]
    tickets = SETS[sys.argv[2]]
    # print(f"length of tickets: {len(tickets)}")

    classic = make_pipeline(
        TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True),
        LogisticRegression(max_iter=1000),
    )
    if sys.argv[2] != "dev":  # the classical model was trained on the dev tickets
        classic.fit([row["text"] for row in train], [row["label"] for row in train])
        predictions = classic.predict([row["text"] for row in tickets])
        print(f"{'classical':<14}{accuracy(tickets, predictions)}")

    ask("Say hi")  # loads the model, so loading isn't part of the timing

    for name, prompt in PROMPTS.items():
        # print(f"prompt name: {name}")
        if "TODO" in prompt:
            print(f"{name:<14}skipped, it still has a TODO")
            continue
        start = time.perf_counter()
        with ThreadPoolExecutor(workers) as executor:
            replies = list(
                executor.map(
                    lambda row: ask(prompt.replace("{ticket}", row["text"])), tickets
                )
            )
        seconds = time.perf_counter() - start
        # print(f"time execution for Thread pool {seconds} in seconds")
        # print(f"replies of size {len(replies)}")
        # print(replies)
        predictions = [parse_label(reply) for reply, _ in replies]
        # print("predictions: ")
        # print(predictions)
        tokens = sum(count for _, count in replies) / len(replies)
        # print("total tokens per replies: ", tokens)
        print(
            f"{name:<14}{accuracy(tickets, predictions):<14}"
            f"said feature: {predictions.count('feature')}, "
            f"invalid: {predictions.count('invalid')}, "
            f"output tokens: {tokens:.0f}, total: {seconds:.0f} s"
        )
        # Mistakes are shown only for dev, so you can't tune a prompt on the test tickets
        if sys.argv[2] == "dev":
            for row, label in zip(tickets, predictions):
                if label != row["label"]:
                    print(f"    {row['label']} -> {label}: {row['text']}")


if __name__ == "__main__":
    main()
