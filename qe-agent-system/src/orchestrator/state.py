from typing import TypedDict, List, Optional
from pydantic import BaseModel, Field

class TestCase(BaseModel):
    """
    Represents a single functional test scenario.
    This is the granular 'unit' of work passed from the BA to the Tester.
    """
    title: str = Field(description="Short, descriptive name of the test")
    steps: List[str] = Field(description="List of manual actions to perform")
    expected_result: str = Field(description="The verification point for the test")
    priority: str = Field(description="Impact level: High, Medium, or Low")

class TestPlan(BaseModel):
    """
    A collection of TestCases derived from a single requirement.
    This acts as the 'Contract' produced by the Business Analyst agent.
    """
    requirement_summary: str = Field(description="The agent's interpretation of the user's request")
    scenarios: List[TestCase] = Field(description="The list of scenarios to be automated")

class AgentState(TypedDict):
    """
    The 'Shared Memory' of the entire system. 
    Every agent reads from and writes to this dictionary.
    """
    task: str                       # The original user prompt/requirement
    test_scenarios: List[TestCase]  # Structured output from the BA Agent
    generated_code: Optional[str]   # The code produced by the Automation Tester
    test_execution_logs: Optional[str]
    review_feedback: Optional[str]  # Critique from the Senior Reviewer
    iterations: int                 # Counter to prevent infinite loops during fixing
    status: str                     # Current phase (e.g., 'scenarios_ready', 'completed')

class ReviewResult(BaseModel):
    """
    The verdict from the Senior Reviewer.
    """
    is_approved: bool = Field(description="True if the code meets all quality standards")
    critique: Optional[str] = Field(description="Detailed feedback if the code is rejected")
    score: int = Field(description="Quality score from 1-10", ge=1, le=10)