# 🚀 Autonomous Deep Research Agent

> A production-oriented multi-agent AI research system that autonomously plans, researches, verifies, reflects, and generates structured research reports using LangGraph, LangChain, Gemini, Tavily, RAG, and ChromaDB.

---

## 🧠 Overview

The **Autonomous Deep Research Agent** is a multi-agent AI system designed to behave like an autonomous research assistant.

Instead of simply answering a question, the system:

1. Understands the research objective
2. Creates a research plan
3. Performs web research
4. Retrieves relevant knowledge using RAG
5. Fact-checks gathered information
6. Reflects on research quality
7. Decides whether additional research is required
8. Generates a structured final report
9. Stores research knowledge in persistent memory

The entire workflow is orchestrated using **LangGraph**.

---

## ✨ Key Features

- 🧭 **Planning Agent** — breaks complex research questions into smaller research tasks
- 🔎 **Research Agent** — performs web research using Tavily
- ✅ **Fact Checker Agent** — validates gathered information
- 🔁 **Reflection Agent** — evaluates research completeness and confidence
- 🎯 **Supervisor Routing** — decides whether to continue researching or generate the final report
- 🧠 **RAG Pipeline** — retrieves relevant information from vector storage
- 💾 **Persistent Memory** — stores research knowledge using ChromaDB
- ✍️ **Report Writer** — generates structured research reports
- 📊 **Structured Outputs** — uses Pydantic models for reliable agent responses
- ⚡ **Streaming Workflow** — displays agent execution steps in real time
- 📁 **Report Persistence** — automatically saves generated reports
- 🔬 **LangSmith Support** — enables agent tracing and observability

---

# 🏗️ System Architecture

```text
                         ┌─────────────┐
                         │    USER     │
                         └──────┬──────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │   SUPERVISOR    │
                       └────────┬────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │     PLANNER     │
                       └────────┬────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │    RESEARCH     │
                       └────────┬────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │      TAVILY     │
                       └────────┬────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │       RAG       │
                       └────────┬────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │  FACT CHECKER   │
                       └────────┬────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │   REFLECTION    │
                       └────────┬────────┘
                                │
                    ┌───────────┴───────────┐
                    │                       │
              More Research?            Sufficient?
                    │                       │
                   YES                      NO
                    │                       │
                    ▼                       ▼
                RESEARCH                REPORT
                    │                       │
                    │                       ▼
                    │                 SAVE REPORT
                    │                       │
                    └──────────────►   MEMORY
                                            │
                                            ▼
                                           END
```

---

# 🔄 Agent Workflow

The system follows an iterative research loop:

```text
User Query
    ↓
Planning
    ↓
Web Research
    ↓
Knowledge Retrieval
    ↓
Fact Checking
    ↓
Reflection
    ↓
 ┌───────────────┐
 │ Is research   │
 │ sufficient?   │
 └───────┬───────┘
         │
     ┌───┴───┐
     │       │
    NO      YES
     │       │
     ▼       ▼
 Research   Report
     │       │
     └───┐   │
         │   ▼
         │ Memory
         │   │
         └──►END
```

This allows the system to perform **iterative research instead of relying on a single LLM response**.

---

# 🤖 Agents

## 1. 🧭 Planner Agent

Converts the user's research question into a structured research plan.

Example:

```json
{
  "tasks": [
    "Define the topic",
    "Analyze current developments",
    "Research market impact",
    "Identify risks",
    "Analyze future trends"
  ]
}
```

---

## 2. 🔎 Research Agent

Executes the research plan and gathers information from the web using **Tavily Search**.

---

## 3. ✅ Fact Checker Agent

Reviews gathered information and evaluates factual reliability before the information reaches the final report.

---

## 4. 🔁 Reflection Agent

Evaluates the quality of the research using:

- Confidence score
- Missing topics
- Suggested queries
- Whether additional research is required

Example:

```json
{
  "continue_research": true,
  "confidence_score": 0.62,
  "missing_topics": [
    "economic impact",
    "regulation"
  ],
  "suggested_queries": [
    "AI economic impact 2030",
    "AI regulation trends"
  ]
}
```

---

## 5. ✍️ Report Writer Agent

Transforms verified research into a structured professional report containing:

- Executive Summary
- Research Findings
- Analysis
- Key Insights
- Conclusion
- References

---

# 🧠 RAG Architecture

The project uses a vector-based retrieval pipeline:

```text
Research Data
      ↓
Document Processing
      ↓
Text Chunking
      ↓
Embeddings
      ↓
ChromaDB
      ↓
Retriever
      ↓
Relevant Knowledge
      ↓
Agents
```

This allows the system to retrieve relevant stored knowledge rather than relying entirely on the LLM's internal knowledge.

---

# 💾 Persistent Memory

Research knowledge is stored using **ChromaDB**.

```text
Research Report
      ↓
Document
      ↓
Embedding
      ↓
ChromaDB
      ↓
Persistent Memory
```

Previously generated knowledge can then be retrieved for future research.

---

# 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| LangGraph | Agent orchestration |
| LangChain | LLM and tool integration |
| Gemini | Large Language Model |
| Tavily | Web research |
| ChromaDB | Vector database |
| RAG | Knowledge retrieval |
| Pydantic | Structured outputs |
| LangSmith | Observability |
| FastAPI | API layer |
| Streamlit | UI layer |

---

# 📁 Project Structure

