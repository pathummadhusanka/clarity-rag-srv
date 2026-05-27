from fastapi import FastAPI
import requests
from dotenv import load_dotenv
import os

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")

app = FastAPI()

def ask_llm(prompt):
	req = requests.post(
        f"{OLLAMA_URL}/api/generate",
		json={
            'model': OLLAMA_MODEL,
			'prompt': prompt,
			'stream': False
        }
    )
	return req.json()['response']


@app.get('/greet_llm')
def greet_llm():
	return {
		'response': ask_llm('Greet in maximum 5 words.')
    }