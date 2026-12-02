"""
CAPSTONE PROJECT - TASK MANAGER
Name: Cian O'Sullivan
Date: 07 Nov 2026
"""


# ===== Importing external modules ===========
import os
from datetime import datetime

# ===== Constants ===========
USER_FILE = "user.txt"
TASK_FILE = "tasks.txt"
TASK_REPORT = "task_overview.txt"
USER_REPORT = "user_overview.txt"
DATE_FORMAT = "%d %b %Y"
LINE = "-" * 70

ADMIN_MENU = """
Please select one of the following options:
r - register user
a - add task
va - view all tasks
vm - view my tasks
vc - view completed tasks
del - delete a task
ds - display statistics
gr - generate reports
e - exit
: """

USER_MENU = """
Please select one of the following options:
a - add task
va - view all tasks
vm - view my tasks
e - exit
: """


# ===== File helpers ===========
def read_users():
    """Read user.txt and return a dictionary of username: password."""
    users = {}
    if not os.path.exists(USER_FILE):
        return users
    with open(USER_FILE, "r") as user_file:
        for line in user_file:
            line = line.strip()
            if ", " in line:
                username, password = line.split(", ", 1)
                users[username] = password
    return users


def write_users(users):
    """Write the whole users dictionary back into user.txt."""
    lines = [f"{name}, {password}" for name, password in users.items()]
    with open(USER_FILE, "w") as user_file:
        user_file.write("\n".join(lines))


def read_tasks():
    """Read tasks.txt and return a list of task dictionaries."""
    tasks = []
    if not os.path.exists(TASK_FILE):
        return tasks
    with open(TASK_FILE, "r") as task_file:
        for line in task_file:
            parts = line.strip().split(", ")
            # a description can have ", " in it, so only the first
            # two and the last three items are fixed positions
            if len(parts) >= 6:
                tasks.append({
                    "username": parts[0],
                    "title": parts[1],
                    "description": ", ".join(parts[2:-3]),
                    "assigned": parts[-3],
                    "due": parts[-2],
                    "complete": parts[-1],
                })
    return tasks


def write_tasks(tasks):
    """Write the whole list of tasks back into tasks.txt."""
    lines = []
    for task in tasks:
        lines.append(
            f"{task['username']}, {task['title']}, "
            f"{task['description']}, {task['assigned']}, "
            f"{task['due']}, {task['complete']}"
        )
    with open(TASK_FILE, "w") as task_file:
        task_file.write("\n".join(lines))


# ===== Input and display helpers ===========
def ask_for_choice(prompt, valid_choices):
    """Keep asking until the user enters one of the valid choices."""
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_choices:
            return choice
        print(f"Please choose one of: {', '.join(valid_choices)}")


def ask_for_username(users, prompt):
    """Keep asking until the user types a registered username."""
    while True:
        username = input(prompt).strip()
        if username in users:
            return username
        print("That username is not registered. Try again.")


def ask_for_date(prompt):
    """Keep asking until the user types a date like 25 Oct 2026."""
    while True:
        date_text = input(prompt).strip()
        try:
            date_value = datetime.strptime(date_text, DATE_FORMAT)
        except ValueError:
            print("Please use the format DD Mon YYYY, e.g. 25 Oct 2026.")
        else:
            return date_value.strftime(DATE_FORMAT)


def show_task(number, task):
    """Print one task in an easy to read, labelled layout."""
    print(LINE)
    print(f"Task number:      {number}")
    print(f"Task:             {task['title']}")
    print(f"Assigned to:      {task['username']}")
    print(f"Date assigned:    {task['assigned']}")
    print(f"Due date:         {task['due']}")
    print(f"Task complete?    {task['complete']}")
    print("Task description:")
    print(f" {task['description']}")
    print(LINE)


def is_overdue(task):
    """Return True if the task is incomplete and past its due date."""
    try:
        due_date = datetime.strptime(task["due"], DATE_FORMAT)
    except ValueError:
        return False
    today = datetime.now().date()
    return task["complete"] == "No" and due_date.date() < today


