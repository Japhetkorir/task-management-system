from datetime import datetime

from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

tasks = []


def add_task(title, description, due_date):
    if not (
        validate_task_title(title)
        and validate_task_description(description)
        and validate_due_date(due_date)
    ):
        return False

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    return True


def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int) or index < 0 or index >= len(tasks):
        print("Error: Invalid task index.")
        return False

    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True


def view_pending_tasks(tasks=tasks):
    pending = [
        (i, task) for i, task in enumerate(tasks) if not task.get("completed", False)
    ]
    if not pending:
        print("No pending tasks.")
        return []

    for i, task in pending:
        print(
            f"{i + 1}. {task['title']} - {task['description']} (Due: {task['due_date']})"
        )
    return [task for _, task in pending]


def calculate_progress(tasks=tasks):
    if not tasks:
        progress = 0.0
        return progress

    completed_count = sum(1 for task in tasks if task.get("completed", False))
    progress = (completed_count / len(tasks)) * 100
    return progress
