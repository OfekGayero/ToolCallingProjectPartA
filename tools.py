import datetime

#load_dotenv()

import json
from datetime import date, datetime, timedelta

from pathlib import Path

# Getting json directory path
DATA_DIR = Path(__file__).parent / "data"

# Creating path file for assignments
ASSIGNMENTS_FILE = DATA_DIR / "assignments.json"

# Creating path file for courses
COURSES_FILE = DATA_DIR / "courses.json"

# Creating path file for notes
NOTE_FILE = DATA_DIR / "notes.json"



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
        courses = get_courses()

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

def get_today()->str:
    """
        Function Purpose: Returns today's date, and in which format.
        When to use: the user says "today" or "next week", or gives a date without a year
    """
    return str(datetime.now().date())

#Function to get assignments for a specific course
def get_assignments(course_name : str)->list | str:
    """
    Function Purpose: Returns a list of all assignments for a given course.
    When to use: when you want to get a list of assignment for a specific course
    Input: the course name
    """
    try:
        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as file:
            assignments = json.load(file)

        # If we got an error when getting the courses, error will be returned
        if isinstance(assignments, str):
            return assignments
        filtered_assignments = []
        for assignment in assignments:
            if (assignment['course'] == course_name):
                relevant_assignment = {
                    "title": assignment['title'],
                    "due": assignment['due']
                }
                filtered_assignments.append(relevant_assignment)
        if filtered_assignments == []:
            return f"No assignments found for course {course_name}"
        return filtered_assignments

    # Exception if file cant be found or reach
    except FileNotFoundError:
        return "Error: Courses file not found"

    # Exception if contents of the file isn't in proper json format
    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    # Exception if file permission failed
    except OSError as error:
        return f"Error accessing file: {error}"

def get_upcoming_deadlines(days: int) -> list | str:
    """
        Function Purpose: Returns a list of all assignments in next few days according to input.For example: assignments due in next 5 days.
        When to use: When you want to get picture of what assignments you have to submit soon
        Input: Days
    """

    if days < 0:
        return "Error: days must be non-negative"

    try:
        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as file:
            assignments = json.load(file)

        today = date.today()
        end_date = today + timedelta(days=days)

        filtered_assignments = []

        for assignment in assignments:
            due_date = date.fromisoformat(assignment["due"])

            if today <= due_date <= end_date:
                filtered_assignments.append(assignment)

        return filtered_assignments

    except FileNotFoundError:
        return "Error: assignments file not found"

    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    except (ValueError, KeyError, TypeError):
        return "Error: invalid assignment data or date"

    except OSError as error:
        return f"Error accessing file: {error}"

# Main function for running
def main():
    print(add_assignment("C Programming", "Homework 3", "2026-12-25", 20))
    # print(add_course("ComputerNetworks","Binsky",3.5))
    # print(add_note("Linear Algebra","Inverse Matrix Roles: Must be squared and determinant must be non zero."))
    #print(get_today())
    print(get_assignments("C Programming"))
    #print(get_upcoming_deadlines(5))
    # more tests here

# Runs the main
if __name__ == "__main__":
    main()