def percentage(part, total):
    """Return part as a percentage of total (0 if total is zero)."""
    if total == 0:
        return 0
    return part / total * 100


# ===== Menu functions ===========
def login(users):
    """Ask for a username and password until they match user.txt."""
    while True:
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        if username not in users:
            print("That username is not listed. Please try again.\n")
        elif users[username] != password:
            print("Wrong password for that user. Please try again.\n")
        else:
            print(f"\nWelcome, {username}!")
            return username


def reg_user():
    """Register a new user, refusing usernames that already exist."""
    users = read_users()
    while True:
        new_username = input("New username: ").strip()
        if not new_username or ", " in new_username:
            print("Please enter a username without a comma and space.")
        elif new_username in users:
            print("That username already exists. Try a different one.")
        else:
            break
    while True:
        new_password = input("New password: ").strip()
        confirm_password = input("Confirm password: ").strip()
        if not new_password:
            print("The password cannot be blank.")
        elif new_password != confirm_password:
            print("The passwords do not match. Try again.")
        else:
            break
    users[new_username] = new_password
    write_users(users)
    print(f"User {new_username} has been registered.")


def add_task():
    """Collect the task details and save the new task to tasks.txt."""
    users = read_users()
    tasks = read_tasks()
    assigned_to = ask_for_username(users, "Username of person assigned: ")
    # ", " in a title would break the file format, so swap it out
    title = input("Title of the task: ").strip().replace(", ", " - ")
    description = input("Description of the task: ").strip()
    due_date = ask_for_date("Due date (DD Mon YYYY, e.g. 25 Oct 2026): ")
    tasks.append({
        "username": assigned_to,
        "title": title,
        "description": description,
        "assigned": datetime.now().strftime(DATE_FORMAT),
        "due": due_date,
        "complete": "No",
    })
    write_tasks(tasks)
    print("The task has been added.")


def view_all():
    """Show every task in tasks.txt."""
    tasks = read_tasks()
    if not tasks:
        print("There are no tasks yet.")
    for number, task in enumerate(tasks, start=1):
        show_task(number, task)


def view_completed():
    """Show only the tasks that are marked as complete."""
    tasks = read_tasks()
    found = False
    for number, task in enumerate(tasks, start=1):
        if task["complete"] == "Yes":
            show_task(number, task)
            found = True
    if not found:
        print("There are no completed tasks yet.")


def update_task(tasks, index):
    """Mark the chosen task complete, or edit its user and due date."""
    task = tasks[index]
    action = ask_for_choice(
        "c - mark as complete\ne - edit task\n: ", ["c", "e"]
    )
    if action == "c":
        task["complete"] = "Yes"
        print("The task is now marked as complete.")
    elif task["complete"] == "Yes":
        print("A completed task cannot be edited.")
        return
    else:
        edit = ask_for_choice(
            "u - change assigned user\nd - change due date\n"
            "b - change both\n: ",
            ["u", "d", "b"],
        )
        if edit in ("u", "b"):
            task["username"] = ask_for_username(
                read_users(), "New username: "
            )
        if edit in ("d", "b"):
            task["due"] = ask_for_date("New due date (DD Mon YYYY): ")
        print("The task has been updated.")
    write_tasks(tasks)


def view_mine(current_user):
    """Show the user's tasks, then let them complete or edit one."""

    def get_valid_task_number(valid_numbers):
        """Ask for a task number, calling itself again on bad input."""
        choice = input("\nEnter a task number (-1 for main menu): ")
        try:
            number = int(choice)
        except ValueError:
            print("Please enter a whole number.")
            return get_valid_task_number(valid_numbers)
        # -1 is the base case, it stops the recursion
        if number == -1 or number in valid_numbers:
            return number
        print("That is not one of your tasks.")
        return get_valid_task_number(valid_numbers)

    while True:
        tasks = read_tasks()
        my_numbers = []
        for number, task in enumerate(tasks, start=1):
            if task["username"] == current_user:
                show_task(number, task)
                my_numbers.append(number)
        if not my_numbers:
            print("You have no tasks assigned to you.")
            return
        chosen = get_valid_task_number(my_numbers)
        if chosen == -1:
            return
        update_task(tasks, chosen - 1)


