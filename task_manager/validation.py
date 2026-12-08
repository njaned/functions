def validate_task_title(title):
    if not isinstance(title, str) or len(title.strip()) == 0:
        print("Invalid title! Title cannot be empty.")
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str) or len(description.strip()) == 0:
        print("Invalid description! Description cannot be empty.")
        return False
    return True


def validate_due_date(due_date):
    if not isinstance(due_date, str) or len(due_date.strip()) != 10:
        print("Invalid due date! Use YYYY-MM-DD format.")
        return False

    parts = due_date.strip().split("-")
    if len(parts) != 3:
        print("Invalid due date! Use YYYY-MM-DD format.")
        return False

    year, month, day = parts
    if len(year) != 4 or len(month) != 2 or len(day) != 2:
        print("Invalid due date! Use YYYY-MM-DD format.")
        return False

    if not (year.isdigit() and month.isdigit() and day.isdigit()):
        print("Invalid due date! Use numbers for YYYY-MM-DD.")
        return False

    if not (1 <= int(month) <= 12 and 1 <= int(day) <= 31):
        print("Invalid due date! Month or day out of range.")
        return False

    return True
