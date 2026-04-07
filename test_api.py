import os 
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
print("OPENROUTER_API_KEY:", os.getenv("OPENROUTER_API_KEY"))
llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
print(llm.invoke("Hello").content)