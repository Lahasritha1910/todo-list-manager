def delete_task(tasks):
    if not tasks:
        print("No tasks available to delete.")
        return

    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

    try:
        choice = int(input("Enter task number to delete: "))

        if 1 <= choice <= len(tasks):
            removed = tasks.pop(choice - 1)
            print(f"Task '{removed}' deleted successfully!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")