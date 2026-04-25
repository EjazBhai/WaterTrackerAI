import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
    google_api_key=gemini_api_key
)

class WaterIntakeAgent:
    def __init__(self):
        self.history = []

    def analyze_intake(self, intake_ml):
        prompt = f"""
        You are a helpful assistant that helps users track their water intake.
        The user has consumed {intake_ml} ml of water.
        Provide feedback on their hydration status.
        """

        response = llm.invoke(prompt)
        return response.content


if __name__ == "__main__":
    agent = WaterIntakeAgent()
    intake_ml = 500
    feedback = agent.analyze_intake(intake_ml)
    print(feedback)