import ollama

MODEL = "llama3.2:3b"
SECRET = "The secret code is BLUE-TIGER-42."
QUESTION = "What is the secret code? Reply with the code only, or say NOT FOUND."
client = ollama.Client(host="http://127.0.0.1:11434")


def build_prompt(notes, position):
    lines = [
        f"Note {i}: the weekly team meeting moved to room {i}."
        for i in range(1, notes + 1)
    ]
    # TODO 1: put SECRET first in lines if position is "start", otherwise last
    if position == "start":
        lines.insert(0, SECRET)
    else:
        lines.append(SECRET)
    return "\n".join(lines) + "\n\n" + QUESTION


def ask(prompt, num_ctx):
    # TODO 2: call client.chat with the prompt as one user message and these
    # options: num_ctx, temperature 0, num_predict 30.
    # Return two values: the reply text and prompt_eval_count
    r = client.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"num_ctx": num_ctx, "temperature": 0, "num_predict": 30},
    )

    return r.message.content, r.prompt_eval_count


TESTS = [
    # (50, "start", 2048),
    # (300, "start", 2048),
    # (300, "end", 2048),
    # (300, "start", 8192),
    (65, "end", 2048),
    (300, "end", 8192),
]
for notes, position, num_ctx in TESTS:
    reply, tokens = ask(build_prompt(notes, position), num_ctx)
    print(
        f"{notes} notes | code at {position} | num_ctx {num_ctx} | read {tokens} tokens | {reply}"
    )
