#load_dotenv()

import json
from datetime import timedelta
from datetime import datetime
from json import tool

from pathlib import Path

import agent

# Getting json directory path
DATA_DIR = Path(__file__).parent / "data"

# Creating path file for assignments
ASSIGNMENTS_FILE = DATA_DIR / "assignments.json"

# Creating path file for courses
COURSES_FILE = DATA_DIR / "courses.json"

# Creating path file for notes
NOTE_FILE = DATA_DIR / "notes.json"


@tool
# Function that gets assignment data and inserts it as a new assignments to the json file.
# If successes the function returns success message.
# If failed in any step the function catches the exception and returns an error message
def add_assignment(course_name: str, title: str,
                   due_date: str, weight: int) -> str:
    """
        Function Purpose: Saves a new assignment for a course.
        When to use: the user asks to add homework, a project or another task with a due date.
        Input: the exact course name as get_courses returns it, the title, due_date as YYYY-MM-DD with an example, and what weight means.
    """

    try:
        # Opens the assignment file
        # and store the current contents in assignments list variable
        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as file:
            assignments = json.load(file)

        # Defines assignment dict
        assignment = {
            "course": course_name,
            "title": title,
            "due": due_date,
            "weight": weight
        }

        # Ensures that inserted due date is correct form for json
        datetime.fromisoformat(due_date)

        # Adding the new assignment to the list
        assignments.append(assignment)

        # Writing the new assignment list into the json file
        with open(ASSIGNMENTS_FILE, "w", encoding="utf-8") as file:
            json.dump(assignments, file, ensure_ascii=False, indent=4)

        return "Assignment added successfully"

    # Exception if file cant be found or reach
    except FileNotFoundError:
        return "Error: assignments file not found"

    # Exception if contents of the file isn't in proper json format
    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    # Exception if inserted date isn't in the correct format
    except ValueError:
        return "Error: invalid date format. Should be YYYY-MM-DD"

    # Exception if file permission failed
    except OSError as error:
        return f"Error accessing file: {error}"

@tool
# Function that extracts all courses into list and returns it
def get_courses()->list | str:
    """
        Function Purpose: Returns all courses, and which three details each one has.
        When to use: The user asks about their courses, or the LLM needs a course's exact name before using another tool.
    """
    try:
        with open(COURSES_FILE, "r", encoding="utf-8") as file:
            courses = json.load(file)
        return courses

    # Exception if file cant be found or reach
    except FileNotFoundError:
        return "Error: courses file not found"

    # Exception if contents of the file isn't in proper json format
    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    # Exception if file permission failed
    except OSError as error:
        return f"Error accessing file: {error}"

@tool
# Function that gets course data and inserts it as a new course to the json file.
# If successes the function returns success message.
# If failed in any step the function catches the exception and returns an error message
def add_course(name: str, lecturer: str,
                   credits: float) -> str:
    """
        Function: Purpose Saves a new course.
        When to use: the user asks to add a course.
        Inputs for function: name, lecturer, and credits as a number.
    """
    try:
        # Opens the courses file,
        # And store the current contents in courses list variable
        courses = get_courses().invoke

        # If we got an error when getting the courses, error will be returned
        if isinstance(courses, str):
            return courses

        # Defines course dict
        course = {
            "name": name,
            "lecturer": lecturer,
            "credits": credits,
        }

        # Adding the new course to the list
        courses.append(course)

        # Writing the new course list into the json file
        with open(COURSES_FILE, "w", encoding="utf-8") as file:
            json.dump(courses, file, ensure_ascii=False, indent=4)

        return "Course added successfully"

    # Exception if file cant be found or reach
    except FileNotFoundError:
        return "Error: Courses file not found"

    # Exception if contents of the file isn't in proper json format
    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    # Exception if file permission failed
    except OSError as error:
        return f"Error accessing file: {error}"

