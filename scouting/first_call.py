from openai import OpenAI

client = OpenAI()

messages = [
    {"role": "system", "content": "Eres un analista de scouting de fútbol. Responde en español, en 3 frases como máximo" },
    {"role": "user", "content": "¿Como va el Zaragoza en liga?"}
]

response = client.chat.completions.create(model="gpt-4.1-mini", messages=messages, temperature=0)

answer = response.choices[0].message.content
input_tokens = response.usage.prompt_tokens
output_tokens = response.usage.completion_tokens

print("Respuesta: ", answer)
print("Tokens de entrada: ", input_tokens)
print("Tokens de salida: ", output_tokens)