
import os
import json
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).parent
OUTPUT = ROOT / "output"
OUTPUT.mkdir(exist_ok=True)

def load_products():
    with open(ROOT / "products.json", encoding="utf-8") as f:
        return json.load(f)["products"]

def generate_script(product, style):
    if os.getenv("JARVIS_MOCK", "1") == "1":
        return {
            "product": product["name"],
            "style": style,
            "language": "Hindi",
            "scenes": [
                {
                    "duration": 10,
                    "visual": "Product introduction",
                    "voiceover": f"क्या आप जानते हैं? {product['name']} आपके रोज़मर्रा के काम को आसान बना सकता है!",
                    "caption": product["name"]
                },
                {
                    "duration": 10,
                    "visual": "Show product benefits",
                    "voiceover": "इसे इस्तेमाल करना आसान है और यह रोज़मर्रा के लिए बहुत उपयोगी है।",
                    "caption": "आसान और उपयोगी"
                },
                {
                    "duration": 10,
                    "visual": "Product and call to action",
                    "voiceover": f"अधिक जानकारी के लिए अभी विज़िट करें। कीमत {product['price']}।",
                    "caption": "अभी देखें!"
                }
            ]
        }

    from google import genai

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    prompt = f"""
Create a truthful, persuasive 30-second Hindi product advertisement.

Product: {json.dumps(product, ensure_ascii=False)}
Style: {style}

Return ONLY valid JSON with this structure:
{{
  "product": "{product['name']}",
  "style": "{style}",
  "language": "Hindi",
  "scenes": [
    {{
      "duration": 10,
      "visual": "visual description",
      "voiceover": "Hindi narration",
      "caption": "short Hindi caption"
    }}
  ]
}}

Create exactly 3 scenes. Do not invent product features.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]

    return json.loads(text)

def main():
    products = load_products()
    date = datetime.now().strftime("%Y%m%d_%H%M%S")

    for product in products:
        folder = OUTPUT / f"{date}_{product['id']}"
        folder.mkdir(parents=True, exist_ok=True)

        for style in ["cinematic", "influencer"]:
            script = generate_script(product, style)

            path = folder / f"{style}_script.json"
            with open(path, "w", encoding="utf-8") as f:
                json.dump(script, f, ensure_ascii=False, indent=2)

            print(f"Created: {path}")

    print("\nJARVIS script generation completed!")

if __name__ == "__main__":
    main()
