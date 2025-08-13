from google import genai


GEMINI_API_KEY = 'AIzaSyBEebUEV5o48Z1PNJe1HIgoOeFXyTA0yZo'
# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Explain how AI works in a few words"
)
print(response.text)