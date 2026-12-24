import ollama
import tiktoken

MODEL = "llama3.2:3b"
client = ollama.Client(host="http://127.0.0.1:11434")
gpt = tiktoken.get_encoding("o200k_base")

TEXTS = {
    "English": "The weather is very nice today. Let's go for a walk in the park.",
    "Hindi": "आज मौसम बहुत अच्छा है। चलो पार्क में टहलने चलते हैं।",
    "Code": "function add(a, b) {\n  return a + b;\n}\n\nconsole.log(add(2, 3));",
}


def count_llama(text):
    # raw=True skips the chat template, so only our text is counted
    r = client.generate(model=MODEL, prompt=text, raw=True, options={"num_predict": 1})
    return r.prompt_eval_count - 1  # minus the hidden "start of text" token


def pieces(text):
    # TODO 1: return a list with the text of each token
    # Hint: gpt.encode(text) gives the IDs, gpt.decode([one_id]) gives the text
    token_ids = gpt.encode(text)
    tokens = [gpt.decode([token_id]) for token_id in token_ids]
    return tokens


for name, text in TEXTS.items():
    # TODO 2: print name, characters, Llama tokens, GPT tokens,
    # and characters per Llama token
    characters = len(text)
    llama_tokens = count_llama(text)
    gpt_tokens = len(gpt.encode(text))
    characters_per_llama_token = characters / llama_tokens if llama_tokens else 0
    print(
        name, characters, llama_tokens, gpt_tokens, round(characters_per_llama_token, 2)
    )

for text in ["strawberry", " strawberry", "Strawberry", "12345678"]:
    print(pieces(text))
