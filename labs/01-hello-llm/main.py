import time
import ollama
from openai import OpenAI

MODEL = "llama3.2:3b"
MESSAGES = [{"role": "user", "content": "Explain what an API is in one sentence."}]


def with_ollama():
    r = ollama.chat(model=MODEL, messages=MESSAGES)
    # TODO: print the reply, total tokens (prompt + reply) and tokens per second
    total = r.prompt_eval_count + r.eval_count
    tps = r.eval_count / (r.eval_duration / 1e9)
    print(r.message.content)
    print(f"Total tokens: {total}")
    print(f"Tokens/sec: {tps:.1f}")


def with_openai():
    print("With openai")
    client = OpenAI(base_url="http://127.0.0.1:11434/v1/", api_key="ollama")
    # TODO: print the same three things. Look at r.usage. What's missing?
    start = time.perf_counter()
    r = client.chat.completions.create(model=MODEL, messages=MESSAGES)
    elapsed = time.perf_counter() - start
    tps = r.usage.completion_tokens / elapsed
    print(r.choices[0].message.content)
    print(f"Total tokens: {r.usage.total_tokens}")
    print(f"Tokens/sec (whole request): {tps:.1f}")


with_ollama()
with_openai()
