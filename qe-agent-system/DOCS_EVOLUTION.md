# Project Evolution

A step-by-step log of every development decision and why it was made.

---

## Phase 1 — The Team

**What we did:** Defined profiles for BA, Automation Tester, and Senior Reviewer.

**Why:** Specialization. AI performs better when restricted to one "persona." If one agent tries to do everything, it gets confused and starts hallucinating.

---

## Phase 2 — Structure

**What we did:** Separated "Prompts" from "Source Code."

**Why:** Maintainability. You can update the agents' "personality" or "rules" in the YAML files without having to touch the Python engine code.

---

## Phase 3 — Logic

**What we did:** Chose a "State Machine" (Graph) workflow.

**Why:** Feedback Loops. Quality is an iterative process. By using a graph, the Reviewer can send code back to the Tester if it finds a bug, mimicking a real human team.

---

## Phase 4 — Security

**What we did:** Configured .gitignore and added an Apache 2.0 license.

**Why:** Safety & Freedom. We must protect your API keys while legally allowing others to use your work. Apache 2.0 is great for AI because it protects your patent rights.

---

## Phase 5 — Environment

**What we did:** Set up local indexing in Cursor with a "Dev Container" plan.

**Why:** Developer Experience. We want the AI (Cursor) to understand the whole project instantly, and we want any GitHub user to be able to "start" the project in 1-click.

---

## Phase 6 — The Contract

**What we did:** Defined TestCase and TestPlan schemas using Pydantic.

**Why:** Reliability. AI models are "fuzzy." By defining a strict schema, we force the AI to produce data in a format that a computer (and other agents) can read without errors.

---

## Phase 7 — Shared State

**What we did:** Created the AgentState dictionary.

**Why:** The "Single Source of Truth." In a team of agents, you don't want them whispering to each other. You want a central "board" where everyone sees the same progress.

---

## Phase 8 — BA Logic

**What we did:** Built the ba_node to transform text into JSON.

**Why:** Translation. The BA agent acts as a bridge between "Human Language" and "Machine Logic." It filters out the noise and keeps only the testable facts.

---

## Phase 11 — Separation of Concerns

**What we did:** Kept Schemas in state.py and Node Functions in graph.py.

**Why:** Architectural Clarity. This prevents "Spaghetti Code." It makes it easier for other developers to find where data is defined vs. where logic is executed.

---

## Phase 12 — Multi-Agent Flow

**What we did:** Connected BA and Tester in the Graph.

**Why:** Pipelining. We established a clear hand-off. The BA creates the "What" (the scenarios), and the Tester creates the "How" (the code).

---

## Phase 13 — Conditional Edges

**What we did:** Implemented should_continue routing logic.

**Why:** Self-Correction. Instead of human oversight for every line of code, the agents now use an "Internal Peer Review" to catch obvious errors before finishing.

---

## Phase 14 — Safety Breaks

**What we did:** Added an iterations cap (max 3 loops).

**Why:** Cost Control. AI can sometimes get stuck in a "fix-break-fix" loop. This prevents a $500 bill from a hallucinating agent.

---

## Phase 15 — Main Entry Point

**What we did:** Created main.py with asyncio and load_dotenv.

**Why:** Usability. A product needs a single "Start" button. This script provides a clean CLI interface for the user to interact with the system.

---

## Phase 16 — Event Streaming

**What we did:** Used app.astream to output agent progress.

**Why:** Transparency. In a multi-agent system, long silences are scary. Streaming allows the user to see the "thought process" of each agent as it finishes.

---

## Phase 18 — Community Setup

**What we did:** Created CONTRIBUTING.md and Issue Templates.

**Why:** Scalability. You cannot build everything yourself. These files ensure that when a stranger wants to help, they follow your "Clean Code" rules and project architecture.

---

## Phase 19 — Tool Integration

**What we did:** Built the PlaywrightRunner and execution_node.

**Why:** Grounding. Without tools, an agent is just a "hallucination machine." Running the code provides objective proof of whether the task was successful.

---

## Phase 20 — Sandboxing (Basic)

**What we did:** Used tempfile and subprocess.

**Why:** Isolation. We create a separate process to run the code so that if the agent's code crashes, it doesn't crash our entire Orchestrator engine.

---

<!-- Add new phases below -->
