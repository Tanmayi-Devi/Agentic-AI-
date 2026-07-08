from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

def researcher_agent(state: dict) -> dict:
    """Simulates a research agent gathering facts on a given topic."""
    messages = state.get("messages", [])
    topic = messages[-1].content if messages else "Agentic AI"
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
    
    system_prompt = (
        "You are an expert Research Agent. Your job is to break down the topic, "
        "identify key technical facts, use cases, and current challenges."
    )
    
    response = llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Research this topic thoroughly: {topic}"}
    ])
    
    # We explicitly return a HumanMessage with name="Researcher"
    return {"messages": [HumanMessage(content=response.content, name="Researcher")]}
