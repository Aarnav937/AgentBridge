# AgentBridge: Cross-Framework News Intelligence Orchestrator

**AgentBridge** is a powerful, production-ready demonstration of the **Agent Communication Protocol (ACP)**. It bridges the gap between different AI agent frameworks—specifically **CrewAI** and **Smolagents**—to create a unified, collaborative workflow for autonomous news analysis and real-time verification.

---

## 🚀 The Workflow

AgentBridge coordinates two specialized nodes to transform raw topics into verified intelligence:

1.  **Node 01: Deep Insight Analysis (CrewAI)**
    - Performs deep geopolitical and tech analysis.
    - Focuses on context, impacts, and connecting dots.
2.  **Node 02: Autonomous Fact-Checker (Smolagents)**
    - Uses live web search (DuckDuckGo) to verify claims.
    - Enhances the analysis with the latest real-world data and corrects inaccuracies.

---

## 🛠️ Setup & Installation

### 1. Prerequisites
- **Ollama**: [Download Ollama](https://ollama.com/)
- **Model**: `ollama pull qwen2.5:14b` (or your preferred large model)
- **Python**: 3.10+

### 2. Environment Setup
We recommend using `uv` for lightning-fast dependency management:

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Install dependencies
uv add acp-sdk crewai smolagents duckduckgo-search ollama rich
```

---

## 🎮 Usage

Open **three separate terminal windows** to run the AgentBridge ecosystem:

### Step 1: Start Analyst Node
```bash
uv run analyst_node.py
```
*Running on Port 9001*

### Step 2: Start Verification Node
```bash
uv run verification_node.py
```
*Running on Port 9002*

### Step 3: Launch Orchestrator
```bash
uv run orchestrator.py
```
*Enter your topic and watch the agents collaborate!*

---

## 📑 Generated Reports
AgentBridge automatically generates structured Markdown reports (e.g., `agentbridge_report.md`) containing the final, verified intelligence brief.

## 🤝 Contributing
Contributions that extend AgentBridge to other frameworks (Autogen, LangGraph, etc.) are highly encouraged!

---
*Built with ACP (Agent Communication Protocol)*
