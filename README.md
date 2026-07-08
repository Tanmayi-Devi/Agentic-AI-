# Multi-Agent Tech Newsletter Generator

An automated system designed to research complex technical topics and compile comprehensive, publication-ready newsletters using LangGraph and OpenAI.

## Project Architecture
This system utilizes a **Supervisor Orchestration Pattern**:
1. **Researcher Agent**: Interprets the user input, queries conceptual topics, and distills structured fact sheets.
2. **Writer Agent**: Consumes the raw analytical fact sheet and transforms it into engaging, stylized Markdown literature.
