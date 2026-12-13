from openai import OpenAI

client = OpenAI()

temperatures = [0,1]
model = "gpt-4.1-mini"
messages = [{"role": "user", "content": "Inventa un apodo para un extremo muy rápido. Responde solo con el apodo."}]
apodos = []

for t in temperatures:
    for i in range(5):
        response = client.chat.completions.create(model=model, messages=messages, temperature=t)
        apodos.append((t, response.choices[0].message.content))
        
print(apodos)