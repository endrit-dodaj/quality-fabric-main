# quality-fabric
Your quality fabric

🤖 QE-Agent-System: The Autonomous Quality Engineering Squad
"Because humans are too busy writing bugs to write all the tests."

QE-Agent-System is an open-source framework that orchestrates a specialized squad of AI agents to handle the full testing lifecycle. From requirement analysis to executable Playwright code and peer-review loops, this system automates the "Quality" in Engineering.

🌟 Key Features
Role-Based Agent Profiles: Specialized personas (BA, Automation Tester, Senior Reviewer) defined in YAML for easy customization.

Self-Correction Loop: An internal "Senior Reviewer" agent critiques code and sends it back for fixes automatically.

PromptOps Ready: System prompts are decoupled from logic using Jinja2 templates for better maintainability.

Stateful Orchestration: Built on LangGraph to ensure a "Single Source of Truth" and reliable hand-offs between agents.

Security First: Designed with sandboxed tool execution and Apache 2.0 licensing.

🏗 The Architecture
The system mimics a high-performing agile team:

Business Analyst (BA): Translates messy human requirements into structured BDD scenarios.

Automation Tester: Consumes scenarios and generates executable Playwright/Python code.

Senior Reviewer: Acts as a gatekeeper, performing a code review and triggering a "fix-it" loop if quality isn't met.

🚀 Quick Start
1. Prerequisites

Python 3.11+

An OpenAI or Anthropic API Key

Docker (Optional, for Dev Containers)

2. Installation

Bash
# Clone the repo
git clone https://github.com/your-username/qe-agent-system.git
cd qe-agent-system

# Install dependencies
pip install -e .

# Setup environment
cp .env.example .env
# Edit .env and add your API keys
3. Run the Squad

Bash
python main.py
🛠 Project Structure
Plaintext
qe-agent-system/
├── agents/          # YAML-based agent personas (The "Who")
├── prompts/         # Jinja2-based mission instructions (The "How")
├── src/
│   ├── orchestrator/# The LangGraph brain and state management
│   ├── tools/       # Executable tools for agents (Playwright, Git)
│   └── utils/       # Loaders and telemetry
└── main.py          # Entry point
🤝 Contributing
We love contributors! Whether you want to add a new agent profile (e.g., a Security Auditor) or improve the logic in the src/ engine:

Check the DEVELOPMENT_LOG.md to understand our architectural decisions.

Fork the repo and create your feature branch.

Open a Pull Request.

⚖️ License
Distributed under the Apache License 2.0. See LICENSE for more information.

📝 Final Step for the User
You have the code, the structure, the documentation, and the license.