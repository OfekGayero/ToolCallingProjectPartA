from anthropic import Anthropic
from dotenv import load_dotenv
from tools import get_today, get_courses, get_assignments
from typing import Any

load_dotenv()
client = Anthropic()

# Tool schemas
tools = [
    {
        "name": "get_today",
        "description": (
            "Returns today's date in YYYY-MM-DD format. "
            "Use when the user mentions today, next week, "
            "or a date without a year."
        ),
        "input_schema": {
            "type": "object",
            "properties": {}
        }
    },
    {
        "name": "get_courses",
        "description": (
            "Returns all courses with their names, "
            "lecturers and credits. "
            "Use when the user asks about courses "
            "or when an exact course name is needed."
        ),
        "input_schema": {
            "type": "object",
            "properties": {}
        }
    },
    {
        "name": "get_assignments",
        "description": (
            "Returns all assignments for a specific course. "
            "Use when the user asks about assignments in a course."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "course_name": {
                    "type": "string"
                }
            },
            "required": ["course_name"]
        }
    }
]

# Mapping from tool name (string) to its implementation,
# so we can call it later dynamically by name
tool_impls = {
    "get_today": get_today,
    "get_courses": get_courses,
    "get_assignments": get_assignments
}


def run_with_tools(user_message: str) -> str:
    """
    Sends the user's message to Claude, executes requested tools,
    and returns the final response.
    """

    # Initialize the conversation with the user's message
    messages: list[dict[str, Any]] = [
        {"role": "user", "content": user_message}
    ]
    while True:
        # Send the conversation and available tools to the LLM and store its response
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            tools=tools,
            messages=messages
        )

        print(f"Stop reason: {response.stop_reason}")
        print(f"Input tokens: {response.usage.input_tokens}")

        # If llm finished its answer,
        # We extract the text and return it to whoever called it
        if response.stop_reason == "end_turn":
            return "".join(
                block.text for block in response.content
                if block.type == "text"
            )

        # Raise an error if Claude stopped for an unexpected reason
        if response.stop_reason != "tool_use":
            raise RuntimeError(
                f"Unexpected stop reason: {response.stop_reason}"
            )
        # Prints the fool response from llm
        print(f"Response content: {response.content}")

        # Add the LLM's tool request to the conversation history known as messages
        messages.append({
            "role": "assistant",
            "content": response.content
        })
        # Starts an empty list for current round's results.
        tool_results = []

        # Extracting the tool requests
        for block in response.content:
            if block.type == "tool_use":
                print(f"Calling {block.name}({block.input})")

                #result = tool_impls[block.name](**block.input)

                # Our code finds the function the LLM asked for in tool_impls and runs it with the LLM's inputs
                function = tool_impls[block.name]  # find the function, for example get_courses
                result = function(**block.input)  # run it

                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": str(result)
                })

        # Add the tool results to the conversation history known as messages
        messages.append({
            "role": "user",
            "content": tool_results
        })

# Test the tool-calling loop
if __name__ == "__main__":

    print("Test 1 - List courses")
    print(run_with_tools("אילו קורסים אני לומד?"))

    print("\nTest 2 - Count all assignments")
    print(run_with_tools("כמה מטלות יש לי בסך הכול, בכל הקורסים?"))



