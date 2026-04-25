from fastapi import FastAPI
from pydantic import BaseModel
from src.agent import WaterIntakeAgent
from src.database import log_water_intake, get_intake_history
from src.logger import log_message, log_error   
app = FastAPI()
class WaterIntakeRequest(BaseModel):
    user_id: str
    intake_ml: int


@app.post("/log_intake")

def log_intake(request: WaterIntakeRequest):
    try:
        log_water_intake(request.user_id, request.intake_ml)
        log_message(f"Logged {request.intake_ml} ml for user {request.user_id}")

        agent = WaterIntakeAgent()
        feedback = agent.analyze_intake(request.intake_ml)

        return {"message": "Intake logged successfully", "feedback": feedback}
    except Exception as e:
        log_error(f"Error logging intake: {str(e)}")
        return {"error": "Failed to log intake"}
    

@app.get("/history/{user_id}")
async def get_history(user_id: str):
        history = get_intake_history(user_id)
        log_message(f"Retrieved history for user {user_id}")
        return {"history": history, "user_id": user_id}
    