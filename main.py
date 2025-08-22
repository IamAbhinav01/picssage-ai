from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from cartoonimagefinder import preprocess_image
from person_detector import ImageIdentifier
from question import QuestionGenerator
import base64
import os

# FastAPI app
app = FastAPI(title="PicSage AI")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static folder for CSS/JS
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize detectors
cartoon_finder = ImageIdentifier()
question_gen = QuestionGenerator()

# Serve frontend HTML
@app.get("/", response_class=HTMLResponse)
async def index():
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

# Identify character/object
@app.post("/identify")
async def identify_character(image_file: UploadFile = File(...)):
    image_bytes = await image_file.read()
    processed_img, _ = preprocess_image(image_bytes)
    if processed_img is None:
        raise HTTPException(status_code=400, detail="Invalid or unreadable image")

    result, name = cartoon_finder.identify(processed_img)
    image_base64 = base64.b64encode(processed_img).decode()
    
    return {"character": name, "details": result, "image": image_base64}

# Answer question
@app.post("/question")
async def ask_question(payload: dict):
    name = payload.get("name")
    question = payload.get("question")
    if not name or not question:
        raise HTTPException(status_code=400, detail="Missing name or question")
    
    answer = question_gen.question_on_image(name, question)
    return {"character": name, "question": question, "answer": answer}
