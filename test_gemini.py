from google import genai

# Automatically reads GEMINI_API_KEY from your environment
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Reply with: Gemini API connection successful!",
)

print(response.text)