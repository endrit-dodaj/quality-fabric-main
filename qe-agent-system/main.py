import asyncio
from dotenv import load_dotenv
from src.orchestrator.graph import build_qe_workflow

# Load environment variables from .env file (API keys, etc.)
load_dotenv()

async def run_qe_system(user_requirement: str):
    """
    The main execution wrapper. 
    It takes a human requirement and feeds it into the agent graph.
    """
    # 1. Initialize the compiled Graph
    app = build_qe_workflow()
    
    # 2. Set the initial state
    # We start with the user's task and reset counters
    initial_state = {
        "task": user_requirement,
        "test_scenarios": [],
        "generated_code": None,
        "review_feedback": None,
        "iterations": 0,
        "status": "started"
    }
    
    # 3. Stream the events so we can see the agents working in real-time
    print(f"🚀 Starting QE Squad for task: {user_requirement}\n")
    
    async for event in app.astream(initial_state):
        for node_name, output in event.items():
            print(f"--- Agent {node_name.upper()} finished ---")
            if "status" in output:
                print(f"Status: {output['status']}")
            print("-" * 30)

    print("\n✅ QE Process Complete.")

if __name__ == "__main__":
    # This is the "Ignition Switch"
    # If this is missing or indented incorrectly, nothing happens!
    try:
        requirement = "Check if 'https://dodajendrit.com' has a section named 'Home'"
        asyncio.run(run_qe_system(requirement))
    except Exception as e:
        print(f"❌ The system crashed during startup: {e}")