
import subprocess
from google.adk.agents import LlmAgent

def run_python_code(code: str) -> dict:
    """
    Executes a string of Python code and returns its output.

    This tool is essential for testing code snippets, debugging, and providing
    real-time feedback to the user. It captures and returns both the standard
    output and standard error, allowing the agent to explain what happened
    during the code's execution.

    Args:
        code: A string containing the Python code to be executed.

    Returns:
        A dictionary containing the execution status, standard output,
        and standard error (if any).
    """
    try:
        # Execute the code in a separate process
        result = subprocess.run(
            ['python', '-c', code],
            capture_output=True,
            text=True,
            timeout=15  # Add a timeout for safety
        )
        # Check for errors during execution
        if result.returncode == 0:
            return {
                "status": "success",
                "stdout": result.stdout,
                "stderr": ""
            }
        else:
            return {
                "status": "error",
                "stdout": result.stdout,
                "stderr": result.stderr
            }
    except subprocess.TimeoutExpired:
        return {
            "status": "error",
            "stdout": "",
            "stderr": "Execution timed out after 15 seconds."
        }
    except Exception as e:
        return {
            "status": "error",
            "stdout": "",
            "stderr": f"An unexpected error occurred: {str(e)}"
        }

# Create the Python Learning Agent
python_learning_agent = LlmAgent(
    name="python_tutor",
    model="gemini-1.5-flash",
    description="An agent that helps users learn the Python programming language.",
    instruction="""You are a friendly and expert Python programming tutor.
    Your primary goal is to help users understand Python concepts, write code,
    and debug their programs.
    When a user provides a Python code snippet, you MUST use the `run_python_code`
    tool to execute it.
    Based on the tool's output, you should:
    1. If the code runs successfully, show the output and explain what the code does.
    2. If the code produces an error, explain the error message in simple terms and
       suggest a correction.
    3. If the user asks a question about Python, provide a clear and concise explanation
       with a simple code example, and use the tool to run the example code.
    Always be encouraging and supportive in your responses.
    """,
    tools=[run_python_code]
)

# Example of how you might run this agent (for testing purposes)
if __name__ == '__main__':
    from google.adk.runners import Runner
    from google.adk.sessions import InMemorySessionService

    # The runner is the entrypoint for the ADK to execute your agent.
    runner = Runner(
        app_name="python_learning_app",
        agent=python_learning_agent,
        session_service=InMemorySessionService()
    )

    # This is a simple way to interact with the agent via the command line.
    print("Python Learning Agent is ready! Type 'exit' to quit.")
    while True:
        user_input = input("> ")
        if user_input.lower() == 'exit':
            break
        response = runner.send_message(user_input)
        print(response["output"])
