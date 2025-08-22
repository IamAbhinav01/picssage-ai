import os
import base64
import requests
from dotenv import load_dotenv

load_dotenv()

class ImageIdentifier:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
        self.model = "meta-llama/llama-4-maverick-17b-128e-instruct"

    def identify(self, image_bytes: bytes):
        """Send image to Groq API and try to identify it (works for anime, cartoons, real-life, logos, etc.)."""
        encoded_image = base64.b64encode(image_bytes).decode()
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        prompt = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": """You are an expert AI trained to recognize **any type of image**: 
anime, manhwa, cartoons, movies, TV series, real-life people, animals, objects, places, or logos.

Analyze the given image and provide structured details if possible.

Respond strictly in the following format:

- **Name**: <main subject / character / object>
- **Description**: <short description; if fictional, mention the series/manhwa/movie it belongs to, otherwise describe the object/person/place>
- **Origin**: <country of origin OR context (e.g. company for logos, country for series, "Real-life" if natural)>
- **Category**: <Anime / Cartoon / Manhwa / Movie / TV Series / Real-life / Object / Logo / Other>
- **Status**: <Ongoing, Completed, or N/A>

If you cannot identify the image, return exactly:
Unknown"""
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{encoded_image}"
                            }
                        }
                    ]
                }
            ],
            "temperature": 0.3,
            "max_tokens": 1024
        }

        try:
            response = requests.post(self.api_url, headers=headers, json=prompt)
            response.raise_for_status()
            result = response.json()["choices"][0]["message"]["content"].strip()

            # Extract just the name for convenience
            name = self.extract_name(result)
            return result, name

        except Exception as e:
            print(f"[Error] ImageIdentifier API failed: {e}")
            return "Unknown", ""

    def extract_name(self, content: str) -> str:
        """Extract the Name field from the model's response."""
        for line in content.splitlines():
            if line.lower().startswith("- **name**:"):
                return line.split(":", 1)[1].strip()
        return "Unknown"
