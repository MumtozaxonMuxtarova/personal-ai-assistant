
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage
from langchain_anthropic import ChatAnthropic

from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition

from config import (
    ANTHROPIC_API_KEY,
    MODEL_NAME,
    SYSTEM_PROMPT,
)

from tools.calculator import calculate
from tools.time_tool import get_current_datetime
from tools.weather import get_weather
from rag.retriever import search_knowledge


# 1. Calculator Tool
@tool
def calculator_tool(expression: str) -> str:
    """Calculate a mathematical expression such as 25 * 4 or 100 / 5."""
    return calculate(expression)


# 2. Time Tool
@tool
def time_tool() -> str:
    """Get the current date and time in Tashkent timezone."""
    return get_current_datetime()


# 3. Weather Tool
@tool
def weather_tool(city: str) -> str:
    """Get current weather information for a specified city."""
    return get_weather(city)


# 4. RAG Knowledge Search Tool
@tool
def knowledge_search(query: str) -> str:
    """Search the personal assistant's local knowledge base for information."""
    return search_knowledge(query)


# 5. Collect all tools
tools = [
    calculator_tool,
    time_tool,
    weather_tool,
    knowledge_search,
]


# 6. Initialize Claude
llm = ChatAnthropic(
    model=MODEL_NAME,
    api_key=ANTHROPIC_API_KEY,
    max_tokens=1500,
)

# Allow Claude to call tools
llm_with_tools = llm.bind_tools(tools)


# 7. Agent node
def call_model(state: MessagesState):
    """Send conversation messages to Claude and get its response."""

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        *state["messages"],
    ]

    response = llm_with_tools.invoke(messages)

    return {"messages": [response]}


# 8. Build LangGraph workflow
workflow = StateGraph(MessagesState)

# Add nodes
workflow.add_node("agent", call_model)
workflow.add_node("tools", ToolNode(tools))

# Define workflow connections
workflow.add_edge(START, "agent")

workflow.add_conditional_edges(
    "agent",
    tools_condition,
)

workflow.add_edge("tools", "agent")


# 9. Compile graph
assistant = workflow.compile()


# 10. Test agent
if __name__ == "__main__":
    print("Personal AI Assistant - LangGraph")
    print("Testing calculator tool...\n")

    result = assistant.invoke({
        "messages": [
            {
                "role": "user",
                "content": "125 * 8 ni hisoblab ber."
            }
        ]
    })

    print(result["messages"][-1].content)