```text
PROJECT 02 AUTONOMOUS DEEP RESEARCH AGENT/

├── app/
│   ├── agents/
│   │   ├── fact_checker.py
│   │   ├── planner.py
│   │   ├── reflector.py
│   │   ├── report_writer.py
│   │   ├── researcher.py
│   │   └── supervisor.py
│   │
│   ├── graph/
│   │   ├── edges.py
│   │   ├── nodes.py
│   │   ├── state.py
│   │   └── workflow.py
│   │
│   ├── memory/
│   │   └── store.py
│   │
│   ├── prompts/
│   │   ├── fact_checker.txt
│   │   ├── planner.txt
│   │   ├── reflector.txt
│   │   ├── report_writer.txt
│   │   └── researcher.txt
│   │
│   ├── schema/
│   │   └── research_schema.py
│   │
│   ├── tools/
│   │   ├── memory_tool.py
│   │   ├── rag_tool.py
│   │   ├── report_saver.py
│   │   └── tavily_tool.py
│   │
│   └── main.py
│
├── data/
├── reports/
├── memory_db/
├── .env
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/autonomous-deep-research-agent.git

cd autonomous-deep-research-agent
```

## 2. Create virtual environment

```bash
conda create -n deepresearch python=3.11 -y

conda activate deepresearch
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key

LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=AutonomousDeepResearchAgent
```

> Never commit `.env` or API keys to GitHub.

Add this to `.gitignore`:

```text
.env
__pycache__/
*.pyc
memory_db/
```

---

# ▶️ Running the Agent

From the project root:

```bash
python app/main.py
```

Enter a research topic:

```text
Enter Research Topic: Future of AI
```

The system will display:

```text
STEP: planner
STEP: research
STEP: fact_check
STEP: reflect
STEP: report
STEP: memory
```

The generated report is then displayed in the terminal and saved inside:

```text
reports/
```

---

# 📊 Example Output

### Research Topic

```text
Future of AI
```

### Generated Report

The system produces a structured report covering areas such as:

```text
Executive Summary

1. Technological Evolution
2. Socio-Economic Impact
3. Governance, Ethics & Safety
4. Human-AI Integration

Strategic Recommendations

Conclusion

References
```

---

# 🔬 Observability

The project supports **LangSmith tracing** for monitoring agent execution.

Tracing can be used to inspect:

- Agent execution
- LLM calls
- Tool calls
- Latency
- Errors
- Workflow execution
- Token usage

This makes debugging complex agentic workflows significantly easier.

---

# 🧪 Engineering Patterns Demonstrated

This project demonstrates several important modern AI engineering patterns:

### Multi-Agent Architecture

Multiple specialized agents collaborate instead of relying on one general-purpose agent.

### Supervisor Pattern

The workflow dynamically decides what should happen next.

### Reflection Pattern

The system evaluates its own research quality.

### Agentic Loop

```text
Research → Verify → Reflect → Research Again
```

### RAG

External knowledge is stored and retrieved using vector search.

### Structured Generation

Pydantic schemas constrain important agent outputs.

### Persistent Memory

Research knowledge survives beyond a single execution.

### Tool Calling

Agents interact with external search capabilities.

---

# 🚀 Future Improvements

Planned improvements include:

- [ ] Advanced supervisor agent
- [ ] Parallel research execution
- [ ] Human-in-the-loop approval
- [ ] Source quality ranking
- [ ] Citation-aware report generation
- [ ] PDF report export
- [ ] Advanced web scraping
- [ ] Multi-user memory isolation
- [ ] Authentication
- [ ] Docker deployment
- [ ] Cloud deployment
- [ ] Production monitoring
- [ ] Streaming Streamlit interface

---

# 🎯 Why This Project?

Traditional LLM applications generally follow:

```text
User → LLM → Answer
```

This project follows:

```text
User
 ↓
Plan
 ↓
Research
 ↓
Retrieve
 ↓
Verify
 ↓
Reflect
 ↓
Research Again
 ↓
Generate
 ↓
Remember
```

The goal is to demonstrate how **agentic AI systems can perform complex knowledge work through planning, tool usage, verification, reflection, and persistent memory.**

---

# 👨‍💻 Skills Demonstrated

- Python
- Generative AI
- LLM Application Development
- LangChain
- LangGraph
- Multi-Agent Systems
- Agentic AI
- RAG
- Vector Databases
- Tool Calling
- Structured Outputs
- Prompt Engineering
- Memory Systems
- API Integration
- AI Observability
- Workflow Orchestration

---

# 📌 Project Status

**Status: 🟢 Completed**

This project is part of my **AI Engineer Portfolio — 10 Project Roadmap**.

### Portfolio Progress

```text
Project 01  ✅ Enterprise Resume Intelligence
Project 02  ✅ Autonomous Deep Research Agent
Project 03  🔜 Agentic RAG Customer Support
Project 04  🔜 AI Developer Copilot
Project 05  🔜 Multi-Agent Financial Research
Project 06  🔜 AI Interview Preparation Agent
Project 07  🔜 Autonomous Data Analyst
Project 08  🔜 Enterprise Workflow Orchestrator
Project 09  🔜 Autonomous Knowledge Worker
Project 10  🔜 AI Operations Agent
```

---

# ⭐ Final Note

This project was built to explore how **LLMs, tools, retrieval, memory, reflection, and graph-based orchestration** can be combined to create autonomous AI systems capable of performing complex research tasks.

If you find the project useful, consider giving the repository a ⭐.

**Built with Python, LangGraph, LangChain, Gemini, Tavily & ChromaDB.**