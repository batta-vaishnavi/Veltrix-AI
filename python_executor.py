
import subprocess
import sys
import tempfile
from pathlib import Path


def execute_python(code: str) -> str:
    """
    Execute Python code in a separate process with a timeout.

    Args:
        code: Python code to execute.

    Returns:
        Program output or a safe error message.
    """

    if not isinstance(code, str) or not code.strip():
        return "Error: Please provide Python code."

    if len(code) > 5000:
        return "Error: Code is too long. Maximum 5000 characters."

    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            script_path = Path(temp_dir) / "script.py"
            script_path.write_text(code, encoding="utf-8")

            result = subprocess.run(
                [sys.executable, "-I", str(script_path)],
                capture_output=True,
                text=True,
                timeout=5,
                cwd=temp_dir
            )

            if result.returncode != 0:
                error = result.stderr.strip()
                return f"Execution error:\n{error[:2000]}"

            output = result.stdout.strip()

            if not output:
                return "Code executed successfully. No output was produced."

            return f"Output:\n{output[:4000]}"

    except subprocess.TimeoutExpired:
        return "Error: Execution timed out. Maximum allowed time is 5 seconds."

    except Exception as error:
        return f"Execution failed: {error}"


if __name__ == "__main__":
    test_code = """
numbers = [10, 20, 30, 40, 50]
average = sum(numbers) / len(numbers)

print("Numbers:", numbers)
print("Average:", average)
print("Square of average:", average ** 2)
"""

    print("--- VELTRIX AI PYTHON EXECUTOR TEST ---")
    print(execute_python(test_code))
