from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

tasks = [
    {
        "title": "Groceries",
        "description": "Shop at Market Basket for food",
        "due_date": "2024-06-26",
        "completed": True,
    }
]


def add_task(title, description, due_date):
    if not validate_task_title(title):
        print("Invalid title!")
        return False

    if not validate_task_description(description):
        print("Invalid description!")
        return False

    if not validate_due_date(due_date):
        print("Invalid due date!")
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
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task index.")


def view_pending_tasks(tasks=tasks):
    pending_tasks = [task for task in tasks if not task["completed"]]
    if not pending_tasks:
        print("No pending tasks.")
    else:
        print("Pending Tasks:")
        for index, task in enumerate(pending_tasks):
            print(f"{index + 1}. {task['title']} - Due: {task['due_date']}")


def calculate_progress(tasks=tasks):
    total_tasks = len(tasks)
    completed_tasks = len([task for task in tasks if task["completed"]])
    progress = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    return progress
