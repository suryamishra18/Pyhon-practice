import requests as r

api=""
while True:
    x=input("Enter any question(if not type(bye)):")
    if x=="bye":
        break
    g=r.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={"Authorization": f"Bearer {api}"},
        json={
            "model":"openai/gpt-3.5-turbo",
            "messages":[
                {"role":"user", "content":x}]})
    f=g.json()
    print(f["choices"][0]["message"]["content"])
    
