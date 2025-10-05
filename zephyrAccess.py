import os
import requests
import streamlit as st
from dotenv import load_dotenv
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langchain_ollama import ChatOllama

# Load env
load_dotenv()

ZEPHYR_BASE = "https://api.zephyrscale.smartbear.com/v2"
ZEPHYR_API_TOKEN = os.getenv("ZEPHYR_API_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {ZEPHYR_API_TOKEN}",
    "Content-Type": "application/json",
}

# Define tools
@tool
def get_testcase(testcase_key: str) -> dict:
    """Retrieve a test case by key (e.g., TC-123)."""
    url = f"{ZEPHYR_BASE}/testcases/{testcase_key}"
    resp = requests.get(url, headers=HEADERS)
    if resp.status_code != 200:
        return {"error": f"Failed {resp.status_code}", "details": resp.text}
    return resp.json()

@tool
def get_test_cycle(cycle_id: str) -> dict:
    """Retrieve a test cycle by ID."""
    url = f"{ZEPHYR_BASE}/testcycles/{cycle_id}"
    resp = requests.get(url, headers=HEADERS)
    if resp.status_code != 200:
        return {"error": f"Failed {resp.status_code}", "details": resp.text}
    return resp.json()

# LLM
llm = ChatOllama(
    model="llama3.1:8b",
    temperature=0,
    base_url="http://localhost:11434"
)

# Agent
agent = create_react_agent(
    model=llm,
    tools=[get_testcase, get_test_cycle],
)

# --- Streamlit UI ---
st.set_page_config(page_title="Zephyr Agent", layout="wide")

st.title("Zephyr Agent")
st.write("Ask about test cases or cycles from ZephyrScale.")

# Input box
user_input = st.text_area("Enter your query:", height=100)

if st.button("Run Agent"):
    if user_input.strip():
        with st.spinner("Running agent..."):
            result = agent.invoke({
                "messages": [{"role": "user", "content": user_input}]
            })

            result_content = result["messages"][-1].content

            # Scrollable output box
            st.markdown(
                f"""
                <div style="height:300px; overflow-y:auto; border:1px solid #ccc; padding:10px; background:#f9f9f9;">
                    {result_content}
                </div>
                """,
                unsafe_allow_html=True,
            )
    else:
        st.warning("Please enter a query before running the agent.")
