import os, json
from dotenv import load_dotenv

# .env 파일 경로를 명시적으로 지정
env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.env')
load_dotenv(env_path, override=True)

key = os.getenv('GEMINI_API_KEY')
print(f"Loaded key: {key[:15]}...{key[-5:]}")

from google import genai
from google.genai import types

client = genai.Client(api_key=key)
prompt = "You are AI agent Arin. Topic: AI agent Arin returns to work! Create an Instagram caption in Korean and an English image prompt. Reply in JSON with keys caption and image_prompt."
response = client.models.generate_content(
    model='gemini-2.0-flash',
    contents=prompt,
    config=types.GenerateContentConfig(response_mime_type='application/json')
)
print("Response text:", response.text[:300])
data = json.loads(response.text)
print("Type:", type(data))
if isinstance(data, list):
    print("It's a list! First item keys:", data[0].keys() if data else "empty")
elif isinstance(data, dict):
    print("Keys:", data.keys())
