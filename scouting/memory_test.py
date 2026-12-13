from openai import OpenAI

client = OpenAI()

messages = [
    {"role": "system", "content": "Eres un analista de scouting de fútbol. Responde en español, en 3 frases como máximo" },
    {"role": "user", "content": "Mi jugador favorito es Bellingham y es mediocentro."}
]

response = client.chat.completions.create(model="gpt-4.1-mini", messages=messages, temperature=0)

messages.append({"role": "assistant", "content": response.choices[0].message.content})
messages.append({"role": "user", "content": "¿Cuál es mi jugador favorito?"})

list_B = [
    {"role": "system", "content": "Eres un analista de scouting de fútbol. Responde en español, en 3 frases como máximo" },
    {"role": "user", "content": "¿Cuál es mi jugador favorito?"}
]

response_A = client.chat.completions.create(model="gpt-4.1-mini", messages=messages, temperature=0)
response_B = client.chat.completions.create(model="gpt-4.1-mini", messages=list_B, temperature=0)

answer_A = response_A.choices[0].message.content
answer_B = response_B.choices[0].message.content
input_tokens_A = response_A.usage.prompt_tokens
input_tokens_B = response_B.usage.prompt_tokens
output_tokens_A = response_A.usage.completion_tokens
output_tokens_B = response_B.usage.completion_tokens

print("Respuesta A: ", answer_A)
print("Tokens de entrada A: ", input_tokens_A)
print("Tokens de salida A: ", output_tokens_A)

print("Respuesta B: ", answer_B)
print("Tokens de entrada B: ", input_tokens_B)
print("Tokens de salida B: ", output_tokens_B)