def delete_task():
    """Show every task and delete the one the admin picks."""
    tasks = read_tasks()
    if not tasks:
        print("There are no tasks to delete.")
        return
    for number, task in enumerate(tasks, start=1):
        show_task(number, task)
    while True:
        choice = input("Task number to delete (-1 to cancel): ")
        try:
            number = int(choice)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if number == -1:
            print("Nothing was deleted.")
            return
        if 1 <= number <= len(tasks):
            break
        print("There is no task with that number.")
    removed = tasks.pop(number - 1)
    write_tasks(tasks)
    print(f"The task '{removed['title']}' has been deleted.")


# ===== Reports and statistics ===========
def generate_reports():
    """Create task_overview.txt and user_overview.txt."""
    tasks = read_tasks()
    users = read_users()
    total = len(tasks)
    completed = sum(1 for task in tasks if task["complete"] == "Yes")
    uncompleted = total - completed
    overdue = sum(1 for task in tasks if is_overdue(task))

    with open(TASK_REPORT, "w") as task_report:
        task_report.write(
            "TASK OVERVIEW\n"
            f"Total tasks:                {total}\n"
            f"Completed tasks:            {completed}\n"
            f"Uncompleted tasks:          {uncompleted}\n"
            f"Uncompleted and overdue:    {overdue}\n"
            "Percentage incomplete:      "
            f"{percentage(uncompleted, total):.2f}%\n"
            "Percentage overdue:         "
            f"{percentage(overdue, total):.2f}%\n"
        )

    lines = [
        "USER OVERVIEW",
        f"Total registered users:    {len(users)}",
        f"Total tasks tracked:       {total}",
    ]
    for username in users:
        user_tasks = [t for t in tasks if t["username"] == username]
        user_total = len(user_tasks)
        user_done = sum(1 for t in user_tasks if t["complete"] == "Yes")
        user_todo = user_total - user_done
        user_overdue = sum(1 for t in user_tasks if is_overdue(t))
        lines.extend([
            "",
            f"User: {username}",
            f"  Tasks assigned:            {user_total}",
            "  Share of all tasks:        "
            f"{percentage(user_total, total):.2f}%",
            "  Completed:                 "
            f"{percentage(user_done, user_total):.2f}%",
            "  Still to complete:         "
            f"{percentage(user_todo, user_total):.2f}%",
            "  Incomplete and overdue:    "
            f"{percentage(user_overdue, user_total):.2f}%",
        ])
    with open(USER_REPORT, "w") as user_report:
        user_report.write("\n".join(lines) + "\n")


def display_statistics():
    """Show both reports, making them first if they are missing."""
    if not (os.path.exists(TASK_REPORT) and os.path.exists(USER_REPORT)):
        generate_reports()
    for report_name in (TASK_REPORT, USER_REPORT):
        with open(report_name, "r") as report:
            print(LINE)
            print(report.read())
    print(LINE)


# ===== Main program ===========
def main():
    """Log the user in, then run the menu until they choose to exit."""
    current_user = login(read_users())
    is_admin = current_user == "admin"
    menu_text = ADMIN_MENU if is_admin else USER_MENU

    while True:
        choice = input(menu_text).strip().lower()

        if choice == "r" and is_admin:
            reg_user()
        elif choice == "a":
            add_task()
        elif choice == "va":
            view_all()
        elif choice == "vm":
            view_mine(current_user)
        elif choice == "vc" and is_admin:
            view_completed()
        elif choice == "del" and is_admin:
            delete_task()
        elif choice == "ds" and is_admin:
            display_statistics()
        elif choice == "gr" and is_admin:
            generate_reports()
            print("The reports have been generated.")
        elif choice == "e":
            print("Goodbye!!!")
            break
        else:
            print("You have entered an invalid input. Please try again")


if __name__ == "__main__":
    main()