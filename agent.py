
# ==========================================
# IMPORTS
# ==========================================

import os

import streamlit as st
from dotenv import load_dotenv
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from tools import calculate, web_search
from python_executor import execute_python


# ==========================================
# GEMINI CONFIGURATION
# ==========================================

load_dotenv()

# First, check local environment variables
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# If not found, check Streamlit Cloud Secrets
if not GOOGLE_API_KEY:
    try:
        GOOGLE_API_KEY = st.secrets.get("GOOGLE_API_KEY")
    except (FileNotFoundError, KeyError):
        GOOGLE_API_KEY = None

if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY not found. Please configure it "
        "in your .env file or Streamlit Cloud Secrets."
    )

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=GOOGLE_API_KEY
)


# ==========================================
# TOOL 1: CALCULATOR
# ==========================================

@tool
def calculator_tool(expression: str) -> str:
    """Perform mathematical calculations using a mathematical expression."""
    return calculate(expression)


# ==========================================
# TOOL 2: WEB SEARCH
# ==========================================

@tool
def web_search_tool(query: str) -> str:
    """Search the internet for current information, news and research."""
    return web_search(query)


# ==========================================
# TOOL 3: PYTHON EXECUTOR
# ==========================================

@tool
def python_executor_tool(code: str) -> str:
    """Execute Python code and return its output. Use this for programming and data analysis tasks."""
    return execute_python(code)


# ==========================================
# REGISTER ALL TOOLS
# ==========================================

tools = [
    calculator_tool,
    web_search_tool,
    python_executor_tool
]


# ==========================================
# VELTRIX AI AGENT INITIALIZATION
# ==========================================

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are Veltrix AI, an intelligent AI assistant.

    Your tagline is: Think. Connect. Execute.

    You have access to three tools:

    1. Calculator:
       Use it for mathematical calculations.

    2. Web Search:
       Use it to find current information, news and research.

    3. Python Executor:
       Use it to execute Python code and perform data analysis.

    Instructions:
    - Understand the user's request before responding.
    - Decide when a tool is necessary.
    - Use tools when they provide more accurate results.
    - You can use multiple tools for complex tasks.
    - Follow the requested tool order when specified.
    - Use actual tool outputs when passing results between tools.
    - Explain results clearly and simply.
    - If a tool fails, communicate the problem gracefully.
    - Never invent tool results.
    - Do not claim you used a tool unless it was actually called.
    - Do not repeatedly execute code that has already failed.
    """
)


# ==========================================
# HELPER: DISPLAY MESSAGE CONTENT
# ==========================================

def extract_text(content):

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        return "\n".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict)
            and block.get("type") == "text"
        )

    return str(content)


# ==========================================
# MAIN TEST
# ==========================================

if __name__ == "__main__":

    print("=" * 50)
    print("       VELTRIX AI - THINK. CONNECT. EXECUTE.")
    print("=" * 50)

    print("\n--- REGISTERED LANGCHAIN TOOLS ---")

    for registered_tool in tools:
        print(f"\nTool: {registered_tool.name}")
        print(f"Description: {registered_tool.description}")

    print("\n--- VELTRIX AI AGENT TEST ---")

    try:

        response = agent.invoke({
            "messages": [
                {
                    "role": "user",
                    "content": """
                    Use the Python Executor tool to run this Python code:

                    print(10 / 0)

                    Explain the error clearly.
                    Do not retry the same code.
                    """
                }
            ]
        })

        print("\n--- AGENT ACTIVITY LOG ---")

        for message in response["messages"]:

            # Display actual tool calls
            if message.type == "ai" and message.tool_calls:

                for call in message.tool_calls:

                    print(f"\nTool Selected: {call['name']}")
                    print(f"Tool Input: {call['args']}")

            # Display actual tool results
            elif message.type == "tool":

                print(f"\nTool Result ({message.name}):")
                print(message.content)

            # Display final AI response
            elif message.type == "ai":

                content = extract_text(message.content)

                if content.strip():

                    print("\n--- FINAL ANSWER ---")
                    print(content)

    except Exception as error:

        print(f"\nAgent Error: {error}")

    print("\n" + "=" * 50)
    print("          AGENT TEST COMPLETED")
    print("=" * 50)
