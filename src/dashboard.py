import streamlit as st
import pandas as pd
from datetime import datetime
from agent import WaterIntakeAgent
from database import log_water_intake, get_intake_history

# Page config
st.set_page_config(page_title="💧 Water Tracker", layout="wide")

# Custom CSS for better UI
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 8px;
        padding: 0.5em 1em;
    }
    .stTextInput, .stNumberInput {
        border-radius: 8px;
    }
    </style>
""", unsafe_allow_html=True)

# Session state
if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False

# Sidebar
st.sidebar.title("📊 Water Tracker Menu")
st.sidebar.markdown("### 👤 User Settings")

user_id = st.sidebar.text_input("User ID", value="user123")

if st.sidebar.button("▶ Start Tracking"):
    st.session_state.tracker_started = True

st.sidebar.markdown("---")
st.sidebar.markdown("### 📈 History")

history = get_intake_history(user_id)
if history:
    df_sidebar = pd.DataFrame(history, columns=["Intake", "Timestamp", "Date"])
    st.sidebar.dataframe(df_sidebar, use_container_width=True)
else:
    st.sidebar.write("No history yet")

# Main UI
st.title("💧 Water Intake Tracker")

if not st.session_state.tracker_started:
    st.info("Click 'Start Tracking' from sidebar to begin")

if st.session_state.tracker_started:
    col1, col2 = st.columns(2)

    # LEFT: Input section
    with col1:
        st.subheader("📝 Log Intake")

        intake_ml = st.number_input("Enter water intake (ml)", min_value=0, step=100)

        if st.button("💾 Log Intake"):
            log_water_intake(user_id, intake_ml)

            agent = WaterIntakeAgent()
            feedback = agent.analyze_intake(intake_ml)

            st.success(f"✅ Logged {intake_ml} ml")
            st.info(f"🤖 AI Feedback: {feedback}")

    # RIGHT: Summary
    with col2:
        st.subheader("📊 Today's Summary")

        if history:
            df = pd.DataFrame(history, columns=["Intake", "Timestamp", "Date"])
            total = df["Intake"].sum()

            st.metric("💧 Total Intake (ml)", total)

            if total < 2000:
                st.warning("⚠️ You need more water!")
            else:
                st.success("✅ Good hydration level!")

        else:
            st.write("No data yet")

# Bottom table
st.markdown("---")
st.subheader("📜 Full History")

if history:
    df = pd.DataFrame(history, columns=["Intake (ml)", "Timestamp", "Date"])
    st.dataframe(df, use_container_width=True)
else:
    st.write("No intake history found.")