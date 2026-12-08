from task_manager.task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    tasks,
    view_pending_tasks,
)


def main():
    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            while True:
                title = input("Enter task title: ")
                description = input("Enter task description: ")
                due_date = input("Enter due date (YYYY-MM-DD): ")
                if add_task(title, description, due_date):
                    break
        elif choice == "2":
            if not tasks:
                print("No tasks available.")
            else:
                for i, task in enumerate(tasks):
                    status = "Complete" if task["completed"] else "Pending"
                    print(f"{i + 1}. {task['title']} [{status}]")
                idx_input = input("Enter task number to mark as complete: ").strip()
                if idx_input.isdigit():
                    mark_task_as_complete(int(idx_input) - 1)
                else:
                    print("Invalid task number.")
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            progress = calculate_progress()
            print(f"Task Completion Progress: {progress:.2f}%")
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
