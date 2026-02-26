import requests
import json

def generate_answer(query, context_chunks):
    context = "\n\n".join(context_chunks)
    print("context", context)

    prompt = f"""
    Answer the question using the context below.

    Rules:  
    1. Maximum 1 sentence. 
    2. No introductory phrases. 

    Context:
    {context}

    Question:
    {query}
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "tinyllama:latest",
            "prompt": prompt,
            "stream": False,
        }
    )

    print("STATUS CODE:", response.status_code)

    return response.json()["response"]



# http://127.0.0.1:8000/query?q=What%20is%20mentioned%20in%20the%20PDF?
# http://127.0.0.1:8000/query?q=Which%20department%20has%20the%20highest%20average%20salary%20based%20on%20the%20CSV%20data?