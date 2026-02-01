from google import genai
from google.genai import types
import base64

# ------------------------------
# Replace with your API key
# ------------------------------
API_KEY = "AIzaSyCqEbBDyjZJ6FTGFa_w20yv7KKBuQhacSA"

# ------------------------------
# Load image bytes
# ------------------------------
with open("leaf.jpg", "rb") as f:
    image_bytes = f.read()

# Create the client
client = genai.Client(api_key=API_KEY)

# Prepare image input
image_part = types.Part.from_bytes(
    data=image_bytes,
    mime_type="image/jpeg"
)

# Ask a simple question about the image
prompt = "What is shown in this image?"

# Call the model
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[image_part, prompt],
)

# Print output text
print("Response:")
print(response.text)
