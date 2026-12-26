# Importing tools file for using tools
import tools

from typing import Any

# Define the available tools using the tools file
tools_list = [
    tools.get_today,
    tools.get_courses,
    tools.get_assignments,
    tools.get_upcoming_deadlines,
    tools.add_course,
    tools.add_assignment,
    tools.add_note
]

from dotenv import load_dotenv

#Load the API key
load_dotenv()

from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic


# Create the model
model = ChatAnthropic(model="claude-sonnet-4-6")


# Create the agent
agent = create_agent(
    model=model,
    tools=tools_list,
    system_prompt=(
        "You are a helpful course management assistant. "
        "Use the available tools to manage courses, assignments and notes. "
        "Do not add a course that already exists. "
        "Do not add an assignment to a course that does not exist. "
        "Answer in the user's language."
    )
)


# Run a request and print the tool calls
def run_request(request: str):
    # The conversation sent to the agent, starting with the user's request
    agent_input: Any = {
        "messages": [
            {"role": "user", "content": request}
        ]
    }
    result = agent.invoke(agent_input)

    for message in result["messages"]:
        if message.type == "ai" and message.tool_calls:
            for call in message.tool_calls:
                print("Tool:", call["name"])
                print("Arguments:", call["args"])

    print("Answer:", result["messages"][-1].content)

def main():

    #Stage 3
    # run_request("אילו קורסים אני לומד?")
    # run_request("הוסיפו את הקורס אתיקה, מרצה ד״ר דוד שטטר, 2 נק״ז")
    # run_request("לקורס אתיקה הוסיפו מטלה ‘תרגיל בית 1’ לתאריך 15.1, משקל 10")
    # run_request("הוסיפו את הקורס אתיקה שוב")
    # run_request("לקורס מערכות הפעלה הוסיפו מטלה ‘תרגיל 1’ לתאריך 20.1, משקל 5")
    # run_request("מה צריך להגיש בחודש הקרוב?")

    # Stage 4

    # for i in range(3):
    #     print(f"\nRequest 4 - Run {i + 1}")
    #     run_request("הוסיפו את הקורס אתיקה שוב")
    #
    # for i in range(3):
    #     print(f"\nRequest 5 - Run {i + 1}")
    #     run_request(
    #         "לקורס מערכות הפעלה הוסיפו מטלה ‘תרגיל 1’ לתאריך 20.1, משקל 5"
    #     )

    # Stage 6: two separate calls, one message each
    run_request("מה המטלות בקורס AI-Driven Programming?")
    run_request("ומתי צריך להגיש את הראשונה?")

if __name__ == "__main__":
    main()