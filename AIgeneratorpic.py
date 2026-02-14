import requests
import json
import os
import base64
from config import REVE_API_KEY

# Set your API key
os.getenv(REVE_API_KEY)

def generate_picture (prompt):
# Set up headers
    headers = {
        "Authorization": f"Bearer {REVE_API_KEY}",
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

# Set up request payload
    payload = {
        "prompt": prompt,
        "aspect_ratio": "1:1",
        "version": "latest"
    }

    response = requests.post(
            "https://api.reve.com/v1/image/create",
            headers=headers,
            json=payload
    )

    result = response.json()
    print(f"Request ID: {result['request_id']}")
    print(f"Credits used: {result['credits_used']}")
    print(f"Credits remaining: {result['credits_remaining']}")

    if result.get("content_violation"):
        return None

    image_base64 = result["image"]
    image_bytes = base64.b64decode(image_base64)

    filename = "hasil.png"
    with open(filename, "wb") as f:
        f.write(image_bytes)

    return filename
