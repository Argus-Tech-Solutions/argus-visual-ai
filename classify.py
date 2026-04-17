import httpx, base64, json

def classify_image(image_path: str, api_key: str) -> dict:
    with open(image_path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode()
    payload = {
        "contents": [{"parts": [
            {"text": "Describe and classify the objects in this image."},
            {"inline_data": {"mime_type": "image/jpeg", "data": image_data}}
        ]}]
    }
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro-vision:generateContent?key={api_key}"
    r = httpx.post(url, json=payload, timeout=30)
    return r.json()

if __name__ == "__main__":
    print("Usage: classify_image('photo.jpg', 'YOUR_API_KEY')")