@tool
# Function that gets note data and inserts it as a new note to the json file.
# If the notes file doesn't exist it,exception appears and notes file is created to be used by the function.
# Once the insertion is completed the function prints a success message.
def add_note(course_name:str, note:str) -> str:
    """
        Function Purpose: Saves free text about a course.
        When to use: he user wants to remember something that isn't an assignment, so it has no due date or weight.
        Input: the course name and the note's text.
    """
    try:
        # Read existing notes
        try:
            with open(NOTE_FILE, "r", encoding="utf-8") as file:
                notes = json.load(file)

        # Create an empty list if the file does not exist
        except FileNotFoundError:
            notes = []

        # Create a new note dictionary
        new_note = {
            "course_name": course_name,
            "note": note
        }

        # Add the new note to the list
        notes.append(new_note)

        # Save the updated list to the JSON file
        with open(NOTE_FILE, "w", encoding="utf-8") as file:
            json.dump(notes, file, ensure_ascii=False, indent=4)

        return "Note added successfully"
    # Exception if contents of the file isn't in proper json format
    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    # Exception if file permission failed
    except OSError as error:
        return f"Error accessing file: {error}"

@tool
def get_today()->str:
    """
         Function Purpose: Returns today's date, and in which format.
         When to use: the user says "today" or "next week", or gives a date without a year
     """
    return str(datetime.now().date())

@tool
def get_assignments(course_name: str) -> list | str:
    """
    Function Purpose: Returns all assignments for a specific course.
    When to use: The user asks about assignments in a course.
    Input: The exact course name.
    """

    try:
        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as file:
            assignments = json.load(file)

        # Defines an empty list for matching assignments
        filtered_assignments = []

        # Goes over all assignments
        for assignment in assignments:

            # Checks if the assignment belongs to the requested course
            if assignment["course"] == course_name:
                filtered_assignments.append(assignment)

        return filtered_assignments

    # Exception if file can't be found
    except FileNotFoundError:
        return "Error: assignments file not found"

    # Exception if contents of the file isn't in proper json format
    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    # Exception if file permission failed
    except OSError as error:
        return f"Error accessing file: {error}"

@tool
def get_upcoming_deadlines(days: int) -> list | str:
    """
    Function Purpose: Returns assignments due within the given number of days.
    When to use: The user asks about upcoming deadlines.
    Input: Number of days to look ahead.
    """

    try:
        if days < 0:
            return "Error: days must be non-negative"

        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as file:
            assignments = json.load(file)

        # Gets today's date
        today = datetime.now().date()

        # Calculates the last date in the range
        end_date = today + timedelta(days=days)

        # Defines an empty list for matching assignments
        filtered_assignments = []

        # Goes over all assignments
        for assignment in assignments:

            # Converts the due date from string to date
            due_date = datetime.strptime(
                assignment["due"], "%Y-%m-%d"
            ).date()

            # Checks if the due date is within the range
            if today <= due_date <= end_date:
                filtered_assignments.append(assignment)

        return filtered_assignments

    # Exception if file cant be found or reach
    except FileNotFoundError:
        return "Error: assignments file not found"

    # Exception if contents of the file isn't in proper json format
    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    # Exception if inserted date isn't in the correct format
    except ValueError:
        return "Error: invalid date format. Should be YYYY-MM-DD"

    # Exception if file permission failed
    except OSError as error:
        return f"Error accessing file: {error}"

# Main function for running
def main():
    print(get_courses())
    # print(add_assignment("Data Structures", "Homework 1", "2027-01-15", 10))
    # print(add_course("ComputerNetworks","Binsky",3.5))
    # print(add_note("Linear Algebra","Inverse Matrix Roles: Must be squared and determinant must be non zero."))
    # print(get_today())
    # print(get_assignments("Data Structures"))
    # print(get_upcoming_deadlines(7))
    # print(get_assignments("Unknown Course"))
    # more tests here

# Runs the main
if __name__ == "__main__":
    main()