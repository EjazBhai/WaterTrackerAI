# 💧 AI Water Intake Tracker

AI-powered Water Intake Tracker using Streamlit, FastAPI, and Google Gemini API for smart hydration insights.

---

## 🚀 Features

- 💧 Log daily water intake  
- 🤖 AI-based hydration feedback (Google Gemini)  
- 📊 View intake history  
- 🌐 FastAPI backend support  
- 🎨 Interactive Streamlit dashboard  

---

## 🛠️ Tech Stack

- Python  
- Streamlit  
- FastAPI  
- SQLite  
- LangChain  
- Google Gemini API  

---

## 📂 Project Structure


WaterTracker-Agentic-AI/
│
├── src/
│ ├── agent.py
│ ├── api.py
│ ├── dashboard.py
│ ├── database.py
│
├── requirements.txt
├── .env
└── water_tracker.db



Create virtual environment
python -m venv venv
venv\Scripts\activate

 Install dependencies
pip install -r requirements.txt

Add API key
Create a .env file:
GEMINI_API_KEY=your_api_key_here

Run the App
Streamlit UI
streamlit run src/dashboard.py
FastAPI Backend
python -m uvicorn src.api:app --reload
