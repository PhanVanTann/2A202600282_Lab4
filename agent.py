from typing import Annotated
from urllib import response
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from tools import search_flights, search_hotels, calculate_budget
from dotenv import load_dotenv
import os

load_dotenv()
from logging_util import setup_logger

logger = setup_logger()

# 1. Đọc System Prompt
with open("system_prompt.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()

# 2. Khai báo State
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
# 3. Khởi tạo LLM và Tools
tools_list = [search_flights, search_hotels, calculate_budget]

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

llm_with_tools = llm.bind_tools(tools_list)


# 4. Agent Node
def agent_node(state: AgentState):
    messages = state["messages"]

    if not isinstance(messages[0], SystemMessage):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages

    response = llm_with_tools.invoke(messages)
# === LOGGING ===
    if response.tool_calls:
        for tc in response.tool_calls:
            print(f"Gọi tool: {tc['name']}({tc['args']})")
    else:
        print("Trả lời trực tiếp")

    return {"messages": [response]}


# 5. Xây dựng Graph
builder = StateGraph(AgentState)

builder.add_node("agent", agent_node)

tool_node = ToolNode(tools_list)
builder.add_node("tools", tool_node)


# ✅ Khai báo edges (phần bạn cần làm)

# Bắt đầu → agent
builder.add_edge(START, "agent")

# agent → tools hoặc END (tùy có gọi tool hay không)
builder.add_conditional_edges(
    "agent",
    tools_condition
)
# tools → quay lại agent
builder.add_edge("tools", "agent")
# Compile graph
graph = builder.compile()
# 6. Chat loop
if __name__ == "__main__":
    print("=" * 60)
    print("TravelBuddy - Trợ lý Du lịch Thông minh")
    print("Gõ 'quit' để thoát")
    print("=" * 60)
    
    while True:
        user_input = input("\nBạn: ").strip()

        if user_input.lower() in ("quit", "exit", "q"):
            break

        print("\nTravelBuddy đang suy nghĩ...")
        
        logger.info("TravelBuddy đang suy nghĩ...")
        logger.info(f"User: {user_input}")
        result = graph.invoke({
            "messages": [("human", user_input)]
        })

        final = result["messages"][-1]
        logger.info(f"Bot: {final.content}")