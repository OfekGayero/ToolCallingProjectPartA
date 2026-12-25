import json
from datetime import datetime, timedelta
from pathlib import Path
from langchain_core.tools import tool


# Define paths to the JSON files
DATA_DIR = Path(__file__).parent / "data"
COURSES_FILE = DATA_DIR / "courses.json"
ASSIGNMENTS_FILE = DATA_DIR / "assignments.json"
NOTE_FILE = DATA_DIR / "notes.json"


@tool
def get_today() -> str:
    """
    Function Purpose: Returns today's date.
    When to use: The user mentions today, next week,
    or a date without a year.
    """
    return str(datetime.now().date())


@tool
def get_courses() -> list | str:
    """
    Function Purpose: Returns all courses.
    When to use: The user asks about courses or the exact
    course name is needed.
    """
    try:
        with open(COURSES_FILE, "r", encoding="utf-8") as file:
            courses = json.load(file)

        return courses

    except FileNotFoundError:
        return "Error: courses file not found"

    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    except OSError as error:
        return f"Error accessing file: {error}"


@tool
def get_assignments(course_name: str) -> list | str:
    """
    Function Purpose: Returns assignments for a specific course.
    When to use: The user asks about assignments in a course.
    Input: The exact course name.
    """
    try:
        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as file:
            assignments = json.load(file)

        # Filter assignments by course name
        filtered_assignments = []

        for assignment in assignments:
            if assignment["course"] == course_name:
                filtered_assignments.append(assignment)

        return filtered_assignments

    except FileNotFoundError:
        return "Error: assignments file not found"

    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    except OSError as error:
        return f"Error accessing file: {error}"


@tool
def get_upcoming_deadlines(days: int) -> list | str:
    """
    Function Purpose: Returns assignments due within a given number of days.
    When to use: The user asks about upcoming deadlines.
    Input: Number of days to look ahead.
    """
    try:
        if days < 0:
            return "Error: days must be non-negative"

        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as file:
            assignments = json.load(file)

        today = datetime.now().date()
        end_date = today + timedelta(days=days)

        filtered_assignments = []

        for assignment in assignments:
            due_date = datetime.strptime(
                assignment["due"], "%Y-%m-%d"
            ).date()

            if today <= due_date <= end_date:
                filtered_assignments.append(assignment)

        return filtered_assignments

    except FileNotFoundError:
        return "Error: assignments file not found"

    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    except ValueError:
        return "Error: invalid date format. Should be YYYY-MM-DD"

    except OSError as error:
        return f"Error accessing file: {error}"


@tool
def add_course(name: str, lecturer: str, credits: float) -> str:
    """
    Function Purpose: Saves a new course.
    When to use: The user asks to add a course.
    Input: Course name, lecturer and number of credits.
    """
    try:
        courses = get_courses.invoke({})

        if isinstance(courses, str):
            return courses

        new_course = {
            "name": name,
            "lecturer": lecturer,
            "credits": credits
        }
        #Verifying that the new course doesn't exist in the existing courses list
        for course in courses:
            if new_course["name"] == course["name"]:
                return f"Error: course '{name}' already exists"

        courses.append(new_course)

        with open(COURSES_FILE, "w", encoding="utf-8") as file:
            json.dump(courses, file, ensure_ascii=False, indent=4)

        return "Course added successfully"

    except FileNotFoundError:
        return "Error: courses file not found"

    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    except OSError as error:
        return f"Error accessing file: {error}"


@tool
def add_assignment(course_name: str,title: str,due_date: str,weight: int) -> str:
    """
    Function Purpose: Saves a new assignment for a course.
    When to use: The user asks to add homework or an assignment.
    Input: Exact course name, title, due date in YYYY-MM-DD format
    and assignment weight.
    """
    try:
        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as file:
            assignments = json.load(file)

        # Validate the date
        datetime.strptime(due_date, "%Y-%m-%d")

        new_assignment = {
            "course": course_name,
            "title": title,
            "due": due_date,
            "weight": weight
        }

        # Verifying that the new assignment has a related existing course
        # Getting the courses list to search for the course
        courses = get_courses.invoke({})

        # If loading the courses failed, return the error message
        if isinstance(courses, str):
            return courses
        for course in courses:
            if course["name"] == new_assignment["course"]:
                assignments.append(new_assignment)
                with open(ASSIGNMENTS_FILE, "w", encoding="utf-8") as file:
                    json.dump(assignments, file, ensure_ascii=False, indent=4)
                return "Assignment added successfully"
        return f"Error: course {course_name} doesnt exist"

    except FileNotFoundError:
        return "Error: assignments file not found"

    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    except ValueError:
        return "Error: invalid date format. Should be YYYY-MM-DD"

    except OSError as error:
        return f"Error accessing file: {error}"


@tool
def add_note(course_name: str, note: str) -> str:
    """
    Function Purpose: Saves a note about a course.
    When to use: The user wants to remember information about a course.
    Input: Course name and note text.
    """
    try:
        try:
            with open(NOTE_FILE, "r", encoding="utf-8") as file:
                notes = json.load(file)

        except FileNotFoundError:
            notes = []

        new_note = {
            "course_name": course_name,
            "note": note
        }

        notes.append(new_note)

        with open(NOTE_FILE, "w", encoding="utf-8") as file:
            json.dump(notes, file, ensure_ascii=False, indent=4)

        return "Note added successfully"

    except json.JSONDecodeError:
        return "Error: invalid JSON format"

    except OSError as error:
        return f"Error accessing file: {error}"


def main():
    print(get_courses.invoke({}))
    print(get_today.invoke({}))
    # Should be rejected: the course already exists
    print(
        add_course.invoke({"name": "אתיקה", "lecturer": "ד״ר דוד שטטר", "credits": 2})
    )

    # Should be rejected: the course doesn't exist
    print(
        add_assignment.invoke({
            "course_name": "מערכות הפעלה",
            "title": "תרגיל 1",
            "due_date": "2027-01-20",
            "weight": 5
        })
    )


if __name__ == "__main__":
    main()
