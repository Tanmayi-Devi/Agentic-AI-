from typing import Annotated, TypedDict, Sequence
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from agents.researcher import researcher_agent
from agents.writer import writer_agent

# 1. Define the shared state structure
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]

# 2. Initialize the Graph
workflow = StateGraph(AgentState)

# 3. Add our agent nodes
workflow.add_node("Researcher", researcher_agent)
workflow.add_node("Writer", writer_agent)

# 4. Corrected Routing Logic
def supervisor_router(state: AgentState) -> str:
    messages = state.get("messages", [])
    
    # Count how many messages are in the history to know exactly where we are
    # 1 message = Just the initial user prompt -> Send to Researcher
    if len(messages) == 1:
        return "Researcher"
    
    # 2 messages = User prompt + Researcher notes -> Send to Writer
    if len(messages) == 2:
        return "Writer"
    
    # 3 or more messages = Writer has finished -> End the loop
    return END

# 5. Build the explicit graph layout
workflow.add_conditional_edges(START, supervisor_router, {"Researcher": "Researcher", "Writer": "Writer", END: END})
workflow.add_conditional_edges("Researcher", supervisor_router, {"Writer": "Writer", END: END})
workflow.add_conditional_edges("Writer", supervisor_router, {END: END})

# 6. Compile the application
app = workflow.compile()

if __name__ == "__main__":
    print("--- Starting Multi-Agent System ---")
    inputs = {"messages": [HumanMessage(content="Multi-Agent LLM Orchestration in 2026")]}
    final_output = app.invoke(inputs)
    
    print("\n=== FINAL GENERATED NEWSLETTER ===")
    # Print the final message written by the Writer Agent
    print(final_output["messages"][-1].content)
