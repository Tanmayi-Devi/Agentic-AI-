from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

def writer_agent(state: dict) -> dict:
    messages = state.get("messages", [])
    
    research_notes = ""
    for msg in reversed(messages):
        if getattr(msg, "name", "") == "Researcher" or (len(messages) > 1 and msg != messages[0]):
            research_notes = msg.content
            break

    if not research_notes:
        research_notes = "Multi-Agent LLM Orchestration in 2026 patterns like LangGraph, Supervisor, and Pipelines."

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
    
    system_prompt = (
        "You are a professional Tech Newsletter Writer. Write a complete, detailed Markdown newsletter article "
        "based on the research notes. You MUST write at least 3 full paragraphs: an Introduction section, "
        "a Key Technical Insights section, and a Future Outlook section. Make it detailed and long."
    )
    
    response = llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Transform these notes into a complete multi-paragraph newsletter report:\n\n{research_notes}"}
    ])
    
    return {"messages": [HumanMessage(content=response.content, name="Writer")]}
