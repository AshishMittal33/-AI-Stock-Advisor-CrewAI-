import os

# 🔥 Disable LiteLLM proxy & logging
os.environ["LITELLM_LOG"] = "ERROR"
os.environ["LITELLM_DISABLE_LOGGING"] = "true"
os.environ["CREWAI_TRACING_ENABLED"] = "false"

import streamlit as st
from dotenv import load_dotenv
from crew import stock_crew

load_dotenv()

st.set_page_config(page_title="AI Stock Advisor", layout="centered")
st.title("📈 AI Stock Advisor (CrewAI)")

st.write("Analyze stocks using multi-agent AI")

# ---- User Input ----
stock = st.text_input("Enter stock symbol (e.g. TESLA, AAPL)", "TESLA")

# ---- Run Crew ----
if st.button("Analyze Stock"):
    with st.spinner("Analyzing stock..."):
        try:
            result = stock_crew.kickoff(inputs={"stock": stock})
            st.success("Analysis completed!")
            st.markdown("### 📊 Result")
            st.write(result)
        except Exception as e:
            st.error("Something went wrong")
            st.code(str(e))
