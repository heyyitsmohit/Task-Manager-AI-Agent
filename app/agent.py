from dotenv import load_dotenv
load_dotenv()
import os
from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from tools.task_tools import tools
from prompt.prompt import system_prompt

# llm = ChatOllama(
#     model="qwen3.5:397b-cloud",
#     streaming=False,
#     )

llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
    )

agent = create_agent(
    model = llm,
    tools = tools,
    system_prompt = system_prompt
)

def agent_invoke(content: str):
    response = agent.invoke({
        "messages": [{"role": "user", "content": content }]
        })
    ai_message  = (response["messages"][-1].content)
    return {"AI": ai_message}