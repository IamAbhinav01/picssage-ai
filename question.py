import os
import requests
from duckduckgo_search import DDGS

class QuestionGenerator:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
        self.model = "meta-llama/llama-4-maverick-17b-128e-instruct"

    def question_on_image(self, name: str, question: str) -> str:
        """Ask a question about a character/series with latest web info."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        # ✅ Fetch latest info from DuckDuckGo using DDGS
        try:
            ddgs = DDGS()
            search_results = ddgs.text(f"{name} {question}", max_results=3)
            web_context = "\n".join([res['body'] for res in search_results]) if search_results else "No additional info found."
        except Exception as e:
            print(f"[Warning] DuckDuckGo search failed: {e}")
            web_context = "No additional info found."

        prompt = f"""
You are an expert AI in anime, cartoons, manhwa, and general media.
Use the following latest info from the web to answer the question:

{web_context}

Character/Series: **{name}**
Question: {question}

Answer concisely and accurately.
"""

        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.5,
            "max_tokens": 512
        }

        try:
            response = requests.post(self.api_url, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()

            if "choices" in data and len(data["choices"]) > 0:
                return data["choices"][0]["message"]["content"].strip()

            return "Sorry, no valid response received."

        except Exception as e:
            print(f"[Error] QuestionGenerator failed: {e}")
            return "Sorry, I couldn't find the answer."
