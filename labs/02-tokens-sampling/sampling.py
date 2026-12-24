import math

import ollama

MODEL = "llama3.2:3b"
PROMPT = "Invent a name for a coffee shop. Reply with the name only."
OFF = {"top_k": 0, "top_p": 1.0}  # switches both filters off
client = ollama.Client(host="http://127.0.0.1:11434")


def next_token_probs(prompt):
    r = client.generate(
        model=MODEL,
        prompt=prompt,
        raw=True,
        logprobs=True,
        top_logprobs=10,
        options={"num_predict": 1},
    )
    # the model returns log(probability), so exp() turns it back
    return {t.token: math.exp(t.logprob) for t in r.logprobs[0].top_logprobs}


def with_temperature(probs, temperature):
    # TODO 1: raise each probability to the power (1 / temperature),
    # then divide each result by their sum, so they add up to 1 again.
    # Return a dict of token -> new probability
    adjusted = {
        token: probability ** (1 / temperature) for token, probability in probs.items()
    }
    total = sum(adjusted.values())
    final_adjusted = {
        token: probability / total for token, probability in adjusted.items()
    }
    return final_adjusted


def run_five(options):
    # TODO 2: call client.generate 5 times with PROMPT and these options,
    # and return the 5 replies as a list of strings
    replies = []

    for _ in range(5):
        r = client.generate(model=MODEL, prompt=PROMPT, options=options)

        replies.append(r.response)
    return replies


probs = next_token_probs("The best pet to have at home is a")
for t in [0.2, 0.7, 1.0, 1.5]:
    top = list(with_temperature(probs, t).items())[:5]
    print(f"T={t}:", "  ".join(f"{token!r} {p:.0%}" for token, p in top))

SETTINGS = {
    "temp 0": {"temperature": 0, **OFF},
    "temp 0.7": {"temperature": 0.7, **OFF},
    "temp 1.2": {"temperature": 1.2, **OFF},
    "temp 1.2, top_k 3": {"temperature": 1.2, "top_k": 3, "top_p": 1.0},
    "temp 1.2, top_p 0.5": {"temperature": 1.2, "top_k": 0, "top_p": 0.5},
}
for label, options in SETTINGS.items():
    replies = run_five(options)
    print(f"\n{label}: {len(set(replies))} different out of 5")
    print("  ", replies)
