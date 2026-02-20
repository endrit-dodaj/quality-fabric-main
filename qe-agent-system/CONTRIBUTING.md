# Contributing to QE-Agent-System 🚀

First off, thank you for considering contributing! It’s people like you who make this tool better for the entire quality engineering community.

## 🛠 How Can I Contribute?

### 1. Adding New Agent Profiles
You can add a new specialty to the squad (e.g., a "Performance Tester" or "Security Auditor") by:
1. Creating a new YAML file in `/agents`.
2. Creating a corresponding Jinja2 template in `/prompts/profiles`.

### 2. Improving the Brain (Orchestrator)
If you want to modify how agents talk to each other, look into `src/orchestrator/graph.py`. We use **LangGraph** for state management.

## 📜 Development Rules
* **Document your logic:** Always add comments to explain the methods and classes (see our `DEVELOPMENT_LOG.md`).
* **Respect the State:** All data must pass through the `AgentState` in `src/orchestrator/state.py`. No "side conversations" between agents.
* **Stay Modular:** Keep persona logic in YAML/Jinja and execution logic in Python.

## 📬 Submitting a Pull Request
1. Fork the repo and create your branch from `main`.
2. If you've added code, add tests in the `/tests` folder.
3. Ensure your code follows the existing style.
4. Write a clear PR description.

