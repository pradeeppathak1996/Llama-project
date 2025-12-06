import requests
import os

def query_llama(prompt):
    url = "http://ollama:11434/api/generate"
    # payload = os.getenv("LLAMA_PAYLOAD")

    payload = {"model": "llama3", "prompt": prompt}
    response = requests.post(url, json=payload, stream=True)
    full_response = ""
    for line in response.iter_lines():
        if line:
            data = line.decode("utf-8")
            if '"response":"' in data:
                text = data.split('"response":"')[1].split('"')[0]
                full_response += text
    return full_response