# PicSage AI ✨🏭

**PicSage AI** is a **web-based image recognition & question-answering system**. Users can upload images from various categories such as **Anime (Manhwa), Cartoons, Celebrities, and Landmarks**. The system fetches **real-time information** for each query through DuckDuckGo’s API, providing accurate answers using trained models with a **FastAPI backend**.

---
**Create and activate a virtual environment**
## 🚀 How to Run Locally

1. **Clone the repository**
```bash
git clone https://github.com/iamAbhinav01/anisage-ai.git
cd anisage-ai/
python -m venv .venv

# Linux / Mac
source .venv/bin/activate

# Windows
.venv\Scripts\activate

**Install dependencies **
pip install requests[security] opencv-python numpy flask fastapi uvicorn transformers torch tensorflow PyYAML Pillow matplotlib pydantic

**Set environment variables**
# Linux / Mac
export GROQ_API_KEY="YOUR_API_KEY"

# Windows
set GROQ_API_KEY="YOUR_API_KEY"

**Run the FastAPI server**
uvicorn main:app --reload

**Open the frontend**

Navigate to http://localhost:8001
 in your browser.

Upload an image, ask questions, and see real-time answers with image preview and contextual information fetched via DuckDuckGo API.

**🎨 Features**

Real-Time Web Data Fetching:
Fetches latest information from DuckDuckGo for queries, supporting Anime, Cartoons, Celebrities, and Landmarks.

Image Recognition:
Recognizes characteristics in images using OpenCV and NumPy, providing accurate results across multiple categories.

Question Answering:
Users can ask questions about the uploaded image. NLP models generate answers and display contextual information alongside the image on the frontend.

**⚡ Future Improvements**

Voice Input & Text-to-Speech Responses:
Enable voice-based interaction for enhanced user experience.

Extended Image Support:
Allow any image type to be recognized with accurate contextual information.

Real-Time Updates:
Enhance system to provide more frequent updates and support additional image categories.

**📷 Suggested Test Images**

Anime / Manhwa: Naruto, One Piece, Solo Leveling

Cartoons: Mickey Mouse, SpongeBob, Tom & Jerry

Celebrities: Mohanlal, Tom Cruise, Emma Watson

Landmarks: Eiffel Tower, Taj Mahal, Statue of Liberty

Animals: Bengal Tiger, Golden Retriever