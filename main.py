def display_menu():
    """Show the options currently available."""
    print("\n--- To-Do List ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Complete")
    print("4. Exit")


def add_task(tasks):
    """Ask for a task title and add it if it is not empty."""
    title = input("Enter a task title: ").strip()

    if not title:
        print("Error: Task title cannot be empty.")
        return

    tasks.append({"title": title, "completed": False})
    print("Task added.")


def list_tasks(tasks):
    """Display each task with its number and completion status."""
    if not tasks:
        print("You don't have any tasks yet.")
        return

    for number, task in enumerate(tasks, start=1):
        symbol = "☑" if task["completed"] else "☐"
        print(f"{number}. {symbol} {task['title']}")


def complete_task(tasks):
    """Mark a task as completed using its displayed number."""
    if not tasks:
        print("You don't have any tasks to complete.")
        return

    try:
        task_number = int(input("Enter the task number to mark as complete: "))
    except ValueError:
        print("Error: Please enter a valid task number.")
        return

    if task_number < 1 or task_number > len(tasks):
        print("Error: That task number doesn't exist.")
        return

    tasks[task_number - 1]["completed"] = True
    print("Task marked as completed.")


def main():
    tasks = []

    # Keep showing the menu until the user chooses to exit.
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            print("Stay focused and keep ticking off those tasks!")
            break
        else:
            print("Invalid choice. Please try again.")


# Start the application when this file is run.
if __name__ == "__main__":
    main()