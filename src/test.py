from google import genai

client = genai.Client(api_key="AIzaSyBSvuU8OUqbv3E2JuAVi8Md2yd-3jwWwjk")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain water intake"
)

print(response.text)