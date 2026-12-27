import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

messages = [
    SystemMessage("你是一个简洁的回答助手"),
    HumanMessage("用一句话解释什么是 Function Calling"),
]

resp = llm.invoke(messages)
print(resp.content)
print("--- usage ---")
print(resp.usage_metadata)
