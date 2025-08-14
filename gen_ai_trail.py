import google.generativeai as genai
import requests
import os
from PIL import Image
import io

# API configuration
genai.configure(api_key=os.environ["AIzaSyAYmlVWSdn8--5vTQjxAXl27OTD04Glwgg"])
API_URL = "https://api-inference.huggingface.co/models/black-forest-labs/FLUX.1-dev"
hf_key = os.environ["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"]
headers = {"Authorization": f"Bearer {hf_key}"}

# Model Creation
translation_model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="Translate from Tamil to English with the same number of words.",
)

content_generation_model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="Generate a story based on the given text without missing the given context.",
)


def query(payload):
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.content


# Translation
tamil_text = input("Enter Tamil text: ")
response = translation_model.generate_content(tamil_text)
translated = response.text
print("Translation:", translated)
print()

# Image generation
image_bytes = query({"inputs": translated})
img = Image.open(io.BytesIO(image_bytes))
img.show(title="Generated Image")


# Content Generation
content = content_generation_model.generate_content(translated)
print("Generated content:")
print(content.text)
