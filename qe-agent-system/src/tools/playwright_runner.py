import subprocess
import tempfile
import os
from pydantic import BaseModel

class ToolResult(BaseModel):
    """
    A structured container for tool execution results.
    Explains if the tool succeeded and what the output was.
    """
    success: bool
    output: str
    error_message: str = ""

class PlaywrightRunner:
    """
    The 'Hands' of the agent. 
    This class executes Python Playwright code in a controlled environment.
    """

    def __init__(self, timeout_seconds: int = 30):
        self.timeout = timeout_seconds

    def run_test_string(self, code_string: str) -> ToolResult:
        """
        Takes a string of Python code, saves it to a temp file, 
        and executes it using pytest.
        """
        # 1. Create a temporary file to hold the agent's code
        with tempfile.NamedTemporaryFile(suffix=".py", delete=False, mode='w') as tmp:
            tmp.write(code_string)
            tmp_path = tmp.name

        try:
            # 2. Run the code using subprocess
            # We use 'pytest' to run the generated file
            result = subprocess.run(
                ["pytest", tmp_path],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )

            # 3. Clean up the temp file
            os.remove(tmp_path)

            if result.returncode == 0:
                return ToolResult(success=True, output=result.stdout)
            else:
                return ToolResult(success=False, output=result.stdout, error_message=result.stderr)

        except subprocess.TimeoutExpired:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            return ToolResult(success=False, output="", error_message="Test timed out.")
        except Exception as e:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            return ToolResult(success=False, output="", error_message=str(e))