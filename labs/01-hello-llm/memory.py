import ollama

MODEL = "llama3.2:3b"
intro = {"role": "user", "content": "Hi, my name is Hitesh."}
question = {"role": "user", "content": "What is my name?"}

first = ollama.chat(model=MODEL, messages=[intro])
print("first chat response: ", first.message.content)
print("prompt tokens: ", first.prompt_eval_count)

a = ollama.chat(model=MODEL, messages=[question])
print("A:", a.message.content, "| prompt tokens:", a.prompt_eval_count)

b = ollama.chat(model=MODEL, messages=[intro, first.message, question])
print("B:", b.message.content, "| prompt tokens:", b.prompt_eval_count)
