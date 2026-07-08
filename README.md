# Multi-Agent AI Tech Newsletter Generator

An automated, enterprise-ready multi-agent system built using LangGraph, LangChain, and OpenAI. This system is designed to solve the problem of information overload by orchestrating specialized AI agents to collaborate on deep factual research and high-quality content synthesis.

## 📋 Problem Statement & Relevance

In rapidly evolving technology domains, keeping up with the latest advancements requires parsing massive volumes of raw data, research papers, and technical documentations. For a single human or a generic LLM prompt, this poses two significant challenges:
1. **Context Blending:** Single prompts often struggle to balance strict factual accuracy with engaging narrative writing simultaneously.
2. **Information Sifting:** Raw data needs to be systematically extracted, verified, and structured before formatting can even begin.

This project solves this bottleneck by establishing a **digital assembly line**. It decouples the heavy computational task of factual research from the creative task of professional writing, enabling scalable, automated, and highly customized technical knowledge generation.

---

## 🛠️ System Architecture & Orchestration Design

This system leverages a **Supervisor Orchestration Pattern** managed via an explicit state workflow graph inside `LangGraph`. Instead of linear execution, the system maintains a shared state history and dynamically routes tasks based on the system state.

  [ START ]
      │
      ▼
┌──────────────┐
│  Supervisor  │◄────────────────────────┐
│    Router    │                         │
└──────┬───────┘                         │
│                                 │
├───────────────┐                 │
▼               ▼                 │
├── [Researcher]  ├── [Writer]           │
│   Extracts      │   Compiles into      │
│   Facts         │   Markdown           │
└──────┬───────┘       └───────┬─────────┘
│                       │
└───────────────────────┴───► [ END ]


1. **State Initialization:** The system initializes a state dictionary containing a sequential list of messages (`AgentState`), enforced with an appending modifier (`add_messages`).
2. **Researcher Node:** The input topic is routed to the **Researcher Agent** operating at a low temperature ($0.2$) to ensure objective, deterministic data extraction.
3. **Writer Node:** The research notes are automatically passed to the **Writer Agent** operating at a higher temperature ($0.7$) to craft an engaging markdown article containing an Introduction, Technical Insights, and Future Outlook.
4. **Conditional Routing:** A supervisor router evaluates the state progression at each step, sequentially invoking nodes and terminating clean at `END` when the final newsletter is compiled.

---

## 📂 Repository Structure

```text
agentic-ai-capstone/
│
├── agents/
│   ├── __init__.py        # Packages the agents module
│   ├── researcher.py      # Contains logic for the factual research agent
│   └── writer.py          # Contains prompt blueprints for the content writer
│
├── app.py                 # Main orchestration graph, state mapping, and entry point
├── requirements.txt       # Project dependency manifest
└── README.md              # Project documentation and operational manual
🚀 Setup and Installation
Prerequisites
Python 3.10 or higher

An active OpenAI Developer API Key

Local Installation
Clone the repository:

Bash
git clone [https://github.com/your-username/agentic-ai-capstone.git](https://github.com/your-username/agentic-ai-capstone.git)
cd agentic-ai-capstone
Create and activate a virtual environment:

Bash
python -m venv .venv
# On Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# On macOS/Linux:
source .venv/bin/activate
Install the required dependencies:

Bash
pip install -r requirements.txt
💻 How to Run
Set your OpenAI API key environment variable in your active terminal:

PowerShell
# Windows PowerShell
$env:OPENAI_API_KEY="your-actual-api-key-here"
Bash
# macOS/Linux Terminal
export OPENAI_API_KEY="your-actual-api-key-here"
Execute the main pipeline application:

Bash
python app.py
📊 Evaluation & Technical Highlights
State Persistence: Implements LangGraph's native add_messages to guarantee clean, cyclical graph memory management without state destruction.

Separation of Concerns: Each agent acts as an autonomous unit with localized domain prompts, fulfilling the non-negotiable multi-agent criteria.

Modular Design: Completely customizable; changing the initial topic payload inside app.py triggers an entirely new workflow dynamically.
