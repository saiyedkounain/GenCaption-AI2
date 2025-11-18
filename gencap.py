import ollama
import base64

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

image_path = "./img2.jpeg"   
image_base64 = encode_image(image_path)

response = ollama.chat(
    model="moondream:latest",
    messages=[
        {
            "role": "user",
            "content": "Generate Instagram caption for this image.",
            "images": [image_base64]
        }
    ]
)

print("AI Response: ")
print(response["message"]["content"])
