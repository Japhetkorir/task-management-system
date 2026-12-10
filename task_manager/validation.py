from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        print("Error: Task title cannot be empty.")
        return False
    if len(title.strip()) == 0:
        print("Error: Task title cannot be empty.")
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str):
        print("Error: Task description cannot be empty.")
        return False
    if len(description.strip()) == 0:
        print("Error: Task description cannot be empty.")
        return False
    return True


def validate_due_date(due_date):
    
    try:
        if not isinstance(due_date, str) or len(due_date.strip()) == 0:
            raise ValueError("Due date cannot be empty.")
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: Due date must be a valid date in YYYY-MM-DD format.")
        return False
