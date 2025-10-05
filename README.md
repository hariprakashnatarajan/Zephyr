**Zephyr Agent with LangGraph + Ollama**

A simple AI agent that connects to Zephyr Scale using LangGraph, powered by Ollama, and presented through a Streamlit web interface.
Ask natural-language questions to fetch Zephyr test cases and test cycles instantly.

**Features**

Query Zephyr test cases and test cycles by key or ID
Uses LangGraph ReAct agent for reasoning and tool usage
Powered by local Ollama (Llama 3.1) model
Streamlit UI with scrollable output

**Components**

LangGraph – orchestrates reasoning & tool calls
ChatOllama – connects to local LLM
Zephyr Tools – call Zephyr REST API endpoints
Streamlit – provides the web UI

**Extend**

Add new tools for:
Creating or updating test cases
Summarizing test execution results
Integrating with Jira or CI/CD pipelines


MIT © 2025 — Made for intelligent QA automation