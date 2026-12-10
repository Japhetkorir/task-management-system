from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        print("Error: Task title cannot be empty.")
        return False
    title = title.strip()
    if len(title) == 0:
        print("Error: Task title cannot be empty.")
        return False
    if len(title) > 100:
        print("Error: Task title cannot exceed 100 characters.")
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str):
        print("Error: Task description cannot be empty.")
        return False
    description = description.strip()
    if len(description) == 0:
        print("Error: Task description cannot be empty.")
        return False
    if len(description) > 500:
        print("Error: Task description cannot exceed 500 characters.")
        return False
    return True


def validate_due_date(due_date):
    try:
        if not isinstance(due_date, str):
            raise ValueError("Due date cannot be empty.")
        due_date = due_date.strip()
        if len(due_date) == 0:
            raise ValueError("Due date cannot be empty.")
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: Due date must be a valid date in YYYY-MM-DD format.")
        return False
