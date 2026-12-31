def complete_task(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

    try:
        choice = int(input("Enter task number to complete: "))

        if 1 <= choice <= len(tasks):
            if not tasks[choice - 1].endswith(" - Completed"):
                tasks[choice - 1] += " - Completed"
                print("Task marked as completed!")
            else:
                print("Task is already completed.")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")
