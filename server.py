import base64
import ollama
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow React frontend to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def encode_image_bytes(image_bytes: bytes) -> str:
    return base64.b64encode(image_bytes).decode("utf-8")

@app.post("/analyze-image")
async def analyze_image(file: UploadFile = File(...)):
    # Read uploaded file
    image_bytes = await file.read()
    image_base64 = encode_image_bytes(image_bytes)

    response = ollama.chat(
        model="moondream:latest",
        messages=[
            {
                "role": "user",
                "content": "Generate an Instagram caption for this image.",
                "images": [image_base64]
            }
        ]
    )

    result = response["message"]["content"]
    return {"result": result}
