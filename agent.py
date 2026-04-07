import os
from typing import Annotated, TypedDict
from typing_extensions import TypedDict

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from dotenv import load_dotenv

from tools import search_flights, search_hotels, calculate_budget, get_weather, get_tourist_attractions

# 0. Load environment variables
load_dotenv()

# 1. Đọc System Prompt
with open("system_prompt.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()

# 2. Khai báo State
class AgentState(TypedDict):
    # Annotated[list, add_messages] giúp tự động append tin nhắn mới vào history
    messages: Annotated[list, add_messages]

# 3. Khởi tạo LLM và Tools
tools_list = [search_flights, search_hotels, calculate_budget, get_weather, get_tourist_attractions]
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0) # Dùng temp=0 cho tính ổn định theo B4.pdf
llm_with_tools = llm.bind_tools(tools_list)

# 4. Agent Node
def agent_node(state: AgentState):
    messages = state["messages"]
    
    # Nếu chưa có SystemMessage trong history, hãy chèn vào đầu
    if not isinstance(messages[0], SystemMessage):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages
    
    response = llm_with_tools.invoke(messages)
    
    # === LOGGING (Hỗ trợ chấm điểm Code sạch) ===
    if response.tool_calls:
        for tc in response.tool_calls:
            print(f"---> Gọi tool: {tc['name']}({tc['args']})")
    else:
        print("---> Trả lời trực tiếp")
        
    return {"messages": [response]}

# 5. Xây dựng Graph
builder = StateGraph(AgentState)

# Thêm các nodes
builder.add_node("agent", agent_node)
tool_node = ToolNode(tools_list)
builder.add_node("tools", tool_node)

# Thiết lập các cạnh (Edges)
builder.add_edge(START, "agent")
builder.add_conditional_edges(
    "agent",
    tools_condition,
)
builder.add_edge("tools", "agent")

# Biên dịch Graph
graph = builder.compile()

# 6. Chat loop
if __name__ == "__main__":
    print("=" * 60)
    print("TravelBuddy - Trợ lý Du lịch Thông minh")
    print("Gõ 'quit' để thoát")
    print("=" * 60)

    while True:
        try:
            user_input = input("\nBạn: ").strip()
            if user_input.lower() in ["quit", "exit", "q"]:
                break
            
            if not user_input:
                continue

            print("\nTravelBuddy đang suy nghĩ...")
            
            # Gửi tin nhắn HumanMessage vào graph
            result = graph.invoke({"messages": [HumanMessage(content=user_input)]})
            
            # Lấy tin nhắn cuối cùng để hiển thị
            final_message = result["messages"][-1]
            print(f"\nTravelBuddy: {final_message.content}")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Có lỗi xảy ra: {e}")
